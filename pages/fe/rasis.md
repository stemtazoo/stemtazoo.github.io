---
layout: page
title: RASISとは？信頼性・可用性・保守性など5要素の違い【基本情報技術者試験】
description: RASISの5要素を「故障しにくい・必要なときに使える・直しやすい・データが正しい・不正から守る」で切り分けます。2つのS、保守性と保全性の違い、MTBF・MTTR・稼働率との対応を整理し、予約システムの例から科目Aの用語問題で判断する手掛かりを確認できます。
permalink: /fe/rasis/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/rasis.png
  width: 1200
  height: 630
  alt: "RASISの5要素の対応図。Rは信頼性、Aは可用性、最初のSは保守性、Iは保全性、最後のSは機密性・安全性"
tags: [fe, fe-technology, system, security]
fe_section: テクノロジ系
fe_subsection: システム構成要素
fe_order: 10
date: 2026-10-03
last_modified_at: 2027-01-01
---

## まず結論

**RASISは、コンピュータシステムを信頼性・可用性・保守性・完全性（保全性）・安全性（機密性）の5つの観点で評価する考え方**です。

「故障しにくい」「必要なときに使える」「直しやすい」「データが正しい」「不正から守る」と意味に置き換えると、似た用語を切り分けやすくなります。特に、2つのSは別の英単語です。

RASISを約140字でまとめると、次のようになります。

> RASISは、情報システムを信頼性（故障しにくさ）、可用性（必要なときに使えること）、保守性（直しやすさ）、完全性（データの正しさ）、安全性（不正から守ること）の5観点で評価する考え方で、英単語の頭文字を並べたものである。故障の少なさだけでなく、復旧や情報の扱いまで含めて品質を捉える。

<picture>
  <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/rasis-mobile.png" width="1120" height="1400">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/rasis.png"
       width="1200" height="630"
       alt="RASISの5要素の対応図。Rは信頼性、Aは可用性、最初のSは保守性、Iは保全性、最後のSは機密性・安全性"
       loading="lazy"
       decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

## 直感的な説明

予約システムでは、「予約を登録する機能がある」だけでは安心して使えません。同じシステムでも、次の5つを別々に確認します。

<table class="study-comparison study-comparison--stack" role="table" aria-label="予約システムの5つの評価観点">
  <thead role="rowgroup">
    <tr role="row">
      <th role="columnheader" scope="col" id="fe-rasis-reservation-c0">観点</th>
      <th role="columnheader" scope="col" id="fe-rasis-reservation-c1">確認したいこと</th>
      <th role="columnheader" scope="col" id="fe-rasis-reservation-c2">予約システムの例</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-reservation-r0" headers="fe-rasis-reservation-c0">信頼性</th>
      <td role="cell" headers="fe-rasis-reservation-r0 fe-rasis-reservation-c1"><span class="study-comparison__label" aria-hidden="true">確認したいこと</span>故障しにくいか</td>
      <td role="cell" headers="fe-rasis-reservation-r0 fe-rasis-reservation-c2"><span class="study-comparison__label" aria-hidden="true">予約システムの例</span>長時間、正常に動き続ける</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-reservation-r1" headers="fe-rasis-reservation-c0">可用性</th>
      <td role="cell" headers="fe-rasis-reservation-r1 fe-rasis-reservation-c1"><span class="study-comparison__label" aria-hidden="true">確認したいこと</span>必要なときに使えるか</td>
      <td role="cell" headers="fe-rasis-reservation-r1 fe-rasis-reservation-c2"><span class="study-comparison__label" aria-hidden="true">予約システムの例</span>受付時間に予約を登録できる</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-reservation-r2" headers="fe-rasis-reservation-c0">保守性</th>
      <td role="cell" headers="fe-rasis-reservation-r2 fe-rasis-reservation-c1"><span class="study-comparison__label" aria-hidden="true">確認したいこと</span>障害時に直しやすいか</td>
      <td role="cell" headers="fe-rasis-reservation-r2 fe-rasis-reservation-c2"><span class="study-comparison__label" aria-hidden="true">予約システムの例</span>原因を調べやすく、復旧手順が整っている</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-reservation-r3" headers="fe-rasis-reservation-c0">完全性（保全性）</th>
      <td role="cell" headers="fe-rasis-reservation-r3 fe-rasis-reservation-c1"><span class="study-comparison__label" aria-hidden="true">確認したいこと</span>データの正しさが保たれるか</td>
      <td role="cell" headers="fe-rasis-reservation-r3 fe-rasis-reservation-c2"><span class="study-comparison__label" aria-hidden="true">予約システムの例</span>予約日時や人数が欠落・改ざんされない</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-reservation-r4" headers="fe-rasis-reservation-c0">安全性（機密性）</th>
      <td role="cell" headers="fe-rasis-reservation-r4 fe-rasis-reservation-c1"><span class="study-comparison__label" aria-hidden="true">確認したいこと</span>許可されていない人に情報を見せないか</td>
      <td role="cell" headers="fe-rasis-reservation-r4 fe-rasis-reservation-c2"><span class="study-comparison__label" aria-hidden="true">予約システムの例</span>利用者の連絡先を担当者だけが閲覧できる</td>
    </tr>
  </tbody>
