---
layout: page
title: 一次データと二次データの違い｜政府統計・アンケートはどっち？【DS検定】
description: "一次データは自分たちが調査目的に合わせて直接収集したデータ、二次データは他者が収集・加工・公開した既存データです。政府統計、アンケート、スクレイピング、自社ログなどの具体例から、DS検定での見分け方を整理します。"
permalink: /ds/primary-secondary-data/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/primary-secondary-data.png
  width: 1200
  height: 630
  alt: "一次データは自社アンケートなど自分たちが直接収集したデータ、二次データは政府統計など他者が収集した既存データであることを示す比較図"
categories: [business]
tags: [ds, data-understanding, design]
ds_area: foundation
ds_section: data-understanding
prev: /ds/primary-data/
next: /ds/publickey-vs-symmetric/
last_modified_at: 2026-12-03
---

## まず結論

**一次データと二次データの違いは、「誰が、何の目的で最初に収集・生成したデータか」で判断します。**

<table class="study-comparison study-comparison--stack" role="table" aria-label="分類・判断基準・例">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="ds-primary-secondary-data-definition-c0">分類</th><th role="columnheader" scope="col" id="ds-primary-secondary-data-definition-c1">判断基準</th><th role="columnheader" scope="col" id="ds-primary-secondary-data-definition-c2">例</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-secondary-data-definition-r0" headers="ds-primary-secondary-data-definition-c0">一次データ</th>
      <td role="cell" headers="ds-primary-secondary-data-definition-r0 ds-primary-secondary-data-definition-c1"><span class="study-comparison__label" aria-hidden="true">判断基準</span>自分たちが目的に合わせて直接収集した</td>
      <td role="cell" headers="ds-primary-secondary-data-definition-r0 ds-primary-secondary-data-definition-c2"><span class="study-comparison__label" aria-hidden="true">例</span>自社アンケート、実験結果、自社ログ</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-secondary-data-definition-r1" headers="ds-primary-secondary-data-definition-c0">二次データ</th>
      <td role="cell" headers="ds-primary-secondary-data-definition-r1 ds-primary-secondary-data-definition-c1"><span class="study-comparison__label" aria-hidden="true">判断基準</span>他者が収集・加工・公開した既存データを利用する</td>
      <td role="cell" headers="ds-primary-secondary-data-definition-r1 ds-primary-secondary-data-definition-c2"><span class="study-comparison__label" aria-hidden="true">例</span>政府統計、調査会社レポート、新聞記事</td>
    </tr>
  </tbody>
</table>

DS検定では、**ダウンロードしたか、スクレイピングしたかという取得手段だけで決めない**ことが重要です。

**この記事では**、政府統計・アンケート・自社ログなどを一次／二次のどちらに分類するか、判断基準を比較します。一次データそのものの**収集方法や品質管理**を学びたい場合は、[一次データとは？]({{ '/ds/primary-data/' | relative_url }})を参照してください。

## 直感的な説明

「売上が落ちた理由を調べたい」とします。

自社で顧客アンケートを実施して回答を集めるなら、その回答は一次データです。

一方、政府が公開している統計や調査会社のレポートを使うなら、それは二次データです。

<figure style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/primary-secondary-data-mobile.png">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/primary-secondary-data.png" width="1200" height="630" loading="lazy" decoding="async" alt="一次データは自社で集めたアンケート、二次データは他者が集めた政府統計などの既存データという収集主体の違いを表す図" style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
  <figcaption style="font-size:0.88em;line-height:1.5;color:#596579;margin-top:8px;">判断基準は取得方法ではなく、誰が何の目的で最初に収集したかです。</figcaption>
</figure>

ここで迷いやすいのがWebから取得したデータです。

たとえば、政府統計を自分でPythonから取得しても、**元のデータを作ったのは政府**なので、自分にとっては二次データです。

つまり、

> **自分で取得した = 一次データ、ではない**

という点が重要です。

## 定義・仕組み

### 一次データ

一次データは、分析や調査の目的に合わせて、自分たちが直接収集したデータです。

代表例は次のとおりです。

- 自社アンケート
- インタビュー
- 観察結果
- 実験結果
- センサー計測値
- 自社サービスの利用ログ

一次データの強みは、**知りたい課題に合わせて収集方法を設計できること**です。

一方で、調査設計、収集、品質確認に時間やコストがかかります。

### 二次データ

二次データは、他者がすでに収集・加工・公開したデータを、別の目的で利用するものです。

代表例は次のとおりです。

- 政府統計
- 調査会社のレポート
- 論文や公開データセット
- 新聞記事
- 他社Webサイトの価格情報

二次データはすぐ利用しやすい一方、**自分の分析目的に完全には合わない可能性**があります。

### 一覧で比較

