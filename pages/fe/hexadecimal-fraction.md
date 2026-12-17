---
layout: page
title: 16進小数とは？桁の重みと分数の変換方法【基本情報技術者試験】
description: 16進小数の小数点以下は1/16、1/256、1/4096の重みをもちます。分数を16進小数に直す方法と、整数部を含む16進小数を10進数の分数へ通分・約分する方法を整理し、各桁を変える操作教材と確認問題でFE科目Aの計算手順を学びます。
permalink: /fe/hexadecimal-fraction/
tags: [fe, fe-technology, basic-theory]
fe_section: テクノロジ系
fe_subsection: 基礎理論
fe_order: 25
date: 2026-07-05
last_modified_at: 2026-12-17
---

## まず結論

16進小数とは、**小数点より右側の各桁が、16分の1、256分の1、4096分の1のような重みをもつ小数**です。

基本情報技術者試験では、分数を16進小数に直すとき、まず次の対応を思い出します。

$$
\begin{aligned}0.1_{16}&=\frac1{16}\\0.01_{16}&=\frac1{256}\\0.001_{16}&=\frac1{4096}\end{aligned}
$$

つまり、16進小数では **小数第1位は16分の1、小数第2位は256分の1** です。16進小数を10進数の分数に直すときは、整数部と小数部の各桁に重みを掛けて足し、通分・約分します。

このページでは、**16進小数の桁の重みと分数の意味**を中心に扱います。16進数を2進数へ直して効率よく変換する手順は、[16進小数の変換とは？](/fe/hexadecimal-fraction-conversion/) で整理しています。2倍・4倍・8倍などの計算は、[16進小数を2のべき乗倍する方法](/fe/hexadecimal-fraction-bit-shift/) で整理しています。

2進・8進・10進・16進で「有限小数になるか」を分母の素因数から判断する方法は、[有限小数になる条件とは？](/fe/finite-fraction-radix/)で確認できます。

## 直感的な説明

10進数の小数では、右に1桁進むごとに、重みが10分の1になります。

$$
\begin{aligned}0.1_{10}&=\frac1{10}\\0.01_{10}&=\frac1{100}\end{aligned}
$$

16進数でも考え方は同じです。

ただし、10分の1ずつではなく、**16分の1ずつ小さくなる** と考えます。

$$
\begin{aligned}0.1_{16}&=\frac1{16}\\0.01_{16}&=\frac1{16\times16}\\&=\frac1{256}\end{aligned}
$$

ここで大事なのは、見た目の 0.01 を10進数の0.01と読まないことです。

16進数の $0.01_{16}$ は、10進数の $\frac{1}{100}$ ではなく、$\frac{1}{256}$ です。

## 定義・仕組み

16進小数の各桁の重みは、次のようになります。

| 位置 | 重み | 例 |
|---|---:|---|
| 小数第1位 | $16^{-1} = \frac{1}{16}$ | $0.1_{16}$ |
| 小数第2位 | $16^{-2} = \frac{1}{256}$ | $0.01_{16}$ |
| 小数第3位 | $16^{-3} = \frac{1}{4096}$ | $0.001_{16}$ |

16進数では、1桁に `0` から `F` までの値を入れられます。

| 16進の数字 | 10進での値 |
|---|---:|
| 0 | 0 |
| 1 | 1 |
| 2 | 2 |
| 8 | 8 |
| A | 10 |
| F | 15 |

例えば、16進小数の $0.08_{16}$ は次の意味です。

$$
\begin{aligned}0.08_{16}&=0\times\frac1{16}+8\times\frac1{256}\\&=\frac8{256}\\&=\frac1{32}\end{aligned}
$$

したがって、10進数の分数 $\frac{1}{32}$ は、16進小数では $0.08_{16}$ と表せます。

公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。16進数や2進数の考え方は、基礎理論やコンピュータ内部の数値表現と関係が深い内容です。

### 16進小数を10進数の分数に直す

整数部と小数部を含む $(2\mathrm{B}.6\mathrm{C})_{16}$ を例にします。Bは11、Cは12です。

| 桁 | 重み | 桁の値 |
|---|---:|---:|
| 2 | $16^1$ | $2\times16=32$ |
| B | $16^0$ | $11\times1=11$ |
| 6 | $16^{-1}$ | $\frac{6}{16}$ |
| C | $16^{-2}$ | $\frac{12}{256}$ |

