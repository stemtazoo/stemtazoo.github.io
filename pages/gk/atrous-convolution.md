---
layout: page
title: Atrous（Dilated）Convolutionとは？受容野を広げる仕組み【G検定】
description: "Dilated Convolution（Atrous Convolution・拡張畳み込み）は、カーネル要素の間隔を広げ、同じ重み数で受容野を広げる手法です。3×3カーネルの例でdilation・padding・strideと出力サイズの関係を整理し、DeepLab・ASPPやプーリング、転置畳み込みとの違いをG検定向けに解説します。"
permalink: /gk/atrous-convolution/
tags: [gk, cnn, image_recognition]
gk_section: ディープラーニングの要素技術/ネットワークの構成要素
gk_order: 5
last_modified_at: 2026-12-07
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/atrous-convolution.png"
  width: 1200
  height: 630
  alt: "通常畳み込みでは隣り合う9点を参照し、受容野は3×3。拡張畳み込みでは1マスおきに9点を参照し、受容野は5×5。"
---

## まず結論

Dilated Convolutionとは、**畳み込みカーネルの要素間にすき間を設け、同じカーネルサイズで受容野を広げる手法**です。ストライドを1にし、適切なパディングを設定すれば、特徴マップの空間解像度も維持できます。

**Atrous Convolution、拡張畳み込み、空洞畳み込み**も、基本的には同じ手法を指します。

<table class="study-comparison study-comparison--stack" role="table" aria-label="拡張畳み込みの判断ポイント">
  <thead role="rowgroup">
    <tr role="row"><th id="atrous-summary-aspect" scope="col" role="columnheader">観点</th><th id="atrous-summary-point" scope="col" role="columnheader">判断ポイント</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="atrous-summary-row-1" scope="row" role="rowheader" headers="atrous-summary-aspect">何を変える？</th><td role="cell" headers="atrous-summary-row-1 atrous-summary-point"><span class="study-comparison__label" aria-hidden="true">判断ポイント</span>カーネル要素を配置する間隔</td></tr>
    <tr role="row"><th id="atrous-summary-row-2" scope="row" role="rowheader" headers="atrous-summary-aspect">何が広がる？</th><td role="cell" headers="atrous-summary-row-2 atrous-summary-point"><span class="study-comparison__label" aria-hidden="true">判断ポイント</span>受容野</td></tr>
    <tr role="row"><th id="atrous-summary-row-3" scope="row" role="rowheader" headers="atrous-summary-aspect">何を保ちやすい？</th><td role="cell" headers="atrous-summary-row-3 atrous-summary-point"><span class="study-comparison__label" aria-hidden="true">判断ポイント</span>特徴マップの空間解像度</td></tr>
    <tr role="row"><th id="atrous-summary-row-4" scope="row" role="rowheader" headers="atrous-summary-aspect">代表的な用途</th><td role="cell" headers="atrous-summary-row-4 atrous-summary-point"><span class="study-comparison__label" aria-hidden="true">判断ポイント</span>セマンティックセグメンテーション</td></tr>
    <tr role="row"><th id="atrous-summary-row-5" scope="row" role="rowheader" headers="atrous-summary-aspect">代表モデル・構造</th><td role="cell" headers="atrous-summary-row-5 atrous-summary-point"><span class="study-comparison__label" aria-hidden="true">判断ポイント</span>DeepLab、ASPP</td></tr>
  </tbody>
</table>

G検定では、**「解像度を下げずに受容野を広げる」**という説明を手がかりにします。

<figure class="gk-eyecatch" style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/atrous-convolution.png" width="1200" height="630" alt="通常畳み込みでは隣り合う9点を参照し、受容野は3×3。拡張畳み込みでは1マスおきに9点を参照し、受容野は5×5。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

通常の3×3畳み込みは、隣り合う9個の位置を見ます。

Dilated Convolutionでは、カーネルの間にすき間を空けます。入力・出力が各1チャネルの場合、同じ9個の重み（バイアスを除く）を使いながら、より広い範囲を確認できます。

```text
通常の畳み込み：近い範囲を連続して見る
Dilated Convolution：間隔を空けて広い範囲を見る
```

セマンティックセグメンテーションでは、画像全体の文脈と、画素ごとの細かな位置情報の両方が必要です。プーリングや大きなストライドで特徴マップを小さくしすぎると、境界の位置が粗くなります。

Dilated Convolutionは、**広い文脈を見ることと、位置情報を残すことを両立しやすい**手法です。

## 定義・仕組み