</table>

例えば、故障が少なくても、故障するたびに復旧に何日もかかるなら、必要なときに使えない時間が増えます。**故障しにくさと、使える状態を保つことは同じではありません。**

## 定義・仕組み

RASISは「レイシス」と読み、次の英単語の頭文字を並べたものです。

<table class="study-comparison study-comparison--stack" role="table" aria-label="RASISの構成要素と判断材料">
  <thead role="rowgroup">
    <tr role="row">
      <th role="columnheader" scope="col" id="fe-rasis-definition-c0">文字</th>
      <th role="columnheader" scope="col" id="fe-rasis-definition-c1">英語</th>
      <th role="columnheader" scope="col" id="fe-rasis-definition-c2">日本語での呼び方</th>
      <th role="columnheader" scope="col" id="fe-rasis-definition-c3">代表的な判断材料</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-definition-r0" headers="fe-rasis-definition-c0">R</th>
      <td role="cell" headers="fe-rasis-definition-r0 fe-rasis-definition-c1"><span class="study-comparison__label" aria-hidden="true">英語</span>Reliability</td>
      <td role="cell" headers="fe-rasis-definition-r0 fe-rasis-definition-c2"><span class="study-comparison__label" aria-hidden="true">日本語での呼び方</span>信頼性</td>
      <td role="cell" headers="fe-rasis-definition-r0 fe-rasis-definition-c3"><span class="study-comparison__label" aria-hidden="true">代表的な判断材料</span>MTBF（平均故障間隔）が大きいほど、故障せず動く時間が長い</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-definition-r1" headers="fe-rasis-definition-c0">A</th>
      <td role="cell" headers="fe-rasis-definition-r1 fe-rasis-definition-c1"><span class="study-comparison__label" aria-hidden="true">英語</span>Availability</td>
      <td role="cell" headers="fe-rasis-definition-r1 fe-rasis-definition-c2"><span class="study-comparison__label" aria-hidden="true">日本語での呼び方</span>可用性</td>
      <td role="cell" headers="fe-rasis-definition-r1 fe-rasis-definition-c3"><span class="study-comparison__label" aria-hidden="true">代表的な判断材料</span>稼働率が高いほど、使える時間の割合が大きい</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-definition-r2" headers="fe-rasis-definition-c0">最初のS</th>
      <td role="cell" headers="fe-rasis-definition-r2 fe-rasis-definition-c1"><span class="study-comparison__label" aria-hidden="true">英語</span>Serviceability</td>
      <td role="cell" headers="fe-rasis-definition-r2 fe-rasis-definition-c2"><span class="study-comparison__label" aria-hidden="true">日本語での呼び方</span>保守性</td>
      <td role="cell" headers="fe-rasis-definition-r2 fe-rasis-definition-c3"><span class="study-comparison__label" aria-hidden="true">代表的な判断材料</span>MTTR（平均修理時間）が小さいほど、修理にかかる時間が短い</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-definition-r3" headers="fe-rasis-definition-c0">I</th>
      <td role="cell" headers="fe-rasis-definition-r3 fe-rasis-definition-c1"><span class="study-comparison__label" aria-hidden="true">英語</span>Integrity</td>
      <td role="cell" headers="fe-rasis-definition-r3 fe-rasis-definition-c2"><span class="study-comparison__label" aria-hidden="true">日本語での呼び方</span>完全性（保全性）</td>
      <td role="cell" headers="fe-rasis-definition-r3 fe-rasis-definition-c3"><span class="study-comparison__label" aria-hidden="true">代表的な判断材料</span>データや処理の正確さが保たれ、欠落や改ざんがない</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-definition-r4" headers="fe-rasis-definition-c0">最後のS</th>
      <td role="cell" headers="fe-rasis-definition-r4 fe-rasis-definition-c1"><span class="study-comparison__label" aria-hidden="true">英語</span>Security</td>
      <td role="cell" headers="fe-rasis-definition-r4 fe-rasis-definition-c2"><span class="study-comparison__label" aria-hidden="true">日本語での呼び方</span>安全性（機密性）</td>
      <td role="cell" headers="fe-rasis-definition-r4 fe-rasis-definition-c3"><span class="study-comparison__label" aria-hidden="true">代表的な判断材料</span>不正アクセスや漏えいなどからシステム・情報を守る</td>
    </tr>
  </tbody>
</table>

