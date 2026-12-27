---
layout: page
title: 状態遷移図の読み方｜矢印を4ステップで追う【基本情報技術者試験】
description: 状態遷移図を「状態が、イベントをきっかけに別の状態へ変わる図」として整理し、適するシステムの見分け方、数値を表す状態の読み方、シーケンス図・タイミング図・フローチャートとの違いをFE科目A向けに解説します。
permalink: /fe/state-transition-diagram/
tags: [fe, fe-technology, system-development]
fe_section: テクノロジ系
fe_subsection: システム開発技術
fe_order: 100
date: 2026-07-07
last_modified_at: 2026-12-27
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/state-transition-diagram.png"
  width: 1200
  height: 630
  alt: "設備の停止中から起動ボタンで運転中へ、異常検知で異常停止へ、リセットで停止中へ戻る状態遷移図。矢印はイベントによる状態の変化を示す。"
---

## まず結論

状態遷移図（じょうたいせんいず）とは、**システムの状態と、イベントなどをきっかけに起こる状態の変化を、図形と矢印で表した図**です。

基本情報技術者試験では、次の3語を見つけたら状態遷移図を疑います。

- 状態
- イベント
- 遷移

特に、**現在の状態によって次の動きが変わる**ことが判断のポイントです。

このページでは、**状態・イベント・遷移を図として表す考え方**を中心に扱います。入力列を順に追って次状態を求める表形式の問題は、[状態遷移表とは？](/fe/state-transition-table/) で整理しています。

**現在の状態 ＋ 入力・イベント → 次の状態**

矢印に条件が付いている場合は、条件を満たすかどうかも確認します。

単なる集計や料金計算より、センサー入力やボタン操作によって運転状態が切り替わる制御システムに向いています。

## 直感的な説明

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/state-transition-diagram.png" width="1200" height="630"
       alt="設備の停止中から起動ボタンで運転中へ、異常検知で異常停止へ、リセットで停止中へ戻る状態遷移図。矢印はイベントによる状態の変化を示す。" loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

状態遷移図は、システムの「今いる場所」と「次へ進むきっかけ」を表した地図のようなものです。

例えば、信号機なら次のように状態が変わります。

- 青 → 黄（一定時間が経過）
- 黄 → 赤（一定時間が経過）
- 赤 → 青（一定時間が経過）

ここでは、青・黄・赤が**状態**、時間の経過が**イベント**、青から黄へ変わることが**遷移**です。

単に処理が上から下へ進むのではなく、今どの状態にいるかによって次の動きが決まります。

例えば温度制御では、現在の運転状態と温度の条件に応じて処理が変わります。

- 停止中で温度が設定値を下回る → 加温中
- 加温中で温度が設定値に達する → 停止中

このようなシステムを整理するのに、状態遷移図が向いています。

### 状態遷移図の読み方：矢印を4ステップで追う

「状態遷移図」の言葉の読み方は**じょうたいせんいず**です。ここでは、**図に描かれた状態変化の読み取り方**を説明します。

1. **初期状態を探す**：最初にどの状態から始まるか確認します。
2. **入力やイベントを1つ読む**：例えば「起動ボタンを押す」です。
3. **今の状態から出る矢印をたどる**：そのイベントが書かれ、指定された条件を満たす矢印を選びます。
4. **矢印の先を次の状態とする**：次のイベントがあれば、そこから繰り返します。

例えば、設備制御の状態遷移図に次の矢印があるとします。

- 停止中 → 運転中（起動）
- 運転中 → 異常停止（異常検知）
- 異常停止 → 停止中（リセット）

初期状態を「停止中」、イベントの順番を「起動 → 異常検知 → リセット」とすると、次のように読めます。

<table class="study-trace-table" role="table" aria-label="イベントを順に処理する例">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-state-diagram-trace-c0">順番・今の状態とイベント</th><th role="columnheader" scope="col" id="fe-state-diagram-trace-c1">次の状態</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-trace-r0" headers="fe-state-diagram-trace-c0">1. 停止中で起動</th>
      <td role="cell" headers="fe-state-diagram-trace-r0 fe-state-diagram-trace-c1">運転中</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-trace-r1" headers="fe-state-diagram-trace-c0">2. 運転中で異常検知</th>
      <td role="cell" headers="fe-state-diagram-trace-r1 fe-state-diagram-trace-c1">異常停止</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-trace-r2" headers="fe-state-diagram-trace-c0">3. 異常停止でリセット</th>
      <td role="cell" headers="fe-state-diagram-trace-r2 fe-state-diagram-trace-c1">停止中</td>
    </tr>
  </tbody>
