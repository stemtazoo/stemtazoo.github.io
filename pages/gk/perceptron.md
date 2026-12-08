---
layout: page
title: 単純パーセプトロンとは？線形分離とXORの限界【G検定対策】
description: "単純パーセプトロンを、入力の重み付き和をしきい値で2値判定するニューラルネットワークの基本モデルとして整理します。線形分離可能なAND・ORと、線形分離できないXORの違い、ローゼンブラットとの歴史的関係をG検定向けに確認します。"
permalink: /gk/perceptron/
tags: [gk, neural_network, perceptron]
gk_section: ディープラーニングの概要/ニューラルネットワークとディープラーニング
gk_order: 1
last_modified_at: 2026-12-09
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/perceptron.png"
  width: 1200
  height: 630
  alt: "ANDは直線で出力0と1を分離できるが、XORは1本の直線では分離できないことを示す比較図"
---

## まず結論

**単純パーセプトロン（Perceptron）**は、入力の重み付き和をしきい値で判定する、ニューラルネットワークの基本モデルです。

G検定では、次の対応を最優先で押さえます。

- **線形分離できる** → 単純パーセプトロンで扱える
- **線形分離できないXOR** → 単純パーセプトロンでは扱えない
- **中間層＋非線形活性化** → 多層パーセプトロンでXORを表現できる

<figure class="gk-eyecatch" style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/perceptron-mobile.png" width="1122" height="1402">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/perceptron.png" width="1200" height="630" alt="ANDは直線で出力0と1を分離できるが、XORは1本の直線では分離できないことを示す比較図" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
  <figcaption style="margin-top:8px;font-size:0.88em;line-height:1.5;color:#526171;">線形分離できるかどうかが、単純パーセプトロンで扱える問題を見分けるポイントです。</figcaption>
</figure>

## 直感的な説明

単純パーセプトロンは、複数の入力を見て、

> 「重み付き合計が基準を超えたか？」

で0か1を決める判定器です。

```text
入力
 ↓
重みを掛けて足す
 ↓
しきい値と比較
 ↓
0 または 1
```

この仕組みで作れる境界は基本的に**直線や平面**です。

## 定義・仕組み

単純パーセプトロンでは、入力 `x` に重み `w` を掛けて足し、バイアスを加えた値をしきい値で判定します。

細かな式よりも、G検定では次を理解しておけば十分です。

- 入力ごとに重みを持つ
- 重み付き和を計算する
- しきい値を超えるかで2値を出す
- 学習では誤分類に応じて重みを修正する

歴史的には、フランク・ローゼンブラットが1950年代にパーセプトロンを提案したことで知られています。

### 人間の神経回路と人工ニューロン

**人間の神経回路**は、多数のニューロン（神経細胞）がシナプスでつながり、情報をやり取りする仕組みです。典型的なニューロンは、樹状突起などでほかの細胞から信号を受け取り、入力の影響をまとめます。発火すると電気信号が軸索を伝わり、シナプスを介して次の細胞に影響を与えます。信号には、受け手を発火しやすくするものと、しにくくするものがあります。

単純パーセプトロンでは、いくつかの入力の影響を**重み付き和**で表し、しきい値を境に出力を決めます。入力をまとめて出力する発想が神経細胞と共通しています。実際の神経細胞では信号が届く順序や間隔も影響するため、パーセプトロンは働きの一部を取り出した数理モデルとして考えます。

### AND・ORとXOR

| 問題 | 線形分離 | 単純パーセプトロン |
|---|---|---|
| AND | できる | 扱える |
| OR | できる | 扱える |
| XOR | できない | 扱えない |

XORの詳しい理由は[XOR問題](/gk/xor-problem/)で確認できます。

## いつ使う？（得意・不得意）

### 得意

- 線形分離可能な2値分類
- ニューラルネットワークの基本原理の理解

### 不得意・注意点

- XORのような線形分離不可能な問題
- 複雑な非線形境界が必要な問題

単純パーセプトロンの限界を越える流れとして、[多層パーセプトロン](/gk/mlp/)が重要です。

## G検定ひっかけポイント

- ❌「単純パーセプトロンはXORを解ける」
  - XORは線形分離できません。
- ❌「学習率を変えればXORを解ける」
  - 問題は学習率ではなくモデルの表現力です。
- ❌「単純パーセプトロンには中間層がある」
  - 単純パーセプトロンには中間層はありません。
- ⭕「1950年代・ローゼンブラット」
  - パーセプトロンの歴史的キーワードです。

**判断基準**

- 1本の境界で分けられる → 単純パーセプトロン
- XOR・線形分離不可能 → 単純パーセプトロンでは不可
- 中間層・非線形活性化 → 多層パーセプトロン

## まとめ（試験直前用）

- 単純パーセプトロン＝重み付き和＋しきい値
- 線形分離可能な問題を扱う
- XORは線形分離できないので扱えない
- ローゼンブラットが1950年代に提案
- XORの限界から多層化へつながる

## 参考資料（原論文）

- [The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain｜APA](https://doi.org/10.1037/h0042519)
  - Rosenblatt（1958）によるパーセプトロンの原論文です。入力の重み付き和に基づいて分類する初期の学習モデルを示しています。
- [Perceptrons: An Introduction to Computational Geometry｜MIT Press](https://mitpress.mit.edu/9780262130431/perceptrons/)
  - Minsky・Papert（1969）。単層パーセプトロンの表現能力と限界を体系的に扱った一次資料です。

### 神経回路の背景資料

- [Neuroscience, 2nd edition — Nerve Cells｜NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK11103/)
  - 神経細胞の構造と、シナプスを通じた情報伝達の基本を確認できます。

{% include gk_article_footer.html %}
