---
layout: page
title: 浮動小数点数の計算誤差とは？桁落ち・情報落ち・丸め誤差・打切り誤差【基本情報技術者試験】
description: 浮動小数点計算で起こる桁落ち・情報落ち・丸め誤差・打切り誤差・アンダーフローを原因から比較し、絶対値の小さい順に加算する理由などFE科目Aの判断軸を解説します。
permalink: /fe/floating-point-errors/
tags: [fe, fe-technology, computer-system]
fe_section: テクノロジ系
fe_subsection: コンピュータシステム
fe_order: 62
date: 2026-07-11
last_modified_at: 2026-12-17
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/floating-point-errors.png
  width: 1733
  height: 907
  alt: "桁落ちは近い値の減算で上位桁が打ち消され、情報落ちは有効数字4桁で12300に4を足しても小さい値が反映されないことを比較した図。"
---

## まず結論

**桁落ちは、値がほぼ等しい数同士を減算したときに、上位の有効数字が打ち消し合い、結果の有効桁数が少なくなる現象**です。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/floating-point-errors.png" width="1733" height="907" alt="桁落ちは近い値の減算で上位桁が打ち消され、情報落ちは有効数字4桁で12300に4を足しても小さい値が反映されないことを比較した図。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

基本情報技術者試験では、次の6つを発生条件で切り分けます。

<table id="fe-fpe-types" class="study-comparison study-comparison--stack" role="table" aria-label="浮動小数点数の計算誤差と発生条件">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-fpe-types-c0">用語</th><th role="columnheader" scope="col" id="fe-fpe-types-c1">典型的な発生条件</th><th role="columnheader" scope="col" id="fe-fpe-types-c2">試験で見る言葉</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-types-r0" headers="fe-fpe-types-c0">桁落ち</th>
      <td role="cell" headers="fe-fpe-types-r0 fe-fpe-types-c1"><span class="study-comparison__label" aria-hidden="true">典型的な発生条件</span>近い値同士の減算</td>
      <td role="cell" headers="fe-fpe-types-r0 fe-fpe-types-c2"><span class="study-comparison__label" aria-hidden="true">試験で見る言葉</span>ほぼ等しい、有効桁数が減る</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-types-r1" headers="fe-fpe-types-c0">桁あふれ</th>
      <td role="cell" headers="fe-fpe-types-r1 fe-fpe-types-c1"><span class="study-comparison__label" aria-hidden="true">典型的な発生条件</span>表現可能な範囲を超える</td>
      <td role="cell" headers="fe-fpe-types-r1 fe-fpe-types-c2"><span class="study-comparison__label" aria-hidden="true">試験で見る言葉</span>最大値を超える、オーバーフロー</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-types-r2" headers="fe-fpe-types-c0">丸め誤差</th>
      <td role="cell" headers="fe-fpe-types-r2 fe-fpe-types-c1"><span class="study-comparison__label" aria-hidden="true">典型的な発生条件</span>表現できない下位桁を丸める</td>
      <td role="cell" headers="fe-fpe-types-r2 fe-fpe-types-c2"><span class="study-comparison__label" aria-hidden="true">試験で見る言葉</span>四捨五入、切捨て、切上げ</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-types-r3" headers="fe-fpe-types-c0">情報落ち</th>
      <td role="cell" headers="fe-fpe-types-r3 fe-fpe-types-c1"><span class="study-comparison__label" aria-hidden="true">典型的な発生条件</span>大きさが大きく異なる数の加減算</td>
      <td role="cell" headers="fe-fpe-types-r3 fe-fpe-types-c2"><span class="study-comparison__label" aria-hidden="true">試験で見る言葉</span>小さい数の下位桁が反映されない</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-types-r4" headers="fe-fpe-types-c0">打切り誤差</th>
      <td role="cell" headers="fe-fpe-types-r4 fe-fpe-types-c1"><span class="study-comparison__label" aria-hidden="true">典型的な発生条件</span>無限に続く計算などを途中で終了</td>
      <td role="cell" headers="fe-fpe-types-r4 fe-fpe-types-c2"><span class="study-comparison__label" aria-hidden="true">試験で見る言葉</span>途中で打ち切る、有限項で近似</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-types-r5" headers="fe-fpe-types-c0">アンダーフロー</th>
      <td role="cell" headers="fe-fpe-types-r5 fe-fpe-types-c1"><span class="study-comparison__label" aria-hidden="true">典型的な発生条件</span>絶対値が小さすぎて表現範囲を下回る</td>
      <td role="cell" headers="fe-fpe-types-r5 fe-fpe-types-c2"><span class="study-comparison__label" aria-hidden="true">試験で見る言葉</span>小さすぎる、最小値を下回る</td>
    </tr>
  </tbody>
