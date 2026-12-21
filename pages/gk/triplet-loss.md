---
layout: page
title: Triplet Lossとは？マージンと損失計算を図解【G検定】
description: "Triplet Lossは、基準データと正例の距離が負例よりマージン分以上小さくなるように埋め込みを学習する損失関数です。Anchor・Positive・Negativeの役割、損失が0になる境界、Easy・Semi-hard・Hardの違いを、距離を動かすシミュレーターと計算例で確認します。"
permalink: /gk/triplet-loss/
tags: [gk, neural_network, metrics]
gk_section: ディープラーニングの概要/誤差関数
gk_order: 6
last_modified_at: 2026-12-21
---

## まず結論

**Triplet Loss（トリプレット損失）**は、基準データ（Anchor）に対して、正例（Positive）が負例（Negative）よりも一定の差（マージン）以上近くなるように、埋め込み表現を学習する損失関数です。

G検定では、**三つ組を使うことと、2つの距離の相対関係を学ぶこと**が判断ポイントです。負例が正例より遠いだけでは不十分で、マージン以上の差があれば、その三つ組の損失は0になります。

## 直感的な説明

例えば、似た製品画像を探すAIを考えます。

- Anchor（基準）：検索したい製品の画像
- Positive（正例）：同じ製品を別の角度から撮った画像
- Negative（負例）：別の製品の画像

モデルはそれぞれの画像から特徴ベクトル（埋め込み）を作ります。正例までの距離が小さく、負例までの距離が十分大きければ、類似画像を探しやすくなります。

Triplet Lossが評価するのは、単に画像を正しく分類したかではなく、**基準から見た2つの距離の差が十分か**という関係です。

## 定義・仕組み

### マージンと損失の計算

AnchorからPositiveまでの距離を $d_p$、Negativeまでの距離を $d_n$、マージンを $m$（正の値）とします。

代表的なTriplet Lossの1組分の式は次のとおりです。

$$
L=\max(0,d_p-d_n+m)
$$

損失が0になる条件は次の式です。等号の場合も損失は0です。

$$
d_n \geq d_p+m
$$

ここでは一般化した距離の入力値で説明します。FaceNetの論文では埋め込み間の**二乗ユークリッド距離**を用いており、距離尺度とマージンの単位は組み合わせて考える必要があります。

例えば、正例までの距離が2.0、負例までの距離が3.0、マージンが2.0なら、負例までの距離は4.0以上必要です。

$$
L=\max(0,2-3+2)=1
$$

負例を4.0まで離した場合は損失0になります。負例がすでに十分遠ければ、その三つ組については追加のペナルティが発生しません。

### 触って覚える：距離とマージン

「負例までの距離」を3.0から4.0に動かして、損失が0になる境界を確認しましょう。「必要な負例距離」は正例距離とマージンの合計です。損失はその不足分（十分なら0）を示します。

<link rel="stylesheet" href="{{ '/assets/css/gk-visualizer.css' | relative_url }}">
<link rel="stylesheet" href="{{ '/assets/css/gk-triplet-loss.css' | relative_url }}">

<div id="gk-triplet-loss-demo" class="gk-learning-demo triplet-loss-demo" data-triplet-loss-demo hidden>
  <div class="triplet-loss-demo__control">
    <label for="triplet-positive">正例までの距離 <span data-value="positive">2.0</span></label>
    <input id="triplet-positive" data-input="positive" type="range" min="0" max="50" step="1" value="20">
  </div>
  <div class="triplet-loss-demo__control">
    <label for="triplet-negative">負例までの距離 <span data-value="negative">3.0</span></label>
    <input id="triplet-negative" data-input="negative" type="range" min="0" max="50" step="1" value="30">
  </div>
  <div class="triplet-loss-demo__control">
    <label for="triplet-margin">マージン <span data-value="margin">2.0</span></label>
    <input id="triplet-margin" data-input="margin" type="range" min="1" max="30" step="1" value="20">
  </div>
  <div class="gk-activation-demo__readout triplet-loss-demo__result" role="status" aria-live="polite" aria-atomic="true">
    <p>必要な負例距離：<strong data-target>4.0</strong></p>
    <p>損失 L = <strong data-loss>1.0</strong></p>
    <p data-calculation>max(0, 2.0 − 3.0 + 2.0) = 1.0</p>
    <p data-status>Semi-hard：順序は正しいが、マージン不足。</p>
  </div>
  <div class="triplet-loss-demo__chart" aria-hidden="true">
    <div>正例までの距離：<span data-chart-value="positive">2.0</span></div>
    <div class="triplet-loss-demo__track"><span data-bar="positive" class="triplet-loss-demo__positive"></span></div>
    <div>負例までの距離：<span data-chart-value="negative">3.0</span></div>
    <div class="triplet-loss-demo__track"><span data-bar="negative" class="triplet-loss-demo__negative"></span></div>
    <div>必要な負例距離：<span data-chart-value="target">4.0</span></div>
    <div class="triplet-loss-demo__track"><span data-bar="target" class="triplet-loss-demo__target"></span></div>
    <div class="triplet-loss-demo__scale"><span>0</span><span>4</span><span>8</span></div>
  </div>
  <button type="button" class="gk-learning-demo__button triplet-loss-demo__reset" data-reset>初期値に戻す</button>
