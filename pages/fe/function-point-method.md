---
layout: page
title: ファンクションポイント法とは？重み付き合計と補正係数の計算方法【基本情報技術者試験】
description: ファンクションポイント法を、利用者から見える機能の個数と重み付け係数から開発規模を見積もる手法として整理し、5種類のユーザファンクションタイプ、補正係数の計算手順、COCOMO・Dotyモデル・Putnamモデルとの違いをFE試験向けに解説します。
permalink: /fe/function-point-method/
tags: [fe, fe-management, project-management]
fe_section: マネジメント系
fe_subsection: プロジェクトマネジメント
fe_order: 30
date: 2026-06-27
last_modified_at: 2026-12-13
---

## まず結論

ファンクションポイント法とは、**ソフトウェアの機能の数と複雑さをもとに、開発規模を見積もる方法**です。

基本情報技術者試験では、次の順番で計算します。

```text
1. 各機能の個数 × 重み付け係数
2. すべて合計する
3. 補正係数が指定されていれば掛ける
4. ファンクションポイント値を求める
```

プログラムの行数を数える方法ではありません。重み付き合計は未調整FP（UFP）であり、補正係数は設問で指定された場合に適用します。FPは機能規模の単位であり、人月そのものではありません。

このページでは、**機能の個数・重み・補正係数からFP値そのものを求める計算**を中心に扱います。求めたFPを生産性から人月へ変換する問題は、[ファンクションポイント法とは？FPから工数を計算する考え方](/fe/function-point-effort/) を参照してください。

特に科目Aでは、次の5つが並んだら強い合図です。

```text
外部入力
外部出力
外部照会
内部論理ファイル
外部インタフェースファイル
```

さらに、**「個数を数える」＋「重み付けして集計する」** とあれば、ファンクションポイント法と判断できます。

<table class="study-comparison study-comparison--stack" role="table">
<thead role="rowgroup"><tr role="row"><th id="fp-table-1-c0" scope="col" role="columnheader">見積方法</th><th id="fp-table-1-c1" scope="col" role="columnheader">何で見積もる？</th><th id="fp-table-1-c2" scope="col" role="columnheader">判断の合図</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="fp-table-1-r0" scope="row" role="rowheader" headers="fp-table-1-c0">ファンクションポイント法</th><td role="cell" headers="fp-table-1-r0 fp-table-1-c1"><span class="study-comparison__label" aria-hidden="true">何で見積もる？</span>機能の数と複雑さ</td><td role="cell" headers="fp-table-1-r0 fp-table-1-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>外部入力、外部出力、内部論理ファイル</td></tr>
<tr role="row"><th id="fp-table-1-r1" scope="row" role="rowheader" headers="fp-table-1-c0">プログラムステップ法</th><td role="cell" headers="fp-table-1-r1 fp-table-1-c1"><span class="study-comparison__label" aria-hidden="true">何で見積もる？</span>プログラムのステップ数</td><td role="cell" headers="fp-table-1-r1 fp-table-1-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>ステップ数、行数</td></tr>
<tr role="row"><th id="fp-table-1-r2" scope="row" role="rowheader" headers="fp-table-1-c0">標準タスク法</th><td role="cell" headers="fp-table-1-r2 fp-table-1-c1"><span class="study-comparison__label" aria-hidden="true">何で見積もる？</span>WBSの作業と工数</td><td role="cell" headers="fp-table-1-r2 fp-table-1-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>作業分解、WBS、各作業の工数</td></tr>
<tr role="row"><th id="fp-table-1-r3" scope="row" role="rowheader" headers="fp-table-1-c0">類推見積法</th><td role="cell" headers="fp-table-1-r3 fp-table-1-c1"><span class="study-comparison__label" aria-hidden="true">何で見積もる？</span>過去の類似例</td><td role="cell" headers="fp-table-1-r3 fp-table-1-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>類似システム、過去実績</td></tr>
</tbody>
</table>

FE試験では、**外部入出力や内部論理ファイルなどの個数や特性から開発規模を見積もる**なら、ファンクションポイント法です。

## 直感的な説明

ファンクションポイント法は、**ソフトウェアの「できること」を数えて、規模を見積もる方法**です。

例えば、家の大きさを見積もるときに、使った釘の本数から考える方法もあります。

しかし、利用者から見ると、重要なのは部屋の数や設備の数です。

ソフトウェアでも同じです。

プログラムの行数ではなく、利用者から見える機能に注目します。

```text
入力画面がある
帳票を出力する
データを保存する
外部システムと連携する
検索・照会する
```

