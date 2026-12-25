#!/usr/bin/env python3
"""Check the built site before it is deployed. Standard library only.

Usage: python3 scripts/check_site.py public

Fails on: broken internal links, anchors or files; pages without exactly one
<h1>, a title, a description or a canonical URL; duplicate titles; invalid
JSON-LD; images without alt text; images over 500 KB; leftover MkDocs, Jekyll or kramdown syntax.
External links are not checked, because other sites' outages must not block a deploy.
"""
import json
import re
import sys
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

HOSTS = {"www.antoniofeijao.com", "antoniofeijao.com"}
BASE = "https://www.antoniofeijao.com"
MAX_IMAGE_BYTES = 500 * 1024
LEFTOVER = re.compile(r"<p>(!!!|\?\?\?|\{%|\{:)|^\{: ", re.M)


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.meta, self.jsonld = [], set(), {}, []
        self.h1 = self.no_alt = 0
        self.title = self.canonical = ""
        self.redirect = False
        self.stack = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.ids.update(x for x in (a.get("id"), a.get("name") if tag == "a" else None) if x)
        for key in ("href", "src"):
            if a.get(key):
                self.links.append(a[key])
        if tag == "h1":
            self.h1 += 1
        elif tag == "img" and "alt" not in a:
            self.no_alt += 1
        elif tag == "meta":
            self.redirect |= (a.get("http-equiv") or "").lower() == "refresh"
            self.meta[a.get("name") or a.get("property")] = a.get("content") or ""
        elif tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href", "")
        if tag == "title" and not self.title:
            self.stack = "title"
        elif tag == "script" and a.get("type") == "application/ld+json":
            self.stack = "jsonld"
            self.jsonld.append("")

    def handle_endtag(self, tag):
        if tag in ("title", "script"):
            self.stack = None

    def handle_data(self, data):
        if self.stack == "title":
            self.title += data
        elif self.stack == "jsonld":
            self.jsonld[-1] += data


def main(root):
    errors, titles = [], defaultdict(list)
    pages = {}
    for path in sorted(root.rglob("*.html")):
        pages[path] = Page(path.read_text(encoding="utf-8"))

    def target(url_path):
        path = root / unquote(url_path).lstrip("/")
        return path / "index.html" if path.is_dir() else path

    def check(source, link, base):
        parts = urlsplit(urljoin(base, link))
        if parts.scheme not in ("http", "https") or parts.hostname not in HOSTS:
            return
        if parts.path.startswith("/cdn-cgi/"):
            return
        file = target(parts.path)
        if not file.is_file():
            errors.append(f"{source}: broken link {link}")
        elif parts.fragment and file in pages and unquote(parts.fragment) not in pages[file].ids:
            errors.append(f"{source}: missing anchor {link}")

    content_pages = 0
    for path, page in pages.items():
        name = "/" + path.relative_to(root).as_posix().removesuffix("index.html")
        for link in page.links:
            check(name, link, BASE + name)
        if page.redirect:
            continue
        content_pages += 1
        titles[page.title].append(name)
        if page.h1 != 1:
            errors.append(f"{name}: {page.h1} <h1> elements, expected 1")
        if not page.title.strip():
            errors.append(f"{name}: no title")
        if not page.meta.get("description", "").strip():
            errors.append(f"{name}: no description")
        if "noindex" not in page.meta.get("robots", "") and page.canonical != BASE + name:
            errors.append(f"{name}: canonical is {page.canonical!r}")
        if page.no_alt:
            errors.append(f"{name}: {page.no_alt} image(s) without alt")
        if not page.jsonld and name != "/404.html":
            errors.append(f"{name}: no JSON-LD")
        for block in page.jsonld:
            try:
                json.loads(block)
            except ValueError as error:
                errors.append(f"{name}: invalid JSON-LD ({error})")
        if LEFTOVER.search(path.read_text(encoding="utf-8")):
            errors.append(f"{name}: leftover MkDocs, Jekyll or kramdown syntax")

    errors += [f"duplicate title {t!r}: {', '.join(n)}" for t, n in titles.items() if len(n) > 1]
    for url in re.findall(r"<loc>([^<]+)</loc>", (root / "sitemap.xml").read_text(encoding="utf-8")):
        check("sitemap.xml", url, BASE)
    json.loads((root / "search.json").read_text(encoding="utf-8"))
    for path in root.rglob("*"):
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif"} and path.stat().st_size > MAX_IMAGE_BYTES:
            errors.append(f"{path.relative_to(root)}: {path.stat().st_size // 1024} KB image, limit is 500 KB")

    print(f"Checked {content_pages} pages and {len(pages) - content_pages} redirects: {len(errors)} problem(s)")
    for error in errors:
        print(f"  {error}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]).resolve()))
