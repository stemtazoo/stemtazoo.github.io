import json
import unittest
from datetime import date
from functools import partial
from ipa_statistics_page import mark_updated
from import_ipa_fe_score_distribution import discover, parse, update, validate_json, validate_history, archive_candidate
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory

DATA = json.loads("{\"schema_version\":1,\"exam\":\"FE\",\"as_of\":\"2026-10\",\"published_at\":\"2026-11-20\",\"source\":\"https://www.ipa.go.jp/shiken/reports/ps6vr70000016ew6-att/202610_fe_hyoukaten_bunpu.pdf\",\"totals\":{\"a\":10841,\"b\":12561},\"bins\":[{\"min\":0,\"max\":299,\"a\":33,\"b\":274},{\"min\":300,\"max\":349,\"a\":65,\"b\":306},{\"min\":350,\"max\":399,\"a\":187,\"b\":577},{\"min\":400,\"max\":449,\"a\":412,\"b\":785},{\"min\":450,\"max\":499,\"a\":680,\"b\":1238},{\"min\":500,\"max\":549,\"a\":1149,\"b\":1669},{\"min\":550,\"max\":599,\"a\":1779,\"b\":1894},{\"min\":600,\"max\":649,\"a\":2794,\"b\":2240},{\"min\":650,\"max\":699,\"a\":2274,\"b\":1684},{\"min\":700,\"max\":749,\"a\":1078,\"b\":964},{\"min\":750,\"max\":799,\"a\":329,\"b\":568},{\"min\":800,\"max\":849,\"a\":50,\"b\":244},{\"min\":850,\"max\":899,\"a\":7,\"b\":81},{\"min\":900,\"max\":1000,\"a\":4,\"b\":37}]}")
SOURCE = DATA["source"]
TEXT = "\n".join([
    "（令和 8年11月20日）",
    "基本情報技術者試験  評価点分布",
    "令和 8年10月分",
    "評価点   科目Ａ試験   科目Ｂ試験",
    *[f"{r['min']:,}点～{r['max']:,}点  {r['a']:,} 名  {r['b']:,} 名" for r in reversed(DATA["bins"])],
    "合計  10,841 名  12,561 名",
    "【注意事項】",
])


