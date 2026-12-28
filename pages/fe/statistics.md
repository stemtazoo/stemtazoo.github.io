---
layout: page
title: 基本情報技術者試験の合格率・受験者数の推移
description: IPAの基本情報技術者試験統計をグラフで確認。最新月の評価点分布、年度別合格率、月別の応募者数・受験者数・合格者数、年齢別・経験年数別・都道府県別・勤務先別・業務別・在学中の学校別・最終学歴別・従業員数別・都道府県ごとの勤務先別の傾向を比較できます。
permalink: /fe/statistics/
tags: [fe-statistics]
article_toc: true
date: 2026-12-03
last_modified_at: 2026-12-28
---

基本情報技術者試験（FE）の合格率はどのくらい？ 年度や月、年齢、経験年数、都道府県、勤務先、業務によってどのような違いがあるのでしょうか。このページでは、IPAが公表する2023年度以降の統計を独自に集計・グラフ化しています。

<link rel="stylesheet" href="{{ '/assets/css/fe-statistics.css?v=' | append: site.github.build_revision | relative_url }}">
<div class="fe-stats" id="fe-statistics" data-article-toc-sections data-revision="{{ site.github.build_revision | escape }}" data-source="{{ '/data/ipa-statistics/fe/' | relative_url }}">
  <p class="fs-status" role="status" id="fs-status">統計データを読み込んでいます。表示されない場合は下の集計表または公式資料をご覧ください。</p>
  <section aria-labelledby="fs-latest-title">
    <h2 id="fs-latest-title">最新月の試験結果</h2>
    <p id="fs-latest-period">対象期間は読み込み後に表示します。</p>
    <dl class="fs-kpis" id="fs-kpis"></dl>
    <p id="fs-latest-comparison"></p>
    <div id="fs-score-distribution" data-source="{{ '/data/ipa-score-distribution/fe/latest.json' | relative_url }}">
      <h3>最新月の評価点分布（科目A・科目B）</h3>
      <p class="fs-note">評価点帯ごとの人数を比較します。0〜299点と900〜1,000点は他の区分と幅が異なります。人数または科目ごとの構成比で比較できます。</p>
      <p id="fs-score-period" role="status">評価点分布を読み込んでいます。</p>
      <div class="fs-controls">
        <label>表示する科目 <select id="fs-score-subject" disabled><option value="both">科目A・科目B</option><option value="a">科目Aのみ</option><option value="b">科目Bのみ</option></select></label>
        <label>表示項目 <select id="fs-score-metric" disabled><option value="count">人数</option><option value="share">構成比（%）</option></select></label>
      </div>
      <p class="fs-note">構成比は各科目で評価点がある人数を分母として計算します。表示科目を切り替えても、同じ表示項目内では棒の長さの基準は変わりません。</p>
      <div id="fs-score-chart"></div>
      <p class="fs-note">科目ごとに評価点のある人数が異なります。欠席や退室により評価点がない人は含みません。科目別の分布から試験全体の合格率は求められません。</p>
      <p><a id="fs-score-source" href="https://www.ipa.go.jp/shiken/reports/toukei_fe.html">IPA公式の評価点分布資料</a></p>
      <div id="fs-score-history" data-source="{{ '/data/ipa-score-distribution/fe/history.json' | relative_url }}">
        <h3>評価点分布の月別比較</h3>
        <p id="fs-score-history-status" role="status">保存済みの評価点分布を読み込んでいます。</p>
        <div id="fs-score-history-controls" hidden>
          <p class="fs-note">取得済みの2か月を比較します。構成比は各月・各科目の評価点がある人数を分母とします。未取得月は補完しません。</p>
          <div class="fs-controls">
            <label>比較元 <select id="fs-score-history-first"></select></label>
            <label>比較先 <select id="fs-score-history-second"></select></label>
            <label>科目 <select id="fs-score-history-subject"><option value="a">科目A</option><option value="b">科目B</option></select></label>
            <label>表示項目 <select id="fs-score-history-metric"><option value="share">構成比（%）</option><option value="count">人数</option></select></label>
          </div>
          <div id="fs-score-history-chart"></div>
          <p class="fs-note">600点以上の割合は科目別の集計であり、試験全体の合格率ではありません。得点帯の幅は一部異なります。</p>
        </div>
      </div>
    </div>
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
  <section aria-labelledby="fs-pref-title">
    <h2 id="fs-pref-title">都道府県別の受験者数・合格率</h2>
    <p>集計対象：全体。選択した都道府県と全国の統計を同じ年度・期間で比較できます。地域別の人数は人口で補正していません。</p>
    <div class="fs-controls">
      <label>年度 <select id="fs-pref-year" disabled></select></label>
      <label>都道府県 <select id="fs-pref-region" disabled></select></label>
      <label>表示項目 <select id="fs-pref-metric" disabled><option value="rate">合格率</option><option value="examinees">受験者数</option><option value="applicants">応募者数</option><option value="passed">合格者数</option></select></label>
    </div>
    <p id="fs-pref-period" aria-live="polite"></p>
    <div id="fs-pref"></div>
    <details id="fs-pref-all">
      <summary>全47都道府県を比較する</summary>
      <div class="fs-controls">
        <label>並び順 <select id="fs-pref-sort" disabled><option value="source">地域順</option><option value="desc">表示項目の多い順・高い順</option><option value="asc">表示項目の少ない順・低い順</option></select></label>
      </div>
      <p class="fs-note">全国合計は一覧に含めません。人数が少ない地域の合格率は変動しやすく、合格率の差は試験の難易度や個人の合格可能性を示すものではありません。</p>
      <div id="fs-pref-list"></div>
    </details>
  </section>
  <section aria-labelledby="fs-industry-title">
    <h2 id="fs-industry-title">勤務先別・社会人と学生の比較</h2>
    <p>IPAの勤務先別一覧表に基づき、社会人と学生の統計を比較します。社会人区分には「無職、その他無記入」も含まれます。</p>
    <div class="fs-controls">
      <label>年度 <select id="fs-industry-year" disabled></select></label>
      <label>表示項目 <select id="fs-industry-metric" disabled><option value="rate">合格率</option><option value="examinees">受験者数</option><option value="applicants">応募者数</option><option value="passed">合格者数</option></select></label>
    </div>
    <p id="fs-industry-period" aria-live="polite"></p>
    <div id="fs-industry"></div>
    <h3>勤務先・学校の内訳</h3>
    <div class="fs-controls">
      <label>集計対象 <select id="fs-industry-group" disabled><option value="社会人">社会人</option><option value="学生">学生</option></select></label>
      <label>並び順 <select id="fs-industry-sort" disabled><option value="source">原資料の順</option><option value="desc">表示項目の多い順・高い順</option><option value="asc">表示項目の少ない順・低い順</option></select></label>
    </div>
    <p class="fs-note">無記入を含む原資料の区分を使用します。受験者数が少ない区分の合格率は変動しやすく、勤務先や学校による因果関係を示すものではありません。</p>
    <div id="fs-industry-breakdown"></div>
  </section>
  <section aria-labelledby="fs-occ-title">
    <h2 id="fs-occ-title">業務別の受験者数・合格率</h2>
    <p>集計対象：社会人（IPAの業務別一覧表）。勤務先の業種ではなく、従事する業務の区分で比較します。「その他・無記入」も含みます。</p>
    <div class="fs-controls">
      <label>年度 <select id="fs-occ-year" disabled></select></label>
      <label>表示項目 <select id="fs-occ-metric" disabled><option value="rate">合格率</option><option value="examinees">受験者数</option><option value="applicants">応募者数</option><option value="passed">合格者数</option></select></label>
    </div>
    <p id="fs-occ-period" aria-live="polite">統計データを読み込んでいます。</p>
    <div id="fs-occ"></div>
    <h3>業務の内訳</h3>
    <div class="fs-controls">
      <label>表示区分 <select id="fs-occ-group" disabled><option value="all">全業務</option><option value="34">システム関連業務（原資料の第1小計）</option><option value="61">その他の業務（原資料の第2小計）</option></select></label>
      <label>並び順 <select id="fs-occ-sort" disabled><option value="source">原資料の順</option><option value="desc">表示項目の多い順・高い順</option><option value="asc">表示項目の少ない順・低い順</option></select></label>
    </div>
    <p class="fs-note">小計は内訳に重複して含めません。第2小計にはIT関連の営業・販売なども含まれます。少人数の区分の合格率には注意してください。</p>
    <div id="fs-occ-breakdown"></div>
  </section>
  <section aria-labelledby="fs-student-title">
    <h2 id="fs-student-title">在学中の学校・専攻別の受験者数・合格率</h2>
    <p>集計対象：学生。勤務先別一覧表の学校区分より詳しい、在学中の学校別一覧表の18区分を使用します。大学では理工系・文系と情報系の違いも確認できます。</p>
    <div class="fs-controls">
      <label>年度 <select id="fs-student-year" disabled></select></label>
      <label>学校区分 <select id="fs-student-school" disabled><option value="大学">大学</option><option value="大学院">大学院</option><option value="短大">短大</option><option value="高専">高専</option><option value="専門学校">専門学校</option><option value="高校">高校</option><option value="小・中学校">小・中学校</option><option value="その他無記入">その他無記入</option><option value="all">全区分</option></select></label>
      <label>表示項目 <select id="fs-student-metric" disabled><option value="rate">合格率</option><option value="examinees">受験者数</option><option value="applicants">応募者数</option><option value="passed">合格者数</option></select></label>
      <label>並び順 <select id="fs-student-sort" disabled><option value="source">原資料の順</option><option value="desc">表示項目の多い順・高い順</option><option value="asc">表示項目の少ない順・低い順</option></select></label>
    </div>
    <p id="fs-student-period" aria-live="polite">統計データを読み込んでいます。</p>
    <div id="fs-student"></div>
    <p class="fs-note">学生全体は比較用の基準です。内訳には合計を含めません。無記入や少人数の区分も保持します。専攻と合格率の差は因果関係を示すものではありません。</p>
    <div id="fs-student-breakdown"></div>
  </section>
  <section aria-labelledby="fs-education-title">
    <h2 id="fs-education-title">最終学歴・専攻別の受験者数・合格率</h2>
    <p>集計対象：社会人。最終学歴別一覧表の18区分を使用します。在学中の学校別とは集計対象が異なります。大学では理工系・文系と情報系の違いも確認できます。</p>
    <div class="fs-controls">
      <label>年度 <select id="fs-education-year" disabled></select></label>
      <label>最終学歴 <select id="fs-education-school" disabled><option value="大学">大学</option><option value="大学院">大学院</option><option value="短大">短大</option><option value="高専">高専</option><option value="専門学校">専門学校</option><option value="高校">高校</option><option value="小・中学校">小・中学校</option><option value="その他">その他</option><option value="all">全区分</option></select></label>
      <label>表示項目 <select id="fs-education-metric" disabled><option value="rate">合格率</option><option value="examinees">受験者数</option><option value="applicants">応募者数</option><option value="passed">合格者数</option></select></label>
      <label>並び順 <select id="fs-education-sort" disabled><option value="source">原資料の順</option><option value="desc">表示項目の多い順・高い順</option><option value="asc">表示項目の少ない順・低い順</option></select></label>
    </div>
    <p id="fs-education-period" aria-live="polite">統計データを読み込んでいます。</p>
    <div id="fs-education"></div>
    <p class="fs-note">社会人全体は比較用の基準です。内訳には合計を含めません。「その他」は原資料の区分です。学歴・専攻と合格率の差は因果関係を示すものではありません。</p>
    <div id="fs-education-breakdown"></div>
  </section>
  <section aria-labelledby="fs-company-title">
    <h2 id="fs-company-title">従業員数別の受験者数・合格率</h2>
    <p>集計対象：社会人。IPAの従業員数別一覧表に基づき、勤務先の規模別に比較します。企業数ではなく受験者などの人数を集計しています。</p>
    <div class="fs-controls">
      <label>年度 <select id="fs-company-year" disabled></select></label>
      <label>表示項目 <select id="fs-company-metric" disabled><option value="rate">合格率</option><option value="examinees">受験者数</option><option value="applicants">応募者数</option><option value="passed">合格者数</option></select></label>
      <label>並び順 <select id="fs-company-sort" disabled><option value="source">原資料の順</option><option value="desc">表示項目の多い順・高い順</option><option value="asc">表示項目の少ない順・低い順</option></select></label>
    </div>
    <p id="fs-company-period" aria-live="polite">統計データを読み込んでいます。</p>
    <div id="fs-company"></div>
    <p class="fs-note">「無記入」も原資料の区分として表示します。無記入の割合が大きいため、回答のある区分だけで社会人全体の傾向を判断することはできません。</p>
    <div id="fs-company-breakdown"></div>
  </section>
  <section aria-labelledby="fs-regional-title">
    <h2 id="fs-regional-title">都道府県×勤務先別の受験者数・合格率</h2>
    <p>IPAの都道府県別勤務先一覧表から、同じ年度・勤務先区分で全国と各都道府県を比較します。社会人区分には「無職、その他無記入」も含まれます。</p>
    <details id="fs-regional-load">
      <summary>都道府県×勤務先別の詳細分析を開く</summary>
      <p id="fs-regional-status" role="status">開くと詳細データを読み込みます（約1MB）。</p>
      <button type="button" id="fs-regional-retry" hidden>再読み込み</button>
      <div class="fs-controls">
        <label>年度 <select id="fs-regional-year" disabled></select></label>
        <label>都道府県 <select id="fs-regional-region" disabled></select></label>
        <label>集計対象 <select id="fs-regional-group" disabled><option value="社会人">社会人</option><option value="学生">学生</option></select></label>
        <label>勤務先・学校区分 <select id="fs-regional-category" disabled></select></label>
        <label>表示項目 <select id="fs-regional-metric" disabled><option value="rate">合格率</option><option value="examinees">受験者数</option><option value="applicants">応募者数</option><option value="passed">合格者数</option></select></label>
      </div>
      <p id="fs-regional-period" aria-live="polite"></p>
      <div id="fs-regional"></div>
      <h3>選択区分の都道府県別比較</h3>
      <div class="fs-controls">
        <label>並び順 <select id="fs-regional-sort" disabled><option value="source">地域順</option><option value="desc">表示項目の多い順・高い順</option><option value="asc">表示項目の少ない順・低い順</option></select></label>
      </div>
      <p class="fs-note">全国合計は47都道府県の人数を合計してから合格率を算出します。受験者が0人の区分は「—」、少人数の区分には注意表示を付けます。人口補正はしていません。</p>
      <div id="fs-regional-breakdown"></div>
    </details>
  </section>
