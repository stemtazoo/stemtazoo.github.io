---
layout: page
title: 浮動小数点数の正規化とは？仮数部と指数部を整える操作【基本情報技術者試験】
description: 浮動小数点数の正規化を「値を変えずに仮数部と指数部の表し方を整える操作」として整理し、切上げ・切捨て・けた上げやデータ分析の正規化との違いをFE試験向けに解説します。
permalink: /fe/floating-point-normalization/
tags: [fe, fe-technology, basic-theory]
fe_section: テクノロジ系
fe_subsection: 基礎理論
fe_order: 20
date: 2026-07-04
last_modified_at: 2026-11-29
---

## まず結論

浮動小数点数の正規化とは、**数の値は変えずに、仮数部と指数部の表し方を整える操作**です。

基本情報技術者試験では、次のように判断すると選択肢を切りやすくなります。

- 仮数部の有効な数字を先頭に寄せる
- 小数点の位置を動かし、指数部も合わせて調整する
- 数値そのものは変えない

このような操作を、浮動小数点数の正規化といいます。

データ分析の正規化とは意味が少し違うので、**何の分野の正規化か** を先に見ることが大切です。

このページは、**値を変えずに仮数部と指数部を整える操作**に絞った記事です。浮動小数点表示の基本は[浮動小数点表示](/fe/floating-point-representation/)、ビット列の読み方は[浮動小数点形式](/fe/floating-point-format/)で確認できます。

## 直感的な説明

浮動小数点数の正規化は、数の「置き方」をきれいにそろえる作業です。

例えば、同じ数でも、次のように複数の表し方ができます。

$$
\begin{aligned}
&(0.00101)_2\times 2^5\\
&=(0.0101)_2\times 2^4\\
&=(0.101)_2\times 2^3\\
&=5\quad\text{（10進数）}
\end{aligned}
$$

これらは、小数点の位置と指数を調整しているだけなので、表している値は同じです。

ただし、仮数部の先頭に 0 が多いと、限られたけた数をむだに使ってしまいます。

そこで、仮数部の有効な数字が前に来るように表し方を整えます。

この例では、正の数の仮数を2進数の $0.1\ldots$ の形にそろえる方式を使います。$1.\ldots$ の形にそろえる方式もあるため、試験では問題文の指定に従います。

<link rel="stylesheet" href="{{ '/assets/css/fe-visualizer.css' | relative_url }}">
<link rel="stylesheet" href="{{ '/assets/css/fe-floating-point-normalization-visualizer.css' | relative_url }}">

<figure class="fe-floatnorm-flow" aria-label="正規化の前後で値が5のまま変わらない">
  <div class="fe-floatnorm-flow__state"><span class="fe-floatnorm-m">0.00101<sub>2</sub></span> × <span class="fe-floatnorm-b">2</span><sup class="fe-floatnorm-e">5</sup></div>
  <div class="fe-floatnorm-flow__arrow">↓ 仮数を2倍・指数を1減らす</div>
  <div class="fe-floatnorm-flow__state"><span class="fe-floatnorm-m">0.0101<sub>2</sub></span> × <span class="fe-floatnorm-b">2</span><sup class="fe-floatnorm-e">4</sup></div>
  <div class="fe-floatnorm-flow__arrow">↓ 仮数を2倍・指数を1減らす</div>
  <div class="fe-floatnorm-flow__state fe-floatnorm-flow__done"><span class="fe-floatnorm-m">0.101<sub>2</sub></span> × <span class="fe-floatnorm-b">2</span><sup class="fe-floatnorm-e">3</sup><small>正規化完了</small></div>
  <figcaption>どの段階でも値は10進数で5です。</figcaption>
</figure>

<div class="fe-learning-demo fe-floatnorm-demo" data-fe-floatnorm-demo>
  <p class="fe-learning-demo__title">触って覚える：浮動小数点数の正規化</p>
  <p class="fe-learning-demo__lead">まず「1ステップ進める」を押して、仮数と指数の変化を確認しましょう。</p>
  <div class="fe-floatnorm-demo__expression">
    <span class="fe-floatnorm-demo__part fe-floatnorm-m"><strong data-floatnorm-mantissa>0.00101</strong><small>仮数（2進数）</small></span>
    <span>×</span>
    <span class="fe-floatnorm-demo__power"><span class="fe-floatnorm-demo__part fe-floatnorm-b"><strong>2</strong><small>基数</small></span><span class="fe-floatnorm-demo__part fe-floatnorm-e"><strong data-floatnorm-exponent>5</strong><small>指数</small></span></span>
  </div>
  <div class="fe-learning-demo__result" role="status" aria-atomic="true">
    <p>進捗：<span data-floatnorm-step>0 / 2</span></p>
    <p>計算結果（10進数）<strong data-floatnorm-value>5</strong></p>
    <p data-floatnorm-calculation>0.15625 × 32 = 5</p>
    <p data-floatnorm-status>小数点の直後に0が2けたあります。値は5です。</p>
  </div>
  <div class="fe-learning-demo__controls" data-floatnorm-controls hidden>
    <button type="button" class="fe-learning-demo__button" data-floatnorm-next>1ステップ進める</button>
    <button type="button" class="fe-learning-demo__button" data-floatnorm-reset>最初から</button>
  </div>
  <p class="fe-learning-demo__hint">見るポイント：仮数は2倍、倍率は半分になりますが、積は変わりません。</p>
  <noscript><p>上の図の3段階はすべて値が5です。最後は小数点の直後が1になっています。</p></noscript>
