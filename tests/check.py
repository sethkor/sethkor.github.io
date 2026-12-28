#!/usr/bin/env python3
"""Check index.html without a network: every in-page link has its target, every local file exists, images have alt
text and a size, other sites are linked over https only, and nothing is loaded from them. Standard library only."""

import pathlib
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.loads, self.open, self.errors = [], [], [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in VOID:
            self.open.append(tag)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a":
            self.links.append(a.get("href") or "")
        elif "href" in a:
            self.loads.append(a["href"])
        self.loads += [a[k] for k in ("src", "srcset", "poster") if k in a]
        if tag == "img" and not (a.get("alt") and a.get("width") and a.get("height")):
            self.errors.append(f"image without alt text, width or height: {a.get('src')}")

    def handle_endtag(self, tag):
        if not self.open or self.open.pop() != tag:
            self.errors.append(f"line {self.getpos()[0]}: </{tag}> closes nothing or the wrong tag")


def check(html, root):
    page = Page()
    page.feed(html)
    page.close()
    errors = page.errors + [f"<{t}> is never closed" for t in page.open]
    errors += [f"id used twice: {i}" for i in sorted({i for i in page.ids if page.ids.count(i) > 1})]
    loads = list(page.loads)
    for url in page.links:
        if url.startswith("#"):
            if url[1:] not in page.ids:
                errors.append(f"link to a section that isn't there: {url}")
        elif not url.startswith("https://"):
            loads.append(url)
    for url in loads:
        if url and url.startswith("data:"):
            continue
        if not url or ":" in url or url.startswith("/"):
            errors.append(f"not a file of this site: {url!r}")
        elif not (root / url.split("#")[0]).is_file():
            errors.append(f"missing file: {url}")
    return errors


def main():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    bad = {  # each must be caught, so a check that stops working fails here
        "missing section": '<a href="#nope">x</a>',
        "missing file": '<img src="nope.png" alt="x" width="1" height="1">',
        "another site's file": '<script src="https://example.com/x.js"></script>',
        "plain http link": '<a href="http://example.com/">x</a>',
        "no alt text": '<img src="labgate-page.svg" width="1" height="1">',
        "unclosed tag": "<p>",
        "repeated id": '<p id="a"></p><p id="a"></p>',
    }
    errors = check(html, ROOT) + [f"self-test: {name} not caught" for name, h in bad.items() if not check(h, ROOT)]
    for e in errors:
        print(f"error: {e}")
    print("FAILED" if errors else "ok: index.html")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
