---
layout: page
title: GRUとは？更新ゲート・リセットゲートとLSTMとの違い【G検定】
description: "GRU（Gated Recurrent Unit）を、更新ゲートとリセットゲートを使って過去情報を制御するゲート付きRNNとして整理します。独立したセル状態を持たず、LSTMより構造が単純な点を押さえ、性能を固定順位で比較しないG検定の判断軸を確認します。"
permalink: /gk/gru/
tags: [gk, neural_network, rnn, gru]
gk_section: ディープラーニングの要素技術/リカレントニューラルネットワーク (RNN)
gk_order: 5
last_modified_at: 2026-11-30
---

## まず結論

**GRU（Gated Recurrent Unit）**は、単純RNNの長期依存問題を緩和するための**ゲート付きRNN**です。

代表的には、

- 更新ゲート
- リセットゲート

を使います。

LSTMと違い、**独立したセル状態を持たず、隠れ状態に情報をまとめる**点が重要です。

## 直感的な説明

GRUは、

> 前の情報をどれくらい残すか  
> 新しい候補状態を作るとき過去をどれくらい使うか

を2つのゲートで調整します。

LSTMと似た目的を持ちますが、構造をより単純にしています。

## 定義・仕組み

### 更新ゲート

過去の隠れ状態と新しい候補状態をどの割合で混ぜるか調整します。

### リセットゲート

新しい候補状態を作るとき、過去情報をどれくらい参照するか調整します。

GRUでは情報を加算的に受け渡す経路があり、単純RNNより勾配を長く伝えやすくします。

### 操作して確認：2つのゲートの役割

前の隠れ状態を0.60に固定した、1時刻・1次元の単純化した例です。更新ゲートを動かして過去と候補の混合割合を、リセットゲートを動かして候補状態の作り方を確認しましょう。

この教材では更新ゲート $z$ を過去の状態を残す割合とします（Choらの原論文の定義）。文献によっては逆の割合を更新ゲートと呼ぶ場合があります。リセットゲートを $r$ とし、候補計算に使う入力側の項を0.40、再帰重みを1、バイアスを0とします。実際のGRUではゲート値も入力・隠れ状態・学習した重みから計算します。

