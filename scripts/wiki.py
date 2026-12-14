"""Shared helpers for the Backrooms Wiki archive pipeline."""
from __future__ import annotations

import hashlib
import html as htmlmod
import re
import urllib.parse
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlparse

from lxml import etree, html

BASE = "https://backrooms-wiki.wikidot.com"
SITE_HOSTS = {
    "backrooms-wiki.wikidot.com",
    "backrooms-wiki.wdfiles.com",
    "www.backrooms-wiki.wikidot.com",
}
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RAW = ROOT / "raw" / "html"
MEDIA = ROOT / "media"

MEDIA_EXTS = {
    ".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif", ".bmp", ".svg", ".ico",
    ".mp3", ".ogg", ".wav", ".m4a", ".flac", ".opus",
    ".mp4", ".webm", ".ogv", ".mov", ".mkv",
    ".pdf", ".zip", ".txt", ".csv", ".json",
}
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif", ".bmp", ".svg", ".ico"}
AUDIO_EXTS = {".mp3", ".ogg", ".wav", ".m4a", ".flac", ".opus"}
VIDEO_EXTS = {".mp4", ".webm", ".ogv", ".mov", ".mkv"}

CONTENT_TYPES = {
    "image/jpeg": ".jpg", "image/jpg": ".jpg", "image/png": ".png",
    "image/gif": ".gif", "image/webp": ".webp", "image/avif": ".avif",
    "image/svg+xml": ".svg", "image/bmp": ".bmp", "image/x-icon": ".ico",
    "audio/mpeg": ".mp3", "audio/ogg": ".ogg", "audio/wav": ".wav",
    "audio/x-wav": ".wav", "audio/mp4": ".m4a", "audio/flac": ".flac",
    "video/mp4": ".mp4", "video/webm": ".webm", "video/ogg": ".ogv",
    "application/pdf": ".pdf", "application/zip": ".zip",
    "text/plain": ".txt",
}

# Classes/ids that are wiki chrome, not article content.
NOISE_CLASSES = {
    "translations", "page-rate-widget-box", "rate-box-with-credit-button",
    "creditRate", "odialog", "content-separator", "page-tags",
    "page-info", "page-options-bottom", "modal", "lightbox",
}
NOISE_IDS = {"page-info", "page-options-bottom", "u-credit", "navi-bar"}

CLASSIFY = [
    ("level", "Levels"),
    ("entity", "Entities"),
    ("object", "Objects"),
    ("phenomenon", "Phenomena"),
    ("tale", "Tales"),
    ("canon", "Canons"),
    ("hub", "Hubs"),
    ("author-page", "Meta"),
    ("component", "Meta"),
    ("theme", "Meta"),
    ("fragment", "Meta"),
    ("trimmed", "Meta"),
    ("tag-metadata", "Meta"),
    ("_admin", "Meta"),
    ("art", "Meta"),
]


def unquote(s: str) -> str:
    return urllib.parse.unquote(s)


def slug_from_url(url: str) -> str:
    p = urlparse(url).path
    p = unquote(p).strip("/")
    return p or "start"


def url_for_slug(slug: str) -> str:
    if slug == "start":
        return BASE + "/"
    return BASE + "/" + urllib.parse.quote(slug)


def safe_name(slug: str) -> str:
    s = re.sub(r'[\\/:*?"<>|\x00-\x1f]', "-", slug)
    s = s.strip(". ")
    if not s:
        s = hashlib.sha1(slug.encode()).hexdigest()[:10]
    return s[:140]


def media_local_name(page_slug: str, file_name: str) -> str:
    return f"media/{safe_name(page_slug)}/{safe_name(file_name) or 'file'}"


def external_media_name(url: str) -> str:
    p = urlparse(url)
    base = unquote(p.path.rsplit("/", 1)[-1]) or "file"
    base = safe_name(base)
    digest = hashlib.sha1(url.encode()).hexdigest()[:10]
    return f"media/_external/{safe_name(p.netloc)}/{digest}-{base}"


