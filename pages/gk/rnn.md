---
layout: page
title: RNNとは？隠れ状態とBPTTで系列を扱う仕組み【G検定対策】
description: "RNN（再帰型ニューラルネットワーク）を、前時刻の隠れ状態を次時刻へ引き継ぎながら系列を処理するニューラルネットワークとして整理します。時間方向の重み共有、BPTT、勾配消失・爆発を押さえ、LSTM・GRU・Transformerとの違いを確認します。"
permalink: /gk/rnn/
tags: [gk, neural_network, rnn]
gk_section: ディープラーニングの要素技術/リカレントニューラルネットワーク (RNN)
gk_order: 1
last_modified_at: 2026-12-29
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/rnn.png
  width: 1200
  height: 630
  alt: "時刻t-1、t、t+1へ隠れ状態を引き継ぎ、各時刻の入力と過去情報から次の隠れ状態を計算するRNNの仕組みを示す図。"
---

## まず結論

**RNN（Recurrent Neural Network）**は、前時刻の隠れ状態を次時刻へ引き継ぎ、**系列の順序や過去情報を利用するニューラルネットワーク**です。

G検定では、

- 隠れ状態
- 時間方向の重み共有
- BPTT
- 勾配消失・勾配爆発

を押さえます。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/rnn.png" alt="時刻t-1、t、t+1へ隠れ状態を引き継ぎ、各時刻の入力と過去情報から次の隠れ状態を計算するRNNの仕組みを示す図。" width="1200" height="630" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

通常のフィードフォワードネットワークは、各入力を独立に処理します。

RNNは、

> **前までに見た情報を内部状態へ残しながら次を処理する**

イメージです。

そのため文章・音声・センサ時系列など、**順序が意味を持つデータ**に利用されます。

## 定義・仕組み

代表的な単純RNNでは、

$$
h_t = f(Wx_t + Uh_{t-1} + b)
$$

のように、現在の入力 $x_t$ と前時刻の隠れ状態 $h_{t-1}$ から新しい隠れ状態 $h_t$ を計算します。

| 記号 | 意味 |
|---|---|
| $x_t$ | 現在の入力 |
| $h_{t-1}$ | 前時刻の隠れ状態 |
| $h_t$ | 新しい隠れ状態 |
| $W$ | 入力に対する重み |
| $U$ | 前時刻の隠れ状態に対する重み |
| $b$ | バイアス |
| $f$ | 活性化関数 |

重要なのは、**各時刻で同じ重みを共有する**ことです。

### 時間方向に展開したRNN

同じRNNを3時刻分に展開して、入力・出力・隠れ状態の流れを見てみます。

<figure style="box-sizing:border-box;margin:1rem 0;padding:.5rem;border:1px solid #cbd5e1;border-radius:9px;background:#fff;color:#263746;">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 254" width="320" height="254" style="display:block;width:100%;height:auto;max-width:480px;margin:auto;" role="img" aria-labelledby="gk-rnn-flow-title gk-rnn-flow-desc">
    <title id="gk-rnn-flow-title">RNNを3時刻に展開した模式図</title>
    <desc id="gk-rnn-flow-desc">各時刻の入力xからRNNを通じて出力yを得る例。隠れ状態h1は時刻2へ、h2は時刻3へ渡される。各時刻のRNNは同じ重みW、Uとバイアスbを共有する。初期隠れ状態と出力層の詳細は省略。</desc>
    <g text-anchor="middle" fill="#263746">
      <text x="50" y="19" font-size="14">時刻1</text>
      <rect x="16" y="34" width="68" height="32" rx="5" fill="#e2f2e9" stroke="#4c806d"/>
      <text x="50" y="55" font-size="14">出力 y₁</text>
      <rect x="16" y="98" width="68" height="48" rx="6" fill="#e2eefb" stroke="#527ba5" stroke-width="1.5"/>
      <text x="50" y="118" font-size="15" font-weight="700">RNN</text>
      <text x="50" y="135" font-size="13">W・U・b</text>
      <rect x="16" y="178" width="68" height="32" rx="5" fill="#f1f5f9" stroke="#64748b"/>
      <text x="50" y="199" font-size="14">入力 x₁</text>
    </g>
    <g fill="none" stroke="#475569" stroke-width="1.6" stroke-linejoin="round">
      <path d="M50 178 V146 m-4 7 l4 -7 l4 7"/>
      <path d="M50 98 V66 m-4 7 l4 -7 l4 7"/>
    </g>
    <g text-anchor="middle" fill="#263746">
      <text x="160" y="19" font-size="14">時刻2</text>
      <rect x="126" y="34" width="68" height="32" rx="5" fill="#e2f2e9" stroke="#4c806d"/>
      <text x="160" y="55" font-size="14">出力 y₂</text>
      <rect x="126" y="98" width="68" height="48" rx="6" fill="#e2eefb" stroke="#527ba5" stroke-width="1.5"/>
      <text x="160" y="118" font-size="15" font-weight="700">RNN</text>
      <text x="160" y="135" font-size="13">W・U・b</text>
      <rect x="126" y="178" width="68" height="32" rx="5" fill="#f1f5f9" stroke="#64748b"/>
      <text x="160" y="199" font-size="14">入力 x₂</text>
    </g>
    <g fill="none" stroke="#475569" stroke-width="1.6" stroke-linejoin="round">
      <path d="M160 178 V146 m-4 7 l4 -7 l4 7"/>
      <path d="M160 98 V66 m-4 7 l4 -7 l4 7"/>
    </g>
    <g text-anchor="middle" fill="#263746">
      <text x="270" y="19" font-size="14">時刻3</text>
      <rect x="236" y="34" width="68" height="32" rx="5" fill="#e2f2e9" stroke="#4c806d"/>
      <text x="270" y="55" font-size="14">出力 y₃</text>
      <rect x="236" y="98" width="68" height="48" rx="6" fill="#e2eefb" stroke="#527ba5" stroke-width="1.5"/>
      <text x="270" y="118" font-size="15" font-weight="700">RNN</text>
      <text x="270" y="135" font-size="13">W・U・b</text>
      <rect x="236" y="178" width="68" height="32" rx="5" fill="#f1f5f9" stroke="#64748b"/>
      <text x="270" y="199" font-size="14">入力 x₃</text>
    </g>
    <g fill="none" stroke="#475569" stroke-width="1.6" stroke-linejoin="round">
      <path d="M270 178 V146 m-4 7 l4 -7 l4 7"/>
      <path d="M270 98 V66 m-4 7 l4 -7 l4 7"/>
    </g>
    <g fill="none" stroke="#94601e" stroke-width="2" stroke-linejoin="round">
      <path d="M84 122 H126 m-7 -4 l7 4 l-7 4"/>
      <path d="M194 122 H236 m-7 -4 l7 4 l-7 4"/>
    </g>
    <g fill="#78551e" text-anchor="middle" font-size="14" font-weight="700">
      <text x="105" y="109">h₁</text><text x="215" y="109">h₂</text>
    </g>
    <g fill="none" stroke="#64748b" stroke-width="1.4"><path d="M16 229 H304 m-7 -4 l7 4 l-7 4"/></g>
    <text x="160" y="248" font-size="14" text-anchor="middle" fill="#263746">時間の流れ</text>
  </svg>
  <figcaption style="margin:.5rem 0 0;font-size:.9rem;line-height:1.6;">茶色の矢印は隠れ状態の引き継ぎを表します。各時刻で出力する例です。初期隠れ状態と出力層の詳細は省略しています。</figcaption>
