---
layout: page
title: G検定の合格率・受験者数の推移
description: JDLAのG検定実施結果を2017年からグラフ化。最新回の合格率、年別・開催回別の申込者数・受験者数・合格者数、累計推移、年代・職種・役職・業種別の合格者構成を確認できます。
permalink: /gk/statistics/
tags: [gk, gk-statistics]
article_toc: true
date: 2026-12-21
last_modified_at: 2026-12-30
---

G検定の合格率や受験者数はどのように変化しているのでしょうか。このページでは、日本ディープラーニング協会（JDLA）の開催結果を基に、2017年の初回から最新公表回までの実績を独自に集計・グラフ化しています。

{% assign stats = site.data.gk_exam_results %}
{% assign results = stats.rounds %}
{% assign latest = results | last %}
{% assign years = results | map: "year" | uniq %}
{% assign count_max = results | sort: "examinees" | last %}
{% assign round_max = count_max.examinees | plus: 999 | divided_by: 1000 | times: 1000 %}
{% assign annual_max = 0 %}
{% for year in years %}
  {% assign total = 0 %}
  {% for result in results %}
    {% if result.year == year %}
      {% assign total = total | plus: result.examinees %}
    {% endif %}
  {% endfor %}
  {% if total > annual_max %}{% assign annual_max = total %}{% endif %}
{% endfor %}
{% assign annual_max = annual_max | plus: 9999 | divided_by: 10000 | times: 10000 %}
{% assign cumulative_max = stats.cumulative.examinees | plus: 9999 | divided_by: 10000 | times: 10000 %}

<link rel="stylesheet" href="{{ '/assets/css/fe-statistics.css?v=' | append: site.github.build_revision | relative_url }}">

