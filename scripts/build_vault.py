#!/usr/bin/env python3
"""Build the Obsidian vault from normalized page JSON."""
from __future__ import annotations

import json
import math
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wiki  # noqa: E402
from mdconvert import html_to_markdown  # noqa: E402

TYPE_DIR = {
    "Levels": "Levels", "Entities": "Entities", "Objects": "Objects",
    "Phenomena": "Phenomena", "Tales": "Tales", "Canons": "Canons",
    "Hubs": "Hubs", "Meta": "Meta",
}

CLASS_COLORS = {
    "0": "safe", "1": "safe", "2": "unstable", "3": "unstable",
    "4": "danger", "5": "danger", "deadzone": "dead", "variable": "variable",
}


def yaml_val(v) -> str:
    return json.dumps(v, ensure_ascii=False)


def load_pages() -> list[dict]:
    pages = []
    for f in sorted((wiki.DATA / "pages").glob("*.json")):
        try:
            pages.append(json.loads(f.read_text(encoding="utf-8")))
        except Exception:
            pass
    return pages


def clean_excerpt(s: str) -> str:
    s = re.sub(r"\s*\(\d+ words\)\s*$", "", s or "").strip()
    return s


def level_class(page: dict) -> str:
    for t in page.get("tags", []):
        m = re.fullmatch(r"sd-class-(.+)", t)
        if m:
            return "Class " + m.group(1).replace("-", " ").title()
    for k, v in page.get("infobox", {}).items():
        if "class" in k.lower() or "difficulty" in k.lower():
            return v
    return ""


def demote_headings(md: str) -> str:
    out = []
    in_fence = False
    for line in md.splitlines():
        if line.startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if not in_fence and re.match(r"^#{1,5}\s", line):
            line = "#" + line
        out.append(line)
    return "\n".join(out)


def entry_card(page: dict, cls: str) -> str:
    bits = [f"**Type:** {page['type'][:-1] if page['type'].endswith('s') else page['type']}"]
    if cls:
        bits.append(f"**{cls}**")
    if page.get("rating") is not None:
        bits.append(f"**Rating:** {page['rating']:+d}")
    lines = [f"> [!abstract] {page['title']}"]
    lines.append("> " + " · ".join(bits))
    meta = []
    if page.get("updated"):
        meta.append(f"Updated {page['updated'].split(' ')[0]} {page['updated'].split(' ')[1]} {page['updated'].split(' ')[2]}")
    if page.get("revision"):
        meta.append(f"rev {page['revision']}")
    if page.get("word_count"):
        meta.append(f"{max(1, round(page['word_count'] / 220))} min read")
    if meta:
        lines.append("> " + " · ".join(meta))
    if page.get("tags"):
        shown = [t for t in page["tags"] if not t.startswith(("_", "sd-class-"))]
        tagtxt = " · ".join(f"`{t}`" for t in shown[:14])
        lines.append(f"> **Tags:** {tagtxt}")
    lines.append(f"> **Source:** [wikidot]({page['url']})")
    return "\n".join(lines)


def note_body(page: dict, link_map: dict[str, str]) -> str:
    md = html_to_markdown(page, link_map)
    md = demote_headings(md).strip()
    cls = level_class(page)
    parts = [f"# {page['title']}", "", entry_card(page, cls), ""]
    ex = clean_excerpt(page.get("excerpt", ""))
    if ex:
        parts += [f"> *{ex}*", ""]
    parts.append(md)
    if page.get("credits"):
        parts += ["", "<details>", "<summary>Credits & license</summary>", "",
                  page["credits"][:4000], "", "</details>"]
    lic = (page.get("license") or "").strip()
    if lic:
        parts += ["", "<details>", "<summary>Source & license</summary>", "",
                  lic[:2500], "", "</details>"]
    parts += ["", f"---", f"[View this page on the Backrooms Wiki]({page['url']})", ""]
    return "\n".join(parts)


