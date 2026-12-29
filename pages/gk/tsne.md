---
layout: page
title: t-SNEとは？高次元データを可視化する次元削減手法【G検定】
description: "t-SNEを、高次元空間の近傍関係を低次元で表現することを重視した非線形次元削減手法として整理します。クラスタ間距離や軸の意味を過度に解釈しないこと、PCA・MDS・UMAPとの違いをG検定向けに確認します。"
permalink: /gk/tsne/
tags: [gk, unsupervised_learning]
gk_section: 機械学習の概要/代表的な手法/教師なし学習/次元削減
gk_order: 5
last_modified_at: 2026-12-30
---

## まず結論

**t-SNE（t-distributed Stochastic Neighbor Embedding）**は、高次元データの**近傍関係（局所構造）を低次元で表現することを重視した非線形次元削減手法**です。

正解ラベルを使わず、似た特徴を持つデータを2次元・3次元で可視化する教師なし学習の手法です。

G検定では、**分散最大化ではなく、近傍関係を確率として表現し、低次元でもなるべく保つ**という点で判断します。

## 直感的な説明

手書き数字の画像を考えてみましょう。8×8ピクセルの画像1枚は、64個の明るさの値を持つ64次元のデータです。64本の軸を持つグラフを描くのは難しいため、t-SNEで2次元に配置します。

- 入力：1枚の数字画像を64個の特徴量で表したデータ
- 処理：特徴が似た画像どうしの近傍関係をなるべく保つ
- 出力：各画像を1点で表す2次元の散布図

t-SNEは、高次元空間で「ご近所だった点」が、低次元でもなるべくご近所になるような地図づくりです。ただし、地図上で離れた点群同士の距離が、元空間でも同じ比率になるとは限りません。

## 定義・仕組み

### 近さを確率で表し、配置を調整する

t-SNEは、次の流れで点の配置を求めます。

1. **高次元空間**：点同士の近さをガウス分布（正規分布）に基づく確率として表す。近いデータほど大きな類似度を持つ。
2. **低次元空間**：仮の点の配置から、自由度1のt分布に基づく類似度を求める。
3. **最適化**：2つの確率分布の違いが小さくなるように、低次元空間の点の位置を繰り返し調整する。

この分布の違いを測る指標が、[KLダイバージェンス](/gk/kl-divergence/)です。高次元側の近傍関係の分布を $P$、低次元側の分布を $Q$ とすると、目的は $D_{\mathrm{KL}}(P\parallel Q)$ を小さくすることです。

### なぜt分布を使う？

高次元空間での距離関係をそのまま少ない次元に表そうとすると、多くの点が狭い範囲に押し込まれることがあります（crowding problem）。

t分布は正規分布よりも裾が厚いため、低次元空間で同じ小さな類似度を表すために、正規分布よりも大きな距離を取れます。関連の薄い点を離して配置しやすくなります。これがt-SNEの「t」の由来です。

ただし、t分布を使えばすべての距離関係が正確に保存されるという意味ではありません。

### Perplexityとは？

**Perplexity（パープレキシティ）**は、各点の近傍をどの程度の範囲で考慮するかに関係する設定です。

- 小さい値：より狭い範囲の近傍関係を重視
- 大きい値：より広い範囲の近傍関係を考慮

Perplexityはクラスタ数の指定ではなく、最適な値はデータによって異なります。初期配置や乱数、反復回数も結果に影響し得ます。

### 触って覚える：PCAとt-SNEの比較

同じ手書き数字（0・1・8）の画像120枚を、2次元の散布図に配置して比べます。比較する手法は次の2つです。

- **PCA（主成分分析）**：データ全体のばらつき（分散）が大きい方向を使って、64次元から2次元へ写します。
- **t-SNE**：画像どうしの近傍関係をもとに2次元へ配置します。Perplexityの値によって、重視する近傍の範囲が変わります。

散布図の点1つが画像1枚です。色と形は元の数字（0・1・8）を表します。PCAの2軸は第1・第2主成分、t-SNEの2軸は配置上の座標であり、個別のピクセルの明るさではありません。

**試してみよう：** まず「PCA」を選び、数字1と8の点が混じる部分を探します。次に「t-SNE（perplexity = 30）」に切り替え、同じ数字の点の集まり方を見ます。最後に5と50で、まとまり方がどう変わるか比べましょう。

