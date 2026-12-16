---
layout: page
title: LEFT JOINとWHEREの関係とは？（SQLのひっかけ問題）【DS検定】
description: "LEFT JOINのあとに右テーブルの条件をWHEREへ書くと、NULL行が除外され、結果としてINNER JOINに近い結果になることがあります。ONとWHEREの役割、NULLの扱い、DS検定での判断ポイントを整理します。"
permalink: /ds/left-join-where/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/left-join-where.png
  width: 1200
  height: 630
  alt: "status = 'active' をONに置くと佐藤・鈴木・田中の3人が残り、WHEREに置くと佐藤だけが残る比較図"
categories: [data-engineering]
tags: [ds, data-processing, sql]
ds_area: dataengineering
ds_section: data-processing
prev: /ds/sql-where/
next: /ds/self-join/
last_modified_at: 2026-12-06
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

LEFT JOINのあとに**右テーブルの条件をWHEREへ書くと、NULL行が除外されて左側の行が消えることがあります。**

DS検定では、次の切り分けが重要です。

<table class="study-comparison study-comparison--stack" role="table" aria-label="ONとWHEREの役割の比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader">条件の位置</th><th scope="col" role="columnheader" id="join-clause-role">役割</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="join-clause-on"><code>ON</code></th>
      <td role="cell" headers="join-clause-on join-clause-role"><span class="study-comparison__label" aria-hidden="true">役割</span>どの行を結合するか決める</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="join-clause-where"><code>WHERE</code></th>
      <td role="cell" headers="join-clause-where join-clause-role"><span class="study-comparison__label" aria-hidden="true">役割</span>結合後の結果を絞り込む</td>
    </tr>
  </tbody>
</table>

> LEFT JOINなのに左側の全行が残らない → **WHEREの右テーブル条件を確認する**

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/left-join-where.png" width="1200" height="630" alt="status = 'active' をONに置くと佐藤・鈴木・田中の3人が残り、WHEREに置くと佐藤だけが残る比較図" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

LEFT JOINは、本来「左の表をすべて残す」結合です。

たとえば、全従業員に進行中プロジェクトを付けたいとします。

- 従業員は全員表示したい
- activeなプロジェクトだけ付けたい

ところが、結合後に `WHERE P.status = 'active'` と書くと、プロジェクトがない従業員では `P.status` がNULLになります。

NULLは `P.status = 'active'` を満たさないため、その行が消えます。

結果として、**LEFT JOINなのに「activeなプロジェクトを持つ人だけ」が残る**ことがあります。

## 定義・仕組み

### WHEREへ条件を書く場合

```sql
SELECT E.name, P.project_name
FROM Employees E
LEFT JOIN Projects P
  ON E.id = P.employee_id
WHERE P.status = 'active';
```

初学者向けには、次の順で考えると分かりやすいです。

1. `LEFT JOIN` で左側の従業員を残す
2. 結合できない右側はNULLになる
3. `WHERE P.status = 'active'` で結合後の行を絞る
4. `P.status` がNULLの行は残らない

<table class="study-comparison study-comparison--stack" role="table" aria-label="WHERE条件とP.statusの関係">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="ds-left-join-review-1-c0"><code>P.status</code></th><th scope="col" role="columnheader" id="ds-left-join-review-1-c1">WHERE条件の結果</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="ds-left-join-review-1-r0" headers="ds-left-join-review-1-c0"><code>active</code></th><td role="cell" headers="ds-left-join-review-1-r0 ds-left-join-review-1-c1"><span class="study-comparison__label" aria-hidden="true">WHERE条件の結果</span>残る</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-left-join-review-1-r1" headers="ds-left-join-review-1-c0"><code>inactive</code></th><td role="cell" headers="ds-left-join-review-1-r1 ds-left-join-review-1-c1"><span class="study-comparison__label" aria-hidden="true">WHERE条件の結果</span>消える</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-left-join-review-1-r2" headers="ds-left-join-review-1-c0"><code>NULL</code></th><td role="cell" headers="ds-left-join-review-1-r2 ds-left-join-review-1-c1"><span class="study-comparison__label" aria-hidden="true">WHERE条件の結果</span>消える</td></tr>
  </tbody>
</table>

### ONへ条件を書く場合

全従業員を残したまま、activeなプロジェクトだけ結合したい場合は、条件を `ON` に書きます。

```sql
SELECT E.name, P.project_name
FROM Employees E
LEFT JOIN Projects P
  ON E.id = P.employee_id
 AND P.status = 'active';
```

この場合は、

- 左側の従業員は全員残る
- activeなプロジェクトだけ結合する
- 該当しなければ右側がNULLになる

という結果になります。

### 触って覚える：条件の場所で結果の行が変わる