def frontmatter(page: dict) -> str:
    cls = level_class(page)
    aliases = [page["title"]]
    if page["slug"] not in aliases:
        aliases.append(page["slug"])
    lines = ["---"]
    lines.append(f"title: {yaml_val(page['title'])}")
    lines.append(f"slug: {yaml_val(page['slug'])}")
    lines.append(f"source_url: {yaml_val(page['url'])}")
    lines.append(f"type: {yaml_val(page['type'])}")
    lines.append(f"wiki_tags: {yaml_val(page.get('tags', []))}")
    if page.get("rating") is not None:
        lines.append(f"rating: {page['rating']}")
    if page.get("revision"):
        lines.append(f"revision: {page['revision']}")
    if page.get("updated"):
        lines.append(f"updated: {yaml_val(page['updated'])}")
    if cls:
        lines.append(f"level_class: {yaml_val(cls)}")
    lines.append(f"word_count: {page.get('word_count', 0)}")
    first_img = next((m.get("local") for m in page.get("media", [])
                      if m.get("kind") == "image" and (m.get("local") or "").startswith("media/")), None)
    if first_img:
        lines.append(f"image: {yaml_val(first_img)}")
    lines.append(f"aliases: {yaml_val(aliases)}")
    lines.append("---")
    return "\n".join(lines)


def write_notes(pages: list[dict], link_map: dict[str, str]) -> dict:
    stats = {"notes": 0, "words": 0, "media": 0, "links": 0}
    for page in pages:
        folder = TYPE_DIR.get(page["type"], "Meta")
        path = wiki.ROOT / folder / f"{wiki.safe_name(page['slug'])}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(frontmatter(page) + "\n\n" + note_body(page, link_map), encoding="utf-8")
        stats["notes"] += 1
        stats["words"] += page.get("word_count", 0)
        stats["media"] += len(page.get("media", []))
        stats["links"] += len(page.get("links", []))
    return stats


def level_number(slug: str) -> tuple[int, float, str]:
    m = re.search(r"level-(-?\d+)(?:-(\d+))?", slug, re.I)
    if not m:
        return (1, 0.0, slug)
    whole = int(m.group(1))
    frac = int(m.group(2)) if m.group(2) else 0
    # negative and sublevel ordering: -1, -0.5, 0, 0.5, 1 ...
    num = whole + (frac / 100.0 if whole >= 0 else -frac / 100.0)
    return (0, num, slug)


def natural(slug: str) -> tuple:
    return tuple(int(x) if x.isdigit() else x for x in re.split(r"(\d+)", slug))


def table(rows: list[str], header: str) -> str:
    return header + "\n" + "\n".join(rows) + "\n"


def sort_entries(pages: list[dict]) -> list[dict]:
    if any(p["type"] == "Levels" for p in pages):
        return sorted(pages, key=lambda p: level_number(p["slug"]))
    return sorted(pages, key=lambda p: natural(p["title"].lower()))


def make_indexes(pages: list[dict], link_map: dict[str, str]) -> dict:
    by_type: dict[str, list[dict]] = {}
    for p in pages:
        by_type.setdefault(p["type"], []).append(p)

    title = {
        "Levels": ("Levels of the Backrooms", "Every documented level, ordered by number."),
        "Entities": ("Entities", "The things that live between the walls."),
        "Objects": ("Objects", "Useful, dangerous and unexplained items."),
        "Phenomena": ("Phenomena", "Laws of a reality that should not exist."),
        "Tales": ("Tales", "Stories from wanderers who did not make it back unchanged."),
        "Canons": ("Canons", "Self-contained continuities and reading orders."),
        "Hubs": ("Hubs", "Guides, lists and community portals."),
        "Meta": ("Meta & Apocrypha", "Author pages, components, themes, fragments and archived drafts."),
    }
    written = {}
    for typ, items in by_type.items():
        folder = TYPE_DIR.get(typ, "Meta")
        if typ == "Levels":
            rows = []
            for p in sorted(items, key=lambda p: level_number(p["slug"])):
                cls = level_class(p)
                rows.append(
                    f"| {p['slug'].replace('level-', '')} | [[{link_map[p['slug']]}|{p['title'].replace('|', '/')}]] "
                    f"| {cls.replace('|', '/')} | {p.get('rating') if p.get('rating') is not None else ''} |"
                )
            body = table(rows, "| # | Entry | Class | Rating |\n|---|---|---|---|")
        elif typ in ("Entities",):
            rows = [f"| {p['slug'].replace('entity-', '')} | [[{link_map[p['slug']]}|{p['title'].replace('|', '/')}]] | {p.get('rating', '') or ''} |" for p in sorted(items, key=lambda p: natural(p["slug"]))]
            body = table(rows, "| # | Entry | Rating |\n|---|---|---|")
        elif typ in ("Objects", "Phenomena"):
            rows = [f"| [[{link_map[p['slug']]}|{p['title'].replace('|', '/')}]] | {p.get('rating', '') or ''} | {', '.join('`'+t+'`' for t in p.get('tags', [])[:4])} |" for p in sorted(items, key=lambda p: natural(p["title"].lower()))]
            body = table(rows, "| Entry | Rating | Tags |\n|---|---|---|")
        else:
            rows = [f"| [[{link_map[p['slug']]}|{p['title'].replace('|', '/')}]] | {p.get('rating', '') or ''} |" for p in sorted(items, key=lambda p: natural(p["title"].lower()))]
            body = table(rows, "| Entry | Rating |\n|---|---|")
        h, sub = title.get(typ, (typ, ""))
        md = f"# {h}\n\n{sub}\n\n{body}\n"
        out = wiki.ROOT / "_index" / f"{folder}.md"
        out.write_text(md, encoding="utf-8")
        written[typ] = out
    return written