<div class="fe-stats" data-article-toc-sections data-exam="GK">
  <section aria-labelledby="gk-latest-title">
    <h2 id="gk-latest-title">最新公表回の試験結果</h2>
    <p><strong>{{ latest.year }}年 {{ latest.round }}（{{ latest.format }}）</strong> ／ {{ stats.latest_period }}実施</p>
    <p class="fs-note">公式発表：{{ stats.published_on }} ／ 確認日：{{ stats.checked_on }}</p>
    <dl class="fs-kpis">
      <div class="fs-kpi"><dt>申込者数</dt><dd>{{ latest.applicants }}人</dd></div>
      <div class="fs-kpi"><dt>受験者数</dt><dd>{{ latest.examinees }}人</dd></div>
      <div class="fs-kpi"><dt>合格者数</dt><dd>{{ latest.passed }}人</dd></div>
      <div class="fs-kpi"><dt>合格率</dt><dd>{{ latest.rate }}%</dd></div>
    </dl>
    <div class="fs-bars">
      <div class="fs-bar-row">
        <div class="fs-bar-header"><span class="fs-bar-label">合格率</span><span class="fs-bar-number">{{ latest.rate }}%</span></div>
        <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill fs-current" style="width:{{ latest.rate }}%"></span></div>
      </div>
    </div>
    <p>初回からの累計：受験者数 <strong>{{ stats.cumulative.examinees }}人</strong>、合格者数 <strong>{{ stats.cumulative.passed }}人</strong>（JDLA公表値）。</p>
    <p class="fs-note">合格率は合格者数÷受験者数×100です。申込者数を分母にした割合や、試験の正答率とは異なります。</p>
  </section>
  <section aria-labelledby="gk-annual-title">
    <h2 id="gk-annual-title">年別の受験者数・合格率の推移</h2>
    <p>暦年（1〜12月）の公表済み開催結果を集計します。最新年は最新公表回までの実績です。開催回数や受験形式は年によって異なります。</p>
    <p class="fs-note">人数の棒の尺度は全年共通（0〜{{ annual_max }}人）、合格率の棒は0〜100%です。</p>
    <div class="fs-bars">
      {% for year in years %}
      {% assign applicants = 0 %}
      {% assign examinees = 0 %}
      {% assign passed = 0 %}
      {% for result in results %}
        {% if result.year == year %}
          {% assign applicants = applicants | plus: result.applicants %}
          {% assign examinees = examinees | plus: result.examinees %}
          {% assign passed = passed | plus: result.passed %}
        {% endif %}
      {% endfor %}
      {% assign rate = passed | times: 100.0 | divided_by: examinees | round: 2 %}
      {% assign examinee_width = examinees | times: 100.0 | divided_by: annual_max %}
      {% assign passed_width = passed | times: 100.0 | divided_by: annual_max %}
      <div class="fs-bar-row">
        <div class="fs-bar-label">{{ year }}年{% if year == latest.year %}（最新公表回まで）{% endif %}</div>
        <p class="fs-note">申込者数：{{ applicants }}人</p>
        <div class="fs-bar-header"><span>受験者数</span><span class="fs-bar-number">{{ examinees }}人</span></div>
        <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill" style="width:{{ examinee_width }}%"></span></div>
        <div class="fs-bar-header"><span>合格者数</span><span class="fs-bar-number">{{ passed }}人</span></div>
        <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill fs-current" style="width:{{ passed_width }}%"></span></div>
        <div class="fs-bar-header"><span>合格率（別尺度）</span><span class="fs-bar-number">{{ rate }}%</span></div>
        <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill" style="width:{{ rate }}%"></span></div>
      </div>
      {% endfor %}
    </div>
  </section>
  <section aria-labelledby="gk-cumulative-title">
    <h2 id="gk-cumulative-title">累計受験者数・累計合格者数の推移</h2>
    <p>初回から各年の最終公表回までの人数を足し上げています。棒の長さの基準は共通（0〜{{ cumulative_max }}人）です。延べ人数であり、重複受験を除いた個人の数ではありません。</p>
    {% assign cum_examinees = 0 %}
    {% assign cum_passed = 0 %}
    <div class="fs-bars">
      {% for year in years %}
      {% for result in results %}
        {% if result.year == year %}
          {% assign cum_examinees = cum_examinees | plus: result.examinees %}
          {% assign cum_passed = cum_passed | plus: result.passed %}
        {% endif %}
      {% endfor %}
      {% assign cum_examinee_width = cum_examinees | times: 100.0 | divided_by: cumulative_max %}
      {% assign cum_passed_width = cum_passed | times: 100.0 | divided_by: cumulative_max %}
      <div class="fs-bar-row">
        <div class="fs-bar-label">{{ year }}年{% if year == latest.year %}（最新公表回まで）{% endif %}</div>
        <div class="fs-bar-header"><span>累計受験者数</span><span class="fs-bar-number">{{ cum_examinees }}人</span></div>
        <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill" style="width:{{ cum_examinee_width }}%"></span></div>
        <div class="fs-bar-header"><span>累計合格者数</span><span class="fs-bar-number">{{ cum_passed }}人</span></div>
        <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill fs-current" style="width:{{ cum_passed_width }}%"></span></div>
      </div>
      {% endfor %}
    </div>
  </section>
  <section aria-labelledby="gk-round-title">
    <h2 id="gk-round-title">開催回別の受験者数・合格率</h2>
    <p>確認したい年を開くとグラフと集計表を表示します。人数の棒は0〜{{ round_max }}人、合格率は0〜100%の共通尺度です。</p>
    <p class="fs-note">2025年の会場試験は別行、2026年の第2・3・5回はオンラインと会場を別行として表示します。形式別内訳の掲載がない回には形式名を付けていません。</p>
    {% for year in years reversed %}
    <details{% if year == latest.year %} open{% endif %}>
      <summary>{{ year }}年の開催回別データ</summary>
      <div class="fs-bars">
        {% for result in results %}
        {% if result.year == year %}
        {% assign examinee_width = result.examinees | times: 100.0 | divided_by: round_max %}
        {% assign passed_width = result.passed | times: 100.0 | divided_by: round_max %}
        <div class="fs-bar-row">
          <div class="fs-bar-label">{{ result.round }}{% if result.format != "" %}（{{ result.format }}）{% endif %}</div>
          <div class="fs-bar-header"><span>受験者数</span><span class="fs-bar-number">{{ result.examinees }}人</span></div>
          <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill" style="width:{{ examinee_width }}%"></span></div>
          <div class="fs-bar-header"><span>合格者数</span><span class="fs-bar-number">{{ result.passed }}人</span></div>
          <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill fs-current" style="width:{{ passed_width }}%"></span></div>
          <div class="fs-bar-header"><span>合格率（別尺度）</span><span class="fs-bar-number">{{ result.rate }}%</span></div>
          <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill" style="width:{{ result.rate }}%"></span></div>
        </div>
        {% endif %}
        {% endfor %}
      </div>
      <p class="fs-note">表は横にスクロールして確認できます。</p>
      <div class="fs-table-wrap" role="region" aria-label="{{ year }}年の開催回別統計（横スクロール可）" tabindex="0">
        <table>
          <thead><tr><th scope="col">開催回・形式</th><th scope="col">申込者数</th><th scope="col">受験者数</th><th scope="col">合格者数</th><th scope="col">合格率</th></tr></thead>
          <tbody>
            {% for result in results %}
            {% if result.year == year %}
            <tr><th scope="row">{{ result.round }}{% if result.format != "" %}（{{ result.format }}）{% endif %}</th><td>{{ result.applicants }}</td><td>{{ result.examinees }}</td><td>{{ result.passed }}</td><td>{{ result.rate }}%</td></tr>
            {% endif %}
            {% endfor %}
          </tbody>
        </table>
      </div>
    </details>
    {% endfor %}
  </section>
  {% for group in stats.groups %}
  <section aria-labelledby="gk-{{ group.id }}-title">
    <h2 id="gk-{{ group.id }}-title">{{ group.label }}別の合格者数・構成比</h2>
    <p>対象：{{ latest.year }}年 {{ latest.round }}の合格者（{{ latest.passed }}人）。棒は合格者全体に占める割合（0〜100%）です。{{ group.label }}別の合格率ではありません。</p>
    {% if group.id == "age" %}
      {% assign items = group.rows %}
    {% else %}
      {% assign items = group.rows | sort: "count" | reverse %}
    {% endif %}
    <div class="fs-bars">
      {% for item in items %}
      <div class="fs-bar-row">
        <div class="fs-bar-header"><span class="fs-bar-label">{{ item.label }}</span><span class="fs-bar-number">{{ item.count }}人（{{ item.share }}%）</span></div>
        <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill" style="width:{{ item.share }}%"></span></div>
      </div>
      {% endfor %}
    </div>
  </section>
  {% endfor %}
