"""Source-level portal data checks; rendering is covered by Pages preview checks."""
import re
import unittest
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXAMS = {"gk", "ds", "fe", "sg"}
CATEGORIES = {"G検定": "gk", "DS検定": "ds", "FE試験": "fe", "SG試験": "sg"}


def data(name):
    return yaml.safe_load((ROOT / "_data" / name).read_text(encoding="utf-8"))


def day(value):
    return date.fromisoformat(str(value))


class TestPortalFreshness(unittest.TestCase):
    def test_highlight_sources(self):
        updates = data("home_updates.yml")
        self.assertTrue(8 <= len(updates) <= 12)
        self.assertEqual(set(x["category"] for x in updates), set(CATEGORIES))
        self.assertEqual(len(set(x["url"] for x in updates)), len(updates))
        self.assertEqual([day(x["date"]) for x in updates],
                         sorted((day(x["date"]) for x in updates), reverse=True))
        # Locate only the listed canonical sources, without parsing unrelated front matter.
        sources = {}
        wanted = {x["url"] for x in updates}
        for path in (ROOT / "pages").rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            if not text.startswith("---\n"):
                continue
            header = text.split("\n---\n", 1)[0][4:]
            match = re.search(r"(?m)^permalink:\s*[\"']?(/[^\s\"']+)[\"']?\s*$", header)
            if match and match.group(1) in wanted:
                self.assertNotIn(match.group(1), sources)
                sources[match.group(1)] = yaml.safe_load(header)
        self.assertEqual(set(sources), wanted)
        for update in updates:
            with self.subTest(url=update["url"]):
                self.assertTrue(update["url"].startswith("/" + CATEGORIES[update["category"]] + "/"))
                self.assertIn(update["kind"], {"新規", "更新"})
                self.assertTrue(update["title"] and update["summary"])
                source = sources[update["url"]]
                if update["kind"] == "新規":
                    self.assertEqual(day(update["date"]), day(source["date"]))
                else:
                    # A later article revision does not retrospectively change the highlighted revision's date.
                    self.assertLessEqual(day(update["date"]), day(source["last_modified_at"]))

    def test_official_sources_and_dates(self):
        allowed = {"gk": "www.jdla.org", "ds": "www.datascientist.or.jp",
                   "fe": "www.ipa.go.jp", "sg": "www.ipa.go.jp"}
        schedule = data("exam_schedule.yml")
        self.assertCountEqual([exam for row in schedule for exam in row["exams"]], EXAMS)
        for name in ("exam_schedule.yml", "exam_news.yml"):
            for row in data(name):
                with self.subTest(file=name, title=row["title"]):
                    self.assertTrue(row["exams"] and set(row["exams"]) <= EXAMS)
                    url = urlparse(row["source_url"])
                    self.assertEqual(url.scheme, "https")
                    self.assertIsNone(url.username)
                    self.assertIsNone(url.password)
                    self.assertTrue(all(url.hostname == allowed[exam] for exam in row["exams"]))
                    self.assertTrue(row["source_label"] and row["title"])
                    checked = day(row["checked_on"])
                    if name == "exam_news.yml":
                        self.assertLessEqual(day(row["date"]), checked)
                        self.assertTrue(row["summary"] and row["date_label"])
                    else:
                        self.assertGreaterEqual(day(row["review_on"]), checked)
                        self.assertTrue(row["items"] and row["note"])
                        for item in row["items"]:
                            self.assertTrue(item["label"] and item["value"])
                            if "past_after" in item:
                                day(item["past_after"])

    def test_all_five_portals_and_exam_filters(self):
        portals = {
            "index.md": (None, None),
            "pages/gk/Index.md": ("gk", "G検定"),
            "pages/ds/index.md": ("ds", "DS検定"),
            "pages/fe/index.md": ("fe", "FE試験"),
            "pages/sg/index.md": ("sg", "SG試験"),
        }
        for path, (exam, category) in portals.items():
            with self.subTest(path=path):
                text = (ROOT / path).read_text(encoding="utf-8")
                for component in ("exam_schedule.html", "exam_news.html", "portal_updates.html"):
                    self.assertEqual(text.count("{% include " + component), 1)
                    arg = (f' category="{category}"' if component == "portal_updates.html"
                           else f' exam="{exam}"') if exam else ""
                    self.assertIn("{% include " + component + arg + " %}", text)
                self.assertEqual(text.count("/assets/css/portal-freshness.css"), 1)
                self.assertEqual(text.count("/assets/js/portal-freshness.js"), 1)
                if exam:
                    header = yaml.safe_load(text.split("\n---\n", 1)[0][4:])
                    self.assertEqual(header["permalink"], "/" + exam + "/")


if __name__ == "__main__":
    unittest.main()