def resolve_target(target: str, known: set[str] | None) -> str:
    if not known:
        return target
    candidates = [
        target,
        target.split("|", 1)[0],
        re.sub(r"/(?:offset|code)/\d+$", "", target),
        target.replace(" ", "-"),
        target.split("|", 1)[0].replace(" ", "-"),
    ]
    for c in candidates:
        if c in known:
            return c
    return target


def classify(tags: list[str], slug: str) -> str:
    t = set(tags)
    if re.match(r"^(archived|trimmed|fragment|theme|component|tag-metadata|art|author|system):", slug):
        return "Meta"
    if "canon" in t:
        return "Canons"
    if "hub" in t and not re.match(r"^(level|entity|object|phenomenon)-\d", slug):
        return "Hubs"
    for tag, folder in CLASSIFY:
        if tag in t:
            return folder
    low = slug.lower()
    for prefix, folder in (
        ("level-", "Levels"), ("entity-", "Entities"),
        ("object-", "Objects"), ("phenomenon-", "Phenomena"),
    ):
        if low.startswith(prefix):
            return folder
    if ":" in slug:
        return "Meta"
    return "Tales"


def parse_int_rating(text: str | None) -> int | None:
    if not text:
        return None
    m = re.search(r"[-+]?\d+", text.replace("\u2212", "-"))
    return int(m.group(0)) if m else None


def _preprocess_content(content) -> None:
    """Turn Wikidot JS widgets into portable HTML (details, figures, footnotes)."""
    # Drop content that the live page hides with display:none, but keep
    # collapsible bodies and tab panes (they are hidden until opened).
    for el in list(content.iter()):
        if not isinstance(el.tag, str):
            continue
        style = (el.get("style") or "").replace(" ", "").lower()
        if "display:none" not in style:
            continue
        cls = (el.get("class") or "").lower()
        if "collapsible-block" in cls or el.xpath('ancestor::*[contains(@class,"collapsible-block")]'):
            continue
        if (el.get("id") or "").startswith("wiki-tab") or el.xpath('ancestor::*[contains(@class,"yui-content")]'):
            continue
        _drop(el)
    # Collapsibles -> <details>
    for _ in range(4):
        blocks = content.xpath(
            './/div[contains(concat(" ", normalize-space(@class), " "), " collapsible-block ")]'
        )
        if not blocks:
            break
        for block in blocks:
            label_el = block.xpath(
                './/div[contains(@class,"collapsible-block-folded")]//a'
            )
            body = block.xpath(
                './/div[contains(@class,"collapsible-block-content")]'
            )
            if not body:
                continue
            label = node_text(label_el[0]) if label_el else "Details"
            label = re.sub(r"^\[\s*[+\-–]\s*\]\s*", "", label).strip() or "Details"
            det = etree.Element("details")
            det.set("class", "collapsible")
            summ = etree.SubElement(det, "summary")
            summ.text = label
            for child in list(body[0]):
                det.append(child)
            block.addprevious(det)
            _drop(block)

    # Tabviews -> a stack of <details class="tab">
    for navset in content.xpath('.//div[contains(@class,"yui-navset")]'):
        labels = [node_text(a) for a in navset.xpath('.//ul[contains(@class,"yui-nav")]//a')]
        panes = navset.xpath('.//div[contains(@class,"yui-content")]/div')
        if not panes:
            continue
        wrap = etree.Element("div")
        wrap.set("class", "tabset")
        for i, pane in enumerate(panes):
            det = etree.SubElement(wrap, "details")
            det.set("class", "tab")
            if i == 0:
                det.set("open", "open")
            summ = etree.SubElement(det, "summary")
            summ.text = labels[i] if i < len(labels) else f"Tab {i + 1}"
            for child in list(pane):
                det.append(child)
        navset.addprevious(wrap)
        _drop(navset)

    # Footnote refs: make portable anchors
    for sup in content.xpath('.//sup[contains(@class,"footnoteref")]'):
        a = sup.xpath('.//a')
        if a:
            n = node_text(a[0]) or "1"
            a[0].set("href", f"#footnote-{n}")
            a[0].attrib.pop("onclick", None)
            a[0].attrib.pop("id", None)
            a[0].text = n
    for a in content.xpath('.//div[contains(@class,"footnotes-footer")]//a'):
        a.attrib.pop("onclick", None)
        if a.get("href") == "javascript:;":
            a.set("href", "#footnoteref-1")

    # Image blocks -> figures
    for block in content.xpath('.//div[contains(@class,"scp-image-block")]'):
        img = block.xpath(".//img")
        if not img:
            continue
        cap = block.xpath('.//*[contains(@class,"scp-image-caption")]')
        fig = etree.Element("figure")
        cls = block.get("class") or ""
        if "block-right" in cls:
            fig.set("class", "right")
        elif "block-left" in cls:
            fig.set("class", "left")
        fig.append(img[0])
        if cap:
            fc = etree.SubElement(fig, "figcaption")
            fc.text = node_text(cap[0])
        block.addprevious(fig)
        _drop(block)

    # Survival difficulty boxes -> compact semantic block
    for box in content.xpath('.//div[contains(@class,"sd-container")]'):
        title = " ".join(node_text(e) for e in box.xpath('.//*[contains(@class,"top-text") or contains(@class,"bottom-text")]'))
        items = [re.sub(r"\s+([.,;:])", r"\1", node_text(li)) for li in box.xpath(".//li")]
        wrap = etree.Element("div")
        wrap.set("class", "sd-box")
        p = etree.SubElement(wrap, "p")
        strong = etree.SubElement(p, "strong")
        strong.text = title or "Survival Difficulty"
        if items:
            ul = etree.SubElement(wrap, "ul")
            for it in items:
                if it:
                    li = etree.SubElement(ul, "li")
                    li.text = it
        box.addprevious(wrap)
        _drop(box)