def make_tags(pages: list[dict], link_map: dict[str, str]) -> None:
    tags: dict[str, list[dict]] = {}
    for p in pages:
        for t in p.get("tags", []):
            tags.setdefault(t, []).append(p)
    lines = ["# Tag Index", "", f"{len(tags)} tags across {len(pages)} pages.", ""]
    for t in sorted(tags):
        ps = sorted(tags[t], key=lambda p: natural(p["title"].lower()))
        anchor = re.sub(r"[^\w\- ]", "", t).strip().replace(" ", "-").lower() or "tag"
        lines.append(f"## {t}")
        lines.append("")
        lines.append(" · ".join(f"[[{link_map[p['slug']]}|{p['title'].replace('|', '/')}]]" for p in ps[:80]))
        if len(ps) > 80:
            lines.append(f"*…and {len(ps) - 80} more*")
        lines.append("")
    (wiki.ROOT / "_index" / "Tags.md").write_text("\n".join(lines), encoding="utf-8")


def make_home(pages: list[dict], link_map: dict[str, str], stats: dict) -> None:
    top = sorted([p for p in pages if p.get("rating") is not None and p["type"] in ("Levels", "Entities", "Tales")], key=lambda p: -p["rating"])[:12]
    by_type = {}
    for p in pages:
        by_type.setdefault(p["type"], []).append(p)
    canon_hubs = [p for p in by_type.get("Canons", [])][:10]
    md = f"""<div class="br-hero">

# THE BACKROOMS

### A wanderer's field guide to the places between reality

**{stats['notes']:,} pages** · **{stats['words']:,} words** · **{stats['media']:,} images and files**

</div>

> [!warning] You have been here before
> This vault is an offline, fully linked mirror of the Backrooms Wiki. Every entry keeps its
> original cross-references, images, tags, rating and source link. Start with the primer,
> then follow the links wherever they take you.

## Start here

- [[_index/Reading Paths|Reading paths — where to begin]]
- [[_index/Levels|All levels, ordered by number]]
- [[_index/Entities|All entities]]
- [[_index/Objects|All objects]]
- [[_index/Phenomena|All phenomena]]
- [[_index/Tales|All tales]]
- [[_index/Canons|All canons]]
- [[_index/Hubs|Hubs and guides]]
- [[_index/Tags|Tag index]]
- [[_index/A-Z|A–Z of everything]]
- [[_index/Archive Report|Archive report]]
- [[_index/Source Map|Wikidot slug → note map]]

## Highest-rated entries

""" + "\n".join(f"- [[{link_map[p['slug']]}|{p['title']}]] — {p['rating']:+d} · *{p['type'][:-1]}*" for p in top) + """

## Canon trails

""" + ("\n".join(f"- [[{link_map[p['slug']]}|{p['title']}]]" for p in canon_hubs) if canon_hubs else "*Canon pages will appear after the crawl.*") + """

## A note on names

Filenames use the original Wikidot slug. Namespaced pages (`theme:`, `fragment:`,
`archived:`) have the colon replaced by a hyphen, but their title and original slug are
preserved in the note properties and the source link.
"""
    (wiki.ROOT / "Home.md").write_text(md, encoding="utf-8")


