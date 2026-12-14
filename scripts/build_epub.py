#!/usr/bin/env python3
"""Build the EPUB field-guide editions from normalized page JSON."""
from __future__ import annotations

import hashlib
import io
import json
import os
import re
import shutil
import sys
import tempfile
import time
import uuid
import zipfile
from pathlib import Path
from urllib.parse import quote, urlparse

import lxml.etree as etree
import lxml.html as lhtml
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wiki  # noqa: E402

BUILD = wiki.ROOT / "exports" / "tmp"
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF = FONT_DIR / "DejaVuSerif.ttf"
SERIF_B = FONT_DIR / "DejaVuSerif-Bold.ttf"
MONO = FONT_DIR / "DejaVuSansMono.ttf"
MONO_B = FONT_DIR / "DejaVuSansMono-Bold.ttf"

VOLUMES = [
    ("vol1-levels", "Volume I", "Levels", ["Levels"],
     "The endless yellow corridors, the numbered thresholds, and everything below."),
    ("vol2-entities", "Volume II", "Entities", ["Entities"],
     "The things that share the Backrooms with you. Most of them are hungry."),
    ("vol3-objects-phenomena", "Volume III", "Objects & Phenomena", ["Objects", "Phenomena"],
     "What you can carry, drink, use, and the laws that refuse to stay still."),
    ("vol4-tales", "Volume IV", "Tales", ["Tales"],
     "Stories from wanderers who came back changed, or did not come back at all."),
    ("vol5-canons-hubs", "Volume V", "Canons & Hubs", ["Canons", "Hubs"],
     "Continuities, reading orders, and the maps other people drew."),
    ("vol6-apocrypha", "Volume VI", "Apocrypha", ["Meta"],
     "Author pages, themes, fragments, archived drafts, and the machinery of the wiki."),
]

XHTML_HEAD = ('<?xml version="1.0" encoding="utf-8"?>\n'
              '<!DOCTYPE html>\n'
              '<html xmlns="http://www.w3.org/1999/xhtml" '
              'xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en" lang="en">')


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #

def load_pages() -> list[dict]:
    pages = []
    for f in sorted((wiki.DATA / "pages").glob("*.json")):
        try:
            pages.append(json.loads(f.read_text(encoding="utf-8")))
        except Exception:
            pass
    return pages


def level_number(slug: str):
    m = re.search(r"level-(-?\d+)(?:-(\d+))?", slug, re.I)
    if not m:
        return (1, 0.0, slug)
    whole = int(m.group(1))
    frac = int(m.group(2)) if m.group(2) else 0
    num = whole + (frac / 100.0 if whole >= 0 else -frac / 100.0)
    return (0, num, slug)


