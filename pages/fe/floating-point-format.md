---
layout: page
title: 浮動小数点形式とは？符号・指数部・仮数部のビット列を読む方法【基本情報技術者試験】
description: 浮動小数点形式を「符号・指数部・仮数部を使って小数を表す形式」として整理し、最大値を表すビット列、指数部と仮数部の役割、2進数から16進数への変換をFE試験で切れるように解説します。
permalink: /fe/floating-point-format/
tags: [fe, fe-technology, computer-system]
fe_section: テクノロジ系
fe_subsection: コンピュータシステム
fe_order: 58
date: 2026-07-10
last_modified_at: 2026-11-29
---

## まず結論

浮動小数点形式とは、**符号・指数部・仮数部を使って小数を表す形式**です。

基本情報技術者試験では、ビット列を細かく計算する前に、次の3つを見ます。

| 部分 | 役割 | 正の最大値を考えるとき |
|---|---|---|
| 符号部 | 正か負かを表す | 正の数にする |
| 指数部 | 値の大きさの範囲を表す | できるだけ大きくする |
| 仮数部 | 有効数字を表す | できるだけ大きくする |

判断の基本は次のとおりです。

**正の最大値を求めるときは、符号を正にし、有限値に使える指数と仮数を最大にします。**

ただし、**各部分のビット数や指数の表し方は、問題文で指定された形式に従います**。ここで最大にするのは、ビット列をその規則で読んだ**指数の値**です。「指数部をすべて1にする」とは限りません。

このページでは、**符号部・指数部・仮数部のビット列を読む問題**を中心に扱います。仮数・指数・基数の基本は[浮動小数点表示](/fe/floating-point-representation/)、正規化は[浮動小数点数の正規化](/fe/floating-point-normalization/)、誤差の種類は[浮動小数点の誤差](/fe/floating-point-errors/)を参照してください。

## 直感的な説明

浮動小数点形式は、小数をそのまま並べるのではなく、**符号・大きさ・細かい値**に分けて表す方法です。

例えば、同じ仮数と指数でも、符号部を変えると正負が入れ替わります。指数部を変えると倍率が変わり、仮数部を変えると数の中身が変わります。

## 定義・仕組み

- **符号部 S**：正負を表します。例えば0が正、1が負です。
- **指数部 E**：倍率を決めます。ビット列から指数を求める規則は形式によって異なります。
- **仮数部 M**：有効数字を表す部分です。小数点の位置や省略されるビットの扱いも形式によって異なります。

### 問題独自の形式に注意する

FE試験では、IEEE 754そのものではなく、問題文で独自の形式が指定されることがあります。

例えば、24ビットを次のように分ける形式です。

- 符号部 S：1ビット（0が正、1が負）
- 指数部 E：7ビット
- 仮数部 M：16ビット

```text
S EEEEEEE MMMMMMMMMMMMMMMM
```

指数部Eは符号なし整数として読み、この例では特殊値用の予約はないものとします。さらに、値が次の式で表されるとします。

$$
a=(-1)^S\times 16^{E-64}\times (0.M)_2
$$

$(0.M)_2$ は16ビットの M を小数点以下に並べた2進小数です。

この例では、$E-64$ のように一定値を引くことで、指数部から正の指数と負の指数の両方を表せるようにしています。

このような問題では、**一般的な浮動小数点形式の知識に加えて、問題文で示されたビット配置と計算式を読むこと**が重要です。

### IEEE 754との違い

実際のコンピュータでは、IEEE 754に基づく浮動小数点形式が広く使われています。IEEE 754の一般的な2進形式では、指数部がすべて1のパターンは無限大やNaN（非数）に使われるため、**有限の最大値を求めるときは除外します**。

ただし、試験問題では学習用に簡略化された形式や、基数が16の独自形式が示されることがあります。

**標準形式の規則と、試験で指定された独自形式の規則を混同しない**ことが重要です。

このテーマは、基本情報技術者試験の「データ表現」や「コンピュータシステム」と関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、浮動小数点形式のビット列から、最大値や最小値を表すものを選ぶ問題が出ることがあります。

効率よく解く手順は、次のとおりです。