def make_az(pages: list[dict], link_map: dict[str, str]) -> None:
    out = ["# A–Z Index", ""]
    groups: dict[str, list[dict]] = {}
    for p in pages:
        key = re.sub(r"^(the|a|an)\s+", "", p["title"], flags=re.I)[:1].upper()
        key = key if key.isalpha() else "#"
        groups.setdefault(key, []).append(p)
    for key in sorted(groups):
        out.append(f"## {key}")
        out.append("")
        for p in sorted(groups[key], key=lambda p: natural(p["title"].lower())):
            out.append(f"- [[{link_map[p['slug']]}|{p['title'].replace('|', '/')}]]")
        out.append("")
    (wiki.ROOT / "_index" / "A-Z.md").write_text("\n".join(out), encoding="utf-8")


def make_reading_paths(pages: list[dict], link_map: dict[str, str]) -> None:
    by_slug = {p["slug"]: p for p in pages}
    def link(slug, fallback=None):
        if slug not in by_slug:
            return None
        p = by_slug[slug]
        return f"- [[{link_map[slug]}|{p['title']}]]"
    paths = {
        "First steps": ["level-0", "level-1", "level-2", "level-3", "level-4", "level-5", "the-m-e-g", "object-1", "entity-1"],
        "Survival kit": ["object-1", "object-2", "entity-1", "entity-2", "the-m-e-g", "b-n-t-g"],
        "The deep end": [p["slug"] for p in sorted([p for p in pages if p["type"] == "Levels" and p.get("rating") is not None], key=lambda p: -p["rating"])[:15]],
        "Best tales": [p["slug"] for p in sorted([p for p in pages if p["type"] == "Tales" and p.get("rating") is not None], key=lambda p: -p["rating"])[:15]],
        "Best entities": [p["slug"] for p in sorted([p for p in pages if p["type"] == "Entities" and p.get("rating") is not None], key=lambda p: -p["rating"])[:15]],
    }
    out = ["# Reading Paths", "", "Suggested routes through the archive. Follow the links; the Backrooms does not have a map.", ""]
    for name, slugs in paths.items():
        out.append(f"## {name}")
        out.append("")
        for s in slugs:
            line = link(s)
            if line:
                out.append(line)
        out.append("")
    canons = [p for p in pages if p["type"] == "Canons"]
    if canons:
        out.append("## Canon trails")
        out.append("")
        for p in sorted(canons, key=lambda p: natural(p["title"].lower()))[:30]:
            out.append(f"- [[{link_map[p['slug']]}|{p['title']}]]")
    (wiki.ROOT / "_index" / "Reading Paths.md").write_text("\n".join(out), encoding="utf-8")


def make_source_map(pages: list[dict], link_map: dict[str, str]) -> None:
    out = ["# Source Map", "",
           "Every archived page, its vault note, and its original Wikidot URL.", "",
           "| Wikidot slug | Vault note | Source |", "|---|---|---|"]
    for p in sorted(pages, key=lambda p: p["slug"]):
        out.append(f"| `{p['slug']}` | [[{link_map[p['slug']]}]] | [link]({p['url']}) |")
    (wiki.ROOT / "_index" / "Source Map.md").write_text("\n".join(out) + "\n", encoding="utf-8")


def make_report(pages: list[dict], stats: dict, broken: list[dict]) -> None:
    media_bytes = 0
    for root, _, files in __import__("os").walk(wiki.MEDIA):
        for f in files:
            try:
                media_bytes += (Path(root) / f).stat().st_size
            except OSError:
                pass
    md = f"""# Archive Report

Built {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}

| Metric | Value |
|---|---|
| Pages archived | {stats['notes']:,} |
| Words | {stats['words']:,} |
| Media references | {stats['media']:,} |
| Internal links | {stats['links']:,} |
| Media on disk | {media_bytes / 1e6:.1f} MB |
| Unresolved internal links | {len(broken):,} |

## Unresolved links

These point at pages that were not in the sitemap (deleted, renamed, or external
namespaces). They are kept as external Wikidot links in the notes.

"""
    for b in broken[:500]:
        md += f"- `{b['src']}` → `{b['target']}` ({b['href']})\n"
    if len(broken) > 500:
        md += f"\n*…and {len(broken) - 500} more; see `data/broken_links.json`.*\n"
    (wiki.ROOT / "_index" / "Archive Report.md").write_text(md, encoding="utf-8")


