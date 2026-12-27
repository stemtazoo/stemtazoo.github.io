---
layout: page
title: 勾配消失と勾配爆発の違い｜原因・対策で切り分け【G検定】
description: "勾配消失と勾配爆発は、誤差逆伝播で勾配が極端に小さくなるか、大きくなるかの違いです。深いネットワークや長いRNN系列で学習が停滞する場合と不安定になる場合を比較し、ReLU・残差接続・LSTMやGRUと、勾配クリッピングの対策を症状に対応付けて整理します。"
permalink: /gk/gradient-vanishing-exploding/
tags: [gk, neural_network, cheatsheet]
gk_section: ディープラーニングの概要/ニューラルネットワークとディープラーニング
gk_order: 6
last_modified_at: 2026-12-27
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/gradient-vanishing-exploding.png"
  width: 1200
  height: 630
  alt: "勾配消失では勾配が0に近づいて重みがほとんど更新されず学習が停滞し、勾配爆発では勾配が極端に大きくなって重みの更新が大きすぎるため学習が不安定になる比較図"
---

## まず結論

勾配消失と勾配爆発は、どちらも誤差逆伝播で起こる**勾配の大きさの問題**です。

<figure class="gk-eyecatch" style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/gradient-vanishing-exploding.png" width="1200" height="630" alt="勾配消失では勾配が0に近づいて重みがほとんど更新されず学習が停滞し、勾配爆発では勾配が極端に大きくなって重みの更新が大きすぎるため学習が不安定になる比較図" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

<table id="gradient-compare" class="study-comparison study-comparison--pair" role="table" aria-label="勾配消失と勾配爆発の比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader">観点</th><th scope="col" role="columnheader" id="gradient-compare-vanishing">勾配消失</th><th scope="col" role="columnheader" id="gradient-compare-exploding">勾配爆発</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="gradient-compare-row-1">勾配</th>
      <td role="cell" headers="gradient-compare-row-1 gradient-compare-vanishing"><span class="study-comparison__label" aria-hidden="true">勾配消失</span>0に近づく</td>
      <td role="cell" headers="gradient-compare-row-1 gradient-compare-exploding"><span class="study-comparison__label" aria-hidden="true">勾配爆発</span>極端に大きくなる</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="gradient-compare-row-2">学習への影響</th>
      <td role="cell" headers="gradient-compare-row-2 gradient-compare-vanishing"><span class="study-comparison__label" aria-hidden="true">勾配消失</span>重みがほとんど更新されない</td>
      <td role="cell" headers="gradient-compare-row-2 gradient-compare-exploding"><span class="study-comparison__label" aria-hidden="true">勾配爆発</span>更新が不安定・発散しやすい</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="gradient-compare-row-3">代表的な対策</th>
      <td role="cell" headers="gradient-compare-row-3 gradient-compare-vanishing"><span class="study-comparison__label" aria-hidden="true">勾配消失</span>ReLU系、残差接続、LSTM・GRU、適切な初期化など</td>
      <td role="cell" headers="gradient-compare-row-3 gradient-compare-exploding"><span class="study-comparison__label" aria-hidden="true">勾配爆発</span>勾配クリッピング、適切な初期化など</td>
    </tr>
  </tbody>
</table>

G検定では、まず**「勾配が小さいのか、大きいのか」**を見れば切り分けられます。

## 直感的な説明

[誤差逆伝播法](/gk/backpropagation/)では、出力側から入力側へ勾配を伝えていきます。

- 小さな値の影響が何度も重なる → **勾配消失**
- 大きな値の影響が何度も重なる → **勾配爆発**

RNNでは時刻方向にも同じような計算を繰り返すため、長い系列ほど問題が表れやすくなります。

## 定義・仕組み

### 勾配消失（Vanishing Gradient）

逆伝播を繰り返すうちに勾配が極端に小さくなり、入力側の層や遠い過去の時刻へ更新情報が届きにくくなる現象です。

起きやすい例は次のとおりです。

- 深いニューラルネットワーク
- 長い系列を扱うRNN
- Sigmoidやtanhの飽和領域が繰り返し現れる場合

結果として、**学習が停滞する・長期依存を学びにくい**といった問題につながります。

### 勾配爆発（Exploding Gradient）

逆伝播を繰り返すうちに勾配が極端に大きくなり、重みの更新が不安定になる現象です。

起きやすい例は次のとおりです。

- 深いネットワーク
- 長い系列を扱うRNN
- 重みや初期値の影響で勾配が増幅され続ける場合

結果として、**損失が大きく振れる・学習が発散する・数値的に不安定になる**ことがあります。

## いつ使う？（得意・不得意）

問題文の症状から判断します。

| 問題文の表現 | 疑うもの |
|---|---|
| 入力側の層がほとんど更新されない | 勾配消失 |
| 遠い過去の情報を学習できない | RNNの勾配消失 |
| 勾配が巨大になり学習が不安定 | 勾配爆発 |
| 勾配の大きさに上限を設ける | 勾配クリッピング → 勾配爆発対策 |
| ゲート構造で長期情報を保つ | LSTM・GRU → 主にRNNの勾配消失を緩和 |

勾配消失だけを詳しく確認したい場合は、[勾配消失問題](/gk/vanishing-gradient/)も確認してください。

## G検定ひっかけポイント

- ❌「勾配消失では勾配が大きくなりすぎる」→ **逆。0に近づく**
- ❌「勾配爆発では勾配が0に近づく」→ **逆。大きくなりすぎる**
- ❌「勾配クリッピングは小さな勾配を大きくする」→ **主に大きすぎる勾配を抑える**
- ❌「LSTM・GRUなら勾配問題が完全になくなる」→ **緩和する構造であり、絶対ではない**
- ❌「勾配爆発はRNNだけで起こる」→ **深いネットワークでも起こりうる**
- ⭕「ReLU系・残差接続」→ 勾配消失を緩和する代表的な考え方
- ⭕「勾配クリッピング」→ 勾配爆発の代表的対策

## まとめ（試験直前用）

- **消失＝小さすぎる** → 学習が進みにくい
- **爆発＝大きすぎる** → 学習が不安定
- RNN・深いネットワークで起こりやすい
- LSTM・GRUは主にRNNの勾配消失を緩和
- 勾配クリッピングは主に勾配爆発対策

**「小さい？ 大きい？」→「どの対策？」の順で切る**のが最短です。

## 参考資料（原論文）

- [Learning long-term dependencies with gradient descent is difficult｜IEEE](https://doi.org/10.1109/72.279181)
  - Bengio・Simard・Frasconi（1994）。RNNで長期依存関係を勾配法で学習する難しさを分析した代表的な原論文です。
- [On the Difficulty of Training Recurrent Neural Networks｜PMLR](https://proceedings.mlr.press/v28/pascanu13.html)
  - Pascanu・Mikolov・Bengio（2013）。勾配消失・勾配爆発を分析し、勾配クリッピングを含む対策を議論しています。

{% include gk_article_footer.html %}
