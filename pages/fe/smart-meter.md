---
layout: page
title: スマートメーターとは？電気使用量を計測・通信する電力量計【基本情報技術者試験】
description: スマートメーターは電気の使用量を計測し、通信でデータを送る電力量計です。自動検針、HEMSを通じた見える化、ピーク抑制への活用を整理し、計測する装置・家庭内を制御する仕組み・停電時に給電するUPSの役割を切り分けます。単体で家電制御や停電対策が完結しない点も確認できます。
permalink: /fe/smart-meter/
tags: [fe, fe-strategy, system-strategy, energy-management]
fe_section: ストラテジ系
fe_subsection: システム戦略
fe_order: 311
date: 2026-10-03
last_modified_at: 2026-12-24
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/smart-meter.png
  width: 1734
  height: 907
  alt: "スマートメーターが電気使用量を計測し、計測データを電力会社へ送って自動検針に利用する仕組み。"
---

## まず結論

**スマートメーターは、電気の使用量を計測し、通信機能で計測データを送る電力量計**です。自動検針や電気使用状況の見える化に役立ち、計測情報を需要制御に活用できます。

判断の軸は、**「測る・データを送る」がスマートメーター、「家庭内を管理・制御する」がHEMS、「停電時に給電する」がUPS**です。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/smart-meter.png" width="1734" height="907" alt="スマートメーターが電気使用量を計測し、計測データを電力会社へ送って自動検針に利用する仕組み。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

スマートメーターは、電気の使用状況を報告する「通信できる計量器」と考えると分かりやすくなります。

家庭で照明やエアコンを使うと、メーターが使用量を計測します。その情報を電力会社へ送れば、人が現地で数字を読み取る検針を自動化できます。

また、対応するHEMSへ情報を送ると、家庭側で使用状況を把握し、機器の設定や運転時間を見直す材料になります。**測定結果を得ることと、家電を制御することは別の役割**です。

## 定義・仕組み

### 計測した情報を通信で届ける

スマートメーターの中心となる機能は、電力量の計測と計測データの通信です。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="smart-meter-use-c1" scope="col" role="columnheader">活用</th><th id="smart-meter-use-c2" scope="col" role="columnheader">計測データが役立つ理由</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="smart-meter-use-r1" scope="row" role="rowheader" headers="smart-meter-use-c1">自動検針</th>
      <td role="cell" headers="smart-meter-use-r1 smart-meter-use-c2"><span class="study-comparison__label" aria-hidden="true">計測データが役立つ理由</span>電力会社が遠隔で使用量を取得できる</td>
    </tr>
    <tr role="row">
      <th id="smart-meter-use-r2" scope="row" role="rowheader" headers="smart-meter-use-c1">見える化</th>
      <td role="cell" headers="smart-meter-use-r2 smart-meter-use-c2"><span class="study-comparison__label" aria-hidden="true">計測データが役立つ理由</span>時間帯ごとの使用状況を把握する材料になる</td>
    </tr>
    <tr role="row">
      <th id="smart-meter-use-r3" scope="row" role="rowheader" headers="smart-meter-use-c1">需要制御</th>
      <td role="cell" headers="smart-meter-use-r3 smart-meter-use-c2"><span class="study-comparison__label" aria-hidden="true">計測データが役立つ理由</span>使用状況に応じて消費を抑えたり、運転時間を変えたりする判断を支える</td>
    </tr>
  </tbody>
</table>

