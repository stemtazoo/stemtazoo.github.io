---
layout: page
title: RFI・RFPと調達先選定の流れとは？提案依頼から契約までを整理【基本情報技術者試験】
description: RFIは情報収集、RFPは具体的な提案依頼として整理し、提案書の評価から調達先選定、契約までの順番をFE科目Aで切り分けられるように解説します。
permalink: /fe/rfi-rfp-procurement-process/
tags: [fe, fe-strategy, system-planning, procurement, rfp]
fe_section: ストラテジ系
fe_subsection: システム企画
fe_order: 90
date: 2026-09-05
last_modified_at: 2026-12-10
---

## まず結論

システム調達の問題では、**「情報を集める → 提案を求める → 比較する → 調達先を決める → 契約する」**という流れを押さえるのが最優先です。

試験では、次の順番で考えると切り分けやすくなります。

```text
RFI
情報を集める
↓
RFP・RFQ
具体的な提案や見積りを求める
↓
提案書・見積書を受け取る
↓
提案評価
↓
調達先の選定
↓
契約
```

特に覚えたい判断基準はこれです。

> **評価してから選定する。選定してから契約する。**

## 直感的な説明

システム調達を、家のリフォーム業者を選ぶ場面に置き換えると分かりやすくなります。

```text
どんな業者がいるか知りたい
→ RFI

条件を伝えて具体案を出してほしい
→ RFP

金額を示してほしい
→ RFQ

届いた提案を比べる
→ 提案評価

お願いする業者を決める
→ 調達先の選定

条件を確認して正式に依頼する
→ 契約
```

つまり、いきなり業者を決めるのではありません。

**情報収集 → 提案依頼 → 比較 → 選定**という順番があります。

## 定義・仕組み

### RFI：情報提供依頼書

RFIは `Request For Information` の略で、**ベンダーから情報を集めるための文書**です。

まだ具体的な発注先を決める段階ではなく、例えば次のようなことを確認します。

- どのような製品やサービスがあるか
- どのような技術が利用できるか
- ベンダーにどのような実績があるか

試験では、

```text
情報収集
市場調査
候補を知る
```

といった言葉が出たら、まずRFIを疑います。

### RFP：提案依頼書

RFPは `Request For Proposal` の略で、**ベンダーに具体的な提案を求める文書**です。

調達対象のシステムや条件などを示し、ベンダーに提案書を作成してもらいます。

- 発注側 → ベンダー：RFP（提案依頼書）
- ベンダー → 発注側：提案書

RFPは依頼する文書であり、回答として提出される提案書とは異なります。

試験では、

```text
具体的な提案を求める
システム構成を提案してもらう
開発方法を提案してもらう
```

といった表現が目印です。

### RFQ：見積依頼書

RFQは `Request For Quotation` の略で、**見積りを求める文書**です。

RFPが「どう実現するかを含めて提案してほしい」という意味合いなのに対し、RFQは価格や費用の提示に注目します。

### 提案評価方法の決定

提案を依頼する前に、何を基準に比較するかを決めます。例えば、要求への適合度、費用、納期の評価基準や配点を先に決めておけば、提案を見てから特定のベンダーに有利な基準へ変えてしまうことを防ぎやすくなります。

### 提案評価

RFPなどに対して提出された提案書や見積書を比較します。

例えば、

- 要求への適合度
- 開発の確実性
- 信頼性
- 費用
- スケジュール
- 納期

などを評価します。

複数の評価項目に重みを付けて比較する問題では、[スコアリングモデルとは？重み付き評価と目標達成度の求め方]({{ '/fe/scoring-model/' | relative_url }})も関連します。

### 調達先の選定

提案評価の結果を使って、**どのベンダーから調達するかを決める工程**です。

ここで重要なのは、

```text
提案評価
↓
調達先の選定
```

という順番です。

### 契約

調達先を選定したあと、納入するもの、費用、納期、役割分担などを確認して契約します。

したがって、

```text
調達先の選定
↓
契約
```

です。

### IPAのシラバスでの位置付け

IPAの基本情報技術者試験シラバス Ver.9.2 では、ストラテジ系の「調達計画・実施」で、RFI、RFP・RFQ、提案書・見積書、調達選定、契約締結などが扱われています。

一次情報は次から確認できます。

