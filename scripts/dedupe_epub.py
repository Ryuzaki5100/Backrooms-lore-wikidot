#!/usr/bin/env python3
"""Remove case-insensitive duplicate ZIP entries, pointing references at one copy."""
from __future__ import annotations

import sys
import zipfile
from pathlib import Path


def fix(epub: Path) -> bool:
    tmp = epub.with_suffix(".tmp")
    with zipfile.ZipFile(epub) as zin:
        entries = [(i.filename, zin.read(i.filename)) for i in zin.infolist()]
    groups = {}
    for name, data in entries:
        groups.setdefault(name.casefold(), []).append((name, data))
    keep = {}
    repl = {}
    for key, items in groups.items():
        # prefer the all-lowercase path, then the first
        items.sort(key=lambda x: (x[0] != x[0].lower(), x[0]))
        canon = items[0][0]
        keep[canon] = items[0][1]
        for name, _ in items[1:]:
            repl[name.split("OEBPS/", 1)[-1]] = canon.split("OEBPS/", 1)[-1]
    if not repl:
        return False
    with zipfile.ZipFile(tmp, "w") as zout:
        for name, data in entries:
            if name not in keep:
                continue
            if name.endswith(".xhtml") or name.endswith(".opf"):
                text = data.decode("utf-8")
                for old, new in repl.items():
                    text = text.replace(old, new)
                data = text.encode("utf-8")
            info = zipfile.ZipInfo(name)
            info.compress_type = zipfile.ZIP_STORED if name.startswith("OEBPS/media/") else zipfile.ZIP_DEFLATED
            zout.writestr(info, data)
    tmp.replace(epub)
    return True


def main() -> None:
    for name in sys.argv[1:]:
        p = Path(name)
        print(p.name, "patched" if fix(p) else "ok")


if __name__ == "__main__":
    main()
