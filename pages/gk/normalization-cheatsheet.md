---
layout: page
title: BatchNorm・LayerNorm・InstanceNorm・GroupNormの違い【G検定】
description: "BatchNorm・LayerNorm・InstanceNorm・GroupNormを、どの値から平均と分散を求めるかで比較します。GroupNormが画像内のチャネルをグループに分ける仕組みを、4チャネルの例で確認できます。"
permalink: /gk/normalization-cheatsheet/
tags: [gk, neural_network, cnn, cheatsheet]
gk_section: ディープラーニングの要素技術/ネットワークの構成要素
gk_order: 10
last_modified_at: 2026-12-09
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/normalization-cheatsheet.png"
  width: 1672
  height: 941
  alt: "BN・LN・IN・GNの平均と分散を求める範囲を比較した図。"
---

## まず結論

Batch Normalization（BN）・Layer Normalization（LN）・Instance Normalization（IN）・Group Normalization（GN）の違いは、**平均・分散を求めるときに、どの値を一緒に集めるか**です。

このページは、**どの軸をまとめるかを横並びに選ぶための一覧**です。INを実際に計算する例は[画像2枚・2チャネルの集計例](/gk/instance-normalization/)で確認できます。

G検定では、次の4点で切り分けます。

- **バッチ内の複数サンプルをまたぐ** → BN
- **1サンプル内の特徴をまとめる** → LN
- **1サンプル・1チャネルごとに空間方向を整える** → IN
- **1サンプル内で複数のチャネルをグループに分けて整える** → GN

<figure class="gk-eyecatch" style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/normalization-cheatsheet-mobile.png" width="1024" height="1536">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/normalization-cheatsheet.png" width="1672" height="941" alt="BN・LN・IN・GNの平均と分散を求める範囲を比較した図。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
</figure>

## 直感的な説明

同じ「正規化」でも、**誰と比べて整えるか**が違います。

- BN：同じバッチの仲間も使って基準を作る
- LN：そのサンプル自身の特徴から基準を作る
- IN：その画像の各チャネルごとに基準を作る
- GN：その画像のチャネルを何組かに分け、組ごとに基準を作る

ここでいう正規化は、入力値を0〜1へ変換するMin-Max正規化とは別文脈です。

## 定義・仕組み

| 手法 | 平均・分散を求める範囲 | 別サンプルの値 |
| --- | --- | --- |
| BN | 複数サンプルの同じチャネルをまとめる（CNNの学習時） | 使う |
| LN | 1サンプル内の指定した特徴軸をまとめる | 使わない |
| IN | 1サンプル・1チャネルの高さと幅をまとめる | 使わない |
| GN | 1サンプル内のチャネルの組ごとに、高さと幅もまとめる | 使わない |

画像テンソルを `N（サンプル）×C（チャネル）×H（高さ）×W（幅）` とすると、CNNのBNは通常N・H・W方向、INはH・W方向、GNは同じ組のCとH・W方向の統計量を使います。LNの対象軸は設定によって異なり、Transformerでは各トークンの特徴方向を正規化するのが代表例です。

### Batch Normalization

学習時はミニバッチの統計量を使って正規化します。推論時は通常、学習中に蓄積した統計量を使います。

### Layer Normalization

サンプルごとに特徴方向を正規化するため、バッチサイズに依存しません。Transformerで広く使われます。

### Instance Normalization

画像ごと・チャネルごとに空間方向の平均・分散を使います。特にスタイル変換などで知られています。

### Group Normalization（グループ正規化）

GNでは、**1枚の画像の中でチャネルをグループに分け、同じグループのチャネルと空間方向の値から平均・分散を求めます**。他の画像の値を使わないため、バッチが小さくても統計量を計算する範囲は変わりません。

たとえば1枚の画像に4チャネルあり、各チャネルの特徴マップの値を2個ずつとします。値は順に **1・3、5・7、10・14、14・18** です。GNで2チャネルずつ組にすると、最初の組は **1・3・5・7** をまとめて平均4、次の組は **10・14・14・18** をまとめて平均14になります。分散も同じ範囲の値から求めます。INなら最初の2チャネルでもそれぞれ独立に計算するため、平均は2と6です。

**見分けるポイント**は、1枚の画像の中でも、複数のチャネルを同じ基準で整えるのがGN、チャネルごとに基準を持つのがINという違いです。

## いつ使う？（得意・不得意）

- **BN**：十分なバッチサイズを確保できるCNNなどで使いやすい
- **LN**：バッチサイズに依存したくない場合やTransformerで使われる
- **IN**：画像ごとの見た目・スタイルに関わる統計量を整えたい場面で使われる
- **GN**：高解像度画像を扱う物体検出など、メモリの制約で一度に扱える画像が少ない場合に選択肢になる

ただし、用途だけで断定せず、試験では**統計量を取る単位**を優先して判断します。

## G検定ひっかけポイント

- ❌ 「特徴量間の相関を除去する」→ これは[白色化](/gk/whitening/)の説明
- ❌ 「0〜1の範囲に変換する」→ 入力前処理としての[正規化](/gk/normalization/)の説明
- ⭕ 「ミニバッチの統計量」→ BN
- ⭕ 「各サンプル内の特徴」→ LN
- ⭕ 「画像ごとに各チャネルを独立に計算」→ IN
- ⭕ 「画像内で数チャネルずつまとめて計算」→ GN

**BN・LN・IN・GNを、前処理としてのNormalizationと同じものだと考えない**ことが重要です。

## まとめ（試験直前用）

- BN：**バッチ統計**
- LN：**1サンプル内の特徴**
- IN：**1サンプル・1チャネルごと**
- GN：**1サンプル内をチャネルの組に分ける**
- 迷ったら「平均・分散をどの単位で取る？」を見る

## 参考資料（原論文）

- [Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift｜PMLR](https://proceedings.mlr.press/v37/ioffe15.html)
  - Ioffe・Szegedy（ICML 2015）。Mini-batch単位の平均・分散を使うBatch Normalizationを提案しています。
- [Layer Normalization｜arXiv](https://arxiv.org/abs/1607.06450)
  - Ba・Kiros・Hinton（2016）。各サンプル内の層方向で統計量を計算するLayer Normalizationを提案しています。
- [Instance Normalization: The Missing Ingredient for Fast Stylization｜arXiv](https://arxiv.org/abs/1607.08022)
  - Ulyanov・Vedaldi・Lempitsky（2016）。画像インスタンスごと・チャネルごとに正規化するInstance Normalizationを示しています。
- [Group Normalization｜ECCV 2018](https://www.ecva.net/papers/eccv_2018/papers_ECCV/html/Yuxin_Wu_Group_Normalization_ECCV_2018_paper.php)
  - Wu・He（2018）。チャネルを組に分けて統計量を計算する方法を提案し、小さなバッチでのBNとの違いを検証しています。

{% include gk_article_footer.html %}
