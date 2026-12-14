"""Convert normalized wiki HTML to Obsidian-flavoured Markdown."""
from __future__ import annotations

import re
from urllib.parse import urlparse

from bs4 import BeautifulSoup, NavigableString, Tag
from markdownify import MarkdownConverter

import wiki

MEDIA_EXT = tuple(wiki.MEDIA_EXTS)


class ObsidianConverter(MarkdownConverter):
    def __init__(self, page: dict, link_map: dict[str, str], **kw):
        super().__init__(**kw)
        self.page = page
        self.link_map = link_map
        self.known = set(link_map)
        self.media = {m["url"]: m["local"] for m in page.get("media", [])}

    def convert_a(self, el, text, parent_tags):
        if "_noformat" in parent_tags:
            return text
        href = el.get("href") or ""
        text = re.sub(r"\s+", " ", text).strip()
        text = text.replace("|", "\\|").replace("]]", "] ]")
        if not text:
            return ""
        if href.startswith("#") or href.startswith("javascript:"):
            return text
        if href.startswith("media/") and (wiki.ROOT / href).exists():
            return f"[[{href}|{text}]]" if text != href else f"[[{href}]]"
        if href in self.media:
            return f"[[{self.media[href]}|{text}]]" if text != self.media[href] else f"[[{self.media[href]}]]"
        pu = urlparse(href)
        if pu.netloc in wiki.SITE_HOSTS and pu.path not in ("", "/"):
            slug = wiki.resolve_target(wiki.slug_from_url(href), self.known)
            target = self.link_map.get(slug)
            if target:
                return f"[[{target}|{text}]]"
        return f"[{text}]({href})"

    def convert_img(self, el, text, parent_tags):
        src = el.get("src") or el.get("data-src") or ""
        alt = (el.get("alt") or "").replace("|", "-").replace("]", ")").strip()
        local = self.media.get(src, src)
        if not local:
            return ""
        if alt and alt not in ("Missing alt text.", "image"):
            return f"![[{local}|{alt}]]"
        return f"![[{local}]]"

    def convert_figcaption(self, el, text, parent_tags):
        return f"\n\n*{text.strip()}*\n\n" if text.strip() else ""

    def convert_details(self, el, text, parent_tags):
        return text


def _callout(kind: str, title: str, body_md: str) -> str:
    body_md = body_md.strip()
    if not body_md:
        return ""
    lines = [f"> [!{kind}] {title}".rstrip()]
    for line in body_md.splitlines():
        lines.append(">" + ((" " + line) if line.strip() else ""))
    return "\n".join(lines)


def html_to_markdown(page: dict, link_map: dict[str, str]) -> str:
    soup = BeautifulSoup(page["content_html"], "lxml")

    # Remove the page-content wrapper if present.
    wrapper = soup.find(id="page-content")
    if wrapper and wrapper.parent is not None:
        pass

    # --- footnotes -------------------------------------------------------
    footnotes: dict[str, str] = {}
    footer = soup.find(class_="footnotes-footer")
    if footer:
        for item in footer.find_all(class_="footnote-footer"):
            fid = item.get("id") or ""
            m = re.search(r"footnote-(\d+)", fid)
            if not m:
                continue
            body = BeautifulSoup(str(item), "lxml")
            for a in body.find_all("a"):
                a.unwrap()
            txt = body.get_text(" ", strip=True)
            txt = re.sub(r"^\d+\.\s*", "", txt)
            footnotes[m.group(1)] = txt
        footer.decompose()
    for sup in soup.find_all("sup", class_="footnoteref"):
        a = sup.find("a")
        n = (a.get_text(strip=True) if a else "") or "1"
        sup.replace_with(f"[^{n}]")
        footnotes.setdefault(n, "")

    # --- details -> placeholders ----------------------------------------
    details_html: list[str] = []
    for det in soup.find_all("details"):
        summary = det.find("summary")
        title = summary.get_text(" ", strip=True) if summary else "Details"
        if summary:
            summary.decompose()
        inner = "".join(str(c) for c in det.contents)
        inner_page = {"content_html": inner, "media": page.get("media", []), "url": page["url"]}
        inner_md = html_to_markdown(inner_page, link_map)
        block = f'<details>\n<summary>{title}</summary>\n\n{inner_md.strip()}\n\n</details>'
        details_html.append(block)
        det.replace_with(f"\n\n@@DETAILS_{len(details_html) - 1}@@\n\n")

    # --- figures -> paragraph + caption ---------------------------------
    for fig in soup.find_all("figure"):
        img = fig.find("img")
        cap = fig.find("figcaption")
        parts = []
        if img:
            parts.append(str(img))
        if cap and cap.get_text(strip=True):
            parts.append(f"<p><em>{cap.get_text(' ', strip=True)}</em></p>")
        fig.replace_with(BeautifulSoup("".join(parts), "lxml"))

    # --- known callout-ish blocks ---------------------------------------
    callouts: list[str] = []

    def replace_callout(node, kind, title):
        inner = "".join(str(c) for c in node.contents)
        inner_page = {"content_html": inner, "media": page.get("media", []), "url": page["url"]}
        body = html_to_markdown(inner_page, link_map)
        callouts.append(_callout(kind, title, body))
        node.replace_with(f"\n\n@@CALLOUT_{len(callouts) - 1}@@\n\n")

    for el in soup.find_all(class_="sd-box"):
        replace_callout(el, "danger", "Survival Difficulty")
    for el in soup.find_all(class_="lightblock"):
        replace_callout(el, "quote", "Excerpt")
    for el in soup.find_all(class_="dark-featurebox"):
        replace_callout(el, "abstract", "Document")

    # Unwrap links that only wrap an image so Markdown embeds stay clean.
    for a in soup.find_all("a"):
        if a.find("img") and not a.get_text(strip=True):
            a.unwrap()

    md = ObsidianConverter(
        page, link_map, heading_style="ATX", bullets="-", strip=["span"],
        escape_underscores=False, escape_asterisks=False,
        escape_misc=False,
    ).convert_soup(soup)

    # Tidy output
    md = re.sub(r"\n{3,}", "\n\n", md)
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = md.replace("\\[", "[").replace("\\]", "]")
    # Wikidot component placeholders that leaked through
    md = re.sub(r"^.*\{\$[^\n]*\n?", "", md, flags=re.MULTILINE)

    for i, block in enumerate(details_html):
        md = md.replace(f"@@DETAILS_{i}@@", block)
    for i, block in enumerate(callouts):
        md = md.replace(f"@@CALLOUT_{i}@@", block)

    if footnotes:
        lines = ["", "## Footnotes", ""]
        for n in sorted(footnotes, key=lambda x: int(x) if x.isdigit() else 0):
            lines.append(f"[^{n}]: {footnotes[n] or '—'}")
        md = md.rstrip() + "\n" + "\n".join(lines) + "\n"

    return md.strip() + "\n"