整数部は $32+11=43$ です。小数部は分母を256にそろえます。

$$
\begin{aligned}
\frac{6}{16}+\frac{12}{256}
&=\frac{96+12}{256}\\
&=\frac{108}{256}\\
&=\frac{27}{64}
\end{aligned}
$$

整数部を足し、1つの分数で表します。

$$
\begin{aligned}
(2\mathrm{B}.6\mathrm{C})_{16}
&=43+\frac{27}{64}\\
&=\frac{43\times64+27}{64}\\
&=\frac{2779}{64}
\end{aligned}
$$

**小数点以下が2桁なら、まず分母を $16^2=256$ にそろえます。** 約分すると分母は256より小さくなることがあります。

### 触って覚える：桁の重みと分数

小数第2位（C）の「＋」を押して、10進小数の値が $1/256$ だけ増えることを確認しましょう。次に小数第1位と整数部も変えて比較します。

各桁は0〜Fの範囲で独立して変更します。繰上げ・繰下げは行いません。各桁の下に重みとその桁が表す値を表示し、全体の値を通分・約分します。

<link rel="stylesheet" href="{{ '/assets/css/first-step-demos.css' | relative_url }}">
<link rel="stylesheet" href="{{ '/assets/css/fe-hex-fraction-visualizer.css' | relative_url }}">
<div class="first-step-demo fe-hex-fraction" data-fe-hex-fraction>
  <div class="hex-places">
    <div class="hex-group">
      <p class="hex-group-title">整数部</p>
      <div class="hex-group-digits">
      <div class="hex-place" role="group" aria-label="整数第2位">
        <button type="button" data-hex-step="1" data-hex-index="0" aria-label="整数第2位を1増やす" hidden>＋</button>
        <strong class="hex-digit" data-hex-digit="0">2</strong>
        <button type="button" data-hex-step="-1" data-hex-index="0" aria-label="整数第2位を1減らす" hidden>−</button>
        <span class="hex-weight">× 16</span>
        <span class="hex-term" data-hex-term="0">32</span>
      </div>
      <div class="hex-place" role="group" aria-label="整数第1位">
        <button type="button" data-hex-step="1" data-hex-index="1" aria-label="整数第1位を1増やす" hidden>＋</button>
        <strong class="hex-digit" data-hex-digit="1">B</strong>
        <button type="button" data-hex-step="-1" data-hex-index="1" aria-label="整数第1位を1減らす" hidden>−</button>
        <span class="hex-weight">× 1</span>
        <span class="hex-term" data-hex-term="1">11</span>
      </div>
      </div>
    </div>
    <div class="hex-group hex-group--fraction">
      <p class="hex-group-title">小数部</p>
      <div class="hex-group-digits">
      <div class="hex-place" role="group" aria-label="小数第1位">
        <button type="button" data-hex-step="1" data-hex-index="2" aria-label="小数第1位を1増やす" hidden>＋</button>
        <strong class="hex-digit" data-hex-digit="2">6</strong>
        <button type="button" data-hex-step="-1" data-hex-index="2" aria-label="小数第1位を1減らす" hidden>−</button>
        <span class="hex-weight">× 1/16</span>
        <span class="hex-term" data-hex-term="2">6/16</span>
      </div>
      <div class="hex-place" role="group" aria-label="小数第2位">
        <button type="button" data-hex-step="1" data-hex-index="3" aria-label="小数第2位を1増やす" hidden>＋</button>
        <strong class="hex-digit" data-hex-digit="3">C</strong>
        <button type="button" data-hex-step="-1" data-hex-index="3" aria-label="小数第2位を1減らす" hidden>−</button>
        <span class="hex-weight">× 1/256</span>
        <span class="hex-term" data-hex-term="3">12/256</span>
      </div>
      </div>
    </div>
  </div>
  <div class="hex-result" role="status" aria-live="polite" aria-atomic="true">
    <p>16進数：<strong data-hex-value>2B.6C</strong></p>
    <p>通分：<span data-hex-common>11116/256</span></p>
    <p>約分後：<strong data-hex-reduced>2779/64</strong></p>
    <p>10進小数：<span data-hex-decimal>43.421875</span></p>
    <p class="hex-change" data-hex-change>初期値。各桁の値を足した結果です。</p>
  </div>
  <button type="button" data-hex-reset hidden>初期値に戻す</button>
  <noscript><p>JavaScriptが無効なため、初期値の計算結果を表示しています。</p></noscript>