</div>

## 集計方法と注意点

- 2017〜2023年は2025年第6回の公式発表、2024年以降は最新の2026年第6回の公式発表を使用しています。同じ開催回を重複計上していません。
- 年別の合格率は、年間の合格者数を年間の受験者数で割って算出しています。回別合格率の単純平均ではありません。
- 年別の比較では開催回数や受験形式、参加者構成の違いに注意してください。合格率の差だけで試験難易度や個人の合格可能性を判断することはできません。
- 属性別の構成比はJDLA公表値です。端数処理により合計が100%にならない場合があります。属性別の受験者数・合格率や得点分布は、この資料で確認できないため推定していません。

📌 **Instagramでも5枚のカルーセルで復習できます。**  
[G検定の合格率｜カルーセルを見る](https://www.instagram.com/p/DhjlLdCkz2m/)

---

## 出典

- [JDLA：2026年第6回 G検定 開催結果]({{ stats.source }})（最新回、2024〜2026年の実績、属性別合格者構成）
- [JDLA：2025年第6回 G検定 開催結果]({{ stats.historical_source }})（2017〜2023年の開催実績）
- [G検定公式ページ](https://www.jdla.org/certificate/general/)：試験概要・受験案内

このページはJDLAの公式ページではありません。公式公表値を当サイトで集計・可視化しています。

[G検定 学習まとめに戻る]({{ '/gk/' | relative_url }})
