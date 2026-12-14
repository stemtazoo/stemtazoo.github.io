---
layout: page
title: インデックスとは？検索を速くするデータベースの索引【基本情報技術者試験】
description: インデックスを「検索を速くするために表の列へ設定する索引」として整理し、FE試験で外部キー、主キー、一意制約、正規化との違いを切り分ける判断軸を解説します。
permalink: /fe/database-index/
tags: [fe, fe-technology, database]
fe_section: テクノロジ系
fe_subsection: データベース
fe_order: 40
date: 2026-07-09
last_modified_at: 2026-12-14
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/database-index.png
  width: 1734
  height: 907
  alt: "社員番号107を探す簡略モデルで、索引なしでは社員表を先頭から5行確認し、索引ありでは索引が示す5行目の1行を確認する比較図。索引内部の探索は含まない。"
related_articles:
  - /fe/sql-optimizer/
  - /fe/database-performance-troubleshooting/
  - /fe/dbms-join-algorithms/
---

## まず結論

インデックスとは、**データベースの検索を速くするために、表の列に設定する索引**です。

基本情報技術者試験では、インデックスは **データの格納位置へ効率よくアクセスし、検索速度を上げるための仕組み** と押さえると分かりやすいです。

問題文に **検索速度の向上**、**効率的なアクセス**、**索引** といった表現が出たら、インデックスを疑います。

このページでは、**インデックスそのものの目的と副作用**を中心に扱います。実際に応答性能が低下したとき、SQL・I/O・バッファ・フラグメンテーションのどこを調べるかは、[データベース性能低下の原因と調査方法](/fe/database-performance-troubleshooting/) で整理しています。

<figure style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/database-index-mobile.png" width="1086" height="1448">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/database-index.png" width="1734" height="907" alt="社員番号107を探す簡略モデルで、索引なしでは社員表を先頭から5行確認し、索引ありでは索引が示す5行目の1行を確認する比較図。索引内部の探索は含まない。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
</figure>

## 直感的な説明

インデックスは、本の索引に似ています。

本の中から「スループット」という言葉を探すとき、最初のページから順番に読むと時間がかかります。

でも、巻末の索引を見れば、どのページにあるかをすぐに探せます。

<div class="fe-dbidx-flow">
<p>索引なし<br>
→ 最初から順番に探す</p>
<p>索引あり<br>
→ 目的の場所へ近道できる</p>
</div>

データベースでも同じです。

検索条件によく使う列にインデックスを作ると、目的のデータがある場所へ効率よくアクセスしやすくなります。

## 定義・仕組み

関係データベースでは、表の中に多くの行が保存されています。

インデックスを設定すると、検索対象の列について、データの場所を探しやすくするための補助情報が作られます。

<table class="study-comparison study-comparison--stack" role="table" aria-label="用語と意味">
  <thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="dbidx-table-1-c0">用語</th><th scope="col" role="columnheader" id="dbidx-table-1-c1">意味</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-1-r0" headers="dbidx-table-1-c0">インデックス</th><td role="cell" headers="dbidx-table-1-r0 dbidx-table-1-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>検索を速くするための索引</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-1-r1" headers="dbidx-table-1-c0">表</th><td role="cell" headers="dbidx-table-1-r1 dbidx-table-1-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>データを行と列で管理するもの</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-1-r2" headers="dbidx-table-1-c0">列</th><td role="cell" headers="dbidx-table-1-r2 dbidx-table-1-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>検索条件に使われる項目</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-1-r3" headers="dbidx-table-1-c0">行</th><td role="cell" headers="dbidx-table-1-r3 dbidx-table-1-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>実際のデータ1件分</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-1-r4" headers="dbidx-table-1-c0">格納位置</th><td role="cell" headers="dbidx-table-1-r4 dbidx-table-1-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>データが保存されている場所</td></tr>
  </tbody>
</table>

例えば、社員表で社員番号をよく検索するなら、社員番号の列にインデックスを設定すると検索しやすくなります。

<div class="fe-dbidx-flow">
<p>社員番号で検索することが多い<br>
↓<br>
社員番号列にインデックスを作る<br>
↓<br>
該当する行を探しやすくなる</p>
</div>

ただし、インデックスは万能ではありません。

インデックスを増やしすぎると、行の追加・削除や索引対象の値の変更に伴って索引を維持する必要があり、かえって負担になることがあります。

また、インデックスが存在していても、DBMSが必ずそれを使うとは限りません。表をどのように走査するか、どのインデックスを使うかなどの実行方法は、[SQLオプティマイザとは？実行計画・インデックスとの関係](/fe/sql-optimizer/)で整理しています。

このテーマは、基本情報技術者試験の「データベース」や「SQL」と関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

