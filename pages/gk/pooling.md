---
layout: page
title: プーリングとは？Max Pooling・Average Poolingの役割【G検定】
description: "プーリングを、特徴マップの局所領域を最大値や平均値で要約し、空間サイズを縮小する固定処理として整理します。Max Pooling・Average Poolingの違い、位置変化への感度を弱める効果、ストライド畳み込みとの違いをG検定向けに確認します。"
permalink: /gk/pooling/
tags: [gk, neural_network, cnn, pooling]
gk_section: ディープラーニングの要素技術/ネットワークの構成要素
gk_order: 3
last_modified_at: 2026-12-03
---

## まず結論

**プーリング（Pooling）**は、特徴マップの局所領域を代表値でまとめ、**空間サイズを縮小する処理**です。

代表例は、

- Max Pooling → 最大値
- Average Pooling → 平均値

です。

通常、学習可能な重みを持たない固定処理として使われます。

## 直感的な説明

細かな位置情報を少し捨てて、局所領域の特徴をまとめるイメージです。

たとえば2×2領域を1値にすると、

- Max Pooling → 最も大きい値
- Average Pooling → 4値の平均

を残します。

## 定義・仕組み

### Max Pooling

局所領域の最大値を出力します。

例えば、2、3、5、1の4つの値から最大値の5を取り出します。

<figure style="margin:1rem 0;">
  <svg viewBox="0 0 300 116" role="img" aria-labelledby="pool-max-title" style="display:block;width:100%;height:auto;max-width:360px;margin:auto;">
    <title id="pool-max-title">入力2、3、5、1の最大値は5</title>
    <g font-family="sans-serif" text-anchor="middle">
      <text x="58" y="14" font-size="13" fill="currentColor">入力（2×2）</text>
      <rect x="15" y="23" width="40" height="40" rx="4" fill="#f1f5f9" stroke="#8797a6" stroke-width="1"/>
      <text x="35" y="49" font-size="20" fill="#173b55">2</text>
      <rect x="59" y="23" width="40" height="40" rx="4" fill="#f1f5f9" stroke="#8797a6" stroke-width="1"/>
      <text x="79" y="49" font-size="20" fill="#173b55">3</text>
      <rect x="15" y="67" width="40" height="40" rx="4" fill="#dcebf7" stroke="#23658c" stroke-width="2.5"/>
      <text x="35" y="93" font-size="20" fill="#173b55">5</text>
      <rect x="59" y="67" width="40" height="40" rx="4" fill="#f1f5f9" stroke="#8797a6" stroke-width="1"/>
      <text x="79" y="93" font-size="20" fill="#173b55">1</text>
      <path d="M111 65 H174 M165 57 L174 65 L165 73" fill="none" stroke="#64748b" stroke-width="2"/>
      <text x="143" y="46" font-size="12" fill="currentColor">最大</text>
      <text x="237" y="25" font-size="13" fill="currentColor">出力（1×1）</text>
      <rect x="197" y="35" width="80" height="60" rx="6" fill="#14598b"/>
      <text x="237" y="73" font-size="23" font-weight="700" fill="#fff">5</text>
    </g>
  </svg>
  <figcaption style="text-align:center;font-size:.9rem;">最大値5を選ぶ</figcaption>
</figure>

強く反応した特徴を残す代表的な方法です。

### Average Pooling

局所領域の平均値を出力します。

同じ4つの値を使うと、平均値は2.75になります。

<figure style="margin:1rem 0;">
  <svg viewBox="0 0 300 116" role="img" aria-labelledby="pool-avg-title" style="display:block;width:100%;height:auto;max-width:360px;margin:auto;">
    <title id="pool-avg-title">入力2、3、5、1の平均値は2.75</title>
    <g font-family="sans-serif" text-anchor="middle">
      <text x="58" y="14" font-size="13" fill="currentColor">入力（2×2）</text>
      <rect x="15" y="23" width="40" height="40" rx="4" fill="#dcebf7" stroke="#23658c" stroke-width="1"/>
      <text x="35" y="49" font-size="20" fill="#173b55">2</text>
      <rect x="59" y="23" width="40" height="40" rx="4" fill="#dcebf7" stroke="#23658c" stroke-width="1"/>
      <text x="79" y="49" font-size="20" fill="#173b55">3</text>
      <rect x="15" y="67" width="40" height="40" rx="4" fill="#dcebf7" stroke="#23658c" stroke-width="1"/>
      <text x="35" y="93" font-size="20" fill="#173b55">5</text>
      <rect x="59" y="67" width="40" height="40" rx="4" fill="#dcebf7" stroke="#23658c" stroke-width="1"/>
      <text x="79" y="93" font-size="20" fill="#173b55">1</text>
      <path d="M111 65 H174 M165 57 L174 65 L165 73" fill="none" stroke="#64748b" stroke-width="2"/>
      <text x="143" y="46" font-size="12" fill="currentColor">平均</text>
      <text x="237" y="25" font-size="13" fill="currentColor">出力（1×1）</text>
      <rect x="197" y="35" width="80" height="60" rx="6" fill="#14598b"/>
      <text x="237" y="73" font-size="23" font-weight="700" fill="#fff">2.75</text>
    </g>
  </svg>
  <figcaption style="text-align:center;font-size:.9rem;">4つすべての値から平均を求める</figcaption>