<div id="gk-tsne-demo" style="border:1px solid #cbd5e1;border-radius:12px;padding:12px;margin:16px 0 24px;max-width:620px;box-sizing:border-box;background:#f8fafc;color:#172b4d;">
  <label for="gk-tsne-method" style="display:block;font-weight:bold;margin-bottom:5px;">表示する次元削減手法</label>
  <select id="gk-tsne-method" disabled style="display:block;width:100%;max-width:100%;box-sizing:border-box;min-height:44px;padding:7px;font:inherit;color:#172b4d;background:#fff;border:1px solid #94a3b8;border-radius:6px;">
    <option value="pca">PCA</option>
    <option value="5">t-SNE（perplexity = 5）</option>
    <option value="30" selected>t-SNE（perplexity = 30）</option>
    <option value="50">t-SNE（perplexity = 50）</option>
  </select>
  <div aria-live="polite" aria-atomic="true" style="margin:10px 0;">
    <p id="gk-tsne-caption" style="margin:0 0 4px;font-weight:bold;">t-SNE：近傍関係を重視（perplexity = 30）</p>
    <p id="gk-tsne-observation" style="margin:0;"><strong>見るポイント：</strong><span id="gk-tsne-hint">近傍の範囲を5より広く考慮した結果です。青い丸（0）は左上にまとまり、1と8の点は右下で一部混じっています。</span></p>
  </div>
  <svg id="gk-tsne-plot" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 232" role="img" aria-labelledby="gk-tsne-plot-title gk-tsne-plot-desc" style="display:block;width:100%;height:auto;background:#fff;border:1px solid #cbd5e1;border-radius:6px;box-sizing:border-box;">
    <title id="gk-tsne-plot-title">t-SNEの散布図（perplexity 30）</title>
    <desc id="gk-tsne-plot-desc">数字0、1、8の画像各40点の実際の次元削減結果。丸が0、四角が1、三角が8。座標の絶対値は比較しない。</desc>
    <rect x="12" y="12" width="296" height="208" rx="3" fill="#ffffff" stroke="#dbe3ec"/>
    <g id="gk-tsne-points">
      <circle cx="97" cy="43" r="3.7" fill="#1d70a2"/>
      <circle cx="117" cy="49" r="3.7" fill="#1d70a2"/>
      <circle cx="121" cy="60" r="3.7" fill="#1d70a2"/>
      <circle cx="93" cy="60" r="3.7" fill="#1d70a2"/>
      <circle cx="136" cy="54" r="3.7" fill="#1d70a2"/>
      <circle cx="111" cy="43" r="3.7" fill="#1d70a2"/>
      <circle cx="116" cy="39" r="3.7" fill="#1d70a2"/>
      <circle cx="133" cy="49" r="3.7" fill="#1d70a2"/>
      <circle cx="123" cy="55" r="3.7" fill="#1d70a2"/>
      <circle cx="100" cy="42" r="3.7" fill="#1d70a2"/>
      <circle cx="115" cy="30" r="3.7" fill="#1d70a2"/>
      <circle cx="128" cy="61" r="3.7" fill="#1d70a2"/>
      <circle cx="92" cy="53" r="3.7" fill="#1d70a2"/>
      <circle cx="129" cy="47" r="3.7" fill="#1d70a2"/>
      <circle cx="108" cy="53" r="3.7" fill="#1d70a2"/>
      <circle cx="132" cy="63" r="3.7" fill="#1d70a2"/>
      <circle cx="125" cy="42" r="3.7" fill="#1d70a2"/>
      <circle cx="102" cy="45" r="3.7" fill="#1d70a2"/>
      <circle cx="133" cy="69" r="3.7" fill="#1d70a2"/>
      <circle cx="128" cy="69" r="3.7" fill="#1d70a2"/>
      <circle cx="109" cy="48" r="3.7" fill="#1d70a2"/>
      <circle cx="105" cy="29" r="3.7" fill="#1d70a2"/>
      <circle cx="108" cy="62" r="3.7" fill="#1d70a2"/>
      <circle cx="96" cy="53" r="3.7" fill="#1d70a2"/>
      <circle cx="109" cy="27" r="3.7" fill="#1d70a2"/>
      <circle cx="115" cy="42" r="3.7" fill="#1d70a2"/>
      <circle cx="119" cy="26" r="3.7" fill="#1d70a2"/>
      <circle cx="97" cy="30" r="3.7" fill="#1d70a2"/>
      <circle cx="85" cy="45" r="3.7" fill="#1d70a2"/>
      <circle cx="134" cy="57" r="3.7" fill="#1d70a2"/>
      <circle cx="126" cy="31" r="3.7" fill="#1d70a2"/>
      <circle cx="102" cy="57" r="3.7" fill="#1d70a2"/>
      <circle cx="105" cy="44" r="3.7" fill="#1d70a2"/>
      <circle cx="88" cy="43" r="3.7" fill="#1d70a2"/>
      <circle cx="107" cy="38" r="3.7" fill="#1d70a2"/>
      <circle cx="112" cy="35" r="3.7" fill="#1d70a2"/>
      <circle cx="94" cy="44" r="3.7" fill="#1d70a2"/>
      <circle cx="85" cy="48" r="3.7" fill="#1d70a2"/>
      <circle cx="98" cy="61" r="3.7" fill="#1d70a2"/>
      <circle cx="120" cy="44" r="3.7" fill="#1d70a2"/>
      <rect x="208.5" y="161.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="217.5" y="202.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="175.5" y="175.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="180.5" y="192.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="223.5" y="144.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="226.5" y="146.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="160.5" y="185.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="178.5" y="173.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="230.5" y="130.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="187.5" y="177.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="178.5" y="175.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="231.5" y="129.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="188.5" y="174.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="163.5" y="178.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="218.5" y="152.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="170.5" y="192.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="219.5" y="198.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="219.5" y="137.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="157.5" y="175.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="215.5" y="147.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="192.5" y="173.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="222.5" y="194.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="205.5" y="164.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="228.5" y="134.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="164.5" y="192.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="217.5" y="192.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="170.5" y="181.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="184.5" y="172.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="185.5" y="179.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="222.5" y="190.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="220.5" y="133.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="222.5" y="190.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="167.5" y="188.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="220.5" y="197.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="164.5" y="190.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="224.5" y="143.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="222.5" y="139.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="194.5" y="178.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="159.5" y="176.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <rect x="194.5" y="174.5" width="7" height="7" rx=".5" fill="#a64d00"/>
      <path d="M146 137.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M189 117.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M159 150.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M137 143.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M169 136.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M154 126.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M170 128.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M181 161.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M221 151.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M160 115.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M151 152.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M188 131.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M149 122.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M159 139.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M162 123.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M158 122.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M146 155.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M179 142.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M186 136.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M156 148.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M169 167.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M165 153.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M194 123.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M196 122.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M146 167.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M136 152.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M146 172.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M195 122.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M160 109.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M150 166.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M158 140.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M166 151.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M148 117.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M167 145.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M144 155.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M166 114.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M174 133.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M187 129.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M187 187.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
      <path d="M168 136.4l4.2 7.8h-8.4z" fill="#6b49a2"/>
    </g>
  </svg>
  <p style="display:flex;flex-wrap:wrap;gap:6px 16px;margin:8px 0;"><span style="color:#1d70a2;">● 数字0</span><span style="color:#a64d00;">■ 数字1</span><span style="color:#6b49a2;">▲ 数字8</span></p>
  <p style="margin:0;">各図は個別に表示倍率を調整しています。点群間の距離や大きさを数値で比べたり、見た目だけで分類精度や最適なPerplexityを判断したりしないでください。</p>
  <noscript><p>JavaScriptが無効な場合は、perplexity = 30 の散布図を表示します。</p></noscript>
