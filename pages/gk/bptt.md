---
layout: page
title: BPTTとは？RNNを時間方向へ展開する誤差逆伝播【G検定】
description: "BPTT（Backpropagation Through Time）を、RNNを時間方向へ展開し、系列の後ろから過去へ誤差を伝えて共有パラメータを更新する学習方法として整理します。モデルではなく学習手法である点、勾配消失・爆発、Truncated BPTTとの関係を確認します。"
permalink: /gk/bptt/
tags: [gk, rnn, neural_network]
gk_section: ディープラーニングの要素技術/リカレントニューラルネットワーク (RNN)
gk_order: 2
last_modified_at: 2026-11-30
---

## まず結論

**BPTT（Backpropagation Through Time）**は、RNNを時間方向へ展開し、**誤差逆伝播を過去の時刻まで行う学習方法**です。

G検定では、

> **BPTT＝モデルではなく学習方法**

を最優先で押さえます。

## 直感的な説明

RNNは同じネットワークを時刻ごとに繰り返し使います。

BPTTではこれを、

> 時刻1 → 時刻2 → 時刻3 → …

と展開して1つの深いネットワークのように見なし、後ろから誤差を戻します。

## 定義・仕組み

各時刻では同じRNNパラメータを共有しています。

BPTTでは、各時刻から生じた誤差が共有パラメータへ与える影響を時間方向に計算し、勾配を合算して更新します。

系列が長いほど勾配を繰り返し伝えるため、

- 勾配消失
- 勾配爆発
- メモリ・計算量増加

が問題になりやすくなります。

### 順伝播と誤差逆伝播の違い

3時刻のRNNで、各時刻の出力から損失を求める例を考えます。

