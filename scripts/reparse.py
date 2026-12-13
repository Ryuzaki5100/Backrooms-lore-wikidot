#!/usr/bin/env python3
"""Re-parse saved raw HTML with the current parser (no network)."""
from __future__ import annotations

import json
import sqlite3
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wiki  # noqa: E402


def main() -> None:
    con = sqlite3.connect(wiki.DATA / "wiki.sqlite", timeout=60)
    con.execute("PRAGMA journal_mode=WAL")
    rows = con.execute("SELECT slug,url FROM pages").fetchall()
    known = {s for s, _ in rows}
    n = media = 0
    for slug, url in rows:
        raw = wiki.RAW / f"{wiki.safe_name(slug)}.html"
        if not raw.exists():
            continue
        try:
            page = wiki.parse_page(raw.read_text(encoding="utf-8", errors="replace"), url, known)
        except Exception as e:
            print("ERR", slug, e)
            continue
        page["fetched_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        out = wiki.DATA / "pages" / f"{wiki.safe_name(slug)}.json"
        tmp = out.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(page, ensure_ascii=False), encoding="utf-8")
        tmp.replace(out)
        con.execute(
            """UPDATE pages SET status='done', title=?, type=?, bytes=?,
               fetched_at=?, error=NULL WHERE slug=?""",
            (page["title"], page["type"], raw.stat().st_size, page["fetched_at"], slug),
        )
        for m in page["media"]:
            con.execute(
                "INSERT OR IGNORE INTO media(url,page_slug,local) VALUES(?,?,?)",
                (m["url"], slug, m["local"]),
            )
            media += 1
        n += 1
        if n % 250 == 0:
            con.commit()
            print(f"reparsed {n}", flush=True)
    con.commit()
    print(f"reparsed {n} pages, {media} media refs")


if __name__ == "__main__":
    main()
