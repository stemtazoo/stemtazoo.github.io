import unittest
from update_ipa_fe_statistics import select, static_table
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

if __name__ == "__main__":
    unittest.main()
