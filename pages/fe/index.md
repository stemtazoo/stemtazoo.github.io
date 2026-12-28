---
layout: page
title: 基本情報技術者試験 学習まとめ
description: 基本情報技術者試験（FE）の学習記事を、科目Aのテクノロジ・マネジメント・ストラテジ・情報セキュリティと、科目Bのアルゴリズム・データ構造・疑似言語・トレースに分けた総合索引です。用語の選択肢判断からプログラム読解へ進む学習順、分野別の頻出テーマ、苦手論点の関連記事を一覧から探し、試験対策に活用できます。
permalink: /fe/
tags: [fe]
last_modified_at: 2026-12-28
---

# 基本情報技術者試験 学習まとめ

<link rel="stylesheet" href="{{ '/assets/css/portal-freshness.css' | relative_url }}">
<script src="{{ '/assets/js/portal-freshness.js' | relative_url }}" defer></script>

{% include exam_schedule.html exam="fe" %}
{% include exam_news.html exam="fe" %}

<div class="portal-card-grid">
  <section class="portal-card">
    <h3>はじめてのFE試験</h3>
    <p>試験の全体像をつかみ、科目Aと科目Bで何を意識して学ぶかを整理します。</p>
    <a class="portal-card__button" href="#基本情報技術者試験とは">FE試験の概要を見る</a>
  </section>
  <section class="portal-card">
    <h3>FE試験の統計情報</h3>
    <p>IPA公表の合格率・受験者数の推移や、年齢・経験年数別の統計をグラフで確認できます。</p>
    <a class="portal-card__button" href="{{ '/fe/statistics/' | relative_url }}">統計情報を見る</a>
  </section>
  <section class="portal-card">
    <h3>科目Aの基礎固め</h3>
    <p>用語を丸暗記するのではなく、テクノロジ・マネジメント・ストラテジの違いを切り分けます。</p>
    <a class="portal-card__button" href="#科目a対策">科目Aの基礎を見る</a>
  </section>
  <section class="portal-card">
    <h3>科目Bの考え方</h3>
    <p>アルゴリズムや疑似言語は、いきなりコードを書く前に処理の流れを追う練習から始めます。</p>
    <a class="portal-card__button" href="#科目b対策">科目Bの考え方を見る</a>
  </section>
  <section class="portal-card">
    <h3>サイト内検索</h3>
    <p>FE、SG試験、G検定、DS検定の記事をキーワードで横断検索できます。</p>
    <a class="portal-card__button" href="{{ '/search/' | relative_url }}">サイト内の記事を検索する</a>
  </section>
</div>

## 基本情報技術者試験とは

