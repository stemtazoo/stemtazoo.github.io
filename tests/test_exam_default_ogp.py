"""Check built social metadata without loading ads or remote images."""
from html.parser import HTMLParser
from pathlib import Path
import unittest


class Metadata(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.meta = {}
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        if tag == "meta":
            attrs = dict(attrs)
            key = attrs.get("property") or attrs.get("name")
            self.meta.setdefault(key, []).append(attrs.get("content"))


class ExamOgpTests(unittest.TestCase):
    base = "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/"

    def check_image(self, path, url, fallback):
        meta = Metadata(Path("_site") / path / "index.html").meta
        self.assertEqual(meta.get("og:image"), [url])
        self.assertEqual(meta.get("twitter:image"), [url])
        self.assertEqual(meta.get("twitter:card"), ["summary_large_image"])
        if fallback:
            self.assertEqual(meta.get("og:image:width"), ["1200"])
            self.assertEqual(meta.get("og:image:height"), ["630"])
            self.assertIn("見て、触って、理解する", meta["og:image:alt"][0])

    def test_exam_landing_pages(self):
        for exam in ("gk", "ds", "sg", "fe"):
            with self.subTest(exam=exam):
                self.check_image(exam, self.base + exam + "/default-ogp.png", True)

    def check_no_fallback(self, path):
        meta = Metadata(Path("_site") / path / "index.html").meta
        for key in ("og:image", "twitter:image"):
            self.assertFalse(any("/default-ogp.png" in x for x in meta.get(key, [])), path)

    def test_protected_controls(self):
        for path in ("fe/tamper-resistance", "fe/initial-running-cost",
                     "fe/common-frame", "sg/open-resolver",
                     "sg/interlock-gate", "fe/module-cohesion"):
            with self.subTest(path=path):
                meta = Metadata(Path("_site") / path / "index.html").meta
                self.assertFalse(meta.get("og:image"), path)
                self.assertFalse(meta.get("twitter:image"), path)
                self.assertEqual(meta.get("twitter:card"), ["summary"])

    def test_only_allowed_pages_have_fallback(self):
        expected = {Path("_site") / path / "index.html"
                    for path in ("gk", "ds", "sg", "fe", "fe/statistics")}
        found = set()
        for path in Path("_site").rglob("*.html"):
            if "/default-ogp.png" not in path.read_text(encoding="utf-8"):
                continue
            meta = Metadata(path).meta
            for key in ("og:image", "twitter:image"):
                if any("/default-ogp.png" in x for x in meta.get(key, [])):
                    found.add(path)
        self.assertEqual(found, expected)

    def test_statistics(self):
        self.check_image("fe/statistics", self.base + "fe/default-ogp.png", True)

    def test_article_specific_image_wins(self):
        self.check_image("gk/gradient-descent", self.base + "gk/gradient-descent.png", False)

    def test_home_not_assigned_exam_image(self):
        meta = Metadata(Path("_site/index.html")).meta
        self.assertFalse(any("/default-ogp.png" in x for x in meta.get("og:image", [])))


if __name__ == "__main__":
    unittest.main()
