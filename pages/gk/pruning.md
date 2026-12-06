---
layout: page
title: Pruningとは？構造化・非構造化剪定の違い【G検定対策】
description: "Pruningを、重要度の低い重みやチャネルなどを削減してモデルを疎・小型化する圧縮手法として整理します。非構造化Pruningと構造化Pruning、再学習との関係、DropoutやWeight Decayとの違いをG検定向けに確認します。"
permalink: /gk/pruning/
tags: [gk, neural_network, model_compression]
gk_section: ディープラーニングの応用例/モデルの軽量化/モデル圧縮の基本・手法
gk_order: 2
last_modified_at: 2026-12-06
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/pruning.png"
  width: 1200
  height: 630
  alt: "非構造化Pruningは個々の重みを0にし、構造化Pruningはチャネルなどのまとまりを削除してモデルを軽量化する。"
---

## まず結論

**Pruning（剪定）**は、重要度の低い重み・接続・チャネルなどを削減し、モデルを軽量化する手法です。

G検定では、

- 非構造化 → 個々の重み
- 構造化 → チャネル・フィルタなどのまとまり

を押さえます。

<figure class="gk-eyecatch" style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/pruning.png" width="1200" height="630" alt="非構造化Pruningは個々の重みを0にし、構造化Pruningはチャネルなどのまとまりを削除してモデルを軽量化する。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

ニューラルネットワークの配線のうち、影響の小さい部分を取り除くイメージです。

ただし、

> 削れば削るほど良い

わけではなく、削りすぎると性能が下がるためバランスが必要です。

## 定義・仕組み

### 非構造化Pruning

個々の重みを0にし、疎なネットワークを作ります。

パラメータ数や保存サイズを減らせても、通常の密行列演算のままでは実機速度が大きく改善しない場合があります。

### 構造化Pruning

- チャネル
- フィルタ
- ブロック

などのまとまりを削除します。

一般に既存ハードウェアで高速化へつなげやすい形です。

### いつPruningする？

学習後に剪定して再学習する方法だけでなく、学習中に疎性を高める方法もあります。

したがって、

> Pruningは必ず学習後だけに行う

とは限りません。

## いつ使う？（得意・不得意）

- モデルサイズを減らしたい
- エッジへ配置したい
- 計算量を抑えたい

場合に使われます。

削除後にFine-tuningして性能を回復させることもあります。

## G検定ひっかけポイント

### Pruning＝Dropout？

❌ 学習時にランダムに一時無効化  
⭕ **重み・構造を削減する圧縮**

### Pruning＝Weight Decay？

❌ 重みにペナルティを加える  
⭕ **接続や構造を削る**

### 高速化

❌ 重みを0にすれば必ず同じ比率で高速化  
⭕ **ハードウェア・疎演算サポートに依存**

## まとめ（試験直前用）

- Pruning＝**剪定・削減**
- 非構造化＝個々の重み
- 構造化＝チャネル・フィルタ
- 学習後だけとは限らない
- Fine-tuningで性能回復を図る場合がある
- Dropout・Weight Decayとは別

## 参考資料

- [Learning both Weights and Connections for Efficient Neural Network｜arXiv](https://arxiv.org/abs/1506.02626)

{% include gk_article_footer.html %}