このような機能を数え、それぞれの複雑さを考えて、開発規模を見積もります。

つまり、ファンクションポイント法は **コード量ではなく、利用者から見た機能量で見積もる方法** です。

### 図解：見積りの出発点を比較する

<div class="fe-fp-map" role="group" aria-label="4種類の見積り手法の比較">
  <div><strong>機能の数・複雑さ</strong><span aria-hidden="true">↓</span>ファンクションポイント法（FP法）</div>
  <div><strong>プログラムのステップ数</strong><span aria-hidden="true">↓</span>プログラムステップ法</div>
  <div><strong>WBSで分解した作業</strong><span aria-hidden="true">↓</span>標準タスク法</div>
  <div><strong>過去の類似システム</strong><span aria-hidden="true">↓</span>類推見積法</div>
</div>

## 定義・仕組み

ファンクションポイント法は、ソフトウェアが利用者に提供する機能を分類し、それぞれの個数や複雑さに重みを付けて、開発規模を見積もる方法です。

FE試験では、次の5つの要素が出やすいです。

<table class="study-comparison study-comparison--stack" role="table">
<thead role="rowgroup"><tr role="row"><th id="fp-table-2-c0" scope="col" role="columnheader">要素</th><th id="fp-table-2-c1" scope="col" role="columnheader">意味</th><th id="fp-table-2-c2" scope="col" role="columnheader">例</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="fp-table-2-r0" scope="row" role="rowheader" headers="fp-table-2-c0">外部入力（EI）</th><td role="cell" headers="fp-table-2-r0 fp-table-2-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>外部から入力を受け、データの更新などを行う機能</td><td role="cell" headers="fp-table-2-r0 fp-table-2-c2"><span class="study-comparison__label" aria-hidden="true">例</span>商品登録、注文更新</td></tr>
<tr role="row"><th id="fp-table-2-r1" scope="row" role="rowheader" headers="fp-table-2-c0">外部出力（EO）</th><td role="cell" headers="fp-table-2-r1 fp-table-2-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>集計や計算などを伴う情報を外部へ出力する機能</td><td role="cell" headers="fp-table-2-r1 fp-table-2-c2"><span class="study-comparison__label" aria-hidden="true">例</span>売上集計表</td></tr>
<tr role="row"><th id="fp-table-2-r2" scope="row" role="rowheader" headers="fp-table-2-c0">外部照会（EQ）</th><td role="cell" headers="fp-table-2-r2 fp-table-2-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>データの更新や新たな計算を伴わず情報を取り出す機能</td><td role="cell" headers="fp-table-2-r2 fp-table-2-c2"><span class="study-comparison__label" aria-hidden="true">例</span>商品情報の検索</td></tr>
<tr role="row"><th id="fp-table-2-r3" scope="row" role="rowheader" headers="fp-table-2-c0">内部論理ファイル（ILF）</th><td role="cell" headers="fp-table-2-r3 fp-table-2-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>システム内部で管理するデータのまとまり</td><td role="cell" headers="fp-table-2-r3 fp-table-2-c2"><span class="study-comparison__label" aria-hidden="true">例</span>顧客マスタ、注文データ</td></tr>
<tr role="row"><th id="fp-table-2-r4" scope="row" role="rowheader" headers="fp-table-2-c0">外部インタフェースファイル（EIF）</th><td role="cell" headers="fp-table-2-r4 fp-table-2-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>他システムが管理し、自システムが参照するデータ</td><td role="cell" headers="fp-table-2-r4 fp-table-2-c2"><span class="study-comparison__label" aria-hidden="true">例</span>他システムのマスタ参照</td></tr>
</tbody>
</table>

ファンクションポイント法では、これらの個数を数え、複雑さに応じた重み付けを行います。

例えば、外部入力が2個、外部出力が3個、内部論理ファイルが2個のように数えます。

そこに、機能の複雑さや難易度を考慮して、ファンクションポイント数を求めます。

このテーマは、基本情報技術者試験の「プロジェクトマネジメント」や「開発規模の見積り」と関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、ファンクションポイント法は、見積方法の説明を選ぶ問題として出題されやすいです。

判断するときは、**機能の種類と数に注目しているか** を見ます。