</div>
<script src="{{ '/assets/js/gk-tsne-demo.js' | relative_url }}" defer></script>

この教材は、scikit-learnの手書き数字データから0・1・8を各40件（合計120件）抽出し、同じ入力データでPCAとt-SNEを事前計算した結果です。数字のラベルは計算には使わず、結果の色・形の区別にのみ使用しています。選択すると計算済みの図が切り替わり、点の数や元の画像は変わりません。

**ここから分かること：** PCAとt-SNEでは配置を決める基準が異なります。さらにt-SNEはPerplexityによって配置が変化します。数字がまとまって見えても、t-SNEが数字を分類したわけではありません。

## いつ使う？（得意・不得意）

### 向いている場面

- 画像認識モデルから得た高次元特徴量の可視化
- 文書や単語の埋め込み表現の近傍構造を観察
- クラスタらしいまとまりや外れた点を探索的に確認

### 注意点：散布図から分からないこと

- **クラスタ間距離**：点群が離れていても、元空間で同じ比率の距離があるとは限らない。
- **クラスタの大きさ・密度**：可視化結果の面積や密度が、元データの分散・密度と一致するとは限らない。
- **座標軸**：PCAの主成分のような特定方向の意味はなく、横軸・縦軸に元の特徴量としての意味を求めない。
- **分類・クラスタリング**：点のまとまりは探索の手掛かりだが、t-SNE自体は分類器でもクラスタ数を決定する手法でもない。
- **新しいデータ**：通常のt-SNEは対象の点全体を最適化するため、PCAのような単純な固定線形写像を学習しない。

