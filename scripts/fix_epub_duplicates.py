#!/usr/bin/env python3
"""Repair duplicate/case-colliding EPUB entries, missing manifest items and SVG ids."""
from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path


def fix(epub: Path) -> bool:
    tmp = epub.with_suffix(".tmp")
    changed = False
    with zipfile.ZipFile(epub) as zin:
        names = zin.namelist()
        lower = {}
        renames = {}
        entries = []
        for info in zin.infolist():
            name = info.filename
            key = name.casefold()
            data = zin.read(name)
            if key in lower:
                p = Path(name)
                n = 2
                while str(p.with_name(f"{p.stem}-{n}{p.suffix}")).casefold() in lower:
                    n += 1
                new = str(p.with_name(f"{p.stem}-{n}{p.suffix}"))
                renames[name.split("OEBPS/", 1)[-1]] = new.split("OEBPS/", 1)[-1]
                name = new
                key = name.casefold()
                changed = True
            lower[key] = name
            if name.endswith(".svg"):
                text = data.decode("utf-8", "replace")
                def sid(m):
                    v = re.sub(r"[^A-Za-z0-9_.-]", "_", m.group(2))
                    if not re.match(r"^[A-Za-z_]", v):
                        v = "id_" + v
                    return m.group(1) + v + m.group(3)
                new_text = re.sub(r'(id=")([^"]*)(")', sid, text)
                if new_text != text:
                    data = new_text.encode("utf-8")
                    changed = True
            entries.append((name, data))

    # missing manifest items
    present = {name for name, _ in entries}
    fixed_entries = []
    for name, data in entries:
        if name.endswith(".opf"):
            text = data.decode("utf-8")
            for m in re.finditer(r'<item\b[^>]*href="([^"]+)"', text):
                href = m.group(1)
                if "OEBPS/" + href not in present:
                    src = Path(__file__).resolve().parent.parent / href
                    if src.exists():
                        fixed_entries.append(("OEBPS/" + href, src.read_bytes()))
                        present.add("OEBPS/" + href)
                        changed = True
            for old, new in renames.items():
                text = text.replace(old, new)

            data = text.encode("utf-8")
        elif name.endswith(".xhtml"):
            text = data.decode("utf-8")
            for old, new in renames.items():
                text = text.replace(old, new)
            data = text.encode("utf-8")
        fixed_entries.append((name, data))

    if not changed:
        if tmp.exists():
            tmp.unlink()
        return False
    with zipfile.ZipFile(tmp, "w") as zout:
        for name, data in fixed_entries:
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
