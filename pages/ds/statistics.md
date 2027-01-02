---
layout: page
title: DS検定の合格率・受験者数・合格ラインの推移
description: DS検定リテラシーレベルの公式実施結果をグラフ化。実施回ごとの受験者数、合格者数、合格率、合格ラインの目安を比較し、過去データの読み方を確認できます。
permalink: /ds/statistics/
tags: [ds]
article_toc: true
date: 2026-12-21
last_modified_at: 2026-12-21
ds_breadcrumb: standard
---

DS検定（データサイエンティスト検定 リテラシーレベル）の合格率はどのくらいでしょうか。このページでは、データサイエンティスト協会が発表した各回の実施結果をグラフ化し、受験者数・合格者数・合格率・合格ラインの目安を比較します。

{% assign ds_stats = site.data.ds_exam_results %}
{% assign results = ds_stats.results %}
{% assign latest = results | last %}
{% assign largest = results | sort: "examinees" | last %}
{% assign count_max = largest.examinees | plus: 999 | divided_by: 1000 | times: 1000 %}

<link rel="stylesheet" href="{{ '/assets/css/fe-statistics.css?v=' | append: site.github.build_revision | relative_url }}">

<div class="fe-stats" data-article-toc-sections data-exam="DS">
  <section aria-labelledby="ds-latest-title">
    <h2 id="ds-latest-title">最新公表回の試験結果</h2>
    <p><strong>第{{ latest.round }}回（{{ latest.period }}実施）</strong> ／ 公式結果の確認日：{{ ds_stats.checked_on }}</p>
    <dl class="fs-kpis">
      <div class="fs-kpi"><dt>受験者数</dt><dd>約{{ latest.examinees }}人</dd></div>
      <div class="fs-kpi"><dt>合格者数</dt><dd>{{ latest.passed }}人</dd></div>
      <div class="fs-kpi"><dt>合格率</dt><dd>約{{ latest.rate }}%</dd></div>
      <div class="fs-kpi"><dt>合格ラインの目安</dt><dd>約{{ latest.cutoff }}%</dd></div>
    </dl>
    <p class="fs-note">合格ラインの目安は正答率です。最新の実施回ではなく、公式結果一覧に掲載されている最終回を表示しています。</p>
  </section>
  <section aria-labelledby="ds-rate-title">
    <h2 id="ds-rate-title">合格率と合格ラインの推移</h2>
    <p>合格率は受験者のうち合格した人の割合、合格ラインの目安は合格に必要とされる正答率の参考値です。どちらも0〜100%の同じ尺度で比較しますが、意味は異なります。</p>
    <div class="fs-bars">
      {% for result in results %}
      <div class="fs-bar-row">
        <div class="fs-bar-label">第{{ result.round }}回（{{ result.period }}）</div>
        <div class="fs-bar-header"><span>合格率</span><span class="fs-bar-number">約{{ result.rate }}%</span></div>
        <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill" style="width:{{ result.rate }}%"></span></div>
        <div class="fs-bar-header"><span>合格ラインの目安</span><span class="fs-bar-number">約{{ result.cutoff }}%</span></div>
        <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill fs-current" style="width:{{ result.cutoff }}%"></span></div>
      </div>
      {% endfor %}
    </div>
  </section>
  <section aria-labelledby="ds-count-title">
    <h2 id="ds-count-title">受験者数・合格者数の推移</h2>
    <p>各回の人数を比較します。棒の長さの基準は全回共通（0〜{{ count_max }}人）です。実施間隔が一定ではないため、暦上の月間隔ではなく実施回の順に並べています。</p>
    <div class="fs-bars">
      {% for result in results %}
      {% assign examinee_width = result.examinees | times: 100.0 | divided_by: count_max %}
      {% assign passed_width = result.passed | times: 100.0 | divided_by: count_max %}
      <div class="fs-bar-row">
        <div class="fs-bar-label">第{{ result.round }}回（{{ result.period }}）</div>
        <div class="fs-bar-header"><span>受験者数</span><span class="fs-bar-number">約{{ result.examinees }}人</span></div>
        <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill" style="width:{{ examinee_width }}%"></span></div>
        <div class="fs-bar-header"><span>合格者数</span><span class="fs-bar-number">{{ result.passed }}人</span></div>
        <div class="fs-bar-track" aria-hidden="true"><span class="fs-bar-fill fs-current" style="width:{{ passed_width }}%"></span></div>
      </div>
      {% endfor %}
    </div>
  </section>
  <section aria-labelledby="ds-table-title">
    <h2 id="ds-table-title">実施回別の統計一覧</h2>
    <p>最新回から順に表示します。スマートフォンでは表を横にスクロールして確認できます。</p>
    <div class="fs-table-wrap" role="region" aria-label="実施回別の統計一覧（横スクロール可）" tabindex="0">
      <table>
        <thead><tr><th scope="col">実施回</th><th scope="col">実施年月</th><th scope="col">受験者数</th><th scope="col">合格者数</th><th scope="col">合格率</th><th scope="col">合格ラインの目安（正答率）</th></tr></thead>
        <tbody>
          {% for result in results reversed %}
          <tr><th scope="row">第{{ result.round }}回</th><td>{{ result.period }}</td><td>約{{ result.examinees }}人</td><td>{{ result.passed }}人</td><td>約{{ result.rate }}%</td><td>約{{ result.cutoff }}%</td></tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
  </section>
</div>

## 統計の読み方と注意点

- **合格率と合格ラインは別の指標**です。合格率が約49%でも、正答率49%で合格できるという意味ではありません。
- 受験者数・合格率・合格ラインは協会が公表する概数をそのまま使っています。受験者数の概数から合格率を再計算したり、合格率を単純平均して全期間の合格率としたりしていません。
- 実施回ごとに問題や受験者の構成が異なるため、合格率の変化だけで試験の難易度や個人の合格可能性を判断することはできません。過去の合格ラインも将来の合格を保証する基準ではありません。
- 公式結果一覧で確認できない回、年齢別・地域別・職種別の内訳、得点分布は推定していません。

## 出典

- [一般社団法人データサイエンティスト協会：DS検定 過去の実施結果]({{ ds_stats.source }})：第{{ results.first.round }}回から第{{ latest.round }}回までの公表値を基に、当サイトで独自にグラフ化しています。本ページは協会の公式ページではありません。
- [DS検定 学習まとめ]({{ '/ds/' | relative_url }})：試験範囲や分野別の学習に戻る。
- [数字やグラフの持つメッセージを理解する]({{ '/ds/interpret-statistics/' | relative_url }})：統計の読み取り方を学ぶ。
