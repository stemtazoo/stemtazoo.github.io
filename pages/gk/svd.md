---
layout: page
title: SVD（特異値分解）とは？PCA・固有値分解との違い【G検定】
description: "SVD（特異値分解）は、長方形を含む行列をU・Σ・Vᵀの3つに分解し、特異値の大きい成分から重要な構造を取り出す手法です。打切りSVDによる次元削減、中心化したデータでのPCAとの関係、正方行列を扱う固有値分解との違いをG検定向けに整理します。"
permalink: /gk/svd/
tags: [gk, linear_algebra, machine_learning]
gk_section: 機械学習の概要/代表的な手法/教師なし学習/次元削減
gk_order: 2
last_modified_at: 2026-12-20
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/svd.png
  width: 1200
  height: 630
  alt: "長方形行列Aを行側の特徴U、特異値Σ、列側の特徴Vᵀに分解し、大きい特異値で主要な構造を残す模式図。"
---

## まず結論

SVD（Singular Value Decomposition：特異値分解）とは、**行列を3つの行列に分解し、特異値の大きい成分から重要な構造を取り出す手法**です。

```text
A = U Σ Vᵀ
```

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/svd.png" width="1200" height="630" alt="長方形行列Aを行側の特徴U、特異値Σ、列側の特徴Vᵀに分解し、大きい特異値で主要な構造を残す模式図。" style="display:block;width:100%;max-width:100%;height:auto;" loading="lazy">
</figure>

G検定では、次の3点を押さえます。

<table class="study-comparison study-comparison--stack" role="table" aria-label="SVDの3つの判断ポイント">
  <thead role="rowgroup">
    <tr role="row">
      <th role="columnheader" scope="col" id="gk-svd-points-c0">判断対象</th>
      <th role="columnheader" scope="col" id="gk-svd-points-c1">SVDのポイント</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-svd-points-r0" headers="gk-svd-points-c0">分解するもの</th>
      <td role="cell" headers="gk-svd-points-r0 gk-svd-points-c1"><span class="study-comparison__label" aria-hidden="true">SVDのポイント</span>正方行列に限らず、長方形の行列も扱える</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-svd-points-r1" headers="gk-svd-points-c0">成分の重要度</th>
      <td role="cell" headers="gk-svd-points-r1 gk-svd-points-c1"><span class="study-comparison__label" aria-hidden="true">SVDのポイント</span>Σの対角成分である特異値で表す</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-svd-points-r2" headers="gk-svd-points-c0">主な用途</th>
      <td role="cell" headers="gk-svd-points-r2 gk-svd-points-c1"><span class="study-comparison__label" aria-hidden="true">SVDのポイント</span>次元削減、低ランク近似、ノイズ除去、推薦、潜在意味解析</td>
    </tr>
  </tbody>
</table>

**「行列をU・Σ・Vᵀに分解する」「特異値の大きい成分を残す」ならSVD**と判断します。

📌 **Instagramでも5枚のカルーセルで復習できます。**  
[SVD（特異値分解）｜G検定対策カルーセルを見る](https://www.instagram.com/p/DcA-7g7mbkL/)

---

## 直感的な説明

ユーザーと商品の評価を並べた、大きな表を考えます。

表の数値は多くても、背後にある傾向は、

- アクション映画を好む傾向
- 家族向け作品を好む傾向
- 人気商品を高く評価する傾向

のような少数のパターンで説明できるかもしれません。

SVDは、大きな表を**少数の重要なパターンへ分ける**方法です。重要度の低い成分を省けば、元の情報をなるべく残しながら、行列を小さく近似できます。

この考え方が、次元削減や画像圧縮、推薦システムにつながります。

## 定義・仕組み

SVDでは、元の行列Aを次の3つに分解します。

| 行列 | 役割のイメージ |
|---|---|
| U | 行側の特徴を表す左特異ベクトル |
| Σ | 各成分の重要度を表す特異値 |
| Vᵀ | 列側の特徴を表す右特異ベクトル |

特異値は0以上の値で、通常は大きい順に並べます。大きい特異値ほど、元の行列の主要な構造を多く表します。

### 打切りSVDと低ランク近似

すべての特異値を使わず、大きいものだけを残す方法を**打切りSVD（Truncated SVD）**と呼びます。

| 残す成分 | 結果 |
|---|---|
| 大きい特異値 | 主要なパターンを残しやすい |
| 小さい特異値を省く | ノイズや細かな変動を減らしやすい |

少数の成分で元の行列を近似することを、低ランク近似といいます。

### PCAとの関係

PCAは、データの分散が大きい方向を主成分として見つける次元削減手法です。中心化したデータ行列にSVDを適用すると、右特異ベクトルから主成分方向を求められます。

PCAとSVDは関係が深いですが、同じものではありません。**PCAは統計的な次元削減手法、SVDは一般的な行列分解で、SVD自体も打切りによって次元削減に利用できます。**

## いつ使う？（得意・不得意）

SVDは、行列に隠れた少数の主要パターンを取り出したいときに使います。

- 画像圧縮・ノイズ除去
- 推薦システムの行列分解
- 文書と単語の関係を扱う潜在意味解析（LSA）
- 次元削減
- PCAの計算

一方、SVDは線形な行列分解です。複雑な非線形構造の可視化が目的なら、t-SNEやUMAPなど別の手法を検討します。

## G検定ひっかけポイント

- ❌「SVDとPCAは完全に同じ」→ PCAは次元削減手法、SVDは行列分解
- ❌「SVDは正方行列だけ」→ 長方形にも適用できる
- ❌「SVDはPCAの計算専用」→ 低ランク近似など広い用途がある
- ⭕「U・Σ・Vᵀ」→ SVD
- ⭕「特異値の大きい成分を残す」→ 打切りSVD
- ⭕「分散最大化・主成分」→ PCA

## まとめ（試験直前用）

- SVD＝**U・Σ・Vᵀへの行列分解**
- 特異値＝成分の重要度
- 長方形行列にも使える
- 打切りSVDは低ランク近似・次元削減に使える
- PCAの計算にSVDを使えるが、**PCAとSVDは同義ではない**

{% include gk_article_footer.html %}
