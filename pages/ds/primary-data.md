---
layout: page
title: 一次データとは？アンケート・実験・自社ログの具体例【DS検定】
description: "一次データとは、調査目的に合わせて自分たちが直接収集するデータです。アンケート、インタビュー、実験、センサー計測、自社ログなどの具体例と、収集設計・品質管理で注意するポイントをDS検定向けに整理します。"
permalink: /ds/primary-data/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/primary-data.png
  width: 1731
  height: 909
  alt: "一次データは目的に合わせて自分たちが直接集めるデータであり、アンケート・実験・センサー計測がその収集例であることを示す図"
categories: [business]
tags: [ds, data-understanding, design]
ds_area: foundation
ds_section: data-understanding
prev: /ds/power-law/
next: /ds/primary-secondary-data/
last_modified_at: 2026-12-30
---

## まず結論

一次データ（Primary Data）とは、**今回の調査・分析の目的に合わせて、アンケート・観察・実験・計測などで自分たちが直接収集したデータ**です。

DS検定では、直接収集したかどうかに加えて、**収集したときの目的と今回の利用目的が合っているか**を確認します。二次データ（Secondary Data）は、別の目的で収集済みのデータを再利用するものです。

まずは次のように覚えると判断しやすいです。

<table class="study-comparison study-comparison--stack" role="table" aria-label="一次データと二次データの判断基準">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="ds-primary-data-definition-c0">用語</th><th role="columnheader" scope="col" id="ds-primary-data-definition-c1">判断基準</th><th role="columnheader" scope="col" id="ds-primary-data-definition-c2">例</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-data-definition-r0" headers="ds-primary-data-definition-c0">一次データ</th>
      <td role="cell" headers="ds-primary-data-definition-r0 ds-primary-data-definition-c1"><span class="study-comparison__label" aria-hidden="true">判断基準</span>今回の目的に合わせて直接収集</td>
      <td role="cell" headers="ds-primary-data-definition-r0 ds-primary-data-definition-c2"><span class="study-comparison__label" aria-hidden="true">例</span>今回のアンケート、実験結果、計測ログ</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-data-definition-r1" headers="ds-primary-data-definition-c0">二次データ</th>
      <td role="cell" headers="ds-primary-data-definition-r1 ds-primary-data-definition-c1"><span class="study-comparison__label" aria-hidden="true">判断基準</span>別の目的で収集済みのデータを再利用（自社・他者を問わない）</td>
      <td role="cell" headers="ds-primary-data-definition-r1 ds-primary-data-definition-c2"><span class="study-comparison__label" aria-hidden="true">例</span>政府統計、調査会社レポート、過去の自社記録</td>
    </tr>
  </tbody>
</table>

試験では、ダウンロードやスクレイピングといった**取得手段**だけで決めず、**誰が、何の目的で最初に収集・生成したデータか**を見るのがポイントです。

同じデータでも利用者や利用目的によって分類が変わります。自社が今回の顧客調査のために集めた回答は一次データですが、その結果を別会社が自社の分析に利用したり、自社が後日別の調査に再利用したりする場合は二次データとして扱います。

**この記事では**、一次データの集め方と品質管理を中心に説明します。「政府統計や他社のデータはどちら？」「一次・二次の違いを一覧で見たい」という場合は、[一次データと二次データの違い]({{ '/ds/primary-secondary-data/' | relative_url }})を先に確認してください。

---

## 直感的な説明

<figure style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/primary-data-mobile.png" width="1024" height="1536">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/primary-data.png" width="1731" height="909" loading="lazy" decoding="async" alt="一次データの直接収集の具体例として、アンケート・実験・センサー計測の3つを示した図" style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
</figure>


一次データは、調べたい目的に合わせて自分たちで直接集めた情報です。現場観察だけでなく、アンケートやセンサーによる計測も含まれます。

たとえば、売上が落ちた原因を調べたいとします。

日常の売上管理のために作成された既存レポートを、今回の原因調査に再利用するなら二次データです。

一方で、