<table class="study-comparison study-comparison--stack" role="table">
<thead role="rowgroup"><tr role="row"><th id="fp-table-3-c0" scope="col" role="columnheader">問題文の表現</th><th id="fp-table-3-c1" scope="col" role="columnheader">選ぶ用語</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="fp-table-3-r0" scope="row" role="rowheader" headers="fp-table-3-c0">外部入力や外部出力の数から見積もる</th><td role="cell" headers="fp-table-3-r0 fp-table-3-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>ファンクションポイント法</td></tr>
<tr role="row"><th id="fp-table-3-r1" scope="row" role="rowheader" headers="fp-table-3-c0">内部論理ファイルや外部照会から見積もる</th><td role="cell" headers="fp-table-3-r1 fp-table-3-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>ファンクションポイント法</td></tr>
<tr role="row"><th id="fp-table-3-r2" scope="row" role="rowheader" headers="fp-table-3-c0">5種類の機能を数え、重み付けして集計する</th><td role="cell" headers="fp-table-3-r2 fp-table-3-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>ファンクションポイント法</td></tr>
<tr role="row"><th id="fp-table-3-r3" scope="row" role="rowheader" headers="fp-table-3-c0">機能数と複雑さから見積もる</th><td role="cell" headers="fp-table-3-r3 fp-table-3-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>ファンクションポイント法</td></tr>
<tr role="row"><th id="fp-table-3-r4" scope="row" role="rowheader" headers="fp-table-3-c0">プログラムごとのステップ数を積算する</th><td role="cell" headers="fp-table-3-r4 fp-table-3-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>プログラムステップ法</td></tr>
<tr role="row"><th id="fp-table-3-r5" scope="row" role="rowheader" headers="fp-table-3-c0">WBSを作成し各作業の工数を見積もる</th><td role="cell" headers="fp-table-3-r5 fp-table-3-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>標準タスク法</td></tr>
<tr role="row"><th id="fp-table-3-r6" scope="row" role="rowheader" headers="fp-table-3-c0">過去の類似例から見積もる</th><td role="cell" headers="fp-table-3-r6 fp-table-3-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>類推見積法</td></tr>
</tbody>
</table>

例えば、次のような説明はファンクションポイント法です。

```text
外部入力や内部論理ファイル、外部照会、外部インタフェースなどの
個数や特性などから開発規模を見積もる。
```

一方、プログラムごとのステップ数を積算する方法は、プログラムステップ法です。

科目Aでは、**機能で数えるならファンクションポイント、行数で数えるならステップ法** と考えると選択肢を切りやすいです。

### 5分類が並んだら即判断する

次の語がまとまって出てきたら、細かな計算式を思い出せなくても、ファンクションポイント法を第一候補にできます。

```text
外部入力
外部出力
外部照会
内部論理ファイル
外部インタフェースファイル
```

試験中は、次のように短く覚えておくと便利です。

```text
機能を数える
＋
重み付けする
→ ファンクションポイント法
```

### COCOMO・Doty・Putnamとの切り分け

見積モデルが複数並ぶ問題では、**何を手掛かりに見積もるか** を見ると切り分けやすくなります。

<table class="study-comparison study-comparison--stack" role="table">
<thead role="rowgroup"><tr role="row"><th id="fp-table-4-c0" scope="col" role="columnheader">用語</th><th id="fp-table-4-c1" scope="col" role="columnheader">見るもの</th><th id="fp-table-4-c2" scope="col" role="columnheader">試験での判断の合図</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="fp-table-4-r0" scope="row" role="rowheader" headers="fp-table-4-c0">ファンクションポイント法</th><td role="cell" headers="fp-table-4-r0 fp-table-4-c1"><span class="study-comparison__label" aria-hidden="true">見るもの</span>利用者から見える機能の種類・個数・複雑さ</td><td role="cell" headers="fp-table-4-r0 fp-table-4-c2"><span class="study-comparison__label" aria-hidden="true">試験での判断の合図</span>外部入力、外部出力、外部照会、論理ファイル、重み付け</td></tr>
<tr role="row"><th id="fp-table-4-r1" scope="row" role="rowheader" headers="fp-table-4-c0">COCOMO</th><td role="cell" headers="fp-table-4-r1 fp-table-4-c1"><span class="study-comparison__label" aria-hidden="true">見るもの</span>ソフトウェア規模などから工数・期間を推定</td><td role="cell" headers="fp-table-4-r1 fp-table-4-c2"><span class="study-comparison__label" aria-hidden="true">試験での判断の合図</span>規模、工数、開発期間、係数</td></tr>
<tr role="row"><th id="fp-table-4-r2" scope="row" role="rowheader" headers="fp-table-4-c0">Dotyモデル</th><td role="cell" headers="fp-table-4-r2 fp-table-4-c1"><span class="study-comparison__label" aria-hidden="true">見るもの</span>プログラム規模と工数の関係</td><td role="cell" headers="fp-table-4-r2 fp-table-4-c2"><span class="study-comparison__label" aria-hidden="true">試験での判断の合図</span>ステップ数、規模、工数</td></tr>
<tr role="row"><th id="fp-table-4-r3" scope="row" role="rowheader" headers="fp-table-4-c0">Putnamモデル</th><td role="cell" headers="fp-table-4-r3 fp-table-4-c1"><span class="study-comparison__label" aria-hidden="true">見るもの</span>開発規模・工数・期間などの関係</td><td role="cell" headers="fp-table-4-r3 fp-table-4-c2"><span class="study-comparison__label" aria-hidden="true">試験での判断の合図</span>総開発工数、開発期間、規模</td></tr>
</tbody>
</table>