</figure>

$$
\frac{2+3+5+1}{4}=2.75
$$

領域全体の平均的な反応を残します。

### 空間サイズ

カーネルサイズとストライドによって、出力の高さ・幅が小さくなることがあります。

その結果、

- 後段の計算量を減らす
- 細かな位置変化への感度を弱める

効果が得られます。

ただし、

> **プーリングを入れると完全な平行移動不変性が得られる**

とは言いません。

小さな位置変化に対して表現が変わりにくくなる場合がある、と整理します。

### 触って覚える：最大値と平均値を比較する

4 × 4の特徴マップを、2 × 2の窓でまとめます。ストライド（窓を動かす間隔）は2、パディングはなしとします。重ならない4領域から1値ずつ取り出すので、出力は2 × 2です。

まず「プーリング方式」をAverage Poolingに切り替え、同じ領域から取り出す値がどう変わるかを見てください。「確認する領域」で計算の内訳も比較できます。

<link rel="stylesheet" href="{{ '/assets/css/gk-interactive-pilot.css' | relative_url }}">
<link rel="stylesheet" href="{{ '/assets/css/gk-pooling-visualizer.css' | relative_url }}">
<div class="gk-pilot" id="gk-pooling-demo" data-gk-pooling>
  <label for="gk-pool-mode">プーリング方式
    <select id="gk-pool-mode" disabled><option value="max">Max Pooling（最大値）</option><option value="avg">Average Pooling（平均値）</option></select>
  </label>
  <label for="gk-pool-region">確認する領域
    <select id="gk-pool-region" disabled><option value="0">左上</option><option value="1">右上</option><option value="2">左下</option><option value="3">右下</option></select>
  </label>
  <figure class="gk-pool-figure">
    <svg viewBox="0 0 280 286" width="280" height="286" role="img" aria-labelledby="gk-pool-title gk-pool-desc">
      <title id="gk-pool-title">入力領域と出力値の対応</title>
      <desc id="gk-pool-desc">入力4行4列。最大値による出力は7、8、8、7。左上の領域を選択中。</desc>
      <g font-size="14" text-anchor="middle" fill="#263746">
        <text x="140" y="18" font-weight="700">入力（4 × 4）</text>
        <g data-pool-input="0" data-region="0" data-value="1"><rect x="65" y="29" width="36" height="32" rx="3" fill="#e2eefb" stroke="#94a3b8"/><text x="83" y="50">1</text></g>
        <g data-pool-input="1" data-region="0" data-value="3"><rect x="103" y="29" width="36" height="32" rx="3" fill="#e2eefb" stroke="#94a3b8"/><text x="121" y="50">3</text></g>
        <g data-pool-input="2" data-region="1" data-value="2"><rect x="141" y="29" width="36" height="32" rx="3" fill="#e2f2e9" stroke="#94a3b8"/><text x="159" y="50">2</text></g>
        <g data-pool-input="3" data-region="1" data-value="4"><rect x="179" y="29" width="36" height="32" rx="3" fill="#e2f2e9" stroke="#94a3b8"/><text x="197" y="50">4</text></g>
        <g data-pool-input="4" data-region="0" data-value="5"><rect x="65" y="63" width="36" height="32" rx="3" fill="#e2eefb" stroke="#94a3b8"/><text x="83" y="84">5</text></g>
        <g data-pool-input="5" data-region="0" data-value="7"><rect x="103" y="63" width="36" height="32" rx="3" fill="#e2eefb" stroke="#94a3b8"/><text x="121" y="84" font-weight="700">7</text></g>
        <g data-pool-input="6" data-region="1" data-value="6"><rect x="141" y="63" width="36" height="32" rx="3" fill="#e2f2e9" stroke="#94a3b8"/><text x="159" y="84">6</text></g>
        <g data-pool-input="7" data-region="1" data-value="8"><rect x="179" y="63" width="36" height="32" rx="3" fill="#e2f2e9" stroke="#94a3b8"/><text x="197" y="84">8</text></g>
        <g data-pool-input="8" data-region="2" data-value="2"><rect x="65" y="97" width="36" height="32" rx="3" fill="#fff0ce" stroke="#94a3b8"/><text x="83" y="118">2</text></g>
        <g data-pool-input="9" data-region="2" data-value="4"><rect x="103" y="97" width="36" height="32" rx="3" fill="#fff0ce" stroke="#94a3b8"/><text x="121" y="118">4</text></g>
        <g data-pool-input="10" data-region="3" data-value="1"><rect x="141" y="97" width="36" height="32" rx="3" fill="#eee6f5" stroke="#94a3b8"/><text x="159" y="118">1</text></g>
        <g data-pool-input="11" data-region="3" data-value="3"><rect x="179" y="97" width="36" height="32" rx="3" fill="#eee6f5" stroke="#94a3b8"/><text x="197" y="118">3</text></g>
        <g data-pool-input="12" data-region="2" data-value="6"><rect x="65" y="131" width="36" height="32" rx="3" fill="#fff0ce" stroke="#94a3b8"/><text x="83" y="152">6</text></g>
        <g data-pool-input="13" data-region="2" data-value="8"><rect x="103" y="131" width="36" height="32" rx="3" fill="#fff0ce" stroke="#94a3b8"/><text x="121" y="152">8</text></g>
        <g data-pool-input="14" data-region="3" data-value="5"><rect x="141" y="131" width="36" height="32" rx="3" fill="#eee6f5" stroke="#94a3b8"/><text x="159" y="152">5</text></g>
        <g data-pool-input="15" data-region="3" data-value="7"><rect x="179" y="131" width="36" height="32" rx="3" fill="#eee6f5" stroke="#94a3b8"/><text x="197" y="152">7</text></g>
        <rect id="gk-pool-window" x="62" y="26" width="80" height="72" rx="5" fill="none" stroke="#94601e" stroke-width="2.5"/>
        <path d="M140 168 V190 M135 184 L140 190 L145 184" fill="none" stroke="#475569" stroke-width="1.8"/>
        <text x="140" y="207" font-weight="700">出力（2 × 2）</text>
        <g data-pool-output="0"><rect x="101" y="216" width="38" height="30" rx="3" fill="#e2eefb" stroke="#94601e" stroke-width="2.5"/><text x="120" y="236" font-weight="700">7</text></g>
        <g data-pool-output="1"><rect x="141" y="216" width="38" height="30" rx="3" fill="#e2f2e9" stroke="#94a3b8" stroke-width="1"/><text x="160" y="236" font-weight="700">8</text></g>
        <g data-pool-output="2"><rect x="101" y="248" width="38" height="30" rx="3" fill="#fff0ce" stroke="#94a3b8" stroke-width="1"/><text x="120" y="268" font-weight="700">8</text></g>
        <g data-pool-output="3"><rect x="141" y="248" width="38" height="30" rx="3" fill="#eee6f5" stroke="#94a3b8" stroke-width="1"/><text x="160" y="268" font-weight="700">7</text></g>
      </g>
    </svg>
    <figcaption>同じ色の入力領域と出力マスが対応します。太い茶色の枠は確認中の領域です。</figcaption>
  </figure>
  <div class="gk-pool-calculation" aria-live="polite">
    <strong id="gk-pool-selected">左上の領域：最大値</strong>
    <p id="gk-pool-calc">max(1, 3, 5, 7) = 7</p>
    <p id="gk-pool-summary">出力（上段・下段）：7, 8 ／ 8, 7</p>
  </div>
  <button type="button" id="gk-pool-reset" disabled>最初の設定に戻す</button>
