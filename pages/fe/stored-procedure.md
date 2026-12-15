---
layout: page
title: ストアドプロシージャとは？DBMS側に処理を保存する仕組み【基本情報技術者試験】
description: ストアドプロシージャを、複数のSQLやデータベース処理をDBMS側に保存して呼び出す仕組みとして整理します。通信回数を減らせる理由と、2相コミット、グループコミット、マルチスレッドとの違いを科目Aの判断軸で解説します。
permalink: /fe/stored-procedure/
tags: [fe, fe-technology, database, sql]
fe_section: テクノロジ系
fe_subsection: データベース
fe_order: 30
date: 2026-07-30
last_modified_at: 2026-12-15
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/stored-procedure.png
  width: 1671
  height: 941
  alt: "在庫更新・注文登録・売上記録を個別SQLで送ると要求と応答は3往復、DBMS内に保存した手続きを一括で呼び出すと1往復となる比較図。DBMS内のSQL処理数はどちらも3件。"
---

## まず結論

ストアドプロシージャとは、**複数のSQLやデータベース処理をひとまとまりの手続きとしてDBMS側に保存し、名前を指定して呼び出す仕組み**です。

基本情報技術者試験では、次の表現が判断の決め手になります。

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">よく使う命令群をDBMS側に用意する<br>
    ＋<br>
    クライアントからまとめて呼び出す<br>
    → ストアドプロシージャ</p>
</div>

複数のSQLをクライアントから1回ずつ送る代わりに、DBMS内へ保存した処理を呼び出すため、クライアントとサーバ間の通信回数を減らせます。

<figure style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/stored-procedure-mobile.png" width="1024" height="1536">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/stored-procedure.png" width="1671" height="941" alt="在庫更新・注文登録・売上記録を個別SQLで送ると要求と応答は3往復、DBMS内に保存した手続きを一括で呼び出すと1往復となる比較図。DBMS内のSQL処理数はどちらも3件。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
  <figcaption style="font-size:0.85em;line-height:1.5;margin-top:6px;">簡略例：要求と応答の組を1往復と数えます。</figcaption>
</figure>

## 直感的な説明

ストアドプロシージャは、よく使う作業手順をサーバ側へ登録しておく仕組みと考えると分かりやすいです。

例えば、注文を確定するときに次の処理が必要だとします。

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">1. 在庫数を減らす<br>
    2. 注文履歴を登録する<br>
    3. 売上を記録する</p>
</div>

クライアントから各処理を別々に要求すると、何度も通信が発生します。

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">クライアント → 在庫更新 → DBMS<br>
    クライアント → 注文登録 → DBMS<br>
    クライアント → 売上記録 → DBMS</p>
</div>

ストアドプロシージャでは、この手順をDBMS側に保存しておきます。

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">クライアント<br>
    ↓ 1回呼び出す<br>
    ストアドプロシージャ<br>
    ↓<br>
    DBMS内で複数の処理を実行</p>
</div>

クライアントは、細かいSQLをすべて送る代わりに、保存済みの処理を呼び出します。

## 定義・仕組み

ストアドプロシージャは、データベースに対する一連の処理をまとめ、DBMS内に保存した手続きです。

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">Stored    = 保存された<br>
    Procedure = 手続き</p>
</div>

主な流れは次のとおりです。

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">1. 複数のSQLや処理手順を作成する<br>
    2. DBMS内へ保存する<br>
    3. クライアントから名前を指定して呼び出す<br>
    4. DBMS側で処理を実行する<br>
    5. 必要な結果をクライアントへ返す</p>
</div>

### 通信回数を減らせる理由

複数のSQLを1文ずつ送る場合は、そのたびにクライアントとDBサーバ間で要求と応答が発生します。保存済みの手続きを1回呼び出す方式なら、サーバ内で複数のSQLを実行して結果をまとめて返せるため、通信回数や通信量の削減が期待できます。

### 触って覚える：通信回数を比較しよう

ここではSQLを1文ずつ送り、各処理の応答を待つ方式と、同じ処理を一括で呼び出す方式を比較します。要求回数はクライアントからサーバへの呼出し回数、SQL処理数はDBMS内で実行するSQL文の数です。

