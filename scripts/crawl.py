#!/usr/bin/env python3
"""Crawl the Backrooms Wiki: pages, metadata and media.

Polite, resumable and conditional. Run from the repository root:

    uv run scripts/crawl.py --index
    uv run scripts/crawl.py --pages --media
"""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import mimetypes
import os
import re
import sqlite3
import sys
import time
from pathlib import Path

import httpx
from lxml import etree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wiki  # noqa: E402

UA = ("BackroomsWikiArchiver/1.0 "
      "(+https://github.com/Ryuzaki5100/Backrooms-lore-wikidot; archive project)")
DB_PATH = wiki.DATA / "wiki.sqlite"
SITEMAP = wiki.BASE + "/sitemap.xml"
MAX_MEDIA_BYTES = 200 * 1024 * 1024


class Limiter:
    def __init__(self, rps: float):
        self.interval = 1.0 / max(0.1, rps)
        self.next = 0.0
        self.lock = asyncio.Lock()

    async def wait(self):
        async with self.lock:
            now = time.monotonic()
            delay = self.next - now
            self.next = max(now, self.next) + self.interval
        if delay > 0:
            await asyncio.sleep(delay)


def db() -> sqlite3.Connection:
    con = sqlite3.connect(DB_PATH, timeout=60)
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("""
        CREATE TABLE IF NOT EXISTS pages (
            slug TEXT PRIMARY KEY,
            url TEXT NOT NULL,
            status TEXT DEFAULT 'pending',
            http_status INTEGER,
            title TEXT,
            type TEXT,
            bytes INTEGER,
            fetched_at TEXT,
            error TEXT
        )""")
    con.execute("""
        CREATE TABLE IF NOT EXISTS media (
            url TEXT PRIMARY KEY,
            page_slug TEXT,
            local TEXT,
            status TEXT DEFAULT 'pending',
            http_status INTEGER,
            content_type TEXT,
            bytes INTEGER,
            sha256 TEXT,
            error TEXT
        )""")
    con.execute("CREATE INDEX IF NOT EXISTS idx_media_status ON media(status)")
    con.commit()
    return con


def sitemap_urls(client: httpx.Client) -> list[str]:
    r = client.get(SITEMAP)
    r.raise_for_status()
    (wiki.DATA / "sitemap.xml").write_bytes(r.content)
    root = etree.fromstring(r.content)
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [x.text.strip() for x in root.findall(".//s:loc", ns) if x.text]
    out = []
    for u in locs:
        if not u.startswith(wiki.BASE):
            continue
        path = u[len(wiki.BASE):]
        if path.startswith("/forum/") or "/forum/" in path:
            continue
        if path.startswith("/system:") or path.startswith("/nav:"):
            # keep system pages in the archive; they are small and useful
            pass
        out.append(u)
    # dedupe, preserve order
    return list(dict.fromkeys(out))


def stock_pages(con: sqlite3.Connection, urls: list[str]) -> None:
    for u in urls:
        slug = wiki.slug_from_url(u)
        con.execute(
            "INSERT OR IGNORE INTO pages(slug,url,status) VALUES(?,?,'pending')",
            (slug, u),
        )
    con.commit()