この中で、**外部入力・外部出力・内部論理ファイルなどを数える**のはファンクションポイント法です。

```text
外部入出力・ファイル・照会
→ ファンクションポイント法

プログラム行数・ステップ数
→ ステップ数を使う見積り

規模から工数・期間を推定
→ COCOMOなどの見積モデル
```

### ファンクションポイント値の計算問題

科目Aでは、用語の説明だけでなく、表に示された個数と重み付け係数からファンクションポイント値を計算する問題もあります。

補正係数が指定される計算問題では、次の式を使います。ファンクションポイント値を $FP$、機能タイプ数を $n$、各タイプの個数を $N_i$、重み付け係数を $w_i$、複雑さの補正係数を $C$ とします。

$$
FP=C\sum_{i=1}^{n} N_iw_i
$$

例えば、次の表で複雑さの補正係数が `0.8` の場合を考えます。

<table class="fe-fp-numeric" role="table">
<thead role="rowgroup"><tr role="row"><th id="fp-table-5-c0" scope="col" role="columnheader">ファンクションタイプ</th><th id="fp-table-5-c1" scope="col" role="columnheader">個数</th><th id="fp-table-5-c2" scope="col" role="columnheader">重み付け係数</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="fp-table-5-r0" scope="row" role="rowheader" headers="fp-table-5-c0">外部入力</th><td role="cell" headers="fp-table-5-r0 fp-table-5-c1">2</td><td role="cell" headers="fp-table-5-r0 fp-table-5-c2">4</td></tr>
<tr role="row"><th id="fp-table-5-r1" scope="row" role="rowheader" headers="fp-table-5-c0">外部出力</th><td role="cell" headers="fp-table-5-r1 fp-table-5-c1">1</td><td role="cell" headers="fp-table-5-r1 fp-table-5-c2">5</td></tr>
<tr role="row"><th id="fp-table-5-r2" scope="row" role="rowheader" headers="fp-table-5-c0">内部論理ファイル</th><td role="cell" headers="fp-table-5-r2 fp-table-5-c1">1</td><td role="cell" headers="fp-table-5-r2 fp-table-5-c2">10</td></tr>
<tr role="row"><th id="fp-table-5-r3" scope="row" role="rowheader" headers="fp-table-5-c0">外部インタフェースファイル</th><td role="cell" headers="fp-table-5-r3 fp-table-5-c1">1</td><td role="cell" headers="fp-table-5-r3 fp-table-5-c2">7</td></tr>
<tr role="row"><th id="fp-table-5-r4" scope="row" role="rowheader" headers="fp-table-5-c0">外部照会</th><td role="cell" headers="fp-table-5-r4 fp-table-5-c1">0</td><td role="cell" headers="fp-table-5-r4 fp-table-5-c2">4</td></tr>
</tbody>
</table>

最初に、補正前の合計を求めます。

$$
\begin{aligned}
&(2\times4)+(1\times5) \\
&\quad+(1\times10)+(1\times7)+(0\times4) \\
&=8+5+10+7+0 \\
&=30
\end{aligned}
$$

次に、複雑さの補正係数を掛けます。

$$
30\times0.8=24
$$

したがって、ファンクションポイント値は **24** です。

計算問題では、次の順番を崩さないことが大切です。

1. 各ファンクションタイプの個数を確認する
2. 個数 × 重み付け係数を計算する
3. すべて足し合わせる
4. 補正係数が指定されていれば最後に掛ける