<style>
/* Only the two compact numeric tables on this article; preserve normal font size. */
table.atrous-compact-table {display:table;width:100%;max-width:100%;min-width:0;table-layout:fixed;white-space:normal;overflow-x:visible}
table.atrous-compact-table th,table.atrous-compact-table td {box-sizing:border-box;min-width:0;white-space:normal;line-break:strict;word-break:normal;overflow-wrap:anywhere;vertical-align:middle}
table.atrous-compact-table--rate thead th:first-child {width:30%}
table.atrous-compact-table--rate tbody th {text-align:center;font-weight:normal}
table.atrous-compact-table--size th,table.atrous-compact-table--size td {text-align:center}
@media(max-width:640px){
  table.atrous-compact-table th,table.atrous-compact-table td {padding:8px 4px}
}
</style>

Dilated Convolutionでは、dilation rate（拡張率）によってカーネル要素の間隔を決めます。

<table class="atrous-compact-table atrous-compact-table--rate" aria-label="拡張率と参照間隔">
  <thead>
    <tr><th id="atrous-rate-col-0" scope="col">dilation rate</th><th id="atrous-rate-col-1" scope="col">動き</th></tr>
  </thead>
  <tbody>
    <tr><th id="atrous-rate-row-0" scope="row" headers="atrous-rate-col-0">1</th><td headers="atrous-rate-row-0 atrous-rate-col-1">通常の畳み込み</td></tr>
    <tr><th id="atrous-rate-row-1" scope="row" headers="atrous-rate-col-0">2</th><td headers="atrous-rate-row-1 atrous-rate-col-1">カーネル要素の間に1マス空ける</td></tr>
    <tr><th id="atrous-rate-row-2" scope="row" headers="atrous-rate-col-0">3</th><td headers="atrous-rate-row-2 atrous-rate-col-1">カーネル要素の間に2マス空ける</td></tr>
  </tbody>
</table>

3×3カーネルの場合、dilation rateを大きくすると、チャネル数などを変えなくても、入力上で見る範囲が広がります。入力・出力が各1チャネルなら、重みの数は9個のままです（バイアスを除く）。

### 受容野とは

受容野とは、出力の1点が入力画像のどの範囲から影響を受けるかを表す考え方です。

Dilated Convolutionは、同じカーネルサイズ・チャネル構成で受容野を広げられます。ダウンサンプリングを避けられるかどうかは、ストライドとパディングの設定にもよります。

<table class="study-comparison study-comparison--stack" aria-label="受容野と解像度の手法比較" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="atrous-methods-col-0" scope="col" role="columnheader">手法</th><th id="atrous-methods-col-1" scope="col" role="columnheader">受容野</th><th id="atrous-methods-col-2" scope="col" role="columnheader">特徴マップの解像度</th><th id="atrous-methods-col-3" scope="col" role="columnheader">主な目的</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="atrous-methods-row-0" scope="row" headers="atrous-methods-col-0" role="rowheader">通常の畳み込み</th><td headers="atrous-methods-row-0 atrous-methods-col-1" role="cell"><span class="study-comparison__label" aria-hidden="true">受容野</span>カーネルや層数に応じて広がる</td><td headers="atrous-methods-row-0 atrous-methods-col-2" role="cell"><span class="study-comparison__label" aria-hidden="true">特徴マップの解像度</span>保ちやすい</td><td headers="atrous-methods-row-0 atrous-methods-col-3" role="cell"><span class="study-comparison__label" aria-hidden="true">主な目的</span>局所特徴の抽出</td></tr>
    <tr role="row"><th id="atrous-methods-row-1" scope="row" headers="atrous-methods-col-0" role="rowheader">ストライド・プーリング</th><td headers="atrous-methods-row-1 atrous-methods-col-1" role="cell"><span class="study-comparison__label" aria-hidden="true">受容野</span>広げやすい</td><td headers="atrous-methods-row-1 atrous-methods-col-2" role="cell"><span class="study-comparison__label" aria-hidden="true">特徴マップの解像度</span>下がる</td><td headers="atrous-methods-row-1 atrous-methods-col-3" role="cell"><span class="study-comparison__label" aria-hidden="true">主な目的</span>ダウンサンプリング</td></tr>
    <tr role="row"><th id="atrous-methods-row-2" scope="row" headers="atrous-methods-col-0" role="rowheader">Dilated Convolution</th><td headers="atrous-methods-row-2 atrous-methods-col-1" role="cell"><span class="study-comparison__label" aria-hidden="true">受容野</span>広げられる</td><td headers="atrous-methods-row-2 atrous-methods-col-2" role="cell"><span class="study-comparison__label" aria-hidden="true">特徴マップの解像度</span>保ちやすい</td><td headers="atrous-methods-row-2 atrous-methods-col-3" role="cell"><span class="study-comparison__label" aria-hidden="true">主な目的</span>広い文脈と位置情報の両立</td></tr>
  </tbody>