def _clean_attributes(content) -> None:
    for el in content.iter():
        if not isinstance(el.tag, str):
            continue
        for attr in ("onclick", "onmouseover", "onmouseout", "style", "data-lp-id",
                     "data-lp-key", "data-lp-page", "data-lp-route", "data-lp-generation"):
            el.attrib.pop(attr, None)


def clean_text(s: str | None) -> str:
    return re.sub(r"\s+", " ", (s or "")).strip()


def node_text(el) -> str:
    return clean_text(" ".join(el.itertext()))


def _drop(el) -> None:
    parent = el.getparent()
    if parent is not None:
        parent.remove(el)


def _strip_noise(content) -> None:
    for el in list(content.iter()):
        if not isinstance(el.tag, str):
            continue
        tag = el.tag.lower()
        cls = set((el.get("class") or "").split())
        if tag in {"script", "style", "link", "meta", "noscript", "form",
                   "input", "button", "object", "embed"}:
            _drop(el)
            continue
        if el.get("id") in NOISE_IDS:
            _drop(el)
            continue
        if cls & NOISE_CLASSES:
            _drop(el)
            continue
        if tag == "iframe":
            src = el.get("src") or ""
            if src:
                p = etree.Element("p")
                a = etree.SubElement(p, "a")
                a.set("href", src)
                a.text = "Embedded media"
                el.addprevious(p)
                _drop(el)
            continue
        if tag == "img":
            src = (el.get("src") or "").lower()
            if "avatar.php" in src or "printuser" in (el.get("class") or ""):
                _drop(el)
                continue
            if (el.get("class") or "").endswith("img"):
                _drop(el)
                continue
    # remove empty wrapper divs left behind by noise stripping
    for _ in range(3):
        for el in list(content.iter("div")):
            if (not node_text(el) and not el.xpath(".//img|.//a|.//video|.//audio|.//table")):
                _drop(el)


def _absolutize(content, page_url: str) -> None:
    for el in content.iter():
        if not isinstance(el.tag, str):
            continue
        for attr in ("src", "data-src", "poster", "href"):
            v = el.get(attr)
            if not v:
                continue
            if v.startswith(("data:", "javascript:", "mailto:", "tel:", "#")):
                continue
            el.set(attr, urllib.parse.urljoin(page_url, v))