<table class="study-comparison study-comparison--stack" role="table">
<thead role="rowgroup"><tr role="row"><th id="fp-table-6-c0" scope="col" role="columnheader">ひっかけ</th><th id="fp-table-6-c1" scope="col" role="columnheader">注意点</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="fp-table-6-r0" scope="row" role="rowheader" headers="fp-table-6-c0">個数が0の行</th><td role="cell" headers="fp-table-6-r0 fp-table-6-c1"><span class="study-comparison__label" aria-hidden="true">注意点</span>0を掛けるので結果は0</td></tr>
<tr role="row"><th id="fp-table-6-r1" scope="row" role="rowheader" headers="fp-table-6-c0">補正係数</th><td role="cell" headers="fp-table-6-r1 fp-table-6-c1"><span class="study-comparison__label" aria-hidden="true">注意点</span>合計を出したあとに最後に掛ける</td></tr>
<tr role="row"><th id="fp-table-6-r2" scope="row" role="rowheader" headers="fp-table-6-c0">重み付け係数</th><td role="cell" headers="fp-table-6-r2 fp-table-6-c1"><span class="study-comparison__label" aria-hidden="true">注意点</span>個数に掛ける。足すだけではない</td></tr>
<tr role="row"><th id="fp-table-6-r3" scope="row" role="rowheader" headers="fp-table-6-c0">選択肢</th><td role="cell" headers="fp-table-6-r3 fp-table-6-c1"><span class="study-comparison__label" aria-hidden="true">注意点</span>補正前の値が選択肢にあることがある</td></tr>
</tbody>
</table>

補正係数が1未満なら、補正後の値は補正前より小さくなります。

```text
補正係数 0.75
→ 掛けた後は小さくなる
→ 割って大きくするのは不自然
```

### 触って覚える：機能数と複雑さでFPはどう変わる？

見るポイント：個数を1つ増やしたときは重みの分だけ、複雑さを変えたときは個数に応じて小計が変化します。初期値は計算例と同じです。各分類内の機能が同じ複雑さであると仮定した学習用モデルです。

<form class="fe-fp-demo" id="fe-fp-demo" hidden>
<div class="fe-fp-results" aria-live="polite" aria-atomic="true">
<strong>未調整FP：<output data-total>30</output></strong>
<strong>補正後：<output data-adjusted>24</output> FP</strong>
<span data-expression>8 + 5 + 0 + 10 + 7 = 30</span>
</div>
<div class="fe-fp-grid">
<fieldset class="fe-fp-item" data-weights="3,4,6"><legend>外部入力（EI）</legend><div class="fe-fp-controls"><label>個数 <input type="number" min="0" max="99" step="1" value="2" data-count></label><label>複雑さ <select data-level><option value="0">低（3）</option><option value="1" selected>中（4）</option><option value="2">高（6）</option></select></label></div><p>小計：<output data-subtotal>8</output> FP</p></fieldset>
<fieldset class="fe-fp-item" data-weights="4,5,7"><legend>外部出力（EO）</legend><div class="fe-fp-controls"><label>個数 <input type="number" min="0" max="99" step="1" value="1" data-count></label><label>複雑さ <select data-level><option value="0">低（4）</option><option value="1" selected>中（5）</option><option value="2">高（7）</option></select></label></div><p>小計：<output data-subtotal>5</output> FP</p></fieldset>
<fieldset class="fe-fp-item" data-weights="3,4,6"><legend>外部照会（EQ）</legend><div class="fe-fp-controls"><label>個数 <input type="number" min="0" max="99" step="1" value="0" data-count></label><label>複雑さ <select data-level><option value="0">低（3）</option><option value="1" selected>中（4）</option><option value="2">高（6）</option></select></label></div><p>小計：<output data-subtotal>0</output> FP</p></fieldset>
<fieldset class="fe-fp-item" data-weights="7,10,15"><legend>内部論理ファイル（ILF）</legend><div class="fe-fp-controls"><label>個数 <input type="number" min="0" max="99" step="1" value="1" data-count></label><label>複雑さ <select data-level><option value="0">低（7）</option><option value="1" selected>中（10）</option><option value="2">高（15）</option></select></label></div><p>小計：<output data-subtotal>10</output> FP</p></fieldset>
<fieldset class="fe-fp-item" data-weights="5,7,10"><legend>外部インタフェースファイル（EIF）</legend><div class="fe-fp-controls"><label>個数 <input type="number" min="0" max="99" step="1" value="1" data-count></label><label>複雑さ <select data-level><option value="0">低（5）</option><option value="1" selected>中（7）</option><option value="2">高（10）</option></select></label></div><p>小計：<output data-subtotal>7</output> FP</p></fieldset>
</div>
<label class="fe-fp-factor">設問で指定された補正係数 <select data-factor><option value="0.8" selected>0.8</option><option value="1">1.0（補正なし）</option><option value="1.2">1.2</option></select></label>
<button type="reset">初期値に戻す</button>
</form>
<noscript>JavaScriptが無効の場合も、計算例の未調整FPは30、補正後は24です。</noscript>

