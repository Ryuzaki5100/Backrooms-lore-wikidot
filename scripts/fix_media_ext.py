#!/usr/bin/env python3
"""Normalise media file extensions by content sniffing, then refresh page JSON."""
from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import crawl  # noqa: E402
import wiki  # noqa: E402


def main() -> None:
    con = sqlite3.connect(wiki.DATA / "wiki.sqlite", timeout=60)
    rows = con.execute(
        "SELECT url,local FROM media WHERE status='done' AND local IS NOT NULL"
    ).fetchall()
    n = 0
    for url, local in rows:
        p = wiki.ROOT / local
        if not p.exists():
            continue
        se = crawl.sniff_ext(p)
        cur = p.suffix.lower()
        if not se:
            continue
        if cur in (se, ".jpeg" if se == ".jpg" else se):
            continue
        if cur not in (wiki.IMAGE_EXTS | wiki.AUDIO_EXTS | wiki.VIDEO_EXTS | {""}):
            continue
        new = p.with_suffix(se)
        if new.exists() and new != p:
            # keep the first; point the record at the existing file
            local = new.relative_to(wiki.ROOT).as_posix()
        else:
            p.rename(new)
            local = new.relative_to(wiki.ROOT).as_posix()
        con.execute("UPDATE media SET local=? WHERE url=?", (local, url))
        n += 1
    con.commit()
    print(f"renamed {n} media files")
    crawl.finalize_media(con)


if __name__ == "__main__":
    main()
