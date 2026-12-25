---
layout: page
title: 情報セキュリティマネジメント試験の出題内容とは？科目A・科目Bの違い【SG試験】
description: 情報セキュリティマネジメント試験の範囲を、科目Aの知識問題と科目Bのケース判断に分けて整理します。管理・対策・法務・IT基礎がどのように問われるかを、学習前に全体像として確認できます。何から着手するか迷う初学者の入口にもなります。学習計画を立てるときの優先順位も整理できます。
permalink: /sg/exam-scope/
prev: /sg/information-security-management-exam/
next: /sg/study-method/
tags: [sg, sg-security-overview, it_security_operations]
last_modified_at: 2026-12-25
---

## まず結論

情報セキュリティマネジメント試験（SG試験）は、**情報を守るための知識（科目A）と、職場でその知識を使って判断する力（科目B）**を問う試験です。

現行制度では、科目Aが48問、科目Bが12問の計60問を、合わせて120分で解答します。

<figure style="margin:1.25rem 0;">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 94" role="img" aria-labelledby="sg-exam-scope-chart-title sg-exam-scope-chart-desc" style="display:block;width:100%;max-width:600px;height:auto;margin:0 auto;">
    <title id="sg-exam-scope-chart-title">SG試験の出題数の内訳</title>
    <desc id="sg-exam-scope-chart-desc">全60問のうち科目Aは48問、科目Bは12問。試験時間は両科目共通で120分。</desc>
    <rect x="4" y="6" width="392" height="82" rx="8" fill="#e6edf5"/>
    <rect x="4" y="6" width="313.6" height="82" rx="8" fill="#1956a3"/>
    <rect x="317.6" y="6" width="78.4" height="82" rx="8" fill="#08796d"/>
    <g fill="#ffffff" text-anchor="middle" font-size="20" font-weight="bold">
      <text x="160.8" y="36">科目A</text>
      <text x="160.8" y="64">48問</text>
      <text x="356.8" y="36">科目B</text>
      <text x="356.8" y="64">12問</text>
    </g>
  </svg>
  <figcaption style="text-align:center;">全60問・120分（横幅は出題数の比率。配点の比率ではありません）</figcaption>
</figure>

<table id="sg-exam-scope-ab" class="study-comparison study-comparison--pair" role="table" aria-label="科目Aと科目Bの違い">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader">観点</th><th scope="col" role="columnheader" id="sg-exam-scope-ab-c2">科目A</th><th scope="col" role="columnheader" id="sg-exam-scope-ab-c3">科目B</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-ab-r1">問う力</th>
      <td role="cell" headers="sg-exam-scope-ab-r1 sg-exam-scope-ab-c2"><span class="study-comparison__label" aria-hidden="true">科目A</span>基本知識</td>
      <td role="cell" headers="sg-exam-scope-ab-r1 sg-exam-scope-ab-c3"><span class="study-comparison__label" aria-hidden="true">科目B</span>実務で知識を使う技能</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-ab-r2">形式</th>
      <td role="cell" headers="sg-exam-scope-ab-r2 sg-exam-scope-ab-c2"><span class="study-comparison__label" aria-hidden="true">科目A</span>四つの選択肢から一つ選ぶ</td>
      <td role="cell" headers="sg-exam-scope-ab-r2 sg-exam-scope-ab-c3"><span class="study-comparison__label" aria-hidden="true">科目B</span>ケースを踏まえた多肢選択式</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-ab-r3">読み取ること</th>
      <td role="cell" headers="sg-exam-scope-ab-r3 sg-exam-scope-ab-c2"><span class="study-comparison__label" aria-hidden="true">科目A</span>用語の意味・対策の目的</td>
      <td role="cell" headers="sg-exam-scope-ab-r3 sg-exam-scope-ab-c3"><span class="study-comparison__label" aria-hidden="true">科目B</span>本文の条件・役割・対応の優先度</td>
    </tr>
  </tbody>
</table>