[IPA「試験要綱 Ver.1.5.7」](https://www.ipa.go.jp/shiken/syllabus/dbu78f0000005u03-att/youkou_ver1_5_7.pdf)では、基本情報技術者試験（FE）の対象者像を、ITを活用したサービス、製品、システム、ソフトウェアを作る人材に必要な「基本的知識・技能」をもち、実践的な活用能力を身に付けた人としています。FEは、IT用語の暗記だけでなく、システムの企画・設計・開発・運用に知識を活用できるかを確認する試験です。

現行制度では通常CBT方式で随時実施され、科目Aと科目Bの2つの試験で構成されています。[IPAの試験要綱](https://www.ipa.go.jp/shiken/syllabus/dbu78f0000005u03-att/youkou_ver1_5_7.pdf)では、科目Aは90分・60問、科目Bは100分・20問で、両科目とも多肢選択式とされています。実施方式や出題範囲は改訂されることがあるため、学習時には最新版の公式資料も確認してください。

**2027年の受験案内（CBT再開）：** システムの入れ替えに伴い、2026年12月28日からCBT試験は一時休止します。受験申込受付は2027年1月15日、試験は1月19日に再開予定です。会場ごとの年内最終日や予約変更などの詳細は、[IPAの公式案内](https://www.ipa.go.jp/shiken/2026/cbt-202701-yotei.html)をご確認ください。

**新しい申込受付サイトとマイページ：** IPAは2027年1月7日に新しい申込受付サイトを開設予定です（1月6日以前はアクセスできません）。従来のFE・SGのマイページアカウントは引き続き利用できます。サイト開設日とFE・SGの受験申込受付開始予定日（1月15日）は異なります。

既存のマイページは2026年12月28日12時から2027年1月12日10時までメンテナンス予定です（日本時間、作業状況により前後する場合があります）。期間中は利用できないため、必要な領収書・試験実施証明書は休止前に受験結果一覧から取得しておきましょう。詳しくは[IPAの新サイト開設案内](https://www.ipa.go.jp/news/2026/shiken_20261224-2.html)、[メンテナンスのお知らせ](https://www.ipa.go.jp/news/2026/shiken_20261225.html)、[FEの試験概要（試験実施委託先）](https://cbt-s.com/examinee/examination/fe)をご確認ください。

**2027年4月からの新試験制度：** 1月のCBT再開と4月の制度移行は別のものです。2027年3月までの受験には現行制度、4月以降の受験には新制度が適用される予定です。1月の申込開始時から4月の試験日も選択できるため、申込日ではなく受験日を基準に確認しましょう。

新制度でも試験時間と出題数は変わらず、通年のCBT方式が継続予定です。科目Aの出題範囲の体系や科目Bの表記などは一部見直されますが、問われる知識・技能の範囲自体は変わりません。新制度の試験要綱（Ver.2.1.0）は公開済みですが、シラバス（Ver.2.0.2）は案の段階です。正式版（Ver.2.1.0）は2027年1月上旬ごろの公開予定です。詳しくは[IPAの新試験制度の案内](https://www.ipa.go.jp/shiken/syllabus/henkou/2026/20261222.html)と[試験要綱・シラバスの公開ページ](https://www.ipa.go.jp/shiken/syllabus/henkou/2026/20260630.html)をご確認ください。

科目Aでは、テクノロジ、マネジメント、ストラテジ、情報セキュリティなどの幅広い用語を整理します。科目Bでは、アルゴリズム、プログラミング、情報セキュリティの問題を通して、文章や処理手順を読み取り、流れを追って判断する力が問われます。

このページでは、FE対策を「用語の切り分け」と「処理の流れを追う練習」に分けて整理します。

## このページの使い方

- はじめて学ぶ人は、まず科目Aの全体像を確認してから、苦手分野を1つずつ整理します。
- 科目Aは、似た用語の違いを説明できることを目標にします。
- 科目Bは、疑似言語の文法暗記だけでなく、変数の値、条件分岐、繰返し、配列の変化を表や図で追う練習を重視します。
- SG試験やITパスポートからステップアップする人は、情報セキュリティで重なる部分を活用しつつ、FEで問われるシステム開発・ネットワーク・アルゴリズムの文脈に慣れていきます。

## まずここから｜おすすめ学習ルート

記事数が多いため、最初から一覧を上から読む必要はありません。  
まずは各分野の**入口記事**を読み、そこから個別記事・比較記事・計算記事へ進むと整理しやすくなります。

<div class="portal-card-grid">
  <section class="portal-card">
    <h3>テクノロジ系</h3>
    <p><strong>全体像 → 個別 → 計算</strong>の順で進みます。</p>
    <ol>
      <li><a href="{{ '/fe/cpu-execution-overview/' | relative_url }}">CPUが命令を実行する全体像</a></li>
      <li><a href="{{ '/fe/memory-types/' | relative_url }}">メモリの種類</a></li>
      <li><a href="{{ '/fe/database-schema/' | relative_url }}">データベース設計</a></li>
      <li><a href="{{ '/fe/osi-reference-model/' | relative_url }}">OSI基本参照モデル</a></li>
    </ol>
  </section>

  <section class="portal-card">
    <h3>マネジメント系</h3>
    <p><strong>何を管理するか → 現場の流れ</strong>で整理します。</p>
    <ol>
      <li><a href="{{ '/fe/project-management-subject-groups/' | relative_url }}">プロジェクト管理の対象群</a></li>
      <li><a href="{{ '/fe/wbs/' | relative_url }}">WBS</a></li>
      <li><a href="{{ '/fe/service-desk-structure/' | relative_url }}">サービスデスク</a></li>
      <li><a href="{{ '/fe/system-audit/' | relative_url }}">システム監査</a></li>
    </ol>
  </section>

  <section class="portal-card">
    <h3>ストラテジ系</h3>
    <p><strong>経営 → IT活用 → 法務</strong>の順で見ます。</p>
    <ol>
      <li><a href="{{ '/fe/information-strategy/' | relative_url }}">情報戦略</a></li>
      <li><a href="{{ '/fe/enterprise-architecture/' | relative_url }}">エンタープライズアーキテクチャ</a></li>
      <li><a href="{{ '/fe/swot-analysis/' | relative_url }}">SWOT分析</a></li>
      <li><a href="{{ '/fe/contract-types-outsourcing/' | relative_url }}">外部委託契約の違い</a></li>
    </ol>
  </section>

  <section class="portal-card">
    <h3>情報セキュリティ（重点学習）</h3>
    <p>IPAシラバス上は<strong>テクノロジ系のセキュリティ分野</strong>です。このサイトでは、科目B対策にもつながる重要テーマとして別の入口を設けています。</p>
    <p><strong>脅威 → 対策 → 暗号・認証</strong>で整理します。</p>
    <ol>
      <li><a href="{{ '/fe/security-threat-countermeasures/' | relative_url }}">脅威と対策の対応</a></li>
      <li><a href="{{ '/fe/ids-ips-firewall/' | relative_url }}">IDS・IPS・ファイアウォール</a></li>
      <li><a href="{{ '/fe/cryptographic-algorithm-types/' | relative_url }}">暗号アルゴリズムの種類</a></li>
      <li><a href="{{ '/fe/email-security-measures/' | relative_url }}">電子メールのセキュリティ対策</a></li>
    </ol>
  </section>
</div>

> 迷ったときは、**総論 → 個別 → 比較 → 計算**の順で読むと、似た用語を切り分けやすくなります。

**運用技術を学ぶ場合**は、管理ツールが集める情報と、障害発生時の対応を分けて確認します。

- [インベントリ収集](/fe/inventory-collection/)：管理対象のPC・ソフトウェアを把握する
- [システム障害の監視](/fe/system-failure-monitoring/)：異常の検知・通知・原因解析・復旧を区別する
- [インシデント管理と問題管理](/fe/incident-management-vs-problem-management/)：障害への対応を管理プロセスの視点で整理する

**科目Bの疑似言語・トレース**は、まず[IPA擬似言語の読み方](/fe/pseudocode-reading-guide/)で記号を確認し、次に[問題文の入力・出力の読み方](/fe/subject-b-input-output-reading/)を練習します。再帰が苦手な場合は[再帰関数のトレース](/fe/recursion-trace/)で呼出しと戻り値を追いましょう。

OS・メモリ・画像を学ぶ場合は、次の入口から進めます。

- タスク管理：[ジョブとタスク](/fe/job-vs-task/) → [タスクスケジューリング](/fe/task-scheduling/) → [CPU方式の比較](/fe/cpu-scheduling/) → 個別方式・時間計算。
- 主記憶管理：[方式の全体像](/fe/memory-management-methods/) → 固定区画・可変区画 → [断片化](/fe/memory-fragmentation/)・[コンパクション](/fe/memory-compaction/)。
- 仮想記憶：[仮想記憶](/fe/virtual-memory/) → [ページング](/fe/paging/) → [DAT](/fe/dynamic-address-translation/) → ページ置換・スラッシング。
- 画像・CG：[ラスタとベクタ](/fe/raster-vector-graphics/) → [CG技術の全体像](/fe/computer-graphics-overview/) → 表示範囲・可視性・輪郭・動きの個別技術。

{% include portal_updates.html category="FE試験" %}

## 科目A対策

[IPAの試験要綱](https://www.ipa.go.jp/shiken/syllabus/dbu78f0000005u03-att/youkou_ver1_5_7.pdf)では、科目Aは「知識を問う」試験とされています。また、[「基本情報技術者試験（レベル2）」シラバス Ver.1.9.2](https://www.ipa.go.jp/shiken/syllabus/dbu78f0000005ve1-att/syllabus_fe_ver1_9_2.pdf)には、必要な知識・技能の幅と深さが分野ごとに整理されています。そのため、科目A対策では広い範囲の用語をただ覚えるだけではなく、「何のための技術か」「似た用語と何が違うか」を切り分けることが大切です。

### テクノロジ系

基礎理論、アルゴリズム、コンピュータ構成、OS、データベース、ネットワーク、システム開発技術などを扱います。

FEでは、用語の意味だけでなく、仕組みや処理の流れを問われることがあります。たとえば、データベースなら正規化やSQL、ネットワークならプロトコルやIPアドレス、アルゴリズムなら探索・整列の考え方を確認します。

### マネジメント系

プロジェクトマネジメント、サービスマネジメント、システム監査などを扱います。

開発や運用の現場で、進捗、品質、コスト、サービス提供、監査をどう管理するかを整理します。単語だけでなく、「誰が何を管理するのか」「どの場面で使う考え方か」を押さえると選択肢を切りやすくなります。

### ストラテジ系

システム戦略、経営戦略、企業と法務などを扱います。

経営や業務改善の目的と、ITをどう結び付けるかを確認します。法律・契約・会計・標準化などは細かい暗記に寄りすぎず、何を守るためのルールかを意識して整理します。

### 情報セキュリティ（重点学習用の入口）

**現行制度のIPA基本情報技術者試験シラバスVer.1.9.2では、「セキュリティ」はテクノロジ系の「技術要素」に属する中分類です。** 「情報セキュリティ」がテクノロジ系と並ぶ別の科目A分野になっているわけではありません。このサイトでは、セキュリティの重要性と科目Bへの接続を考え、記事を探しやすくするために独立した学習入口も設けています。

公式の分類は[IPAのFEシラバスVer.1.9.2（目次・中分類11）](https://www.ipa.go.jp/shiken/syllabus/dbu78f0000005ve1-att/syllabus_fe_ver1_9_2.pdf)で確認できます。

情報セキュリティ分野は、SG試験の学習内容とも重なる部分があります。

FEでは、セキュリティの考え方に加えて、ネットワーク、データベース、システム開発、運用管理の文脈で問われる点に注意します。認証、暗号、アクセス制御、マルウェア、脆弱性、ログ管理などを、実際のシステムでどう使うかと結び付けて学びます。

## 科目B対策

[IPAの試験要綱](https://www.ipa.go.jp/shiken/syllabus/dbu78f0000005u03-att/youkou_ver1_5_7.pdf)では、科目Bは「技能を問う」試験とされ、20問の内訳はアルゴリズムとプログラミングが16問、情報セキュリティが4問です。出題範囲には、要求仕様の把握、既存プログラムの解読、処理の流れや変数の変化の想定などが含まれるため、科目B対策では問題文に書かれた処理を読み、順番に追って判断する力が重要です。

### アルゴリズムとプログラミング

アルゴリズムは、いきなりコードを書こうとせず、入力、処理、出力を分けて考えます。

条件分岐、繰返し、配列、関数の呼び出し、探索、整列などは、1行ずつ値がどう変わるかを表にして確認すると理解しやすくなります。

### データ構造

配列、リスト、スタック、キュー、木構造などは、「どの順番でデータを入れるか」「どの順番で取り出すか」を意識して整理します。

科目Bでは、データ構造の名前を覚えるだけでなく、処理の途中で中身がどう変化するかを追えることが大切です。

### 情報セキュリティ

科目Bの情報セキュリティでは、攻撃名や対策名を選ぶだけでなく、問題文の状況から適切な管理策や技術的対策を判断します。

SGで学んだリスク、認証、アクセス制御、ログ、インシデント対応の考え方はFEでも役立ちます。ただし、FEでは開発・ネットワーク・運用の流れの中で問われることがあるため、システム全体の文脈も確認します。

### 疑似言語・トレース練習

疑似言語は、文法だけを覚えるよりも、変数や配列の値を追跡する練習が重要です。

苦手な場合は、次の順番で進めます。

1. 入力値と初期値を確認する
2. 条件分岐でどちらに進むかを決める
3. 繰返しごとに変数や配列の値を表に書く
4. 最後に出力される値を確認する

## 分野別の記事一覧

<style>
.fe-index-subsection {
  background: #fff;
  border: 1px solid #d3e6ff;
  border-radius: 8px;
  margin: 0.65rem 0;
  overflow: hidden;
}

.fe-index-subsection summary {
  background: #f7fbff;
  box-sizing: border-box;
  color: #0b6fae;
  cursor: pointer;
  display: block;
  font-weight: 700;
  list-style: none;
  padding: 0.75rem 3rem 0.75rem 1rem;
  position: relative;
}

.fe-index-subsection summary::-webkit-details-marker {
  display: none;
}

.fe-index-subsection summary::after {
  align-items: center;
  background: #0b6fae;
  border-radius: 50%;
  color: #fff;
  content: "＋";
  display: inline-flex;
  height: 1.65rem;
  justify-content: center;
  line-height: 1;
  position: absolute;
  right: 0.85rem;
  top: 50%;
  transform: translateY(-50%);
  width: 1.65rem;
}

.fe-index-subsection[open] summary {
  border-bottom: 1px solid #d3e6ff;
}

.fe-index-subsection[open] summary::after {
  content: "−";
}

.fe-index-subsection summary:hover {
  background: #eef6ff;
}

.fe-index-subsection summary:focus-visible {
  outline: 3px solid rgba(30, 144, 255, 0.3);
  outline-offset: -3px;
}

.fe-index-subsection > ul {
  margin: 0;
  padding: 0.75rem 1rem 0.9rem 2.2rem;
}
</style>

<nav class="fe-index-jump" aria-label="FE分野別記事一覧">
  <p><strong>分野から探す</strong></p>
  <ul>
    <li><a href="#fe-technology">テクノロジ系</a></li>
    <li><a href="#fe-management">マネジメント系</a></li>
    <li><a href="#fe-strategy">ストラテジ系</a></li>
    <li><a href="#fe-security">情報セキュリティ（重点学習）</a></li>
    <li><a href="#fe-subject-b">科目B対策</a></li>
  </ul>
</nav>

**分類について：** 現行制度のIPA科目Aシラバスでは、情報セキュリティは「テクノロジ系 → 技術要素 → セキュリティ」に含まれます。このサイトの「情報セキュリティ」は公式の独立した科目A分野ではなく、重点学習用の別入口です。「テクノロジ系 → セキュリティ」の記事と、独立入口の情報セキュリティ記事を合わせて学習してください。科目Bの情報セキュリティは、科目B対策で別途扱います。

{% assign fe_pages = site.pages | sort: "fe_order" %}
{% assign fe_total = 0 %}
{% for p in fe_pages %}
  {% if p.url != page.url %}
    {% if p.tags %}
      {% if p.tags contains "fe" %}
        {% assign fe_total = fe_total | plus: 1 %}
      {% endif %}
    {% endif %}
  {% endif %}
{% endfor %}

{% if fe_total == 0 %}
現在、FE記事を順次追加中です。<br>
まずは科目Aの基礎用語と、科目Bのアルゴリズム問題から整備していきます。
{% endif %}

{% assign fe_sections = "テクノロジ系|マネジメント系|ストラテジ系|情報セキュリティ|科目B対策" | split: "|" %}
{% assign fe_section_ids = "fe-technology|fe-management|fe-strategy|fe-security|fe-subject-b" | split: "|" %}
{% assign fe_subsections = "基礎理論|アルゴリズムとプログラミング|コンピュータ構成要素|コンピュータシステム|システム構成要素|システム構成|ソフトウェア|オペレーティングシステム|OS|ハードウェア|ヒューマンインタフェース|マルチメディア|データベース|ネットワーク|セキュリティ|システム開発技術|ソフトウェア開発|ソフトウェア設計|ソフトウェア開発管理技術|システムの評価指標|システム運用・管理|プロジェクトマネジメント|サービスマネジメント|システム監査|システム戦略|システム企画|システム調達|経営戦略|経営戦略・業務システム|経営戦略マネジメント|ビジネスインダストリ|企業活動|オペレーションズリサーチ|OR・IE|企業と法務|法務|情報セキュリティ問題|暗号と認証|認証・アクセス制御|セキュリティ技術|セキュリティ対策|マルウェア・攻撃手法|セキュリティ運用|セキュリティマネジメント|セキュリティ管理|アルゴリズム|プログラミング|データ構造|疑似言語|トレース" | split: "|" %}

{% for section in fe_sections %}
{% assign section_index = forloop.index0 %}
{% assign section_id = fe_section_ids[section_index] %}
{% assign section_count = 0 %}
{% for p in fe_pages %}
  {% if p.url != page.url %}
    {% if p.tags %}
      {% if p.tags contains "fe" %}
        {% if p.fe_section == section %}
          {% assign section_count = section_count | plus: 1 %}
        {% endif %}
      {% endif %}
    {% endif %}
  {% endif %}
{% endfor %}

<h3 id="{{ section_id }}">{% if section == "情報セキュリティ" %}情報セキュリティ（重点学習）{% else %}{{ section }}{% endif %}（{{ section_count }}記事）</h3>

{% if section_count == 0 %}
- 準備中です。
{% else %}
{% for subsection in fe_subsections %}
{% assign subsection_count = 0 %}
{% for p in fe_pages %}
  {% if p.url != page.url %}
    {% if p.tags %}
      {% if p.tags contains "fe" %}
        {% if p.fe_section == section %}
          {% if p.fe_subsection == subsection %}
            {% assign subsection_count = subsection_count | plus: 1 %}
          {% endif %}
        {% endif %}
      {% endif %}
    {% endif %}
  {% endif %}
{% endfor %}
{% if subsection_count > 0 %}
<details class="fe-index-subsection">
  <summary><strong>{{ subsection }}</strong>（{{ subsection_count }}記事）</summary>
<ul>
{% for p in fe_pages %}
  {% if p.url != page.url %}
    {% if p.tags %}
      {% if p.tags contains "fe" %}
        {% if p.fe_section == section %}
          {% if p.fe_subsection == subsection %}
  <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
          {% endif %}
        {% endif %}
      {% endif %}
    {% endif %}
  {% endif %}
{% endfor %}
</ul>
</details>
{% endif %}
{% endfor %}

{% assign other_subsection_count = 0 %}
{% for p in fe_pages %}
  {% if p.url != page.url %}
    {% if p.tags %}
      {% if p.tags contains "fe" %}
        {% if p.fe_section == section %}
          {% unless fe_subsections contains p.fe_subsection %}
            {% assign other_subsection_count = other_subsection_count | plus: 1 %}
          {% endunless %}
        {% endif %}
      {% endif %}
    {% endif %}
  {% endif %}
{% endfor %}
{% if other_subsection_count > 0 %}
<details class="fe-index-subsection">
  <summary><strong>その他・分類未設定</strong>（{{ other_subsection_count }}記事）</summary>
<ul>
{% for p in fe_pages %}
  {% if p.url != page.url %}
    {% if p.tags %}
      {% if p.tags contains "fe" %}
        {% if p.fe_section == section %}
          {% unless fe_subsections contains p.fe_subsection %}
  <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a>{% if p.fe_subsection %} <small>（{{ p.fe_subsection }}）</small>{% endif %}</li>
          {% endunless %}
        {% endif %}
      {% endif %}
    {% endif %}
  {% endif %}
{% endfor %}
</ul>
</details>
{% endif %}
{% endif %}
{% endfor %}

{% assign unclassified_count = 0 %}
{% for p in fe_pages %}
  {% if p.url != page.url %}
    {% if p.tags %}
      {% if p.tags contains "fe" %}
        {% unless fe_sections contains p.fe_section %}
          {% assign unclassified_count = unclassified_count | plus: 1 %}
        {% endunless %}
      {% endif %}
    {% endif %}
  {% endif %}
{% endfor %}

{% if unclassified_count > 0 %}
<h3 id="fe-unclassified">その他・分類未設定（{{ unclassified_count }}記事）</h3>
<details class="fe-index-subsection">
  <summary><strong>分類を確認中の記事</strong>（{{ unclassified_count }}記事）</summary>
<ul>
{% for p in fe_pages %}
  {% if p.url != page.url %}
    {% if p.tags %}
      {% if p.tags contains "fe" %}
        {% unless fe_sections contains p.fe_section %}
  <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
        {% endunless %}
      {% endif %}
    {% endif %}
  {% endif %}
{% endfor %}
</ul>
</details>
{% endif %}

## 学習の進め方

1. **科目Aの全体像をつかむ**<br>
   まずはテクノロジ系、マネジメント系、ストラテジ系の位置づけを確認します。

2. **似た用語を切り分ける**<br>
   FEは範囲が広いため、用語を1つずつ暗記するよりも、似た概念を比較して違いを説明できるようにします。

3. **科目Bは処理を表で追う**<br>
   アルゴリズムや疑似言語は、変数・配列・条件分岐・繰返しを表にして、処理の流れを追う練習をします。

4. **セキュリティは他分野と結び付ける**<br>
   情報セキュリティは単独の知識としてだけでなく、ネットワーク、開発、運用、リスク管理とつなげて確認します。

## 公式情報

最新の試験情報、出題範囲、受験案内は公式ページで確認してください。

- [IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)
- [IPA：試験要綱・シラバスについて](https://www.ipa.go.jp/shiken/syllabus/gaiyou.html)
- [IPA：試験要綱 Ver.1.5.7（PDF）](https://www.ipa.go.jp/shiken/syllabus/dbu78f0000005u03-att/youkou_ver1_5_7.pdf)
- [IPA：基本情報技術者試験 シラバス Ver.1.9.2（PDF）](https://www.ipa.go.jp/shiken/syllabus/dbu78f0000005ve1-att/syllabus_fe_ver1_9_2.pdf)

<footer style="margin-top:24px; text-align:right;">
  <a href="{{ '/' | relative_url }}">🏠 AI・データサイエンス・IT学習ノート トップへ</a>
</footer>
