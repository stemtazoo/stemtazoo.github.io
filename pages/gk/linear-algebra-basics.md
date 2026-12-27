---
layout: page
title: 線形代数の基礎｜ベクトル・行列・固有値をG検定向けに整理
description: "G検定で使う線形代数を、ベクトルによる特徴量の表現、行列による線形変換、内積による射影や向きの比較から学びます。行列を掛けても自分の定数倍になる固有ベクトルと、その倍率である固有値を区別し、次元削減に使うPCAや行列を分解するSVDとの関係も確認します。"
permalink: /gk/linear-algebra-basics/
tags: [gk, linear_algebra]
gk_section: AIに必要な数理・統計知識
gk_order: 7
last_modified_at: 2026-12-27
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/linear-algebra-basics.png
  width: 1200
  height: 630
  alt: "固有ベクトルvが行列Aによる変換で方向を保ち、固有値2によって長さが2倍になる例（Av = 2v）"
---

## まず結論

G検定の線形代数は、細かな手計算より**役割**を押さえます。

- ベクトル → 数値の並び・方向
- 行列 → データ表現・線形変換
- 内積 → 向きの近さ・射影
- 固有ベクトル → 行列を掛けると自分の定数倍になる、零ベクトル以外のベクトル
- 固有値 → その定数倍の倍率（符号を含む）
- SVD → 行列を U・Σ・Vᵀ に分解

<figure style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/linear-algebra-basics-mobile.png" width="1122" height="1402">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/linear-algebra-basics.png" width="1200" height="630" alt="行列Aによる変換で固有ベクトルvの方向は変わらず、固有値2により長さが2倍になる例（Av = 2v）" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
  <figcaption style="margin-top:8px;font-size:0.88em;line-height:1.5;color:#606b78;">図は固有値が正の例です。<code>Av = 2v</code> の場合、向きは同じで長さが2倍になります。</figcaption>
</figure>

## 直感的な説明

行列を「空間を変形する装置」と考えます。

多くのベクトルは、行列を掛けると向きも長さも変わります。

あるベクトルを行列で変換した結果が、元のベクトルを1つの数で掛けたものになる場合があります。その零ベクトル以外のベクトルが**固有ベクトル**で、掛けた数が**固有値**です。

## 定義・仕組み

### ベクトル

複数の数値をまとめたものです。

機械学習では、

- 特徴量
- Embedding
- 勾配

などをベクトルとして扱います。

### 行列

複数のベクトルをまとめたり、線形変換を表したりします。

ニューラルネットワークの全結合層も、重み行列による線形変換を含みます。

### 内積

2つのベクトルの対応する成分を掛けて足した量です。

方向が近いかを見る尺度や、Attentionの類似度計算などにも関係します。

### 固有値・固有ベクトル

正方行列 $A$ による変換が、零ベクトル以外のベクトル $\boldsymbol{v}$ を定数倍する場合を考えます。

$$
A\boldsymbol{v}=\lambda\boldsymbol{v}
$$

この式を満たすとき、

- $A$：正方行列（線形変換）
- $\boldsymbol{v}$：固有ベクトル
- $\lambda$：固有値（倍率）

です。実数の固有値 $\lambda$ が正なら同じ向き、負なら逆向きになり、固有ベクトルの長さは $\lvert\lambda\rvert$ 倍になります。$\lambda=0$ なら変換結果は零ベクトルです。たとえば $A\boldsymbol{v}=-2\boldsymbol{v}$ なら逆向きで長さは2倍です。

### PCAとの関係

PCAでは、共分散行列の固有ベクトルから主成分方向を求める方法があります。

大きな固有値に対応する方向ほど、データの分散が大きい方向です。

### SVDとの関係

[SVD](/gk/svd/)は正方行列に限らず長方形行列にも使える一般的な行列分解です。

中心化したデータ行列へSVDを使ってPCAを計算することもできます。

## いつ使う？（得意・不得意）

線形代数は、

- PCA
- SVD
- ニューラルネットワーク
- Embedding
- Attention

など広い分野の土台です。

### 次に読むなら

このページは**線形代数の入口**です。全部を一度に深掘りするより、次の順で進むと役割をつなげやすくなります。

1. **固有値・固有ベクトルが「分散の大きい方向」とどうつながるか知りたい**  
   → [PCA（主成分分析）](/gk/pca/)

2. **行列を分解して重要な成分を取り出す考え方を知りたい**  
   → [SVD（特異値分解）](/gk/svd/)

PCAでは「分散最大化」、SVDでは「U・Σ・Vᵀへの行列分解」と、**次の記事で何を判断できるようになるか**を意識して読み進めます。

## G検定ひっかけポイント

### 固有値＝ベクトル？

❌ 方向を持つ量  
⭕ **スカラー**

### 固有ベクトル

❌ 変換後も値が完全に同じ  
⭕ **変換結果は** $\lambda\boldsymbol{v}$。実数の $\lambda$ の符号で向きが決まり、$\lambda=0$ なら零ベクトルになります。

### SVD

❌ 正方行列だけ  
⭕ **長方形行列にも使える**

### PCA

❌ 元の特徴量をそのまま選ぶ  
⭕ **分散が大きい新しい軸へ変換**

## まとめ（試験直前用）

- ベクトル＝数値の並び
- 行列＝線形変換
- 内積＝向き・類似度に関係
- 固有ベクトル＝ $A\boldsymbol{v}=\lambda\boldsymbol{v}$ を満たす零ベクトル以外の $\boldsymbol{v}$
- 固有値＝ $\lambda$。実数なら符号で向きが決まり、0なら変換結果は零ベクトル
- PCA・SVDの基礎になる

{% include gk_article_footer.html %}
