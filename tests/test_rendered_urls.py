import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_rendered_urls import ORIGIN, scan


class UrlAuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def page(self, path, canonical=None, extra=""):
        file = self.root / path.strip("/") / "index.html"
        file.parent.mkdir(parents=True, exist_ok=True)
        link = "" if canonical is None else f'<link rel="canonical" href="{ORIGIN}{canonical}">'
        file.write_text(link + extra, encoding="utf-8")

    def sitemap(self, *paths):
        self.root.joinpath("sitemap.xml").write_text(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
            "".join(f"<url><loc>{ORIGIN}{p}</loc></url>" for p in paths) + "</urlset>",
            encoding="utf-8")

    def codes(self):
        return {x["code"] for x in scan(self.root)["findings"]}

    def test_clean_and_intentional_redirect(self):
        self.page("/fe/new/", "/fe/new/", '<a href="?utm_source=test">same</a>')
        self.page("/fe/old/", "/fe/new/", '<meta name="robots" content="noindex,follow"><meta http-equiv="refresh" content="0; url=/fe/new/">')
        self.sitemap("/fe/new/")
        self.assertEqual(set(), self.codes())

    def test_links_and_sitemap_conflicts(self):
        self.page("/sg/new/", "/sg/new/", '<a href="/sg/old/">old</a><a href="/sg/missing/">missing</a><a href="/sg/new">slash</a>')
        self.page("/sg/old/", "/sg/new/", '<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=/sg/new/">')
        self.sitemap("/sg/new/", "/sg/old/", "/sg/missing/")
        self.assertTrue({"internal_target_missing", "internal_link_to_redirect", "internal_noncanonical_path", "sitemap_noindex", "sitemap_redirect", "sitemap_target_missing", "sitemap_canonical_mismatch"} <= self.codes())

    def test_loop_missing_target_and_canonical(self):
        self.page("/ds/a/", "/ds/b/", '<meta http-equiv="refresh" content="0;url=/ds/b/">')
        self.page("/ds/b/", "/ds/a/", '<meta http-equiv="refresh" content="0;url=/ds/a/">')
        self.page("/gk/c/", "/gk/missing/", '<meta http-equiv="refresh" content="0;url=/gk/missing/">')
        self.page("/gk/d/", "/gk/missing/")
        self.sitemap("/gk/d/")
        self.assertTrue({"redirect_loop", "redirect_target_missing", "canonical_not_self", "canonical_target_missing"} <= self.codes())

    def test_duplicate_sitemap_entries_for_learning_logs(self):
        self.page("/fe/a/", "/fe/a/")
        self.page("/学習記録/articles-updated/", "/学習記録/articles-updated/")
        self.sitemap("/fe/a/", "/学習記録/articles-updated/", "/学習記録/articles-updated/")
        report = scan(self.root)
        self.assertEqual({"sitemap_duplicate": 1}, report["finding_counts"])
        self.assertEqual("2", report["findings"][0]["target"])

    def test_direct_link_after_merge_has_no_redirect_finding(self):
        self.page("/sg/summary/", "/sg/summary/", '<a href="/sg/current/">current</a>')
        self.page("/sg/current/", "/sg/current/")
        self.page("/sg/old/", "/sg/current/", '<meta http-equiv="refresh" content="0;url=/sg/current/"><meta name="robots" content="noindex">')
        self.sitemap("/sg/summary/", "/sg/current/")
        self.assertEqual(set(), self.codes())

    def test_missing_sitemap_is_execution_error(self):
        self.page("/fe/a/", "/fe/a/")
        with self.assertRaises(FileNotFoundError):
            scan(self.root)


if __name__ == "__main__":
    unittest.main()