</table>

このページでは、**桁落ち・桁あふれ・丸め誤差・情報落ちの見分け方**を中心に扱います。浮動小数点表示そのものの基本は[浮動小数点表示](/fe/floating-point-representation/)、ビット形式は[浮動小数点形式](/fe/floating-point-format/)を参照してください。

## 直感的な説明

コンピュータは、無限に多くの桁を保持できません。

そのため、数値を限られた桁数で表現すると、計算の途中で情報が失われることがあります。

桁落ちは、**よく似た二つの数を引いたとき、先頭の数字がまとめて消えてしまう**イメージです。

$$
1.2345678-1.2345666=0.0000012
$$

二つの数は、先頭から多くの桁が同じです。

減算すると、それらの桁が打ち消し合い、結果に残る有効数字は 1.2 のように少なくなります。

入力値に誤差が含まれている場合、共通する上位桁が消えると、残った差に対して誤差の割合が大きくなります。

「値そのものが小さくなったこと」ではなく、**結果を信頼できる有効桁数が減ったこと**がポイントです。

## 定義・仕組み

### 有効桁数とは

有効桁数は、数値の精度を表す意味のある桁の数です。

例えば、次の値では先頭の0は有効数字に数えません。

$$
0.0000012=1.2\times10^{-6}
$$

意味のある数字は1と2 なので、有効数字は2桁です。

コンピュータの浮動小数点形式では、仮数部に保持できる有効数字の桁数が限られます。

浮動小数点形式の符号部・指数部・仮数部については、[浮動小数点形式とは？符号・指数部・仮数部のビット列を読む方法](/fe/floating-point-format/)でも整理しています。

### 桁落ち

桁落ちは、ほぼ等しい値同士を減算したときに起こります。


絶対値がほぼ等しく、符号が異なる数を加算する場合も、実質的には近い値同士の減算なので桁落ちが起こることがあります。

$$
1.2345678+(-1.2345666)
$$

### 多数の値を加算するときの情報落ち対策

多数の数値を加算するときは、**絶対値の小さいものから順に加算すると、情報落ちを抑えられる場合があります。**

大きい値に小さい値を繰り返し加えると、各加算で小さい値が失われる場合があります。小さい値を先に合計してから大きい値に加えると、その情報を残しやすくなります。

試験では、**「絶対値の小さい順に加算」→「情報落ちの抑制」**と結び付けます。

### 打切り誤差

打切り誤差は、本来は無限に続く計算などを有限回で打ち切ることで生じる誤差です。


「途中で計算をやめる」「有限項で近似する」が判断の合図です。

### アンダーフロー

アンダーフローは、計算結果の絶対値が小さすぎて、その数値形式で表現できる範囲を下回る現象です。

情報落ちは小さい数の情報が演算結果に反映されない現象、アンダーフローは数そのものが小さすぎる現象です。

この二つは「有効桁」と「表現範囲」で切り分けます。

### 桁あふれ

桁あふれは、演算結果がコンピュータで表現できる最大値を超える現象です。


例えば、0〜999の整数だけを扱える仕組みで、次を計算する場合です。

$$
900+200=1100
$$

結果を格納する桁が足りません。

桁あふれは、精度ではなく**表現できる範囲**の問題です。

### 丸め誤差

丸め誤差は、表現できる桁数より下の部分を、四捨五入・切捨て・切上げしたときに生じる誤差です。

例えば、小数第3位までしか保持できないとします。

$$
1.23456\xrightarrow{\text{四捨五入}}1.235
$$

この場合の絶対誤差は次のとおりです。

$$
\lvert1.235-1.23456\rvert=0.00044
$$

元の値と、丸めた後の値には差があります。

この差が丸め誤差です。

### 情報落ち

情報落ちは、非常に大きい数と非常に小さい数を加減算したとき、小さい方の下位桁が結果に反映されなくなる現象です。

$$
12345678+0.001
$$

保持できる有効桁数が限られていると、小さい方の 0.001 が結果から消える場合があります。


### 触って覚える：4種類の誤差を比較する

まず「丸め誤差」のまま有効数字を3桁から4桁に増やし、正確な値との差が小さくなることを確認しましょう。次に情報落ち・桁落ち・桁あふれへ切り替えて比べます。