<table class="study-comparison study-comparison--pair" role="table" aria-label="一次データと二次データの比較">
  <thead role="rowgroup">
    <tr role="row">
      <th role="columnheader" scope="col" id="ds-primary-secondary-data-compare-c0">観点</th>
      <th role="columnheader" scope="col" id="ds-primary-secondary-data-compare-c1">一次データ</th>
      <th role="columnheader" scope="col" id="ds-primary-secondary-data-compare-c2">二次データ</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-secondary-data-compare-r0" headers="ds-primary-secondary-data-compare-c0">収集主体</th>
      <td role="cell" headers="ds-primary-secondary-data-compare-r0 ds-primary-secondary-data-compare-c1"><span class="study-comparison__label" aria-hidden="true">一次データ</span>自分たち</td>
      <td role="cell" headers="ds-primary-secondary-data-compare-r0 ds-primary-secondary-data-compare-c2"><span class="study-comparison__label" aria-hidden="true">二次データ</span>他者</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-secondary-data-compare-r1" headers="ds-primary-secondary-data-compare-c0">収集目的</th>
      <td role="cell" headers="ds-primary-secondary-data-compare-r1 ds-primary-secondary-data-compare-c1"><span class="study-comparison__label" aria-hidden="true">一次データ</span>自分たちの目的に合わせる</td>
      <td role="cell" headers="ds-primary-secondary-data-compare-r1 ds-primary-secondary-data-compare-c2"><span class="study-comparison__label" aria-hidden="true">二次データ</span>別の目的で収集済み</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-secondary-data-compare-r2" headers="ds-primary-secondary-data-compare-c0">コスト・時間</th>
      <td role="cell" headers="ds-primary-secondary-data-compare-r2 ds-primary-secondary-data-compare-c1"><span class="study-comparison__label" aria-hidden="true">一次データ</span>かかりやすい</td>
      <td role="cell" headers="ds-primary-secondary-data-compare-r2 ds-primary-secondary-data-compare-c2"><span class="study-comparison__label" aria-hidden="true">二次データ</span>抑えやすい</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-secondary-data-compare-r3" headers="ds-primary-secondary-data-compare-c0">目的への適合</th>
      <td role="cell" headers="ds-primary-secondary-data-compare-r3 ds-primary-secondary-data-compare-c1"><span class="study-comparison__label" aria-hidden="true">一次データ</span>高めやすい</td>
      <td role="cell" headers="ds-primary-secondary-data-compare-r3 ds-primary-secondary-data-compare-c2"><span class="study-comparison__label" aria-hidden="true">二次データ</span>合わない場合がある</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-secondary-data-compare-r4" headers="ds-primary-secondary-data-compare-c0">例</th>
      <td role="cell" headers="ds-primary-secondary-data-compare-r4 ds-primary-secondary-data-compare-c1"><span class="study-comparison__label" aria-hidden="true">一次データ</span>自社アンケート</td>
      <td role="cell" headers="ds-primary-secondary-data-compare-r4 ds-primary-secondary-data-compare-c2"><span class="study-comparison__label" aria-hidden="true">二次データ</span>政府統計</td>
    </tr>
  </tbody>
</table>

### 同じデータでも立場で変わる

一次データか二次データかは、**利用者の立場**でも変わります。

たとえば、A社が顧客アンケートを実施した場合、A社にとって回答は一次データです。

その調査結果をB社が受け取り、自社分析に利用するなら、B社にとっては二次データです。

## どんな場面で使う？

### 一次データが向く場面

- 自社固有の課題を詳しく調べたい
- 仮説を検証したい
- 顧客の声を直接集めたい
- 実験や計測で原因を確かめたい

### 二次データが向く場面

- 市場全体を把握したい
- 外部環境を調べたい
- まず低コストで傾向を確認したい
- 他社や地域との比較をしたい

実務では、最初に二次データで全体像を確認し、足りない部分を一次データで補うという組み合わせも有効です。

## よくある誤解・混同

### 誤解1：Webから自分で集めたデータは一次データ

必ずしもそうではありません。

他者が公開したデータをダウンロードやスクレイピングで取得した場合、取得作業を自分で行っていても、元データが他者によって作られた既存データなら二次データです。

### 誤解2：自社にあるデータはすべて一次データ

これも決めつけられません。

自社が直接収集したログやアンケートなら一次データですが、外部から購入・取得したデータは二次データです。

### 誤解3：一次データの方が必ず優れている

目的次第です。

一次データは目的に合わせやすい反面、収集コストがかかります。

二次データでも、目的に合い、信頼できるデータなら十分役立ちます。

### 誤解4：加工されていないデータなら一次データ

「加工されているか」だけでは決まりません。

重要なのは、**誰が何の目的で収集したデータを、誰が利用しているか**です。

一次データそのものを詳しく確認したい場合は、[一次データとは？一次情報・二次データとの違い](/ds/primary-data/)も参考になります。

## まとめ（試験直前用）

- 一次データ＝**自分たちが目的に合わせて直接収集**
- 二次データ＝**他者が収集・公開した既存データを利用**
- 政府統計や他社レポートは二次データ
- 自社アンケートや自社ログは一次データになりやすい
- スクレイピングしただけで一次データになるわけではない
- DS検定では、**「誰が、何の目的で最初に収集したか」**で切り分ける

{% include ds_article_footer.html %}
