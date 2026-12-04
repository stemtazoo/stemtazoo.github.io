import json
import unittest
from import_ipa_fe_score_distribution import OUTPUT, discover, parse

DATA = json.loads(OUTPUT.read_text(encoding="utf-8"))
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
    def test_matches_committed(self):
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


if __name__ == "__main__":
    unittest.main()
