---
layout: page
title: ITポートフォリオとは？IT投資の分類と資源配分を判断する【基本情報技術者試験】
description: ITポートフォリオは投資リスクや価値などに応じてIT投資を分類し、企業全体で資源配分を考える手法です。投資マネジメント・IT投資評価・EA・PPMとの違いを科目A向けに整理します。
permalink: /fe/it-portfolio/
tags: [fe, fe-strategy, system-strategy, it-investment]
fe_section: ストラテジ系
fe_subsection: システム戦略
fe_order: 271
date: 2026-10-25
last_modified_at: 2026-12-24
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/it-portfolio.png
  width: 1734
  height: 907
  alt: "IT投資をリスク・価値などで分類し、新規事業・業務効率化・基盤整備などのカテゴリへ全社の予算・人員を配分するイメージ。"
related_articles:
  - /fe/it-investment-management/
  - /fe/it-investment-evaluation/
  - /fe/enterprise-architecture/
  - /fe/ppm/
---

## まず結論

**ITポートフォリオ（IT投資ポートフォリオ）**とは、複数のIT投資を**リスクや投資価値などの特性で分類し、企業全体として資源を適切に配分する**ための考え方です。

科目Aでは、**「IT投資」「リスク・価値で分類」「カテゴリごとに資源配分」**の組合せを判断の軸にします。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/it-portfolio.png" width="1734" height="907" alt="IT投資をリスク・価値などで分類し、新規事業・業務効率化・基盤整備などのカテゴリへ全社の予算・人員を配分するイメージ。" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

例えば、製造業で次の3つのIT投資を同時に検討するとします。

<table class="study-comparison study-comparison--stack" id="it-portfolio-examples" role="table" aria-label="IT投資の例と主なねらい">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="it-portfolio-examples-col-1">IT投資の例</th><th scope="col" role="columnheader" id="it-portfolio-examples-col-2">主なねらい</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-examples-row-1" headers="it-portfolio-examples-col-1">新しい予知保全サービスの開発</th>
      <td role="cell" headers="it-portfolio-examples-row-1 it-portfolio-examples-col-2"><span class="study-comparison__label" aria-hidden="true">主なねらい</span>新規事業・競争力の強化</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-examples-row-2" headers="it-portfolio-examples-col-1">受発注システムの自動化</th>
      <td role="cell" headers="it-portfolio-examples-row-2 it-portfolio-examples-col-2"><span class="study-comparison__label" aria-hidden="true">主なねらい</span>作業時間や入力ミスの削減</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-examples-row-3" headers="it-portfolio-examples-col-1">工場ネットワークの更新</th>
      <td role="cell" headers="it-portfolio-examples-row-3 it-portfolio-examples-col-2"><span class="study-comparison__label" aria-hidden="true">主なねらい</span>安定稼働を支える基盤整備</td>
    </tr>
  </tbody>
</table>

予算も人材も限られています。新規事業だけに投資すれば、日々の業務や基盤の維持が難しくなるかもしれません。

そこで、**似た性質の投資をまとめ、各カテゴリにどれくらい資源を配分するか**考えます。

1. 複数のIT投資案件を整理する
2. 目的・リスク・投資価値で分類する
3. カテゴリごとの投資バランスを考える
4. 予算・人員などを配分し、必要に応じて見直す

この**複数案件を全社で見渡す視点**が、ITポートフォリオのポイントです。

## 定義・仕組み

### 「分類」と「配分」の二つが必要

IT投資を単に一覧にするだけではありません。

1. **分類する**：投資目的・期待効果・リスクなどを比較し、性質の近い投資をまとめる
2. **配分する**：経営方針や予算の制約を踏まえ、カテゴリ単位で予算・人員などのバランスを決める
3. **見直す**：経営環境や実績が変化したら投資の組合せを再検討する

**リスクが低い案件だけを選ぶこと**や、**利益が大きそうな案件だけに全額を投じること**と同じではありません。経営戦略に合う全体の組合せを考えます。

### 投資の分類例

IT投資の分類方法は一つではありません。理解のため、目的に応じた3カテゴリの例を示します。

