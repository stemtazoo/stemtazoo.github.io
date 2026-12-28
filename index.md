---
layout: default
title: HOME
description: AI・データサイエンス・IT学習ノートのトップページです。G検定、DS検定、基本情報技術者試験、情報セキュリティマネジメント試験の頻出テーマを分野別に整理し、基礎理解、用語の比較、演習前の確認、試験直前の復習まで迷わず進められる学習導線をまとめています。各テーマの記事一覧から、苦手分野をすぐに見直せます。
permalink: /
---

<link rel="stylesheet" href="{{ '/assets/css/portal-freshness.css' | relative_url }}">
<script src="{{ '/assets/js/portal-freshness.js' | relative_url }}" defer></script>

<section class="fresh-hero" aria-labelledby="home-purpose">
  <h2 id="home-purpose">AI・データサイエンス・IT学習ノート</h2>
  <p>G検定・DS検定・基本情報技術者試験・情報セキュリティマネジメント試験を、図解・具体例・似た用語の比較で学べます。</p>
  <a class="fresh-primary" href="{{ '/search/' | relative_url }}">学習したい用語をサイト内検索する</a>
  <p class="fresh-shortcuts"><a href="#fresh-news-title">試験のお知らせ</a> ／ <a href="#fresh-schedule-title">試験日程</a> ／ <a href="#home-updates-title">新着・更新記事</a></p>
</section>

<section class="fresh-section" aria-labelledby="home-study-title">
  <h2 id="home-study-title">資格試験から学ぶ</h2>
  <div class="fresh-grid fresh-study-grid">
    <article class="fresh-card" data-exam="gk">
      <h3><a href="{{ '/gk/' | relative_url }}">G検定</a></h3>
      <p>AI・機械学習・深層学習・法律と倫理</p>
      <a href="{{ '/gk/statistics/' | relative_url }}">G検定の統計情報</a>
    </article>
    <article class="fresh-card" data-exam="ds">
      <h3><a href="{{ '/ds/' | relative_url }}">DS検定 リテラシー</a></h3>
      <p>データサイエンス・データ活用・SQL・統計</p>
      <a href="{{ '/ds/statistics/' | relative_url }}">DS検定の統計情報</a>
    </article>
    <article class="fresh-card" data-exam="fe">
      <h3><a href="{{ '/fe/' | relative_url }}">基本情報技術者試験（FE）</a></h3>
      <p>ITの基礎・科目A・科目Bのアルゴリズム</p>
      <a href="{{ '/fe/statistics/' | relative_url }}">FE試験の統計情報</a>
    </article>
    <article class="fresh-card" data-exam="sg">
      <h3><a href="{{ '/sg/' | relative_url }}">情報セキュリティマネジメント試験（SG）</a></h3>
      <p>情報セキュリティ・リスク管理・ケース問題</p>
      <a href="{{ '/sg/statistics/' | relative_url }}">SG試験の統計情報</a>
    </article>
  </div>
</section>

{% include exam_news.html %}
{% include exam_schedule.html %}
{% include portal_updates.html %}

<section class="fresh-section" aria-labelledby="home-review-title">
  <h2 id="home-review-title">目的別に学習する</h2>
  <ul class="fresh-grid fresh-link-list">
    <li><a href="{{ '/gk/concepts-final-cheatsheet/' | relative_url }}">G検定の試験直前チェック</a></li>
    <li><a href="{{ '/ds/skillcheck/' | relative_url }}">DS検定のスキルチェック</a></li>
    <li><a href="{{ '/fe/' | relative_url }}#科目b対策">FEの科目B対策</a></li>
    <li><a href="{{ '/sg/case-solving-template/' | relative_url }}">SGのケース問題対策</a></li>
  </ul>
</section>

<section class="fresh-section" aria-labelledby="about-site-heading">
  <h2 id="about-site-heading">このサイトについて</h2>
  <p>サイトの目的・運営者・参考資料・生成AIの利用方針を紹介しています。</p>
  <p><a href="{{ '/about/' | relative_url }}">運営者と記事制作方針を見る</a> ／ <a href="{{ '/posts/' | relative_url }}">制作記録・お知らせ</a></p>
</section>