日本語の表記には揺れがあります。Integrityは「保全性」「完全性」、Securityは「機密性」「安全性」と表されることがあります。IPAの[基本情報技術者試験シラバス（Ver.1.9.2）](https://www.ipa.go.jp/shiken/syllabus/gaiyou.html)では、Integrityを「完全性」、Securityを「安全性」と表記しています。教材によって「保全性」「機密性」と書かれていても、英語と意味が対応していれば同じ要素です。

覚え方は、頭文字を「**しん・か・ほ・ほ・き**」（信頼性・可用性・保守性・保全性・機密性）と読む方法がよく使われます。前半のRASは「壊れにくい・使える・直しやすい」という稼働の話、後半のISは「データの正しさ・不正からの保護」という情報の話、と分けて捉えると順番を思い出しやすくなります。

ここでのSecurityは、セキュリティに関する広い観点です。RASISで「機密性」と訳されるからといって、Security全体が情報を秘密にすることだけを意味するわけではありません。

IPAが公開する[非機能要求記述ガイドライン（2008年、PDF）](https://www.ipa.go.jp/archive/digital/iot-en-ci/jyouryuu/hikinou/ps6vr700000077he-att/000004469.pdf)の補足説明には、この5要素の対応が示されています。ここではRASISという用語の確認に用いており、最新のソフトウェア品質規格の分類として扱っているわけではありません。

### MTBF・MTTRと可用性の関係

故障と修理を繰り返すシステムで、稼働率を求める代表的な式は次のとおりです。

**稼働率 = MTBF / (MTBF + MTTR)**

MTBFは故障せずに稼働した時間の平均、MTTRは修理にかかった時間の平均です。

小さい画面では、数値の比較表を横にスクロールして確認できます。

| 条件 | MTBF | MTTR | 稼働率 |
|---|---:|---:|---:|
| 修理に時間がかかる | 100時間 | 10時間 | 約90.9% |
| 修理を早く終えられる | 100時間 | 1時間 | 約99.0% |

この比較ではMTBFは同じです。それでも、MTTRを短くすれば停止する時間が減り、稼働率は高まります。**保守性の改善が可用性の向上につながる**例です。

時間の集計や計算方法は[MTBF・MTTRと稼働率の関係](/fe/mtbf-mttr/)で、利用者が必要な機能を使えるという観点は[サービスの可用性](/fe/service-availability/)で詳しく確認できます。

## 科目Aでどう出る？

RASISの構成要素や、説明と用語の対応を判断します。略称の順番に加えて、**何を評価している文か**を読み取るのがポイントです。

<table class="study-comparison study-comparison--stack" role="table" aria-label="科目Aの説明と対応する要素">
  <thead role="rowgroup">
    <tr role="row">
      <th role="columnheader" scope="col" id="fe-rasis-exam-c0">説明の手掛かり</th>
      <th role="columnheader" scope="col" id="fe-rasis-exam-c1">対応する要素</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-exam-r0" headers="fe-rasis-exam-c0">故障せずに動作する、平均故障間隔が長い</th>
      <td role="cell" headers="fe-rasis-exam-r0 fe-rasis-exam-c1"><span class="study-comparison__label" aria-hidden="true">対応する要素</span>信頼性（R）</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-exam-r1" headers="fe-rasis-exam-c0">必要なときに利用できる、稼働率が高い</th>
      <td role="cell" headers="fe-rasis-exam-r1 fe-rasis-exam-c1"><span class="study-comparison__label" aria-hidden="true">対応する要素</span>可用性（A）</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-exam-r2" headers="fe-rasis-exam-c0">修理しやすい、平均修理時間が短い</th>
      <td role="cell" headers="fe-rasis-exam-r2 fe-rasis-exam-c1"><span class="study-comparison__label" aria-hidden="true">対応する要素</span>保守性（最初のS）</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-exam-r3" headers="fe-rasis-exam-c0">データが正確、欠落・改ざんを防ぐ</th>
      <td role="cell" headers="fe-rasis-exam-r3 fe-rasis-exam-c1"><span class="study-comparison__label" aria-hidden="true">対応する要素</span>完全性（保全性）（I）</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-exam-r4" headers="fe-rasis-exam-c0">許可されていないアクセスや情報漏えいを防ぐ</th>
      <td role="cell" headers="fe-rasis-exam-r4 fe-rasis-exam-c1"><span class="study-comparison__label" aria-hidden="true">対応する要素</span>安全性（機密性）（最後のS）</td>
    </tr>
  </tbody>
</table>

経済性や拡張性などもシステムにとって大切ですが、RASISの5文字に対応する構成要素ではありません。「良いシステムの条件」というだけで選ばず、英語の頭文字との対応を確認します。

## どんな場面で使う？

システムの設計や運用で、「どの品質を改善したいか」を整理する場面で役立ちます。

例えば、予約システムで復旧手順を整備する直接の目的は、障害時に直しやすくすることです。これは保守性に関係し、復旧時間が短くなれば可用性の向上にもつながります。

一方、担当者のアクセス権限を設定する目的は、不正な閲覧や変更を防ぐことです。これはSecurityに関係し、変更を防ぐことでIntegrityを守ることにもつながります。

**実際の対策は複数の要素に関係します。** 用語問題では、対策名だけで決めず、説明が「直しやすさ」「使える状態」「情報の保護」のどれを直接評価しているかを見ます。

## よくある誤解・混同

<table class="study-comparison study-comparison--stack" role="table" aria-label="よくある誤解と切り分け方">
  <thead role="rowgroup">
    <tr role="row">
      <th role="columnheader" scope="col" id="fe-rasis-confusion-c0">混同</th>
      <th role="columnheader" scope="col" id="fe-rasis-confusion-c1">切り分け方</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-confusion-r0" headers="fe-rasis-confusion-c0">信頼性と可用性は同じ</th>
      <td role="cell" headers="fe-rasis-confusion-r0 fe-rasis-confusion-c1"><span class="study-comparison__label" aria-hidden="true">切り分け方</span>信頼性は故障しにくさ。可用性は必要なときに使えること</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-confusion-r1" headers="fe-rasis-confusion-c0">保守性と保全性は同じ</th>
      <td role="cell" headers="fe-rasis-confusion-r1 fe-rasis-confusion-c1"><span class="study-comparison__label" aria-hidden="true">切り分け方</span>保守性は修理・復旧のしやすさ。保全性はデータや処理の正しさ</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-confusion-r2" headers="fe-rasis-confusion-c0">2つのSは同じ意味</th>
      <td role="cell" headers="fe-rasis-confusion-r2 fe-rasis-confusion-c1"><span class="study-comparison__label" aria-hidden="true">切り分け方</span>最初はServiceability、最後はSecurity</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-confusion-r3" headers="fe-rasis-confusion-c0">Securityは災害や障害への耐性だけを表す</th>
      <td role="cell" headers="fe-rasis-confusion-r3 fe-rasis-confusion-c1"><span class="study-comparison__label" aria-hidden="true">切り分け方</span>不正アクセスや漏えいから守る観点も必要。災害対策は可用性や復旧にも関係する</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-rasis-confusion-r4" headers="fe-rasis-confusion-c0">稼働率が高ければ、情報も安全</th>
      <td role="cell" headers="fe-rasis-confusion-r4 fe-rasis-confusion-c1"><span class="study-comparison__label" aria-hidden="true">切り分け方</span>利用できても漏えいや改ざんは起こり得る。別の観点で確認する</td>
    </tr>
  </tbody>
</table>

情報セキュリティの[CIA（機密性・完全性・可用性）](/fe/cia-triad/)とは重なる観点がありますが、略称を作る英単語と整理の目的が異なります。RASISの最後のSを、CIAのCと完全に同じ範囲だと考えないようにします。

## 確認問題

**問1**　情報システムを評価する指標には信頼性、【　】、保守性、完全性、安全性の5つがあり、それぞれの英単語の頭文字を取ってRASISと呼ばれている。【　】に入るものはどれか。

- ア：可用性
- イ：双方向性
- ウ：伝播性
- エ：残存性

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ア**

- ア：可用性（Availability）はRASISのAです。必要なときにシステムを利用できる度合いを評価します。
- イ：双方向性は通信の性質を表す言葉で、RASISの構成要素ではありません。
- ウ：伝播性もRASISの構成要素ではありません。
- エ：残存性もRASISの構成要素ではありません。

</details>

**問2**　障害が発生したときに、原因の特定や復旧を短時間で行えるようにする対策が直接高めるRASISの要素はどれか。

- ア：信頼性
- イ：保守性
- ウ：完全性（保全性）
- エ：安全性（機密性）

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- ア：信頼性は故障しにくさの評価です。故障後の直しやすさとは別の観点です。
- イ：保守性（Serviceability）は、障害時の修理・復旧のしやすさの評価です。MTTRが小さいほど保守性が高いと判断します。
- ウ：完全性（保全性）は、データや処理の正確さが保たれることの評価です。
- エ：安全性（機密性）は、不正アクセスや情報漏えいなどから守ることの評価です。

</details>

## まとめ（試験直前用）

- Rは信頼性：故障しにくい。MTBFは大きいほどよい。
- Aは可用性：必要なときに使える。代表指標は稼働率。
- 最初のSは保守性：直しやすい。MTTRは小さいほどよい。
- Iは完全性（保全性）：データや処理の正しさを保つ。
- 最後のSは安全性（機密性）：不正アクセスや漏えいなどから守る。

{% include fe_article_footer.html %}