ここでは**10進数の有効数字を指定して丸める学習用モデル**を使います。桁あふれだけは8ビット符号なし整数（0〜255）の例です。IEEE 754の演算を再現する教材ではありません。

<link rel="stylesheet" href="{{ '/assets/css/fe-floating-point-errors-demo.css' | relative_url }}">

<div id="fe-floating-errors-demo" class="fe-fpe" hidden>
  <strong>誤差の種類を選択</strong>
  <div class="fe-fpe-tabs" role="group" aria-label="誤差の種類">
    <button type="button" data-fe-fpe-mode="rounding" aria-pressed="true">丸め誤差</button>
    <button type="button" data-fe-fpe-mode="loss" aria-pressed="false">情報落ち</button>
    <button type="button" data-fe-fpe-mode="cancellation" aria-pressed="false">桁落ち</button>
    <button type="button" data-fe-fpe-mode="overflow" aria-pressed="false">桁あふれ</button>
  </div>
  <div class="fe-fpe-controls">
    <label id="fe-fpe-control-label" for="fe-fpe-slider">保持する有効数字</label>
    <input id="fe-fpe-slider" type="range" min="1" max="8" value="3" aria-describedby="fe-fpe-control-value">
    <output id="fe-fpe-control-value" for="fe-fpe-slider">3桁</output>
  </div>
  <div class="fe-fpe-result" aria-live="polite" aria-atomic="true">
    <div class="fe-fpe-reference"><strong>本来の計算・入力</strong><p id="fe-fpe-input">1 ÷ 3 = 0.333333…</p></div>
    <div class="fe-fpe-stored"><strong id="fe-fpe-result-label">有限桁での結果</strong><output id="fe-fpe-result">0.333</output></div>
    <div class="fe-fpe-difference"><strong id="fe-fpe-difference-label">絶対誤差</strong><p id="fe-fpe-difference">約0.00033333</p></div>
    <p id="fe-fpe-note" class="fe-fpe-hint">桁数を増やして変化を確認しましょう。</p>
  </div>
  <button id="fe-fpe-reset" type="button">この種類の初期値に戻す</button>
</div>
<script src="{{ '/assets/js/fe-floating-point-errors-demo.js' | relative_url }}" defer></script>

<noscript>
JavaScriptを利用できない場合の例：丸め誤差は 1 ÷ 3 = 0.333333… を有効数字3桁で 0.333 と表すと発生します。情報落ちは 1234 + 0.01 が有効数字4桁で 1234 となる例、桁落ちは 1.2345678 − 1.2345666 のような近い値の減算、桁あふれは8ビット符号なし整数で 250 + 6 = 256 が最大値255を超える例です。
</noscript>

操作で確認した現象を、次の科目Aの判断基準と結び付けてください。

## 科目Aでどう出る？

科目Aでは、用語の定義をそのまま問うだけでなく、現象の説明から用語を選ばせる形で出題されます。

判断するときは、まず**どのような演算をしているか**を確認します。

### 桁落ちを選ぶ目印

- 値がほぼ等しい
- 浮動小数点数同士を減算する
- 上位桁が打ち消される
- 有効桁数が大幅に減る


#### 「同符号の加算・減算」で迷ったら

絶対値がほぼ等しい**同符号**の2数なら、加算では上位桁は打ち消されません。減算すると上位桁が相殺されるため、桁落ちが起こりやすくなります。

<div class="cancellation-compare">
  <div>
    <b>同符号・近い値を加算</b>
    <span>1.234567 + 1.234561</span>
    <span>→ 上位桁は残る</span>
  </div>
  <div>
    <b>同符号・近い値を減算</b>
    <span>1.234567 − 1.234561</span>
    <span>→ 上位桁が相殺 → 桁落ち</span>
  </div>
</div>