**見るポイント：** 「一括呼出し」を選んで、要求回数とSQL処理数のどちらが変わるか確かめましょう。

<link rel="stylesheet" href="{{ '/assets/css/fe-stored-procedure-demo.css' | relative_url }}">

<div class="fe-proc-demo" data-fe-proc-demo>
  <div data-proc-controls hidden>
    <fieldset>
      <legend>呼出し方式</legend>
      <label><input type="radio" name="fe-proc-mode" value="individual" checked> 個別SQL</label>
      <label><input type="radio" name="fe-proc-mode" value="procedure"> 一括呼出し</label>
    </fieldset>
    <label class="fe-proc-demo__count">SQL処理数
      <select data-proc-count>
        <option value="1">1件</option>
        <option value="2">2件</option>
        <option value="3" selected>3件</option>
        <option value="4">4件</option>
        <option value="5">5件</option>
      </select>
    </label>
    <button type="button" data-proc-reset>最初の条件に戻す</button>
  </div>
  <div class="fe-proc-demo__summary" role="status" aria-live="polite" aria-atomic="true">
    <div><span>クライアントからの要求</span><strong data-proc-requests>3回</strong></div>
    <div><span>DBMS内のSQL処理</span><strong data-proc-sql>3件</strong></div>
    <p data-proc-message>個別SQLでは3回の要求・応答が必要です。</p>
  </div>
  <div class="fe-proc-demo__diagram">
    <div class="fe-proc-demo__heads"><strong>クライアント</strong><strong>DBサーバ</strong></div>
    <ol data-proc-flow aria-label="要求と応答の流れ">
      <li><span>SQL 1 →</span><span>SQL 1 実行</span><span>← 結果</span></li>
      <li><span>SQL 2 →</span><span>SQL 2 実行</span><span>← 結果</span></li>
      <li><span>SQL 3 →</span><span>SQL 3 実行</span><span>← 結果</span></li>
    </ol>
  </div>
  <noscript><p>操作できない場合：3件のSQLを個別に送ると要求は3回、一括呼出しでは1回です。DBMS内のSQL処理数はどちらも3件です。</p></noscript>
</div>

<script src="{{ '/assets/js/fe-stored-procedure-demo.js' | relative_url }}" defer></script>

このモデルでは要求と応答の組を1往復と数えます。通信バイト数やディスクアクセス回数を測定しているわけではありません。SQLをまとめても、DBMS内で必要な処理が自動的になくなるわけではありません。また、実際の通信量や処理時間は、返却データ量、DBMS、実装によって変わります。

### トランザクションとの関係

ストアドプロシージャの中で、複数の更新処理をひとまとまりとして扱うことがあります。

この「全部成功したら確定し、途中で失敗したら取り消す」という考え方は、[トランザクション](/fe/transaction/)と関係します。

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">ストアドプロシージャ<br>
    → DBMS側に保存した処理手順</p>
  <p style="margin:0 0 .6em;">トランザクション<br>
    → 途中で分けてはいけない処理単位</p>
</div>

同じものではないので、役割を分けて覚えます。

このテーマは、基本情報技術者試験の「データベース」と関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、目的や仕組みの説明から用語を選ぶ問題が中心です。

<table id="proc-mobile-1" class="study-comparison study-comparison--stack" role="table" aria-label="問題文の表現と選ぶ用語">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="proc-mobile-1-c0">問題文の表現</th><th scope="col" role="columnheader" id="proc-mobile-1-c1">選ぶ用語</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-1-r0" headers="proc-mobile-1-c0">よく使う命令群をDBMS側に保存する</th>
      <td role="cell" headers="proc-mobile-1-r0 proc-mobile-1-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>ストアドプロシージャ</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-1-r1" headers="proc-mobile-1-c0">複数のデータベース処理をまとめて呼び出す</th>
      <td role="cell" headers="proc-mobile-1-r1 proc-mobile-1-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>ストアドプロシージャ</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-1-r2" headers="proc-mobile-1-c0">複数サイトの更新可否を確認して全体を確定する</th>
      <td role="cell" headers="proc-mobile-1-r2 proc-mobile-1-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>2相コミット</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-1-r3" headers="proc-mobile-1-c0">複数のコミットログをまとめてディスクへ書き込む</th>
      <td role="cell" headers="proc-mobile-1-r3 proc-mobile-1-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>グループコミット</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-1-r4" headers="proc-mobile-1-c0">1つのプロセス内で複数の処理単位を並行実行する</th>
      <td role="cell" headers="proc-mobile-1-r4 proc-mobile-1-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>マルチスレッド</td>
    </tr>
  </tbody>