</div>
<noscript><p>JavaScriptが無効な場合は、上の計算例で境界（負例距離4.0）を確認できます。</p></noscript>
<script src="{{ '/assets/js/gk-triplet-loss.js' | relative_url }}" defer></script>

教材の棒の長さは距離の値を同一尺度で示しています。埋め込み空間での点の配置や実際の学習過程を再現したものではありません。

### Triplet Mining（三つ組の選び方）

どの組を学習に使うかも重要です。正例距離2.0、マージン2.0を固定して、負例距離を変えてみます。

- **Easy（負例距離4.0以上）**：必要な差があり、損失0。
- **Semi-hard（2.0より大きく4.0未満）**：正例より負例が遠いが、差が不足。
- **Hard（2.0以下）**：負例が正例と同じ距離か、それより近い。

この教材では境界を含めてこの3区分を使います。損失0のEasyばかりでは距離関係を改善する信号が得られにくく、難しい組ばかりでも学習が不安定になることがあります。学習の進み具合に合った三つ組の選択が重要です。

## いつ使う？（得意・不得意）

### 得意なこと

顔認識、類似画像検索、文書の類似検索など、埋め込み間の近さを利用して対象を照合したい場面で使えます。

学習後は画像や文書をベクトルに変換し、距離を使って検索・照合できます。検索するときにも必ず三つ組を入力する必要があるわけではありません。

### 苦手・注意点

- 適切な正例・負例を選べない場合は、望ましい距離関係を学びにくくなります。
- マージンを大きくすれば常に性能が高くなるわけではありません。距離尺度や埋め込みの制約も考慮します。
- クラスの予測確率を直接学ぶことが主目的なら、交差エントロピーなどの分類損失も候補になります。

## G検定ひっかけポイント

- 「負例の距離は正例よりわずかでも大きければ損失0」→ 誤り。マージン以上の差が必要です。
- 「正例距離が0にならないと損失0にならない」→ 誤り。負例との相対的な差で決まります。
- 「Negativeを無限に遠ざける」→ 誤り。必要な差を満たした三つ組の損失は0です。
- 「類似・非類似ペアの2つを基本とする」→ Contrastive Lossとの混同です。

ペアと三つ組の使い分けを整理したい場合は、[Contrastive LossとTriplet Lossの違い](/gk/contrastive-vs-triplet-loss/)も確認してください。

### 確認問題

正例までの距離が1.5、負例までの距離が2.0、マージンが1.0のとき、この三つ組の損失はいくつか。

- ア：0
- イ：0.5
- ウ：1.0
- エ：2.5

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

必要な負例距離は1.5＋1.0＝2.5です。実際の負例距離は2.0なので、不足分0.5が損失になります。

$$
L=\max(0,1.5-2+1)=0.5
$$

アはマージンを見落とした判断、ウはマージンそのもの、エは必要な負例距離です。

</details>

## まとめ（試験直前用）

- Triplet Loss＝Anchor・Positive・Negativeの三つ組。
- 正例との距離と負例との距離の**相対関係**を学習する。
- 負例距離が正例距離＋マージン以上なら、その三つ組の損失は0。
- 三つ組の選び方も学習に影響する。

## 参考資料（原論文）

- [FaceNet: A Unified Embedding for Face Recognition and Clustering｜CVPR 2015](https://arxiv.org/abs/1503.03832)
  - Schroffらの研究では、顔画像の埋め込み学習に三つ組の損失（第3.1節）と三つ組の選択（第3.2節）を用いています。

{% include gk_article_footer.html %}