def _collect_media(content, page_slug: str, page_url: str) -> list[dict]:
    seen = set()
    out = []
    for el in content.iter():
        if not isinstance(el.tag, str):
            continue
        tag = el.tag.lower()
        urls = []
        if tag in ("img", "source", "audio", "video", "track"):
            for attr in ("src", "data-src", "poster"):
                if el.get(attr):
                    urls.append((el.get(attr), attr))
        elif tag == "a" and el.get("href"):
            href = el.get("href")
            path = urlparse(href).path.lower()
            if any(path.endswith(e) for e in MEDIA_EXTS) or "/local--files/" in path:
                urls.append((href, "href"))
        for raw, attr in urls:
            if raw.startswith("data:"):
                continue
            url = urllib.parse.urljoin(page_url, raw)
            if url in seen:
                continue
            seen.add(url)
            pu = urlparse(url)
            ext = Path(pu.path).suffix.lower()
            kind = ("image" if ext in IMAGE_EXTS or tag == "img" else
                    "audio" if ext in AUDIO_EXTS or tag == "audio" else
                    "video" if ext in VIDEO_EXTS or tag == "video" else "file")
            if "/local--files/" in pu.path:
                parts = pu.path.split("/local--files/", 1)[1].split("/")
                page = unquote(parts[0]) if parts else page_slug
                fname = unquote(parts[-1]) if len(parts) > 1 else "file"
                local = media_local_name(page, fname)
            elif "/local--resized-images/" in pu.path:
                parts = pu.path.split("/local--resized-images/", 1)[1].split("/")
                page = unquote(parts[0]) if parts else page_slug
                if len(parts) >= 3:
                    local = media_local_name(page, f"{parts[1]}-{parts[2]}")
                else:
                    local = media_local_name(page, parts[-1])
            else:
                local = external_media_name(url)
            out.append({
                "url": url, "kind": kind, "local": local, "attr": attr,
                "alt": clean_text(el.get("alt") or ""), "host": pu.netloc,
            })
    return out


def _collect_links(content, page_url: str, known: set[str] | None = None) -> list[dict]:
    out = []
    seen = set()
    for a in content.iter("a"):
        href = a.get("href")
        if not href or href.startswith(("javascript:", "mailto:", "tel:", "data:")):
            continue
        url = urllib.parse.urljoin(page_url, href)
        pu = urlparse(url)
        text = node_text(a)
        if pu.netloc in SITE_HOSTS and pu.path not in ("", "/"):
            if "/local--files/" in pu.path or "/local--resized-images/" in pu.path:
                continue
            target = resolve_target(slug_from_url(url), known)
            piece = {"href": url, "text": text, "target": target,
                     "anchor": pu.fragment or "", "internal": True}
        elif href.startswith("#"):
            piece = {"href": url, "text": text, "target": "", "anchor": pu.fragment or "",
                     "internal": True}
        else:
            piece = {"href": url, "text": text, "target": "", "anchor": "",
                     "internal": False}
        key = (piece["href"], piece["text"])
        if key in seen:
            continue
        seen.add(key)
        if known is not None and piece["target"]:
            piece["known"] = piece["target"] in known
        out.append(piece)
    return out


