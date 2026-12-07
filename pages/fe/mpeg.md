---
layout: page
title: MPEGとは？JPEG・MPEG-1・MPEG-2・MPEG-4の違い【基本情報技術者試験】
description: MPEGを動画圧縮の規格群として整理し、JPEG・MPEG-1・MPEG-2・MPEG-4の違いを、静止画・CD-ROM・DVDや放送・低ビットレート通信という用途でFE科目A向けに解説します。
permalink: /fe/mpeg/
tags: [fe, fe-technology, multimedia, data-representation]
fe_section: テクノロジ系
fe_subsection: マルチメディア
fe_order: 150
date: 2026-08-14
last_modified_at: 2026-12-07
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/mpeg.png"
  alt: "JPEGは静止画像、MPEG-1はCD-ROMやVideo CD、MPEG-2はDVDやデジタル放送、MPEG-4は携帯端末や低ビットレート通信に対応する用途の違い。"
---

## まず結論

MPEGとは、**動画や音声などの符号化を中心とするマルチメディアの規格群**です。MPEG-7のように、内容の記述・検索を目的とする規格もあります。

基本情報技術者試験では、JPEG・MPEG-1・MPEG-2・MPEG-4を次のように切り分けると判断しやすくなります。

```text
静止画像
→ JPEG

CD-ROM・Video CDなど
→ MPEG-1

DVD・デジタル放送
→ MPEG-2

低ビットレート・携帯端末・通信
→ MPEG-4
```

特に、

```text
携帯電話
低速回線
低ビットレート
動画
```

が出たら、MPEG-4を強く疑います。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/mpeg.png"
       alt="JPEGは静止画像、MPEG-1はCD-ROMやVideo CD、MPEG-2はDVDやデジタル放送、MPEG-4は携帯端末や低ビットレート通信という、規格と主な用途の比較。"
       loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
  <figcaption style="font-size:0.88em;line-height:1.5;color:var(--text-muted, #64748b);margin-top:8px;">JPEGとMPEGの違いは、静止画か動画か、そして主な利用用途で整理します。</figcaption>
</figure>

## 直感的な説明

動画は、静止画像を何枚も連続して表示するため、そのまま保存するとデータ量が非常に大きくなります。

そこでMPEGでは、動画や音声を圧縮して、保存や通信に必要なデータ量を減らします。

イメージすると、

```text
大きな動画データ
↓
MPEGで圧縮
↓
小さなデータ量で保存・通信
```

という仕組みです。

### 動画のデータ量を減らす仕組み

例えば、固定カメラでボールが移動する様子を撮影すると、背景はほとんど変わりません。動画圧縮では、前後のフレームから画像を予測し、予測との差や動きの情報などを符号化することで、データ量を減らせます。

<figure style="margin:16px 0 20px;">
<svg viewBox="0 0 320 176" role="img" aria-labelledby="mpeg-frames-title mpeg-frames-desc" style="display:block;width:100%;max-width:560px;height:auto;margin:auto;">
<title id="mpeg-frames-title">フレーム間予測のイメージ</title>
<desc id="mpeg-frames-desc">同じ背景の中でボールが移動する3枚の画像。背景の共通性と動きの情報を利用して符号化する。</desc>
<g fill="#e0f2fe" stroke="#64748b">
<rect x="8" y="24" width="94" height="58" rx="5"/>
<rect x="113" y="24" width="94" height="58" rx="5"/>
<rect x="218" y="24" width="94" height="58" rx="5"/>
</g>
<g fill="#166534"><path d="M9 71H101V81H9Z"/><path d="M114 71H206V81H114Z"/><path d="M219 71H311V81H219Z"/></g>
<g fill="#c2410c"><circle cx="30" cy="56" r="9"/><circle cx="160" cy="56" r="9"/><circle cx="290" cy="56" r="9"/></g>
<g fill="currentColor" font-size="12" text-anchor="middle"><text x="55" y="17">フレーム1</text><text x="160" y="17">フレーム2</text><text x="265" y="17">フレーム3</text></g>
<g stroke="currentColor" fill="none" stroke-width="1.5"><path d="M55 86V99H265V86M160 86V113M155 108L160 114L165 108"/></g>
<rect x="29" y="116" width="262" height="51" rx="6" fill="#dbeafe" stroke="#64748b"/>
<g fill="#1e3a5f" text-anchor="middle" font-size="12"><text x="160" y="135">背景の共通性と動きを利用</text><text x="160" y="153">予測との差などを効率よく符号化</text></g>
</svg>
<figcaption>フレーム間予測の概念図。すべてのフレームを差分だけで保存するわけではありません。</figcaption>
</figure>