東京電力パワーグリッドの[電力メーターの説明](https://www.tepco.co.jp/pg/consignment/for-general/basic-knowledge/smart-mater.html)では、自動検針やHEMSを通じた見える化、30分ごとの電気使用量の計測が紹介されています。

「電力」はその時点の電気を使う勢いで、単位はWやkWです。「電力量」は一定時間に使った電気の量で、単位はWhやkWhです。詳しくは[電力と電力量の違い](/fe/electric-power-energy-wh/)で確認できます。

### HEMSと連携する情報の流れ

次の図は、計測データを家庭側の管理・制御に活用する例です。矢印は**情報や制御指示の流れ**を示しています。

<link rel="stylesheet" href="{{ '/assets/css/fe-visualizer.css' | relative_url }}">
<div class="fe-learning-demo fe-smart-meter-flow">
  <p class="fe-learning-demo__title">計測・通信と、家庭内の管理・制御</p>
  <div class="fe-smart-meter-flow__grid">
    <div class="fe-smart-meter-flow__card"><strong>スマートメーター</strong><p>電気使用量を計測</p><p>計測データを通信で送る</p></div>
    <div class="fe-smart-meter-flow__link"><span>計測データ</span><span class="fe-smart-meter-flow__arrow" aria-hidden="true"></span></div>
    <div class="fe-smart-meter-flow__card"><strong>HEMS</strong><p>使用状況を見える化</p><p>設定や条件に応じて制御を判断</p></div>
    <div class="fe-smart-meter-flow__link"><span>制御指示</span><span class="fe-smart-meter-flow__arrow" aria-hidden="true"></span></div>
    <div class="fe-smart-meter-flow__card"><strong>対応する家電・設備</strong><p>運転時間や設定を変更</p><p>家庭内の消費電力を調整</p></div>
  </div>
  <p class="fe-smart-meter-flow__note">スマートメーターは、電力会社側にも計測データを送り、自動検針に利用されます。家庭側の連携には、対応するHEMSや家電・設備などが必要です。</p>
</div>

スマートメーターからHEMSへデータを送る経路は、Bルートと呼ばれます。[東京電力パワーグリッドのBルートサービス](https://www.tepco.co.jp/pg/consignment/liberalization/smartmeter-broute.html)では、30分ごとの使用量や現在の電流値などを把握できると説明されています。

ただし、利用できるデータや更新間隔、表示方法は機器やサービスによります。スマートメーターを設置しただけで、すべての家電が自動制御されたり、どのアプリにも瞬時に使用状況が表示されたりするわけではありません。

## 科目Aでどう出る？

スマートメーターの機能や導入目的を、似たエネルギー関連技術と切り分けます。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="smart-meter-exam-c1" scope="col" role="columnheader">説明の手掛かり</th><th id="smart-meter-exam-c2" scope="col" role="columnheader">判断する用語・役割</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="smart-meter-exam-r1" scope="row" role="rowheader" headers="smart-meter-exam-c1">電気使用量を計測し、通信で送信する</th>
      <td role="cell" headers="smart-meter-exam-r1 smart-meter-exam-c2"><span class="study-comparison__label" aria-hidden="true">判断する用語・役割</span>スマートメーター</td>
    </tr>
    <tr role="row">
      <th id="smart-meter-exam-r2" scope="row" role="rowheader" headers="smart-meter-exam-c1">遠隔で使用量を取得し、検針作業を効率化する</th>
      <td role="cell" headers="smart-meter-exam-r2 smart-meter-exam-c2"><span class="study-comparison__label" aria-hidden="true">判断する用語・役割</span>スマートメーターの活用</td>
    </tr>
    <tr role="row">
      <th id="smart-meter-exam-r3" scope="row" role="rowheader" headers="smart-meter-exam-c1">家庭内の使用状況を管理し、対応家電を制御する</th>
      <td role="cell" headers="smart-meter-exam-r3 smart-meter-exam-c2"><span class="study-comparison__label" aria-hidden="true">判断する用語・役割</span>HEMS</td>
    </tr>
    <tr role="row">
      <th id="smart-meter-exam-r4" scope="row" role="rowheader" headers="smart-meter-exam-c1">電力網全体の需給をICTで調整する</th>
      <td role="cell" headers="smart-meter-exam-r4 smart-meter-exam-c2"><span class="study-comparison__label" aria-hidden="true">判断する用語・役割</span>スマートグリッド</td>
    </tr>
    <tr role="row">
      <th id="smart-meter-exam-r5" scope="row" role="rowheader" headers="smart-meter-exam-c1">停電時にバッテリーから一定時間給電する</th>
      <td role="cell" headers="smart-meter-exam-r5 smart-meter-exam-c2"><span class="study-comparison__label" aria-hidden="true">判断する用語・役割</span>UPSなどの電源設備</td>
    </tr>
  </tbody>
</table>

「通信機能がある」「高機能である」という説明から、給電や発電までできると考えないようにします。**何を計測・管理・供給しているのか**を見ると、選択肢を判断しやすくなります。

計測情報を使ってピーク電力を抑えることは、スマートメーターを活用する目的として適切です。ただし、実際の調整は利用者の行動や、HEMS・対応設備などとの連携によって行います。

## どんな場面で使う？

例えば、夕方にエアコン、調理器具、給湯設備を同時に使い、消費電力が大きくなる家庭を考えます。

使用状況が分かれば、急ぐ必要のない機器の運転を別の時間へ移すなど、ピーク時の電力需要を抑える判断ができます。対応する機器では、HEMSなどを通じた制御にも活用できます。

**ピークを抑えることと、合計の電力量を減らすことは同じではありません。** 運転時間をずらすだけなら、消費の集中は避けられても、1日で使う電力量が減るとは限りません。

家庭内の連携は[HEMSの役割](/fe/hems/)で、電力網全体の需給調整は[スマートグリッドの仕組み](/fe/smart-grid/)で詳しく整理しています。

## よくある誤解・混同

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="smart-meter-misconception-c1" scope="col" role="columnheader">誤解</th><th id="smart-meter-misconception-c2" scope="col" role="columnheader">正しい理解</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="smart-meter-misconception-r1" scope="row" role="rowheader" headers="smart-meter-misconception-c1"><span class="study-comparison__label" aria-hidden="true">誤解</span>スマートメーターは停電時に家電へ給電する</th>
      <td role="cell" headers="smart-meter-misconception-r1 smart-meter-misconception-c2"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>計測・通信が中心。停電時の給電にはUPSや蓄電設備などが必要</td>
    </tr>
    <tr role="row">
      <th id="smart-meter-misconception-r2" scope="row" role="rowheader" headers="smart-meter-misconception-c1"><span class="study-comparison__label" aria-hidden="true">誤解</span>スマートメーター単体で家電を最適制御する</th>
      <td role="cell" headers="smart-meter-misconception-r2 smart-meter-misconception-c2"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>計測情報を使い、HEMSや対応機器などと連携して管理・制御する</td>
    </tr>
    <tr role="row">
      <th id="smart-meter-misconception-r3" scope="row" role="rowheader" headers="smart-meter-misconception-c1"><span class="study-comparison__label" aria-hidden="true">誤解</span>通信できれば、すべての表示が常にリアルタイム</th>
      <td role="cell" headers="smart-meter-misconception-r3 smart-meter-misconception-c2"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>データの種類・更新間隔・表示は機器やサービスによる</td>
    </tr>
    <tr role="row">
      <th id="smart-meter-misconception-r4" scope="row" role="rowheader" headers="smart-meter-misconception-c1"><span class="study-comparison__label" aria-hidden="true">誤解</span>見える化すれば自動的に節電できる</th>
      <td role="cell" headers="smart-meter-misconception-r4 smart-meter-misconception-c2"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>状況を把握し、設定や使い方を変えるための材料になる</td>
    </tr>
    <tr role="row">
      <th id="smart-meter-misconception-r5" scope="row" role="rowheader" headers="smart-meter-misconception-c1"><span class="study-comparison__label" aria-hidden="true">誤解</span>スマートメーターとスマートグリッドは同じ</th>
      <td role="cell" headers="smart-meter-misconception-r5 smart-meter-misconception-c2"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>前者は計測・通信する装置、後者は電力網全体の仕組み</td>
    </tr>
  </tbody>
</table>

スマートメーターに通信や内部動作用の電源があっても、それは家庭の機器へ電力を供給し続ける機能とは別です。停電時の電源確保は[UPSの役割](/fe/ups/)で確認できます。

## まとめ（試験直前用）

- スマートメーターは、電気使用量を計測・通信する電力量計。
- 自動検針や、HEMSを通じた使用状況の見える化に役立つ。
- 計測情報を需要制御に活用できるが、家庭内の制御には連携する仕組みが必要。
- HEMSは家庭内の管理・制御、スマートグリッドは電力網全体の需給調整。
- 停電時の給電は、スマートメーターの役割ではなくUPSなどが担う。

{% include fe_article_footer.html %}