</table>

問題文では、まず「何をどこへ保存するのか」を確認します。

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">SQLや処理手順をDBMSへ保存<br>
    → ストアドプロシージャ</p>
</div>

「大量のSQL文が発生し、クライアントとサーバ間の通信負荷が問題」という条件なら、DBMS側に処理をまとめて呼び出せるストアドプロシージャが判断候補になります。

次に、「何の負荷を減らしたいのか」を見ます。

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">クライアントとサーバ間の通信回数<br>
    → ストアドプロシージャ</p>
  <p style="margin:0 0 .6em;">コミットログのディスク書込み回数<br>
    → グループコミット</p>
  <p style="margin:0 0 .6em;">サーバ内の並行処理<br>
    → マルチスレッド</p>
</div>

### 通信の削減とDB内部の負荷を区別する

ストアドプロシージャの利点を問われたら、**どこで何が減るのか**を確認します。

<ul>
  <li><strong>クライアントとサーバ間の通信：</strong>複数の要求をまとめられるので削減が期待できる。</li>
  <li><strong>DBファイルへのアクセス量：</strong>同じSQL処理が必要なら、呼出し方法だけで減るとは限らない。</li>
  <li><strong>サーバのメモリ使用量：</strong>処理内容や実行計画に依存し、削減は保証されない。</li>
  <li><strong>DBファイルの格納領域：</strong>手続きを保存しても、データ自体が自動的に圧縮されるわけではない。</li>
</ul>

試験では、通信負荷の軽減と、サーバ内部の資源使用量の削減を区別しましょう。

### 選択肢を切る順番

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">1. DBMS側に命令群を保存するか<br>
    2. クライアントからまとめて呼び出すか<br>
    3. 通信回数の削減が目的か</p>
</div>

この3点がそろえば、ストアドプロシージャを選びます。

### インデックス・動的SQL・再編成との切り分け

性能改善に見える選択肢が並んだときは、**何を改善する技術か**で切ります。

<table id="proc-mobile-2" class="study-comparison study-comparison--stack" role="table" aria-label="選択肢の方向性と主に改善・実現するもの">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="proc-mobile-2-c0">選択肢の方向性</th><th scope="col" role="columnheader" id="proc-mobile-2-c1">主に改善・実現するもの</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-2-r0" headers="proc-mobile-2-c0"><a href="/fe/database-index/">インデックス</a></th>
      <td role="cell" headers="proc-mobile-2-r0 proc-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">主に改善・実現するもの</span>検索・アクセス効率</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-2-r1" headers="proc-mobile-2-c0">ストアドプロシージャ</th>
      <td role="cell" headers="proc-mobile-2-r1 proc-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">主に改善・実現するもの</span>DB側への処理集約、通信回数の削減</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-2-r2" headers="proc-mobile-2-c0">データベース再編成</th>
      <td role="cell" headers="proc-mobile-2-r2 proc-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">主に改善・実現するもの</span>断片化などデータ配置の整理</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-2-r3" headers="proc-mobile-2-c0">動的SQL</th>
      <td role="cell" headers="proc-mobile-2-r3 proc-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">主に改善・実現するもの</span>実行時の条件に応じたSQL文の組立て</td>
    </tr>
  </tbody>
</table>

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">検索を速くしたい<br>
    → インデックス</p>
  <p style="margin:0 0 .6em;">大量のSQLによる通信負荷を減らしたい<br>
    → ストアドプロシージャ</p>
  <p style="margin:0 0 .6em;">実行時にSQLを組み立てたい<br>
    → 動的SQL</p>
  <p style="margin:0 0 .6em;">断片化などを整理したい<br>
    → データベース再編成</p>
