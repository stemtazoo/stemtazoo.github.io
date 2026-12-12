---
layout: page
title: 技術のSカーブとは？初期・成長・成熟の3段階を見分ける【基本情報技術者試験】
description: 技術のSカーブの導入・成長・成熟と次世代技術への移行を図解し、需要曲線、バスタブ曲線、ラーニングカーブとの違いを科目Aの判断基準で整理します。
permalink: /fe/technology-s-curve/
tags: [fe, fe-strategy, business-strategy, technology-strategy]
fe_section: ストラテジ系
fe_subsection: 経営戦略
fe_order: 124
date: 2026-08-28
last_modified_at: 2026-12-12
related_articles:
  - /fe/bathtub-curve/
  - /fe/logistic-curve/
  - /fe/product-life-cycle/
  - /fe/technology-commercialization-strategy/
---

<link rel="stylesheet" href="{{ '/assets/css/fe-technology-s-curve-quiz.css' | relative_url }}">

## まず結論

**技術のSカーブ（Technology S-curve）**とは、開発に投入した時間・費用・資源に対し、技術進歩が「緩やか → 急速 → 緩やか」と変化する傾向を表した曲線です。

科目Aでは、S字という形だけでなく、**横軸が開発資源、縦軸が技術進歩の度合い**であることを確認します。

## 直感的な説明

例えば、新しいモーターの開発を考えます。最初は材料や構造の試行錯誤が多く、性能は少しずつしか向上しません。設計方法が確立すると性能が急速に向上し、やがて材料や構造の限界に近づくと改良の効果が小さくなります。

<figure style="margin:16px 0 20px;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 205" role="img" aria-labelledby="tsc-main-title" style="display:block;width:100%;max-width:520px;height:auto;margin:0 auto;">
  <title id="tsc-main-title">技術進歩は導入期に緩やか、成長期に急速、成熟期に再び緩やかになる概念図</title>
  <path d="M40 25 V165 H325 M36 31 L40 24 L44 31 M319 161 L326 165 L319 169" stroke="currentColor" fill="none" stroke-width="1.5"/>
  <path d="M130 30 V165 M220 30 V165" stroke="currentColor" opacity=".35" stroke-dasharray="4 4"/>
  <path d="M45 151 C100 151 125 143 155 104 S210 46 250 43 S295 42 317 42" fill="none" stroke="#258b91" stroke-width="4" stroke-linecap="round"/>
  <g fill="currentColor" font-size="12"><text x="42" y="16">技術進歩の度合い</text><text x="85" y="183" text-anchor="middle">導入期</text><text x="175" y="183" text-anchor="middle">成長期</text><text x="270" y="183" text-anchor="middle">成熟期</text><text x="323" y="200" text-anchor="end">投入した時間・費用・資源 →</text><text x="49" y="132">緩やか</text><text x="143" y="72">急速</text><text x="235" y="65">限界に近づく</text></g>
</svg>
</figure>

図は傾向を示す概念図であり、実測値や一定の期間を示すものではありません。

## 定義・仕組み

- **導入期（初期）**：試行錯誤が多く、技術進歩は緩やか。
- **成長期（中期）**：知識やノウハウが蓄積し、技術進歩が急速になる。
- **成熟期（後期）**：技術的な限界に近づき、追加投入による改善が小さくなる。

### 衰退期と次の技術フェーズへの移行

技術の成熟後は、既存技術が競争力を失い、衰退期を迎えて次世代技術に置き換わる場合があります。新しい技術も導入・成長・成熟という過程をたどることがあります。

<figure style="margin:16px 0 20px;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 205" role="img" aria-labelledby="tsc-next-title" style="display:block;width:100%;max-width:520px;height:auto;margin:0 auto;">
  <title id="tsc-next-title">既存技術が成熟し、次世代技術が新たな性能向上をもたらす場合の概念図</title>
  <path d="M40 25 V165 H325 M36 31 L40 24 L44 31 M319 161 L326 165 L319 169" stroke="currentColor" fill="none" stroke-width="1.5"/>
  <path d="M45 153 C90 153 102 143 125 119 S165 91 198 91 H317" stroke="#258b91" stroke-width="3.5" fill="none"/>
  <path d="M137 157 C185 157 201 135 221 103 S262 42 317 38" stroke="#3978ba" stroke-width="3.5" fill="none" stroke-dasharray="7 4"/>
  <g fill="currentColor" font-size="12"><text x="42" y="16">技術性能</text><text x="122" y="80">既存技術</text><text x="220" y="28">次世代技術</text><text x="323" y="188" text-anchor="end">開発の進行 →</text></g>
</svg>
</figure>