async def fetch_page(
    client: httpx.AsyncClient, limiter: Limiter, sem: asyncio.Semaphore,
    con: sqlite3.Connection, slug: str, url: str, known: set[str], refresh: bool,
) -> tuple[str, str]:
    json_path = wiki.DATA / "pages" / f"{wiki.safe_name(slug)}.json"
    html_path = wiki.RAW / f"{wiki.safe_name(slug)}.html"

    if json_path.exists() and not refresh:
        return slug, "cached"

    async with sem:
        await limiter.wait()
        html_text = None
        status = None
        err = None
        for attempt in range(4):
            try:
                r = await client.get(url, follow_redirects=True)
                status = r.status_code
                if status == 200:
                    html_text = r.text
                    break
                if status in (429, 500, 502, 503, 504):
                    await asyncio.sleep(2 + attempt * 3)
                    continue
                break
            except Exception as e:  # network hiccup
                err = str(e)
                await asyncio.sleep(2 + attempt * 3)
        if html_text is None:
            con.execute(
                "UPDATE pages SET status=?, http_status=?, error=?, fetched_at=? WHERE slug=?",
                ("error", status, err, time.strftime("%Y-%m-%dT%H:%M:%S"), slug),
            )
            con.commit()
            return slug, f"error {status or err}"

        # A 200 from Wikidot that is a "page does not exist" is still a 200.
        if "The page does not exist" in html_text or "page does not exist" in html_text[:3000].lower():
            con.execute(
                "UPDATE pages SET status='missing', http_status=?, fetched_at=? WHERE slug=?",
                (status, time.strftime("%Y-%m-%dT%H:%M:%S"), slug),
            )
            con.commit()
            return slug, "missing"

        page = wiki.parse_page(html_text, url, known)
        page["fetched_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

        html_path.parent.mkdir(parents=True, exist_ok=True)
        html_path.write_text(html_text, encoding="utf-8")
        json_path.write_text(json.dumps(page, ensure_ascii=False), encoding="utf-8")

        con.execute(
            """UPDATE pages SET status='done', http_status=?, title=?, type=?,
               bytes=?, fetched_at=?, error=NULL WHERE slug=?""",
            (status, page["title"], page["type"], len(html_text),
             page["fetched_at"], slug),
        )
        for m in page["media"]:
            con.execute(
                "INSERT OR IGNORE INTO media(url,page_slug,local) VALUES(?,?,?)",
                (m["url"], slug, m["local"]),
            )
        con.commit()
        return slug, "ok"


async def crawl_pages(args, urls: list[str], con: sqlite3.Connection) -> None:
    known = {wiki.slug_from_url(u) for u in urls}
    limiter = Limiter(args.rps)
    sem = asyncio.Semaphore(args.concurrency)
    headers = {"User-Agent": UA, "Accept": "text/html,application/xhtml+xml"}
    limits = httpx.Limits(max_connections=args.concurrency + 2,
                          max_keepalive_connections=args.concurrency)
    async with httpx.AsyncClient(headers=headers, timeout=45, limits=limits,
                                 http2=False) as client:
        tasks = []
        for u in urls:
            slug = wiki.slug_from_url(u)
            tasks.append(fetch_page(client, limiter, sem, con, slug, u, known, args.refresh))
            if args.limit and len(tasks) >= args.limit:
                break
        done = 0
        for coro in asyncio.as_completed(tasks):
            slug, status = await coro
            done += 1
            if done % 25 == 0 or status.startswith("error"):
                print(f"[{done}/{len(tasks)}] {slug}: {status}", flush=True)


def load_pages(con: sqlite3.Connection) -> list[dict]:
    rows = con.execute("SELECT slug, url FROM pages WHERE status='done'").fetchall()
    return [{"slug": s, "url": u} for s, u in rows]


def sniff_ext(path: Path) -> str:
    try:
        head = path.read_bytes()[:16]
    except OSError:
        return ""
    if head.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if head.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if head.startswith((b"GIF87a", b"GIF89a")):
        return ".gif"
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        return ".webp"
    if head[4:12] in (b"ftypavif", b"ftypavis"):
        return ".avif"
    if head.startswith(b"%PDF"):
        return ".pdf"
    if head.startswith(b"ID3") or head[:2] in (b"\xff\xfb", b"\xff\xf3"):
        return ".mp3"
    if head[4:8] == b"ftyp":
        return ".mp4"
    if head.startswith(b"OggS"):
        return ".ogg"
    return ""


def guess_ext(url: str, content_type: str | None) -> str:
    if content_type:
        ct = content_type.split(";")[0].strip().lower()
        if ct in wiki.CONTENT_TYPES:
            return wiki.CONTENT_TYPES[ct]
        g = mimetypes.guess_extension(ct)
        if g:
            return g
    p = Path(httpx.URL(url).path)
    return p.suffix.lower()


async def download_media(
    client: httpx.AsyncClient, limiter: Limiter, sem: asyncio.Semaphore,
    con: sqlite3.Connection, row, args,
) -> str:
    url, page_slug, local = row
    if not local:
        return "skip"
    dest = wiki.ROOT / local
    if dest.exists() and dest.stat().st_size > 0:
        con.execute("UPDATE media SET status='done' WHERE url=?", (url,))
        con.commit()
        return "cached"

    async with sem:
        await limiter.wait()
        try:
            async with client.stream("GET", url) as r:
                if r.status_code != 200:
                    con.execute(
                        "UPDATE media SET status=?, http_status=?, error=? WHERE url=?",
                        ("error", r.status_code, "http", url),
                    )
                    con.commit()
                    return f"http {r.status_code}"
                ct = r.headers.get("content-type") or ""
                if ct.split(";")[0].strip().lower() in ("text/html", "application/xhtml+xml"):
                    con.execute(
                        "UPDATE media SET status='skip', http_status=?, error='html page' WHERE url=?",
                        (r.status_code, url),
                    )
                    con.commit()
                    return "skip html"
                ext = guess_ext(url, ct)
                if ext and not Path(local).suffix:
                    local = local + ext
                elif ext and Path(local).suffix.lower() in ("", ".bin"):
                    local = str(Path(local).with_suffix(ext))
                dest = wiki.ROOT / local
                if dest.exists() and dest.stat().st_size > 0:
                    con.execute("UPDATE media SET status='done', local=? WHERE url=?", (local, url))
                    con.commit()
                    return "cached"
                dest.parent.mkdir(parents=True, exist_ok=True)
                tmp = dest.with_suffix(dest.suffix + ".part")
                h = hashlib.sha256()
                n = 0
                with open(tmp, "wb") as f:
                    async for chunk in r.aiter_bytes(65536):
                        n += len(chunk)
                        if n > MAX_MEDIA_BYTES:
                            raise ValueError("too large")
                        h.update(chunk)
                        f.write(chunk)
                se = sniff_ext(tmp)
                cur = Path(local).suffix.lower()
                if se and cur not in (se, ".jpeg" if se == ".jpg" else se):
                    if cur in wiki.IMAGE_EXTS or cur in wiki.AUDIO_EXTS or cur in wiki.VIDEO_EXTS or not cur:
                        local = str(Path(local).with_suffix(se))
                        dest = wiki.ROOT / local
                        dest.parent.mkdir(parents=True, exist_ok=True)
                try:
                    tmp.replace(dest)
                except OSError:
                    if dest.exists():
                        try:
                            tmp.unlink()
                        except OSError:
                            pass
                    else:
                        raise
                con.execute(
                    """UPDATE media SET status='done', http_status=?, content_type=?,
                       bytes=?, sha256=?, local=?, error=NULL WHERE url=?""",
                    (r.status_code, ct, n, h.hexdigest(), local, url),
                )
                con.commit()
                return "ok"
        except Exception as e:
            try:
                if 'tmp' in locals() and tmp.exists():
                    tmp.unlink()
            except OSError:
                pass
            con.execute(
                "UPDATE media SET status='error', error=? WHERE url=?", (str(e)[:400], url)
            )
            con.commit()
            return f"error {e}"


async def crawl_media(args, con: sqlite3.Connection) -> None:
    rows = con.execute(
        """SELECT url,page_slug,local FROM media WHERE status!='done'
           ORDER BY CASE WHEN url LIKE '%backrooms-wiki%' OR url LIKE '%wdfiles.com%'
                         THEN 0 ELSE 1 END, page_slug"""
    ).fetchall()
    if args.limit:
        rows = rows[:args.limit]
    if not rows:
        print("media: nothing pending")
        return
    print(f"media: {len(rows)} files pending")
    headers = {"User-Agent": UA, "Referer": wiki.BASE + "/"}
    limits = httpx.Limits(max_connections=args.concurrency + 2,
                          max_keepalive_connections=args.concurrency)
    limiter = Limiter(args.rps)
    sem = asyncio.Semaphore(args.concurrency)
    async with httpx.AsyncClient(headers=headers, timeout=90, limits=limits,
                                 follow_redirects=True) as client:
        tasks = [download_media(client, limiter, sem, con, r, args) for r in rows]
        done = 0
        ok = err = 0
        for coro in asyncio.as_completed(tasks):
            status = await coro
            done += 1
            if status.startswith(("ok", "cached")):
                ok += 1
            else:
                err += 1
            if done % 100 == 0 or err and done % 20 == 0:
                print(f"[{done}/{len(tasks)}] ok={ok} err={err} last={status}", flush=True)


def finalize_media(con: sqlite3.Connection) -> None:
    """Write final local paths back into page JSON and rewrite content URLs."""
    mapping = {
        url: local for url, local in
        con.execute("SELECT url,local FROM media WHERE status='done' AND local IS NOT NULL")
    }
    files = list((wiki.DATA / "pages").glob("*.json"))
    n = 0
    for p in files:
        try:
            page = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        changed = False
        renames = {}
        for m in page.get("media", []):
            old = m.get("local")
            loc = mapping.get(m["url"])
            if loc and loc != old:
                if old:
                    renames[old] = loc
                m["local"] = loc
                changed = True
        if page.get("media"):
            page["content_html"] = wiki.rewrite_media_urls(page["content_html"], page, renames)
            p.write_text(json.dumps(page, ensure_ascii=False), encoding="utf-8")
            n += 1
    print(f"finalize: updated {n} page files")


def report(con: sqlite3.Connection) -> None:
    pages = con.execute("SELECT type, status, COUNT(*) FROM pages GROUP BY type,status").fetchall()
    media = con.execute("SELECT status, COUNT(*), COALESCE(SUM(bytes),0) FROM media GROUP BY status").fetchall()
    print("\n== pages ==")
    for t, s, n in sorted(pages, key=lambda x: (x[0] or "", x[1] or "")):
        print(f"{t or '?':12} {s or '?':8} {n}")
    print("\n== media ==")
    for s, n, b in sorted(media):
        print(f"{s:8} {n:7}  {b/1e6:.1f} MB")
    tot = con.execute("SELECT COUNT(*) FROM pages").fetchone()[0]
    done = con.execute("SELECT COUNT(*) FROM pages WHERE status='done'").fetchone()[0]
    print(f"\npages catalogued: {tot}, fetched: {done}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", action="store_true", help="only build the sitemap index")
    ap.add_argument("--pages", action="store_true")
    ap.add_argument("--media", action="store_true")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--finalize", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--rps", type=float, default=3.0)
    ap.add_argument("--concurrency", type=int, default=4)
    args = ap.parse_args()

    wiki.DATA.mkdir(parents=True, exist_ok=True)
    wiki.RAW.mkdir(parents=True, exist_ok=True)
    con = db()

    with httpx.Client(headers={"User-Agent": UA}, timeout=60, follow_redirects=True) as c:
        urls = sitemap_urls(c)
    print(f"sitemap: {len(urls)} non-forum pages")
    stock_pages(con, urls)

    if args.index:
        by_prefix = {}
        for u in urls:
            slug = wiki.slug_from_url(u)
            key = slug.split(":")[0] if ":" in slug else slug.split("-")[0]
            by_prefix[key] = by_prefix.get(key, 0) + 1
        print("top URL prefixes:", sorted(by_prefix.items(), key=lambda x: -x[1])[:20])
        report(con)
        return

    if args.finalize or args.index:
        do_pages = do_media = False
    else:
        do_pages = args.pages or not (args.pages or args.media)
        do_media = args.media or not (args.pages or args.media)

    if do_pages:
        asyncio.run(crawl_pages(args, urls, con))
    if do_media:
        asyncio.run(crawl_media(args, con))
    if args.finalize or do_media:
        finalize_media(con)
    report(con)


if __name__ == "__main__":
    main()