- [IPA：試験要綱・シラバスについて](https://www.ipa.go.jp/shiken/syllabus/gaiyou.html)
- [IPA：基本情報技術者試験 シラバス Ver.9.2（PDF）](https://www.ipa.go.jp/shiken/syllabus/omgdg50000005kpe-att/syllabus_fe_ver9_2.pdf)

## 科目Aでどう出る？

科目Aでは、RFI・RFPなどの意味だけでなく、**調達プロセスの順番**が問われることがあります。

### 順番を問われたとき

例えば、

<ol class="fe-procurement-flow" aria-label="調達プロセスの5工程">
  <li><strong>提案評価方法の決定</strong><span>比較する基準を先に決める</span></li>
  <li><strong>提案依頼書（RFP）の発行</strong><span>候補へ具体的な提案を依頼する</span></li>
  <li><strong>提案評価</strong><span>届いた提案書を評価基準で比較する</span></li>
  <li><strong>調達先の選定</strong><span>評価結果を基に調達先を決める</span></li>
  <li><strong>調達の実施</strong><span>契約・発注などを進める</span></li>
</ol>

この5工程は提案評価方法の決定から始まる試験用の整理です。RFIによる情報収集などの準備が先行する場合もあります。

このとき、途中の用語を忘れても、次の考え方でかなり絞れます。

```text
提案してもらう
↓
比べる
↓
決める
↓
実行する
```

つまり、

> **お願いする → 比べる → 決める → 実施する**

です。

### 触って覚える：調達プロセスの順番

生産管理システムを調達する場面を想定し、提案評価方法の決定から調達の実施までを順番に選んでみましょう。

<div id="fe-procurement-demo" class="fe-order-demo" hidden>
  <p class="fe-order-demo__heading">最初に行う工程から順番にタップ</p>
  <p class="fe-order-demo__hint">選んだ工程は下のリストに追加されます。間違えたら「1つ戻す」で修正できます。</p>
  <div class="fe-order-demo__choices" data-choices></div>
  <p><strong>選んだ順番</strong></p>
  <ol class="fe-order-demo__sequence" data-sequence></ol>
  <div class="fe-order-demo__controls">
    <button type="button" data-check>判定する</button>
    <button type="button" data-undo>1つ戻す</button>
    <button type="button" data-reset>最初から</button>
  </div>
  <p class="fe-order-demo__status" data-status role="status" aria-live="polite"></p>
</div>
<link rel="stylesheet" href="{{ '/assets/css/fe-three-tier-processing-order.css' | relative_url }}">
<link rel="stylesheet" href="{{ '/assets/css/fe-procurement-order.css' | relative_url }}">
<script src="{{ '/assets/js/fe-procurement-order.js' | relative_url }}" defer></script>

### 用語を問われたとき

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="procurement-terms-c0">問題文のキーワード</th><th role="columnheader" scope="col" id="procurement-terms-c1">判断する用語</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="procurement-terms-r0" headers="procurement-terms-c0">情報を集める</th><td role="cell" headers="procurement-terms-r0 procurement-terms-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>RFI</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="procurement-terms-r1" headers="procurement-terms-c0">具体的な提案を求める</th><td role="cell" headers="procurement-terms-r1 procurement-terms-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>RFP</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="procurement-terms-r2" headers="procurement-terms-c0">見積りを求める</th><td role="cell" headers="procurement-terms-r2 procurement-terms-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>RFQ</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="procurement-terms-r3" headers="procurement-terms-c0">提案を比較する</th><td role="cell" headers="procurement-terms-r3 procurement-terms-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>提案評価</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="procurement-terms-r4" headers="procurement-terms-c0">ベンダーを決める</th><td role="cell" headers="procurement-terms-r4 procurement-terms-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>調達先の選定</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="procurement-terms-r5" headers="procurement-terms-c0">条件を確認して正式に合意する</th><td role="cell" headers="procurement-terms-r5 procurement-terms-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>契約</td></tr>
  </tbody>
</table>

## どんな場面で使う？

RFIやRFPは、企業が外部ベンダーからシステムやサービスを調達するときに使います。

例えば、

<ol class="fe-procurement-flow" aria-label="生産管理システムの調達例">
  <li><strong>導入目的の明確化</strong><span>新しい生産管理システムを導入したい</span></li>
  <li><strong>情報収集（RFI）</strong><span>製品やベンダーの情報を集める</span></li>
  <li><strong>提案評価方法の決定</strong><span>機能・費用・納期などの基準を決める</span></li>
  <li><strong>提案依頼（RFP）</strong><span>候補へ具体的な提案を依頼する</span></li>
  <li><strong>提案評価</strong><span>各社の提案を比較する</span></li>
  <li><strong>調達先の選定</strong><span>依頼するベンダーを決める</span></li>
</ol>

という流れです。

このため、試験では「システム企画」「外部委託」「ベンダー選定」などと一緒に登場しやすいテーマです。

## よくある誤解・混同

### RFIとRFPを逆にする

```text
RFI
→ まず情報を集める

RFP
→ 具体的な提案を求める
```

**I = Information**、**P = Proposal** と英単語で確認すると覚えやすくなります。

### RFPを出した直後に調達先を決めると思う

RFPを出すと、ベンダーから提案書が返ってきます。

その後、

```text
提案書を評価
↓
調達先を選定
```

する必要があります。

### 提案評価と調達先選定を同じものと考える

提案評価は**比較する工程**、調達先選定は**決定する工程**です。

```text
評価
→ 比べる

選定
→ 決める
```

ここを分けて考えると、並べ替え問題に強くなります。

### 選定と契約を逆にする

契約する相手を決める前に契約はできません。

```text
選定
↓
契約
```

と考えます。

## まとめ（試験直前用）

- **RFI**：情報を集める
- **RFP**：具体的な提案を求める
- **RFQ**：見積りを求める
- **提案評価方法の決定**：提案依頼前に評価基準を決める
- **提案評価**：提案を比較する
- **調達先選定**：ベンダーを決める
- **契約**：選定後に正式な条件を決める

試験直前は、次の1本で覚えておけば十分です。

```text
情報収集
→ 提案依頼
→ 評価
→ 選定
→ 契約
```

> **評価してから選定。選定してから契約。**

{% include fe_article_footer.html %}