</div>
<script defer src="{{ '/assets/js/gk-pooling-visualizer.js' | relative_url }}"></script>

この例では、Max Poolingの出力は上段が7、8、下段が8、7です。Average Poolingでは上段が4、5、下段が5、4になります。どちらも4 × 4から2 × 2へ縮小しますが、残す情報が異なります。

**見るポイント：** Max Poolingは強い反応、Average Poolingは領域全体の平均的な反応を残します。どちらも、この例では学習によって重みを更新する処理ではありません。

## いつ使う？（得意・不得意）

CNNで空間サイズを縮小したい場合に使われます。

一方、現在のCNNでは、

- ストライド付き畳み込み
- Global Average Pooling

など別の縮小方法も使われます。

したがって、

> Max PoolingがすべてのCNNで必須

ではありません。

## G検定ひっかけポイント

### プーリング＝学習する層？

❌ 通常のMax/Average Poolingに学習パラメータがある  
⭕ **代表的には固定処理**

### 完全な不変性？

❌ 位置がどれだけ変わっても出力が同じ  
⭕ **小さな位置変化への感度を弱めることがある**

### MaxとAverage

- 最大値 → Max Pooling
- 平均値 → Average Pooling

## まとめ（試験直前用）

- Pooling＝**局所領域を要約**
- Max＝最大値
- Average＝平均値
- 空間サイズ縮小に利用
- 通常は学習パラメータを持たない
- 完全な平行移動不変性とは言わない
- Max Poolingは必須ではない

{% include gk_article_footer.html %}
