# FE統計データ基盤

出典：[IPA 統計情報（基本情報技術者試験）](https://www.ipa.go.jp/shiken/reports/toukei_fe.html)。
2026年11月20日公開、2026年10月分の統計PDF（印刷ページ1）を独自に加工。
初期値はPDFから転記し、年度合計と照合した。原本は再配布しない。
[利用条件](https://www.ipa.go.jp/siteinfo.html)も参照。

## データ仕様

- data/ipa-statistics/fe/monthly.json: 2023年4月〜2026年10月の43件。
- month は暦年 YYYY-MM、fiscal_year は4月開始の年度。
- applicants / examinees / passed は人数（整数）。未公表月はレコードなし。
- 合格率は passed / examinees、受験率は examinees / applicants。分母0は null。
- 集計時は人数を合計してから比率を求め、年度途中は前年同期と比較する。
- source_totals は原資料の年度合計。最新年度は公表済み月のみ。
- 属性別統計は集計対象と区分を保存し、異なる母集団を混合しない。

## 検証・取得先確認

```sh
python scripts/check_ipa_fe_statistics.py
python scripts/check_ipa_fe_statistics.py --discover
```

標準ライブラリのみ使用。discover は公式ページから候補URLを列挙するだけで、
ファイルのダウンロード・Excel解析は行わない。初期データ検証は月の連続性、
人数の大小関係、年度区分、原資料の合計との一致を確認する。

## 残作業

Excel・過去年度ZIPの実ファイルが取得できなかったため、構造未確認。
推移表、都道府県、勤務先（全国・都道府県）、業務、経験年数、従業員数、
在学中の学校等、最終学歴、年齢の10種を取得後、シート・ヘッダ・結合セル・
欠損表現を調査し、原資料との照合テスト付きで取り込む。
評価点分布PDFは別データセットにする。推移表に過去年度が含まれるため
過去ZIPの同一月を二重計上しない。更新は差分確認後にPRで反映する。
現段階では公開ダッシュボード・自動取得・定期更新は未実装。
