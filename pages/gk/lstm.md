---
layout: page
title: LSTMとは？セル状態と3つのゲートで長期依存を扱う【G検定】
description: "LSTM（Long Short-Term Memory）を、セル状態と入力・忘却・出力ゲートを使って情報の保持・更新・出力を制御するRNNとして整理します。単純RNNの勾配消失を緩和する仕組み、CECとの歴史的関係、GRUとの違いをG検定向けに確認します。"
permalink: /gk/lstm/
tags: [gk, neural_network, rnn, lstm]
gk_section: ディープラーニングの要素技術/リカレントニューラルネットワーク (RNN)
gk_order: 3
last_modified_at: 2026-12-28
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/lstm.png
  width: 1200
  height: 630
  alt: "セル状態が情報を時間方向へ運び、忘却ゲートが残す量、入力ゲートが書き込む量、出力ゲートが外へ出す量を調整するLSTMの仕組みを示す図。"
---

## まず結論

**LSTM（Long Short-Term Memory）**は、単純RNNで学習しにくい長期依存を扱いやすくするため、**セル状態とゲート機構**を持つRNNです。

現代的なLSTMでは、

- 入力ゲート
- 忘却ゲート
- 出力ゲート
- セル状態

を押さえます。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/lstm.png" width="1200" height="630" loading="lazy" decoding="async" alt="セル状態が情報を時間方向へ運び、忘却ゲートが残す量、入力ゲートが書き込む量、出力ゲートが外へ出す量を調整するLSTMの仕組みを示す図。" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

LSTMは、過去情報について、

> 残す？  
> 新しく書き込む？  
> 外へ出す？

をゲートで調整するメモリ付きRNNです。

単純RNNのように毎時刻すべてを書き換えるのではなく、**セル状態に情報を通しながら必要な部分だけ更新**します。

## 定義・仕組み

### 忘却ゲート

前のセル状態をどれだけ残すか決めます。

### 入力ゲート

新しい情報をセル状態へどれだけ書き込むか調整します。

### 出力ゲート

セル状態の情報を現在の隠れ状態・出力へどれだけ反映するか調整します。

### セル状態

時間方向へ情報を伝える中心的な経路です。

この加算的な情報経路とゲート制御により、単純RNNより長期依存を学習しやすくなります。

### 操作して確認：3つのゲートの役割

前のセル状態を0.60とする単純化した例です。ゲートの値を動かすと、保持・追加・出力の違いが見えます。実際のLSTMではゲート値は入力などから学習済みの重みを用いて計算されます。

<link rel="stylesheet" href="{{ '/assets/css/gk-interactive-pilot.css' | relative_url }}">
<div class="gk-pilot" data-gk-lstm>
<label class="gk-demo-slider"><span>忘却ゲート</span><input type="range" data-forget data-forget-field="forget" min="0" max="100" step="1" value="80"><output data-value-forget>80%</output></label>
<label class="gk-demo-slider"><span>入力ゲート</span><input type="range" data-input data-input-field="input" min="0" max="100" step="1" value="50"><output data-value-input>50%</output></label>
<label class="gk-demo-slider"><span>候補情報</span><input type="range" data-candidate data-candidate-field="candidate" min="0" max="100" step="1" value="40"><output data-value-candidate>40%</output></label>
<label class="gk-demo-slider"><span>出力ゲート</span><input type="range" data-output data-output-field="output" min="0" max="100" step="1" value="70"><output data-value-output>70%</output></label>
<div class="lstm-summary" aria-label="現在の計算結果">
  <div><span>新しいセル状態</span><strong data-lstm-summary="cell">0.680</strong></div>
  <div><span>隠れ状態（出力）</span><strong data-lstm-summary="hidden">0.414</strong></div>
