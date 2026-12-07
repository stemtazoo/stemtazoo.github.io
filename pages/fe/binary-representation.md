---
layout: page
title: 2進数の表現とは？2の補数と2進小数を整理【基本情報技術者試験】
description: "基本情報技術者試験で問われやすい2進数の表現について、2の補数による負数表現と、2進小数の読み方を整理します。ビット反転して1を足す方法、小数点以下の重み、分数を2進小数へ直す考え方を確認します。"
permalink: /fe/binary-representation/
tags: [fe, fe-technology, basic-theory, binary, computer-system]
fe_section: テクノロジ系
fe_subsection: 基礎理論
fe_order: 15
date: 2026-07-06
last_modified_at: 2026-12-07
---

## まず結論

2進数の問題では、最初に何を問われているかを分けます。

```text
負数の表現 → 2の補数
小数の表現 → 2進小数
```

2の補数で表された負数の絶対値は、**指定されたビット幅で全ビットを反転して1を足し、その結果を符号なし整数として読む**ことで求めます。ビット幅を超えた桁上がりは捨てます。

2進小数は、小数点以下を $\frac12,\frac14,\frac18,\frac1{16},\ldots$ と読みます。

「2進数で有限小数なら、10進数でも有限になるのか？」のような基数間の有限・循環の判断は、[有限小数になる条件とは？](/fe/finite-fraction-radix/)で整理しています。

## 直感的な説明

2進数は0と1だけで数を表します。

ただし、同じビット列でも、

- 符号なし整数
- 2の補数
- 2進小数

のどれとして読むかで意味が変わります。

FE試験では、まず「どのルールで読むのか」を確認します。

## 定義・仕組み

### 2の補数

2の補数は、負数を2進数で表す代表的な方法です。

絶対値を求める手順は次のとおりです。

```text
1. すべてのビットを反転する
2. 1を足す（指定されたビット幅を超える桁上がりは捨てる）
3. 結果を符号なし整数として読む
```

例えば、`11100100` を8ビットの2の補数として読む場合です。

```text
11100100
↓ 反転
00011011
↓ 1を足す
00011100
```

したがって、絶対値は `00011100`（10進数の28）です。

ただし、8ビットの2の補数で表せる範囲は −128〜127 です。最小値 −128 のビット列 `10000000` は、反転して1を足しても `10000000` のままです。符号なし整数として読むと128ですが、8ビットの符号付き整数として正の128を表すことはできません。

負数の変換手順や表現範囲を詳しく学びたい場合は、[2の補数とは？負数と絶対値の求め方](/fe/twos-complement/)で確認できます。操作教材では、通常の負数と最小値、0の違いを試せます。

### 2進小数

2進小数では、小数点以下の桁に2の負の累乗を使います。

```text
0.1     = 1/2
0.01    = 1/4
0.001   = 1/8
0.0001  = 1/16
0.00001 = 1/32
```

例えば $\frac7{32}$ は、

$$
\begin{aligned}\frac7{32}&=\frac4{32}+\frac2{32}+\frac1{32}\\&=\frac18+\frac1{16}+\frac1{32}\end{aligned}
$$

なので、2進小数では `0.00111` です。

### 2進小数の桁を目で確認する

2進小数は、**小数点から右へ進むほど各桁の値が半分になる**と考えます。

<figure class="fe-binary-fraction-diagram" style="margin:1.2rem auto;max-width:480px;">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 190" role="img" aria-labelledby="fe-binary-fraction-title fe-binary-fraction-desc" style="display:block;width:100%;height:auto;">
    <title id="fe-binary-fraction-title">2進小数 0.00111 の各桁の重み</title>
    <desc id="fe-binary-fraction-desc">小数第1位と第2位は0なので2分の1と4分の1は足さない。第3位から第5位は1なので8分の1、16分の1、32分の1を足す。</desc>
    <rect x="1" y="1" width="318" height="188" rx="10" fill="#f7f9fb" stroke="#b8c5ce"/>
    <g font-family="sans-serif" text-anchor="middle">
      <text x="18" y="65" font-size="21" font-weight="bold" fill="#223744">0.</text>
      <text x="64" y="22" font-size="12" fill="#223744">第1位</text>
      <rect x="41" y="34" width="46" height="45" rx="5" fill="#e5e7eb" stroke="#475569"/>
      <text x="64" y="64" font-size="23" font-weight="bold" fill="#475569">0</text>
      <path d="M64 84v16" stroke="#475569" stroke-width="1.5"/>
      <text x="64" y="117" font-size="17" fill="#475569">1</text>
      <path d="M52 123h24" stroke="#475569" stroke-width="1.4"/>
      <text x="64" y="142" font-size="17" fill="#475569">2</text>
      <text x="64" y="165" font-size="11" font-weight="bold" fill="#475569">足さない</text>
      <text x="118" y="22" font-size="12" fill="#223744">第2位</text>
      <rect x="95" y="34" width="46" height="45" rx="5" fill="#e5e7eb" stroke="#475569"/>
      <text x="118" y="64" font-size="23" font-weight="bold" fill="#475569">0</text>
      <path d="M118 84v16" stroke="#475569" stroke-width="1.5"/>
      <text x="118" y="117" font-size="17" fill="#475569">1</text>
      <path d="M106 123h24" stroke="#475569" stroke-width="1.4"/>
      <text x="118" y="142" font-size="17" fill="#475569">4</text>
      <text x="118" y="165" font-size="11" font-weight="bold" fill="#475569">足さない</text>
      <text x="172" y="22" font-size="12" fill="#223744">第3位</text>
      <rect x="149" y="34" width="46" height="45" rx="5" fill="#dceee4" stroke="#166534"/>
      <text x="172" y="64" font-size="23" font-weight="bold" fill="#166534">1</text>
      <path d="M172 84v16" stroke="#166534" stroke-width="1.5"/>
      <text x="172" y="117" font-size="17" fill="#166534">1</text>
      <path d="M160 123h24" stroke="#166534" stroke-width="1.4"/>
      <text x="172" y="142" font-size="17" fill="#166534">8</text>
      <text x="172" y="165" font-size="11" font-weight="bold" fill="#166534">足す</text>
      <text x="226" y="22" font-size="12" fill="#223744">第4位</text>
      <rect x="203" y="34" width="46" height="45" rx="5" fill="#dceee4" stroke="#166534"/>
      <text x="226" y="64" font-size="23" font-weight="bold" fill="#166534">1</text>
      <path d="M226 84v16" stroke="#166534" stroke-width="1.5"/>
      <text x="226" y="117" font-size="17" fill="#166534">1</text>
      <path d="M214 123h24" stroke="#166534" stroke-width="1.4"/>
      <text x="226" y="142" font-size="17" fill="#166534">16</text>
      <text x="226" y="165" font-size="11" font-weight="bold" fill="#166534">足す</text>
      <text x="280" y="22" font-size="12" fill="#223744">第5位</text>
      <rect x="257" y="34" width="46" height="45" rx="5" fill="#dceee4" stroke="#166534"/>
      <text x="280" y="64" font-size="23" font-weight="bold" fill="#166534">1</text>
      <path d="M280 84v16" stroke="#166534" stroke-width="1.5"/>
      <text x="280" y="117" font-size="17" fill="#166534">1</text>
      <path d="M268 123h24" stroke="#166534" stroke-width="1.4"/>
      <text x="280" y="142" font-size="17" fill="#166534">32</text>
      <text x="280" y="165" font-size="11" font-weight="bold" fill="#166534">足す</text>
    </g>
  </svg>
  <figcaption>2進小数の第1・第2位は0、第3〜第5位は1。1の桁の重みだけを足します。</figcaption>