</figure>

**見るポイント：** 時刻2では現在の入力と時刻1の隠れ状態を利用します。時刻3でも同じように前の隠れ状態を利用します。3つのRNNは別々に学習するモデルではなく、同じ重みW・Uとバイアスbを共有する処理を時間方向に並べたものです。

### 双方向RNN（Bidirectional RNN）

**双方向RNN**は、同じ入力系列を先頭から処理するRNNと、末尾から処理するRNNを使います。各位置で両方向の隠れ状態を結合することで、その位置より前と後ろの両方を手掛かりにできます。

例えば「はしを渡る」という音声の文字起こしでは、後ろの「渡る」まで聞くと、最初の「はし」を「橋」と判断する手掛かりが増えます。発話全体を使える処理に向く一方、その位置より後ろのデータがまだ届いていない場面では、両方向の情報を使うために後続の入力を待つ必要があります。

### BPTT

学習時にはRNNを時間方向へ展開し、誤差を過去へ伝える[BPTT](/gk/bptt/)を使います。

系列が長くなると勾配を何度も掛け合わせるため、

- 勾配消失
- 勾配爆発

が起こりやすくなります。

## いつ使う？（得意・不得意）

RNNは、

- 時系列
- 自然言語
- 音声
- 系列予測

などに利用されます。

ただし前時刻の状態に依存するため、**系列方向の計算を完全には並列化しにくい**という特徴があります。

長期依存を扱いやすくするためにLSTMやGRUが提案されました。

## G検定ひっかけポイント

### 各時刻で別の重み？

❌ 時刻ごとに独立したパラメータを持つ  
⭕ **同じ重みを時間方向に共有する**

### RNN＝LSTM？

❌ 同じモデル名  
⭕ **LSTMはRNN系のゲート付きアーキテクチャ**

### Transformerとの違い

❌ Transformerも前時刻の隠れ状態を順に渡す  
⭕ **Transformerは再帰を使わずAttention中心に系列を扱う**

ただしTransformerも、自己回帰生成では出力を順番に生成する場合があります。

## まとめ（試験直前用）

- RNN＝**前時刻の隠れ状態を利用**
- 重みを時間方向に共有
- 学習はBPTT
- 長系列で勾配消失・爆発
- LSTM / GRUはRNN系の改良
- Transformerは再帰を使わない

## 参考資料（原論文）

- [Finding Structure in Time｜Cognitive Science](https://doi.org/10.1207/s15516709cog1402_1)
  - Elman（1990）。再帰結合を使って時間的な文脈を内部状態へ持たせるSimple Recurrent Networkの代表的な一次資料です。
- [Backpropagation Through Time: What It Does and How to Do It｜IEEE](https://doi.org/10.1109/5.58337)
  - Werbos（1990）。時間方向へ展開したネットワークで誤差逆伝播を行うBPTTを整理した代表的な一次資料です。

- [Bidirectional Recurrent Neural Networks｜IEEE](https://doi.org/10.1109/78.650093)
  - SchusterとPaliwal（1997）。入力を両方向から処理して、過去と未来の情報を利用する構成を提案した論文です。

{% include gk_article_footer.html %}