1. 問題文で符号部・指数部・仮数部の位置を確認する
2. 符号部が何を表すか確認する
3. 正の最大値なら、符号部を正にする
4. 指定された表現で、有限値に使える指数の値を最大にする
5. 仮数部を最大にする
6. 必要なら、4ビットずつ区切って16進数に直す

### 独自形式の計算例

先ほどの24ビット形式で、正の最大値を表す例を考えます。

この例には特殊値の予約がないので、指数部は127（7ビットすべて1）、実際の指数は63です。仮数部もすべて1にします。

<link rel="stylesheet" href="{{ '/assets/css/fe-visualizer.css' | relative_url }}">
<link rel="stylesheet" href="{{ '/assets/css/fe-floating-point-format-visualizer.css' | relative_url }}">

<div class="fe-fmt-fields" role="group" aria-label="24ビット独自形式の最大値">
  <div class="fe-fmt-field fe-fmt-sign"><strong>符号 S（1ビット）</strong><code>0</code><small>正</small></div>
  <div class="fe-fmt-field fe-fmt-exp"><strong>指数 E（7ビット）</strong><code>1111111</code><small>127 − 64 = 63</small></div>
  <div class="fe-fmt-field fe-fmt-mant"><strong>仮数 M（16ビット）</strong><code>1111111111111111</code><small>最大の2進小数</small></div>
</div>

次に、連結したビット列を左から4ビットずつ区切り、16進数に変換します。

<div class="fe-fmt-hex" role="group" aria-label="0111は7、1111はF。16進数は7FFFFF">
  <div><code>0111</code><span>↓</span><strong>7</strong></div>
  <div><code>1111</code><span>↓</span><strong>F</strong></div>
  <div><code>1111</code><span>↓</span><strong>F</strong></div>
  <div><code>1111</code><span>↓</span><strong>F</strong></div>
  <div><code>1111</code><span>↓</span><strong>F</strong></div>
  <div><code>1111</code><span>↓</span><strong>F</strong></div>
</div>

したがって、この24ビット独自形式の正の最大値を表すビット列は16進数で **7FFFFF** です。

### 独自の計算例：負の指数を2の補数で格納する

**例題に使う独自形式**を先に確認します。ここでは、10進数の **0.1875** を次の16ビット形式で表します。

| 部分 | ビット数 | この例での規則 |
|---|---:|---|
| 符号部 S | 1 | 0＝正、1＝負 |
| 指数部 E | 4 | **符号付き2の補数**で指数を格納（−8～＋7） |
| 仮数部 M | 11 | 2進小数の `0.M`。先頭が1になるよう正規化する |

この独自形式の値は次の式で求めます。

$$
a=(-1)^S\times (0.M)_2\times 2^E
$$

$E$ は4ビットを符号付き2の補数として読んだ値です。IEEE 754の指数の表し方とは異なります。

#### 手順1：10進小数を2進数へ

$$
\begin{aligned}0.1875&=\frac{1}{8}+\frac{1}{16}\\&=(0.0011)_2\end{aligned}
$$

#### 手順2：仮数部を正規化する

仮数の最上位の小数けたが1になるよう、小数点位置を移します。

$$
\begin{aligned}(0.0011)_2\times 2^0\\=(0.11)_2\times 2^{-2}\end{aligned}
$$

値を変えないために、**仮数を4倍した分、指数を−2にする**のがポイントです。ここでは正規化後の仮数は $(0.11)_2$、指数は −2 です。

#### 手順3：指数 −2 を4ビットの2の補数に変換

1. ＋2を4ビットで表す：`0010`
2. ビットを反転する：`1101`
3. 1を加える：`1110`

したがって、**指数部は `1110`** です。

※ `1110` を符号なし整数として読むと14ですが、**この例では4ビットの2の補数表現なので−2** です。ここを間違えやすいので注意します。

同じ4ビットの2の補数で、**指数の最大値は `0111` の＋7**です。全ビットが1の `1111` は−1なので、ビット列をすべて1にしても最大にはなりません。

#### 手順4：符号・指数・仮数をつなぐ

