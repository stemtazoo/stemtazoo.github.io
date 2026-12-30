---
layout: page
title: 活性化関数とは？ReLU・Sigmoid・tanh・Softmaxを切り分け【G検定】
description: "活性化関数の役割をニューラルネットワークへ非線形性を与えることとして整理し、ReLU・Sigmoid・tanh・Softmaxを使う場所、出力範囲、勾配消失やDead ReLUとの関係で比較します。G検定で選択肢を切る判断基準を確認できます。"
permalink: /gk/activation-functions/
tags: [gk, neural_network, activation]
gk_section: ディープラーニングの概要/活性化関数
gk_order: 1
last_modified_at: 2026-12-30
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/activation-functions.png
  width: 1200
  height: 630
  alt: "ReLU、Sigmoid、tanh、Softmaxの形と使いどころを比較し、活性化関数がニューラルネットワークに非線形性を与えることを示す図。"
---

## まず結論

活性化関数の中心的な役割は、ニューラルネットワークに**非線形性**を与えることです。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/activation-functions.png" alt="ReLU、Sigmoid、tanh、Softmaxの形と使いどころを比較し、活性化関数がニューラルネットワークに非線形性を与えることを示す図。" width="1200" height="630" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row">
      <th id="gk-activation-use-c0" scope="col" role="columnheader">関数</th>
      <th id="gk-activation-use-c1" scope="col" role="columnheader">主な使いどころ</th>
      <th id="gk-activation-use-c2" scope="col" role="columnheader">判断キーワード</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="gk-activation-use-r0" scope="row" role="rowheader" headers="gk-activation-use-c0">ReLU</th>
      <td role="cell" headers="gk-activation-use-r0 gk-activation-use-c1"><span class="study-comparison__label" aria-hidden="true">主な使いどころ</span>中間層</td>
      <td role="cell" headers="gk-activation-use-r0 gk-activation-use-c2"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>負は0、正はそのまま</td>
    </tr>
    <tr role="row">
      <th id="gk-activation-use-r1" scope="row" role="rowheader" headers="gk-activation-use-c0">Sigmoid</th>
      <td role="cell" headers="gk-activation-use-r1 gk-activation-use-c1"><span class="study-comparison__label" aria-hidden="true">主な使いどころ</span>二値分類の出力層</td>
      <td role="cell" headers="gk-activation-use-r1 gk-activation-use-c2"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>0〜1</td>
    </tr>
    <tr role="row">
      <th id="gk-activation-use-r2" scope="row" role="rowheader" headers="gk-activation-use-c0">tanh</th>
      <td role="cell" headers="gk-activation-use-r2 gk-activation-use-c1"><span class="study-comparison__label" aria-hidden="true">主な使いどころ</span>中間層など</td>
      <td role="cell" headers="gk-activation-use-r2 gk-activation-use-c2"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>-1〜1</td>
    </tr>
    <tr role="row">
      <th id="gk-activation-use-r3" scope="row" role="rowheader" headers="gk-activation-use-c0">Softmax</th>
      <td role="cell" headers="gk-activation-use-r3 gk-activation-use-c1"><span class="study-comparison__label" aria-hidden="true">主な使いどころ</span>多クラス分類の出力層</td>
      <td role="cell" headers="gk-activation-use-r3 gk-activation-use-c2"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>出力の合計が1</td>
    </tr>
  </tbody>
</table>

G検定では、まず**「なぜ必要か」→ 非線形性**、次に**「どこで使うか」**で切ると整理しやすいです。

## 直感的な説明

活性化関数がない多層ネットワークでは、線形変換を何層重ねても全体としては線形変換のままです。

つまり、層を増やしただけでは複雑な境界を表現できません。

活性化関数を入れることで出力に「曲がり」を作り、XORのような**線形分離できない関係**も表現できるようになります。

## 定義・仕組み

ニューロンでは、入力の重み付き和とバイアスを計算した後、活性化関数を適用します。

> 出力 = 活性化関数（重み付き和 + バイアス）

### ReLU

- 入力が0以下 → 0
- 入力が正 → そのまま
- 計算が軽く、中間層で広く使われる
- 正の領域では勾配を保ちやすい
- 負の領域で勾配が0になり続けるとDead ReLUが起こりうる

ReLU系の違いは、[ReLU / Leaky ReLU / PReLU比較](/gk/relu-family-cheatsheet/)で確認できます。

### Sigmoid

- 出力範囲は0〜1
- 二値分類の出力を確率として扱いたい場面で使われる
- 飽和領域では微分が小さくなり、深い中間層では勾配消失の原因になりやすい

### tanh