</table>

**ポイントは、毎回「今いる状態」を更新してから、次の矢印を探すこと**です。矢印が存在しないイベントは、図や問題文で扱いを確認します。仕様が未定義なら、状態が変化しないと決めつけないようにしましょう。

なお、**状態遷移表**の行と列を追う問題は、[状態遷移表の読み方](/fe/state-transition-table/)で詳しく扱います。

### 触って覚える：イベントから次の状態をたどる

**見るポイント：** 最初は停止中です。まず「起動」を押し、どの状態と矢印が強調されるか見てください。

次に「異常検知」や「リセット」を押して、今の状態に対応する矢印をたどります。図にないイベントも試してみましょう。次の状態の予想は省略できます。

ここでは次の**3本の矢印だけ**を持つ設備を扱います。「リセット」は異常停止中の設備を停止中へ戻すイベントで、操作の「最初から」は教材の履歴を初期化する機能です。

<link rel="stylesheet" href="{{ '/assets/css/fe-state-transition.css' | relative_url }}">

<div id="fe-state-demo" class="fe-state-demo" aria-label="設備制御の状態遷移を操作する教材">
  <p><strong>初期状態：停止中</strong></p>
  <svg class="fe-state-demo__diagram" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 224" width="280" height="224" role="img" aria-labelledby="fe-state-svg-title fe-state-svg-desc">
    <title id="fe-state-svg-title">設備制御の状態遷移図</title>
    <desc id="fe-state-svg-desc">停止中から起動で運転中へ、運転中から異常検知で異常停止へ、異常停止からリセットで停止中へ戻る。現在の状態は太い枠と「現在」、直前に通過した矢印は太線で示す。現在の状態と操作結果は図の下にも表示する。</desc>
    <rect width="280" height="224" rx="8" fill="#fff"/>
    <g class="fe-state-demo__edge" data-transition="停止中:起動">
      <path d="M106 47 H174 M166 42 L174 47 L166 52"/>
      <text x="140" y="32" text-anchor="middle">起動</text>
    </g>
    <g class="fe-state-demo__edge" data-transition="運転中:異常検知">
      <path d="M223 76 V186 H189 M197 181 L189 186 L197 191"/>
      <text x="210" y="132" text-anchor="end">異常検知</text>
    </g>
    <g class="fe-state-demo__edge" data-transition="異常停止:リセット">
      <path d="M91 186 H57 V76 M52 84 L57 76 L62 84"/>
      <text x="70" y="132">リセット</text>
    </g>
    <g class="fe-state-demo__node is-current" data-state="停止中" aria-current="step">
      <rect x="8" y="22" width="98" height="54" rx="9"/>
      <text x="57" y="44" text-anchor="middle">停止中</text>
      <text class="fe-state-demo__current-label" x="57" y="64" text-anchor="middle">現在</text>
    </g>
    <g class="fe-state-demo__node" data-state="運転中">
      <rect x="174" y="22" width="98" height="54" rx="9"/>
      <text x="223" y="44" text-anchor="middle">運転中</text>
      <text class="fe-state-demo__current-label" x="223" y="64" text-anchor="middle">現在</text>
    </g>
    <g class="fe-state-demo__node" data-state="異常停止">
      <rect x="91" y="159" width="98" height="54" rx="9"/>
      <text x="140" y="181" text-anchor="middle">異常停止</text>
      <text class="fe-state-demo__current-label" x="140" y="201" text-anchor="middle">現在</text>
    </g>
  </svg>
  <p class="fe-state-demo__legend">太い枠＋「現在」：今の状態 ／ 太い矢印：直前に通った遷移</p>
  <p>現在の状態：<strong data-current>停止中</strong></p>
  <label for="fe-state-prediction">次の状態を予想する（省略可）</label>
  <select id="fe-state-prediction" data-guess>
    <option value="">予想しないで進む</option>
    <option value="停止中">停止中</option>
    <option value="運転中">運転中</option>
    <option value="異常停止">異常停止</option>
  </select>
  <p><strong>イベントを発生させる</strong></p>
  <div class="fe-state-demo__controls">
    <button type="button" data-event="起動">起動</button>
    <button type="button" data-event="異常検知">異常検知</button>
    <button type="button" data-event="リセット">リセット</button>
    <button type="button" data-reset>最初から</button>
  </div>
  <div class="fe-state-demo__result">
    <p data-feedback role="status" aria-live="polite" aria-atomic="true">初期状態は「停止中」です。まず「起動」を押して、状態と矢印を見てみましょう。</p>
    <p><strong>操作履歴</strong></p>
    <ol data-history><li>まだ操作していません。</li></ol>
  </div>