ビットレートとは、1秒当たりのデータ量です。必要なビットレートを抑えられれば、限られた通信速度でも動画を送りやすくなります。この仕組みはMPEG-4だけのものではなく、MPEG-1やMPEG-2などにも用いられます。

ただし、MPEGには複数の規格があり、想定している用途が異なります。

## 定義・仕組み

MPEGは、Moving Picture Experts Group の略です。

動画や音声の圧縮・符号化に関する複数の規格があります。

### JPEG

JPEGは、**静止画像を圧縮する方式**です。

```text
写真
静止画
→ JPEG
```

MPEGとの最も大きな違いは、JPEGが基本的に静止画像を対象にする点です。

### MPEG-1

MPEG-1は、比較的低いビットレートで動画を扱うための規格です。

代表的な用途は、

```text
CD-ROM
Video CD
```

などです。

試験では、

```text
CD-ROM
1.5Mビット/秒程度
```

といった表現が判断材料になります。

### MPEG-2

MPEG-2は、MPEG-1より高品質な動画を扱う用途に向いた規格です。

代表的な用途は、

```text
DVD-Video
デジタル放送
```

です。

試験では、

```text
DVD
放送
高画質
```

が出たらMPEG-2を疑います。

### MPEG-4

MPEG-4は、**低ビットレートを含む幅広い環境で動画や音声を扱えるようにした規格**です。

特に、携帯端末やネットワーク通信のように、通信速度が十分に高くない環境でも利用できることが特徴です。

```text
携帯端末
低速回線
低ビットレート
ネットワーク動画
→ MPEG-4
```

### H.264 / MPEG-4 AVC

H.264 / MPEG-4 AVCは、**動画データを効率よく圧縮するための符号化規格**です。

同じ規格が、ITU-Tでは **H.264**、ISO/IECでは **MPEG-4 AVC（ISO/IEC 14496-10）** として標準化されています。

試験では、次の表記を別々の技術だと思わないことが大切です。

```text
H.264
MPEG-4 AVC
AVC
MPEG-4 Part 10
→ 動画の圧縮符号化
```

テレビ会議、動画保存、テレビ放送、インターネットストリーミングなど、幅広い動画用途を想定しています。

### MPEG-3

MPEG-3は、高品質なテレビ放送を想定した規格として検討されましたが、MPEG-2で対応できることから統合されました。

そのため、FE試験では主要な利用規格として覚える必要性は低めです。

### MPEG-7

MPEG-7（ISO/IEC 15938）は、映像や音声の特徴を記述し、内容の検索などに利用する規格です。例えば、映像の色や音声の特徴を手掛かりにコンテンツを探す用途があります。

MPEG-4のような動画の圧縮符号化とは、主な役割が異なります。

## 科目Aでどう出る？

科目Aでは、用途から正しい画像・動画圧縮方式を選ぶ問題として出ます。

### まず静止画か動画かを見る

```text
静止画
→ JPEG

動画
→ MPEG系
```

これだけで、JPEGをかなり早く切れます。

### 次に用途を見る