### 触って覚える：索引あり・なしの検索

同じ社員表から社員番号を探してみましょう。番号は重複しないものとし、1件見つけたら終了する簡略モデルです。索引ありでは、索引から取得した行位置に直接アクセスできると仮定します。

「確認した表の行数」は実際に確認した社員表の行数です。索引内部の探索、ディスクI/O、実行時間は数えません。最初は社員番号107を指定し、「次の行を確認」を押してください。索引ありに切り替えて比較しましょう。

<link rel="stylesheet" href="{{ '/assets/css/fe-database-index-demo.css' | relative_url }}">

<div class="fe-dbidx-demo" data-fe-dbidx>
  <div data-controls hidden>
    <label for="dbidx-target">検索する社員番号</label>
    <select id="dbidx-target" data-target>
      <option>101</option><option>102</option><option>103</option><option>104</option><option>105</option><option>106</option><option selected>107</option><option>108</option><option>999</option>
    </select>
    <fieldset><legend>検索方法</legend>
      <label><input type="radio" name="dbidx-mode" value="scan" checked> 索引なし</label>
      <label><input type="radio" name="dbidx-mode" value="index"> 索引あり</label>
    </fieldset>
    <p data-index hidden></p>
    <p><strong>確認した表の行数：<span data-count>0</span> 行</strong></p>
    <div class="fe-dbidx-actions"><button type="button" data-next>次の行を確認</button><button type="button" data-reset>同じ条件で最初から</button></div>
    <p data-status role="status" aria-live="polite">検索前です。</p>
    <ol class="fe-dbidx-grid" data-rows aria-label="社員表の行"></ol>
  </div>
  <noscript><p>社員表の順序は105、102、108、101、107、103、106、104です。107を先頭から探すと5行、索引から5行目へ直接アクセスすると1行を確認します。索引の探索自体の負担は別にあります。</p></noscript>
</div>
<script src="{{ '/assets/js/fe-database-index-demo.js' | relative_url }}" defer></script>

同じ結果でも確認する表の行数が異なります。実際のDBMSは、件数や検索条件などに応じて索引を使わない場合もあります。索引を作ると保管領域が必要になり、行の追加・削除や索引対象の値の変更では索引の維持も必要です。

## 科目Aでどう出る？

科目Aでは、インデックスを設定する目的を選ぶ問題が出やすいです。

判断するときは、次のように見ます。

<div class="fe-dbidx-flow">
<p>検索を速くする話か<br>
データの場所へ効率よくアクセスする話か<br>
列の値をもとに探しやすくする話か</p>
</div>

選択肢では、次のように切り分けます。

<table class="study-comparison study-comparison--stack" role="table" aria-label="選択肢の方向性と疑う用語">
  <thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="dbidx-table-2-c0">選択肢の方向性</th><th scope="col" role="columnheader" id="dbidx-table-2-c1">疑う用語</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-2-r0" headers="dbidx-table-2-c0">検索速度を向上させる</th><td role="cell" headers="dbidx-table-2-r0 dbidx-table-2-c1"><span class="study-comparison__label" aria-hidden="true">疑う用語</span>インデックス</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-2-r1" headers="dbidx-table-2-c0">別の表の主キーを参照する</th><td role="cell" headers="dbidx-table-2-r1 dbidx-table-2-c1"><span class="study-comparison__label" aria-hidden="true">疑う用語</span>外部キー</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-2-r2" headers="dbidx-table-2-c0">行を一意に識別する</th><td role="cell" headers="dbidx-table-2-r2 dbidx-table-2-c1"><span class="study-comparison__label" aria-hidden="true">疑う用語</span>主キー</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-2-r3" headers="dbidx-table-2-c0">列内の重複を禁止する</th><td role="cell" headers="dbidx-table-2-r3 dbidx-table-2-c1"><span class="study-comparison__label" aria-hidden="true">疑う用語</span>一意制約、主キー制約</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-2-r4" headers="dbidx-table-2-c0">データの重複を減らして更新異常を防ぐ</th><td role="cell" headers="dbidx-table-2-r4 dbidx-table-2-c1"><span class="study-comparison__label" aria-hidden="true">疑う用語</span>正規化</td></tr>
  </tbody>
</table>

FE試験では、インデックスの目的はまず **検索速度の向上** と考えます。

## どんな場面で使う？

SQLやデータベース設計では、検索条件によく使う列と更新頻度を考えてインデックスを選びます。

例えば、次のようなSQLがあるとします。

```sql
SELECT *
FROM employees
WHERE employee_id = 'A001';
```

この場合、`employee_id` で検索しています。

この列にインデックスがあると、該当する行を探しやすくなります。

