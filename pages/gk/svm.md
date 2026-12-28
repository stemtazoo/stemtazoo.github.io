---
layout: page
title: SVMとは？最大マージン・サポートベクトル・カーネル法【G検定】
description: "SVM（Support Vector Machine）を、クラス間のマージンを大きくする決定境界を学ぶ教師あり学習として整理します。サポートベクトル、ソフトマージン、C、カーネルトリックを押さえ、次元削減や確率モデルとの混同をG検定向けに防ぎます。"
permalink: /gk/svm/
tags: [gk, machine_learning, supervised_learning]
gk_section: 機械学習の概要/代表的な手法/教師あり学習/分類・回帰
gk_order: 4
last_modified_at: 2026-12-28
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/svm.png
  width: 1200
  height: 630
  alt: "クラスAとクラスBのデータの間に決定境界を引き、境界に最も近いサポートベクトルまでのマージンを最大にするSVMの考え方を示す図。"
---

## まず結論

**SVM（Support Vector Machine）**は、クラスを分ける境界とデータの間の**マージンを大きくする**ことを重視する教師あり学習です。

G検定では、

- 最大マージン
- サポートベクトル
- カーネル法
- ソフトマージン

を押さえます。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/svm.png" width="1200" height="630" loading="lazy" decoding="async" alt="クラスAとクラスBのデータの間に決定境界を引き、境界に最も近いサポートベクトルまでのマージンを最大にするSVMの考え方を示す図。" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

2つのクラスを線で分けられるとしても、分け方は何通りもあります。

SVMは、

> **両クラスからできるだけ余裕のある境界を引く**

考え方です。

その境界に近く、決定へ強く影響する点が**サポートベクトル**です。

## 定義・仕組み

### マージン

決定境界と各クラスの近いデータとの距離をマージンと考え、その余白を大きくする境界を求めます。

### ソフトマージン

現実のデータでは完全分離できない場合があります。

そこで多少の誤分類を許しながら、マージンとのバランスを取ります。

代表的なハイパーパラメータ**C**は、このトレードオフに関係します。

### カーネルトリック

線形では分けにくいデータに対し、特徴を高次元空間へ写したときの内積を**カーネル関数で効率的に計算**します。

重要なのは、

> **カーネル法＝次元削減**

ではないことです。

## いつ使う？（得意・不得意）

SVMは、

- 分類
- 高次元特徴
- サンプル数が極端に大きくない問題

などで使われます。

分類だけでなく、**SVR（Support Vector Regression）**として回帰にも利用できます。

特徴量の尺度が結果へ影響するため、標準化を検討することが多いモデルです。

## G検定ひっかけポイント

### SVM＝分類だけ？

❌ 回帰には使えない  
⭕ **SVRがある**

### カーネル＝次元削減？

❌ 高次元を低次元へ圧縮  
⭕ **高次元特徴空間での内積に相当する計算を行う**

### サポートベクトル

❌ すべてのデータを同じ重要度で境界に使う  
⭕ **境界付近のデータが重要**

## まとめ（試験直前用）

- SVM＝**最大マージン**
- 境界付近＝サポートベクトル
- ソフトマージン
- Cで誤分類とマージンのバランス
- カーネルトリックで非線形へ対応
- SVRとして回帰にも利用

## 参考資料

- [Support-Vector Networks｜Machine Learning](https://doi.org/10.1007/BF00994018)
  - Cortes・Vapnik（1995）によるSVMの原論文です。高次元特徴空間で最大マージンの分離面を構成し、非線形分類にも拡張します。

- [Support Vector Machines｜scikit-learn](https://scikit-learn.org/stable/modules/svm.html)

{% include gk_article_footer.html %}