<table class="study-comparison study-comparison--stack" role="table" aria-label="画像・動画関連規格の比較">
<thead role="rowgroup"><tr role="row"><th id="mpeg-standard" scope="col" role="columnheader">規格</th><th id="mpeg-purpose" scope="col" role="columnheader">主な用途・特徴</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="mpeg-row-0" scope="row" role="rowheader" headers="mpeg-standard">JPEG</th><td role="cell" headers="mpeg-row-0 mpeg-purpose"><span class="study-comparison__label" aria-hidden="true">主な用途・特徴</span>写真・静止画像</td></tr>
<tr role="row"><th id="mpeg-row-1" scope="row" role="rowheader" headers="mpeg-standard">MPEG-1</th><td role="cell" headers="mpeg-row-1 mpeg-purpose"><span class="study-comparison__label" aria-hidden="true">主な用途・特徴</span>CD-ROM・Video CD</td></tr>
<tr role="row"><th id="mpeg-row-2" scope="row" role="rowheader" headers="mpeg-standard">MPEG-2</th><td role="cell" headers="mpeg-row-2 mpeg-purpose"><span class="study-comparison__label" aria-hidden="true">主な用途・特徴</span>DVD・デジタル放送</td></tr>
<tr role="row"><th id="mpeg-row-3" scope="row" role="rowheader" headers="mpeg-standard">MPEG-3</th><td role="cell" headers="mpeg-row-3 mpeg-purpose"><span class="study-comparison__label" aria-hidden="true">主な用途・特徴</span>独立規格としては成立せず、MPEG-2に統合</td></tr>
<tr role="row"><th id="mpeg-row-4" scope="row" role="rowheader" headers="mpeg-standard">MPEG-4</th><td role="cell" headers="mpeg-row-4 mpeg-purpose"><span class="study-comparison__label" aria-hidden="true">主な用途・特徴</span>携帯端末・低速回線・低ビットレート</td></tr>
<tr role="row"><th id="mpeg-row-5" scope="row" role="rowheader" headers="mpeg-standard">MPEG-7</th><td role="cell" headers="mpeg-row-5 mpeg-purpose"><span class="study-comparison__label" aria-hidden="true">主な用途・特徴</span>映像・音声の内容記述・検索</td></tr>
</tbody>
</table>

これらは試験でよく使われる代表的な用途であり、現在の利用範囲を限定するものではありません。

### H.264と通信・番組関連用語を切り分ける

H.264の問題では、動画に関係する別の技術が選択肢に並ぶことがあります。

<table class="study-comparison study-comparison--stack" role="table" aria-label="H.264と通信・番組関連用語の比較">
<thead role="rowgroup"><tr role="row"><th id="avc-term" scope="col" role="columnheader">用語</th><th id="avc-role" scope="col" role="columnheader">役割</th><th id="avc-key" scope="col" role="columnheader">判断キーワード</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="avc-row-0" scope="row" role="rowheader" headers="avc-term">H.264 / MPEG-4 AVC</th><td role="cell" headers="avc-row-0 avc-role"><span class="study-comparison__label" aria-hidden="true">役割</span>動画の圧縮符号化</td><td role="cell" headers="avc-row-0 avc-key"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>映像を圧縮する</td></tr>
<tr role="row"><th id="avc-row-1" scope="row" role="rowheader" headers="avc-term">RTSP</th><td role="cell" headers="avc-row-1 avc-role"><span class="study-comparison__label" aria-hidden="true">役割</span>ストリーミングの制御</td><td role="cell" headers="avc-row-1 avc-key"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>配信を制御する</td></tr>
<tr role="row"><th id="avc-row-2" scope="row" role="rowheader" headers="avc-term">SIP</th><td role="cell" headers="avc-row-2 avc-role"><span class="study-comparison__label" aria-hidden="true">役割</span>通信セッションの確立・変更・終了</td><td role="cell" headers="avc-row-2 avc-key"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>通話などのセッションを制御する</td></tr>
<tr role="row"><th id="avc-row-3" scope="row" role="rowheader" headers="avc-term">EPG</th><td role="cell" headers="avc-row-3 avc-role"><span class="study-comparison__label" aria-hidden="true">役割</span>電子番組表</td><td role="cell" headers="avc-row-3 avc-key"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>番組情報を表す</td></tr>
</tbody>
</table>

「どれも動画に関係しそう」で選ぶのではなく、**圧縮・配信制御・セッション制御・番組情報のどの役割か**を見ると切り分けやすくなります。

### 試験中の判断順

```text
1. 静止画か動画か
2. 保存媒体や利用環境は何か
3. 低速回線・携帯端末か
```

この順番で見ると、選択肢を切りやすくなります。

## どんな場面で使う？

身近な利用場面を思い浮かべると、規格の役割を区別しやすくなります。

- **JPEG**：スマートフォンで撮影した写真をJPEG形式で保存し、メールなどで送る。
- **MPEG-1**：Video CDに収録された映像を再生する。
- **MPEG-2**：DVD-Videoに収録された映画を鑑賞する。
- **MPEG-4 AVC（H.264）**：スマートフォンで見る配信動画の映像を効率よく圧縮する。
- **MPEG-7**：多数の映像から、色や音声などの特徴を手掛かりに目的のコンテンツを探すための内容記述に利用する。

例えば、動画配信サービスでは、映像を圧縮する処理と、目的の映像を探すための情報を記述する処理は別の役割です。MPEG-4 AVCとMPEG-7を区別するときも、この違いに注目します。

