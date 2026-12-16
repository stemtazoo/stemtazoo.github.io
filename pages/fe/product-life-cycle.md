---
layout: page
title: プロダクトライフサイクルとは？導入期・成長期・成熟期・衰退期の見分け方【基本情報技術者試験】
description: プロダクトライフサイクルの4段階を、導入期・成長期・成熟期・衰退期の特徴と「売上急増」「差別化」「需要減少」などの判断語から切り分け、FE科目Aで迷わない見分け方を整理します。
permalink: /fe/product-life-cycle/
tags: [fe, fe-strategy, business, marketing]
fe_section: ストラテジ系
fe_subsection: 経営戦略・業務システム
fe_order: 50
date: 2026-08-31
last_modified_at: 2026-12-16
---

## まず結論

プロダクトライフサイクルとは、**製品が市場に投入されてから、成長・成熟を経て、やがて需要が減少していく流れを段階で捉える考え方**です。

基本情報技術者試験では、4段階を次の合図で切り分けます。

```text
認知を広げる・需要を作る
→ 導入期

市場拡大・売上が急増
→ 成長期

競争激化・差別化・コストダウン
→ 成熟期

需要減少・撤退
→ 衰退期
```

特に重要なのは、**成長期と成熟期の違い**です。

> **市場そのものが伸びているなら成長期。市場の伸びが鈍り、限られた需要を奪い合うなら成熟期。**

## 直感的な説明

新しい製品が市場に出てから、長く売れ続けるまでを考えてみます。

最初は、その製品を知っている人が少ないため、まず認知を広げる必要があります。

その後、良さが知られると市場が一気に広がり、売上も伸びます。

さらに普及すると、多くの企業が参入し、競争が激しくなります。

最後は、新しい技術や代替製品に置き換わって需要が減っていきます。

```text
知られていない
↓
売れ始める
↓
市場が大きくなる
↓
競争が激しくなる
↓
需要が減る
```

この流れを、導入期・成長期・成熟期・衰退期の4段階で整理します。

### 売上曲線で4段階を確認する

次の図は、製品が市場に投入されてからの**売上の変化を模式的に示したもの**です。

<div class="fe-plc-chart" role="img" aria-label="導入期は売上が少なく、成長期に急増、成熟期に高水準で伸びが鈍り、衰退期に減少する概念図">
  <svg viewBox="0 0 660 300" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">
    <rect x="55" y="20" width="140" height="230" fill="#8caeab" fill-opacity=".13"/>
    <rect x="195" y="20" width="140" height="230" fill="#94a9c2" fill-opacity=".13"/>
    <rect x="335" y="20" width="140" height="230" fill="#c2b19a" fill-opacity=".13"/>
    <rect x="475" y="20" width="140" height="230" fill="#b5a9b7" fill-opacity=".13"/>
    <path d="M55 20 V250 H620" stroke="currentColor" stroke-width="1.5" fill="none"/>
    <path d="M75 235 C130 235 162 220 195 198 S278 75 335 60 S427 53 475 65 S560 140 605 205" fill="none" stroke="#578c91" stroke-width="5" stroke-linecap="round"/>
    <g fill="currentColor" font-size="15" text-anchor="middle">
      <text x="125" y="274">導入期</text><text x="265" y="274">成長期</text><text x="405" y="274">成熟期</text><text x="545" y="274">衰退期</text>
      <text x="31" y="32" font-size="13">売上</text><text x="616" y="294" font-size="13">時間</text>
    </g>
    <g fill="currentColor" font-size="12" text-anchor="middle">
      <text x="125" y="213">認知を広げる</text>
      <text x="265" y="126">急増</text>
      <text x="405" y="86">伸びが鈍る</text>
      <text x="545" y="125">減少</text>
    </g>
  </svg>
  <p class="fe-plc-chart-note">※ 学習用の概念図です。実際の製品の売上は必ずしもこの形にはなりません。</p>
</div>

<style>
.fe-plc-chart{max-width:700px;margin:1.3rem auto;padding:.75rem;border:1px solid #aab8c3;border-radius:10px}
.fe-plc-chart svg{width:100%;height:auto;display:block}
.fe-plc-chart-note{font-size:.82rem;opacity:.8;margin:.5rem 0 0}
</style>

**成熟期は「売上が減る時期」ではありません。** 売上が高水準でも、伸びが鈍くなることがポイントです。

## 定義・仕組み

### 導入期

製品を市場へ投入したばかりの段階です。

認知度が低く、需要もまだ小さいため、**新規需要の開拓や製品の認知向上**が重要です。

```text
市場
→ まだ小さい

売上
→ まだ少ない

重要なこと
→ 認知・需要開拓
```

### 成長期

製品の価値が市場に理解され、需要が急速に増える段階です。

売上が伸び、市場も拡大します。一方で、成長を取り込むために販売チャネルの拡大や広告などの投資も必要になります。

```text
市場
→ 急速に拡大

売上
→ 急増

重要なこと
→ 販売網・生産能力・投資の拡大
```

### 成熟期

市場への普及が進み、需要の伸びが鈍くなる段階です。

競争企業も増え、限られた市場の中でシェアを奪い合うため、**差別化・市場の細分化・コストダウン**が重要になります。

```text
市場
→ 大きいが伸びにくい

売上
→ 高水準だが伸びは鈍い

重要なこと
→ 差別化・効率化・コストダウン
```

### 衰退期

市場全体の需要が減少する段階です。

代替製品や新技術へ移行する利用者が増え、撤退する企業も出てきます。

```text
市場
→ 縮小

売上
→ 減少

重要なこと
→ 撤退・縮小・代替市場の検討
```

このテーマは、基本情報技術者試験のストラテジ系・経営戦略に関係します。公式の出題範囲は、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) で確認できます。