</div>
<p class="lstm-summary-note">出力ゲートだけを動かすと、セル状態は変わらず、出力だけが変わります。</p>
<button type="button" data-lstm-reset>最初の設定に戻す</button>
<figure class="lstm-flow">
<figcaption><strong>セル状態の更新と出力</strong></figcaption>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 344" width="300" height="344" role="img" aria-labelledby="lstm-flow-title lstm-flow-desc">
<title id="lstm-flow-title">LSTMの3つのゲートによる計算の流れ</title>
<desc id="lstm-flow-desc">前のセル状態に忘却ゲートを掛け、候補情報に入力ゲートを掛ける。両者を足して新しいセル状態を作り、tanhを適用して出力ゲートを掛ける。計算内訳は図の下にも表示する。</desc>
<defs><marker id="lstm-flow-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto"><path d="M1 1 L7 4 L1 7" fill="none" stroke="#475569" stroke-width="1.3"/></marker></defs>
<rect width="300" height="344" rx="8" fill="#fff"/>
<g class="lstm-flow-edge" marker-end="url(#lstm-flow-arrow)">
<path d="M74 48 V68"/><path d="M226 48 V68"/>
<path d="M74 124 V146 H150 V166"/><path d="M226 124 V146 H150" marker-end="none"/>
<path d="M150 208 V230"/><path d="M150 278 V298"/>
</g>
<g class="lstm-flow-node">
<rect x="5" y="5" width="138" height="43" rx="6"/><rect x="157" y="5" width="138" height="43" rx="6"/>
<rect class="lstm-forget" x="5" y="68" width="138" height="56" rx="6"/><rect class="lstm-input" x="157" y="68" width="138" height="56" rx="6"/>
<rect x="65" y="166" width="170" height="42" rx="6"/>
<rect class="lstm-output" x="65" y="230" width="170" height="48" rx="6"/>
<rect x="65" y="298" width="170" height="40" rx="6"/>
</g>
<g class="lstm-flow-label">
<text x="74" y="22">前のセル状態</text><text x="74" y="40">0.60</text>
<text x="226" y="22">候補情報</text><text x="226" y="40" data-lstm-value="candidate">0.40</text>
<text x="74" y="85">忘却ゲート ×</text><text x="74" y="102" data-lstm-value="forget">80%</text><text x="74" y="118" data-lstm-value="retained">残す：0.480</text>
<text x="226" y="85">入力ゲート ×</text><text x="226" y="102" data-lstm-value="input">50%</text><text x="226" y="118" data-lstm-value="added">追加：0.200</text>
<text x="150" y="182">新しいセル状態（＋）</text><text x="150" y="201" data-lstm-value="cell" class="lstm-flow-value">0.680</text>
<text x="150" y="247" data-lstm-value="tanh">tanh：0.592</text><text x="150" y="265" data-lstm-value="output">出力ゲート × 70%</text>
<text x="150" y="314">隠れ状態（出力）</text><text x="150" y="332" data-lstm-value="hidden" class="lstm-flow-value">0.414</text>
</g>
</svg>
</figure>
<div class="lstm-calculations">
<p class="lstm-calc lstm-forget"><strong>① 過去の情報を残す</strong><span data-lstm-calc="retained">0.60 × 0.80 = 0.480</span></p>
<p class="lstm-calc lstm-input"><strong>② 新しい情報を追加する</strong><span data-lstm-calc="added">0.40 × 0.50 = 0.200</span></p>
<p class="lstm-calc"><strong>③ セル状態を更新する</strong><span data-lstm-calc="cell">0.480 + 0.200 = 0.680</span></p>
<p class="lstm-calc lstm-output"><strong>④ 出力を計算する</strong><span data-lstm-calc="tanh">tanh(0.680) ≈ 0.592</span><span data-lstm-calc="hidden">0.592 × 0.70 ≈ 0.414</span></p>
</div>
<p class="gk-demo-output lstm-sr-only" data-result aria-live="polite">初期値：新しいセル状態 0.680、出力 0.414。</p>
<p class="gk-pilot-note">忘却＝前の情報を残す割合、入力＝候補情報を追加する割合、出力＝セル状態から外へ出す割合。候補情報は理解しやすいよう0以上の値だけを使用しています。前のセル状態は固定し、1時点の計算だけを示します。表示は小数第3位まで丸めていますが、計算は丸める前の値で行います。</p>
</div>
<noscript><p>初期値の例：忘却ゲート80%、入力ゲート50%、候補情報0.40、出力ゲート70%。新しいセル状態は0.680、出力は約0.414です。</p></noscript>
<script defer src="{{ '/assets/js/gk-lstm-demo.js' | relative_url }}"></script>

## いつ使う？（得意・不得意）

LSTMは、

- 時系列予測
- 文章・音声
- 系列分類
- 長期依存を含む系列

などで利用されてきました。

ただし、

> LSTMなら勾配消失が完全になくなる

わけではありません。

またTransformerなど別の系列モデルが適する場合もあり、常にLSTMが最適とは限りません。

## G検定ひっかけポイント

### ゲート数

現代的な標準LSTMでは、

- 入力
- 忘却
- 出力

の3種類を押さえます。

### CEC

原典LSTMでは**Constant Error Carousel（CEC）**という考え方が重要です。

詳しくは[LSTMのCEC](/gk/lstm-cec/)で整理しています。

### GRUとの違い

- LSTM → セル状態を明示的に持つ
- GRU → 独立したセル状態を持たず、更新・リセットゲートを使う

## まとめ（試験直前用）

- LSTM＝**長期依存を扱いやすいRNN**
- セル状態
- 入力・忘却・出力ゲート
- 勾配消失を緩和
- CECは原典LSTMの重要概念
- GRUより構造が複雑な傾向

## 参考資料（原論文）

- [Long Short-Term Memory｜MIT Press / Neural Computation](https://doi.org/10.1162/neco.1997.9.8.1735)
  - Hochreiter・Schmidhuber（1997）によるLSTMの原論文です。長期依存の学習で起きる誤差信号の減衰を背景に、長期間情報を保持する仕組みを提案しています。

{% include gk_article_footer.html %}