</div>
<script defer src="{{ '/assets/js/fe-statistics.js?v=' | append: site.github.build_revision | relative_url }}"></script>

## 年度別の基本統計

2026年11月分までのデータです。

| 年度 | 集計期間 | 受験者数 | 合格者数 | 合格率 |
| --- | --- | ---: | ---: | ---: |
| 2023年度 | 通年 | 121,611 | 57,278 | 47.1% |
| 2024年度 | 通年 | 133,732 | 54,501 | 40.8% |
| 2025年度 | 通年 | 147,186 | 56,370 | 38.3% |
| 2026年度 | 4〜11月 | 91,405 | 36,232 | 39.6% |

## 集計方法と注意点

合格率は合格者数を受験者数で割った割合です。複数月や複数の年齢をまとめる場合は人数を合計してから合格率を計算しています。月別合格率の単純平均ではありません。受験者が0人の区分の合格率は「—」と表示します。

年度全体の合格率と年度途中の合格率は対象期間が異なります。月別グラフの選択年度の累計比較では共通して公表されている月だけを比較します。属性は応募時のアンケートに基づく集計であり、個人の合格確率や試験難易度、因果関係を表すものではありません。

📌 **Instagramでも5枚のカルーセルで復習できます。**  
[基本情報の合格率｜基本情報対策カルーセルを見る](https://www.instagram.com/p/DhfWjJZiYph/)

---

## 出典

- [IPA 統計情報（基本情報技術者試験）](https://www.ipa.go.jp/shiken/reports/toukei_fe.html)：推移表、年齢別一覧表、経験年数別一覧表、都道府県別一覧表、勤務先別一覧表、業務別一覧表、在学中の学校別一覧表、最終学歴別一覧表、従業員数別一覧表、都道府県別勤務先一覧表を使用。IPA公式資料を当サイトで加工・集計しています。本ページはIPAの公式ページではありません。
- [基本情報技術者試験 学習まとめ]({{ '/fe/' | relative_url }})：科目A・科目Bの学習に戻る。
