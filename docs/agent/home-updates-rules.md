# ホームの新着・更新した学習記事

ホームの絞り込み一覧は `_data/home_updates.yml` から表示する。学習記事は主に `pages/` にあり、`_posts/` は制作記録・お知らせに使う。

## 掲載する記事

- 新規公開した学習記事、または説明・例・判断基準・学習導線を実質的に改善した記事を選ぶ。
- 誤字、メタデータ、日付、リンクの軽微な修正だけで追加しない。
- 分野は `G検定`、`DS検定`、`SG試験`、`FE試験` の4種類。掲載中は各分野から少なくとも1件を保つ。
- 全体は8〜12件を目安に、日付の新しい順に手動で並べる。記事数だけをそろえるために古い記事を「新着」として追加しない。
- 同じ主題が連続する場合は、読者が異なる内容を選べるように候補を見直す。

## 1件に書く情報

- `date` は記事に表示される公開日または内容を大きく更新した日付。ホーム掲載日やビルド日を代用しない。
- `category` は上記4種類のどれかにする。
- `kind` は `新規` または `更新`。
- `title` はリンク先の内容が分かる簡潔な名前にする。
- `url` は公開記事の `permalink` を使い、リンク先と一致させる。
- `summary` は、その記事で何を判断・理解できるかを短い一文で書く。

## 更新時の確認

1. 対象記事の公開URL、記事内容、公開日・更新日を確認する。
2. 既存の掲載記事を必要に応じて外し、8〜12件に収める。
3. すべて、G検定、DS検定、SG試験、FE試験の各ボタンで結果が出ることを確認する。
4. 表示順、日付、リンク名、リンク先を確認する。GitHub Pagesのビルドも確認する。

学習記事の更新すべてにホーム掲載を義務付けない。読者が次に読む価値がある記事を選ぶ。

## ポータルの鮮度維持（HOME・GK先行）

- HOME と GK の共通表示は `_includes/portal_updates.html`、`exam_news.html`、`exam_schedule.html`。残りの3試験へは先行表示の確認後に展開する。分類一覧・既存導線を維持する。
- 記事の更新と公式情報を分ける。統計の実データ更新・新規公開は記事紹介の候補、日付だけの修正は対象外。既存の統計・公式情報チェックや記事制作時に掲載価値のある候補を確認し、必要な場合は通常のレビューPRにデータ更新を含める。専用の追加スケジュールは作らない。
- 掲載候補は現在の本文・front matter・実質的な変更履歴・保護条件を確認する。掲載日を記事更新日にせず、測定対象・対照への新規導線も影響を考慮して調整する。
- `_data/exam_schedule.yml` は試験別の確認済み日程。 `exams` (gk/ds/fe/sg)、title、label、checked_on、review_on、source_label、source_url、items (label/value/任意のpast_after)、note を保持。期限はJST日付。past_after は明確に終了日がある場合だけ設定し、review_on は再確認が必要な日。予定日が過ぎても実施や受付開始を推定しない。
- `_data/exam_news.yml` は実施団体の重要な発表。date は公式発表・更新日、date_label で種類を区別、checked_on は実際の確認日。exams、label、title、summary、source_label、source_url を保持。内容の重複・期限切れ情報を整理し、過去の告知を現行案内として扱わない。
- 日付経過は閲覧時にJSTで注意を表示するだけであり、自動取得や公式確認ではない。JS無効時も固定日付・確認日・公式リンクを表示する。未知の日程は未確認または公式発表待ちと明記する。
- 画像は記事の既存公開用 image.path と寸法を参照し、新しい画像・OGPを作らない。本文へのリンク名と要約が内容を伝えるためサムネイルは装飾扱い。画像なしの記事も同じ導線を持つ。
- 週次の既存運用確認時に、8〜12件・4分野・日付・公開URL・実質更新の根拠、公式リンクと確認期限を点検し、必要なら候補PRを提案する。更新がないときは変更不要。
- PRでは320/390/640/641/1280pxの表示、フィルタ全5種類、JS無効時、長い日本語、期限境界、全既存分類へのリンク、Jekyll/Rendered URL integrityを確認する。運用効果はデプロイ後に別途評価する。

設計参考： [NN/g Homepage Design](https://www.nngroup.com/articles/homepage-design-principles/)・[Google people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)（2026-12-28確認）。日付だけで鮮度を装わず、目的と最新の有用情報への導線を明確にする。

データ・表示ロジックのソース検査：`python -m unittest discover -s tests -p test_portal_freshness.py -v`（PyYAML）、`node --test tests/test_portal_freshness.js`。実際のHTML/CSS描画は別途検証する。