これらは代表例です。同じ利用場面でも別の規格が使われることがあります。

FEでは、細かな符号化アルゴリズムよりも、**用途との対応関係**を押さえる方が重要です。

## よくある誤解・混同

### JPEGも動画圧縮方式？

基本的には違います。

```text
JPEG
→ 静止画像

MPEG
→ 動画・音声
```

という切り分けが基本です。

### MPEG-4はMPEG-2より高画質という意味？

単純にそう覚えるのは危険です。

MPEG-4は、単に「より高画質な規格」なのではなく、**低ビットレートを含む幅広い用途へ対応すること**が重要です。

```text
MPEG-2
→ DVD・放送

MPEG-4
→ 携帯・通信・低ビットレート
```

### MPEG-1とMPEG-4はどちらも低ビットレート？

どちらも比較的低ビットレートを扱えますが、試験では用途で切り分けます。

```text
CD-ROM・Video CD
→ MPEG-1

携帯端末・低速回線
→ MPEG-4
```

### H.264とMPEG-4 AVCは別の規格？

試験対策では、別物として覚えないようにします。

```text
ITU-Tでの名称
→ H.264

ISO/IECでの名称
→ MPEG-4 AVC（MPEG-4 Part 10）
```

両者は共同で策定・整合された動画符号化規格です。

### H.264はストリーミング配信を制御するプロトコル？

違います。

H.264は**動画を圧縮・符号化する規格**です。ストリーミングを制御するRTSPなどとは役割が異なります。

### MPEG-3は現在も独立して広く使われている？

MPEG-3はMPEG-2へ統合されています。

そのため、MPEG-1・2・4ほど主要な選択肢として扱われません。

### 数字が大きいほど新しくて高性能だから選べばよい？

数字だけで判断するのは危険です。例えばMPEG-7は、MPEG-4より高画質な動画圧縮方式という意味ではなく、内容記述・検索を目的としています。

FEでは、

```text
何に使う規格か
```

を見る方が確実です。

## 確認問題（基本情報技術者試験対策）

携帯端末などの低速な通信回線でも利用しやすい動画符号化方式として、最も適切なものはどれか。

- ア. JPEG
- イ. MPEG-1
- ウ. MPEG-2
- エ. MPEG-4

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：エ**

MPEG-4は、低ビットレートを含む幅広い環境で動画や音声を扱えるようにした規格です。

- JPEG：静止画像
- MPEG-1：CD-ROM・Video CDなど
- MPEG-2：DVD・デジタル放送など
- MPEG-4：携帯端末・低速回線・ネットワーク動画など

</details>

## 一次情報で確認する

MPEGの公式規格一覧では、[MPEG-4](https://www.mpeg.org/standards/MPEG-4/) はマルチメディアの符号化など、[MPEG-7](https://www.mpeg.org/standards/MPEG-7/) は映像・音声などの内容記述・検索を扱うことが確認できます。

ITU-Tの現行 **Recommendation H.264（06/2026）** は「Advanced video coding for generic audiovisual services」として公開されています。

ITU-Tは、H.264と **ISO/IEC 14496-10** を対応する国際標準として示しており、テレビ会議、デジタル記録媒体、テレビ放送、インターネットストリーミング、通信などを用途として挙げています。

- [ITU-T：Recommendation H.264](https://www.itu.int/rec/T-REC-H.264)

ISO/IEC側では **ISO/IEC 14496-10** が「Advanced video coding」を規定しています。

FE対策では規格の細部を覚えるより、

> **H.264 / MPEG-4 AVC = 動画の圧縮符号化**

という役割を押さえ、RTSP・SIPなどの通信制御プロトコルと区別できることを優先します。

## まとめ（試験直前用）

- JPEGは静止画像
- MPEGは動画・音声の符号化を中心とする規格群
- MPEG-1はCD-ROM・Video CD
- MPEG-2はDVD・デジタル放送
- MPEG-4は低ビットレート・携帯端末・通信
- MPEG-7は内容記述・検索
- **H.264 / MPEG-4 AVCは動画の圧縮符号化規格**
- H.264とRTSP・SIPは、動画圧縮と通信制御という役割が異なる
- **「低速回線＋動画」ならMPEG-4**
- 数字の大小ではなく、用途で切り分ける

{% include fe_article_footer.html %}