def natural(s: str):
    return tuple(int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", s))


def sort_pages(pages: list[dict]) -> list[dict]:
    def key(p):
        t = p["type"]
        if t == "Levels":
            return (0, level_number(p["slug"]))
        if t in ("Entities", "Objects", "Phenomena"):
            return (1, natural(p["slug"]))
        return (2, natural(p["title"]))
    return sorted(pages, key=key)


def esc(s: str) -> str:
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def attr(s: str) -> str:
    return esc(s).replace('"', "&quot;")


def qpath(p: str) -> str:
    return "/".join(quote(part) for part in p.split("/"))


def epub_media_path(local: str) -> str:
    """Path inside the EPUB; formats that need conversion use .jpg."""
    p = Path(local)
    if p.suffix.lower() in (".webp", ".avif", ".bmp"):
        p = p.with_suffix(".jpg")
    return p.as_posix()


def level_class(page: dict) -> str:
    classes = []
    for t in page.get("tags", []):
        m = re.fullmatch(r"sd-class-(.+)", t)
        if m and m.group(1) not in ("?", "unknown", "none"):
            classes.append(m.group(1))
    classes = list(dict.fromkeys(classes))
    if not classes:
        return ""
    if len(classes) > 1:
        return "Variable"
    return "Class " + classes[0].replace("-", " ").title()


def first_sentence(page: dict) -> str:
    ex = re.sub(r"\s*\(\d+ words\)\s*$", "", page.get("excerpt") or "").strip()
    if ex:
        return ex
    text = page.get("text") or ""
    return (text[:240].rsplit(". ", 1)[0] + ".") if text else ""


def reading_time(page: dict) -> str:
    minutes = max(1, round(page.get("word_count", 0) / 220))
    return f"{minutes} min"


# --------------------------------------------------------------------------- #
# content conversion
# --------------------------------------------------------------------------- #

ALLOWED = {
    "p", "div", "span", "section", "article", "aside", "header", "footer",
    "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li", "dl", "dt", "dd",
    "table", "thead", "tbody", "tfoot", "tr", "th", "td", "caption", "colgroup", "col",
    "blockquote", "pre", "code", "em", "strong", "b", "i", "u", "s", "del", "ins",
    "mark", "kbd", "q", "cite", "small", "abbr", "sub", "sup", "br", "hr",
    "img", "figure", "figcaption", "a", "details", "summary",
    "audio", "video", "source", "track",
}
DROP = {"script", "style", "iframe", "form", "input", "button", "select",
        "textarea", "object", "embed", "link", "meta", "noscript", "canvas"}


def _unwrap(el):
    parent = el.getparent()
    if parent is None:
        return
    idx = parent.index(el)
    for child in list(el):
        parent.insert(idx, child)
        idx += 1
    parent.remove(el)


def _clean_classes(el):
    cls = el.get("class")
    if cls:
        safe = []
        for c in cls.split():
            c = re.sub(r"[^A-Za-z0-9_-]", "", c)
            if c:
                safe.append(c)
        if safe:
            el.set("class", " ".join(safe))
        else:
            el.attrib.pop("class", None)


def prepare_content(page: dict, in_volume: set[str], link_map: dict[str, str]) -> str:
    try:
        frag = lhtml.fragment_fromstring(page["content_html"], create_parent="div")
    except Exception:
        return ""
    # drop the page-content wrapper itself
    for el in list(frag.iter()):
        if el.get("id") == "page-content":
            _unwrap(el)

    media = {m["url"]: m["local"] for m in page.get("media", [])}

    for el in list(frag.iter()):
        if not isinstance(el.tag, str):
            continue
        tag = el.tag.lower()
        if tag in DROP:
            el.drop_tree() if hasattr(el, "drop_tree") else _unwrap(el)
            continue
        if tag not in ALLOWED:
            _unwrap(el)
            continue
        _clean_classes(el)
        allowed_attrs = {
            "class", "id", "href", "src", "alt", "title", "colspan", "rowspan",
            "controls", "type", "start", "reversed", "value", "datetime", "cite",
            "open", "lang", "xml:lang", "epub:type",
        }
        for a in list(el.attrib):
            if a not in allowed_attrs:
                el.attrib.pop(a, None)

        if tag == "img":
            src = el.get("src") or ""
            local = media.get(src, src)
            local = epub_media_path(local)
            if local.startswith("media/") and (wiki.ROOT / local).exists() and Path(local).suffix.lower() in CORE_MEDIA_EXTS:
                el.set("src", "../../" + qpath(local))
            elif src:
                # keep remote images only as a caption/link
                alt = el.get("alt") or "Image"
                p = etree.Element("p")
                p.set("class", "remote-image")
                p.text = f"[Image: {alt}] "
                el.addprevious(p)
                el.drop_tree()
                continue
            if not el.get("alt"):
                el.set("alt", "")

        if tag == "a":
            href = el.get("href") or ""
            local_media = ""
            if href.startswith("media/"):
                href = epub_media_path(href)
                if (wiki.ROOT / href).exists() and Path(href).suffix.lower() in CORE_MEDIA_EXTS:
                    local_media = href
                else:
                    el.attrib.pop("href", None)
                    _unwrap(el)
                    continue
            elif href in media and (wiki.ROOT / media[href]).exists():
                local_media = media[href]
            if local_media:
                _unwrap(el)
                continue
            if href.startswith("javascript:") or not href.strip():
                el.attrib.pop("href", None)
                _unwrap(el)
                continue
            if href.startswith("data:") or re.search(r"%(?![0-9A-Fa-f]{2})", href):
                el.attrib.pop("href", None)
                _unwrap(el)
                continue
            if re.match(r"^https?:///", href) or any(c in href for c in "{}|") or " " in href:
                el.attrib.pop("href", None)
                _unwrap(el)
                continue
            pu = urlparse(href)
            if pu.netloc in wiki.SITE_HOSTS and pu.path not in ("", "/"):
                target = wiki.resolve_target(wiki.slug_from_url(href), set(link_map))
                if target in in_volume:
                    href = f"{wiki.safe_name(target)}.xhtml"
                    el.set("href", href)
                else:
                    el.set("href", wiki.url_for_slug(target))
            elif href and not pu.scheme and not href.startswith("#"):
                el.set("href", href)

        if tag == "sup" and "footnoteref" in (el.get("class") or ""):
            a = el.find("a")
            if a is not None and (a.get("href") or "").startswith("#footnote-"):
                el.set("id", "footnoteref-" + a.get("href").rsplit("-", 1)[-1])

        if tag in ("audio", "video", "source", "track"):
            src = el.get("src") or ""
            loc = media.get(src, src)
            loc = epub_media_path(loc)
            if loc.startswith("media/") and (wiki.ROOT / loc).exists() and Path(loc).suffix.lower() in CORE_MEDIA_EXTS:
                el.set("src", "../../" + qpath(loc))
            else:
                el.drop_tree() if hasattr(el, "drop_tree") else _unwrap(el)
                continue
            if tag in ("audio", "video"):
                el.set("controls", "controls")

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            n = min(6, int(tag[1]) + 1)
            el.tag = f"h{n}"

        idv = el.get("id")
        if idv and not idv.startswith("footnote") and tag not in ("h1", "h2", "h3", "h4", "h5", "h6"):
            el.attrib.pop("id", None)

        if tag == "div":
            cls = set((el.get("class") or "").split())
            if "lightblock" in cls:
                el.tag = "blockquote"
                el.set("class", "excerpt")
            elif "dark-featurebox" in cls:
                el.tag = "aside"
                el.set("class", "document")
            elif "addendumblock" in cls:
                el.tag = "section"
                el.set("class", "addendum")

    # Inline wrappers must not contain block elements in XHTML.
    block = {"p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li",
             "dl", "dt", "dd", "table", "blockquote", "pre", "details", "figure",
             "section", "article", "aside", "header", "footer", "hr"}
    inline = {"span", "a", "b", "i", "em", "strong", "u", "s", "del", "ins",
              "mark", "kbd", "q", "cite", "small", "abbr", "sub", "sup"}
    for el in reversed(list(frag.iter())):
        if not isinstance(el.tag, str):
            continue
        if el.tag.lower() in inline and any(
            isinstance(ch.tag, str) and ch.tag.lower() in block for ch in el
        ):
            _unwrap(el)
        elif el.tag.lower() in ("p", "h1", "h2", "h3", "h4", "h5", "h6") and any(
            isinstance(ch.tag, str) and ch.tag.lower() in {"p", "div", "h1", "h2", "h3",
            "h4", "h5", "h6", "ul", "ol", "table", "blockquote", "pre", "details", "figure"}
            for ch in el
        ):
            _unwrap(el)

    # Remove unsubstituted Wikidot component placeholders.
    for el in frag.iter():
        if not isinstance(el.tag, str):
            continue
        if el.text and "{$" in el.text:
            el.text = re.sub(r"\{\$[^}]*\}", "", el.text)
        if el.tail and "{$" in el.tail:
            el.tail = re.sub(r"\{\$[^}]*\}", "", el.tail)

    # Remove links whose fragment does not exist in this document.
    ids = {el.get("id") for el in frag.iter() if el.get("id")}
    for a in list(frag.iter("a")):
        href = a.get("href") or ""
        if href.startswith("#") and href[1:] not in ids:
            a.attrib.pop("href", None)
            _unwrap(a)
        if not (a.get("href") or "").strip() and not (a.text or "").strip() and len(a) == 0:
            _unwrap(a)

    out = b"".join(etree.tostring(c, method="xml", encoding="utf-8") for c in frag)
    return out.decode("utf-8")


# --------------------------------------------------------------------------- #
# media
# --------------------------------------------------------------------------- #

def optimize_image(src: Path, dest: Path) -> None:
    if src.suffix.lower() == ".svg":
        dest.parent.mkdir(parents=True, exist_ok=True)
        data = src.read_bytes().lstrip(b"\xef\xbb\xbf").strip()
        if data.startswith(b"<") and b"<svg" in data[:2000].lower():
            data = re.sub(rb"<!DOCTYPE[^>]*>", b"", data, flags=re.I)
            dest.write_bytes(data)
        else:
            dest.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="24" height="16"><rect width="24" height="16" fill="#221e14"/></svg>', encoding="utf-8")
        return
    try:
        with Image.open(src) as im:
            im.load()
            w, h = im.size
            if getattr(im, "is_animated", False) and dest.suffix.lower() == ".gif":
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dest)
                return
            if dest.suffix.lower() == ".gif":
                dest.parent.mkdir(parents=True, exist_ok=True)
                im.save(dest, "GIF", optimize=True)
                return
            if w > 900:
                nh = max(1, int(h * 900 / w))
                im = im.resize((900, nh), Image.LANCZOS)
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.suffix.lower() == ".png":
                if im.mode not in ("RGB", "RGBA", "L", "LA", "P"):
                    im = im.convert("RGBA")
                im.save(dest, "PNG", optimize=True)
            else:
                if im.mode not in ("RGB", "L"):
                    im = im.convert("RGB")
                im.save(dest, "JPEG", quality=78, optimize=True, progressive=True)
    except Exception:
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            fmt = "PNG" if dest.suffix.lower() == ".png" else "GIF" if dest.suffix.lower() == ".gif" else "JPEG"
            Image.new("RGB", (24, 16), (34, 30, 20)).save(dest, fmt)
        except Exception:
            pass