<style>
.cancellation-compare{display:grid;grid-template-columns:1fr 1fr;gap:.8rem;margin:1.2rem 0}
.cancellation-compare div{border:1px solid #ccc;border-radius:9px;padding:.8rem}
.cancellation-compare code,.cancellation-compare span{display:block;margin-top:.45rem}
@media(max-width:600px){.cancellation-compare{grid-template-columns:1fr}}
</style>

> **「ほぼ等しい」だけで決めず、最後に「引いているか」を確認する。**

### 桁あふれを選ぶ目印

- 最大値を超える
- 表現可能な範囲を超える
- オーバーフローする


### 丸め誤差を選ぶ目印

- 表現できる桁数に限度がある
- 最下位桁より小さい部分を処理する
- 四捨五入、切捨て、切上げを行う

特に、問題文に **「最下位桁より小さい部分」** と **「四捨五入・切上げ・切捨て」** が並んでいれば、丸め誤差と判断しやすくなります。


### 情報落ちを選ぶ目印

- 大きさが大きく異なる数を加減算する
- 小さい方の数が結果に反映されない
- 一方の数の下位桁が消える


### 仮数部のビット数は「数値全体の桁数」ではない

例えば $(1.01)_2\times2^{18}$ は、指数で小数点の位置を動かすことで大きな値を表します。**仮数の精度は、数値全体が何桁になるかではなく、先頭の有効な1からどこまで細かく保持できるか**を示します。

一般的なIEEE 754単精度形式では、仮数部として保存する小数部分は23ビットですが、正規化された通常の数は先頭の `1` を省略しているため、**有効精度は計24ビット**です。試験で独自形式が指定されたら、その形式の定義を優先してください。

### 指数をそろえると、なぜ情報落ちが起こる？

小さい数の下位の情報が届かなくなる仕組みを、次の加算で見ます。

$$
\begin{aligned}\text{大きい数：}&(1.01)_2\times2^{18}\\\text{小さい数：}&(1.01)_2\times2^{-5}\end{aligned}
$$

指数の差は次のとおりです。

$$
18-(-5)=23
$$

大きい数の指数18にそろえると、小さい方の仮数を**右へ23桁ずらす**ことになります。

<div class="fe-fpe-alignment" role="group" aria-label="指数18にそろえた小さい数のビット位置">
  <p>小さい数の仮数を右へ23桁移動</p>
  <div class="fe-fpe-bitgrid">
    <div><small>小数第23位</small><strong class="fe-fpe-kept">1</strong><span>保持範囲内</span></div>
    <div><small>小数第24位</small><strong class="fe-fpe-lost">0</strong><span>範囲外</span></div>
    <div><small>小数第25位</small><strong class="fe-fpe-lost">1</strong><span>範囲外</span></div>
  </div>
  <p>第1〜22位は0です。範囲外のビットは丸め判定にも使われます。</p>
</div>

正規化した数の有効精度が24ビットなら、先頭の1を含めて**小数第23位まで**保持できます。小さい数の最初の1（小数第23位）は残せても、次の1（小数第25位）は保持範囲の外です。

つまり、この例では**小さい数が丸ごと必ず消えるわけではなく、一部の下位ビットが失われる**のがポイントです。実際の格納値は丸め規則の影響も受けます。

もし小さい数が $(1)_2\times2^{-5}$ だけなら、IEEE 754単精度のような24ビットの有効精度では、加算結果を正確に保持できます。一方、**先頭の1を含めて23ビット精度**の独自形式なら、その小さい数の1は保持範囲外です。

### 10進数で比べると、情報落ちと桁落ちは別の現象

ここでは有効数字が4桁で、最も近い表現可能な値へ丸める例を考えます。

<table id="fe-fpe-decimal" class="study-comparison study-comparison--stack" role="table" aria-label="10進数で比べる情報落ちと桁落ち">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-fpe-decimal-c0">現象</th><th role="columnheader" scope="col" id="fe-fpe-decimal-c1">正確な計算</th><th role="columnheader" scope="col" id="fe-fpe-decimal-c2">有限桁で起こること</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-decimal-r0" headers="fe-fpe-decimal-c0">情報落ち</th>
      <td role="cell" headers="fe-fpe-decimal-r0 fe-fpe-decimal-c1"><span class="study-comparison__label" aria-hidden="true">正確な計算</span>$12300+4=12304$</td>
      <td role="cell" headers="fe-fpe-decimal-r0 fe-fpe-decimal-c2"><span class="study-comparison__label" aria-hidden="true">有限桁で起こること</span>4桁精度では $1.230\times10^4$ となり、足した4が消える</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-decimal-r1" headers="fe-fpe-decimal-c0">桁落ち</th>
      <td role="cell" headers="fe-fpe-decimal-r1 fe-fpe-decimal-c1"><span class="study-comparison__label" aria-hidden="true">正確な計算</span>$1.2345-1.2344=0.0001$</td>
      <td role="cell" headers="fe-fpe-decimal-r1 fe-fpe-decimal-c2"><span class="study-comparison__label" aria-hidden="true">有限桁で起こること</span>入力にわずかな誤差があると、共通する上位桁が消え、残った差に対して誤差の割合が大きくなる</td>
    </tr>
  </tbody>
</table>

**桁落ちは「結果が小さいから誤り」ではありません。** 近い値の減算で元の値にあった誤差が目立ち、結果の信頼できる有効桁が減ることが問題です。入力が完全に正確なら、減算結果も正確な場合があります。

### 科目A：選択肢を切る3ステップ

1. **近い値の差か？** → 上位桁が打ち消されるなら桁落ちを疑う
2. **指数の差が大きいか？** → 指数をそろえ、小さい方の下位ビットが仮数の精度からはみ出すなら情報落ちを疑う
3. **桁数か値の範囲か？** → 下位桁の丸めなら丸め誤差、数値そのものが範囲外なら桁あふれ・アンダーフロー

「指数差が大きい」「引き算がある」だけで即決せず、**どの桁が失われるか**を確認するのが安全です。

### 絶対値の小さい順に加算する問題

問題文に「多数の数値を、絶対値の小さいものから順に加算する」とあれば、**情報落ちを抑える工夫**を疑います。


### 選択肢を切る比較表

<table id="fe-fpe-judgment" class="study-comparison study-comparison--stack" role="table" aria-label="試験問題の説明と判断">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-fpe-judgment-c0">説明</th><th role="columnheader" scope="col" id="fe-fpe-judgment-c1">判断</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-judgment-r0" headers="fe-fpe-judgment-c0">ほぼ等しい値の減算で有効桁数が減る</th>
      <td role="cell" headers="fe-fpe-judgment-r0 fe-fpe-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>桁落ち</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-judgment-r1" headers="fe-fpe-judgment-c0">計算結果が最大値を超える</th>
      <td role="cell" headers="fe-fpe-judgment-r1 fe-fpe-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>桁あふれ</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-judgment-r2" headers="fe-fpe-judgment-c0">最下位桁より小さい部分を四捨五入・切上げ・切捨てする</th>
      <td role="cell" headers="fe-fpe-judgment-r2 fe-fpe-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>丸め誤差</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-judgment-r3" headers="fe-fpe-judgment-c0">小さい値の下位桁が結果に残らない</th>
      <td role="cell" headers="fe-fpe-judgment-r3 fe-fpe-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>情報落ち</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-judgment-r4" headers="fe-fpe-judgment-c0">無限に続く計算を途中で終了する</th>
      <td role="cell" headers="fe-fpe-judgment-r4 fe-fpe-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>打切り誤差</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-judgment-r5" headers="fe-fpe-judgment-c0">小さすぎて表現可能範囲を下回る</th>
      <td role="cell" headers="fe-fpe-judgment-r5 fe-fpe-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>アンダーフロー</td>
    </tr>
  </tbody>
</table>

## 科目Bでどう使う？

科目Bでは、これらの用語を直接答える問題よりも、小数計算や比較処理の注意として役立ちます。

例えば、次のような比較です。

```text
0.1 + 0.2 == 0.3
```

浮動小数点数では、内部表現や丸めの影響によって、期待どおりに等しいと判定できない場合があります。

10進数の0.1 が2進数では有限小数にならない理由は、[有限小数になる条件とは？](/fe/finite-fraction-radix/)で、分母の素因数から整理しています。

そのため、プログラムでは許容誤差を使って比較することがあります。

$$
\left|\text{計算結果}-\text{期待値}\right|<\text{許容誤差}
$$

科目Bでは、細かな数値解析よりも、**浮動小数点数は常に完全に正確とは限らない**という前提を押さえておくと読みやすくなります。

## どんな場面で使う？

これらの誤差は、浮動小数点数を使う計算で注意が必要です。

- 科学技術計算
- センサデータの処理
- 統計計算
- シミュレーション
- 多数の小さな値を繰り返し加算する処理

### 桁落ちを避ける考え方

桁落ちは、近い値同士を直接引かない式へ変形することで防げる場合があります。

例えば、次の式です。

$$
\sqrt{x+1}-\sqrt{x}
$$

$x$ が大きいと、二つの平方根は近い値になります。

分母と分子を有理化すると、次の形に変えられます。

$$
\sqrt{x+1}-\sqrt{x}=\frac{1}{\sqrt{x+1}+\sqrt{x}}
$$

これにより、近い値同士を直接減算せずに計算できます。

ただし、有理化がすべての問題に使えるわけではありません。


## よくある誤解・混同

### 桁落ちと情報落ち

この二つは、どちらも有効な情報が失われるため混同しやすい用語です。

<table id="fe-fpe-compare" class="study-comparison study-comparison--pair" role="table" aria-label="桁落ちと情報落ちの比較">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-fpe-compare-c0">比較</th><th role="columnheader" scope="col" id="fe-fpe-compare-c1">桁落ち</th><th role="columnheader" scope="col" id="fe-fpe-compare-c2">情報落ち</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-compare-r0" headers="fe-fpe-compare-c0">数の大きさ</th>
      <td role="cell" headers="fe-fpe-compare-r0 fe-fpe-compare-c1"><span class="study-comparison__label" aria-hidden="true">桁落ち</span>ほぼ等しい</td>
      <td role="cell" headers="fe-fpe-compare-r0 fe-fpe-compare-c2"><span class="study-comparison__label" aria-hidden="true">情報落ち</span>大きく異なる</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-compare-r1" headers="fe-fpe-compare-c0">典型的な演算</th>
      <td role="cell" headers="fe-fpe-compare-r1 fe-fpe-compare-c1"><span class="study-comparison__label" aria-hidden="true">桁落ち</span>減算</td>
      <td role="cell" headers="fe-fpe-compare-r1 fe-fpe-compare-c2"><span class="study-comparison__label" aria-hidden="true">情報落ち</span>加算・減算</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-fpe-compare-r2" headers="fe-fpe-compare-c0">起きること</th>
      <td role="cell" headers="fe-fpe-compare-r2 fe-fpe-compare-c1"><span class="study-comparison__label" aria-hidden="true">桁落ち</span>上位桁が打ち消され、有効桁数が減る</td>
      <td role="cell" headers="fe-fpe-compare-r2 fe-fpe-compare-c2"><span class="study-comparison__label" aria-hidden="true">情報落ち</span>小さい数の下位桁が反映されない</td>
    </tr>
  </tbody>
</table>


### 桁落ちと丸め誤差

桁落ちは近い値の減算による打消し、丸め誤差は有限桁への丸めによる差です。

### 桁落ちと桁あふれ

桁落ちは精度の問題、桁あふれは表現範囲の問題です。

### 桁落ちは値が小さくなることではない

減算結果が小さくなるだけで、必ず桁落ちになるわけではありません。

問題は、上位桁が打ち消されたことで、入力値に含まれていた誤差が結果に対して相対的に大きくなり、有効桁数が減ることです。

### 丸め誤差は計算ミスではない

コンピュータが有限桁で数値を表現する以上、丸め誤差を完全に避けられない場合があります。

計算方法やデータ型を工夫して、誤差の影響を小さくすることが大切です。

## 確認問題

次のうち、情報落ちの説明として最も適切なものはどれでしょうか。

1. ほぼ等しい二つの値を減算し、有効桁数が減少する
2. 演算結果が表現可能な最大値を超える
3. 表現できない下位桁を四捨五入する
4. 大きさが大きく異なる数を加算し、小さい方の値が結果に反映されない

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

正解は **4** です。

- 1：桁落ち。近い値の減算で上位桁が打ち消されます。
- 2：桁あふれ。表現できる最大値を超えています。
- 3：丸め誤差。有限桁に収める操作です。
- 4：情報落ち。小さい値が結果に反映されません。

</details>

## 国際標準で確認する

浮動小数点演算の丸めや例外処理などを定める代表的な国際標準が **IEEE 754** です。

- [IEEE：IEEE 754-2019 - Standard for Floating-Point Arithmetic](https://standards.ieee.org/ieee/754/6210/)

FE試験では規格の細かな丸めモードなどを暗記する必要はありません。まず、誤差の原因を見て切り分けます。


## まとめ（試験直前用）

- 桁落ちは、ほぼ等しい値同士の減算で有効桁数が減る現象
- 桁あふれは、演算結果が表現可能な範囲を超える現象
- 丸め誤差は、表現できない下位桁を丸めることで生じる誤差
- 情報落ちは、大きさが異なる数の加減算で小さい数の情報が失われる現象
- 絶対値の小さい順に加算すると、情報落ちを抑えられる場合がある
- 打切り誤差は、無限に続く計算などを途中で終了することで生じる
- アンダーフローは、小さすぎて表現可能範囲を下回る現象
- 仮数部23ビットと、IEEE 754単精度の有効精度24ビット（省略された先頭の1を含む）は区別する
- 「近い値を引く」「大＋小」「途中で止める」「小さすぎる」で原因から切り分ける

{% include fe_article_footer.html %}