<table class="study-comparison study-comparison--stack" id="it-portfolio-categories" role="table" aria-label="IT投資の分類例と目的・具体例">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="it-portfolio-categories-col-1">分類例</th><th scope="col" role="columnheader" id="it-portfolio-categories-col-2">主な目的</th><th scope="col" role="columnheader" id="it-portfolio-categories-col-3">具体例</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-categories-row-1" headers="it-portfolio-categories-col-1">戦略目標達成型</th>
      <td role="cell" headers="it-portfolio-categories-row-1 it-portfolio-categories-col-2"><span class="study-comparison__label" aria-hidden="true">主な目的</span>競争力向上・新しい価値の創出</td>
      <td role="cell" headers="it-portfolio-categories-row-1 it-portfolio-categories-col-3"><span class="study-comparison__label" aria-hidden="true">具体例</span>新規事業向けの予知保全サービス</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-categories-row-2" headers="it-portfolio-categories-col-1">業務効率化型</th>
      <td role="cell" headers="it-portfolio-categories-row-2 it-portfolio-categories-col-2"><span class="study-comparison__label" aria-hidden="true">主な目的</span>既存業務の効率化・コスト削減</td>
      <td role="cell" headers="it-portfolio-categories-row-2 it-portfolio-categories-col-3"><span class="study-comparison__label" aria-hidden="true">具体例</span>受発注入力の自動化</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-categories-row-3" headers="it-portfolio-categories-col-1">インフラ構築型</th>
      <td role="cell" headers="it-portfolio-categories-row-3 it-portfolio-categories-col-2"><span class="study-comparison__label" aria-hidden="true">主な目的</span>共通基盤の整備・安定稼働</td>
      <td role="cell" headers="it-portfolio-categories-row-3 it-portfolio-categories-col-3"><span class="study-comparison__label" aria-hidden="true">具体例</span>社内ネットワークの更新</td>
    </tr>
  </tbody>
</table>

これは**分類例**であり、すべてのITポートフォリオが必ずこの3種類になるわけではありません。

### IT投資マネジメント・IT投資評価との関係

<table class="study-comparison study-comparison--stack" id="it-portfolio-roles" role="table" aria-label="IT投資に関する用語の役割">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="it-portfolio-roles-col-1">用語</th><th scope="col" role="columnheader" id="it-portfolio-roles-col-2">主な役割</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-roles-row-1" headers="it-portfolio-roles-col-1"><strong>IT投資マネジメント</strong></th>
      <td role="cell" headers="it-portfolio-roles-row-1 it-portfolio-roles-col-2"><span class="study-comparison__label" aria-hidden="true">主な役割</span>投資方針の決定から案件の管理・効果確認までを扱う広い枠組み</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-roles-row-2" headers="it-portfolio-roles-col-1"><strong>ITポートフォリオ</strong></th>
      <td role="cell" headers="it-portfolio-roles-row-2 it-portfolio-roles-col-2"><span class="study-comparison__label" aria-hidden="true">主な役割</span>複数の投資を<strong>分類し、全社的な配分のバランス</strong>を考える</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-roles-row-3" headers="it-portfolio-roles-col-1"><strong>IT投資評価</strong></th>
      <td role="cell" headers="it-portfolio-roles-row-3 it-portfolio-roles-col-2"><span class="study-comparison__label" aria-hidden="true">主な役割</span>案件について<strong>事前・実施中・事後</strong>に目的や効果などを評価する</td>
    </tr>
  </tbody>
</table>

ITポートフォリオは、IT投資マネジメントの中で全体の投資配分を考えるために利用できます。

[IT投資マネジメント](/fe/it-investment-management/)と[IT投資評価](/fe/it-investment-evaluation/)も、それぞれ役割を分けて学ぶと混同しません。

## 科目Aでどう出る？

問題文の**主な目的**を手掛かりに、次のように切り分けます。