def parse_page(raw_html: str, url: str, known: set[str] | None = None) -> dict:
    try:
        tree = html.fromstring(raw_html)
    except Exception:
        tree = html.document_fromstring(raw_html)

    # Title
    title = ""
    for xp in ('//*[@id="page-title"]', '//meta[@property="og:title"]'):
        els = tree.xpath(xp)
        if els:
            el = els[0]
            title = node_text(el) if el.tag != "meta" else (el.get("content") or "")
            if title:
                break
    if not title:
        t = tree.xpath("//title/text()")
        title = clean_text(t[0]).replace(" - The Backrooms", "") if t else slug_from_url(url)

    tags = []
    for a in tree.xpath('//a[starts-with(@href, "/system:page-tags/tag/")]'):
        t = node_text(a)
        if t and t not in tags:
            tags.append(t)

    content = tree.xpath('//*[@id="page-content"]')
    content = content[0] if content else tree
    # detach so we can manipulate without touching metadata lookups
    content = html.fromstring(etree.tostring(content))

    excerpt = ""
    prev = content.xpath('.//*[contains(concat(" ", normalize-space(@class), " "), " preview ")]')
    if prev:
        excerpt = node_text(prev[0])
        for p in prev:
            _drop(p)

    credits = ""
    for el in content.xpath('.//*[@id="u-infobox"]'):
        credits = node_text(el)
        if credits:
            _drop(el)

    rating = None
    for el in tree.xpath('//*[contains(@class,"rate-points")]//*[contains(@class,"number")]'):
        rating = parse_int_rating(node_text(el))
        if rating is not None:
            break

    info = " ".join(node_text(e) for e in tree.xpath('//*[@id="page-info"]'))
    m = re.search(r"page revision:\s*(\d+)", info, re.I)
    revision = int(m.group(1)) if m else None
    m = re.search(r"last edited:\s*([0-9]{1,2} [A-Za-z]{3} [0-9]{4} [0-9:]+)", info, re.I)
    updated = m.group(1) if m else ""

    breadcrumbs = [node_text(a) for a in tree.xpath('//*[@id="breadcrumbs"]//a') if node_text(a)]

    license_text = ""
    for el in tree.xpath('//*[contains(@class,"licensebox")]'):
        license_text = node_text(el)
        if license_text:
            break
    if not license_text:
        for el in tree.xpath('//*[@id="page-info"]'):
            txt = node_text(el)
            i = txt.find("Unless otherwise stated")
            if i >= 0:
                license_text = txt[i:i + 900]
                break

    translations = []
    for a in tree.xpath('//*[contains(@class,"translations")]//a[@href]'):
        translations.append({"href": a.get("href"), "text": node_text(a) or (a.get("href") or "")})

    _strip_noise(content)
    _preprocess_content(content)
    _absolutize(content, url)
    _clean_attributes(content)

    media = _collect_media(content, slug_from_url(url), url)
    links = _collect_links(content, url, known)

    infobox = {}
    for table in content.iter("table"):
        txt = node_text(table)
        if not any(k in txt for k in ("Survival Difficulty", "Class", "Entity Count")):
            continue
        for tr in table.iter("tr"):
            cells = [node_text(c) for c in tr if isinstance(c.tag, str) and c.tag in ("td", "th")]
            if len(cells) >= 2 and cells[0] and cells[1] and len(cells[0]) < 80:
                infobox.setdefault(cells[0].rstrip(":"), cells[1])
        if infobox:
            break

    body_text = clean_text(" ".join(content.itertext()))
    cleaned_html = html.tostring(content, encoding="unicode", method="html")

    return {
        "slug": slug_from_url(url),
        "url": url,
        "title": title,
        "type": classify(tags, slug_from_url(url)),
        "tags": tags,
        "rating": rating,
        "revision": revision,
        "updated": updated,
        "breadcrumbs": breadcrumbs,
        "excerpt": excerpt,
        "credits": credits,
        "license": license_text,
        "translations": translations,
        "infobox": infobox,
        "content_html": cleaned_html,
        "text": body_text,
        "word_count": len(body_text.split()),
        "media": media,
        "links": links,
    }


def content_media_map(page: dict) -> dict[str, str]:
    return {m["url"]: m["local"] for m in page.get("media", [])}


def rewrite_media_urls(content_html: str, page: dict,
                       renames: dict[str, str] | None = None) -> str:
    """Rewrite absolute media URLs (and renamed local paths) to local paths."""
    mapping = content_media_map(page)
    mapping.update(renames or {})
    if not mapping:
        return content_html
    frag = html.fragment_fromstring(content_html, create_parent="div")
    for el in frag.iter():
        if not isinstance(el.tag, str):
            continue
        for attr in ("src", "data-src", "poster"):
            v = el.get(attr)
            if v and v in mapping:
                el.set(attr, mapping[v])
        if el.tag == "a":
            v = el.get("href")
            if v and v in mapping:
                el.set("href", mapping[v])
    return "".join(
        html.tostring(c, encoding="unicode", method="html") for c in frag
    ) if len(frag) else ""