</div>

なお、**動的SQL＝通信量を増やす仕組み**と覚えるのは正確ではありません。動的SQLの本質は、実行時にSQL文を組み立てることです。通信量はシステム構成や実装によって変わります。

## どんな場面で使う？

ストアドプロシージャは、同じデータベース処理を複数のクライアントから繰り返し利用する場面で使われます。

例えば、次のような処理です。

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">注文確定<br>
    月次集計<br>
    在庫引当て<br>
    請求情報の登録</p>
</div>

処理をDBMS側にまとめることで、次の効果を期待できます。

- クライアントとサーバ間の通信回数を減らす
- 複数の処理を共通化する
- クライアント側の処理を簡潔にする
- データベース操作をDBMS側へ集約する

一方で、DBMS製品ごとに記述方法が異なる場合があります。そのため、試験では製品固有の文法よりも、**DBMS側に保存して呼び出す役割**を押さえることが大切です。

## よくある誤解・混同

### ストアドプロシージャとインデックス

インデックスは検索を効率化するための索引です。ストアドプロシージャは、処理をDBMS側に保存して呼び出す仕組みです。

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">検索速度が問題<br>
    → インデックス</p>
  <p style="margin:0 0 .6em;">クライアント―DBサーバ間の通信が問題<br>
    → ストアドプロシージャ</p>
</div>

### ストアドプロシージャと動的SQL

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">SQLなどの処理をDBMS側に保存して呼び出す<br>
    → ストアドプロシージャ</p>
  <p style="margin:0 0 .6em;">実行時にSQL文を組み立てる<br>
    → 動的SQL</p>
</div>

「SQL」という言葉だけで判断せず、**保存済み処理を呼び出すのか、実行時にSQLを作るのか**を確認します。

### ストアドプロシージャと2相コミット

<table id="proc-mobile-3" class="study-comparison study-comparison--stack" role="table" aria-label="用語と目的">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="proc-mobile-3-c0">用語</th><th scope="col" role="columnheader" id="proc-mobile-3-c1">目的</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-3-r0" headers="proc-mobile-3-c0">ストアドプロシージャ</th>
      <td role="cell" headers="proc-mobile-3-r0 proc-mobile-3-c1"><span class="study-comparison__label" aria-hidden="true">目的</span>DBMS側に処理を保存し、まとめて呼び出す</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-3-r1" headers="proc-mobile-3-c0"><a href="/fe/two-phase-commit/">2相コミット</a></th>
      <td role="cell" headers="proc-mobile-3-r1 proc-mobile-3-c1"><span class="study-comparison__label" aria-hidden="true">目的</span>分散DBで複数サイトの更新結果をそろえる</td>
    </tr>
  </tbody>
</table>

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">命令群を保存して呼び出す<br>
    → ストアドプロシージャ</p>
  <p style="margin:0 0 .6em;">全参加者へ更新可能か確認する<br>
    → 2相コミット</p>
</div>

### ストアドプロシージャとグループコミット

グループコミットは、複数のトランザクションのコミットログをまとめてディスクへ書き込む仕組みです。

<table id="proc-mobile-4" class="study-comparison study-comparison--stack" role="table" aria-label="用語とまとめるものと主な目的">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="proc-mobile-4-c0">用語</th><th scope="col" role="columnheader" id="proc-mobile-4-c1">まとめるもの</th><th scope="col" role="columnheader" id="proc-mobile-4-c2">主な目的</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-4-r0" headers="proc-mobile-4-c0">ストアドプロシージャ</th>
      <td role="cell" headers="proc-mobile-4-r0 proc-mobile-4-c1"><span class="study-comparison__label" aria-hidden="true">まとめるもの</span>SQLやデータベース処理</td>
      <td role="cell" headers="proc-mobile-4-r0 proc-mobile-4-c2"><span class="study-comparison__label" aria-hidden="true">主な目的</span>通信回数の削減・処理の共通化</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="proc-mobile-4-r1" headers="proc-mobile-4-c0">グループコミット</th>
      <td role="cell" headers="proc-mobile-4-r1 proc-mobile-4-c1"><span class="study-comparison__label" aria-hidden="true">まとめるもの</span>複数のコミットログ</td>
      <td role="cell" headers="proc-mobile-4-r1 proc-mobile-4-c2"><span class="study-comparison__label" aria-hidden="true">主な目的</span>ディスク書込みの効率化</td>
    </tr>
  </tbody>