## どんな場面で使う？

プロジェクト計画や見積りの文章を読むときに、ファンクションポイント法の考え方は役立ちます。

例えば、次のようなシステムを考えます。

```text
顧客登録画面がある
注文登録画面がある
売上集計帳票を出力する
顧客マスタを管理する
商品マスタを参照する
注文検索を行う
```

この場合、単に「何行のプログラムになるか」を数えるのではなく、機能の種類ごとに整理します。

<table class="study-comparison study-comparison--stack" role="table">
<thead role="rowgroup"><tr role="row"><th id="fp-table-7-c0" scope="col" role="columnheader">機能</th><th id="fp-table-7-c1" scope="col" role="columnheader">ファンクションポイント法での見方</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="fp-table-7-r0" scope="row" role="rowheader" headers="fp-table-7-c0">顧客登録画面</th><td role="cell" headers="fp-table-7-r0 fp-table-7-c1"><span class="study-comparison__label" aria-hidden="true">ファンクションポイント法での見方</span>外部入力</td></tr>
<tr role="row"><th id="fp-table-7-r1" scope="row" role="rowheader" headers="fp-table-7-c0">注文登録画面</th><td role="cell" headers="fp-table-7-r1 fp-table-7-c1"><span class="study-comparison__label" aria-hidden="true">ファンクションポイント法での見方</span>外部入力</td></tr>
<tr role="row"><th id="fp-table-7-r2" scope="row" role="rowheader" headers="fp-table-7-c0">売上集計帳票</th><td role="cell" headers="fp-table-7-r2 fp-table-7-c1"><span class="study-comparison__label" aria-hidden="true">ファンクションポイント法での見方</span>外部出力</td></tr>
<tr role="row"><th id="fp-table-7-r3" scope="row" role="rowheader" headers="fp-table-7-c0">顧客マスタ</th><td role="cell" headers="fp-table-7-r3 fp-table-7-c1"><span class="study-comparison__label" aria-hidden="true">ファンクションポイント法での見方</span>内部論理ファイル</td></tr>
<tr role="row"><th id="fp-table-7-r4" scope="row" role="rowheader" headers="fp-table-7-c0">商品マスタ参照</th><td role="cell" headers="fp-table-7-r4 fp-table-7-c1"><span class="study-comparison__label" aria-hidden="true">ファンクションポイント法での見方</span>外部インタフェースファイル</td></tr>
<tr role="row"><th id="fp-table-7-r5" scope="row" role="rowheader" headers="fp-table-7-c0">注文検索</th><td role="cell" headers="fp-table-7-r5 fp-table-7-c1"><span class="study-comparison__label" aria-hidden="true">ファンクションポイント法での見方</span>外部照会</td></tr>
</tbody>
</table>

問題文で読むときは、次の順で整理すると分かりやすいです。

1. 見積り対象がプログラム行数か、機能かを見る
2. 外部入力・外部出力・外部照会が出ているかを見る
3. 内部で管理するデータか、外部システムのデータかを見る
4. 個数や複雑さで規模を見積もっているかを見る

ファンクションポイント法は、開発言語が決まる前でも、機能の仕様から見積もりやすい点が特徴です。

## よくある誤解・混同

ファンクションポイント法で混同しやすいのは、プログラムステップ法、標準タスク法、類推見積法に加えて、COCOMOなどの見積モデルです。

