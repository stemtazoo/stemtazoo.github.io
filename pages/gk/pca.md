---
layout: page
title: PCAとは？分散最大化・主成分・標準化との関係【G検定対策】
description: "PCA（主成分分析）を、データの分散が大きい互いに直交した方向を主成分として求める線形次元削減として整理します。特徴量選択との違い、特徴量のスケールが分散へ影響するため標準化を検討する理由、SVDとの関係をG検定向けに確認します。"
permalink: /gk/pca/
tags: [gk, unsupervised_learning]
gk_section: 機械学習の概要/代表的な手法/教師なし学習/次元削減
gk_order: 1
last_modified_at: 2026-12-11
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/pca.png"
  width: 1200
  height: 630
  alt: "点群が最も広がる第1主成分PC1と直交する第2主成分PC2を示し、PC1へ射影して2次元から1次元へ削減する図"
---

## まず結論

* **主成分分析（PCA）**とは、ラベルを使わずに**データの分散が最大となる方向（主成分）**を見つけ、次元削減を行う**教師なし学習手法**。
* G検定では**「教師ありではない」「分散最大化」「主成分は直交」**を正しく判断できるかが問われる。

<figure class="gk-eyecatch" style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/pca.png" width="1200" height="630" alt="点群が最も広がる第1主成分PC1と直交する第2主成分PC2を示し、PC1へ射影して2次元から1次元へ削減する図" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

* たくさん点が散らばっているデータを、

  * いちばん広がっている向きに眺めると
  * 少ない軸でも特徴がよく分かります。
* PCAは、
  👉 **データを一番“情報が多く見える向き”に回転させて、軸を減らす方法**です。

## 定義・仕組み

* PCAは、

  * データの分散が最大になる方向を第1主成分とし
  * それと直交しつつ次に分散が大きい方向を第2主成分
  * …と順に主成分を求めます。

* 特徴：

  * 教師なし学習
  * 線形次元削減
  * 主成分同士は**互いに直交（無相関）**

## いつ使う？（得意・不得意）

### 使われる場面（得意）

* 前処理としての次元削減
* 可視化（2次元・3次元）
* ノイズ除去

### 注意点・不得意

* ラベル情報は使わない
* 線形変換なので、複雑な非線形構造の表現には限界がある
* **特徴量のスケールが分散へ影響する**

PCAは「分散が大きい方向」を重視するため、単位や桁が大きく違う特徴量をそのまま使うと、その特徴量が主成分へ強く影響することがあります。

そのため、各特徴量を同程度に扱いたい場合は、PCAの前に[標準化](/gk/standardization/)を検討します。

ただし、標準化が常に必須というわけではありません。元の分散そのものに意味がある場合など、分析目的によって判断します。

## G検定ひっかけポイント

* よくある誤り表現：

  * ❌ 「教師あり学習である」
  * ❌ 「ラベル情報に基づいて軸を決める」

* 正しい理解：

  * **分散最大化**
  * **教師なし学習**

* 判断基準：

  * 「分散が最大」→ PCA
  * 「元の特徴を選ぶ」→ [特徴量選択](/gk/feature-selection/)
  * 「元の特徴を組み合わせて新しい軸」→ PCA
  * 「文書・トピック・単語分布」→ [Latent Dirichlet Allocation](/gk/lda/)

※ LDA という略称は **Latent Dirichlet Allocation** と **Linear Discriminant Analysis** の両方に使われるため、問題文の文脈で判断します。

## まとめ（試験直前用）

* PCA＝教師なし次元削減
* 分散が最大の方向を探す
* 主成分は直交・無相関
* 前処理・可視化でよく使う
* ラベルは使わない
* 特徴量スケールが大きく違う場合は標準化を検討
* **選ぶ＝特徴量選択、変換する＝PCA**

## 参考資料（原論文）

- [On Lines and Planes of Closest Fit to Systems of Points in Space｜Philosophical Magazine](https://doi.org/10.1080/14786440109462720)
  - Pearson（1901）によるPCAの源流となる原論文です。点群に最もよく適合する低次元の直線・平面を求める考え方を示しています。

{% include gk_article_footer.html %}