CORE_MEDIA_EXTS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif", ".svg",
                   ".mp3", ".ogg", ".wav", ".m4a", ".mp4", ".webm", ".pdf"}


def collect_media(pages: list[dict]) -> dict[str, str]:
    """Return local path -> epub path for every referenced media file."""
    out = {}
    for p in pages:
        for m in p.get("media", []):
            local = m.get("local") or ""
            src = wiki.ROOT / local
            if not local.startswith("media/") or not src.exists():
                continue
            if src.suffix.lower() not in CORE_MEDIA_EXTS:
                continue

            if src.suffix.lower() not in (".jpg", ".jpeg", ".png", ".gif", ".webp",
                                         ".avif", ".bmp", ".svg") and src.stat().st_size > 30 * 1024 * 1024:
                continue
            # normalise extension on the EPUB side (webp -> jpg is handled at copy)
            out[local] = local
    return out


MEDIA_CACHE = BUILD / "media-cache"


def copy_media(media: dict[str, str], oebps: Path) -> None:
    for local in media:
        src = wiki.ROOT / local
        if not src.exists():
            continue
        rel = epub_media_path(local)
        dest = oebps / rel
        if dest.exists():
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix.lower() in (".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif", ".bmp", ".svg"):
            cache = MEDIA_CACHE / rel
            if not cache.exists() or cache.stat().st_size == 0:
                cache.parent.mkdir(parents=True, exist_ok=True)
                optimize_image(src, cache)
            if not cache.exists() or cache.stat().st_size == 0:
                continue
            shutil.copyfile(cache, dest)
        else:
            shutil.copyfile(src, dest)


# --------------------------------------------------------------------------- #
# cover
# --------------------------------------------------------------------------- #

def draw_centered(draw, text, font, y, width, fill):
    box = draw.textbbox((0, 0), text, font=font)
    x = (width - (box[2] - box[0])) / 2
    draw.text((x, y), text, font=font, fill=fill)


