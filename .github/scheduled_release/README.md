# 予約更新のレビュー（試行）

## 目的

レビュー済みのPRを公開可能な時刻まで保留し、日時を過ぎたものをGitHub Actionsで確認する。
既存の `pages build and deployment` と Jekyll の日付設定は変更しない。
新規記事・既存記事の更新のどちらでも、通常のPRと同じレビュー・マージ手順を維持する。
**自動マージ、自動承認、公開処理、ラベル変更、必須チェック化は行わない。**
これは予約公開そのものではなく、予約日時に基づくマージ前の確認補助である。
PRやmainへの直接pushを技術的に禁止する機能ではない。

## 登録手順

1. 対象PRを通常どおり作成し、差分・CI・測定保護を確認する。
2. レビューしたPRの最新head commit SHA（40桁）と公開可能な最早時刻を確認する。
3. PRの説明欄に次の形式のHTMLコメントを**1行だけ**追加する（手動）。

```html
<!-- scheduled-release: 2027-01-01T17:00:00+09:00 aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa -->
```

日時とSHAは例。実際のPRの日時とSHAに置き換える。ISO 8601形式、秒とUTCオフセット（またはZ）必須。
このコメントは予約情報であり、承認の証拠にはならない。PRのheadが変わったら再レビューし、SHAを更新する。
予約を取り消すにはコメントを削除する。強制的な早期マージはしない。

## Actionsでの確認

- Actions → Scheduled release review → Run workflow → main。通常は毎時17分（UTC/JSTとも分は17）に確認する。
- UTCの指定なので、日本時刻17:00はUTC 08:00。実行は混雑などで遅れる可能性があり、
  初回の確認は17:17以降になることもある。実行時点の時刻で判定し、時刻保証はしない。
- 予約情報のあるmain向けopen PRだけを表示する。通常PRは影響を受けない。
- Summaryの各状態：

|状態|対応|
|---|---|
|WAITING|日時まで待機|
|DUE_FOR_OWNER_REVIEW|日時経過。同じheadのCI、レビュー、変更保留条件、競合をオーナーが再確認し、承認してマージ|
|HEAD_CHANGED|予約時のheadと不一致。再レビューするまで保留|
|DRAFT_OR_UNKNOWN / WRONG_SCOPE|レビュー不足・forkなど、対象外。保留|
|INVALID_MARKER / INVALID_DATE|日時やマーカーを修正|

API取得失敗・ページング上限・データ不整合時は実行失敗として扱い、準備完了とみなさない。
PR本文などの非信頼テキストは実行せず、Summaryに転載しない。トークン権限はcontents/readとpull-requests/readのみ。
予約到達はCI成功、承認、記事の公開、検索効果を保証しない。マージ後には既存Pagesの配信成功と公開内容を別々に確認する。
ActionsのSummaryが正本で、通知の配送を保証しない。既存の朝次確認時にも参照できるが、別の通知・台帳は作らない。

## 試行の受入条件

- PR CIは合成データで日時境界、タイムゾーン、不正予約、head変更、対象外、読み取りAPIなどを確認する。
- マージ後、手動実行で実際の予約PRと通常PRの区別を確認する（初回はテスト用または承認済みのPR）。
- 定期実行・Summary・到達時刻を観測し、通常のPages公開が変更されていないことを確認する。
- 完全自動の公開が必要な場合は、オーナー承認、予約の真正性、head固定、必須CI、変更保留、
  自動マージ権限・既存Pagesのトリガー（GITHUB_TOKENによるイベント制約を含む）を別途設計・承認する。試行では実装しない。

参考（2026-12-30確認）:
- https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule
- https://docs.github.com/en/rest/pulls/pulls#list-pull-requests
