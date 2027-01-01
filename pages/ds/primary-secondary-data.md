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
last_modified_at: 2026-12-22
ds_breadcrumb: standard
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
      <td role="cell" headers="ds-primary-secondary-data-definition-r0 ds-primary-secondary-data-definition-c2"><span class="study-comparison__label" aria-hidden="true">例</span>今回の調査用アンケート、実験結果、計測ログ</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-secondary-data-definition-r1" headers="ds-primary-secondary-data-definition-c0">二次データ</th>
      <td role="cell" headers="ds-primary-secondary-data-definition-r1 ds-primary-secondary-data-definition-c1"><span class="study-comparison__label" aria-hidden="true">判断基準</span>今回と別の目的で収集済みのデータを再利用する（自社・他者を問わない）</td>
      <td role="cell" headers="ds-primary-secondary-data-definition-r1 ds-primary-secondary-data-definition-c2"><span class="study-comparison__label" aria-hidden="true">例</span>政府統計、調査会社レポート、過去の自社保守記録</td>
    </tr>
  </tbody>
</table>

DS検定では、**ダウンロードしたか、スクレイピングしたかという取得手段だけで決めない**ことが重要です。

**この記事では**、政府統計・アンケート・自社ログなどを一次／二次のどちらに分類するか、判断基準を比較します。一次データそのものの**収集方法や品質管理**を学びたい場合は、[一次データとは？]({{ '/ds/primary-data/' | relative_url }})を参照してください。

## 直感的な説明

「売上が落ちた理由を調べたい」とします。

自社で顧客アンケートを実施して回答を集めるなら、その回答は一次データです。

一方、政府が公開している統計や調査会社のレポートを使うなら、それは二次データです。以前の業務で蓄積した自社データを別の調査に再利用する場合も、二次データとして扱います。

<figure style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/primary-secondary-data-mobile.png">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/primary-secondary-data.png" width="1200" height="630" loading="lazy" decoding="async" alt="一次データは自社で集めたアンケート、二次データは他者が集めた政府統計などの既存データという収集主体の違いを表す図" style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
  <figcaption style="font-size:0.88em;line-height:1.5;color:#596579;margin-top:8px;">判断基準は取得方法ではなく、誰が何の目的で最初に収集したかです。</figcaption>
</figure>

ここで迷いやすいのがWebから取得したデータです。

たとえば、政府統計を自分でPythonから取得しても、政府が別の目的で収集した既存データを利用するので、自分にとっては二次データです。

つまり、

> **自分で取得した = 一次データ、ではない**

という点が重要です。

## 定義・仕組み

### 一次データ（Primary Data）

一次データは、分析や調査の目的に合わせて、自分たちが直接収集したデータです。

代表例は次のとおりです。

- 自社アンケート
- インタビュー
- 観察結果
- 実験結果
- センサー計測値
- 調査目的に合わせて新たに取得する自社サービスの利用ログ

一次データの強みは、**知りたい課題に合わせて収集方法を設計できること**です。

一方で、調査設計、収集、品質確認に時間やコストがかかります。

### 二次データ（Secondary Data）

二次データ（Secondary Data）は、今回の調査・分析とは別の目的で、すでに自分たちや他者が収集したデータを再利用するものです。

代表例は次のとおりです。

- 政府統計
- 調査会社のレポート
- 論文や公開データセット
- 新聞記事
- 他社Webサイトの価格情報
- 以前の業務で収集した自社の売上・保守記録

二次データは新たな収集の負担を減らせる一方、**自分の分析目的に完全には合わない可能性**があります。取得・加工・利用条件の確認にも時間が必要です。

### 二次データを使う前の確認ポイント

- **収集時期・対象範囲**：分析したい期間、地域、対象者と合っているか。
- **定義・測定条件**：項目の意味、集計単位、測定方法がそろっているか。
- **信頼性・品質**：出典が明確か、欠損や偏り、加工履歴などを確認できるか。
- **利用条件**：公開・社内データの利用目的や権限を確認したか。

