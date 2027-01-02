"""Check actual Pages preview breadcrumbs against opted-in DS source pages."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys


class BreadcrumbParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.navs = []
        self.nav = None
        self.seen_body = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "data-pagefind-body" in attrs:
            self.seen_body = True
        if tag == "nav" and "study-breadcrumb" in (attrs.get("class") or "").split():
            self.nav = {"links": [], "before_body": not self.seen_body,
                        "current": 0, "label": attrs.get("aria-label")}
            self.navs.append(self.nav)
        if self.nav is not None:
            if tag == "a":
                self.nav["links"].append(attrs.get("href"))
            if attrs.get("aria-current") == "page":
                self.nav["current"] += 1

    def handle_endtag(self, tag):
        if tag == "nav":
            self.nav = None


def check_page(site, url, expected):
    target = site / url.strip("/") / "index.html"
    parser = BreadcrumbParser()
    parser.feed(target.read_text(encoding="utf-8"))
    if not expected:
        assert not parser.navs, f"{url}: unexpected shared breadcrumb"
        return
    assert len(parser.navs) == 1, f"{url}: expected exactly one breadcrumb"
    nav = parser.navs[0]
    assert nav["links"] == expected, f"{url}: incorrect breadcrumb links {nav['links']}"
    assert nav["before_body"] and parser.seen_body, f"{url}: breadcrumb not before article body"
    assert nav["current"] == 1 and nav["label"] == "現在地", f"{url}: invalid accessible current page"


def main(site, source):
    counts = {"standard": 0, "skillcheck": 0, "unchanged": 0}
    for path in sorted((source / "pages/ds").glob("*.md")):
        text = path.read_text(encoding="utf-8-sig")
        match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
        assert match, f"{path}: missing front matter"
        fm = match.group(1)
        url = re.search(r"^permalink:\s*(/ds/\S*|/ds/)\s*$", fm, re.M)
        assert url, f"{path}: missing DS permalink"
        url = url.group(1)
        mode = re.search(r"^ds_breadcrumb:\s*(\S+)\s*$", fm, re.M)
        if mode:
            mode = mode.group(1)
            assert mode in ("standard", "skillcheck"), f"{path}: invalid mode"
            assert url != "/ds/" and re.search(r"^layout:\s*page\s*$", fm, re.M), f"{path}: invalid opt-in"
            assert not re.search(r'DS検定トップ</a>\s*[＞>›]', text[match.end():]), f"{path}: duplicate manual breadcrumb"
            expected = ["/", "/ds/"]
            if mode == "skillcheck":
                assert url != "/ds/skillcheck/", f"{path}: self-link"
                expected.append("/ds/skillcheck/")
            check_page(site, url, expected)
            counts[mode] += 1
        else:
            check_page(site, url, [])
            counts["unchanged"] += 1
    assert counts["standard"] and counts["skillcheck"], "No opted-in DS pages checked"
    # Representative, unchanged shared-template themes and their index pages.
    for section, url in (("gk", "/gk/confusion-matrix/"),
                         ("sg", "/sg/mutual-check/"),
                         ("fe", "/fe/parity-check/")):
        check_page(site, url, ["/", f"/{section}/"])
        check_page(site, f"/{section}/", [])
    print(f"DS breadcrumb render: {counts}; GK/SG/FE representative pages and tops checked")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "_site"), Path("."))