</div>
<noscript>
  <p>JavaScriptが無効でも矢印を追えます。停止中から「起動」で運転中、「異常検知」で異常停止、「リセット」で停止中に戻ります。例えば停止中に「異常検知」を押した場合、この図にはその矢印の指定がありません。</p>
</noscript>
<script src="{{ '/assets/js/fe-state-transition.js' | relative_url }}" defer></script>

## 定義・仕組み

状態遷移図では、主に次の要素を見ます。

<table class="study-comparison study-comparison--stack" role="table" aria-label="状態遷移図の主な要素">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-state-diagram-elements-c0">要素</th><th role="columnheader" scope="col" id="fe-state-diagram-elements-c1">意味</th><th role="columnheader" scope="col" id="fe-state-diagram-elements-c2">例</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-elements-r0" headers="fe-state-diagram-elements-c0">状態</th>
      <td role="cell" headers="fe-state-diagram-elements-r0 fe-state-diagram-elements-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>ある期間続く対象の状況</td>
      <td role="cell" headers="fe-state-diagram-elements-r0 fe-state-diagram-elements-c2"><span class="study-comparison__label" aria-hidden="true">例</span>待機中、処理中</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-elements-r1" headers="fe-state-diagram-elements-c0">イベント</th>
      <td role="cell" headers="fe-state-diagram-elements-r1 fe-state-diagram-elements-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>遷移のきっかけとなる出来事</td>
      <td role="cell" headers="fe-state-diagram-elements-r1 fe-state-diagram-elements-c2"><span class="study-comparison__label" aria-hidden="true">例</span>ボタン押下、時間経過</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-elements-r2" headers="fe-state-diagram-elements-c0">遷移</th>
      <td role="cell" headers="fe-state-diagram-elements-r2 fe-state-diagram-elements-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>状態間を移ること（同じ状態への遷移もある）</td>
      <td role="cell" headers="fe-state-diagram-elements-r2 fe-state-diagram-elements-c2"><span class="study-comparison__label" aria-hidden="true">例</span>待機中から処理中へ</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-elements-r3" headers="fe-state-diagram-elements-c0">ガード条件</th>
      <td role="cell" headers="fe-state-diagram-elements-r3 fe-state-diagram-elements-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>遷移できるかを判定する条件</td>
      <td role="cell" headers="fe-state-diagram-elements-r3 fe-state-diagram-elements-c2"><span class="study-comparison__label" aria-hidden="true">例</span>温度が設定値以上</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-elements-r4" headers="fe-state-diagram-elements-c0">動作</th>
      <td role="cell" headers="fe-state-diagram-elements-r4 fe-state-diagram-elements-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>遷移時や状態への出入りなどで実行する処理</td>
      <td role="cell" headers="fe-state-diagram-elements-r4 fe-state-diagram-elements-c2"><span class="study-comparison__label" aria-hidden="true">例</span>表示を更新する</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-elements-r5" headers="fe-state-diagram-elements-c0">初期状態</th>
      <td role="cell" headers="fe-state-diagram-elements-r5 fe-state-diagram-elements-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>処理を開始するときにいる状態</td>
      <td role="cell" headers="fe-state-diagram-elements-r5 fe-state-diagram-elements-c2"><span class="study-comparison__label" aria-hidden="true">例</span>起動直後の待機中</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-elements-r6" headers="fe-state-diagram-elements-c0">終了状態</th>
      <td role="cell" headers="fe-state-diagram-elements-r6 fe-state-diagram-elements-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>モデル化した処理が完了したことを表す状態</td>
      <td role="cell" headers="fe-state-diagram-elements-r6 fe-state-diagram-elements-c2"><span class="study-comparison__label" aria-hidden="true">例</span>注文処理の完了</td>
    </tr>
  </tbody>