<table class="study-comparison study-comparison--stack" role="table">
<thead role="rowgroup"><tr role="row"><th id="fp-table-8-c0" scope="col" role="columnheader">用語</th><th id="fp-table-8-c1" scope="col" role="columnheader">意味</th><th id="fp-table-8-c2" scope="col" role="columnheader">判断の合図</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="fp-table-8-r0" scope="row" role="rowheader" headers="fp-table-8-c0">ファンクションポイント法</th><td role="cell" headers="fp-table-8-r0 fp-table-8-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>機能数と複雑さから見積もる</td><td role="cell" headers="fp-table-8-r0 fp-table-8-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>外部入力、外部出力、内部論理ファイル</td></tr>
<tr role="row"><th id="fp-table-8-r1" scope="row" role="rowheader" headers="fp-table-8-c0">プログラムステップ法</th><td role="cell" headers="fp-table-8-r1 fp-table-8-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>プログラムの行数やステップ数から見積もる</td><td role="cell" headers="fp-table-8-r1 fp-table-8-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>ステップ数、行数、LOC</td></tr>
<tr role="row"><th id="fp-table-8-r2" scope="row" role="rowheader" headers="fp-table-8-c0">標準タスク法</th><td role="cell" headers="fp-table-8-r2 fp-table-8-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>WBSで作業を分解し、作業ごとの工数を見積もる</td><td role="cell" headers="fp-table-8-r2 fp-table-8-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>WBS、作業、標準工数</td></tr>
<tr role="row"><th id="fp-table-8-r3" scope="row" role="rowheader" headers="fp-table-8-c0">類推見積法</th><td role="cell" headers="fp-table-8-r3 fp-table-8-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>過去の類似プロジェクトを参考に見積もる</td><td role="cell" headers="fp-table-8-r3 fp-table-8-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>過去実績、類似例、差異分析</td></tr>
<tr role="row"><th id="fp-table-8-r4" scope="row" role="rowheader" headers="fp-table-8-c0">COCOMO</th><td role="cell" headers="fp-table-8-r4 fp-table-8-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>ソフトウェア規模などから工数・期間を推定する</td><td role="cell" headers="fp-table-8-r4 fp-table-8-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>規模、工数、期間、係数</td></tr>
<tr role="row"><th id="fp-table-8-r5" scope="row" role="rowheader" headers="fp-table-8-c0">Dotyモデル</th><td role="cell" headers="fp-table-8-r5 fp-table-8-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>プログラム規模から工数を考える</td><td role="cell" headers="fp-table-8-r5 fp-table-8-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>ステップ数、規模、工数</td></tr>
<tr role="row"><th id="fp-table-8-r6" scope="row" role="rowheader" headers="fp-table-8-c0">Putnamモデル</th><td role="cell" headers="fp-table-8-r6 fp-table-8-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>開発規模・工数・期間の関係から見積もる</td><td role="cell" headers="fp-table-8-r6 fp-table-8-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>開発期間、工数、規模</td></tr>
</tbody>
</table>

特に、ファンクションポイント法とプログラムステップ法は混同しやすいです。

- ファンクションポイント法：利用者から見た機能で見積もる
- プログラムステップ法：プログラムの行数で見積もる

また、標準タスク法と類推見積法も出やすいです。

- 標準タスク法：作業を分解して積み上げる
- 類推見積法：過去の似た事例から見積もる

試験では、**何を数えているか** を見ると判断しやすくなります。

計算問題では、ファンクションタイプ名だけでなく、**個数、重み付け係数、補正係数を使う順番** もひっかけになります。

### さらに注意したいひっかけ

<table class="study-comparison study-comparison--stack" role="table">
<thead role="rowgroup"><tr role="row"><th id="fp-table-9-c0" scope="col" role="columnheader">ひっかけ表現</th><th id="fp-table-9-c1" scope="col" role="columnheader">なぜ注意する？</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="fp-table-9-r0" scope="row" role="rowheader" headers="fp-table-9-c0">プログラムごとのステップ数を積算する</th><td role="cell" headers="fp-table-9-r0 fp-table-9-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>プログラムステップ法の説明</td></tr>
<tr role="row"><th id="fp-table-9-r1" scope="row" role="rowheader" headers="fp-table-9-c0">WBSを作成して各作業の工数を見積もる</th><td role="cell" headers="fp-table-9-r1 fp-table-9-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>標準タスク法の説明</td></tr>
<tr role="row"><th id="fp-table-9-r2" scope="row" role="rowheader" headers="fp-table-9-c0">過去の類似例から見積もる</th><td role="cell" headers="fp-table-9-r2 fp-table-9-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>類推見積法の説明</td></tr>
<tr role="row"><th id="fp-table-9-r3" scope="row" role="rowheader" headers="fp-table-9-c0">開発規模から工数や期間を推定する</th><td role="cell" headers="fp-table-9-r3 fp-table-9-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>COCOMOなどの見積モデルの説明</td></tr>
<tr role="row"><th id="fp-table-9-r4" scope="row" role="rowheader" headers="fp-table-9-c0">開発者の経験だけで見積もる</th><td role="cell" headers="fp-table-9-r4 fp-table-9-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>ファンクションポイント法の中心ではない</td></tr>
<tr role="row"><th id="fp-table-9-r5" scope="row" role="rowheader" headers="fp-table-9-c0">画面数だけで正確に見積もる</th><td role="cell" headers="fp-table-9-r5 fp-table-9-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>複雑さやファイル、照会なども見る</td></tr>
<tr role="row"><th id="fp-table-9-r6" scope="row" role="rowheader" headers="fp-table-9-c0">ソースコード完成後にしか使えない</th><td role="cell" headers="fp-table-9-r6 fp-table-9-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>機能仕様から見積もれるのが特徴</td></tr>
</tbody>
</table>