## 科目Aでどう出る？

科目Aでは、各段階の特徴を説明した文章から、どの段階かを選ばせる問題が出ます。

### 判断語で切る

<table class="study-comparison study-comparison--stack" id="product-life-cycle-clues" role="table" aria-label="プロダクトライフサイクルの段階と判断語">
  <thead role="rowgroup">
    <tr role="row">
      <th scope="col" role="columnheader" id="product-life-cycle-clues-stage">段階</th>
      <th scope="col" role="columnheader" id="product-life-cycle-clues-clue">問題文の手掛かり</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="product-life-cycle-clues-row-1">導入期</th>
      <td role="cell" headers="product-life-cycle-clues-row-1 product-life-cycle-clues-clue"><span class="study-comparison__label" aria-hidden="true">問題文の手掛かり</span>新規需要の開拓、認知向上</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="product-life-cycle-clues-row-2">成長期</th>
      <td role="cell" headers="product-life-cycle-clues-row-2 product-life-cycle-clues-clue"><span class="study-comparison__label" aria-hidden="true">問題文の手掛かり</span>市場拡大、売上急増、販売チャネル拡大</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="product-life-cycle-clues-row-3">成熟期</th>
      <td role="cell" headers="product-life-cycle-clues-row-3 product-life-cycle-clues-clue"><span class="study-comparison__label" aria-hidden="true">問題文の手掛かり</span>競争激化、差別化、市場細分化、コストダウン</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="product-life-cycle-clues-row-4">衰退期</th>
      <td role="cell" headers="product-life-cycle-clues-row-4 product-life-cycle-clues-clue"><span class="study-comparison__label" aria-hidden="true">問題文の手掛かり</span>需要減少、撤退、代替市場</td>
    </tr>
  </tbody>
</table>

### 「新規参入」と「導入期」を混同しない

「新規参入企業が増える」とあっても、**製品の導入期とは限りません**。

- **導入期**：製品を初めて市場に出し、先進的な消費者への販売や認知度向上を進める
- **成長期**：売上が急増し、成長市場を狙う企業の新規参入で競争が激しくなる

試験では「新規」という一語ではなく、**市場全体の売上がどのように変化しているか**を先に確認します。

### 成長期と成熟期を区別する

ここが最も混同しやすい部分です。

```text
市場そのものが大きくなっている
→ 成長期

市場は大きいが、伸びが鈍い
→ 成熟期
```

成長期でも競争は増えますが、まだ市場全体が伸びています。

成熟期では、市場成長が鈍るため、**競争相手との差別化やコスト低減**が前面に出ます。

「需要が大きくなる」と書かれていたら、企業の施策まで読みましょう。伸びる需要に応えて販路を広げるなら**成長期**、普及した市場でシェアを守るために製品を差別化し、コストを下げるなら**成熟期**です。

## どんな場面で使う？

プロダクトライフサイクルは、製品の現在位置に応じて戦略を変えるときに使います。

### 導入期

認知を広げるため、広告や販売促進を行います。

### 成長期

需要増に対応するため、生産能力や販売チャネルを拡大します。

### 成熟期

シェア維持のため、製品差別化、価格戦略、コストダウンを進めます。

### 衰退期

投資を抑え、撤退や新市場への移行を検討します。

## よくある誤解・混同

### 売上が伸びているなら導入期？

違います。

導入期は、まだ市場に知られておらず、需要開拓が中心です。

売上が急速に伸び、市場そのものが拡大しているなら成長期です。

### 競争が激しいなら成長期？

競争は成長期でも起こりますが、**差別化・市場細分化・コストダウン**が強く出る場合は成熟期を考えます。

```text
市場拡大が中心
→ 成長期

限られた市場で競争が中心
→ 成熟期
```

### 需要が減ったらすぐ撤退？

必ずしもそうではありません。

衰退期では、縮小、撤退、ニッチ市場への集中、代替市場への進出などを検討します。

試験では、**需要減少や撤退企業の増加**が衰退期の合図です。

### 各段階の売上だけを暗記すればよい？

売上だけでは判断しにくいことがあります。

FEでは、次のように**市場の状態と戦略をセット**で見る方が安定します。

```text
需要を作る
→ 導入期

市場を取り込む
→ 成長期

シェアを守る
→ 成熟期

縮小・撤退を考える
→ 衰退期
```

## まとめ（試験直前用）

- プロダクトライフサイクルは、導入期 → 成長期 → 成熟期 → 衰退期の順
- 認知向上・需要開拓なら導入期
- 市場拡大・売上急増なら成長期
- 差別化・市場細分化・コストダウンなら成熟期
- 需要減少・撤退なら衰退期
- 成長期と成熟期は、**市場そのものがまだ伸びているか**で切り分ける

試験直前には、次の4語で思い出します。

```text
導入期 → 認知
成長期 → 拡大
成熟期 → 競争
衰退期 → 減少
```

> **市場拡大なら成長期。差別化とコストダウンが前面に出たら成熟期。**

{% include fe_article_footer.html %}