**Sカーブ自体は性能の伸びが鈍ることを示しており、成熟後に性能が必ず低下するという意味ではありません。** 技術の衰退は利用や競争力の低下として区別しましょう。新技術への移行時期や性能の逆転も必ず図のようになるわけではありません。

公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)から確認できます。

## 科目Aでどう出る？

### 曲線の形と軸を比較する

<div class="tsc-curve-grid">
<div style="min-width:0;border:1px solid currentColor;border-radius:8px;padding:.65rem;">
  <strong>技術のSカーブ</strong>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 125" role="img" aria-label="技術のSカーブ：縦軸は技術進歩、横軸は開発資源" style="display:block;width:100%;height:auto;max-width:260px;margin:auto;">
    <path d="M28 18 V96 H179" fill="none" stroke="currentColor" stroke-width="1.3"/>
    <path d="M32 91 C68 91 78 86 100 56 S136 22 170 22" fill="none" stroke="#258b91" stroke-width="3" stroke-linecap="round"/>
    <g fill="currentColor" font-size="12"><text x="4" y="12">技術進歩</text><text x="178" y="114" text-anchor="end">開発資源 →</text></g>
  </svg>
</div>
<div style="min-width:0;border:1px solid currentColor;border-radius:8px;padding:.65rem;">
  <strong>需要曲線</strong>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 125" role="img" aria-label="需要曲線：縦軸は価格、横軸は需要量" style="display:block;width:100%;height:auto;max-width:260px;margin:auto;">
    <path d="M28 18 V96 H179" fill="none" stroke="currentColor" stroke-width="1.3"/>
    <path d="M32 22 L170 91" fill="none" stroke="#258b91" stroke-width="3" stroke-linecap="round"/>
    <g fill="currentColor" font-size="12"><text x="4" y="12">価格</text><text x="178" y="114" text-anchor="end">需要量 →</text></g>
  </svg>
</div>
<div style="min-width:0;border:1px solid currentColor;border-radius:8px;padding:.65rem;">
  <strong>バスタブ曲線</strong>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 125" role="img" aria-label="バスタブ曲線：縦軸は故障率、横軸は経過時間" style="display:block;width:100%;height:auto;max-width:260px;margin:auto;">
    <path d="M28 18 V96 H179" fill="none" stroke="currentColor" stroke-width="1.3"/>
    <path d="M32 22 C48 88 65 88 100 88 S155 88 170 22" fill="none" stroke="#258b91" stroke-width="3" stroke-linecap="round"/>
    <g fill="currentColor" font-size="12"><text x="4" y="12">故障率</text><text x="178" y="114" text-anchor="end">経過時間 →</text></g>
  </svg>
</div>
<div style="min-width:0;border:1px solid currentColor;border-radius:8px;padding:.65rem;">
  <strong>ラーニングカーブ</strong>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 125" role="img" aria-label="ラーニングカーブ：縦軸は習熟度、横軸は学習量" style="display:block;width:100%;height:auto;max-width:260px;margin:auto;">
    <path d="M28 18 V96 H179" fill="none" stroke="currentColor" stroke-width="1.3"/>
    <path d="M32 91 C55 48 95 24 170 22" fill="none" stroke="#258b91" stroke-width="3" stroke-linecap="round"/>
    <g fill="currentColor" font-size="12"><text x="4" y="12">習熟度</text><text x="178" y="114" text-anchor="end">学習量 →</text></g>
  </svg>
</div>
</div>

ラーニングカーブ（学習曲線）は、習熟度を測る指標や学習対象によって形が異なり、S字になる場合もあります。需要曲線の直線は右下がりの傾向を示す簡略図です。

### 問題文の判断基準

<table class="study-comparison study-comparison--stack tsc-judgment-table" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="tsc-judgment-point">問題文の着目点</th><th role="columnheader" scope="col" id="tsc-judgment-curve">曲線</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="tsc-judgment-r0" headers="tsc-judgment-point">開発資源と技術進歩</th><td role="cell" headers="tsc-judgment-r0 tsc-judgment-curve"><span class="study-comparison__label" aria-hidden="true">曲線</span>技術のSカーブ</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="tsc-judgment-r1" headers="tsc-judgment-point">価格と需要量</th><td role="cell" headers="tsc-judgment-r1 tsc-judgment-curve"><span class="study-comparison__label" aria-hidden="true">曲線</span>需要曲線</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="tsc-judgment-r2" headers="tsc-judgment-point">使用時間と故障率</th><td role="cell" headers="tsc-judgment-r2 tsc-judgment-curve"><span class="study-comparison__label" aria-hidden="true">曲線</span><a href="/fe/bathtub-curve/">バスタブ曲線</a></td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="tsc-judgment-r3" headers="tsc-judgment-point">学習量・経験と習熟度</th><td role="cell" headers="tsc-judgment-r3 tsc-judgment-curve"><span class="study-comparison__label" aria-hidden="true">曲線</span>ラーニングカーブ</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="tsc-judgment-r4" headers="tsc-judgment-point">市場への普及率</th><td role="cell" headers="tsc-judgment-r4 tsc-judgment-curve"><span class="study-comparison__label" aria-hidden="true">曲線</span><a href="/fe/logistic-curve/">成長曲線（ロジスティック曲線）</a></td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="tsc-judgment-r5" headers="tsc-judgment-point">期待度・話題性の推移</th><td role="cell" headers="tsc-judgment-r5 tsc-judgment-curve"><span class="study-comparison__label" aria-hidden="true">曲線</span>ハイプ曲線</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="tsc-judgment-r6" headers="tsc-judgment-point">累積生産量と単位コスト</th><td role="cell" headers="tsc-judgment-r6 tsc-judgment-curve"><span class="study-comparison__label" aria-hidden="true">曲線</span>経験曲線</td></tr>
  </tbody>