def make_cover(path: Path, volume_title: str, subtitle: str, number: str) -> None:
    W, H = 1600, 2400
    img = Image.new("RGB", (W, H), (12, 11, 9))
    d = ImageDraw.Draw(img)
    # faint corridor perspective
    for i in range(46):
        v = int(12 + i * 2.4)
        d.line([(W // 2, H // 2), (-200 + i * 45, H + 100)], fill=(v, v - 1, v - 3), width=2)
    # yellow glow
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r in range(600, 0, -12):
        a = int(90 * (1 - r / 600) ** 2)
        gd.ellipse([W // 2 - r, 520 - r, W // 2 + r, 520 + r], fill=(a, int(a * 0.82), int(a * 0.2)))
    img = Image.blend(img, glow, 0.55)
    d = ImageDraw.Draw(img)
    # noise
    import random
    random.seed(7)
    for _ in range(9000):
        x, y = random.randrange(W), random.randrange(H)
        c = random.randrange(20, 48)
        d.point((x, y), fill=(c, c, max(0, c - 4)))
    # frame
    d.rectangle([70, 70, W - 70, H - 70], outline=(150, 122, 38), width=3)
    d.rectangle([86, 86, W - 86, H - 86], outline=(70, 58, 22), width=1)

    title_font = ImageFont.truetype(str(SERIF_B), 148)
    label_font = ImageFont.truetype(str(MONO_B), 34)
    sub_font = ImageFont.truetype(str(SERIF), 44)
    small_font = ImageFont.truetype(str(MONO), 28)

    draw_centered(d, "THE", label_font, 620, W, (232, 197, 71))
    draw_centered(d, "BACKROOMS", title_font, 680, W, (242, 213, 92))
    d.line([(300, 880), (W - 300, 880)], fill=(120, 98, 32), width=2)
    draw_centered(d, "A WANDERER'S FIELD GUIDE", sub_font, 930, W, (201, 193, 168))
    draw_centered(d, number.upper(), label_font, 1080, W, (232, 197, 71))
    draw_centered(d, volume_title.upper(), ImageFont.truetype(str(SERIF_B), 72), 1140, W, (222, 216, 198))
    # wrap subtitle
    words = subtitle.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=ImageFont.truetype(str(SERIF), 38)) > W - 360:
            lines.append(cur)
            cur = w
        else:
            cur = test
    if cur:
        lines.append(cur)
    y = 1280
    for line in lines[:4]:
        draw_centered(d, line, ImageFont.truetype(str(SERIF), 38), y, W, (166, 159, 138))
        y += 54
    draw_centered(d, "ARCHIVE EDITION · 2026", small_font, H - 250, W, (140, 132, 110))
    draw_centered(d, "backrooms-wiki.wikidot.com", small_font, H - 200, W, (100, 94, 78))
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, "JPEG", quality=90, optimize=True)


# --------------------------------------------------------------------------- #
# xhtml templates
# --------------------------------------------------------------------------- #

def xhtml_page(title: str, body: str, css: str = "../../css/guide.css",
               body_class: str = "") -> str:
    return (XHTML_HEAD + f"\n<head><title>{esc(title)}</title>"
            f'<link rel="stylesheet" type="text/css" href="{css}"/></head>\n'
            f'<body class="{body_class}">\n{body}\n</body>\n</html>')


def entry_xhtml(page: dict, content: str, prev_page: dict | None, next_page: dict | None,
                index_href: str = "../index.xhtml") -> str:
    cls = level_class(page)
    bits = [page["type"][:-1] if page["type"].endswith("s") else page["type"]]
    if cls:
        bits.append(cls)
    if page.get("rating") is not None:
        bits.append(f"{page['rating']:+d}")
    lead = first_sentence(page)
    card = f"""
<header class="entry-head">
  <p class="kicker">{esc(" · ".join(bits))}</p>
  <h1>{esc(page['title'])}</h1>
  <p class="entry-meta">{esc(page.get('updated', ''))} · {reading_time(page)} · {esc(', '.join([t for t in page.get('tags', []) if not t.startswith(("_", "sd-class-"))][:8]))}</p>
</header>
"""
    lead_html = f'<p class="lead">{esc(lead)}</p>' if lead else ""
    nav = ['<nav class="entry-nav">']
    if prev_page:
        nav.append(f'<a class="prev" href="{wiki.safe_name(prev_page["slug"])}.xhtml">← {esc(prev_page["title"])}</a>')
    nav.append(f'<a class="index" href="{index_href}">Index</a>')
    if next_page:
        nav.append(f'<a class="next" href="{wiki.safe_name(next_page["slug"])}.xhtml">{esc(next_page["title"])} →</a>')
    nav.append('</nav>')
    footer = f"""
<footer class="entry-foot">
  <p><a href="{attr(page['url'])}">Read this entry on the Backrooms Wiki</a></p>
  <details><summary>Credits &amp; license</summary>
    <p>{esc((page.get('credits') or '')[:2500])}</p>
    <p>{esc((page.get('license') or 'CC BY-SA 3.0')[:1800])}</p>
  </details>
</footer>"""
    body = (f'<section class="entry" epub:type="chapter">\n{card}\n{lead_html}\n'
            f'<div class="content">{content}</div>\n{footer}\n{"".join(nav)}\n</section>')
    return xhtml_page(page["title"], body, body_class="entry-page")


def index_xhtml(title: str, pages: list[dict], link_prefix: str = "") -> str:
    rows = []
    for p in pages:
        cls = level_class(p)
        slug = p["slug"]
        if p["type"] == "Levels":
            num = slug.replace("level-", "")
        elif p["type"] in ("Entities", "Objects", "Phenomena"):
            num = slug.rsplit("-", 1)[-1] if "-" in slug else ""
        else:
            num = ""
        rating = p.get("rating")
        rating_txt = f"{rating:+d}" if isinstance(rating, int) else ""
        rows.append(
            f'<tr class="idx-row" data-class="{attr(cls.lower())}" data-title="{attr(p["title"].lower())}">'
            f'<td class="num">{esc(num)}</td>'
            f'<td><a href="entries/{wiki.safe_name(slug)}.xhtml">{esc(p["title"])}</a></td>'
            f'<td>{esc(cls)}</td><td class="rating">{rating_txt}</td></tr>'
        )
    body = f"""<section class="index-page" epub:type="index">
<header class="index-head"><p class="kicker">FIELD INDEX</p><h1>{esc(title)}</h1>
<p>Filter by name or class. {len(pages)} entries.</p>
<input id="filter" type="search" placeholder="Filter entries…" aria-label="Filter entries"/>
<button id="random-entry" type="button">Take me somewhere random</button>
<script src="../js/enhance.js"></script></header>
<table class="index-table"><thead><tr><th>#</th><th>Entry</th><th>Class</th><th>Rating</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>
</section>"""
    return xhtml_page(title, body, css="../css/guide.css", body_class="index-page")


def frontmatter_xhtml(vol_label: str, vol_title: str, subtitle: str,
                      count: int, pages: list[dict], reading_paths: list[dict]) -> str:
    cards = []
    for p in reading_paths[:10]:
        cards.append(f'<li><a href="entries/{wiki.safe_name(p["slug"])}.xhtml">{esc(p["title"])}</a> — {esc(first_sentence(p)[:160])}</li>')
    body = f"""<section class="front" epub:type="preface">
<p class="kicker">{esc(vol_label)} · ARCHIVE EDITION</p>
<h1>{esc(vol_title)}</h1>
<p class="subtitle">{esc(subtitle)}</p>
<hr/>
<h2>How to use this guide</h2>
<p>This is a field guide, not a rulebook. Entries are ordered so you can read straight through
or jump to whatever the index offers. Every cross-reference is live: tap a level number,
an entity name, or a footnote and the book will follow it.</p>
<p>Boxed passages marked <strong>Survival Difficulty</strong> are the wiki's own classification.
Collapsible sections hide logs, transcripts, spoilers and long addenda — open them when you
want the whole story. Images carry their original captions.</p>
<div class="warning"><strong>Content note.</strong> The Backrooms Wiki contains horror,
body horror, unreality, and stories about people who do not escape. Take breaks. The
yellow wallpaper will still be here.</div>
<h2>Start with these</h2>
<ul class="reading-list">{''.join(cards)}</ul>
<h2>In this volume</h2>
<p>{count:,} entries. Use the built-in table of contents or the index at the end.</p>
<p class="small">Archive snapshot: {time.strftime('%Y-%m-%d')} · Source: backrooms-wiki.wikidot.com ·
Text licensed CC BY-SA 3.0 unless stated otherwise.</p>
</section>"""
    return xhtml_page(vol_title, body, css="../css/guide.css", body_class="front-page")


def about_xhtml() -> str:
    body = """<section class="front" epub:type="colophon">
<h1>About this archive</h1>
<p>This edition was generated from a complete snapshot of the Backrooms Wiki
(<a href="https://backrooms-wiki.wikidot.com">backrooms-wiki.wikidot.com</a>), including
page text, images, tags, ratings and the original cross-reference network.</p>
<p>The text of the wiki is licensed under Creative Commons Attribution-ShareAlike 3.0
unless a page states otherwise. Individual images may carry separate licenses; the
license box and credits for each entry are preserved in its footer. This compilation is
distributed under the same license.</p>
<p>Filenames and internal links mirror the original Wikidot slugs. Namespaced pages
(<code>theme:</code>, <code>fragment:</code>, <code>archived:</code>) have their colon
replaced with a hyphen for portability, but keep their original title and source URL.</p>
<p>The field-guide design, typography and navigation are original to this archive. The
Backrooms were not.</p>
<p class="small">Built with Python, lxml, Pillow and stubborn curiosity.</p>
</section>"""
    return xhtml_page("About this archive", body, css="../css/guide.css", body_class="front-page")


# --------------------------------------------------------------------------- #
# opf / nav
# --------------------------------------------------------------------------- #

def build_opf(volume_id: str, title: str, pages: list[dict], has_script: bool,
              modified: str) -> str:
    manifest = [
        '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
        '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
        '<item id="css" href="css/guide.css" media-type="text/css"/>',
        '<item id="font-serif" href="fonts/serif.ttf" media-type="font/ttf"/>',
        '<item id="font-serif-b" href="fonts/serif-bold.ttf" media-type="font/ttf"/>',
        '<item id="font-mono" href="fonts/mono.ttf" media-type="font/ttf"/>',
        '<item id="font-mono-b" href="fonts/mono-bold.ttf" media-type="font/ttf"/>',
        '<item id="cover-image" href="cover.jpg" media-type="image/jpeg" properties="cover-image"/>',
        '<item id="cover" href="text/cover.xhtml" media-type="application/xhtml+xml"/>',
        '<item id="title" href="text/title.xhtml" media-type="application/xhtml+xml"/>',
        '<item id="front" href="text/front.xhtml" media-type="application/xhtml+xml"/>',
        f'<item id="index" href="text/index.xhtml" media-type="application/xhtml+xml"{chr(32)+chr(112)+chr(114)+chr(111)+chr(112)+chr(101)+chr(114)+chr(116)+chr(105)+chr(101)+chr(115)+chr(61)+chr(34)+chr(115)+chr(99)+chr(114)+chr(105)+chr(112)+chr(116)+chr(101)+chr(100)+chr(34) if has_script else ""}/>',
        '<item id="about" href="text/about.xhtml" media-type="application/xhtml+xml"/>',
    ]
    if has_script:
        manifest.append('<item id="js" href="js/enhance.js" media-type="application/javascript"/>')
    for p in pages:
        manifest.append(
            f'<item id="e-{hashlib.sha1(p["slug"].encode()).hexdigest()[:12]}" '
            f'href="text/entries/{wiki.safe_name(p["slug"])}.xhtml" '
            f'media-type="application/xhtml+xml"/>'
        )
    media_seen = set()
    for p in pages:
        for m in p.get("media", []):
            local = m.get("local") or ""
            if not local.startswith("media/") or local in media_seen:
                continue
            if not (wiki.ROOT / local).exists():
                continue
            if Path(local).suffix.lower() not in CORE_MEDIA_EXTS:
                continue
            src = wiki.ROOT / local
            href = epub_media_path(local)
            if href in media_seen:
                continue
            media_seen.add(href)
            manifest.append(
                f'<item id="m-{hashlib.sha1(local.encode()).hexdigest()[:12]}" '
                f'href="{attr(qpath(href))}" media-type="{media_type(href)}"/>'
            )
    spine = [
        '<itemref idref="cover"/>', '<itemref idref="title"/>',
        '<itemref idref="front"/>', '<itemref idref="nav" linear="no"/>',
    ]
    for p in pages:
        spine.append(f'<itemref idref="e-{hashlib.sha1(p["slug"].encode()).hexdigest()[:12]}"/>')
    spine += ['<itemref idref="index"/>', '<itemref idref="about"/>']
    return f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="en">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="bookid">urn:uuid:{volume_id}</dc:identifier>
<dc:title>{esc(title)}</dc:title>
<dc:creator>Backrooms Wiki contributors</dc:creator>
<dc:language>en</dc:language>
<dc:rights>CC BY-SA 3.0</dc:rights>
<dc:source>https://backrooms-wiki.wikidot.com</dc:source>
<dc:description>An offline field guide to the Backrooms Wiki.</dc:description>
<dc:subject>Backrooms</dc:subject>
<meta property="dcterms:modified">{modified}</meta>
<meta name="cover" content="cover-image"/>
</metadata>
<manifest>
{chr(10).join(manifest)}
</manifest>
<spine toc="ncx">
{chr(10).join(spine)}
</spine>
</package>"""


def media_type(href: str) -> str:
    ext = Path(href).suffix.lower()
    return {
        ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
        ".gif": "image/gif", ".svg": "image/svg+xml", ".webp": "image/webp",
        ".mp3": "audio/mpeg", ".ogg": "audio/ogg", ".wav": "audio/wav",
        ".m4a": "audio/mp4", ".mp4": "video/mp4", ".webm": "video/webm",
        ".pdf": "application/pdf",
    }.get(ext, "application/octet-stream")


def build_nav(title: str, pages: list[dict]) -> str:
    # Build groups in spine order so the TOC and reading order agree.
    groups: list[tuple[str, list[dict]]] = []
    for p in pages:
        if p["type"] == "Levels":
            m = re.search(r"level-(-?\d+)", p["slug"], re.I)
            n = int(m.group(1)) if m else 0
            key = "Levels below zero" if n < 0 else f"Levels {n // 100 * 100}–{n // 100 * 100 + 99}"
        elif p["type"] == "Entities":
            key = "Entities"
        else:
            key = p["type"]
        if not groups or groups[-1][0] != key:
            groups.append((key, []))
        groups[-1][1].append(p)

    items = []
    for key, group in groups:
        items.append(f"<li><span>{esc(key)}</span><ol>")
        for p in group:
            items.append(
                f'<li><a href="text/entries/{wiki.safe_name(p["slug"])}.xhtml">{esc(p["title"])}</a></li>'
            )
        items.append("</ol></li>")
    body = f"""<nav epub:type="toc" id="toc"><h1>{esc(title)}</h1>
<ol>
<li><a href="text/front.xhtml">How to use this guide</a></li>
{''.join(items)}
<li><a href="text/index.xhtml">Index</a></li>
<li><a href="text/about.xhtml">About this archive</a></li>
</ol></nav>"""
    return xhtml_page(title, body, css="css/guide.css", body_class="nav-page")


def build_ncx(volume_id: str, title: str, pages: list[dict]) -> str:
    points = []
    order = 1
    for p in pages:
        points.append(f"""<navPoint id="np-{order}" playOrder="{order}">
<navLabel><text>{esc(p['title'])}</text></navLabel>
<content src="text/entries/{wiki.safe_name(p['slug'])}.xhtml"/>
</navPoint>""")
        order += 1
    return f"""<?xml version="1.0" encoding="utf-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
<head><meta name="dtb:uid" content="urn:uuid:{volume_id}"/>
<meta name="dtb:depth" content="1"/><meta name="dtb:totalPageCount" content="0"/>
<meta name="dtb:maxPageNumber" content="0"/></head>
<docTitle><text>{esc(title)}</text></docTitle>
<navMap>{''.join(points)}</navMap></ncx>"""


# --------------------------------------------------------------------------- #
# volume build
# --------------------------------------------------------------------------- #

def build_volume(volume_id: str, label: str, title: str, types: list[str],
                 subtitle: str, pages_all: list[dict], omnibus: bool = False) -> Path:
    pages = sort_pages([p for p in pages_all if p["type"] in types])
    if not pages:
        return None
    in_volume = {p["slug"] for p in pages}
    book_title = title if omnibus else f"The Backrooms — {title}"
    link_map = {p["slug"]: wiki.safe_name(p["slug"]) for p in pages_all}
    work = BUILD / volume_id
    if work.exists():
        shutil.rmtree(work)
    oebps = work / "OEBPS"
    (oebps / "text" / "entries").mkdir(parents=True)
    (oebps / "css").mkdir(parents=True)
    (oebps / "js").mkdir(parents=True)
    (oebps / "media").mkdir(parents=True)

    # cover + front matter
    make_cover(oebps / "cover.jpg", title, subtitle, label)
    cover_body = ('<section class="cover-page"><img src="../cover.jpg" alt="Cover"/></section>')
    (oebps / "text" / "cover.xhtml").write_text(
        xhtml_page("Cover", cover_body, css="../css/guide.css", body_class="cover"), encoding="utf-8")

    title_body = f"""<section class="titlepage"><p class="kicker">THE BACKROOMS</p>
<h1>{esc(book_title)}</h1><p class="subtitle">{esc(subtitle)}</p><hr/>
<p>{len(pages):,} entries · archive edition · {time.strftime('%Y-%m-%d')}</p>
<p class="small">Text CC BY-SA 3.0 · Images under their original licenses</p></section>"""
    (oebps / "text" / "title.xhtml").write_text(
        xhtml_page(book_title, title_body, css="../css/guide.css", body_class="titlepage-body"), encoding="utf-8")

    reading = sorted([p for p in pages if p.get("rating") is not None], key=lambda p: -p["rating"])[:10]
    (oebps / "text" / "front.xhtml").write_text(
        frontmatter_xhtml(label, book_title, subtitle, len(pages), pages, reading), encoding="utf-8")
    (oebps / "text" / "index.xhtml").write_text(
        index_xhtml(book_title + " — Index", pages), encoding="utf-8")
    (oebps / "text" / "about.xhtml").write_text(about_xhtml(), encoding="utf-8")

    # entries
    for i, p in enumerate(pages):
        content = prepare_content(p, in_volume, link_map)
        prev_p = pages[i - 1] if i > 0 else None
        next_p = pages[i + 1] if i + 1 < len(pages) else None
        (oebps / "text" / "entries" / f"{wiki.safe_name(p['slug'])}.xhtml").write_text(
            entry_xhtml(p, content, prev_p, next_p), encoding="utf-8")

    # media
    media = collect_media(pages)
    copy_media(media, oebps)
    # remove files for formats converted to jpg (avoid orphan webp entries)
    for local in list(media):
        src = wiki.ROOT / local
        if src.exists() and src.suffix.lower() in (".webp", ".avif", ".bmp"):
            old = oebps / local
            if old.exists():
                old.unlink()

    (oebps / "nav.xhtml").write_text(build_nav(book_title, pages), encoding="utf-8")
    (oebps / "toc.ncx").write_text(build_ncx(volume_id, book_title, pages), encoding="utf-8")
    modified = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    (oebps / "content.opf").write_text(
        build_opf(volume_id, book_title, pages, True, modified), encoding="utf-8")

    # css / js / fonts
    (oebps / "css" / "guide.css").write_text(GUIDE_CSS, encoding="utf-8")
    (oebps / "js" / "enhance.js").write_text(ENHANCE_JS, encoding="utf-8")
    (oebps / "fonts").mkdir(exist_ok=True)
    for src, name in ((SERIF, "serif.ttf"), (SERIF_B, "serif-bold.ttf"),
                      (MONO, "mono.ttf"), (MONO_B, "mono-bold.ttf")):
        if src.exists():
            shutil.copyfile(src, oebps / "fonts" / name)

    (work / "META-INF").mkdir(exist_ok=True)
    (work / "META-INF" / "container.xml").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
        '<rootfiles><rootfile full-path="OEBPS/content.opf" '
        'media-type="application/oebps-package+xml"/></rootfiles></container>',
        encoding="utf-8")
    (work / "mimetype").write_text("application/epub+zip", encoding="utf-8")

    suffix = "omnibus" if omnibus else label.lower().replace(" ", "-")
    out = wiki.ROOT / "exports" / f"backrooms-field-guide-{suffix}.epub"
    if out.exists():
        out.unlink()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        z.write(work / "mimetype", "mimetype", compress_type=zipfile.ZIP_STORED)
        for root, _, files in os.walk(work):
            for f in files:
                full = Path(root) / f
                rel = full.relative_to(work).as_posix()
                if rel == "mimetype":
                    continue
                ext = Path(rel).suffix.lower()
                stored = rel.startswith("OEBPS/media/") or ext in {
                    ".jpg", ".jpeg", ".png", ".gif", ".webp", ".mp3",
                    ".ogg", ".m4a", ".mp4", ".webm", ".pdf",
                }
                z.write(full, rel, compress_type=zipfile.ZIP_STORED if stored else zipfile.ZIP_DEFLATED)
    print(f"built {out.name}: {len(pages)} entries, {out.stat().st_size/1e6:.1f} MB")
    shutil.rmtree(work, ignore_errors=True)
    return out


# --------------------------------------------------------------------------- #
# css + js
# --------------------------------------------------------------------------- #

GUIDE_CSS = r"""
@font-face { font-family: "GuideSerif"; src: url("../fonts/serif.ttf"); font-weight: normal; font-style: normal; }
@font-face { font-family: "GuideSerif"; src: url("../fonts/serif-bold.ttf"); font-weight: bold; font-style: normal; }
@font-face { font-family: "GuideMono"; src: url("../fonts/mono.ttf"); font-weight: normal; font-style: normal; }
@font-face { font-family: "GuideMono"; src: url("../fonts/mono-bold.ttf"); font-weight: bold; font-style: normal; }

html { -webkit-text-size-adjust: 100%; }
body {
  font-family: "GuideSerif", Georgia, serif;
  line-height: 1.62;
  color: #241f16;
  background: #f4eeda;
  margin: 0;
  padding: 0;
}
body.entry-page, body.front-page, body.index-page { padding: 1.2em 1.1em 2em; }
a { color: #7a5c00; text-decoration: underline; }
a:visited { color: #7a5c00; }
p { margin: 0 0 0.75em; text-align: justify; }
h1, h2, h3, h4, h5, h6 {
  font-family: "GuideMono", "Courier New", monospace;
  letter-spacing: 0.03em;
  line-height: 1.25;
  color: #6e5200;
  margin: 1.2em 0 0.45em;
}
h1 { font-size: 1.55em; text-transform: uppercase; letter-spacing: 0.06em; border-bottom: 2px solid #d8c98f; padding-bottom: 0.25em; }
h2 { font-size: 1.22em; border-bottom: 1px solid #ded2a6; padding-bottom: 0.15em; }
h3 { font-size: 1.08em; }
h4, h5, h6 { font-size: 1em; }
img { max-width: 100%; height: auto; }
figure { margin: 1.2em 0; text-align: center; }
figcaption { font-size: 0.86em; color: #6b6250; font-style: italic; margin-top: 0.35em; text-align: center; }
blockquote, blockquote.excerpt {
  margin: 1.1em 0; padding: 0.7em 1em;
  border-left: 4px solid #c9a92e;
  background: #f0e6c8;
  font-style: italic;
}
hr { border: 0; border-top: 1px dashed #c9bb8a; margin: 1.6em 0; }
table { width: 100%; border-collapse: collapse; margin: 1em 0; font-size: 0.9em; }
th { font-family: "GuideMono", monospace; font-size: 0.8em; text-transform: uppercase; text-align: left; border-bottom: 2px solid #c9bb8a; padding: 0.35em; }
td { border-bottom: 1px solid #e0d6b6; padding: 0.35em; vertical-align: top; }
code, pre { font-family: "GuideMono", monospace; background: #ece1c2; }
code { padding: 0.06em 0.25em; }
pre { padding: 0.8em; overflow-x: auto; border: 1px solid #d8c98f; }
ul, ol { padding-left: 1.3em; margin: 0.5em 0 0.9em; }
li { margin: 0.2em 0; }
sup { font-size: 0.7em; }
.small { font-size: 0.82em; color: #6b6250; }
.kicker { font-family: "GuideMono", monospace; text-transform: uppercase; letter-spacing: 0.12em; font-size: 0.72em; color: #8a6500; }
.subtitle { font-size: 1.1em; font-style: italic; color: #5d543f; }

/* entry card */
.entry-head { border-top: 5px solid #e8c547; border-bottom: 1px solid #c9bb8a; padding: 0.7em 0 0.8em; margin-bottom: 1em; }
.entry-head h1 { border: 0; margin: 0.15em 0 0.25em; font-size: 1.5em; }
.entry-meta { font-family: "GuideMono", monospace; font-size: 0.72em; color: #6b6250; letter-spacing: 0.03em; }
.lead { font-size: 1.04em; font-style: italic; color: #4c4534; border-left: 3px solid #e8c547; padding-left: 0.8em; }
.entry-nav { display: block; margin: 2em 0 0.5em; padding-top: 0.8em; border-top: 1px solid #d8c98f; font-family: "GuideMono", monospace; font-size: 0.8em; }
.entry-nav a { display: block; margin: 0.35em 0; }
.entry-nav .index { color: #8a6500; }
.entry-foot { margin-top: 1.6em; padding-top: 0.8em; border-top: 1px dashed #c9bb8a; font-size: 0.82em; color: #6b6250; }
.entry-foot details { margin-top: 0.6em; }
.entry-foot summary { font-family: "GuideMono", monospace; cursor: pointer; }

/* callouts / boxes */
.sd-box { border: 1px solid #d8c98f; background: #f7efd6; padding: 0.7em 0.9em; margin: 1em 0; }
.sd-box strong { font-family: "GuideMono", monospace; text-transform: uppercase; letter-spacing: 0.05em; color: #6e5200; }
.sd-box ul { margin: 0.3em 0 0; }
.warning { border: 1px solid #c97a5a; background: #f6e3d8; padding: 0.8em 1em; margin: 1.1em 0; }
.document, .addendum { border: 1px solid #b9ab7c; background: #f8f1dd; padding: 0.8em 1em; margin: 1em 0; }
.tabset details, details.collapsible { border: 1px solid #d8c98f; border-radius: 3px; margin: 0.8em 0; padding: 0.45em 0.7em; background: #faf3df; }
summary { font-family: "GuideMono", monospace; font-size: 0.86em; cursor: pointer; color: #6e5200; }
details p:last-child { margin-bottom: 0.2em; }
.remote-image { color: #6b6250; font-style: italic; }

/* front matter */
.front h1, .titlepage-body h1 { font-size: 2em; }
.front .reading-list li { margin: 0.5em 0; }
.cover { padding: 0; margin: 0; background: #0c0b09; }
.cover img { width: 100%; height: auto; }
.titlepage-body { text-align: center; padding-top: 22%; }
.titlepage-body h1 { border: 0; font-size: 1.9em; }
.titlepage-body hr { width: 40%; margin: 1.6em auto; }

/* index */
.index-head h1 { font-size: 1.6em; }
#filter { width: 100%; box-sizing: border-box; padding: 0.55em; border: 1px solid #c9bb8a; background: #fffaf0; font-size: 1em; margin: 0.8em 0; }
#random-entry { font-family: "GuideMono", monospace; font-size: 0.8em; padding: 0.5em 0.7em; background: #e8c547; border: 0; border-radius: 3px; }
.index-table .num { font-family: "GuideMono", monospace; width: 3.2em; color: #6b6250; }
.index-table .rating { font-family: "GuideMono", monospace; text-align: right; }
.index-table a { text-decoration: none; }

@media (prefers-color-scheme: dark) {
  body { background: #14130f; color: #ded8c6; }
  h1, h2, h3, h4, h5, h6 { color: #e8c547; }
  a, a:visited { color: #e8c547; }
  .entry-head { border-top-color: #e8c547; border-bottom-color: #3a3426; }
  .entry-meta, .small, figcaption { color: #a69f8a; }
  .lead { color: #c9c1a8; border-left-color: #e8c547; }
  .sd-box, details, .tabset details { background: #1d1b15; border-color: #3a3426; }
  .warning { background: #2a1711; border-color: #8a4a33; }
  .document, .addendum { background: #1c1a14; border-color: #4a422c; }
  blockquote { background: #201d14; border-left-color: #e8c547; }
  th { border-bottom-color: #4a422c; }
  td { border-bottom-color: #2a261c; }
  code, pre { background: #1d1b15; }
  #filter { background: #1d1b15; color: #ded8c6; border-color: #4a422c; }
}
"""

ENHANCE_JS = r"""
(function () {
  function ready(fn) {
    if (document.readyState !== 'loading') fn();
    else document.addEventListener('DOMContentLoaded', fn);
  }
  ready(function () {
    var input = document.getElementById('filter');
    if (input) {
      var rows = Array.prototype.slice.call(document.querySelectorAll('.idx-row'));
      input.addEventListener('input', function () {
        var q = input.value.toLowerCase();
        rows.forEach(function (r) {
          var hay = (r.getAttribute('data-title') || '') + ' ' + (r.getAttribute('data-class') || '');
          r.style.display = hay.indexOf(q) === -1 ? 'none' : '';
        });
      });
    }
    var random = document.getElementById('random-entry');
    if (random) {
      random.addEventListener('click', function () {
        var links = Array.prototype.slice.call(document.querySelectorAll('.index-table a'));
        if (links.length) {
          var l = links[Math.floor(Math.random() * links.length)];
          if (l && l.getAttribute('href')) location.href = l.getAttribute('href');
        }
      });
    }
  });
})();
"""


def main() -> None:
    pages_all = load_pages()
    if not pages_all:
        print("No pages. Crawl first.")
        return
    BUILD.mkdir(parents=True, exist_ok=True)

    made = []
    for key, label, title, types, subtitle in VOLUMES:
        vid = str(uuid.uuid5(uuid.NAMESPACE_URL, f"backrooms:{key}"))
        out = build_volume(vid, label, f"{title}", types, subtitle, pages_all)
        if out:
            made.append(out)

    vid = str(uuid.uuid5(uuid.NAMESPACE_URL, "backrooms:omnibus"))
    out = build_volume(vid, "Omnibus", "The Complete Backrooms", [
        "Levels", "Entities", "Objects", "Phenomena", "Tales", "Canons", "Hubs", "Meta"
    ], "Every level, entity, object, phenomenon, tale and canon in one volume.",
        pages_all, omnibus=True)
    if out:
        made.append(out)
    print(f"built {len(made)} EPUBs")


if __name__ == "__main__":
    main()