</table>

「まとめる」という言葉だけで判断せず、何をまとめるかを確認します。

### ストアドプロシージャとマルチスレッド

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">ストアドプロシージャ<br>
    → DBMSに保存した処理を呼び出す</p>
  <p style="margin:0 0 .6em;">マルチスレッド<br>
    → 1つのプロセス内で複数の処理単位を動かす</p>
</div>

マルチスレッドはサーバ内の並行処理に関する仕組みであり、SQLや命令群をDBMSへ保存する仕組みではありません。

### ストアドプロシージャとトランザクション

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">ストアドプロシージャ<br>
    → 処理手順をどこに保存するか</p>
  <p style="margin:0 0 .6em;">トランザクション<br>
    → どこまでを一括して確定・取消しするか</p>
</div>

複数のSQLを扱う点は似ていますが、判断する観点が違います。トランザクションの基本は、[トランザクションとは？](/fe/transaction/)で整理しています。

## 一次情報で確認する

### IPAの基本情報技術者試験シラバス

FEで学ぶ知識・技能の範囲は、IPAの「基本情報技術者試験（レベル2）シラバス」で確認できます。現行版は **Ver.9.2** です。

- [IPA：試験要綱・シラバスについて](https://www.ipa.go.jp/shiken/syllabus/gaiyou.html)

### DBMSの公式ドキュメントで実装例を確認する

ストアドプロシージャの具体的な構文や機能はDBMS製品によって異なります。ここでは一般的な仕組みを確認するための**実装例**として、DBMSベンダー・プロジェクトの公式ドキュメントを参照します。

PostgreSQLでは、`CREATE PROCEDURE` でprocedureを定義し、`CALL` でprocedureを実行します。

- [PostgreSQL：CREATE PROCEDURE](https://www.postgresql.org/docs/current/sql-createprocedure.html)
- [PostgreSQL：CALL](https://www.postgresql.org/docs/current/sql-call.html)

Oracle Databaseでも、`CREATE PROCEDURE` によって名前を指定して呼び出せるprocedureを作成できます。

- [Oracle Database：CREATE PROCEDURE](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/CREATE-PROCEDURE.html)

これらは製品ごとの実装例なので、FEでは構文を暗記する必要はありません。

<div class="fe-proc-explanation" style="margin:1rem 0;padding:.75rem 1rem;border:1px solid #c5d4df;border-radius:8px;background:#f1f5f9;color:#243b4b;white-space:normal;overflow-wrap:anywhere;word-break:normal;line-break:strict;">
  <p style="margin:0 0 .6em;">処理手順をDBMS側に用意する<br>
    ↓<br>
    クライアントから名前を指定して呼び出す<br>
    ↓<br>
    DBMS側で一連の処理を実行する</p>
</div>

という共通する仕組みを押さえます。

なお、**通信回数・通信量を減らせることは、複数の要求をDBMS側の処理へまとめられる場合に期待できる効果**です。ストアドプロシージャを使えば必ず通信量や処理時間が減る、と一般化しないようにします。

## まとめ（試験直前用）

- ストアドプロシージャは、SQLや処理手順をDBMS側に保存する仕組み
- クライアントからまとめて呼び出し、通信回数を減らせる場合がある
- 複数サイトの更新をそろえるのは2相コミット
- コミットログの書込みをまとめるのはグループコミット
- サーバ内の並行処理はマルチスレッド
- 検索速度の改善はインデックス、通信負荷の軽減はストアドプロシージャ
- 動的SQLは実行時にSQLを組み立てる仕組み
- 「何の負荷を減らしたいか」で選択肢を切る

{% include fe_article_footer.html %}