class TestImport(unittest.TestCase):
    def test_matches_fixed_october_fixture(self):
        self.assertEqual(parse(TEXT, SOURCE), DATA)

    def test_link(self):
        self.assertEqual(discover(f'<a href="{SOURCE}">PDF</a>'), SOURCE)

    def test_ambiguous_links(self):
        with self.assertRaises(ValueError):
            discover(f'<a href="{SOURCE}">PDF</a><a href="{SOURCE.replace("202610", "202609")}">PDF</a>')

    def test_no_link(self):
        with self.assertRaises(ValueError):
            discover('<a href="https://example.org/202610_fe_hyoukaten_bunpu.pdf">PDF</a>')

    def test_bad_total(self):
        with self.assertRaises(ValueError):
            parse(TEXT.replace("10,841 名", "10,840 名"), SOURCE)

    def test_wrong_month(self):
        with self.assertRaises(ValueError):
            parse(TEXT.replace("8年10月分", "8年9月分"), SOURCE)

    def test_wrong_order(self):
        with self.assertRaises(ValueError):
            parse(TEXT.replace("科目Ａ試験   科目Ｂ試験", "科目Ｂ試験   科目Ａ試験"), SOURCE)

    def test_bad_interval(self):
        with self.assertRaises(ValueError):
            parse(TEXT.replace("900点～1,000点", "901点～1,000点"), SOURCE)

    def test_missing_row(self):
        with self.assertRaises(ValueError):
            parse("\n".join(line for line in TEXT.splitlines() if not line.startswith("850点")), SOURCE)

    def test_candidate_validation(self):
        validate_json(DATA, "2026-10")
        with self.assertRaises(ValueError):
            validate_json(DATA, "2026-11")
        bad = json.loads(json.dumps(DATA))
        bad["bins"][0]["a"] += 1
        with self.assertRaises(ValueError):
            validate_json(bad)

    def test_update_reuses_html_and_does_not_write_on_mismatch(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "latest.json"
            old = json.dumps(DATA)
            path.write_text(old, encoding="utf-8")
            html = f'<a href="{SOURCE}">PDF</a>'
            with patch("import_ipa_fe_score_distribution.download", return_value=b"pdf") as download, patch("import_ipa_fe_score_distribution.extract", return_value=TEXT):
                self.assertEqual(update(html=html, expected_period="2026-10", apply=True, output=path), DATA)
                download.assert_called_once_with(SOURCE, 2_000_000)
                with self.assertRaises(ValueError):
                    update(html=html, expected_period="2026-11", apply=True, output=path)
            self.assertEqual(path.read_text(encoding="utf-8"), old)

    def test_new_month_candidate(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "latest.json"
            path.write_text(json.dumps(DATA), encoding="utf-8")
            new_source = SOURCE.replace("202610", "202611")
            new_text = TEXT.replace("8年10月分", "8年11月分").replace("8年11月20日", "8年12月20日")
            with patch("import_ipa_fe_score_distribution.download", return_value=b"pdf"), patch("import_ipa_fe_score_distribution.extract", return_value=new_text):
                result = update(html=f'<a href="{new_source}">PDF</a>', expected_period="2026-11", apply=True, output=path)
            self.assertEqual(result["as_of"], "2026-11")
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), result)
            history = json.loads(path.with_name("history.json").read_text(encoding="utf-8"))
            self.assertEqual(history["months"], [DATA, result])
            validate_history(history, result)
            corrected = json.loads(json.dumps(result))
            corrected["bins"][0]["a"] += 1
            corrected["totals"]["a"] += 1
            _, candidate = archive_candidate(path, result, corrected)
            self.assertEqual(candidate["months"], [DATA, corrected])
            with self.assertRaises(ValueError):
                validate_history(candidate, result)
            with self.assertRaises(ValueError):
                validate_history({"schema_version": 1, "exam": "FE", "months": [DATA, DATA]}, DATA)

    def test_read_only_does_not_create_archive(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "latest.json"
            path.write_text(json.dumps(DATA), encoding="utf-8")
            with patch("import_ipa_fe_score_distribution.download", return_value=b"pdf"), patch("import_ipa_fe_score_distribution.extract", return_value=TEXT):
                update(html=f'<a href="{SOURCE}">PDF</a>', expected_period="2026-10", output=path)
            self.assertFalse(path.with_name("history.json").exists())


SG_DATA = json.loads("{\"schema_version\":1,\"exam\":\"SG\",\"as_of\":\"2026-10\",\"published_at\":\"2026-11-20\",\"source\":\"https://www.ipa.go.jp/shiken/reports/ps6vr7000001lzik-att/202610_sg_hyoukaten_bunpu.pdf\",\"totals\":{\"ab\":3909},\"bins\":[{\"min\":0,\"max\":299,\"ab\":50},{\"min\":300,\"max\":349,\"ab\":25},{\"min\":350,\"max\":399,\"ab\":66},{\"min\":400,\"max\":449,\"ab\":118},{\"min\":450,\"max\":499,\"ab\":174},{\"min\":500,\"max\":549,\"ab\":311},{\"min\":550,\"max\":599,\"ab\":438},{\"min\":600,\"max\":649,\"ab\":904},{\"min\":650,\"max\":699,\"ab\":964},{\"min\":700,\"max\":749,\"ab\":550},{\"min\":750,\"max\":799,\"ab\":235},{\"min\":800,\"max\":849,\"ab\":64},{\"min\":850,\"max\":899,\"ab\":9},{\"min\":900,\"max\":1000,\"ab\":1}]}")
SG_SOURCE = SG_DATA["source"]
SG_TEXT = "\n".join([
    "（令和 8年11月20日）",
    "情報セキュリティマネジメント試験  評価点分布",
    "令和 8年10月分",
    "評価点   科目Ａ・Ｂ試験",
    *[f"{r['min']:,}点～{r['max']:,}点  {r['ab']:,} 名" for r in reversed(SG_DATA["bins"])],
    "合計  3,909 名",
    "【注意事項】",
])


class TestSGImport(unittest.TestCase):
    def test_official_fixture(self):
        self.assertEqual(parse(SG_TEXT, SG_SOURCE, "SG"), SG_DATA)
        validate_json(SG_DATA, "2026-10", "SG")

    def test_discovery_is_exam_specific(self):
        html = f'<a href="{SG_SOURCE}">SG</a><a href="{SOURCE}">FE</a>'
        self.assertEqual(discover(html, "SG"), SG_SOURCE)
        self.assertEqual(discover(html), SOURCE)
        with self.assertRaises(ValueError):
            discover(f'<a href="{SOURCE}">FE</a>', "SG")

    def test_invalid_pdf(self):
        for content, source in [
            (SG_TEXT.replace("3,909", "3,908"), SG_SOURCE),
            (SG_TEXT.replace("8年10月分", "8年9月分"), SG_SOURCE),
            (SG_TEXT.replace("科目Ａ・Ｂ試験", "科目Ａ試験"), SG_SOURCE),
            (SG_TEXT.replace("情報セキュリティマネジメント試験", "基本情報技術者試験"), SG_SOURCE),
            (SG_TEXT.replace("900点～1,000点", "901点～1,000点"), SG_SOURCE),
            (SG_TEXT, SOURCE),
        ]:
            with self.subTest(content=content[:100], source=source), self.assertRaises(ValueError):
                parse(content, source, "SG")

    def test_wrong_schema(self):
        with self.assertRaises(ValueError):
            validate_json(DATA, exam="SG")
        bad = json.loads(json.dumps(SG_DATA))
        bad["bins"][0]["a"] = 1
        with self.assertRaises(ValueError):
            validate_json(bad, exam="SG")

    def test_new_month_preserves_history(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "latest.json"
            path.write_text(json.dumps(SG_DATA), encoding="utf-8")
            history_path = path.with_name("history.json")
            history_path.write_text(json.dumps({"schema_version": 1, "exam": "SG", "months": [SG_DATA]}), encoding="utf-8")
            new_source = SG_SOURCE.replace("202610", "202611")
            new_text = SG_TEXT.replace("8年10月分", "8年11月分").replace("8年11月20日", "8年12月20日")
            with patch("import_ipa_fe_score_distribution.download", return_value=b"pdf"), patch("import_ipa_fe_score_distribution.extract", return_value=new_text):
                result = update(html=f'<a href="{new_source}">PDF</a>', expected_period="2026-11", apply=True, output=path, exam="SG")
            self.assertEqual(json.loads(history_path.read_text())["months"], [SG_DATA, result])
            validate_history(json.loads(history_path.read_text()), result, "SG")


class TestSiteScoreDate(unittest.TestCase):
    def test_site_score_updates_only_on_real_changes(self):
        for exam, old, source, text in (("FE", DATA, SOURCE, TEXT), ("SG", SG_DATA, SG_SOURCE, SG_TEXT)):
            with self.subTest(exam=exam), TemporaryDirectory() as tmp:
                root = Path(tmp)
                output = root / "data/ipa-score-distribution" / exam.lower() / "latest.json"
                output.parent.mkdir(parents=True)
                output.write_text(json.dumps(old), encoding="utf-8")
                output.with_name("history.json").write_text(json.dumps({"schema_version":1, "exam":exam, "months":[old]}), encoding="utf-8")
                page = root / "pages" / exam.lower() / "statistics.md"
                page.parent.mkdir(parents=True)
                original = "---\ndate: 2026-12-03\nlast_modified_at: 2026-12-04\n---\nbody\n"
                page.write_text(original, encoding="utf-8")
                with patch("import_ipa_fe_score_distribution.ROOT", root), patch("import_ipa_fe_score_distribution.download", return_value=b"pdf"), patch("import_ipa_fe_score_distribution.extract", return_value=text) as extract, patch("import_ipa_fe_score_distribution.mark_updated", wraps=partial(mark_updated, day=date(2026,12,28))) as stamp:
                    update(html=f'<a href="{source}">PDF</a>', expected_period="2026-10", apply=True, exam=exam)
                    self.assertEqual(page.read_text(encoding="utf-8"), original)
                    stamp.assert_not_called()
                    new_source = source.replace("202610", "202611")
                    extract.return_value = text.replace("8年10月分", "8年11月分").replace("8年11月20日", "8年12月20日")
                    update(html=f'<a href="{new_source}">PDF</a>', expected_period="2026-11", apply=False, exam=exam)
                    self.assertEqual(page.read_text(encoding="utf-8"), original)
                    stamp.assert_not_called()
                    update(html=f'<a href="{new_source}">PDF</a>', expected_period="2026-11", apply=True, exam=exam)
                    self.assertEqual(page.read_text(encoding="utf-8"), mark_updated(original,date(2026,12,28)))
                    stamp.assert_called_once()

if __name__ == "__main__":
    unittest.main()