</table>

### 状態遷移図の記号と矢印のラベル

状態を囲む図形は「今どこにいるか」、矢印は「どちらへ移るか」を示します。UMLのステートマシン図では、状態は角の丸い長方形、開始点は黒丸、終了状態は二重の丸（内側が黒丸）で表すのが一般的です。開始点自体は通常の状態ではありません。また、試験のオートマトンでは円で状態を表す場合もあるので、問題文の凡例を優先します。

矢印の基本的な読み方は **状態A → 状態B（イベント）** です。UMLでは、イベントに加えて、遷移が許可される条件（ガード）と遷移時の動作も矢印に記述できます。

例えば、待機中から処理中へ移る矢印のラベルが次の場合です。

`開始ボタン [準備完了] / 表示更新`

- 開始ボタン：遷移のきっかけとなるイベント
- 準備完了：遷移を許可するガード条件
- 表示更新：遷移に伴って実行する動作

開始ボタンを押しても準備が完了していなければ、この矢印は選べません。同じイベントでも状態やガード条件によって結果が変わります。これは学習用に簡略化した例です。

[OMG：UML 2.5.1（公式仕様の公開ページ）](https://www.omg.org/spec/UML/2.5.1/) の StateMachines がUMLの状態・遷移の仕様を扱います。また、状態機械を実装するための別の標準である [W3C：SCXML 1.0、3.5 transition](https://www.w3.org/TR/scxml/#transition) にも、イベント・ガード条件・実行する処理が定義されています。

例えば、注文処理なら次のように整理できます。

- 未注文 → 受付済み（注文確定）
- 受付済み → 発送済み（発送）
- 受付済み → 取消済み（取消し）

重要なのは、矢印が単なる処理順ではなく、**イベントによる状態の変化**を表していることです。

### 状態と動作の違い

状態は、ある期間続く状況です。

動作は、その状態へ移るときや、その状態にいる間に実行する処理です。

- 状態：加温中
- 動作：ヒーターをONにする

状態と処理を同じものとして考えないようにします。

### 自己遷移

イベントが起きても、同じ状態にとどまることがあります。

- 入力待ち → 入力待ち（無効な入力）

同じ状態へ戻る矢印が明示されているものを**自己遷移**と呼びます。自己遷移でも動作や出力が発生する場合があります。矢印がなく、イベントの扱いが未定義である場合とは区別しましょう。

[IPA：基本情報技術者試験シラバス Ver.1.9.2（2026年12月22日掲載）](https://www.ipa.go.jp/shiken/syllabus/dbu78f0000005ve1-att/syllabus_fe_ver1_9_2.pdf#page=65) では、構造化手法の用語例に状態遷移図が挙げられています。試験対策では図の用途だけでなく、状態を更新しながら矢印を追う力も重要です。受験年度に対応する資料は [IPA：試験要綱・シラバス](https://www.ipa.go.jp/shiken/syllabus/gaiyou.html) で確認できます。

## 科目Aでどう出る？

科目Aでは、状態遷移図を使うのに適したシステムや、他の図との違いを問われます。

まず、次の3点を確認します。

1. 複数の状態がある
2. イベントで状態が変わる
3. 現在の状態によって次の動作が変わる

### 状態遷移図が適するシステム

次のようなシステムは、状態遷移図と相性がよいです。

- センサー情報によって運転状態を切り替える制御システム
- 待機・処理中・完了・異常などの状態を持つシステム
- ボタン操作や時間経過で状態が変わるシステム
- 通信の接続中・切断中・再接続中を管理するシステム

例えば温室制御では、センサー値をきっかけに加温、冷却、停止などが切り替わります。

- 停止中 → 加温中（温度低下）
- 加温中 → 停止中（設定温度到達）
- 停止中 → 冷却中（温度上昇）

これは、状態遷移図で表すのに適した典型例です。

### 状態遷移図が中心ではないシステム

次のような処理では、状態遷移図が最適とは限りません。

<table class="study-comparison study-comparison--stack" role="table" aria-label="システムの目的と適する表現">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-state-diagram-system-c0">システム</th><th role="columnheader" scope="col" id="fe-state-diagram-system-c1">主な処理</th><th role="columnheader" scope="col" id="fe-state-diagram-system-c2">向きやすい表現</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-system-r0" headers="fe-state-diagram-system-c0">在庫棚卸</th>
      <td role="cell" headers="fe-state-diagram-system-r0 fe-state-diagram-system-c1"><span class="study-comparison__label" aria-hidden="true">主な処理</span>月末在庫を集計する</td>
      <td role="cell" headers="fe-state-diagram-system-r0 fe-state-diagram-system-c2"><span class="study-comparison__label" aria-hidden="true">向きやすい表現</span>処理フロー、データベース設計</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-system-r1" headers="fe-state-diagram-system-c0">稼働状況レポート</th>
      <td role="cell" headers="fe-state-diagram-system-r1 fe-state-diagram-system-c1"><span class="study-comparison__label" aria-hidden="true">主な処理</span>測定値を日次集計する</td>
      <td role="cell" headers="fe-state-diagram-system-r1 fe-state-diagram-system-c2"><span class="study-comparison__label" aria-hidden="true">向きやすい表現</span>データフロー、帳票設計</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-system-r2" headers="fe-state-diagram-system-c0">水道料金計算</th>
      <td role="cell" headers="fe-state-diagram-system-r2 fe-state-diagram-system-c1"><span class="study-comparison__label" aria-hidden="true">主な処理</span>使用量から料金を求める</td>
      <td role="cell" headers="fe-state-diagram-system-r2 fe-state-diagram-system-c2"><span class="study-comparison__label" aria-hidden="true">向きやすい表現</span>決定表、フローチャート</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-system-r3" headers="fe-state-diagram-system-c0">温室制御</th>
      <td role="cell" headers="fe-state-diagram-system-r3 fe-state-diagram-system-c1"><span class="study-comparison__label" aria-hidden="true">主な処理</span>センサー値で運転状態を切り替える</td>
      <td role="cell" headers="fe-state-diagram-system-r3 fe-state-diagram-system-c2"><span class="study-comparison__label" aria-hidden="true">向きやすい表現</span>状態遷移図</td>
    </tr>
  </tbody>
</table>

「稼働状態を測定する」のように、問題文に**状態**という言葉があっても、状態間の遷移を設計するとは限りません。

**状態を記録・集計することと、イベントによって状態が変化することは別です。**

### 他の図との切り分け

<table class="study-comparison study-comparison--stack" role="table" aria-label="表したい内容と適する図">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-state-diagram-compare-c0">問題文のキーワード</th><th role="columnheader" scope="col" id="fe-state-diagram-compare-c1">選びやすい図</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-compare-r0" headers="fe-state-diagram-compare-c0">状態・イベント・遷移</th>
      <td role="cell" headers="fe-state-diagram-compare-r0 fe-state-diagram-compare-c1"><span class="study-comparison__label" aria-hidden="true">選びやすい図</span>状態遷移図</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-compare-r1" headers="fe-state-diagram-compare-c0">メッセージを送る順番</th>
      <td role="cell" headers="fe-state-diagram-compare-r1 fe-state-diagram-compare-c1"><span class="study-comparison__label" aria-hidden="true">選びやすい図</span>シーケンス図</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-compare-r2" headers="fe-state-diagram-compare-c0">オブジェクト同士のつながり</th>
      <td role="cell" headers="fe-state-diagram-compare-r2 fe-state-diagram-compare-c1"><span class="study-comparison__label" aria-hidden="true">選びやすい図</span>コミュニケーション図</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-compare-r3" headers="fe-state-diagram-compare-c0">時間に伴う状態や値の変化</th>
      <td role="cell" headers="fe-state-diagram-compare-r3 fe-state-diagram-compare-c1"><span class="study-comparison__label" aria-hidden="true">選びやすい図</span>タイミング図</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-compare-r4" headers="fe-state-diagram-compare-c0">処理手順・分岐・繰返し</th>
      <td role="cell" headers="fe-state-diagram-compare-r4 fe-state-diagram-compare-c1"><span class="study-comparison__label" aria-hidden="true">選びやすい図</span>フローチャート、アクティビティ図</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-compare-r5" headers="fe-state-diagram-compare-c0">条件と処理の組合せ</th>
      <td role="cell" headers="fe-state-diagram-compare-r5 fe-state-diagram-compare-c1"><span class="study-comparison__label" aria-hidden="true">選びやすい図</span>決定表</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-state-diagram-compare-r6" headers="fe-state-diagram-compare-c0">データの流れ</th>
      <td role="cell" headers="fe-state-diagram-compare-r6 fe-state-diagram-compare-c1"><span class="study-comparison__label" aria-hidden="true">選びやすい図</span>データフロー図</td>
    </tr>
  </tbody>
</table>

一方、オブジェクト間のメッセージ交換を表したい場合は、[シーケンス図とコミュニケーション図の違い](/fe/sequence-communication-diagram/)を使います。

### 試験中の判断手順

1. 複数の状態が書かれているか
2. 状態を変えるイベントがあるか
3. 現在の状態によって次の処理が変わるか
4. 単なる集計・計算・帳票出力ではないか

特に覚えたい判断基準は次です。

**状態を持ち、イベントで切り替わる → 状態遷移図**

### 矢印に「入力／出力」が書かれた問題

[IPA：科目Aサンプル問題 問4（問題冊子5ページ）](https://www.ipa.go.jp/shiken/syllabus/henkou/2022/ssf7ph000000h5tb-att/fe_kamoku_a_set_sample_qs.pdf#page=5) は、状態遷移図に入力列を与えて、対応する出力列を求める形式です。この形式では、矢印のラベルの左側を入力、右側を出力として読みます（UMLの動作表記とは区別し、問題文の指定に従います）。

別の学習用の小さな例で確認しましょう。ランプが消灯している状態をS0、点灯している状態をS1とします。入力0は状態を維持し、入力1は点灯と消灯を切り替えます。出力は遷移後のランプの状態（消灯0、点灯1）です。

```text
S0 --0/0--> S0
S0 --1/1--> S1
S1 --0/1--> S1
S1 --1/0--> S0
```

初期状態S0で入力 `1011` を左から与えると、次のようになります。

1. S0で1を入力 → S1、出力1
2. S1で0を入力 → S1、出力1（自己遷移）
3. S1で1を入力 → S0、出力0
4. S0で1を入力 → S1、出力1

**最後の状態はS1、出力列は `1101`** です。出力を左から順に記録し、最後の状態と出力列を混同しないことがポイントです。

### 状態が数値を表す問題

状態名が `Q0`、`Q1` などの記号でも、各状態が金額、個数、回数などの数値に対応している場合があります。

例えば、10円単位で投入金額を記憶する自動販売機なら、次のように読み替えます。

- Q0：0円、Q1：10円
- Q2：20円、Q3：30円、Q4：40円

このタイプは、矢印をすべて追う前に、**各状態が何を記憶しているか**を確認します。

1. 状態と値の対応を整理する
2. 現在の状態が表す値を確認する
3. イベントによる増減を計算する
4. 次の状態や終了条件を判定する

例えば、現在が40円の状態で、70円以上になると終了状態へ移る場合を考えます。

- 40円 + 10円 = 50円 → 継続
- 40円 + 50円 = 90円 → 終了
- 40円 + 100円 = 140円 → 終了

判断の基本形は次です。

**現在の状態が表す値 ＋ 入力による変化 → 次の状態**

「又は」を含む選択肢では、挙げられた入力が**どちらも条件を満たすか**を確認します。

一方だけが正しくても、その選択肢全体は正解になりません。

## どんな場面で使う？

状態遷移図は、現在の状態によって振る舞いが変わる対象を整理するときに使います。

代表例は次のとおりです。

- 自動販売機の待機・入金・商品選択・払出し
- ログイン前・ログイン中・ロック中の認証状態
- 注文受付・発送・取消し・完了
- 通信機器の接続中・切断中・再接続中
- 設備の停止・運転・異常・復旧
- 画面やメニューの遷移
- 信号機やエレベーター
- 温度・湿度を使った環境制御

例えば設備制御では、同じスタート操作でも、停止中なら運転を開始し、異常中なら開始できないことがあります。

- 停止 → 運転中（起動ボタン）
- 運転中 → 異常停止（異常検知）
- 異常停止 → 停止（リセット）

このように、**同じイベントでも現在の状態によって結果が変わる**対象と相性がよい図です。

状態遷移図を作ると、次の点を確認しやすくなります。

- どのイベントで状態が変わるか
- 異常時にどの状態へ移るか
- 戻れない状態がないか
- 遷移条件に漏れがないか
- 禁止すべき遷移がないか

### フローチャートとの違い

- フローチャート：何をどの順番で処理するか
- 状態遷移図：どの状態から、何をきっかけに、どの状態へ移るか

処理手順が中心ならフローチャート、状態変化が中心なら状態遷移図です。

### 決定表との違い

決定表は、複数の条件と実行する処理の組合せを整理します。

**条件Aと条件Bの組合せ → 実行する処理**

状態遷移図は、現在の状態とイベントから次の状態を決めます。

**現在の状態とイベント → 次の状態**

料金計算や割引条件の整理は決定表、運転モードの切替えは状態遷移図、と切り分けると分かりやすいです。

## よくある誤解・混同

### 処理の順番を表す図である

状態遷移図の中心は処理手順ではなく、状態の変化です。

単純に上から下へ処理が進むだけなら、フローチャートの方が適しています。

### 「状態」という言葉があれば状態遷移図である

必ずしもそうではありません。

サーバの稼働状態を集計するシステムは、状態を測定していても、イベントによる状態遷移を設計するとは限りません。

### センサーを使えば必ず状態遷移図である

センサー値を保存するだけなら、状態遷移図が中心とは限りません。

- センサー値を記録するだけ → 状態遷移図でなくてもよい
- センサー値で運転状態を切り替える → 状態遷移図が適する

### シーケンス図と同じである

シーケンス図は、複数のオブジェクト間でメッセージが送られる順番を表します。

状態遷移図は、基本的に一つの対象に注目して、その状態の変化を表します。

### タイミング図と同じである

どちらも状態を扱いますが、注目点が異なります。

- 状態遷移図：イベントをきっかけとした状態の移り変わり
- タイミング図：時間軸上での状態や値の変化

「ある状態が何秒続くか」などを時間軸上で比較するならタイミング図が向きます。ただし、状態遷移図も時間経過をイベントや条件として扱えます。

### 状態とイベントを逆に読む

「待機中」は状態、「ボタンを押す」はイベントです。

- 待機中 → 運転中（開始ボタン押下）

名詞的な状況が状態、状態を変える出来事や操作がイベント、と考えると見分けやすくなります。

### 状態名を単なる番号として読む

`Q0`や`Q1`のような記号は、単なる順番ではなく、現在の金額や回数を表していることがあります。

**状態名 → その状態が記憶している値を確認する**

矢印だけを見るのではなく、問題文の説明から状態と値の対応を整理します。

## 確認問題（基本情報技術者試験対策）

状態遷移図で表すのに最も適したシステムはどれか。

- ア. 月末に在庫数量と評価額を集計するシステム
- イ. 日次のサーバ稼働実績を帳票として出力するシステム
- ウ. 使用量と料金表から請求額を計算するシステム
- エ. センサー値に応じて加温・冷却・停止を切り替えるシステム

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：エ**

センサー値というイベントによって、加温中・冷却中・停止中などの状態が切り替わるため、状態遷移図が適しています。

- アは集計処理が中心です。
- イは測定値の集計と帳票出力が中心です。
- ウは入力値に基づく計算処理が中心です。

</details>

## まとめ（試験直前用）

- 状態遷移図は、状態・イベント・遷移を図で表し、現在の状態に応じて次の動きが変わる対象に向く。
- 初期状態 → イベント → 矢印（条件も確認） → 次の状態の順で追い、毎回現在状態を更新する。
- 入力／出力形式では出力列も順に記録する。自己遷移でも出力が発生する場合がある。
- 金額などを表す状態では、現在値と入力から次状態・終了条件を判断する。
- 単なる集計は状態遷移図とは限らない。処理手順はフローチャート、メッセージ順はシーケンス図、時間軸の変化はタイミング図で表す。

{% include fe_article_footer.html %}