<figure style="box-sizing:border-box;margin:1rem 0;padding:.5rem;border:1px solid #cbd5e1;border-radius:9px;background:#fff;color:#263746;">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 290" width="320" height="290" style="display:block;width:100%;height:auto;max-width:480px;margin:auto;" role="img" aria-labelledby="gk-bptt-title gk-bptt-desc">
    <title id="gk-bptt-title">BPTTの順伝播と時間方向の勾配伝達</title>
    <desc id="gk-bptt-desc">上段は時刻1から3へ隠れ状態を渡し各時刻の損失を求める順伝播。下段は各時刻の損失から勾配を計算し、時刻3から2、2から1へ勾配を伝える逆伝播の模式図。共有パラメータへの勾配を合算する。入力と出力層は省略。</desc>
    <g fill="#263746" text-anchor="middle">
      <text x="50" y="30" font-size="13">時刻1</text>
      <rect x="16" y="40" width="68" height="42" rx="6" fill="#e2eefb" stroke="#527ba5" stroke-width="1.5"/>
      <text x="50" y="57" font-size="14" font-weight="700">RNN</text>
      <text x="50" y="73" font-size="12">W・U・b</text>
      <rect x="16" y="112" width="68" height="30" rx="5" fill="#e2f2e9" stroke="#4c806d"/>
      <text x="50" y="131" font-size="13">損失 L₁</text>
    </g>
    <path d="M50 82 V112 m-4 -7 l4 7 l4 -7" fill="none" stroke="#527ba5" stroke-width="1.5"/>
    <g fill="#263746" text-anchor="middle">
      <text x="160" y="30" font-size="13">時刻2</text>
      <rect x="126" y="40" width="68" height="42" rx="6" fill="#e2eefb" stroke="#527ba5" stroke-width="1.5"/>
      <text x="160" y="57" font-size="14" font-weight="700">RNN</text>
      <text x="160" y="73" font-size="12">W・U・b</text>
      <rect x="126" y="112" width="68" height="30" rx="5" fill="#e2f2e9" stroke="#4c806d"/>
      <text x="160" y="131" font-size="13">損失 L₂</text>
    </g>
    <path d="M160 82 V112 m-4 -7 l4 7 l4 -7" fill="none" stroke="#527ba5" stroke-width="1.5"/>
    <g fill="#263746" text-anchor="middle">
      <text x="270" y="30" font-size="13">時刻3</text>
      <rect x="236" y="40" width="68" height="42" rx="6" fill="#e2eefb" stroke="#527ba5" stroke-width="1.5"/>
      <text x="270" y="57" font-size="14" font-weight="700">RNN</text>
      <text x="270" y="73" font-size="12">W・U・b</text>
      <rect x="236" y="112" width="68" height="30" rx="5" fill="#e2f2e9" stroke="#4c806d"/>
      <text x="270" y="131" font-size="13">損失 L₃</text>
    </g>
    <path d="M270 82 V112 m-4 -7 l4 7 l4 -7" fill="none" stroke="#527ba5" stroke-width="1.5"/>
    <g fill="none" stroke="#527ba5" stroke-width="2" stroke-linejoin="round">
      <path d="M84 61 H126 m-7 -4 l7 4 l-7 4"/>
      <path d="M194 61 H236 m-7 -4 l7 4 l-7 4"/>
    </g>
    <g fill="#315f85" text-anchor="middle" font-size="12"><text x="105" y="48">h₁</text><text x="215" y="48">h₂</text></g>
    <text x="160" y="10" fill="#315f85" font-size="12" text-anchor="middle" font-weight="700">順伝播：過去 → 未来</text>
    <path d="M8 158 H312" stroke="#cbd5e1" stroke-dasharray="4 3"/>
    <text x="160" y="180" fill="#78551e" font-size="14" text-anchor="middle" font-weight="700">逆伝播：未来 → 過去</text>
    <g fill="#fff0ce" stroke="#ad8848">
      <rect x="16" y="207" width="68" height="34" rx="5"/>
      <rect x="126" y="207" width="68" height="34" rx="5"/>
      <rect x="236" y="207" width="68" height="34" rx="5"/>
    </g>
    <g fill="#263746" text-anchor="middle" font-size="13">
      <text x="50" y="228">時刻1</text><text x="160" y="228">時刻2</text><text x="270" y="228">時刻3</text>
      <text x="50" y="197" font-size="12">L₁から</text><text x="160" y="197" font-size="12">L₂から</text><text x="270" y="197" font-size="12">L₃から</text>
    </g>
    <g fill="none" stroke="#94601e" stroke-width="2" stroke-linejoin="round">
      <path d="M236 224 H194 m7 -4 l-7 4 l7 4"/>
      <path d="M126 224 H84 m7 -4 l-7 4 l7 4"/>
    </g>
    <path d="M50 247 V255 H270 V247 M160 255 V262" fill="none" stroke="#64748b" stroke-width="1.4"/>
    <text x="160" y="280" fill="#263746" font-size="14" text-anchor="middle" font-weight="700">共有パラメータへの勾配を合算</text>
  </svg>
  <figcaption style="margin:.5rem 0 0;font-size:.9rem;line-height:1.6;">青い矢印は順伝播、茶色の矢印は時間方向の勾配伝達です。逆伝播では各時刻の損失からの寄与も考慮します。入力・出力層などの詳細は省略しています。</figcaption>
</figure>

**見るポイント：** 順伝播では隠れ状態を次の時刻へ渡します。逆伝播では損失が各時刻の処理にどれだけ影響されたかを、連鎖律を使って過去へさかのぼって計算します。各時刻で同じパラメータを使うため、そのパラメータへの勾配を合算して学習に利用します。

[RNNの記事](/gk/rnn/)では順方向の情報伝達を、ここでは学習時の勾配の流れを確認します。

### Truncated BPTT

長い系列をすべて展開せず、一定の区間で誤差逆伝播を打ち切る方法です。

計算量を抑えられますが、非常に長い依存関係へ勾配を直接伝えにくくなるトレードオフがあります。

## いつ使う？（得意・不得意）

BPTTは、

- 単純RNN
- LSTM
- GRU

など再帰型ネットワークの学習で使われます。

LSTMやGRUはモデル構造、BPTTは学習アルゴリズムという役割の違いを押さえます。

## G検定ひっかけポイント

### BPTT＝LSTM？

❌ 長期依存を扱うモデル  
⭕ **RNN系を時間方向に学習する方法**

### Truncated BPTT

❌ RNNの隠れ状態をなくす  
⭕ **誤差をさかのぼる長さを制限する**

### 勾配問題

BPTTで時間方向に長く伝播すると、勾配消失・爆発が起こり得ます。

## まとめ（試験直前用）

- BPTT＝**Backpropagation Through Time**
- RNNを時間方向へ展開
- 共有パラメータへ誤差を伝播
- モデルではなく学習方法
- 長系列で勾配消失・爆発
- Truncated BPTT＝逆伝播する区間を制限

{% include gk_article_footer.html %}