SG試験で大切なのは、対策の名前を覚えるだけでなく、**守る情報・リスク・責任者・対応の順序**を結びつけることです。試験の目的や受験方式は[情報セキュリティマネジメント試験の概要](/sg/information-security-management-exam/)で確認できます。

## 直感的な説明

たとえば、製造会社が外部の委託先に製品の設計図面を共有する場面を考えてみましょう。

- 図面が無関係な人に見られないようにするには、どんな対策が必要でしょうか。
- 委託先の担当者が交代したら、古いアクセス権限はどう扱うべきでしょうか。
- 業務終了後、図面のコピーが委託先に残らないようにするには何を決めておくべきでしょうか。

科目Aでは、こうした判断に必要な機密性、アクセス管理、委託先管理などの意味や目的を学びます。科目Bでは、業務の条件を読んで、どの管理策をいつ、誰が実施すべきかを考えます。

まず知識を理解し、次に職場の状況に当てはめる。このつながりがSG試験の特徴です。

## 定義・仕組み

### 科目A：どの分野の知識が問われる？

IPAの[出題内容の案内](https://www.ipa.go.jp/shiken/kubun/sg/outline.html)をもとに、現行制度の分野を学習者向けに整理します。最初の4分野が重点分野で、それ以外にもIT・管理・経営の知識が問われます。

<table id="sg-exam-scope-fields" class="study-comparison study-comparison--stack" role="table" aria-label="現行制度の科目Aの重点分野と関連分野">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader">出題分野</th><th scope="col" role="columnheader" id="sg-exam-scope-fields-c2">主な学習内容</th><th scope="col" role="columnheader" id="sg-exam-scope-fields-c3">判断のポイント</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-fields-r1">セキュリティ全般</th>
      <td role="cell" headers="sg-exam-scope-fields-r1 sg-exam-scope-fields-c2"><span class="study-comparison__label" aria-hidden="true">主な学習内容</span>機密性・完全性・可用性（CIA）、脅威と脆弱性、暗号、認証</td>
      <td role="cell" headers="sg-exam-scope-fields-r1 sg-exam-scope-fields-c3"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>何を守るのか、どのような危険があるのか</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-fields-r2">セキュリティ管理</th>
      <td role="cell" headers="sg-exam-scope-fields-r2 sg-exam-scope-fields-c2"><span class="study-comparison__label" aria-hidden="true">主な学習内容</span>情報資産、リスク、ISMS、インシデント対応</td>
      <td role="cell" headers="sg-exam-scope-fields-r2 sg-exam-scope-fields-c3"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>誰が、どのような手順で継続的に管理するのか</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-fields-r3">セキュリティ対策</th>
      <td role="cell" headers="sg-exam-scope-fields-r3 sg-exam-scope-fields-c2"><span class="study-comparison__label" aria-hidden="true">主な学習内容</span>マルウェア対策、アクセス管理、漏えい防止、教育</td>
      <td role="cell" headers="sg-exam-scope-fields-r3 sg-exam-scope-fields-c3"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>どの脅威・リスクに対する対策か</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-fields-r4">セキュリティ関連法規</th>
      <td role="cell" headers="sg-exam-scope-fields-r4 sg-exam-scope-fields-c2"><span class="study-comparison__label" aria-hidden="true">主な学習内容</span>個人情報保護法、不正アクセス禁止法、サイバーセキュリティ基本法</td>
      <td role="cell" headers="sg-exam-scope-fields-r4 sg-exam-scope-fields-c3"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>法令が守る対象と求める行為は何か</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-fields-r5">関連分野：テクノロジ</th>
      <td role="cell" headers="sg-exam-scope-fields-r5 sg-exam-scope-fields-c2"><span class="study-comparison__label" aria-hidden="true">主な学習内容</span>ネットワーク、データベース、システム構成</td>
      <td role="cell" headers="sg-exam-scope-fields-r5 sg-exam-scope-fields-c3"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>情報がどこにあり、どの経路・仕組みで扱われるか</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-fields-r6">関連分野：マネジメント</th>
      <td role="cell" headers="sg-exam-scope-fields-r6 sg-exam-scope-fields-c2"><span class="study-comparison__label" aria-hidden="true">主な学習内容</span>システム監査、サービス管理、プロジェクト管理</td>
      <td role="cell" headers="sg-exam-scope-fields-r6 sg-exam-scope-fields-c3"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>運用・監査・改善の役割は何か</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-fields-r7">関連分野：ストラテジ</th>
      <td role="cell" headers="sg-exam-scope-fields-r7 sg-exam-scope-fields-c2"><span class="study-comparison__label" aria-hidden="true">主な学習内容</span>経営管理、システム戦略・企画</td>
      <td role="cell" headers="sg-exam-scope-fields-r7 sg-exam-scope-fields-c3"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>組織の目的とITの利用がどう結びつくか</td>
    </tr>
  </tbody>
</table>

暗号や認証などの技術も必要ですが、プログラムを作る試験ではありません。対策の仕組みと役割を理解し、利用場面に合った用語を選べることが重要です。

### 科目B：どのような業務の判断が問われる？

ケース問題では、部門の役割、業務手順、既存のルールや問題点などを読み取って判断します。

- **情報資産の管理**：重要な情報を把握し、適切な扱い方を決める。
- **リスクアセスメント**：危険の可能性と影響を評価する。
- **ITの安全な利用**：利用者・端末・権限・サービスなどの管理を考える。
- **委託先管理**：契約で決める事項や履行状況を確認する。
- **教育・訓練**：ルールの理解や事故時の対応を確認し、改善する。

テーマは異なっても、判断の根拠は科目Aで学んだ知識です。具体的な問題の形式はIPAの[2026年度公開問題](https://www.ipa.go.jp/shiken/mondai-kaiotu/sg_fe/koukai/2026r08.html)で確認できます。

### 2027年度以降の出題範囲について

2026年12月25日時点では、受験する年度で確認する資料が異なります。

- **2027年3月までの現行制度**：試験要綱Ver.1.5.7、SGシラバスVer.1.4.1。
- **2027年4月以降の新制度**：試験要綱Ver.2.1.0は公表済み。SGシラバスVer.2.0.2は案であり、正式版の公開後に確認が必要です。

IPAの2026年12月22日の発表では、新制度でも科目A48問・科目B12問、合計120分の構成が維持されます。科目Aの分類体系や科目Bの範囲の表記などが見直される一方、評価する知識・技能の範囲自体は変更しないとされています。

上の科目Aの表は現行制度の分類です。2027年度以降の受験者は[新制度の試験要綱・シラバス](https://www.ipa.go.jp/shiken/syllabus/henkou/2026/20260630.html)も確認してください。

## どんな場面で使う？

### 科目Aの知識を科目Bの判断につなげる

設計図面を外部に共有する事例で、知識がどのような判断材料になるのかを整理します。

<table id="sg-exam-scope-bridge" class="study-comparison study-comparison--stack" role="table" aria-label="科目Aの知識と科目Bの判断のつながり">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader">科目Aで学ぶ知識</th><th scope="col" role="columnheader" id="sg-exam-scope-bridge-c2">科目Bで使う判断</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-bridge-r1">CIA（機密性・完全性・可用性）</th>
      <td role="cell" headers="sg-exam-scope-bridge-r1 sg-exam-scope-bridge-c2"><span class="study-comparison__label" aria-hidden="true">科目Bで使う判断</span>図面の漏えい、改ざん、利用不能のどれを防ぐべきか</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-bridge-r2"><a href="/sg/risk-assessment/">リスクアセスメント</a></th>
      <td role="cell" headers="sg-exam-scope-bridge-r2 sg-exam-scope-bridge-c2"><span class="study-comparison__label" aria-hidden="true">科目Bで使う判断</span>発生の可能性と影響を考え、対応するリスクの優先度を決める</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-bridge-r3"><a href="/sg/access-control/">アクセス管理</a></th>
      <td role="cell" headers="sg-exam-scope-bridge-r3 sg-exam-scope-bridge-c2"><span class="study-comparison__label" aria-hidden="true">科目Bで使う判断</span>誰に閲覧・編集などの権限を与え、いつ見直すか</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-bridge-r4"><a href="/sg/incident-response/">インシデント対応</a></th>
      <td role="cell" headers="sg-exam-scope-bridge-r4 sg-exam-scope-bridge-c2"><span class="study-comparison__label" aria-hidden="true">科目Bで使う判断</span>事故が疑われるとき、規程や報告経路に従ってどう対応するか</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-exam-scope-bridge-r5"><a href="/sg/vendor-management/">委託先管理</a></th>
      <td role="cell" headers="sg-exam-scope-bridge-r5 sg-exam-scope-bridge-c2"><span class="study-comparison__label" aria-hidden="true">科目Bで使う判断</span>情報の利用範囲、再委託、報告、返却・削除をどう確認するか</td>
    </tr>
  </tbody>
</table>

たとえば「委託先に任せれば自社の責任はなくなる」という対応では、委託元による確認や監督が抜けてしまいます。契約前の確認、契約中の監督、業務終了時の情報の扱いまで考えると、判断の根拠が明確になります。

同じ考え方は顧客情報、社内の経理データ、クラウドサービスなどにも応用できます。

実際に学習を始めるときは、[SG試験の勉強法](/sg/study-method/)で学習順序を確認し、長文の設問で迷うときは[ケース問題の解き方](/sg/case-solving-template/)で状況や設問の読み取り方を練習しましょう。

## よくある誤解・混同

### 科目Aだけ勉強すれば科目Bも解ける？

知識は必要ですが、それだけでは十分ではありません。科目Bでは、本文の制約や登場人物の責任、対策の実施順序を踏まえて判断します。一般論として正しそうでも、そのケースでは不適切なことがあります。

### 科目Bは技術を知らなくても読解だけで解ける？

本文を読む力に加え、例えば認証と認可、リスクの評価と対応など、用語の役割を区別する力が必要です。用語の意味が分からないと、本文中の判断材料を取り違えやすくなります。

### 最も厳しい対策を選べばよい？

リスクと業務上の必要性を考慮し、規程や法令に従って対策を決めます。ただし、禁止や遮断が必要な場合もあるため、選択肢の強い表現だけで誤りと決めつけず、本文の条件を確認します。

### 法律や規格は名前だけ覚えればよい？

名称に加え、保護する対象、適用される場面、求められる行為を押さえましょう。規程や契約を守ること、組織として継続管理することも科目Bの判断につながります。

## まとめ（試験直前用）

- **科目Aは知識、科目Bは業務場面で知識を使う技能**を問う。
- 出題は科目A48問・科目B12問、試験時間は合わせて120分。
- 科目Aではセキュリティ全般・管理・対策・法規を中心に、ITや経営の関連分野も学ぶ。
- 科目Bでは守る情報、リスク、責任、手順を本文から確認する。
- 受験年度に対応したIPAの正式資料を確認する。

## 公式情報・参考リンク

- [IPA：SG試験の出題内容](https://www.ipa.go.jp/shiken/kubun/sg/outline.html) — 現行制度の重点分野とケース問題のテーマ。
- [IPA：現行の試験要綱・シラバス](https://www.ipa.go.jp/shiken/syllabus/gaiyou.html) — 出題数、知識・技能の詳細、改訂状況。
- [IPA：2026年度公開問題・解答例](https://www.ipa.go.jp/shiken/mondai-kaiotu/sg_fe/koukai/2026r08.html) — 実際の出題形式。
- [IPA：2027年度以降の試験制度について](https://www.ipa.go.jp/shiken/syllabus/henkou/2026/20261222.html) — 新制度の出題構成と変更点。

{% include sg_article_footer.html %}