</table>

### 受容野と出力サイズは別のもの

dilation（拡張率）は参照点の間隔、stride（ストライド）はカーネルを移動する幅、padding（パディング）は入力の周囲に補うマスの数です。受容野は1つの出力が見る範囲で、出力サイズはカーネルを適用できる位置の数です。

入力を7×7、カーネルを3×3、strideを1、入力・出力を各1チャネルとします。paddingは各辺に同じ数のゼロを補う設定です。

<table class="atrous-compact-table atrous-compact-table--size" aria-label="拡張率と出力サイズの計算例">
  <thead>
    <tr><th id="atrous-size-col-0" scope="col">dilation</th><th id="atrous-size-col-1" scope="col">padding</th><th id="atrous-size-col-2" scope="col">参照範囲</th><th id="atrous-size-col-3" scope="col">出力サイズ</th></tr>
  </thead>
  <tbody>
    <tr><td headers="atrous-size-col-0">1</td><td headers="atrous-size-col-1">0</td><td headers="atrous-size-col-2">3×3</td><td headers="atrous-size-col-3">5×5</td></tr>
    <tr><td headers="atrous-size-col-0">1</td><td headers="atrous-size-col-1">1</td><td headers="atrous-size-col-2">3×3</td><td headers="atrous-size-col-3">7×7</td></tr>
    <tr><td headers="atrous-size-col-0">2</td><td headers="atrous-size-col-1">0</td><td headers="atrous-size-col-2">5×5</td><td headers="atrous-size-col-3">3×3</td></tr>
    <tr><td headers="atrous-size-col-0">2</td><td headers="atrous-size-col-1">2</td><td headers="atrous-size-col-2">5×5</td><td headers="atrous-size-col-3">7×7</td></tr>
  </tbody>
</table>

dilationが2なら、カーネルの端から端までの幅は5マスです。ただし、5×5の25点すべてではなく、間隔を空けた9点を参照します。

paddingが0なら、一辺7マスの入力上で幅5マスのカーネルを置ける位置は3か所です。paddingを2にすると一辺11マスとなり、置ける位置は7か所になります。つまり、受容野を広げたまま出力サイズを7×7に維持できます。

**dilationを大きくするだけでは、出力サイズは維持されません。** カーネルサイズとチャネル構成が同じなら重みの数は変わりませんが、全体の演算量は出力サイズなどにも依存します。

