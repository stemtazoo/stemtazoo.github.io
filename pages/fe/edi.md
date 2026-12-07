---
layout: page
title: EDIとは？企業間で取引データを電子的に交換する仕組み【基本情報技術者試験】
description: EDIを「異なる企業間で取引データを電子的に交換する仕組み」として整理し、情報伝達規約、情報表現規約、業務運用規約、取引基本規約の違いをFE試験向けに解説します。
permalink: /fe/edi/
tags: [fe, fe-strategy, business]
fe_section: ストラテジ系
fe_subsection: 経営戦略・業務システム
fe_order: 40
date: 2026-06-27
last_modified_at: 2026-12-07
---

## まず結論

EDIとは、**企業間で受発注や請求などの取引データを、電子的に交換する仕組み**です。

EDIは、Electronic Data Interchange の略です。

基本情報技術者試験では、EDIそのものだけでなく、EDIを実施するための規約も出題されやすいです。

| 規約 | 何を決める？ | 判断の合図 |
|---|---|---|
| 情報伝達規約 | 通信回線や伝送制御手順 | ネットワーク、伝送手順 |
| 情報表現規約 | メッセージやデータの形式 | メッセージの形式、データ項目 |
| 業務運用規約 | 運用時間や訂正方法 | 運用時間、エラー処理 |
| 取引基本規約 | 取引の法的・契約上の事項 | 契約内容、支払条件、検収 |

FE試験では、**メッセージの形式**を規定するものは、**情報表現規約**と判断します。

## 直感的な説明

EDIは、**企業同士で使う共通の注文書フォーマット**のようなものです。

例えば、A社がB社に商品を注文するとします。

電話やFAXで注文する場合、人が内容を読んで入力し直す必要があります。

EDIを使うと、注文データを決められた形式で電子的に送れます。

```text
A社のシステム
↓ 注文データ
B社のシステム
```

このとき、A社とB社でデータの形式がバラバラだと、B社のシステムが注文内容を正しく読めません。

そこで、メッセージの形式やデータ項目などをあらかじめ決めておきます。

つまり、EDIは**企業間で取引データを機械的にやり取りするための取り決め**と考えると分かりやすいです。

## 定義・仕組み

EDIは、企業間で注文、出荷、請求、支払などの取引情報を、標準化された形式で電子的に交換する仕組みです。

異なる企業のシステム同士が正しく理解できるように、通信方法、データ形式、運用方法、取引条件などを決める必要があります。

FE試験では、次の4つの規約を押さえることが大切です。

| 階層 | 規約 | 内容 |
|---|---|---|
| レベル1 | 情報伝達規約 | ネットワーク回線、通信手順、伝送制御手順など |
| レベル2 | 情報表現規約 | メッセージ形式、データ項目、文字コードなど |
| レベル3 | 業務運用規約 | 運用時間、エラー処理、訂正方法など |
| レベル4 | 取引基本規約 | 契約内容、検収、支払条件、法的有効性など |

### 1つの受発注で4つの規約をイメージする

架空のA社（発注側）がB社（受注側）へ部品を注文する例です。4つの規約は処理の実行順序ではなく、取り決めの対象を分類したものです。

<figure style="margin:1rem 0 1.5rem">
  <div style="display:flex;align-items:center;justify-content:center;gap:.4rem;flex-wrap:wrap;text-align:center">
    <strong style="border:1px solid #66849a;border-radius:8px;padding:.6rem">A社<br>発注側</strong>
    <span>注文データ →</span>
    <strong style="border:1px solid #66849a;border-radius:8px;padding:.6rem">B社<br>受注側</strong>
  </div>
  <div style="display:grid;gap:.5rem;margin-top:.75rem">
    <div style="border:1px solid #66849a;border-left:5px solid #8055b0;border-radius:8px;padding:.65rem"><strong>レベル4：取引基本規約（契約）</strong><br>代金は翌月末に支払う。</div>
    <div style="border:1px solid #66849a;border-left:5px solid #b06b18;border-radius:8px;padding:.65rem"><strong>レベル3：業務運用規約（運用）</strong><br>毎日17時に注文を処理する。</div>
    <div style="border:1px solid #66849a;border-left:5px solid #278257;border-radius:8px;padding:.65rem"><strong>レベル2：情報表現規約（形式）</strong><br>商品コード・数量・納期の形式を決める。</div>
    <div style="border:1px solid #66849a;border-left:5px solid #2868af;border-radius:8px;padding:.65rem"><strong>レベル1：情報伝達規約（通信）</strong><br>TCP/IPを利用するなど、送信方法を決める。</div>
  </div>
  <figcaption>同じ注文でも、通信・形式・運用・契約では取り決める対象が異なります。</figcaption>
</figure>

情報表現規約は、注文番号、商品コード、数量、納期などを、どの順番・形式で表すかを決めるイメージです。

このテーマは、基本情報技術者試験の「ストラテジ系」や「業務システム」と関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、EDIの規約名と内容を対応させる問題として出題されます。

判断するときは、**何を決めている規約か**を見ます。

| 問題文の表現 | 選ぶ規約 |
|---|---|
| 伝送制御手順を決める | 情報伝達規約 |
| 通信回線やネットワークを決める | 情報伝達規約 |
| メッセージの形式を決める | 情報表現規約 |
| データ項目やデータ構造を決める | 情報表現規約 |
| システムの運用時間を決める | 業務運用規約 |
| エラー時の処理や訂正方法を決める | 業務運用規約 |
| 企業間の取引契約内容を決める | 取引基本規約 |
| 検収時期や支払条件を決める | 取引基本規約 |

