#!/usr/bin/env python3
"""Verify the archive, vault and EPUBs; write a human-readable report."""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wiki  # noqa: E402

REPORT = []


def line(s=""):
    REPORT.append(s)
    print(s)


def load_pages():
    out = []
    for f in sorted((wiki.DATA / "pages").glob("*.json")):
        try:
            out.append(json.loads(f.read_text(encoding="utf-8")))
        except Exception as e:
            line(f"BAD JSON {f.name}: {e}")
    return out


def main() -> None:
    pages = load_pages()
    line("# Archive Verification")
    line()
    line(f"pages parsed: {len(pages)}")

    names = {}
    dup = 0
    for p in pages:
        n = wiki.safe_name(p["slug"])
        if n in names:
            dup += 1
            line(f"DUPLICATE safe name: {p['slug']} vs {names[n]}")
        names[n] = p["slug"]
    line(f"duplicate filenames: {dup}")

    empty = [p["slug"] for p in pages if len(p.get("text", "")) < 5]
    line(f"pages with almost no text: {len(empty)}")
    for s in empty[:20]:
        line(f"  - {s}")

    known = {p["slug"] for p in pages}
    unresolved = {}
    for p in pages:
        for ln in p.get("links", []):
            if ln.get("internal") and ln.get("target") and ln["target"] not in known:
                unresolved.setdefault(ln["target"], 0)
                unresolved[ln["target"]] += 1
    line(f"unresolved internal link targets: {len(unresolved)}")
    for t, n in sorted(unresolved.items(), key=lambda x: -x[1])[:20]:
        line(f"  - {t} ({n})")

    missing_media = 0
    total_media = 0
    for p in pages:
        for m in p.get("media", []):
            total_media += 1
            local = m.get("local") or ""
            if local.startswith("media/") and not (wiki.ROOT / local).exists():
                missing_media += 1
    line(f"media references: {total_media}, missing on disk: {missing_media}")

    notes = list(wiki.ROOT.glob("Levels/*.md")) + list(wiki.ROOT.glob("Entities/*.md")) + \
            list(wiki.ROOT.glob("Objects/*.md")) + list(wiki.ROOT.glob("Phenomena/*.md")) + \
            list(wiki.ROOT.glob("Tales/*.md")) + list(wiki.ROOT.glob("Canons/*.md")) + \
            list(wiki.ROOT.glob("Hubs/*.md")) + list(wiki.ROOT.glob("Meta/*.md"))
    line(f"vault notes: {len(notes)}")
    bad_names = [str(n) for n in notes if re.search(r'[\\:*?"<>|]', n.name)]
    line(f"invalid vault filenames: {len(bad_names)}")
    for n in bad_names[:10]:
        line(f"  - {n}")

    epubs = sorted((wiki.ROOT / "exports").glob("*.epub"))
    line(f"EPUBs: {len(epubs)}")
    for e in epubs:
        line(f"  - {e.name}: {e.stat().st_size / 1e6:.1f} MB")
        try:
            with zipfile.ZipFile(e) as z:
                bad = z.testzip()
                if bad:
                    line(f"    BROKEN ZIP MEMBER: {bad}")
                if "mimetype" not in z.namelist():
                    line("    missing mimetype")
        except Exception as ex:
            line(f"    ZIP ERROR: {ex}")

    line()
    line("## epubcheck")
    for e in epubs:
        try:
            r = subprocess.run(["epubcheck", str(e)], capture_output=True, text=True, timeout=300)
            tail = (r.stdout + r.stderr).strip().splitlines()
            summary = [l for l in tail if re.search(r"(ERROR|WARNING|FATAL|Check finished|No errors)", l, re.I)]
            line(f"### {e.name} (exit {r.returncode})")
            for l in summary[-12:]:
                line("  " + l)
        except FileNotFoundError:
            line("epubcheck not installed")
            break
        except subprocess.TimeoutExpired:
            line(f"{e.name}: epubcheck timed out")

    (wiki.DATA / "verification.md").write_text("\n".join(REPORT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