「WHEREに置く」を押し、SQLの強調行が `AND` から `WHERE` に変わるところと、案件がない鈴木さんの行が結果に残るかを見てください。最初は「ONに置く」が選ばれています。社員は3人で、佐藤さんには進行中の案件、田中さんには終了済みの案件があります。

<link rel="stylesheet" href="{{ '/assets/css/first-step-demos.css' | relative_url }}">
<div class="first-step-demo" data-first-step="join" hidden>
  <fieldset>
    <legend><code>P.status = 'active'</code> を書く場所</legend>
    <label><input type="radio" name="demo-join-mode" value="on" checked> ONに置く</label>
    <label><input type="radio" name="demo-join-mode" value="where"> WHEREに置く</label>
  </fieldset>
  <p id="left-join-demo-sql-title"><strong>現在のSQL</strong></p>
  <div class="first-step-demo__sql" aria-labelledby="left-join-demo-sql-title" role="group"><code>SELECT E.name, P.project_name
FROM Employees E
LEFT JOIN Projects P
  ON E.id = P.employee_id
<mark data-join-clause> AND P.status = 'active';</mark></code></div>
  <p><strong>結合結果</strong></p>
  <ul data-board aria-label="結合結果"></ul>
  <p role="status" data-result></p>
</div>
<noscript><p>ONに条件を書くと、佐藤・鈴木・田中の3行が残り、鈴木と田中の案件はNULLになります。WHEREに書くと、進行中の案件を持つ佐藤だけが残ります。</p></noscript>

<script defer src="{{ '/assets/js/first-step-demos.js' | relative_url }}"></script>

## どんな場面で使う？

### 左側を必ず残したい集計

たとえば、

- 社員一覧に担当案件を付ける
- 全顧客に最新注文情報を付ける
- 全商品に在庫情報を付ける

といった場合です。

右テーブル側の条件をWHEREへ書くと、**対応データがない左側の行まで消える**ことがあるため注意します。

### SQLの結果を読み取る問題

DS検定では、

- LEFT JOINとINNER JOINの違い
- `ON` と `WHERE` の違い
- NULLの扱い

を組み合わせた判断問題として考えると整理しやすいです。

## よくある誤解・混同

### ❌ LEFT JOINなら必ず左側は全部残る

LEFT JOIN直後は残りますが、その後のWHEREで消えることがあります。

### ❌ ONとWHEREはどちらに条件を書いても同じ

違います。

<table class="study-comparison study-comparison--stack" role="table" aria-label="ONとWHEREの判断ポイント">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="ds-left-join-review-2-c0">構文</th><th scope="col" role="columnheader" id="ds-left-join-review-2-c1">判断ポイント</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="ds-left-join-review-2-r0" headers="ds-left-join-review-2-c0"><code>ON</code></th><td role="cell" headers="ds-left-join-review-2-r0 ds-left-join-review-2-c1"><span class="study-comparison__label" aria-hidden="true">判断ポイント</span>結合する相手を制限する</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-left-join-review-2-r1" headers="ds-left-join-review-2-c0"><code>WHERE</code></th><td role="cell" headers="ds-left-join-review-2-r1 ds-left-join-review-2-c1"><span class="study-comparison__label" aria-hidden="true">判断ポイント</span>結合後の行そのものを除外する</td></tr>
  </tbody>
</table>

### ❌ `NULL = 'active'` はfalseとして扱えばよい

SQLのNULL比較は通常の真偽値だけではなくUNKNOWNになります。WHEREではTRUEの行だけが残るため、結果としてNULL行は除外されます。

## まとめ（試験直前用）

- LEFT JOINは左側を残す結合
- `ON` は**結合条件**
- `WHERE` は**結合後の絞り込み**
- 右テーブル条件をWHEREへ書くとNULL行が消える
- **LEFTなのに全件出ない → WHEREを確認する**

## 公式情報・参考リンク

- [PostgreSQL Documentation｜Table Expressions](https://www.postgresql.org/docs/current/queries-table-expressions.html)
  - JOIN条件とWHERE条件の適用位置を確認できる公式ドキュメントです。外部結合では、ONでの条件付けと結合後のWHERE絞り込みで結果が変わる点が重要です。

## 対応スキル項目（ver.6 データエンジニアリング）

- **分類**：ITエンジニアリング
- **スキルカテゴリ**：プログラミング
- **サブカテゴリ**：SQL
- **必須スキル**：◯
- ★ SQLの構文を一通り知っていて、記述・実行できる（DML・DDLの理解、各種JOINの使い分け、集計関数とGROUP BY、CASE文を使用した縦横変換、副問合せやEXISTSの活用など）
- [ver.6 ★1スキルチェックで確認する](/ds/engineering-skillcheck/)
