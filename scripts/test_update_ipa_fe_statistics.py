import json
import unittest
from datetime import date
from functools import partial
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from ipa_statistics_page import mark_updated
from update_ipa_fe_statistics import select, static_table, update
from import_ipa_fe_statistics import KINDS

BASE = "https://www.ipa.go.jp/shiken/reports/example-att/"

def links(period, archives, exam="fe"):
    return [BASE + period + "_"+exam+"_" + k + ".xlsx" for k in KINDS] + [
        BASE + p + "_"+exam+"_toukei.zip" for p in archives]

class UpdateTests(unittest.TestCase):
    def test_sg(self):
        self.assertEqual(len(select(links("202610", ["202403","202503","202603"], "sg"), "SG")), 13)

    def test_current(self):
        self.assertEqual(len(select(links("202610", ["202403", "202503", "202603"]))), 13)

    def test_rollover(self):
        self.assertEqual(len(select(links("202704", ["202403", "202503", "202603", "202703"]))), 14)

    def test_incomplete_latest(self):
        with self.assertRaises(ValueError):
            select(links("202610", ["202403", "202503", "202603"]) + [BASE+"202611_fe_01_suiihyo.xlsx"])

    def test_missing_archive(self):
        with self.assertRaises(ValueError):
            select(links("202610", ["202403", "202603"]))

    def test_static(self):
        d = {"as_of":"2026-04","records":[{"month":"2026-04","fiscal_year":2026}],
             "source_totals":[{"fiscal_year":2026,"examinees":200,"passed":81}]}
        self.assertIn("| 2026年度 | 4月 | 200 | 81 | 40.5% |", static_table(d))

    def test_revision_date_only_changes_front_matter(self):
        source = "---\ndate: 2026-12-03\nlast_modified_at: 2026-12-04\n---\nlast_modified_at: 2026-12-04\n"
        new = mark_updated(source, date(2026, 12, 28))
        self.assertEqual(new, source.replace("last_modified_at: 2026-12-04", "last_modified_at: 2026-12-28", 1))
        self.assertEqual(mark_updated(new, date(2026, 12, 28)), new)
        with self.assertRaises(ValueError):
            mark_updated(new, date(2026, 12, 27))
        with self.assertRaises(ValueError):
            mark_updated(source.replace("last_modified_at: 2026-12-04\n", "", 1), date(2026, 12, 28))

    def test_monthly_update_stamps_only_changed_exam_and_noop_is_stable(self):
        original = "---\ndate: 2026-12-03\nlast_modified_at: 2026-12-04\n---\n\n## 年度別の基本統計\nold\n## 集計方法と注意点\n"
        old = {"as_of": "2026-10", "records": []}
        new = {"as_of": "2026-11", "records": [{"month": "2026-11", "fiscal_year": 2026}],
               "source_totals": [{"fiscal_year": 2026, "examinees": 200, "passed": 80}]}
        for exam in ("FE", "SG"):
            with self.subTest(exam=exam), TemporaryDirectory() as tmp:
                root = Path(tmp)
                (root / "docs").mkdir()
                for slug in ("fe", "sg"):
                    page = root / "pages" / slug / "statistics.md"
                    page.parent.mkdir(parents=True)
                    page.write_text(original, encoding="utf-8")
                    monthly = root / "data/ipa-statistics" / slug / "monthly.json"
                    monthly.parent.mkdir(parents=True)
                    monthly.write_text(json.dumps(old), encoding="utf-8")
                page = root / "pages" / exam.lower() / "statistics.md"
                other = root / "pages" / ("sg" if exam == "FE" else "fe") / "statistics.md"
                with patch("update_ipa_fe_statistics.ROOT", root), patch("update_ipa_fe_statistics.build", return_value={"monthly": new}), patch("update_ipa_fe_statistics.load_inputs"), patch("update_ipa_fe_statistics.validate"), patch("update_ipa_fe_statistics.mark_updated", wraps=partial(mark_updated, day=date(2026, 12, 28))) as stamp:
                    update(exam, apply=False, links={})
                    self.assertEqual(page.read_text(encoding="utf-8"), original)
                    stamp.assert_not_called()
                    update(exam, apply=True, links={})
                    result = page.read_text(encoding="utf-8")
                    self.assertIn("date: 2026-12-03\nlast_modified_at: 2026-12-28", result)
                    self.assertIn("2026年11月分までのデータです。", result)
                    self.assertEqual(other.read_text(encoding="utf-8"), original)
                    update(exam, apply=True, links={})
                    self.assertEqual(page.read_text(encoding="utf-8"), result)
                    stamp.assert_called_once()

if __name__ == "__main__":
    unittest.main()