- 店舗で来店客を観察する
- 顧客にアンケートを取る
- 店員へインタビューする
- 今回の調査用に自社アプリの離脱箇所を記録する

といった方法で、自分たちの目的に合わせて直接集めたものは一次データです。

一次データは、単に「新しいデータ」ではありません。  
**知りたい課題に合わせて、自分たちで直接集めるデータ**です。

そのため、現場の文脈や利用者の声を理解しやすい反面、時間やコストがかかります。

---

## 定義・仕組み

一次データは、分析目的に合わせて新たに収集するオリジナルデータです。

代表的な収集方法は次のとおりです。

<table class="study-comparison study-comparison--stack" role="table" aria-label="一次データの6つの収集方法">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="ds-primary-data-methods-c0">収集方法</th><th role="columnheader" scope="col" id="ds-primary-data-methods-c1">内容</th><th role="columnheader" scope="col" id="ds-primary-data-methods-c2">例</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-data-methods-r0" headers="ds-primary-data-methods-c0">アンケート</th>
      <td role="cell" headers="ds-primary-data-methods-r0 ds-primary-data-methods-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>対象者に質問して回答を集める</td>
      <td role="cell" headers="ds-primary-data-methods-r0 ds-primary-data-methods-c2"><span class="study-comparison__label" aria-hidden="true">例</span>顧客満足度調査</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-data-methods-r1" headers="ds-primary-data-methods-c0">インタビュー</th>
      <td role="cell" headers="ds-primary-data-methods-r1 ds-primary-data-methods-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>対話で理由や背景を聞く</td>
      <td role="cell" headers="ds-primary-data-methods-r1 ds-primary-data-methods-c2"><span class="study-comparison__label" aria-hidden="true">例</span>利用者への聞き取り</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-data-methods-r2" headers="ds-primary-data-methods-c0">観察</th>
      <td role="cell" headers="ds-primary-data-methods-r2 ds-primary-data-methods-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>現場の行動や状況を記録する</td>
      <td role="cell" headers="ds-primary-data-methods-r2 ds-primary-data-methods-c2"><span class="study-comparison__label" aria-hidden="true">例</span>店舗内の動線観察</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-data-methods-r3" headers="ds-primary-data-methods-c0">実験</th>
      <td role="cell" headers="ds-primary-data-methods-r3 ds-primary-data-methods-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>条件を変えて結果を測る</td>
      <td role="cell" headers="ds-primary-data-methods-r3 ds-primary-data-methods-c2"><span class="study-comparison__label" aria-hidden="true">例</span>A/Bテスト</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-data-methods-r4" headers="ds-primary-data-methods-c0">センサー計測</th>
      <td role="cell" headers="ds-primary-data-methods-r4 ds-primary-data-methods-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>機器や環境から直接測る</td>
      <td role="cell" headers="ds-primary-data-methods-r4 ds-primary-data-methods-c2"><span class="study-comparison__label" aria-hidden="true">例</span>温度、振動、位置情報</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-data-methods-r5" headers="ds-primary-data-methods-c0">自社ログ</th>
      <td role="cell" headers="ds-primary-data-methods-r5 ds-primary-data-methods-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>今回の目的に合わせて利用記録を収集する</td>
      <td role="cell" headers="ds-primary-data-methods-r5 ds-primary-data-methods-c2"><span class="study-comparison__label" aria-hidden="true">例</span>アクセスログ、購買ログ</td>
    </tr>
  </tbody>
</table>

一次データの大きな特徴は、**目的に合わせて設計できること**です。

たとえば、「顧客がなぜ離脱するのか」を知りたい場合、既存の統計データだけでは分からないことがあります。  
そのとき、調査のために自社サービスの操作ログを記録したり、顧客インタビューを実施したりすると、課題に近い情報を得られます。

一方で、一次データは設計を誤ると偏ったデータになります。

たとえば、

- 質問文が誘導的
- 回答者が一部の属性に偏っている
- 観察期間が短すぎる
- 測定条件が統一されていない

といった場合、せっかく集めた一次データでも、判断を誤る原因になります。