一方で、更新が多い表では注意が必要です。

<div class="fe-dbidx-flow">
<p>データを追加・更新する<br>
↓<br>
必要に応じて表のデータだけでなく<br>
インデックス情報も更新する</p>
</div>

インデックスを設計するときは、次のように整理します。

1. どの列でよく検索しているか
2. 検索を速くしたいのか
3. 更新や追加が多すぎないか

インデックスは、検索を助ける仕組みですが、設計では使いどころも大切です。

## よくある誤解・混同

インデックスでよくある誤解は、**重複を防ぐための仕組みだと思ってしまうこと**です。

<table class="study-comparison study-comparison--stack" role="table" aria-label="誤解と正しい理解">
  <thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="dbidx-table-3-c0">誤解</th><th scope="col" role="columnheader" id="dbidx-table-3-c1">正しい理解</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-3-r0" headers="dbidx-table-3-c0">インデックスの主目的は重複禁止</th><td role="cell" headers="dbidx-table-3-r0 dbidx-table-3-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>主目的は検索速度の向上</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-3-r1" headers="dbidx-table-3-c0">外部キーと同じ</th><td role="cell" headers="dbidx-table-3-r1 dbidx-table-3-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>外部キーは別表との関係を保つ列</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-3-r2" headers="dbidx-table-3-c0">主キーと同じ</th><td role="cell" headers="dbidx-table-3-r2 dbidx-table-3-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>主キーは行を一意に識別する列</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-3-r3" headers="dbidx-table-3-c0">正規化と同じ</th><td role="cell" headers="dbidx-table-3-r3 dbidx-table-3-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>正規化はデータの重複や更新異常を減らす設計</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dbidx-table-3-r4" headers="dbidx-table-3-c0">インデックスは多いほど必ずよい</th><td role="cell" headers="dbidx-table-3-r4 dbidx-table-3-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>増やしすぎると更新時の負担が増える</td></tr>
  </tbody>
</table>

特に、主キーや一意制約との違いは試験で迷いやすいです。

<div class="fe-dbidx-flow">
<p>インデックス<br>
→ 検索を速くするための索引</p>
<p>主キー<br>
→ 行を一意に識別する列</p>
<p>一意制約<br>
→ 値の重複を禁止する制約</p>
</div>

DBによっては一意インデックスという仕組みもありますが、FE試験で単にインデックスの目的を聞かれたら、まず検索速度の向上を選びます。

## 公式ドキュメントで確認する

インデックスはDBMSによって実装や利用できる種類が異なるため、ここでは具体的な実装例としてPostgreSQLの公式ドキュメントを確認します。

- [PostgreSQL：Indexes（Introduction）](https://www.postgresql.org/docs/current/indexes-intro.html)
- [PostgreSQL：CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html)

PostgreSQLの公式資料でも、インデックスは検索条件に合う行を表全体を走査せずに見つけるために利用できる一方、システム全体のオーバーヘッドも増やすため、適切に使う必要があると説明されています。

FE試験ではDBMS固有のインデックス方式を細かく覚えるより、**検索を速くする代わりに、追加・更新などではインデックスを維持する負担が増える**というトレードオフを押さえます。

## 確認問題

### 問1：インデックスの目的

社員表で社員番号による検索を効率化したい。適切な仕組みはどれか。

- ア：外部キー
- イ：インデックス
- ウ：正規化
- エ：ストアドプロシージャ

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- ア：表間の参照整合性を保つ仕組みです。
- イ：検索対象の行へのアクセスを効率化する索引です。
- ウ：データの重複や更新異常を減らす設計です。
- エ：DBMS側に処理を保存し、呼び出す仕組みです。

</details>

### 問2：検索と更新のトレードオフ

インデックスについて適切な説明はどれか。

- ア：増やすほど、すべてのSQLが必ず速くなる。
- イ：インデックスの主目的は別表の参照整合性を保つことである。
- ウ：検索の効率化が期待できる一方、索引の維持にも負担がかかる。
- エ：作成するとDBMSは必ずその索引を使う。

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

- ア：索引の維持や保管にもコストがかかります。
- イ：参照整合性は外部キー制約の役割です。
- ウ：検索の効率化と更新負荷のバランスを考える必要があります。
- エ：実行計画によっては索引を使わないこともあります。

</details>

## まとめ（試験直前用）

- インデックスは、検索を速くするために表の列へ設定する索引
- 判断キーワードは「検索速度」「効率的なアクセス」「索引」
- 外部キーは、別の表との関係を保つための列
- 主キーや一意制約は、重複を防ぎ一意性を保つための仕組み
- インデックスは検索に役立つが、増やしすぎると更新時の負担が増える

{% include fe_article_footer.html %}
