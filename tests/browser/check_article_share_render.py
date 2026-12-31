"""Verify pilot scope and actual generated links after Jekyll build."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, parse_qs
import sys

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
PILOT = {line.removeprefix("- ").strip() for line in Path("_data/article_share_pilot.yml").read_text().splitlines() if line.startswith("- ")}
assert len(PILOT) == 4 and {p.split("/")[1] for p in PILOT} == {"fe", "gk", "ds", "sg"}

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.panels = []
        self.links = {}
        self.canonical = []
        self.assets = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "data-article-share" in a:
            self.panels.append(a)
        if tag == "a" and "data-share-action" in a:
            self.links[a["data-share-action"]] = a
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical.append(a.get("href"))
        for key in ("src", "href"):
            if a.get(key, "").endswith(("/article-share.js", "/article-share.css")):
                self.assets.append(a[key])

found = set()
assert ROOT.is_dir()
for path in ROOT.rglob("*.html"):
    content = path.read_text(encoding="utf-8")
    if "data-article-share" not in content and "/article-share.js" not in content and "/article-share.css" not in content:
        continue
    page = Page()
    page.feed(content)
    if not (page.panels or page.assets):
        continue
    assert len(page.panels) == 1 and len(page.assets) == 2, path
    canonical = page.panels[0]["data-share-url"]
    url = urlparse(canonical)
    assert url.scheme == "https" and url.netloc == "stemtazoo.github.io" and not url.query and not url.fragment, path
    assert url.path in PILOT and url.path not in found and page.canonical == [canonical], path
    assert path == ROOT / url.path.strip("/") / "index.html", path
    found.add(url.path)
    assert set(page.links) == {"x", "threads", "line", "hatena", "instagram"}, path
    for action, host, endpoint in [
        ("x", "x.com", "/intent/tweet"),
        ("threads", "www.threads.com", "/intent/post"),
        ("line", "social-plugins.line.me", "/lineit/share"),
    ]:
        link = urlparse(page.links[action]["href"])
        query = parse_qs(link.query)
        assert (link.scheme, link.netloc, link.path) == ("https", host, endpoint), path
        assert query["url"] == [canonical] and query["text"] == [page.panels[0]["data-share-title"]], path
    assert page.links["hatena"]["href"] == "https://b.hatena.ne.jp/entry/" + canonical
    assert page.links["instagram"]["href"] == "https://www.instagram.com/stemtazoo/"
    for attrs in page.links.values():
        assert attrs.get("target") == "_blank" and {"noopener", "noreferrer"} <= set(attrs.get("rel", "").split()), path
assert found == PILOT, (found, PILOT)
print("Article share pilot: exact four rendered pages, canonical URLs and share links verified")
