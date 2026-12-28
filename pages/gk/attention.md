---
layout: page
title: Attention（注意機構）とは？Query・Key・Valueを整理【G検定】
description: "Attention（注意機構）を、QueryとKeyの対応から重みを計算し、Valueを重み付きで集約する仕組みとして整理します。Self-Attention、マスク、RNNとの関係、Transformerの中核技術という位置付けを確認し、「常に系列全体を見る」という誤解を防ぎます。"
permalink: /gk/attention/
tags: [gk, neural_network, attention]
gk_section: ディープラーニングの要素技術/リカレントニューラルネットワーク (RNN)
gk_order: 9
last_modified_at: 2026-12-28
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/attention.png
  width: 1200
  height: 630
  alt: "QueryとKeyの対応から注目度を表す重みを求め、その重みでValueを集めて重み付き和を出力するAttentionの仕組みを示す図。"
---

## まず結論

**Attention（注意機構）**は、入力の中から**どの情報をどれくらい参照するかを重み付けする仕組み**です。

ここでは**QとKで重みを求め、Vを集める共通の仕組みと参照範囲**を扱います。同じ系列の情報が混ざる具体例は[Self-Attention](/gk/self-attention/)で確認できます。

G検定では、

- Query（Q）
- Key（K）
- Value（V）
- Self-Attention

を押さえます。

AttentionはRNNそのものではなく、RNNと組み合わせることも、TransformerのようにAttentionを中心に構成することもできます。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/attention.png" width="1200" height="630" loading="lazy" decoding="async" alt="QueryとKeyの対応から注目度を表す重みを求め、その重みでValueを集めて重み付き和を出力するAttentionの仕組みを示す図。" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

文章を読んで質問に答えるとき、すべての単語を同じ重要度では見ません。

たとえば、

> 「昨日買った赤い車はどこにある？」

という文で「何の色？」と聞かれれば、「赤い」に強く注目します。

Attentionは、この**注目度を数値の重みとして計算する**イメージです。

## 定義・仕組み

### Query / Key / Value

Attentionでは、代表的に次の3つを使います。

- **Query**：何を探しているか
- **Key**：各情報が何を表しているか
- **Value**：実際に取り出す情報

QueryとKeyの対応から重みを計算し、その重みに応じてValueを集約します。

> **QとKで「どこを見るか」を決め、Vから情報を集める**

と覚えると分かりやすいです。

### Self-Attention

Self-Attentionでは、Q・K・Vを**同じ入力系列**から作ります。

これにより、系列中の要素同士の関係を扱えます。

Self-Attentionは[Transformer](/gk/transformer/)の中核技術です。

### 同じ系列か、別の系列か

<table class="study-comparison study-comparison--stack" role="table" aria-label="Attentionの種類とQuery、Key・Valueの由来">
  <thead role="rowgroup">
    <tr role="row"><th id="gk-attention-origin-c0" scope="col" role="columnheader">種類</th><th id="gk-attention-origin-c1" scope="col" role="columnheader">Queryの由来</th><th id="gk-attention-origin-c2" scope="col" role="columnheader">Key・Valueの由来</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="gk-attention-origin-r0" scope="row" role="rowheader" headers="gk-attention-origin-c0">Self-Attention</th><td role="cell" headers="gk-attention-origin-r0 gk-attention-origin-c1"><span class="study-comparison__label" aria-hidden="true">Queryの由来</span>同じ系列の各位置</td><td role="cell" headers="gk-attention-origin-r0 gk-attention-origin-c2"><span class="study-comparison__label" aria-hidden="true">Key・Valueの由来</span>同じ系列の各位置</td></tr>
    <tr role="row"><th id="gk-attention-origin-r1" scope="row" role="rowheader" headers="gk-attention-origin-c0">Encoder-Decoder Attention（Cross-Attention）</th><td role="cell" headers="gk-attention-origin-r1 gk-attention-origin-c1"><span class="study-comparison__label" aria-hidden="true">Queryの由来</span>Decoder側の表現</td><td role="cell" headers="gk-attention-origin-r1 gk-attention-origin-c2"><span class="study-comparison__label" aria-hidden="true">Key・Valueの由来</span>Encoder側の出力</td></tr>
  </tbody>
</table>

Q・K・Vの役割は共通でも、情報の出所は異なります。Attention全体をSelf-Attentionの別名とは考えません。

### 参照範囲はマスクに依存する

Attentionだからといって、必ず系列全体を自由に参照するわけではありません。

たとえばGPT系では、未来のトークンを参照しないように**Causal Mask**を使います。

一方、BERT系のEncoderでは、基本的に左右の文脈を利用します。

### 操作して確認：どの単語に注目する？

以下は同じ系列を参照するSelf-Attentionの例です。Queryにする単語を選ぶと、各単語への**参照重み**が変わります。数値は仕組みを理解するための例示で、実際のモデルが計算した値ではありません。

<link rel="stylesheet" href="{{ '/assets/css/gk-interactive-pilot.css' | relative_url }}">
<div class="gk-pilot" data-gk-attention>
  <label>Queryにする単語<select aria-label="Queryにする単語"><option value="0">昨日</option><option value="1">買った</option><option value="2">赤い</option><option value="3" selected>車</option></select></label>
  <div data-weights aria-label="単語ごとの参照重み"><p>昨日 5% ／ 買った 10% ／ 赤い 65% ／ 車 20%</p></div>
  <p class="gk-pilot-output" data-summary aria-live="polite">QとKから重みを求め、Vを重み付きで集約します。</p>
  <p class="gk-pilot-note">重みは合計100%。Self-Attentionでは同じ系列からQ・K・Vを作ります。マスクがあれば参照できる範囲は制限されます。</p>
</div>
<script defer src="{{ '/assets/js/gk-attention-demo.js' | relative_url }}"></script>

## いつ使う？（得意・不得意）

Attentionは、

- 機械翻訳
- 文章理解
- 文章生成
- 画像認識
- マルチモーダル

など幅広く使われます。

長距離の関係を直接参照しやすい一方、標準的なSelf-Attentionでは系列長が大きくなると計算量・メモリ使用量が増えやすくなります。

## G検定ひっかけポイント

### Attention＝RNN？

❌ AttentionはRNNの一種  
⭕ **RNNと組み合わせることもできる独立した仕組み**

### Attention＝必ず全情報を見る？

❌ 常に未来を含む系列全体を参照する  
⭕ **マスクによって参照できる範囲を制限できる**

### Q / K / V

- Q → 何を探すか
- K → 何を持っているか
- V → 実際に取り出す情報

### Self-Attention

❌ 別の系列だけを参照する仕組み  
⭕ **同じ系列内の要素同士の関係を扱う**

## まとめ（試験直前用）

- Attention＝**情報への注目度を重み付け**
- QとKから重みを計算
- Vを重み付きで集約
- Self-Attention＝同じ系列内の関係
- Transformerの中核技術
- **参照範囲はマスク・構造に依存する**

## 参考資料（原論文）

- [Neural Machine Translation by Jointly Learning to Align and Translate｜arXiv](https://arxiv.org/abs/1409.0473)
  - Bahdanau・Cho・Bengioによる初期の代表的なAttention論文です。出力時に入力系列の関連部分へ重みを付ける仕組みを提案しています。
- [Attention Is All You Need｜NeurIPS](https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html)
  - Vaswaniら（2017）。Query・Key・Valueを用いるScaled Dot-Product AttentionとMulti-Head Attentionを中核にTransformerを提案しています。

{% include gk_article_footer.html %}