一次データでも測定誤差や対象者の偏りは起こるため、どちらも品質確認が必要です。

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
      <td role="cell" headers="ds-primary-secondary-data-compare-r0 ds-primary-secondary-data-compare-c2"><span class="study-comparison__label" aria-hidden="true">二次データ</span>自社または他者（別目的で収集）</td>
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
      <td role="cell" headers="ds-primary-secondary-data-compare-r4 ds-primary-secondary-data-compare-c1"><span class="study-comparison__label" aria-hidden="true">一次データ</span>今回の調査用アンケート</td>
      <td role="cell" headers="ds-primary-secondary-data-compare-r4 ds-primary-secondary-data-compare-c2"><span class="study-comparison__label" aria-hidden="true">二次データ</span>政府統計</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-secondary-data-compare-r5" headers="ds-primary-secondary-data-compare-c0">独自性</th>
      <td role="cell" headers="ds-primary-secondary-data-compare-r5 ds-primary-secondary-data-compare-c1"><span class="study-comparison__label" aria-hidden="true">一次データ</span>目的に合わせて独自の項目を取得できる</td>
      <td role="cell" headers="ds-primary-secondary-data-compare-r5 ds-primary-secondary-data-compare-c2"><span class="study-comparison__label" aria-hidden="true">二次データ</span>既存項目を利用。非公開の自社記録もあり得る</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-secondary-data-compare-r6" headers="ds-primary-secondary-data-compare-c0">調査範囲</th>
      <td role="cell" headers="ds-primary-secondary-data-compare-r6 ds-primary-secondary-data-compare-c1"><span class="study-comparison__label" aria-hidden="true">一次データ</span>予算・対象・期間に制約される</td>
      <td role="cell" headers="ds-primary-secondary-data-compare-r6 ds-primary-secondary-data-compare-c2"><span class="study-comparison__label" aria-hidden="true">二次データ</span>全国や長期間の既存統計を利用できる場合がある</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-secondary-data-compare-r7" headers="ds-primary-secondary-data-compare-c0">品質確認</th>
      <td role="cell" headers="ds-primary-secondary-data-compare-r7 ds-primary-secondary-data-compare-c1"><span class="study-comparison__label" aria-hidden="true">一次データ</span>収集設計・測定条件・偏りを確認</td>
      <td role="cell" headers="ds-primary-secondary-data-compare-r7 ds-primary-secondary-data-compare-c2"><span class="study-comparison__label" aria-hidden="true">二次データ</span>出典・収集条件・定義・欠損を確認</td>
    </tr>
  </tbody>
</table>

### 同じデータでも立場や目的で変わる

一次データか二次データかは、**利用者の立場と利用目的**でも変わります。

たとえば、A社が顧客アンケートを実施した場合、A社にとって回答は一次データです。

その調査結果をB社が受け取り、自社分析に利用するなら、B社にとっては二次データです。A社でも、当初とは別の目的でその回答を再利用する場合は二次データとして扱えます。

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

### 実務例：設備の故障原因を調べる

工場の設備で故障が増えたと仮定します。最初から全データを新しく集める必要はありません。

1. **二次データで状況を把握**：日常の保守業務で残した故障履歴、過去の点検記録、メーカー資料から故障箇所や時期を調べます。
2. **不足を確認**：以前の記録だけでは故障直前の温度・振動や運転負荷が分からない、といった不足を特定します。
3. **一次データを収集**：今回の原因調査のために温度・振動を安全な運転条件で計測し、運転負荷や測定時刻も記録します。
4. **組み合わせて分析**：設備IDや時刻、測定単位をそろえ、過去記録と新たな計測値から原因の仮説を検討します。異なる運転条件や欠損に注意し、相関だけで原因を断定しません。

この例では、過去の保守記録は自社のデータでも今回の調査にとっては二次データです。今回の目的に合わせた計測結果が一次データになります。

## よくある誤解・混同

### 誤解1：Webから自分で集めたデータは一次データ

必ずしもそうではありません。

他者が公開したデータをダウンロードやスクレイピングで取得した場合、取得作業を自分で行っていても、元データが他者によって作られた既存データなら二次データです。

### 誤解2：自社にあるデータはすべて一次データ

これも決めつけられません。

今回の調査のために自社が直接収集したログやアンケートは一次データです。一方、別の業務目的で収集した既存の自社ログを再利用する場合や、他者の既存データを購入・取得する場合は二次データとして扱います。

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
- 二次データ＝**別の目的で収集済みのデータを再利用**（自社の既存データも含む）
- 既存の政府統計や他社レポートの再利用は二次データ
- 今回の調査のために集めたアンケートや計測ログは一次データ
- スクレイピングしただけで一次データになるわけではない
- DS検定では、**「誰が、何の目的で最初に収集したか」**で切り分ける

## 公式情報・参考リンク

- [総務省統計局掲載の教材：第2章 機械学習を用いたデータサイエンスのプロセス（PDF、p.25）](https://www.stat.go.jp/teacher/dl/pdf/c4learn/materials/fourth/dai2.pdf#page=2)
  - 収集する目的に着目した一次データ・二次データの分類と、分析に使うデータの見極め方を確認できます。

{% include ds_article_footer.html %}