<link rel="stylesheet" href="{{ '/assets/css/gk-interactive-pilot.css' | relative_url }}">
<div class="gk-pilot" data-gk-gru>
  <label class="gk-demo-slider"><span>更新ゲート（過去を残す割合）</span><input type="range" data-gru-z min="0" max="100" step="1" value="70"><output data-gru-value="z">70%</output></label>
  <label class="gk-demo-slider"><span>リセットゲート（候補への過去情報）</span><input type="range" data-gru-r min="0" max="100" step="1" value="50"><output data-gru-value="r">50%</output></label>
  <div class="gru-summary" aria-label="現在の計算結果">
    <div><span>候補状態</span><strong data-gru-value="candidate">0.604</strong></div>
    <div><span>新しい隠れ状態</span><strong data-gru-value="hidden">0.601</strong></div>
  </div>
  <p class="gk-pilot-note">更新ゲートを100%にすると、リセットゲートを動かしても新しい隠れ状態は0.60のままです。</p>
  <button type="button" data-gru-reset>最初の設定に戻す</button>
  <figure class="gru-flow">
    <figcaption><strong>候補状態の生成と隠れ状態の更新</strong></figcaption>
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 358" width="300" height="358" role="img" aria-labelledby="gru-flow-title gru-flow-desc">
      <title id="gru-flow-title">GRUのリセットゲートと更新ゲートの計算</title>
      <desc id="gru-flow-desc">過去の隠れ状態から二つの経路が分かれる。片方はそのまま更新ゲートによる保持へ、もう片方はリセットゲートを掛け、入力側の項を加えてtanhで候補状態を作る。更新ゲートで過去と候補を混合する。数値は図の下にも示す。</desc>
      <defs><marker id="gru-flow-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto"><path d="M1 1 L7 4 L1 7" fill="none" stroke="#475569"/></marker></defs>
      <g fill="none" stroke="#475569" stroke-width="1.7" stroke-linejoin="round" marker-end="url(#gru-flow-arrow)">
        <path d="M150 46 V58 H74 V207"/><path d="M150 58 H226 V78"/>
        <path d="M226 132 V154"/><path d="M226 197 V207"/>
        <path d="M74 267 V284 H150 V304"/><path d="M226 267 V284 H150" marker-end="none"/>
      </g>
      <g stroke="#64748b" fill="#f1f5f9">
        <rect x="65" y="5" width="170" height="41" rx="6"/>
        <rect x="157" y="78" width="138" height="54" rx="6" fill="#e2eefb" stroke="#527ba5"/>
        <rect x="157" y="154" width="138" height="43" rx="6"/>
        <rect x="5" y="207" width="138" height="60" rx="6" fill="#e2f2e9" stroke="#4c806d"/>
        <rect x="157" y="207" width="138" height="60" rx="6" fill="#e2f2e9" stroke="#4c806d"/>
        <rect x="65" y="304" width="170" height="47" rx="6"/>
      </g>
      <g fill="#263746" text-anchor="middle" font-size="13">
        <text x="150" y="21">前の隠れ状態</text><text x="150" y="39">0.60</text>
        <text x="226" y="94">リセットゲート</text><text x="226" y="110" data-gru-svg="r">× 50%</text><text x="226" y="125" data-gru-svg="past">0.300</text>
        <text x="226" y="169">＋0.40 → tanh</text><text x="226" y="188" data-gru-svg="candidate">候補：0.604</text>
        <text x="74" y="224">更新ゲート</text><text x="74" y="241" data-gru-svg="z">過去 × 70%</text><text x="74" y="258" data-gru-svg="keep">0.420</text>
        <text x="226" y="224">更新ゲート</text><text x="226" y="241" data-gru-svg="other">候補 × 30%</text><text x="226" y="258" data-gru-svg="mix">0.181</text>
        <text x="150" y="321">新しい隠れ状態（＋）</text><text x="150" y="343" font-size="17" font-weight="700" data-gru-svg="hidden">0.601</text>
      </g>
    </svg>
  </figure>
  <div class="gru-calculations">
    <p class="gru-calc gru-reset-color"><strong>① 候補に使う過去情報を調整</strong><span data-gru-calc="past">0.60 × 0.50 = 0.300</span></p>
    <p class="gru-calc"><strong>② 候補状態を計算</strong><span data-gru-calc="candidate">tanh(0.40 + 0.300) ≈ 0.604</span></p>
    <p class="gru-calc gru-update-color"><strong>③ 過去と候補を混ぜる</strong><span data-gru-calc="keep">過去：0.60 × 0.70 = 0.420</span><span data-gru-calc="mix">候補：0.604 × 0.30 ≈ 0.181</span></p>
    <p class="gru-calc"><strong>④ 新しい隠れ状態</strong><span data-gru-calc="hidden">0.420 + 0.181 ≈ 0.601</span></p>
  </div>
  <p class="gru-sr-only" data-gru-live aria-live="polite">候補状態 0.604、新しい隠れ状態 0.601</p>
  <p class="gk-pilot-note">表示は小数第3位まで丸め、計算は丸める前の値で行います。独立したセル状態や出力ゲートはありません。</p>
</div>
<noscript><p>更新ゲート70%、リセットゲート50%の例では、候補状態は約0.604、新しい隠れ状態は約0.601です。更新ゲート100%なら前の隠れ状態0.60をそのまま保持します。</p></noscript>
<script defer src="{{ '/assets/js/gk-gru-demo.js' | relative_url }}"></script>

**見るポイント：** リセットゲートを0%にしても、過去の隠れ状態を直接残す経路は消えません。更新ゲートがその経路の割合を決めます。

| 比較 | GRU | LSTM |
|---|---|---|
| ゲート | 更新・リセット | 入力・忘却・出力 |
| 状態 | 隠れ状態 | セル状態と隠れ状態 |

[LSTMの教材](/gk/lstm/)と比較すると、独立したセル状態の有無とゲートの役割の違いを確認できます。

## いつ使う？（得意・不得意）

GRUは、

- 時系列
- 自然言語
- 系列分類・予測

などに利用できます。

LSTMよりパラメータ数が少ない傾向がありますが、

> GRUは常に高速  
> LSTMより常に高精度

とは限りません。

性能はデータ・実装・ハイパーパラメータに依存します。

## G検定ひっかけポイント

### GRUのゲート

- 更新ゲート
- リセットゲート

### セル状態

❌ LSTMと同じ独立セル状態を持つ  
⭕ **隠れ状態へ統合する**

### GRU＝軽量LSTM？

入口の覚え方としては使えますが、**LSTMをそのまま削っただけの同一構造ではありません。**

## まとめ（試験直前用）

- GRU＝**ゲート付きRNN**
- 更新ゲート
- リセットゲート
- 独立したセル状態を持たない
- LSTMより構造が単純な傾向
- **性能順位で覚えない**

## 参考資料（原論文）

- [Learning Phrase Representations using RNN Encoder–Decoder for Statistical Machine Translation｜ACL Anthology](https://aclanthology.org/D14-1179/)
  - Choら（2014）。更新ゲートとリセットゲートを持つGRUとして知られるRNN Encoder-Decoderの構造を提案した原論文です。

{% include gk_article_footer.html %}
