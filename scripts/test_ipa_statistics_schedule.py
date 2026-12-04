import unittest
from datetime import date
from ipa_statistics_schedule import plan, due, official_date, run
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
import json

def observations(n, days=(20,)):
    rows=[]
    for i in range(n):
        year, month=2025+i//12, i%12+1
        day=days[i%len(days)]
        pub=date(year,month,day)
        from ipa_statistics_schedule import previous_month
        for exam in ("FE","SG"):
            rows.append({"exam":exam,"period":previous_month(pub),"official_date":pub.isoformat(),"first_seen":True})
    return rows

class ScheduleTests(unittest.TestCase):
    def test_initial(self):
        self.assertEqual(plan(date(2026,2,1),[]),[5,20,23,26,28])
    def test_duplicate_exams_not_extra_samples(self):
        self.assertEqual(plan(date(2026,2,1),observations(3)),[5,20,23,26,28])
    def test_learning(self):
        self.assertEqual(plan(date(2026,2,1),observations(6)),[5,21,28])
    def test_stable(self):
        self.assertEqual(plan(date(2026,2,1),observations(12)),[5,21])
    def test_unstable(self):
        self.assertEqual(plan(date(2026,2,1),observations(12,(18,27))),[5,20,23,26,28])
    def test_recovery(self):
        h=observations(12)
        self.assertFalse(due(date(2026,2,20),h,"2025-12"))
        self.assertTrue(due(date(2026,2,21),h,"2025-12"))
        self.assertTrue(due(date(2026,2,28),h,"2025-12"))
        self.assertFalse(due(date(2026,2,28),h,"2026-01"))
        self.assertTrue(due(date(2026,2,5),h,"2026-01"))
    def test_explicit_date_only(self):
        today=date(2026,12,4)
        self.assertEqual(official_date("<p>最終更新日：2026年11月20日</p>","2026-10",today),"2026-11-20")
        self.assertIsNone(official_date("2026年11月20日","2026-10",today))
        self.assertIsNone(official_date("最終更新日：2026年11月20日","2026-09",today))
        self.assertIsNone(official_date("最終更新日：2026年12月20日","2026-11",today))

    def test_score_integration(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for exam in ("fe", "sg"):
                path = root / "data/ipa-statistics" / exam / "monthly.json"
                path.parent.mkdir(parents=True)
                path.write_text(json.dumps({"as_of": "2026-10"}))
            score = root / "latest.json"
            score.write_text(json.dumps({"as_of": "2026-10"}))
            with patch("ipa_statistics_schedule.ROOT", root), patch("ipa_statistics_schedule.SCORE_OUTPUT", score), patch("ipa_statistics_schedule.read_page", return_value=("2026-11", {}, "official HTML")), patch("ipa_statistics_schedule.update_score", return_value={"as_of": "2026-11"}) as pdf, patch("ipa_statistics_schedule.update") as excel:
                run(root / "history.json", force=True, apply=True)
                pdf.assert_called_once_with(html="official HTML", expected_period="2026-11", apply=True)
                self.assertEqual(excel.call_count, 2)
                excel.reset_mock()
                pdf.side_effect = ValueError("PDF month mismatch")
                with self.assertRaises(ValueError):
                    run(root / "history2.json", force=True, apply=True)
                excel.assert_not_called()

if __name__=="__main__":
    unittest.main()