- 出力範囲は-1〜1
- 0を中心とした出力を持つ
- Sigmoidと同様、飽和領域では勾配消失が起こりうる

### 触って覚える：ReLU・Sigmoid・tanhの違い

重み付き和とバイアスを足した値を入力 x とし、各関数を通した値を出力とします。同じ x でも、選んだ活性化関数によって出力は変わります。

<link rel="stylesheet" href="{{ '/assets/css/gk-visualizer.css' | relative_url }}">

<div class="gk-learning-demo" data-gk-activation-demo>
  <p class="gk-learning-demo__title">同じ入力で、3つの関数を比べよう</p>
  <p class="gk-learning-demo__lead">まず入力 x を -2 に動かし、ReLU・Sigmoid・tanhを順に選びます。出力の符号と値に注目しましょう。</p>

  <div class="gk-learning-demo__controls" aria-label="活性化関数を選択">
    <button type="button" class="gk-learning-demo__button" data-function="relu" aria-pressed="true" disabled>ReLU</button>
    <button type="button" class="gk-learning-demo__button" data-function="sigmoid" aria-pressed="false" disabled>Sigmoid</button>
    <button type="button" class="gk-learning-demo__button" data-function="tanh" aria-pressed="false" disabled>tanh</button>
  </div>

  <label for="gk-activation-x">入力 x：<strong data-activation-input>0.0</strong></label>
  <input id="gk-activation-x" class="gk-activation-demo__slider" data-activation-x type="range" min="-6" max="6" step="0.1" value="0" disabled>

  <p class="gk-activation-demo__readout" role="status" aria-live="polite" aria-atomic="true">出力：<strong data-activation-output>0</strong><br><span data-activation-note>ReLU：負の入力は0、正の入力はそのまま。中間層で使われやすい。</span></p>

  <p class="gk-learning-demo__hint">横方向は入力 x、縦方向は出力。丸い点は現在の入力と出力の組合せです。関数ごとに縦軸の表示範囲が異なるので、点の高さではなく出力の数値を比較しましょう。</p>
  <svg class="gk-activation-demo__chart" viewBox="0 0 600 260" role="img" aria-label="選択した活性化関数のグラフ">
    <line class="gk-activation-demo__axis" x1="30" y1="227.6" x2="570" y2="227.6"></line>
    <line class="gk-activation-demo__axis" x1="300" y1="30" x2="300" y2="230"></line>
    <path class="gk-activation-demo__curve" data-activation-curve></path>
    <circle class="gk-activation-demo__point" data-activation-point r="6"></circle>
  </svg>
</div>

入力 x = -2 のとき、ReLUでは0、Sigmoidでは約0.119、tanhでは約-0.964です。次に x を0にすると、ReLUとtanhは0、Sigmoidは0.5になります。負の値を切るのか、0〜1に変換するのか、0を中心に変換するのかという違いが分かります。

### Softmax

- 複数クラスのスコアを確率分布として扱える形へ変換する
- 出力の合計が1になる
- 多クラス分類の出力層で使われることが多い

### 触って覚える：Softmaxと多クラスの確率

例えば画像の種類をA・B・Cのどれかに分類する場合、モデルは各クラスのスコアを出し、Softmaxは3つのスコアを同時に確率へ変換します。

<div class="gk-learning-demo" data-gk-softmax-demo>
  <p class="gk-learning-demo__title">Softmaxは「複数のスコアをまとめて確率にする」</p>
  <p class="gk-learning-demo__lead">A・B・Cは3つの候補クラスです。スコアは確率に変換する前の値、棒の長さと%表示は変換後の確率です。まずクラスAのスコアを2.0から0.0へ下げ、どのクラスの確率が最大になるかを確認しましょう。</p>

  <label>クラスAのスコア：<strong data-softmax-score-label>2.0</strong><input class="gk-activation-demo__slider" data-softmax-score type="range" min="-2" max="4" step="0.1" value="2" disabled></label>
  <label>クラスBのスコア：<strong data-softmax-score-label>1.0</strong><input class="gk-activation-demo__slider" data-softmax-score type="range" min="-2" max="4" step="0.1" value="1" disabled></label>
  <label>クラスCのスコア：<strong data-softmax-score-label>0.0</strong><input class="gk-activation-demo__slider" data-softmax-score type="range" min="-2" max="4" step="0.1" value="0" disabled></label>

  <div class="gk-activation-demo__softmax">
    <div class="gk-activation-demo__bar-row"><span>A</span><div class="gk-activation-demo__bar-track"><div class="gk-activation-demo__bar" data-softmax-bar></div></div><strong data-softmax-prob></strong></div>
    <div class="gk-activation-demo__bar-row"><span>B</span><div class="gk-activation-demo__bar-track"><div class="gk-activation-demo__bar" data-softmax-bar></div></div><strong data-softmax-prob></strong></div>
    <div class="gk-activation-demo__bar-row"><span>C</span><div class="gk-activation-demo__bar-track"><div class="gk-activation-demo__bar" data-softmax-bar></div></div><strong data-softmax-prob></strong></div>
  </div>

  <p class="gk-activation-demo__readout">確率の合計 = <strong data-softmax-total>1.00</strong></p>
  <p class="gk-learning-demo__hint">1つのスコアを変えると、ほかのクラスの確率も変わります。確率の合計1.00は100%を意味します（個々の%表示は丸められます）。</p>
