---
layout: page
title: ランダムフォレストとは？バギングとの関係【G検定対策】
description: "ランダムフォレストを、ブートストラップ標本と特徴量のランダム選択を使って多数の決定木を学習し、平均や多数決で統合する手法として整理します。バギングやブースティングとの違いをG検定向けに確認します。"
permalink: /gk/random-forest/
tags: [gk, machine_learning, ensemble]
gk_section: 機械学習の概要/代表的な手法/教師あり学習/アンサンブル学習
gk_order: 3
last_modified_at: 2026-12-05
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/random-forest.png"
  width: 1200
  height: 630
  alt: "データと特徴量をランダム化して学習した3本の決定木がA、B、Aと予測し、多数決でAを選ぶランダムフォレストの分類例。"
---

## まず結論

ランダムフォレスト（Random Forest）は、**多数の決定木を作り、その予測を多数決や平均で統合するバギング系のアンサンブル学習**です。

1本の木の仕組みは[決定木](/gk/decision-tree/)で確認できます。

G検定では、次の2つをセットで押さえます。

- **データをランダム化** → ブートストラップ標本
- **特徴量もランダム化** → 木同士を似すぎないようにする

<figure class="gk-eyecatch" style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/random-forest.png" width="1200" height="630" alt="データと特徴量をランダム化して学習した3本の決定木がA、B、Aと予測し、多数決でAを選ぶランダムフォレストの分類例。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

1本の決定木だけに判断を任せるのではなく、少しずつ違う情報を見た多数の決定木に投票してもらうイメージです。

木同士が同じ失敗をしにくくなるほど、平均・多数決によって予測のばらつきを抑えやすくなります。

## 定義・仕組み

典型的なランダムフォレストでは、次の流れで学習します。

1. 訓練データからブートストラップ標本を作る
2. 各決定木を学習する
3. 各分割では特徴量の一部をランダムに候補として使う
4. 分類は多数決、回帰は平均などで統合する

特徴量のランダム選択は、木同士の相関を下げるための重要な仕組みです。

## いつ使う？（得意・不得意）

### 得意な場面

- 表形式データ
- 非線形な関係を扱いたい
- 単一の決定木より安定した予測を得たい

### 注意点

- 単一の決定木より全体像を説明しにくい
- 木の本数などに応じて計算量が増える
- 過学習を起こさないと保証されるわけではない

## G検定ひっかけポイント

- ❌「前の木の誤りを次の木が逐次修正する」→ ブースティングの考え方
- ❌「特徴量は毎回すべて使う」→ ランダムフォレストでは分割ごとに候補特徴量をランダムに絞る
- ⭕「ブートストラップ＋特徴量ランダム化」→ Random Forest
- ⭕「多数決・平均」→ バギング系

## まとめ（試験直前用）

- Random Forest＝**多数の決定木を統合**
- バギング系の代表例
- データと特徴量をランダム化
- 木同士の相関を下げ、分散を抑える方向に働く
- **逐次補正ならBoosting、並列統合ならRandom Forest**

## 参考資料（原論文）

- [Random Forests｜Machine Learning](https://doi.org/10.1023/A:1010933404324)
  - Breiman（2001）によるRandom Forestの原論文です。複数の決定木とランダムな特徴選択を組み合わせ、木同士の相関を抑えながら予測を統合します。

{% include gk_article_footer.html %}