def write_obsidian_config() -> None:
    cfg = wiki.ROOT / ".obsidian"
    cfg.mkdir(exist_ok=True)
    (cfg / "app.json").write_text(json.dumps({
        "attachmentFolderPath": "media",
        "alwaysUpdateLinks": True,
        "newFileLocation": "folder",
        "newFileFolderPath": "Hubs",
        "showUnsupportedFiles": False,
        "promptDelete": True,
    }, indent=2), encoding="utf-8")
    (cfg / "appearance.json").write_text(json.dumps({
        "accentColor": "#e8c547",
        "cssTheme": "",
        "enabledCssSnippets": ["backrooms"],
        "baseFontSize": 17,
    }, indent=2), encoding="utf-8")
    (cfg / "graph.json").write_text(json.dumps({
        "collapse-filter": False,
        "search": "",
        "showTags": True,
        "showAttachments": False,
        "hideUnresolved": True,
        "showOrphans": True,
        "showArrow": False,
        "textFadeMultiplier": 0,
        "nodeSizeMultiplier": 1,
        "lineSizeMultiplier": 0.6,
        "colorGroups": [
            {"query": "path:\"Levels\"", "color": {"a": 1, "rgb": 15247943}},
            {"query": "path:\"Entities\"", "color": {"a": 1, "rgb": 14039377}},
            {"query": "path:\"Objects\"", "color": {"a": 1, "rgb": 15174947}},
            {"query": "path:\"Phenomena\"", "color": {"a": 1, "rgb": 5025616}},
            {"query": "path:\"Tales\"", "color": {"a": 1, "rgb": 10181048}},
            {"query": "path:\"Canons\"", "color": {"a": 1, "rgb": 5745888}},
            {"query": "path:\"Hubs\"", "color": {"a": 1, "rgb": 4297215}},
            {"query": "path:\"Meta\"", "color": {"a": 1, "rgb": 8355711}},
        ],
    }, indent=2), encoding="utf-8")
    (cfg / "bookmarks.json").write_text(json.dumps({"items": [
        {"type": "file", "path": "Home.md", "title": "Home"},
        {"type": "file", "path": "_index/Reading Paths.md", "title": "Reading Paths"},
        {"type": "file", "path": "_index/Levels.md", "title": "Levels"},
        {"type": "file", "path": "_index/Entities.md", "title": "Entities"},
        {"type": "file", "path": "_index/Tags.md", "title": "Tags"},
    ]}, indent=2), encoding="utf-8")


def main() -> None:
    pages = load_pages()
    if not pages:
        print("No pages. Run scripts/crawl.py first.")
        return
    link_map = {p["slug"]: wiki.safe_name(p["slug"]) for p in pages}
    stats = write_notes(pages, link_map)
    make_indexes(pages, link_map)
    make_tags(pages, link_map)
    make_home(pages, link_map, stats)
    make_az(pages, link_map)
    make_reading_paths(pages, link_map)

    known = set(link_map)
    broken = []
    for p in pages:
        for ln in p.get("links", []):
            if ln.get("internal") and ln.get("target"):
                t = wiki.resolve_target(ln["target"], known)
                if t not in known:
                    broken.append({"src": p["slug"], "target": ln["target"], "href": ln["href"]})
    (wiki.DATA / "broken_links.json").write_text(json.dumps(broken, indent=2), encoding="utf-8")
    (wiki.DATA / "link_map.json").write_text(json.dumps(link_map, indent=2), encoding="utf-8")
    make_source_map(pages, link_map)
    make_report(pages, stats, broken)
    write_obsidian_config()

    print(f"vault: {stats['notes']} notes, {stats['words']:,} words, "
          f"{stats['media']} media refs, {len(broken)} unresolved links")


if __name__ == "__main__":
    main()
