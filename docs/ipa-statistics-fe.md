# FE統計データ基盤

出典：[IPA 統計情報（基本情報技術者試験）](https://www.ipa.go.jp/shiken/reports/toukei_fe.html)。2026年11月20日更新、2026年10月分まで。応募時のアンケートに基づく属性情報。IPAの原本を再配布せず、独自に変換した統計データを使用する。[利用条件](https://www.ipa.go.jp/siteinfo.html)を公開前に確認する。

## 入力資料と再生成

専用の入力ディレクトリに最新年度の10種類のExcelと過去年度のZIP（令和5〜7年度）を置く。ZIPは展開不要。元ファイル名を維持し、別のExcelは混ぜない。年度途中は最新月の10種類のみを置き、以前の月のファイルは別に保管する。

```sh
python scripts/import_ipa_fe_statistics.py /path/to/ipa-input data/ipa-statistics/fe
python scripts/check_ipa_fe_statistics.py
```

Python標準ライブラリのみ。公開前の検証は元資料との照合を含むため、全入力が揃わない場合は変換を中止する。ネットワーク上の取得先の検出は `python scripts/check_ipa_fe_statistics.py --discover` で確認できるが、自動ダウンロード・月次更新については末尾の運用ガイドを参照。

## JSONデータ仕様（schema_version: 1）

`data/ipa-statistics/fe/` に10種類を生成する。全データに出典ページ、元Excelファイル名、SHA-256を付与する。推移表の出典は最新Excel、属性別の出典は年度ごとのExcel。

| ファイル | 集計対象 |
| --- | --- |
| monthly.json | 全体、2023年4月〜2026年10月の43件 |
| prefecture.json | 全体、47都道府県 |
| industry.json | 全体、勤務先別（社会人・学生の内訳） |
| industry-prefecture.json | 全体、都道府県別の勤務先内訳（47シート×4年度） |
| occupation.json | 社会人、業務別 |
| experience.json | 社会人、経験年数別 |
| company-size.json | 社会人、従業員数別 |
| student.json | 学生、在学中の学校等 |
| education.json | 社会人、最終学歴別 |
| age.json | 全体、年齢別・平均年齢 |

推移表は `records` の `month`（YYYY-MM）、`fiscal_year`（4月開始）、`applicants`、`examinees`、`passed` を使う。`source_totals` は原資料の年度合計。

属性別は `years[].months` に対応する `sheets[].groups[].monthly` が月別3要素配列、`total` が公表済み月の年度合計3要素配列。`fields` に従い、応募者数・受験者数・合格者数の順で格納する。`role` は `category`（内訳）、`subtotal`（小計）、`total`（合計）、`average_age`（平均年齢、単位は歳）。`average_age` は人数ではなく平均値であり、月別値を足したり単純平均して年度値を求めない。`parent` は勤務先の社会人・学生区分や業務別小計のグループ。`source_row` は元Excelの行番号。名称はNFKC正規化し、Excelのふりがな情報を除外する。

未公表月は配列に含めず、実績0と区別する。合格率は合格者数÷受験者数、受験率は受験者数÷応募者数。分母0なら表示上は未定義とする（IPA表の0%表記は検証時のみ対応）。年度や複数区分を集計する場合、人数合計から比率を算出し、年度途中は前年同期と比較する。小計・合計を内訳と重複して足さない。業務・経験年数等の社会人統計を全受験者の統計として表示しない。都道府県×勤務先は必要時のみ取得する（約1.1MB）。

## 2026-12-03 検証記録

提供された最新Excel10個と過去年度ZIP3個（Excel30個）から、計40ワークブック・10種類のJSON生成に成功。年度・月ヘッダ、人数の整数性と大小関係、未公表月の空欄、月別合計・年度合計、公式比率（小数第1位）、カテゴリと小計、社会人・学生の母集団、都道府県別と全国集計、過去推移表と最新推移表の一致を検証済み。必要ファイル・年度が欠けた場合と不正人数が拒否されることも確認した。

評価点分布はPDFの別資料のため対象外。公開ダッシュボード、ブラウザ検証、GitHub Pagesビルド、公式サイトからの自動ダウンロード、定期更新は別工程。今回のデータは2026年10月分まで。更新時は出典の変更・過去値の訂正を確認し、差分をレビューしてPRで反映する。

## 登録後の自動検証

`python scripts/validate_ipa_fe_statistics.py` は登録済み10種類のJSONを対象に、対象年月に対応するSHA-256一覧、出典、年度・月、各カテゴリの合計、母集団、地域と全国の整合性を検証する。元Excelの公式比率との照合は引き続きインポート時に行う（JSONには公式比率を保存しない）。

次回更新時は元Excelを検証・変換した後、リポジトリルートで次のように新しい対象年月のハッシュ一覧を作る（例は2026年11月分、Git BashまたはLinux）。

```sh
sha256sum data/ipa-statistics/fe/*.json > docs/ipa-statistics-fe-202611.sha256
python scripts/validate_ipa_fe_statistics.py
```

旧ハッシュ一覧は履歴として残す。ハッシュ一覧は独立して検証済みの生成物から作り、アップロード後に不一致が出ても安易に再生成しない。PRには入力資料・変更差分・検証結果を記録する。

GitHub Actions の FE statistics validation は関連ファイルの変更時に上記検証とJekyllプレビュービルドを実行し、公開予定JSONが元のファイルとバイト単位で一致するかも確認する。デプロイは行わない。公式資料の定期取得は下記の運用ガイドを参照。


## 自動更新（Phase 4 / 5-4）

FE・SG共通の[自動更新運用ガイド](ipa-statistics-update.md)を参照。旧毎日実行は廃止し、適応型確認に置き換える。
