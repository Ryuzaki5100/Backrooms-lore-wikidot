#!/usr/bin/env python3
"""Strip leftover Wikidot placeholders and CSS/code dumps from EPUB XHTML text."""
from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

CODE_P = re.compile(
    r"<p>[^<]*(?:@import|:root\s*\{|@media only|function\s*\(|--[a-zA-Z-]+\s*:)[^<]*</p>",
    re.S,
)
PLACEHOLDER = re.compile(r"\{\$[^\s<]*")


def fix(epub: Path) -> bool:
    tmp = epub.with_suffix(".tmp")
    changed = False
    with zipfile.ZipFile(epub) as zin, zipfile.ZipFile(tmp, "w") as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename.endswith(".xhtml"):
                text = data.decode("utf-8")
                new = PLACEHOLDER.sub("", text)
                new = CODE_P.sub("", new)
                if new != text:
                    data = new.encode("utf-8")
                    changed = True
            zout.writestr(info, data)
    if changed:
        tmp.replace(epub)
    elif tmp.exists():
        tmp.unlink()
    return changed


def main() -> None:
    for name in sys.argv[1:]:
        p = Path(name)
        print(p.name, "patched" if fix(p) else "ok")


if __name__ == "__main__":
    main()
