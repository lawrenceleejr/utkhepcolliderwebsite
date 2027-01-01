#!/usr/bin/env python3
"""Fail if any page in a built site links to a local page, file, or #anchor that doesn't exist.

    python3 scripts/check_links.py public
"""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.links, self.canonical = set(), [], None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a["href"]
        for key in ("href", "src"):
            if a.get(key):
                self.links.append(a[key])
        for part in (a.get("srcset") or "").split(","):
            if part.strip():
                self.links.append(part.split()[0])


root = Path(sys.argv[1])
pages = {p: Page(p.read_text(encoding="utf-8")) for p in root.rglob("*.html")}
base = pages[root / "index.html"].canonical
bad = checked = 0
for path, page in sorted(pages.items()):
    here = urljoin(base, path.relative_to(root).as_posix().removesuffix("index.html"))
    for link in page.links:
        url = urlsplit(urljoin(here, link))
        if url.scheme not in ("http", "https") or url.netloc != urlsplit(base).netloc:
            continue
        checked += 1
        problem = None
        if not url.path.startswith(urlsplit(base).path):
            problem = "outside the site"
        else:
            target = root / unquote(url.path[len(urlsplit(base).path):])
            if target.is_dir():
                target /= "index.html"
            if not target.exists():
                problem = "missing"
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                problem = "no such anchor"
        if problem:
            bad += 1
            print(f"{path}: {link} ({problem})")
print(f"{len(pages)} pages, {checked} internal links, {bad} broken")
sys.exit(bool(bad))