ファンクションポイント法は、開発言語に依存しにくい見積方法として扱われます。

同じ機能をJavaで作るかPythonで作るかによって行数は変わりますが、利用者から見た機能量は大きく変わらないためです。

## 確認問題（基本情報技術者試験対策）

### 問1：ファンクションポイント値を計算する

あるシステムについて、外部入力が3個で重み4、外部出力が2個で重み5、内部論理ファイルが1個で重み10であった。その他の機能はない。複雑さの補正係数を0.8とすると、補正後のファンクションポイント値はいくらか。

<div class="fe-fp-quiz" data-quiz="calculation">
<fieldset><legend>選択肢を選ぶ</legend>
<label><input type="radio" name="fe-fp-calculation" value="a"> <span>ア．25.6</span></label>
<label><input type="radio" name="fe-fp-calculation" value="b"> <span>イ．32</span></label>
<label><input type="radio" name="fe-fp-calculation" value="c"> <span>ウ．40</span></label>
<label><input type="radio" name="fe-fp-calculation" value="d"> <span>エ．50</span></label>
</fieldset>
<div class="fe-fp-quiz-actions" hidden><button type="button" data-check>答え合わせ</button>
<button type="button" data-retry>もう一度</button></div>
<p data-feedback role="status" hidden></p>
</div>

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ア**

まず、重み付き合計を求めます。

$$
\begin{aligned}
&(3\times4)+(2\times5)+(1\times10) \\
&=12+10+10 \\
&=32
\end{aligned}
$$

次に、補正係数を掛けます。

$$
32\times0.8=25.6
$$

したがって、補正後のファンクションポイント値は25.6です。

- 32は補正前の値です。
- 40は32を0.8で割った値です。
- 補正係数が1未満なので、補正後の値が32より大きくなる選択肢は切れます。

</details>

### 問2：見積り手法を選ぶ

開発言語が未定の業務システムについて、登録・集計・照会などの機能とその複雑さを調べ、ソフトウェアの規模を見積もりたい。適切な方法はどれか。

<div class="fe-fp-quiz" data-quiz="method">
<fieldset><legend>選択肢を選ぶ</legend>
<label><input type="radio" name="fe-fp-method" value="a"> <span>ア．標準タスク法</span></label>
<label><input type="radio" name="fe-fp-method" value="b"> <span>イ．類推見積法</span></label>
<label><input type="radio" name="fe-fp-method" value="c"> <span>ウ．プログラムステップ法</span></label>
<label><input type="radio" name="fe-fp-method" value="d"> <span>エ．ファンクションポイント法</span></label>
</fieldset>
<div class="fe-fp-quiz-actions" hidden><button type="button" data-check>答え合わせ</button>
<button type="button" data-retry>もう一度</button></div>
<p data-feedback role="status" hidden></p>
</div>

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：エ**

- ア：WBSで作業を分解し工数を積み上げる方法です。
- イ：類似する過去の実績を基準にする方法です。
- ウ：プログラムのステップ数を基準にする方法です。
- エ：機能の数と複雑さを基準にするため、ファンクションポイント法です。

</details>

## まとめ（試験直前用）

- ファンクションポイント法は、機能の数と複雑さで開発規模を見積もる方法
- 外部入力、外部出力、外部照会、内部論理ファイル、外部インタフェースファイルが並んだら強い合図
- 「機能を数える＋重み付けする」ならファンクションポイント法
- 個数 × 重み付け係数を計算し、すべて合計する
- 補正係数が指定されている場合は、合計を出したあとに掛ける
- ステップ数や行数で見積もるのはプログラムステップ法
- 規模から工数・期間を推定するならCOCOMOなどの見積モデル
- WBSで作業工数を積み上げるのは標準タスク法
- 過去の類似例から見積もるのは類推見積法

<link rel="stylesheet" href="{{ '/assets/css/fe-function-point.css' | relative_url }}">
<script defer src="{{ '/assets/js/fe-function-point.js' | relative_url }}"></script>

{% include fe_article_footer.html %}
