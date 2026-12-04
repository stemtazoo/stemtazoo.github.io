# SG統計データ基盤

出典：[IPA 統計情報（情報セキュリティマネジメント試験）](https://www.ipa.go.jp/shiken/reports/toukei_sg.html)。2023年度以降の月別・年度別と属性別10種類を対象とする。FEと同じスキーマを使い、exam と出典と保存先を区別する。合格率は人数の合計から算出する。評価点分布PDFは対象外。

## 生成・検証

公式Excel10種類と過去年度ZIPを専用入力ディレクトリに置く。FEの入力と混在させない。

```sh
python scripts/import_ipa_fe_statistics.py /path/to/sg-input data/ipa-statistics/sg --exam SG
sha256sum data/ipa-statistics/sg/*.json > docs/ipa-statistics-sg-202610.sha256
python scripts/validate_ipa_fe_statistics.py --exam SG
python scripts/validate_ipa_fe_statistics.py
```

上記ハッシュ一覧の年月は対象月に合わせる。SG statistics bootstrap はIPAから取得した公式資料で候補を生成し、独立検証、FE回帰検証を行い、JSONとハッシュ一覧をArtifactに保存する。初期生成PRでは候補を自動コミット・公開しない。検証成功後に候補をレビューして別途登録する。原本は再配布しない。初期生成時の手順。ダッシュボードは公開済み。定期取得は[FE・SG共通の自動更新運用ガイド](ipa-statistics-update.md)を参照。
