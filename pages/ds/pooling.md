---
layout: page
title: プーリング（Pooling）とは？CNNで重要な特徴抽出の圧縮処理【DS検定】
description: "プーリング（Pooling）とは、CNNで特徴マップのサイズを小さくしながら重要な特徴を残す処理です。Max PoolingとAverage Poolingの違い、畳み込みとの役割分担、計算量削減や位置ずれへの強さをDS検定向けに整理します。"
permalink: /ds/pooling/
categories: [data-science]
tags: [ds, modeling]
ds_area: datascience
ds_section: modeling
prev: /ds/ml-tasks/
next: /ds/random-forest/
last_modified_at: 2026-12-03
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

プーリング（Pooling）とは、**CNNで特徴マップを小さくしながら重要な特徴を残す処理**です。

DS検定では、次の違いを押さえると選択肢を切りやすくなります。

| 処理 | 主な役割 |
|---|---|
| 畳み込み | 特徴を抽出する |
| プーリング | 特徴マップを圧縮する |

## 直感的な説明

猫の画像を認識するとき、すべてのピクセルをそのまま覚える必要はありません。

重要なのは、例えば次のような特徴です。

- 耳の形
- 目の位置
- 体の輪郭

CNNでも、細かい情報をすべて残すのではなく、**重要な特徴を残しながら情報量を減らす**処理を行います。これがプーリングです。

## 定義・仕組み

プーリングは、特徴マップの小さな領域を1つの代表値にまとめます。

### Max Pooling

領域の**最大値**を残します。

例えば、2、3、5、1の4つの値から最大値の5を代表値として使います。

<figure style="margin:1rem 0;">
  <svg viewBox="0 0 300 116" role="img" aria-labelledby="pool-max-title" style="display:block;width:100%;height:auto;max-width:360px;margin:auto;">
    <title id="pool-max-title">入力2、3、5、1の最大値は5</title>
    <g font-family="sans-serif" text-anchor="middle">
      <text x="58" y="14" font-size="13" fill="currentColor">入力（2×2）</text>
      <rect x="15" y="23" width="40" height="40" rx="4" fill="#f1f5f9" stroke="#8797a6" stroke-width="1"/>
      <text x="35" y="49" font-size="20" fill="#173b55">2</text>
      <rect x="59" y="23" width="40" height="40" rx="4" fill="#f1f5f9" stroke="#8797a6" stroke-width="1"/>
      <text x="79" y="49" font-size="20" fill="#173b55">3</text>
      <rect x="15" y="67" width="40" height="40" rx="4" fill="#dcebf7" stroke="#23658c" stroke-width="2.5"/>
      <text x="35" y="93" font-size="20" fill="#173b55">5</text>
      <rect x="59" y="67" width="40" height="40" rx="4" fill="#f1f5f9" stroke="#8797a6" stroke-width="1"/>
      <text x="79" y="93" font-size="20" fill="#173b55">1</text>
      <path d="M111 65 H174 M165 57 L174 65 L165 73" fill="none" stroke="#64748b" stroke-width="2"/>
      <text x="143" y="46" font-size="12" fill="currentColor">最大</text>
      <text x="237" y="25" font-size="13" fill="currentColor">出力（1×1）</text>
      <rect x="197" y="35" width="80" height="60" rx="6" fill="#14598b"/>
      <text x="237" y="73" font-size="23" font-weight="700" fill="#fff">5</text>
    </g>
  </svg>
  <figcaption style="text-align:center;font-size:.9rem;">最大値5を選ぶ</figcaption>
</figure>

**強く反応した特徴を残す**イメージです。

### Average Pooling

領域の**平均値**を使います。

同じ4つの値を使うと、次のようになります。

<figure style="margin:1rem 0;">
  <svg viewBox="0 0 300 116" role="img" aria-labelledby="pool-avg-title" style="display:block;width:100%;height:auto;max-width:360px;margin:auto;">
    <title id="pool-avg-title">入力2、3、5、1の平均値は2.75</title>
    <g font-family="sans-serif" text-anchor="middle">
      <text x="58" y="14" font-size="13" fill="currentColor">入力（2×2）</text>
      <rect x="15" y="23" width="40" height="40" rx="4" fill="#dcebf7" stroke="#23658c" stroke-width="1"/>
      <text x="35" y="49" font-size="20" fill="#173b55">2</text>
      <rect x="59" y="23" width="40" height="40" rx="4" fill="#dcebf7" stroke="#23658c" stroke-width="1"/>
      <text x="79" y="49" font-size="20" fill="#173b55">3</text>
      <rect x="15" y="67" width="40" height="40" rx="4" fill="#dcebf7" stroke="#23658c" stroke-width="1"/>
      <text x="35" y="93" font-size="20" fill="#173b55">5</text>
      <rect x="59" y="67" width="40" height="40" rx="4" fill="#dcebf7" stroke="#23658c" stroke-width="1"/>
      <text x="79" y="93" font-size="20" fill="#173b55">1</text>
      <path d="M111 65 H174 M165 57 L174 65 L165 73" fill="none" stroke="#64748b" stroke-width="2"/>
      <text x="143" y="46" font-size="12" fill="currentColor">平均</text>
      <text x="237" y="25" font-size="13" fill="currentColor">出力（1×1）</text>
      <rect x="197" y="35" width="80" height="60" rx="6" fill="#14598b"/>
      <text x="237" y="73" font-size="23" font-weight="700" fill="#fff">2.75</text>
    </g>
  </svg>
  <figcaption style="text-align:center;font-size:.9rem;">4つすべての値から平均を求める</figcaption>
</figure>

$$
\frac{2+3+5+1}{4}=2.75
$$

となります。

### CNNでの位置づけ

CNNでは、典型的には次のように処理が続きます。

1. 畳み込みで特徴を抽出する
2. プーリングで特徴マップを小さくする
3. 必要に応じてこの処理を繰り返す

## どんな場面で使う？

プーリングには主に次の役割があります。

### 計算量を減らす

特徴マップを小さくすることで、後段の計算量を抑えます。

### 小さな位置ずれの影響を抑える

近い領域をまとめることで、特徴の位置が少しずれても影響を受けにくくなります。

### 重要な特徴を残す

Max Poolingでは、領域内の強い反応を代表値として残せます。

## よくある誤解・混同

### ❌ プーリング = 畳み込み

違います。

- **畳み込み**：特徴抽出
- **プーリング**：情報圧縮

### ❌ プーリングは必ず平均を取る

違います。代表的なのは次の2つです。

| 方法 | 代表値 |
|---|---|
| Max Pooling | 最大値 |
| Average Pooling | 平均値 |

### ❌ プーリングで新しい特徴を学習する

基本的なMax PoolingやAverage Poolingでは、畳み込みのように学習する重みを持ちません。

## まとめ（試験直前用）

- プーリング = **特徴マップの圧縮**
- Max Pooling = 最大値を残す
- Average Pooling = 平均値を使う
- 畳み込み = 特徴抽出
- プーリング = 計算量削減・位置ずれへの頑健性・情報圧縮

DS検定では、**「特徴を抽出するのか、圧縮するのか」**で畳み込みと切り分けます。

{% include ds_article_footer.html %}
