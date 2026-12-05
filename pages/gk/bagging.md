---
layout: page
title: バギングとは？Boostingとの違い【G検定対策】
description: "バギングを、ブートストラップ標本ごとに複数モデルを主に独立して学習し、平均や多数決で統合するアンサンブル手法として整理します。ブースティングとの並列・逐次の違い、分散低減との関係をG検定向けに確認します。"
permalink: /gk/bagging/
tags: [gk, machine_learning, ensemble]
gk_section: 機械学習の概要/代表的な手法/教師あり学習/アンサンブル学習
gk_order: 2
last_modified_at: 2026-12-05
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/bagging.png"
  width: 1200
  height: 630
  alt: "元データから重複を許して3つの標本を抽出し、各モデルを独立して学習させ、多数決または平均で予測を統合するバギングの仕組み。"
---

## まず結論

バギング（Bagging）は、**元データから複数のブートストラップ標本を作り、それぞれでモデルを学習し、予測を平均や多数決で統合するアンサンブル学習**です。

G検定では、

> **並列に学習しやすい → バギング**  
> **前の結果を受けて逐次学習 → ブースティング**

で切り分けます。

<figure class="gk-eyecatch" style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/bagging.png" width="1200" height="630" alt="元データから重複を許して3つの標本を抽出し、各モデルを独立して学習させ、多数決または平均で予測を統合するバギングの仕組み。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

同じ問題を複数人に少しずつ違う練習データで解いてもらい、最後に多数決するイメージです。

1人の判断に依存しにくくなるため、決定木のようにデータの変化へ敏感なモデルでは、予測の**ばらつき（バリアンス）を抑える方向**に働きます。

## 定義・仕組み

Baggingは **Bootstrap Aggregating** の略です。

1. 元データから重複を許してランダム抽出する
2. 各標本でモデルを学習する
3. 分類なら多数決、回帰なら平均などで統合する

各モデルは前のモデルの結果を待つ必要がないため、**主に独立して学習でき、並列化しやすい**のが特徴です。

代表例が[ランダムフォレスト](/gk/random-forest/)です。

## いつ使う？（得意・不得意）

### 向いている場面

- 単体モデルの予測がデータの違いで大きく変わる
- 決定木など高バリアンスになりやすいモデルを安定化したい

### 注意点

- バギングでバイアスが必ず大きく改善するとは限らない
- モデル数が増えるため計算量・メモリ使用量は増える
- 各モデルの誤りが強く相関していると統合効果が小さくなる

## G検定ひっかけポイント

- ❌「前の誤りを次のモデルが逐次補正」→ ブースティング
- ❌「各モデルは完全に同じデータで学習」→ 通常はブートストラップ標本を使う
- ⭕「重複を許した再抽出」→ ブートストラップ
- ⭕「平均・多数決」→ Bagging
- ⭕「分散を抑える方向」→ Baggingの代表的な効果

## まとめ（試験直前用）

- Bagging＝**Bootstrap Aggregating**
- ブートストラップ標本ごとにモデルを学習
- 学習は主に独立・並列化しやすい
- 予測は平均・多数決で統合
- **逐次ならBoosting、並列ならBagging**

## 参考資料（原論文）

- [Bagging Predictors｜Machine Learning](https://doi.org/10.1007/BF00058655)
  - Breiman（1996）によるBaggingの原論文です。Bootstrapで複数の学習データを作り、予測を平均・多数決で統合する考え方を提案しています。

{% include gk_article_footer.html %}
