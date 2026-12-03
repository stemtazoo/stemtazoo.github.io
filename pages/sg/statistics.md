---
layout: page
title: 情報セキュリティマネジメント試験の合格率・受験者数の推移
description: IPAの情報セキュリティマネジメント試験統計をグラフで確認。年度別合格率、月別の応募者数・受験者数・合格者数、年齢別・経験年数別の傾向を比較できます。
permalink: /sg/statistics/
tags: [sg-statistics]
article_toc: true
date: 2026-12-03
last_modified_at: 2026-12-03
---

情報セキュリティマネジメント試験（SG）の合格率はどのくらい？ 年度や月、年齢、経験年数によってどのような違いがあるのでしょうか。このページでは、IPAが公表する2023年度以降の統計を独自に集計・グラフ化しています。

<link rel="stylesheet" href="{{ '/assets/css/fe-statistics.css?v=' | append: site.github.build_revision | relative_url }}">
<div class="fe-stats" id="fe-statistics" data-article-toc-sections data-revision="{{ site.github.build_revision | escape }}" data-exam="SG" data-source="{{ '/data/ipa-statistics/sg/' | relative_url }}">
  <p class="fs-status" role="status" id="fs-status">統計データを読み込んでいます。表示されない場合は下の集計表または公式資料をご覧ください。</p>
  <section aria-labelledby="fs-latest-title">
    <h2 id="fs-latest-title">最新月の試験結果</h2>
    <p id="fs-latest-period">対象期間は読み込み後に表示します。</p>
    <dl class="fs-kpis" id="fs-kpis"></dl>
    <p id="fs-latest-comparison"></p>
  </section>
  <section aria-labelledby="fs-annual-title">
    <h2 id="fs-annual-title">年度別の合格率比較</h2>
    <p>過去年度は4月〜翌年3月、今年度は公表済みの期間で集計します。集計途中の年度は通年と区別して表示します。</p>
    <div id="fs-annual"></div>
  </section>
  <section aria-labelledby="fs-monthly-title">
    <h2 id="fs-monthly-title">月別の推移・年度比較</h2>
    <p>比較したい年度と表示項目を選んでください。未公表の月は線を描かず、表では「—」と表示します。</p>
    <div class="fs-controls">
      <fieldset class="fs-year-fieldset" id="fs-years" disabled><legend>比較する年度</legend><div class="fs-year-grid" id="fs-year-options"></div><div class="fs-year-actions"><button type="button" id="fs-all-years">全年度</button><button type="button" id="fs-recent-years">直近2年度</button></div></fieldset>
      <label>表示項目 <select id="fs-metric" disabled><option value="rate">合格率</option><option value="applicants">応募者数</option><option value="examinees">受験者数</option><option value="passed">合格者数</option></select></label>
    </div>
    <p id="fs-period-comparison" aria-live="polite"></p>
    <div id="fs-monthly"></div>
  </section>
  <section aria-labelledby="fs-age-title">
    <h2 id="fs-age-title">年齢別の受験者数・合格率</h2>
    <p>集計対象：全体。年代別または1歳刻みで確認できます。受験者数が少ない区分の割合は変動しやすいことに注意してください。</p>
    <div class="fs-controls">
      <label>年度 <select id="fs-age-year" disabled></select></label>
      <label>年齢区分 <select id="fs-age-mode" disabled><option value="decade">年代別</option><option value="single">1歳刻み（原資料の区分）</option></select></label>
      <label>表示項目 <select id="fs-age-metric" disabled><option value="rate">合格率</option><option value="examinees">受験者数</option></select></label>
    </div>
    <p id="fs-age-period" aria-live="polite"></p>
    <div id="fs-age"></div>
  </section>
  <section aria-labelledby="fs-exp-title">
    <h2 id="fs-exp-title">経験年数別の受験者数・合格率</h2>
    <p>集計対象：社会人。経験年数はIPAの原資料の区分を使用します。「無記入」も含みます。経験年数だけで合格しやすさが決まるわけではありません。</p>
    <div class="fs-controls">
      <label>年度 <select id="fs-exp-year" disabled></select></label>
      <label>表示項目 <select id="fs-exp-metric" disabled><option value="rate">合格率</option><option value="examinees">受験者数</option></select></label>
    </div>
    <p id="fs-exp-period" aria-live="polite"></p>
    <div id="fs-exp"></div>
  </section>

</div>
<script defer src="{{ '/assets/js/fe-statistics.js?v=' | append: site.github.build_revision | relative_url }}"></script>

## 年度別の基本統計（初期公開時点）

2026年10月分までのデータです。グラフでは取得済みの最新データを表示します。

| 年度 | 集計期間 | 受験者数 | 合格者数 | 合格率 |
| --- | --- | ---: | ---: | ---: |
| 2023年度 | 通年 | 36,362 | 26,398 | 72.6% |
| 2024年度 | 通年 | 41,657 | 28,731 | 69.0% |
| 2025年度 | 通年 | 45,924 | 32,141 | 70.0% |
| 2026年度 | 4〜10月 | 26,075 | 18,666 | 71.6% |

## 集計方法と注意点

合格率は合格者数を受験者数で割った割合です。複数月や複数の年齢をまとめる場合は人数を合計してから合格率を計算しています。月別合格率の単純平均ではありません。受験者が0人の区分の合格率は「—」と表示します。

年度全体の合格率と年度途中の合格率は対象期間が異なります。月別グラフの選択年度の累計比較では共通して公表されている月だけを比較します。属性は応募時のアンケートに基づく集計であり、個人の合格確率や試験難易度、因果関係を表すものではありません。

## 出典

- [IPA 統計情報（情報セキュリティマネジメント試験）](https://www.ipa.go.jp/shiken/reports/toukei_sg.html)：推移表、年齢別一覧表、経験年数別一覧表を使用。IPA公式資料を当サイトで加工・集計しています。本ページはIPAの公式ページではありません。
- [情報セキュリティマネジメント試験 学習まとめ]({{ '/sg/' | relative_url }})：科目A・科目Bの学習に戻る。
