#!/usr/bin/env python3
"""Repair SVG entries in built EPUBs that were mis-detected as raster images."""
from __future__ import annotations

import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wiki  # noqa: E402

PLACEHOLDER = (b'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="16">'
               b'<rect width="24" height="16" fill="#221e14"/></svg>')


def fix(epub: Path) -> bool:
    tmp = epub.with_suffix(".tmp")
    changed = False
    with zipfile.ZipFile(epub) as zin, zipfile.ZipFile(tmp, "w") as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename.lower().endswith(".svg"):
                head = data.lstrip(b"\xef\xbb\xbf \t\r\n")
                if not head.startswith(b"<"):
                    src = wiki.ROOT / info.filename.split("OEBPS/", 1)[-1]
                    if src.exists():
                        alt = src.read_bytes().lstrip(b"\xef\xbb\xbf \t\r\n")
                        data = alt if alt.startswith(b"<") and b"<svg" in alt[:2000].lower() else PLACEHOLDER
                    else:
                        data = PLACEHOLDER
                    changed = True
            zout.writestr(info, data)
    if changed:
        tmp.replace(epub)
    else:
        tmp.unlink()
    return changed


def main() -> None:
    for name in sys.argv[1:]:
        p = Path(name)
        print(p.name, "patched" if fix(p) else "ok")


if __name__ == "__main__":
    main()