</div>

<script src="{{ '/assets/js/fe-floating-point-normalization-visualizer.js' | relative_url }}" defer></script>

このように、**値は変えずに、表し方を標準形にそろえる** のが浮動小数点数の正規化です。

英語では、normalize the number のように表現できます。

## 定義・仕組み

浮動小数点表示では、数を次のような形で表します。

$$
a=f\times r^e
$$

$f$ は仮数、$r$ は基数、$e$ は指数です。

2進数で考えると、基数は 2 です。

この例の正規化では、小数点の直後のけたが1になるように小数点の位置を調整します。

そのとき、数の値が変わらないように、指数部も合わせて調整します。

| 操作 | 何をする？ |
|---|---|
| 仮数部の調整 | 有効な数字が前に来るように小数点位置を動かす |
| 指数部の調整 | 小数点を動かした分だけ指数を補正する |
| 値の維持 | 表し方だけを変え、数値そのものは変えない |

例えば、10進数で考えると分かりやすいです。

$$
\begin{aligned}
1230&=1.23\times 10^3\\
&=12.3\times 10^2\\
&=0.123\times 10^4
\end{aligned}
$$

最初の式では1.23が仮数部、3が指数部です。どの式も同じ値ですが、表し方を一定のルールにそろえることで、比較や計算がしやすくなります。

コンピュータの浮動小数点数では、使えるけた数に限りがあります。

そのため、仮数部の先頭に不要な 0 が並ぶより、有効な数字を前に寄せた方が、限られたけた数を有効に使えます。

このテーマは、基本情報技術者試験の「テクノロジ系」や「基礎理論」と関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、浮動小数点数の正規化は、用語の意味を問う問題として出題されやすいです。

判断するときは、問題文の中に **仮数部**、**指数部**、**最上位けた**、**0以外** といった言葉があるかを見ます。

| 選択肢 | 意味 | 正規化との切り分け |
|---|---|---|
| 切上げ | 端数を上の値に丸める | 小数点位置を整える話ではない |
| 切捨て | 端数を捨てる | 値の一部を捨てる話 |
| けた上げ | 計算で繰り上がる | 加算などで桁が増える話 |
| 正規化 | 表し方を標準形にそろえる | 仮数部と指数部を調整する話 |

正規化の**目的**を問われたときは、表現できる数値の範囲と有効桁数を区別します。

| 問われていること | 判断基準 |
|---|---|
| 表現できる数値の範囲 | 主に指数部のビット数や指数の範囲で決まる |
| 有効数字の桁数・精度 | 主に仮数部のビット数で決まる |
| 正規化の目的 | 仮数部の先頭の不要な0を減らし、限られた桁で有効数字をできるだけ多く保持する |

**「有効桁数を最大限確保する」なら正規化**です。正規化によって指数部の表現範囲が広がるわけではありません。

問題文に次の表現があれば、正規化を選びます。

**仮数部の最上位けたが0以外になるようにする**

これは、丸める操作ではありません。

また、計算結果が繰り上がる操作でもありません。

**値そのものではなく、浮動小数点表示の形を整えている** と読めれば、正規化を選べます。

## どんな場面で使う？


数値表現やプログラムの計算を読むときに、次の感覚は役立ちます。

コンピュータは実数を決まった形式にして扱います。

浮動小数点数では、数を仮数部と指数部に分けます。

そのため、同じ値でも表し方が複数ある場合があります。

正規化は、それらの表し方を一定の形にそろえる操作です。

問題文で浮動小数点数が出たら、まず次の順で読むと分かりやすいです。

1. 仮数部はどこかを見る
2. 指数部はどこかを見る
3. 小数点位置を動かしているかを見る
4. 値を変えているのか、表し方だけを変えているのかを見る

正規化では、基本的に **値は変えず、表し方を変える** と押さえます。

## よくある誤解・混同

正規化という言葉は、分野によって意味が変わります。

ここが一番の混同ポイントです。

| 分野 | 正規化の意味 | 何をそろえる？ |
|---|---|---|
| 浮動小数点数 | 仮数部と指数部の表し方を整える | 数値の表現形式 |
| データ分析 | 値のスケールをそろえる | データの範囲や単位感 |
| データベース | 重複や更新時の不整合を減らす | 表の構造 |

データ分析での正規化は、例えば値を 0〜1 の範囲に変換するような処理です。

例えば身長、体重、売上など、単位や大きさが違う値を扱いやすくします。

一方で、浮動小数点数の正規化は、値のスケール変換ではありません。

**数の値は変えずに、仮数部と指数部の表し方を整えます。**

同じ「正規化」でも、文脈が違うと見ている対象が違います。

FE試験では、**何を正規化しているのか** を先に確認すると安全です。

- 仮数部・指数部が出たら、浮動小数点数の正規化
- 0〜1、平均、標準偏差が出たら、データ分析の正規化や標準化
- 表、重複、更新時の不整合が出たら、データベースの正規化

このテーマでは、**仮数部の先頭を0以外にする** が決め手です。

## まとめ（試験直前用）

- 浮動小数点数の正規化は、値を変えずに表し方を整える操作
- 判断の合図は、仮数部、指数部、最上位けた、0以外
- 小数点位置を動かしたら、値が変わらないように指数部も調整する
- 切上げ・切捨ては丸め、けた上げは繰り上がりなので別物
- データ分析の正規化とは文脈が違うので、何を正規化しているかを見る

{% include fe_article_footer.html %}