<table class="study-comparison study-comparison--stack" id="it-portfolio-exam" role="table" aria-label="科目Aの問題文の手掛かりと判断する手法">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="it-portfolio-exam-col-1">問題文の手掛かり</th><th scope="col" role="columnheader" id="it-portfolio-exam-col-2">判断する手法</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-exam-row-1" headers="it-portfolio-exam-col-1">IT投資をカテゴリ分けし、<strong>企業全体で資源配分</strong>する</th>
      <td role="cell" headers="it-portfolio-exam-row-1 it-portfolio-exam-col-2"><span class="study-comparison__label" aria-hidden="true">判断する手法</span><strong>ITポートフォリオ</strong></td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-exam-row-2" headers="it-portfolio-exam-col-1">顧客・自社・競合の3つの視点で市場環境を分析する</th>
      <td role="cell" headers="it-portfolio-exam-row-2 it-portfolio-exam-col-2"><span class="study-comparison__label" aria-hidden="true">判断する手法</span>3C分析</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-exam-row-3" headers="it-portfolio-exam-col-1">業務・データ・アプリケーション・技術基盤を整理し、全体最適を図る</th>
      <td role="cell" headers="it-portfolio-exam-row-3 it-portfolio-exam-col-2"><span class="study-comparison__label" aria-hidden="true">判断する手法</span>エンタープライズアーキテクチャ（EA）</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-exam-row-4" headers="it-portfolio-exam-col-1">優れた他社の実践方法と比較し、自社の改善につなげる</th>
      <td role="cell" headers="it-portfolio-exam-row-4 it-portfolio-exam-col-2"><span class="study-comparison__label" aria-hidden="true">判断する手法</span>ベンチマーキング</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="it-portfolio-exam-row-5" headers="it-portfolio-exam-col-1">事業を市場成長率と市場シェアで位置付ける</th>
      <td role="cell" headers="it-portfolio-exam-row-5 it-portfolio-exam-col-2"><span class="study-comparison__label" aria-hidden="true">判断する手法</span>PPM</td>
    </tr>
  </tbody>
</table>

**「全体最適」という言葉だけでは判断できません。** IT投資の**配分**ならITポートフォリオ、業務・情報システムの**構造の整理**ならEAです。

同じ「ポートフォリオ」でも、[PPM](/fe/ppm/)は主に**事業の市場成長率・シェア**を用いる分析です。分類対象と軸の違いに注目しましょう。

## どんな場面で使う？

ある会社で、予知保全システムへの投資を増やしたい一方、既存ネットワークにも更新費用が必要だとします。

- 新しい価値を生む投資をどこまで増やすか
- 業務効率化の効果が見込める投資にいくら使うか
- 老朽化した共通基盤をどこまで更新するか

こうした**複数の投資カテゴリ間のバランス**を決めたい場面で、ITポートフォリオが役立ちます。

個別案件の費用対効果を算定するだけで終わらず、会社全体の経営目標・予算・リスクを考慮するのが特徴です。

## よくある誤解・混同

### IT投資の一覧表を作ればITポートフォリオ？

一覧にしただけでは不十分です。**カテゴリごとの投資バランスを判断する**ことが重要です。

### IT投資評価と同じ？

異なります。個別案件の効果や実施状況を評価するのがIT投資評価、複数の投資を俯瞰して配分を決めるのがITポートフォリオです。個別評価の結果を全体の配分判断に活用することはあります。

### EAも全体最適を扱うので同じ？

異なります。EAは**業務・情報システムのあるべき構造**を整理します。ITポートフォリオは**IT投資の分類・資源配分**を考えます。

### PPMの4象限と同じ？

異なります。PPMは**市場成長率と相対的市場占有率**によって事業を分類する手法です。ITポートフォリオでは、IT投資の価値・リスク・目的などを判断軸にします。

### リスクが低いものだけに投資すればよい？

必ずしもそうではありません。事業戦略や期待効果を含め、全体のバランスを判断します。

## まとめ（試験直前用）

- **IT投資の分類＋全社的な資源配分** → ITポートフォリオ
- **個別案件を事前・途中・事後で評価** → IT投資評価
- **業務・情報システムの構造を全体最適化** → EA
- **市場成長率とシェアで事業を分類** → PPM
- **優良企業と比較して改善** → ベンチマーキング

一次情報：[IPA：IT投資ポートフォリオの目的が扱われた公式試験問題（平成27年度春期・応用情報技術者試験、問64）](https://www.ipa.go.jp/shiken/mondai-kaiotu/ug65p90000000f52-att/2015h27h_ap_am_qs.pdf)。基本情報技術者試験の出題範囲は[IPAの試験案内](https://www.ipa.go.jp/shiken/kubun/fe.html)で確認できます。

{% include fe_article_footer.html %}