```text
送る手順
→ 情報伝達規約

データの形
→ 情報表現規約

業務の運用
→ 業務運用規約

契約や取引条件
→ 取引基本規約
```

特に、**伝送制御手順**と**メッセージ形式**を逆にしないことが重要です。

過去の試験ではTCP/IPやJCA手順などの通信方法も例に挙げられています。どちらも情報伝達規約の判断材料です。JCA手順は歴史的な通信手順の例であり、現在の導入を推奨するものではありません。

### 触って覚える：EDIの4つの規約を分類する

**見るポイント：** 取り決めの内容を読んで、該当する規約名のボタンを押してください。回答後に、正誤と判断の理由を表示します。正解数は最初の回答が正しかった問題の数です。

<link rel="stylesheet" href="{{ '/assets/css/fe-visualizer.css' | relative_url }}">

<section class="fe-learning-demo" data-fe-edi-demo hidden aria-label="EDIの規約分類クイズ">
  <p data-edi-progress>1 / 6問</p>
  <p><strong data-edi-question>TCP/IPを使って注文データを送信する。</strong></p>
  <div class="fe-learning-demo__controls" data-edi-options style="display:grid;grid-template-columns:1fr">
    <button class="fe-learning-demo__button" style="min-height:44px" type="button" data-edi-choice="0" aria-pressed="false">情報伝達規約</button>
    <button class="fe-learning-demo__button" style="min-height:44px" type="button" data-edi-choice="1" aria-pressed="false">情報表現規約</button>
    <button class="fe-learning-demo__button" style="min-height:44px" type="button" data-edi-choice="2" aria-pressed="false">業務運用規約</button>
    <button class="fe-learning-demo__button" style="min-height:44px" type="button" data-edi-choice="3" aria-pressed="false">取引基本規約</button>
  </div>
  <p class="fe-learning-demo__result" role="status" aria-live="polite" data-edi-feedback>規約を1つ選んでください。</p>
  <div class="fe-learning-demo__controls">
    <button class="fe-learning-demo__button" type="button" data-edi-next disabled style="min-height:44px">次の問題</button>
    <button class="fe-learning-demo__button" type="button" data-edi-reset style="min-height:44px">最初から</button>
  </div>
</section>

<noscript><p>JavaScriptが無効な場合は、次の確認問題で練習できます。</p></noscript>

<details markdown="1">
<summary>操作せずに練習する：規約の分類問題</summary>

注文データの文字コードをUTF-8と決める場合、どの規約に該当するでしょうか？

- 情報伝達規約
- 情報表現規約
- 業務運用規約
- 取引基本規約

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：情報表現規約**

文字コードはデータをどう表すかの取り決めです。通信方法、運用方法、契約条件とは区別します。

</details>

</details>

<script src="{{ '/assets/js/fe-edi-demo.js' | relative_url }}" defer></script>

## どんな場面で使う？

EDIは、企業間で定型的な取引データを繰り返し交換する場面で使われます。

例えば、次のような流れです。

```text
小売業者が卸売業者へ発注データを送る
↓
卸売業者が自社システムへ取り込む
↓
出荷データや請求データを返す
```

メールで注文書を送るだけでは、必ずしもEDIとはいえません。

EDIでは、企業間のシステム同士が、あらかじめ決めた形式と運用ルールに従って取引データを交換します。

## SG試験との違い

| 試験 | 見られやすいポイント |
|---|---|
| FE | EDIの意味、4つの規約、用語の切り分け |
| SG | 取引先とのデータ交換、アクセス管理、運用ルール、契約管理 |
| 共通 | 企業間で取引データを電子的に交換する仕組み |

FEでは、規約名と内容の対応を問われやすいです。

SGでは、データの機密性、取引先との責任分担、障害時の対応、契約内容など、運用面の視点が重要になります。

## よくある誤解・混同

| 規約 | 意味 | 判断の合図 |
|---|---|---|
| 情報伝達規約 | データをどう送るか | 通信回線、伝送制御手順、ネットワーク |
| 情報表現規約 | データをどう表すか | メッセージ形式、データ項目、文字コード |
| 業務運用規約 | 業務としてどう運用するか | 運用時間、エラー処理、訂正方法 |
| 取引基本規約 | 取引として何を約束するか | 契約内容、検収、支払条件 |

特に、情報伝達規約と情報表現規約は混同しやすいです。

- 情報伝達規約：どう送るか
- 情報表現規約：どう表すか

また、業務運用規約と取引基本規約も近く見えます。

- 業務運用規約：システムや業務をどう運用するか
- 取引基本規約：取引条件や契約内容をどう決めるか

試験では、**通信・形式・運用・契約**のどれかを先に見ると判断しやすくなります。

## さらに注意したいひっかけ

| ひっかけ表現 | なぜ注意する？ |
|---|---|
| メッセージ形式を情報伝達規約とする | メッセージ形式は情報表現規約 |
| 伝送制御手順を情報表現規約とする | 伝送制御手順は情報伝達規約 |
| 運用時間を取引基本規約とする | 運用時間は業務運用規約 |
| 契約内容を業務運用規約とする | 契約内容は取引基本規約 |
| EDIを単なるメール送信と考える | EDIは標準化された取引データ交換の仕組み |

## まとめ（試験直前用）

- EDIは、企業間で取引データを電子的に交換する仕組み
- 情報伝達規約は、通信回線や伝送制御手順を決める
- 情報表現規約は、メッセージ形式やデータ項目を決める
- 業務運用規約は、運用時間やエラー処理を決める
- 取引基本規約は、契約内容や支払条件を決める
- 試験では「通信・形式・運用・契約」のどれかを先に見る

{% include fe_article_footer.html %}