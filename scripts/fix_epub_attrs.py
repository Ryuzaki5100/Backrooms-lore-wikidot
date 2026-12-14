#!/usr/bin/env python3
"""Strip attributes that leak remote resources or broken ARIA references from built EPUBs."""
from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

ATTR = re.compile(r'\s(?:srcset|sizes|imagesrcset|aria-[a-zA-Z-]+|role|tabindex)="[^"]*"')


def fix(epub: Path) -> bool:
    tmp = epub.with_suffix(".tmp")
    changed = False
    with zipfile.ZipFile(epub) as zin, zipfile.ZipFile(tmp, "w") as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename.lower().endswith(".svg"):
                text = data.decode("utf-8", "replace")
                new = re.sub(r"<!DOCTYPE[^>]*>", "", text, flags=re.I)
                if new != text:
                    data = new.encode("utf-8")
                    changed = True
            if info.filename.endswith(".xhtml"):
                text = data.decode("utf-8")
                new = ATTR.sub("", text)
                new = re.sub(r'<a\b[^>]*href="(?:data:|[^"]*%(?![0-9A-Fa-f]{2}))[^"]*"[^>]*>(.*?)</a>', r'\1', new, flags=re.S)
                new = re.sub(r'href="([^"]*?)#{2,}"', r'href="\1"', new)
                if new != text:
                    data = new.encode("utf-8")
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