</div>
<script defer src="{{ '/assets/js/fe-hex-fraction-visualizer.js' | relative_url }}"></script>


## 科目Aでどう出る？

科目Aでは、16進小数は **基数変換の計算問題** として出ることがあります。

特に、次のような問題では、分母を16の累乗にそろえると考えやすいです。

**問題：** $\frac{1}{32}$ を16進小数で表す。

この場合、小数第2位の重みが $\frac{1}{256}$ なので、分母を256にそろえます。

$$
\frac1{32}=\frac8{256}
$$

小数第2位は $\frac{1}{256}$ の場所です。そこに 8 個分あるので、

$$
0.08_{16}
$$

になります。

試験中は、次の順で見ると迷いにくいです。

```text
1. 16進小数の桁の重みを見る
2. 分母を 16, 256, 4096 などにそろえる
3. その桁に入る数字を決める
```

選択肢を切るときは、$0.01_{16}$ が $\frac{1}{256}$ であることを使うと速いです。

### 確認問題：16進小数を分数に直す

$(1\mathrm{D}.\mathrm{A}4)_{16}$ を10進数の分数で表すとどれになりますか。

- ア：$\frac{239}{8}$
- イ：$\frac{3749}{128}$
- ウ：$\frac{1897}{64}$

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

整数部は $16+13=29$ です。

$$
\begin{aligned}
29+\frac{10}{16}+\frac{4}{256}
&=29+\frac{164}{256}\\
&=29+\frac{41}{64}\\
&=\frac{1897}{64}
\end{aligned}
$$

- ア：小数第2位も16分の1として計算した値です。
- イ：小数第1位と第2位の重みを逆にした値です。

</details>

## どんな場面で使う？


プログラムや疑似言語を読むときに、次の感覚は役立ちます。

- 16進数は、2進数を4ビットずつまとめた表し方
- 小数でも、右に進むほど重みが小さくなる
- 基数が変わると、同じ見た目の小数でも値が変わる

特に、ビット列やメモリ上の値を読む問題では、16進数が出てくることがあります。

そのときは、10進数の感覚だけで読まずに、**何進数として読んでいるか** を先に確認します。

## よくある誤解・混同

一番多い誤解は、**16進小数の 0.01 を、10進数の0.01と同じように見てしまうこと**です。

| 誤解しやすい見方 | 正しい見方 |
|---|---|
| $0.01_{16}=\frac{1}{100}$ | $0.01_{16}=\frac{1}{256}$ |
| $\frac{1}{10^2}$ と思う | $\frac{1}{16^2}$ |
| $\frac{1}{32}=0.05_{16}$ | $\frac{1}{32}=0.08_{16}$ |

最後の行は、分母を256にそろえると判断できます。

$$
\frac{1}{32}=\frac{8}{256}=0.08_{16}
$$

10進小数では、右に1桁進むと10分の1になります。

一方、16進小数では、右に1桁進むと16分の1になります。

$$
\begin{aligned}0.01_{10}&=\frac1{100}\\0.01_{16}&=\frac1{256}\end{aligned}
$$

この違いを押さえるだけで、選択肢をかなり切りやすくなります。

また、2進数から16進数に直す方法でも確認できます。

$$
\frac1{32}=0.00001_2
$$

2進数は4ビットずつ区切ると16進数に直せます。

$$
0.0000\,1000_2=0.08_{16}
$$

分数で考えても、2進数で考えても、同じ値になります。

## まとめ（試験直前用）

- 16進小数は、右に1桁進むごとに **16分の1ずつ小さくなる**
- 小数第1位：$0.1_{16} = \frac{1}{16}$
- 小数第2位：$0.01_{16} = \frac{1}{256}$
- 分数を16進小数に直すときは、分母を 16、256、4096 にそろえる
- 16進小数を分数に直すときは、桁の重みを掛けて足し、通分・約分する
- $\frac{1}{32} = \frac{8}{256}$ なので、16進小数では $0.08_{16}$
- ひっかけは、$0.01_{16}$ を10進数の0.01と同じに見てしまうこと

{% include fe_article_footer.html %}