0.1875 は正なので符号部は0です。仮数 $(0.11)_2$ の小数点以下を11ビットにすると `11000000000` になります。

<div class="fe-fmt-fields" role="group" aria-label="16ビットの符号・指数・仮数">
  <div class="fe-fmt-field fe-fmt-sign"><strong>符号 S（1ビット）</strong><code>0</code><small>正の数</small></div>
  <div class="fe-fmt-field fe-fmt-exp"><strong>指数 E（4ビット）</strong><code>1110</code><small>2の補数で−2</small></div>
  <div class="fe-fmt-field fe-fmt-mant"><strong>仮数 M（11ビット）</strong><code>11000000000</code><small>0.11（2進数）</small></div>
</div>

**検算：** 仮数を10進数に直して倍率を掛けます。

$$
\begin{aligned}(0.11)_2&=\frac12+\frac14=0.75\\0.75\times 2^{-2}&=0.1875\end{aligned}
$$

<div class="fe-learning-demo fe-fmt-demo" data-fe-fmt-demo hidden>
  <p class="fe-learning-demo__title">触って覚える：ビット列から数値を読み取る</p>
  <p class="fe-learning-demo__lead">まず「符号部」の0を押して、値が負になることを確かめましょう。各ビットは押すたびに0と1が切り替わります。</p>
  <p>16ビットの独自形式です。指数は4ビットの2の補数、仮数は小数点以下11ビットです。IEEE 754ではありません。</p>
  <div class="fe-fmt-field fe-fmt-sign"><strong>符号部 S（1ビット）</strong><div class="fe-fmt-buttons"><button type="button" data-fmt-bit="s" data-weight="0" aria-label="符号部 左から1ビット" aria-pressed="false">0</button></div><span data-fmt-sign>正</span></div>
  <div class="fe-fmt-field fe-fmt-exp"><strong>指数部 E（4ビット）</strong><div class="fe-fmt-buttons"><button type="button" data-fmt-bit="e" data-weight="3" aria-label="指数部 左から1ビット" aria-pressed="true">1</button><button type="button" data-fmt-bit="e" data-weight="2" aria-label="指数部 左から2ビット" aria-pressed="true">1</button><button type="button" data-fmt-bit="e" data-weight="1" aria-label="指数部 左から3ビット" aria-pressed="true">1</button><button type="button" data-fmt-bit="e" data-weight="0" aria-label="指数部 左から4ビット" aria-pressed="false">0</button></div><span>指数：<strong data-fmt-exponent>−2</strong></span></div>
  <div class="fe-fmt-field fe-fmt-mant"><strong>仮数部 M（11ビット）</strong><div class="fe-fmt-buttons fe-fmt-buttons--mant"><button type="button" data-fmt-bit="m" data-weight="10" aria-label="仮数部 左から1ビット" aria-pressed="true">1</button><button type="button" data-fmt-bit="m" data-weight="9" aria-label="仮数部 左から2ビット" aria-pressed="true">1</button><button type="button" data-fmt-bit="m" data-weight="8" aria-label="仮数部 左から3ビット" aria-pressed="false">0</button><button type="button" data-fmt-bit="m" data-weight="7" aria-label="仮数部 左から4ビット" aria-pressed="false">0</button><button type="button" data-fmt-bit="m" data-weight="6" aria-label="仮数部 左から5ビット" aria-pressed="false">0</button><button type="button" data-fmt-bit="m" data-weight="5" aria-label="仮数部 左から6ビット" aria-pressed="false">0</button><button type="button" data-fmt-bit="m" data-weight="4" aria-label="仮数部 左から7ビット" aria-pressed="false">0</button><button type="button" data-fmt-bit="m" data-weight="3" aria-label="仮数部 左から8ビット" aria-pressed="false">0</button><button type="button" data-fmt-bit="m" data-weight="2" aria-label="仮数部 左から9ビット" aria-pressed="false">0</button><button type="button" data-fmt-bit="m" data-weight="1" aria-label="仮数部 左から10ビット" aria-pressed="false">0</button><button type="button" data-fmt-bit="m" data-weight="0" aria-label="仮数部 左から11ビット" aria-pressed="false">0</button></div><span>2進小数：<span data-fmt-fraction-bits>0.11000000000</span></span><span>10進数：<strong data-fmt-fraction>0.75</strong></span></div>
  <div class="fe-learning-demo__result" role="status" aria-atomic="true">
    <p data-fmt-normalized>正規化条件を満たしています。</p>
    <p>計算式（仮数は10進数）</p>
    <p><span data-fmt-calc-sign>1</span> × <span data-fmt-calc-fraction>0.75</span> × 2<sup data-fmt-calc-exponent>−2</sup></p>
    <p>計算結果（10進数）<strong data-fmt-value>0.1875</strong></p>
    <p>16進数のビット列：<strong data-fmt-hex>7600</strong></p>
    <p data-fmt-feedback>符号部の0を押してみましょう。</p>
  </div>
  <div class="fe-learning-demo__controls">
    <button type="button" class="fe-learning-demo__button" data-fmt-max>正の最大値にする</button>
    <button type="button" class="fe-learning-demo__button" data-fmt-reset>最初から</button>
  </div>
  <p class="fe-learning-demo__hint">見るポイント：指数部の1111は−1、0111は＋7です。すべて1でも指数が最大とは限りません。</p>