DS検定では、一次データを「常に正しいデータ」と考えるのではなく、**目的に合うよう設計し、品質を確認する必要があるデータ**として理解します。

---

## どんな場面で使う？

一次データは、既存データだけでは判断できない場面で使います。

### 原因を深く知りたいとき

売上やアクセス数の変化は、既存のレポートでも確認できます。

しかし、「なぜ変化したのか」を調べるには、今回の目的で行う顧客への聞き取り、現場観察、操作ログの収集などが役立ちます。得られた傾向だけで原因を断定しないことも重要です。

### 仮説を検証したいとき

新しい施策の効果を確かめるときも、一次データが使われます。

たとえば、Webサイトのボタン色を変えたときにクリック率が上がるかをA/Bテストで確認する場合、その実験結果は一次データです。

### 自社独自の意思決定をしたいとき

公開統計や業界レポートは便利ですが、自社の顧客や製品にそのまま当てはまるとは限りません。

今回の目的のために収集する自社アンケートや操作ログは、意思決定に役立ちます。過去の問い合わせ履歴を別の分析に再利用する場合は二次データとして扱い、目的や項目が合うかを確認します。

### 二次データと組み合わせたいとき

実務では、一次データだけで判断するとは限りません。

たとえば、

- 二次データで市場全体を見る
- 一次データで自社顧客の実態を見る

というように組み合わせると、外部環境と自社の状況を両方確認できます。

### 実務例：Webサイトの離脱理由を調べる5ステップ

例として、ECサイトの購入手続きで利用者の離脱が増えたと仮定します。

1. **調査目的を決める**：購入完了率が低下した理由を調べ、改善策を考える。
2. **既存データを確認する（二次データ）**：日常の売上・アクセス管理用の記録から、離脱が多い画面と時期を把握する。
3. **不足した情報を集める（一次データ）**：今回の目的で、入力にかかった時間やエラーが出た箇所を記録し、必要に応じて利用者に理由を聞く。
4. **品質を確認する**：記録漏れや重複、計測条件、端末別の偏りを確認する。取得項目を必要な範囲に絞り、個人情報の取扱いにも注意する。
5. **分析して判断する**：離脱が多い入力項目について仮説を立て、A/Bテストなどで改善案の効果を検証する。

この例では、過去のアクセス記録と新たな操作ログはどちらも自社データですが、今回の調査に対する役割が異なります。まず既存データを活用し、足りない情報だけを追加収集することで、無駄な調査を減らせます。

一次データと二次データを具体例で見分けたい場合は、[一次データと二次データの違い｜政府統計・アンケートはどっち？](/ds/primary-secondary-data/)で比較しています。

---

## よくある誤解・混同

### 一次データは常に二次データより優れている

これは誤りです。

一次データは目的に合わせやすい一方で、時間と費用がかかります。  
また、調査設計が悪いと、偏ったデータになることもあります。

二次データは、目的に完全には合わない場合がありますが、短時間で市場全体や過去傾向を把握しやすい利点があります。

試験では、**どちらが常に上かではなく、目的に合っているか**で判断します。

### Webから取得したデータは一次データである

Webから取得したという理由だけでは一次データとはいえません。判断には、誰が何の目的で元データを収集したかを見る必要があります。

政府統計、スクレイピング、自社ログなどの迷いやすい例は、[一次データと二次データの違い](/ds/primary-secondary-data/)で詳しく整理しています。

### 自社のデータはすべて一次データである

自社のデータであっても、別の業務目的で集めた既存ログを今回の分析に使う場合は二次データになり得ます。自社にあるかどうかだけで判断せず、最初の収集目的を確かめます。

### 一次データは生データなので、そのまま使える

一次データは直接集めたデータですが、そのまま分析に使えるとは限りません。

欠損値、入力ミス、重複、測定誤差、回答の偏りなどを確認する必要があります。

DS検定では、一次データであっても、**前処理や品質確認は必要**と考えます。

### 一次情報と一次データは完全に別物

文脈によって使い分けられますが、DS検定では大きく次のように整理すると分かりやすいです。