## G検定ひっかけポイント

### PCA・MDS・t-SNE・UMAPの違い

いずれも次元削減や可視化に使われますが、主に何を保とうとするかで区別します。

<table class="study-comparison study-comparison--stack" role="table" aria-label="PCA・MDS・t-SNE・UMAPの比較">
  <thead role="rowgroup">
    <tr role="row">
      <th role="columnheader" scope="col" id="gk-tsne-compare-method">手法</th>
      <th role="columnheader" scope="col" id="gk-tsne-compare-focus">重視する情報</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-tsne-compare-r0" headers="gk-tsne-compare-method"><a href="/gk/pca/">PCA（主成分分析）</a></th>
      <td role="cell" headers="gk-tsne-compare-r0 gk-tsne-compare-focus"><span class="study-comparison__label" aria-hidden="true">重視する情報</span>分散が大きい方向への線形射影</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-tsne-compare-r1" headers="gk-tsne-compare-method"><a href="/gk/mds/">MDS（多次元尺度構成法）</a></th>
      <td role="cell" headers="gk-tsne-compare-r1 gk-tsne-compare-focus"><span class="study-comparison__label" aria-hidden="true">重視する情報</span>距離・非類似度の関係</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-tsne-compare-r2" headers="gk-tsne-compare-method">t-SNE</th>
      <td role="cell" headers="gk-tsne-compare-r2 gk-tsne-compare-focus"><span class="study-comparison__label" aria-hidden="true">重視する情報</span>近傍関係を表す確率分布（非線形）</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-tsne-compare-r3" headers="gk-tsne-compare-method"><a href="/gk/umap/">UMAP</a></th>
      <td role="cell" headers="gk-tsne-compare-r3 gk-tsne-compare-focus"><span class="study-comparison__label" aria-hidden="true">重視する情報</span>近傍グラフ・多様体構造（非線形）</td>
    </tr>
  </tbody>
</table>

t-SNEとUMAPはいずれも近傍構造を重視します。UMAPは大域的な関係も反映しやすいとされますが、どちらも元の全距離を正確に保つとは限りません。

### 正誤を切る判断基準

- 「分散が最大になる方向を求める」→ PCA
- 「高次元と低次元の近傍確率の違いを小さくする」→ t-SNE
- 「近傍グラフ・多様体」→ UMAP
- 「離れたクラスタほど必ず元空間でも遠い」→ 誤り
- 「正解ラベルを用いて分類する」→ 通常のt-SNEではない

## まとめ（試験直前用）

- t-SNE＝**局所構造重視の非線形次元削減**
- 高次元側は正規分布、低次元側はt分布を利用
- KLダイバージェンスを小さくするように配置を調整
- Perplexityは近傍範囲に関係し、クラスタ数ではない
- クラスタ間距離・密度・座標軸をそのまま解釈しない

## 参考資料（原論文・公式資料）

- [Visualizing Data using t-SNE｜JMLR](https://www.jmlr.org/papers/v9/vandermaaten08a.html)
  - van der Maaten・Hinton（2008）による原論文。高次元と低次元の類似度分布、KLダイバージェンスによる最適化、t分布による混雑問題の緩和を説明しています。
- [TSNE｜scikit-learn公式ドキュメント](https://scikit-learn.org/stable/modules/generated/sklearn.manifold.TSNE.html)
  - Perplexityや初期値によって結果が変わり得ることを確認できます。
- [How to Use t-SNE Effectively｜Distill](https://distill.pub/2016/misread-tsne/)
  - クラスタの大きさ・距離をそのまま解釈できない理由を、具体的な実験例で確認できます。

{% include gk_article_footer.html %}