</div>

<script src="{{ '/assets/js/fe-floating-point-format-visualizer.js' | relative_url }}" defer></script>

この手順は、**数値を2進数にする → 正規化する → 指数を指定の符号表現に変換する → ビットを結合する**、の順です。正規化の考え方そのものは[浮動小数点数の正規化](/fe/floating-point-normalization/)で学べます。

## どんな場面で使う？


プログラムやアルゴリズムの問題で、数値の表現範囲、丸め誤差、桁落ち、オーバーフローのような話が出る可能性はあります。

- 指数部：主に表現できる値の大きさの範囲に関係します。
- 仮数部：主に有効桁数や精度に関係します。

数値の表現と計算誤差の関係は[浮動小数点の誤差](/fe/floating-point-errors/)で確認できます。

## よくある誤解・混同

浮動小数点形式では、次の混同がよく起こります。

| 混同 | 正しい切り分け |
|---|---|
| 最大値なので全部1にすればよい | 符号部まで1にすると負の数になる形式が多い |
| 先頭が1でも大きいと思う | 先頭が符号なら、1は負を表すことがある |
| 指数部だけ最大にすればよい | 仮数部も最大にする必要がある |
| 仮数部だけ見ればよい | 指数部も値の大きさに大きく関係する |
| どの問題もIEEE 754で解く | 問題文で独自形式が指定されていれば、その定義に従う |
| 2進数から16進数への変換で桁をずらす | 4ビットずつ区切って変換する |

特に、最大値を問われたときは、次の順で見ます。

1. 正の値を表す符号を選ぶ。
2. 指定された規則で指数の値を最大にする。
3. 仮数を最大にする。

先頭ビットが符号部なら、先頭が1の選択肢は、正の最大値ではない可能性があります。

## 国際標準で確認する

実際のコンピュータで広く使われる浮動小数点演算には、**IEEE 754** という国際標準があります。

- [IEEE：IEEE 754-2019 - Standard for Floating-Point Arithmetic](https://standards.ieee.org/ieee/754/6210/)

ただし、FE試験ではIEEE 754そのものではなく、問題文で独自のビット配置や指数表現が定義されることがあります。

試験問題を解くときは、問題文のビット配置と指数の解釈を最優先します。

この切り分けが重要です。

## まとめ（試験直前用）

- 浮動小数点形式は、符号部・指数部・仮数部で小数を表す形式
- 符号部は正負、指数部は値の大きさ、仮数部は有効数字に関係する
- 正の最大値を作るなら、まず符号部を正にする
- 指数は指定の表現で解釈し、有限値に使える範囲で最大にする。仮数部も最大にする
- 問題文で独自形式が指定されていれば、そのビット配置と式に従う
- 2進数を16進数に直すときは、4ビットずつ区切る
- FE試験では、ビット列・数値誤差・表現範囲を切り分けて考える

{% include fe_article_footer.html %}