出力サイズの定義は、[PyTorch 公式ドキュメント：Conv2d](https://docs.pytorch.org/docs/stable/generated/torch.nn.Conv2d.html) のShape欄を参照できます。

### 触って覚える：拡張率と出力サイズ

まず「パディング」を2から0に変えて、参照範囲と重みの数は同じでも、出力サイズが変わることを確認しましょう。次に「次の位置」を押して、入力側の参照範囲がストライドの分だけ移動することを確認しましょう。拡張率は参照点同士の間隔、ストライドはカーネル全体の移動間隔です。設定を変えると左上の出力位置に戻ります。

<link rel="stylesheet" href="{{ '/assets/css/gk-interactive-pilot.css' | relative_url }}">
<div class="gk-pilot" data-gk-atrous-demo>
  <p>入力7×7・カーネル3×3・入出力各1チャネル（バイアスなし）</p>
  <div class="gk-atrous-controls">
    <label>拡張率（Dilation）<select data-atrous-d disabled><option value="1">1</option><option value="2" selected>2</option><option value="3">3</option></select></label>
    <label>パディング（各辺）<select data-atrous-p disabled><option value="0">0</option><option value="1">1</option><option value="2" selected>2</option><option value="3">3</option></select></label>
    <label>ストライド（Stride）<select data-atrous-s disabled><option value="1" selected>1</option><option value="2">2</option><option value="3">3</option></select></label>
  </div>
  <p class="gk-pilot-output" data-atrous-result aria-live="polite">参照範囲 5×5 ／ 出力 7×7 ／ 重み9個</p>
  <div class="gk-atrous-panels">
    <figure><figcaption>入力と選択中の参照範囲</figcaption><svg data-atrous-input viewBox="0 0 240 240" role="img" aria-label="入力と参照範囲"></svg><p>破線：参照範囲、緑：入力の参照点、橙：参照するゼロ、灰色の0：パディング</p></figure>
    <figure><figcaption>出力位置</figcaption><svg data-atrous-output viewBox="0 0 240 240" role="img" aria-label="出力位置"></svg><p>マスをクリック・タップすると参照範囲が移動します。緑の枠が選択中の出力点です。値ではなく位置を示します。</p></figure>
  </div>
  <div class="gk-atrous-position" aria-live="polite"><strong>出力位置：<span data-atrous-position>1 / 49（1行目・1列目）</span></strong><p data-atrous-offset>左上の位置から右へ0マス、下へ0マス（ストライド 1）</p></div>
  <div class="gk-atrous-actions"><button type="button" data-atrous-prev disabled>← 前の位置</button><button type="button" data-atrous-next disabled>次の位置 →</button></div>
  <p data-atrous-calc>出力の一辺：(11 − 5) ÷ 1 ＋ 1 = 7</p>
  <p data-atrous-note>選択した出力1点は入力4点とゼロ補完5点を参照します。入力と出力のサイズは同じです。</p>
  <button type="button" data-atrous-reset disabled>最初の設定に戻す</button>
  <noscript><p>JavaScriptが無効です。拡張率2、ストライド1では、パディング0で出力3×3、パディング2で7×7になります。参照範囲は5×5、重みは9個のままです。出力位置が横に1マス進むと、入力側の参照範囲はストライドの分だけ右へ移動します。</p></noscript>
</div>
<style>
[data-gk-atrous-demo] {min-width:0;overflow-wrap:anywhere}
[data-gk-atrous-demo] .gk-atrous-controls {display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,9rem),1fr));gap:.6rem;margin:.7rem 0}
[data-gk-atrous-demo] select,[data-gk-atrous-demo] button {box-sizing:border-box;min-height:44px;max-width:100%;font:inherit}
[data-gk-atrous-demo] select {width:100%;min-width:0}
[data-gk-atrous-demo] :is(select,button):focus-visible {outline:2px solid #1764a0;outline-offset:2px}
[data-gk-atrous-demo] .gk-atrous-panels {display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.75rem;margin:.7rem 0}
[data-gk-atrous-demo] figure {margin:0;min-width:0;padding:.4rem;border:1px solid #b9cbd0;border-radius:8px}
[data-gk-atrous-demo] figcaption {font-weight:700;margin-bottom:.3rem}
[data-gk-atrous-demo] svg {display:block;width:100%;height:auto;max-width:260px;margin:auto;background:#fff}
[data-gk-atrous-demo] figure p {font-size:.9em;margin:.4rem 0 0}
[data-gk-atrous-demo] [data-position]{cursor:pointer}
[data-gk-atrous-demo] .gk-atrous-position{padding:.6rem;border:1px solid #b9cbd0;border-radius:6px;margin:.6rem 0}
[data-gk-atrous-demo] .gk-atrous-position p{margin:.25rem 0 0}
[data-gk-atrous-demo] .gk-atrous-actions{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.5rem;margin:.6rem 0}
[data-gk-atrous-demo] [data-atrous-next]:not(:disabled){background:#315f68;color:#fff}
[data-gk-atrous-demo] button:disabled{opacity:.5;cursor:default}
@media(max-width:360px){[data-gk-atrous-demo] .gk-atrous-actions{grid-template-columns:1fr}}
@media(max-width:640px){[data-gk-atrous-demo] .gk-atrous-panels{grid-template-columns:minmax(0,1fr)}}
</style>
<script defer src="{{ '/assets/js/gk-atrous-demo.js' | relative_url }}"></script>

より一般的な入力・カーネルサイズでの計算は、[CNNの畳み込み層の出力サイズ](/gk/cnn-output-size/)で確認できます。

### DeepLab・ASPPとの関係

DeepLab系のモデルでは、Dilated Convolutionがセマンティックセグメンテーションに利用されます。

ASPP（Atrous Spatial Pyramid Pooling）は、**異なるdilation rateの畳み込みを並列に使い、複数の大きさの受容野から特徴を集める構造**です。

- Dilated Convolution：間隔を空けた畳み込み手法
- ASPP：複数の拡張率を組み合わせる構造
- DeepLab：これらを利用するセグメンテーションモデル群

## いつ使う？（得意・不得意）

Dilated Convolutionは、画素の位置を細かく保ちながら、広い範囲の情報も見たい場面に向いています。

- セマンティックセグメンテーション
- 物体境界を保ちたい画像処理
- 複数スケールの文脈を扱う処理
- DeepLab系モデル

一方、Dilated Convolutionの主目的は計算量削減ではありません。軽量化が目的なら、Depthwise Separable ConvolutionやMobileNetの文脈を疑います。

また、dilation rateを大きくしすぎると、入力を飛び飛びに見るため、細かな局所情報を拾いにくくなることがあります。

## G検定ひっかけポイント

### Atrous ConvolutionとDilated Convolutionは別の手法

誤りです。文献や実装によって呼び方が異なりますが、基本的には同じ拡張畳み込みを指します。

### 軽量化のためにチャネルごとに畳み込む

これはDepthwise Convolutionの説明です。Dilated Convolutionが空けるのは、**空間方向のカーネル要素の間隔**です。

### プーリングと同じように解像度を下げる

Dilated Convolutionの目的はダウンサンプリングではありません。ストライドを1にし、実効カーネル幅に応じた適切なパディングを設定すれば、特徴マップの解像度を保ちながら受容野を広げられます。ストライド1だけでは解像度の維持は保証されません。

### 画像を拡大する畳み込みである

誤りです。画像や特徴マップを拡大するのは、転置畳み込みやアップサンプリングの文脈です。Dilated Convolutionは、出力サイズを拡大することが目的ではありません。

### 選択肢の判断基準

<table class="study-comparison study-comparison--stack" aria-label="選択肢の判断基準" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="atrous-exam-col-0" scope="col" role="columnheader">問題文の表現</th><th id="atrous-exam-col-1" scope="col" role="columnheader">疑う技術</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="atrous-exam-row-0" scope="row" headers="atrous-exam-col-0" role="rowheader">カーネルの間隔・dilation rate</th><td headers="atrous-exam-row-0 atrous-exam-col-1" role="cell"><span class="study-comparison__label" aria-hidden="true">疑う技術</span>Dilated / Atrous Convolution</td></tr>
    <tr role="row"><th id="atrous-exam-row-1" scope="row" headers="atrous-exam-col-0" role="rowheader">解像度を保ちながら受容野を拡大</th><td headers="atrous-exam-row-1 atrous-exam-col-1" role="cell"><span class="study-comparison__label" aria-hidden="true">疑う技術</span>Dilated / Atrous Convolution</td></tr>
    <tr role="row"><th id="atrous-exam-row-2" scope="row" headers="atrous-exam-col-0" role="rowheader">複数の拡張率を並列に利用</th><td headers="atrous-exam-row-2 atrous-exam-col-1" role="cell"><span class="study-comparison__label" aria-hidden="true">疑う技術</span>ASPP</td></tr>
    <tr role="row"><th id="atrous-exam-row-3" scope="row" headers="atrous-exam-col-0" role="rowheader">チャネルごとに畳み込み、軽量化</th><td headers="atrous-exam-row-3 atrous-exam-col-1" role="cell"><span class="study-comparison__label" aria-hidden="true">疑う技術</span>Depthwise Separable Convolution</td></tr>
    <tr role="row"><th id="atrous-exam-row-4" scope="row" headers="atrous-exam-col-0" role="rowheader">特徴マップを小さくする</th><td headers="atrous-exam-row-4 atrous-exam-col-1" role="cell"><span class="study-comparison__label" aria-hidden="true">疑う技術</span>プーリング、ストライド</td></tr>
    <tr role="row"><th id="atrous-exam-row-5" scope="row" headers="atrous-exam-col-0" role="rowheader">特徴マップを大きくする</th><td headers="atrous-exam-row-5 atrous-exam-col-1" role="cell"><span class="study-comparison__label" aria-hidden="true">疑う技術</span>転置畳み込み、アップサンプリング</td></tr>
  </tbody>
</table>

## まとめ（試験直前用）

- Dilated ConvolutionとAtrous Convolutionは基本的に同じ手法
- カーネル要素の間隔を広げる
- パラメータ数を大きく増やさずに受容野を広げる
- ストライド1と適切なパディングで特徴マップの解像度を維持できる
- DeepLabやASPP、セマンティックセグメンテーションと関係が深い

**「間隔を空ける・受容野を広げる・解像度を保つ」ならDilated Convolutionです。**

## 確認問題（G検定対策）

Dilated Convolutionの説明として、最も適切なものはどれか。

- ア. カーネル要素の間隔を広げ、適切な設定で解像度を維持しながら受容野を広げられる。
- イ. チャネルごとに畳み込み、1×1畳み込みと組み合わせて計算量を削減する。
- ウ. 特徴マップの縦横サイズを大きくするために、入力の間へ値を補う。
- エ. 最大値や平均値を選び、特徴マップを小さくする。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：ア**

### 解説

- ア：適切です。空間方向の間隔を広げることで受容野を広げます。
- イ：Depthwise Separable Convolutionの説明です。
- ウ：アップサンプリングに近い説明です。
- エ：プーリングの説明です。

判断ポイントは、**dilation rate、受容野、解像度維持**です。

</details>

{% include gk_article_footer.html %}