</div>

<noscript><p>操作にはJavaScriptが必要です。本文の比較表と各関数の説明で、出力範囲や使いどころを確認できます。</p></noscript>

<script src="{{ '/assets/js/gk-visualizer.js?v=20261101-startup' | relative_url }}" defer></script>

クラスAのスコアを0.0に下げると、Bの確率が最大になり、AとCの確率は等しくなります。さらに3つのスコアをすべて同じ値にすると、確率はそれぞれ約33.3%です。どの場合も確率の合計は100%です。

## いつ使う？（得意・不得意）

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row">
      <th id="gk-activation-exam-c0" scope="col" role="columnheader">問題文の表現</th>
      <th id="gk-activation-exam-c1" scope="col" role="columnheader">疑う関数</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="gk-activation-exam-r0" scope="row" role="rowheader" headers="gk-activation-exam-c0">中間層・負の入力は0</th>
      <td role="cell" headers="gk-activation-exam-r0 gk-activation-exam-c1"><span class="study-comparison__label" aria-hidden="true">疑う関数</span>ReLU</td>
    </tr>
    <tr role="row">
      <th id="gk-activation-exam-r1" scope="row" role="rowheader" headers="gk-activation-exam-c0">二値分類・0〜1</th>
      <td role="cell" headers="gk-activation-exam-r1 gk-activation-exam-c1"><span class="study-comparison__label" aria-hidden="true">疑う関数</span>Sigmoid</td>
    </tr>
    <tr role="row">
      <th id="gk-activation-exam-r2" scope="row" role="rowheader" headers="gk-activation-exam-c0">-1〜1・0中心</th>
      <td role="cell" headers="gk-activation-exam-r2 gk-activation-exam-c1"><span class="study-comparison__label" aria-hidden="true">疑う関数</span>tanh</td>
    </tr>
    <tr role="row">
      <th id="gk-activation-exam-r3" scope="row" role="rowheader" headers="gk-activation-exam-c0">多クラス・合計1</th>
      <td role="cell" headers="gk-activation-exam-r3 gk-activation-exam-c1"><span class="study-comparison__label" aria-hidden="true">疑う関数</span>Softmax</td>
    </tr>
  </tbody>
</table>

活性化関数は「名前だけ」で選ぶのではなく、**中間層か出力層か、出力をどう解釈したいか**で判断します。

## G検定ひっかけポイント

- ❌「活性化関数の目的は出力範囲を制限することだけ」→ **中心は非線形性の導入**
- ❌「活性化関数がなくても、層を増やせば非線形になる」→ **線形変換だけなら全体も線形**
- ❌「Sigmoidは勾配消失を起こさない」→ **飽和領域で起こりやすい**
- ❌「ReLUなら勾配消失を完全に防げる」→ **起こりにくくするが万能ではない**
- ❌「Softmaxは中間層の標準的な活性化関数」→ **多クラス分類の出力層で使われることが多い**
- ⭕「XORのような非線形問題を扱う」→ **多層化＋非線形活性化が重要**

## まとめ（試験直前用）

- 活性化関数の役割 → **非線形性を入れる**
- ReLU → **中間層**
- Sigmoid → **二値分類の出力**
- Softmax → **多クラス分類の出力**
- Sigmoid / tanh → **飽和による勾配消失に注意**

**「なぜ必要？」と聞かれたら、まず非線形性を思い出します。**

## 参考資料（原論文）

- [Understanding the difficulty of training deep feedforward neural networks｜PMLR](https://proceedings.mlr.press/v9/glorot10a.html)
  - Glorot・Bengio（2010）。Sigmoidの飽和と深いネットワークの学習難易度を分析しており、活性化関数と勾配の関係を理解する一次資料として有用です。
- [Rectified Linear Units Improve Restricted Boltzmann Machines｜ICML](https://icml.cc/2010/papers/432.pdf)
  - Nair・Hinton（2010）。Rectified Linear Unit（ReLU）を扱った初期の代表的な原論文です。

{% include gk_article_footer.html %}