</table>

技術の進歩、製品の普及、人の習熟は異なる指標です。似た形のグラフでも、軸の意味を読めば区別できます。

### 触って覚える：曲線の見分け方

各事例が何と何の関係を表しているか考え、曲線を選びましょう。回答後に理由を確認できます。

<script defer src="{{ '/assets/js/fe-technology-s-curve-quiz.js' | relative_url }}"></script>

<div class="tsc-quiz" data-tsc-quiz hidden>
  <p data-tsc-progress></p>
  <p data-tsc-question tabindex="-1"></p>
  <div class="tsc-choices" role="group" aria-label="曲線の選択">
    <button type="button" data-tsc-choice="tech">技術のSカーブ</button>
    <button type="button" data-tsc-choice="demand">需要曲線</button>
    <button type="button" data-tsc-choice="bath">バスタブ曲線</button>
    <button type="button" data-tsc-choice="learn">ラーニングカーブ</button>
  </div>
  <p data-tsc-feedback role="status" aria-atomic="true"></p>
  <div class="tsc-actions">
    <button type="button" data-tsc-next disabled>次の問題</button>
    <button type="button" data-tsc-reset>最初から</button>
  </div>
</div>

<div data-tsc-fallback markdown="1">

選択肢：技術のSカーブ、需要曲線、バスタブ曲線、ラーニングカーブ

**事例1：** 開発費用を追加しても、成熟した技術の性能向上が以前より小さくなった。

<details markdown="1" data-tsc-case="tech">
<summary>曲線名と理由を見る（タップして開く）</summary>

技術のSカーブ。開発資源に対する技術進歩を見ています。

</details>

**事例2：** 装置の使用開始直後と寿命末期に故障率が高くなる傾向を調べた。

<details markdown="1" data-tsc-case="bath">
<summary>曲線名と理由を見る（タップして開く）</summary>

バスタブ曲線。使用時間と故障率の関係です。

</details>

**事例3：** 練習を重ねると作業に習熟し、やがて上達の幅が小さくなった。

<details markdown="1" data-tsc-case="learn">
<summary>曲線名と理由を見る（タップして開く）</summary>

ラーニングカーブ。学習や経験と習熟度の関係です。

</details>

**事例4：** ほかの条件を一定にすると、商品の価格が低いほど需要量が増える傾向を調べた。

<details markdown="1" data-tsc-case="demand">
<summary>曲線名と理由を見る（タップして開く）</summary>

需要曲線。価格と需要量の関係です。

</details>

</div>

## どんな場面で使う？

研究開発資源の配分や、既存技術の改良を続けるか、次世代技術への投資を検討するかを考える手掛かりになります。事業化までの課題は[技術の事業化戦略](/fe/technology-commercialization-strategy/)で学べます。

## よくある誤解・混同

- **S字ならすべて技術のSカーブ？** 違います。普及率や習熟度などがS字型になることもあります。
- **製品の売上推移を表す？** 技術のSカーブは技術進歩が対象です。市場での売上などの推移は[プロダクトライフサイクル](/fe/product-life-cycle/)で整理します。
- **成熟期には改良できない？** 改良は続いても、同じ投入に対する改善幅が小さくなる傾向を表しています。

## まとめ（試験直前用）

- 技術のSカーブは、技術進歩が緩やか → 急速 → 緩やかとなる曲線。
- 横軸は開発資源、縦軸は技術進歩。成熟後は次世代技術への移行を検討する。
- 価格と需要量は需要曲線、使用時間と故障率はバスタブ曲線、学習量と習熟度はラーニングカーブ。
- 曲線の形ではなく、**何と何の関係か**で判断する。

{% include fe_article_footer.html %}
