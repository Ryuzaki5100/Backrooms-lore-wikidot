# The Backrooms — Archive, Obsidian Vault & Field Guide

A complete, offline snapshot of **<https://backrooms-wiki.wikidot.com>**, rebuilt as:

- an **Obsidian vault** at the repository root, with the wiki's cross-reference network intact;
- a **multi-volume EPUB field guide** plus a complete omnibus, with the original images, tables,
  collapsibles and footnotes;
- a **reproducible archive** of raw HTML, normalised JSON, media and crawl metadata.

## What was archived

| | |
|---|---|
| Non-forum pages in the sitemap | 3,307 |
| Pages fetched | 3,305 |
| Missing / deleted | 1 |
| Page types | Levels, Entities, Objects, Phenomena, Tales, Canons, Hubs, Meta |
| Media references | 9,645 |
| Raw HTML | 254 MB |
| Normalised JSON | 144 MB |
| Media originals | 4.1 GB in `media/` (Git LFS) |
| EPUB editions | 7 files, ~3.0 GB total |

The forum was intentionally excluded: it is a separate 6,008-thread conversation archive, not
part of the guidebook.

## Open the editions

### Obsidian

Open this repository as a vault. Start at **`Home.md`**; the generated maps live in `_index/`:

- `_index/Reading Paths.md` — suggested routes, best-of lists
- `_index/Levels.md` — every level ordered numerically, with class and rating
- `_index/Entities.md`, `Objects.md`, `Phenomena.md`, `Tales.md`, `Canons.md`, `Hubs.md`
- `_index/Tags.md` — every wiki tag and its pages
- `_index/A-Z.md` — everything, alphabetically
- `_index/Source Map.md` — Wikidot slug ↔ note ↔ source URL
- `_index/Archive Report.md` — coverage, unresolved links, media on disk

The `.obsidian/` folder ships with a field-guide CSS snippet, graph colours by entry type,
bookmarks and a reading-friendly font size. No community plugins are required.

### EPUB

`exports/` contains:

- `backrooms-field-guide-vol1-levels.epub`
- `backrooms-field-guide-vol2-entities.epub`
- `backrooms-field-guide-vol3-objects-phenomena.epub`
- `backrooms-field-guide-vol4-tales.epub`
- `backrooms-field-guide-vol5-canons-hubs.epub`
- `backrooms-field-guide-vol6-apocrypha.epub`
- `backrooms-field-guide-omnibus.epub` — everything in one file

Each volume has a generated cover, a field-guide primer, a filterable index, nested navigation,
tap-to-open collapsibles, footnote links, image captions and a random-entry button (JavaScript
in Apple Books; everything degrades gracefully elsewhere). All seven EPUBs pass `epubcheck`
with **0 errors**; the remaining warnings are only spaces in original media filenames. See
`data/verification.md`.

## Repository layout

```
.
├── scripts/                 crawler, parser, vault builder, EPUB builder, verifier
├── raw/html/                untouched HTML responses
├── data/
│   ├── pages/*.json         normalised page records
│   ├── sitemap.xml          snapshot of the source sitemap
│   ├── link_map.json        slug → vault filename
│   ├── broken_links.json    unresolved internal references
│   └── verification.md      latest checks
├── media/                   images, audio, video (Git LFS)
├── Levels/ Entities/ Objects/ Phenomena/ Tales/ Canons/ Hubs/ Meta/
├── _index/                  maps of content
├── exports/                 EPUB editions
├── ATTRIBUTION.md           per-page credits and license notices
└── .obsidian/               vault configuration and CSS
```

## How links stay faithful

Every page keeps its original Wikidot slug. A link to
`https://backrooms-wiki.wikidot.com/level-0` becomes `[[level-0|Level 0]]`; a namespaced page
such as `theme:nuliminal` becomes the note `theme-nuliminal` (colons are unsafe in filenames)
with the original slug and URL in its properties. If a target was not in the sitemap, the link
is left as an absolute Wikidot URL so nothing silently breaks.

`_index/Source Map.md` is the complete crosswalk.

## Rebuild

```bash
uv sync
uv run scripts/crawl.py --index          # coverage report, no downloads
uv run scripts/crawl.py --pages --media  # resumable; polite defaults
uv run scripts/fix_media_ext.py          # content-sniff extensions, refresh page JSON
uv run scripts/build_vault.py
uv run scripts/build_attribution.py
uv run scripts/build_epub.py
uv run scripts/fix_epub_assets.py exports/*.epub
uv run scripts/fix_epub_attrs.py exports/*.epub
uv run scripts/fix_epub_duplicates.py exports/*.epub
uv run scripts/verify.py
```

Or `scripts/build_all.sh`.

The crawler stores state in `data/wiki.sqlite`, sends a descriptive user agent, honours
`robots.txt`, uses conditional requests on re-runs, and resumes after interruptions. Firecrawl
is only needed for an exceptional page that blocks direct requests; the bulk of the wiki is
ordinary static HTML.

## Licensing and attribution

Wiki text is **CC BY-SA 3.0** unless the page says otherwise. Individual images may use other
licenses; each entry preserves its license box and credits, and `ATTRIBUTION.md` lists every
page, source URL and media link. This compilation is distributed under the same license. The
crawler and build scripts are MIT.

The Backrooms Wiki and its authors are the source of the content. This project is an archive and
reading edition, not an official publication.

## Known limitations

- Exotic per-page CSS layouts are re-styled semantically, not reproduced pixel-for-pixel.
  Text, images, tables and links are preserved; every entry links back to the original.
- `fragment:` pages are transcluded into their parent pages; both are archived, but the EPUB
  keeps the rendered parent and files the fragment under Apocrypha.
- Some external images could not be fetched (dead hosts, 404s, hotlink protection); those are
  reported in `data/verification.md` and left as links.
- GitHub's free LFS allowance is smaller than this archive; see the LFS section in the build
  report before pushing media.