</figure>

小数第1位と第2位は0なので足さず、第3〜第5位の重みを足します。

$$
\frac18+\frac1{16}+\frac1{32}=\frac7{32}
$$

したがって、2進小数の値は次のようになります。

$$
0.00111_2=\frac7{32}
$$

### 2の累乗で割るときの別解

分母が $2^n$ なら、整数を2進数へ変換し、**小数点を左へn桁動かす**方法も使えます。

```text
7₁₀ = 111₂
32 = 2⁵

111.₂
↓ 小数点を左へ5桁
0.00111₂
```

これは「値を2⁵で割る」操作を、2進数の桁の位置で表したものです。

**注意：** ここで動かしているのは小数点です。整数のビット列を論理右シフトすると、通常は小数部分が捨てられるため、同じ結果にはなりません。整数のシフトについては[シフト演算とは？](/fe/shift-operation/)で確認できます。

## 科目Aでどう出る？

科目Aでは、問題文で指定された表現方法を確認してから計算します。

- **2の補数で表された負数を読む：** 固定ビット幅で反転＋1し、結果を符号なし整数として読んで絶対値を求めます。
- **2進小数を変換する：** 小数点以下を $\frac12,\frac14,\frac18,\ldots$ の位として読み、1の桁の重みを足します。

同じビット列でも、符号なし整数か2の補数かで値が変わります。また、2進小数は各桁の重みを足すか、分数を2の累乗へ分解して判断します。

## どんな場面で使う？

2の補数は、コンピュータ内部で負数を表すときに使われます。

2進小数は、小数を2進数で表すときの基本です。浮動小数点数を学ぶ前提にもなります。

## よくある誤解・混同

### 反転だけで終わる

2の補数では、反転したあとに1を足します。

### 先頭が1なら必ず負数

「2の補数で表されている」と指定された場合に限ります。符号なし整数なら、先頭が1でも負数ではありません。

### 2進小数を10進小数の感覚で読む

`0.001(2)` は1000分の1ではなく、8分の1です。

### 確認問題：2進小数を選ぶ

10進数の $\frac5{16}$ を2進小数で表すと、どれでしょうか。

- ア. `0.00101₂`
- イ. `0.0101₂`
- ウ. `0.101₂`
- エ. `0.011₂`

<details markdown="1">
<summary>▶ 答えと考え方を見る</summary>

**正解：イ（0.0101₂）**

$$
\begin{aligned}\frac5{16}&=\frac4{16}+\frac1{16}\\&=\frac14+\frac1{16}\end{aligned}
$$

```text
小数第1位 1/2  → 0
小数第2位 1/4  → 1
小数第3位 1/8  → 0
小数第4位 1/16 → 1
```

したがって `0.0101₂` です。

別解として `5₁₀ = 101₂`、`16 = 2⁴` なので、`101.₂` の小数点を左へ4桁動かしても同じ答えになります。

誤答の `0.00101₂` は $\frac5{32}$、`0.101₂` は $\frac58$ です。**小数点の移動量が1桁ずれるだけで値が2倍または半分になる**点を確認しましょう。

</details>

## まとめ（試験直前用）

- 2の補数は負数を表す方法
- 負数の絶対値は固定ビット幅で「反転して1を足す」結果を符号なしとして読む。最小値の絶対値は同じ幅の符号付き整数では表せない
- 2進小数は小数点以下を $\frac12,\frac14,\frac18,\ldots$ と読む
- 問題文で表現方法を先に確認する
- 分数は2の累乗へ分解すると考えやすい

{% include fe_article_footer.html %}
