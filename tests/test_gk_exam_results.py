"""Consistency checks for the published JDLA exam-result snapshot."""
import json
import unittest
from decimal import Decimal
from pathlib import Path


DATA = Path(__file__).resolve().parents[1] / "_data" / "gk_exam_results.json"


class GkExamResultsTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(DATA.read_text(encoding="utf-8"))
        self.rows = self.data["rounds"]

    def test_rounds_are_distinct_and_ordered(self):
        keys = [(r["year"], r["round"], r["format"]) for r in self.rows]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual([r["year"] for r in self.rows], sorted(r["year"] for r in self.rows))
        for row in self.rows:
            self.assertGreaterEqual(row["applicants"], row["examinees"])
            self.assertGreaterEqual(row["examinees"], row["passed"])
            self.assertGreater(row["examinees"], 0)
            calculated = Decimal(row["passed"]) * 100 / Decimal(row["examinees"])
            self.assertLessEqual(abs(calculated - Decimal(row["rate"])), Decimal("0.005"))

    def test_cumulative_matches_official_totals(self):
        for metric in ("examinees", "passed"):
            self.assertEqual(sum(r[metric] for r in self.rows), self.data["cumulative"][metric])

    def test_demographics_reconcile_with_latest_passers(self):
        total = self.rows[-1]["passed"]
        self.assertEqual({g["id"] for g in self.data["groups"]},
                         {"age", "occupation", "position", "industry"})
        for group in self.data["groups"]:
            rows = group["rows"]
            self.assertEqual(sum(r["count"] for r in rows), total)
            self.assertEqual(len({r["label"] for r in rows}), len(rows))
            for row in rows:
                calculated = Decimal(row["count"]) * 100 / Decimal(total)
                self.assertLessEqual(abs(calculated - Decimal(row["share"])), Decimal("0.005"))


if __name__ == "__main__":
    unittest.main()
