#!/usr/bin/env python3
"""Generate ATTRIBUTION.md from the archived pages."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wiki  # noqa: E402


def main() -> None:
    pages = []
    for f in sorted((wiki.DATA / "pages").glob("*.json")):
        try:
            pages.append(json.loads(f.read_text(encoding="utf-8")))
        except Exception:
            pass
    lines = [
        "# Attribution",
        "",
        "This archive is a derivative work of the Backrooms Wiki",
        "(<https://backrooms-wiki.wikidot.com>). Page text is licensed under",
        "Creative Commons Attribution-ShareAlike 3.0 unless the page states",
        "otherwise. Images and other media keep the license recorded on their",
        "source page; see the credits and license box for each entry.",
        "",
        "Each entry below lists its source URL and the author/credit text found",
        "on the page. Where a page's license box names a different license, that",
        "notice is reproduced here and takes precedence for that page.",
        "",
        "## Pages",
        "",
    ]
    for p in pages:
        lines.append(f"### {p['title']}")
        lines.append("")
        lines.append(f"- Source: <{p['url']}>")
        if p.get("rating") is not None:
            lines.append(f"- Rating at snapshot: {p['rating']:+d}")
        if p.get("tags"):
            lines.append(f"- Tags: {', '.join(p['tags'])}")
        credits = (p.get("credits") or "").strip()
        if credits:
            lines.append(f"- Credits: {credits[:1200]}")
        lic = (p.get("license") or "").strip()
        if lic:
            lines.append(f"- License box: {lic[:1200]}")
        media = p.get("media", [])
        if media:
            lines.append("- Media:")
            for m in media[:30]:
                lines.append(f"  - <{m['url']}>")
            if len(media) > 30:
                lines.append(f"  - …and {len(media) - 30} more")
        lines.append("")
    (wiki.ROOT / "ATTRIBUTION.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote ATTRIBUTION.md for {len(pages)} pages")


if __name__ == "__main__":
    main()