<table class="study-comparison study-comparison--stack" role="table" aria-label="一次情報・一次データなどの用語">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="ds-primary-data-terms-c0">用語</th><th role="columnheader" scope="col" id="ds-primary-data-terms-c1">ニュアンス</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-data-terms-r0" headers="ds-primary-data-terms-c0">一次情報</th>
      <td role="cell" headers="ds-primary-data-terms-r0 ds-primary-data-terms-c1"><span class="study-comparison__label" aria-hidden="true">ニュアンス</span>現場や当事者から直接得た情報全般</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-data-terms-r1" headers="ds-primary-data-terms-c0">一次データ</th>
      <td role="cell" headers="ds-primary-data-terms-r1 ds-primary-data-terms-c1"><span class="study-comparison__label" aria-hidden="true">ニュアンス</span>今回の分析目的で直接収集したデータ</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-data-terms-r2" headers="ds-primary-data-terms-c0">二次情報</th>
      <td role="cell" headers="ds-primary-data-terms-r2 ds-primary-data-terms-c1"><span class="study-comparison__label" aria-hidden="true">ニュアンス</span>他者が整理・解釈した情報</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-primary-data-terms-r3" headers="ds-primary-data-terms-c0">二次データ</th>
      <td role="cell" headers="ds-primary-data-terms-r3 ds-primary-data-terms-c1"><span class="study-comparison__label" aria-hidden="true">ニュアンス</span>別の目的で収集済みのデータを再利用（自社・他者を問わない）</td>
    </tr>
  </tbody>
</table>

一次情報はやや広い言い方で、一次データは分析対象としてのデータに寄った言い方です。  
試験では、データの区別について、**今回の目的のために直接収集したか、別の目的で収集済みのデータを再利用するか**を確認します。

### DS検定のひっかけポイント

DS検定では、次のような選択肢に注意します。

- 「データ量を最大化することが一次データ収集の主目的」→ 誤り
- 「一次データは収集コストが低い」→ 誤りになりやすい
- 「他者が公開した統計データを使う」→ 二次データ
- 「自社の課題に合わせてアンケートを実施する」→ 一次データ
- 「Webから取得したので一次データ」→ 最初の収集主体と目的を確認する
- 「自社の過去ログなら必ず一次データ」→ 再利用の目的も確認する

迷ったら、**誰が、何の目的で、最初に集めたデータか**を確認します。

---

## 確認問題（DS検定対策）

一次データの説明として、最も適切なものはどれか。

- ア. 他者が公開した統計データを、自社でダウンロードしたデータ
- イ. 調査目的に合わせて、自社が直接実施したアンケートの回答データ
- ウ. 新聞記事や市場レポートをまとめ直したデータ
- エ. Webから取得したデータであれば、発生源に関係なく一次データである

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

### 解説

- ア：他者が公開した既存データなので、二次データです。
- イ：自社が目的に合わせて直接収集したデータなので、一次データです。
- ウ：他者の情報を整理したものなので、二次情報・二次データに近いです。
- エ：取得方法だけでは決まりません。Webから取得しても、別の目的で収集済みのデータを再利用するなら二次データです。

判断ポイントは、**今回の目的に合わせて自分たちが直接収集したデータかどうか**です。

</details>

## まとめ（試験直前用）

- 一次データ＝今回の目的に合わせて直接収集（アンケート、実験、計測ログなど）
- 二次データ＝別の目的で収集済みのデータを再利用（自社データも含む）
- 判断基準は取得方法ではなく、収集主体・収集目的・今回の利用目的
- 一次データは目的に合うよう設計できるが、時間・コスト・品質管理に注意
- DS検定では「量」よりも「目的との関連性」と「意思決定への有用性」で判断する

## 公式情報・参考リンク

- [総務省統計局掲載の教材：第2章 機械学習を用いたデータサイエンスのプロセス（PDF、p.25）](https://www.stat.go.jp/teacher/dl/pdf/c4learn/materials/fourth/dai2.pdf#page=2)
  - データ収集の目的に基づく一次・二次データの分類、収集負担と分析前のデータ整備を確認できます。

{% include ds_article_footer.html %}
