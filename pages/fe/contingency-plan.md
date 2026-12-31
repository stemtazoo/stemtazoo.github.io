---
layout: page
title: コンティンジェンシープラン（コンティンジェンシー計画）とは？発動条件と具体例【基本情報技術者試験】
description: コンティンジェンシープラン（コンティンジェンシー計画）は、決めた条件が起きたときだけ発動する緊急時の代替手順です。BCPとの違い、サーバ障害の具体例、回避・軽減やコンティンジェンシー予備との切り分けを、基本情報技術者試験の判断基準として整理します。
permalink: /fe/contingency-plan/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/contingency-plan.png
  width: 1200
  height: 630
  alt: "コンティンジェンシー計画は発動条件と実行する対応策を事前にセットで決める。サーバ停止が10分を超えたら予備サーバへ切り替える例。"
tags: [fe, fe-management, project-management, risk-management]
fe_section: マネジメント系
fe_subsection: プロジェクトマネジメント
fe_order: 80
date: 2026-08-27
last_modified_at: 2026-12-31
---

## まず結論

コンティンジェンシープラン（コンティンジェンシー計画）とは、

> **あらかじめ決めた条件が起きたときだけ発動する、緊急時の対応計画**

です。略して「コンチプラン」と呼ばれることもあります。

IPAの基本情報技術者試験シラバス（Ver.1.9.2）では、情報セキュリティ継続の用語例として「緊急時対応計画（コンティンジェンシー計画）」が挙げられています。

基本情報技術者試験では、次の表現が判断材料になります。

- あらかじめ定義されている
- ある条件のときだけ実行する
- リスクが現実化したときの対応策
- 発動条件と行動がセットになっている

覚える一文はこれです。

> **「もし○○が起きたら、△△する」と事前に決めるのがコンティンジェンシー計画。**

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/contingency-plan.png" width="1200" height="630" loading="lazy" decoding="async" alt="コンティンジェンシー計画は発動条件と実行する対応策を事前にセットで決める。サーバ停止が10分を超えたら予備サーバへ切り替える例。" style="display:block;width:100%;max-width:100%;height:auto;">
  <figcaption style="font-size:0.88em;line-height:1.5;margin-top:8px;color:#596579;">試験では「条件が成立したときだけ実行する」という表現が判断の手掛かりになります。</figcaption>
</figure>

## 直感的な説明

コンティンジェンシー計画は、通常時の作業手順ではありません。

たとえば、次のような計画です。

```text
サーバ障害が10分以上続いたら
→ 予備サーバへ切り替える

主要な担当者が作業できなくなったら
→ 代替担当者が引き継ぐ

外部委託先の納品が3日以上遅れたら
→ 代替業者へ切り替える
```

重要なのは、単に「問題が起きたら対応する」と決めることではありません。

```text
発動条件
+
実行する対応策
```

を事前にセットで決めておくことです。

## 定義・仕組み

プロジェクトには、計画どおりに進まなくなる原因があります。

- システム障害
- 納期遅延
- 要員不足
- コスト超過
- 外部業者のトラブル
- 災害や停電

これらのリスクが現実化したとき、対応をその場で考えていると判断が遅れます。

そこで、事前に次の内容を決めておきます。

| 決める内容 | 例 |
|---|---|
| 発動条件 | サーバ停止が10分を超えたとき |
| 実行する対応 | 予備環境へ切り替える |
| 判断する人 | プロジェクトマネージャ |
| 実行する人 | インフラ担当者 |
| 必要な資源 | 予備サーバ、追加予算 |
| 終了条件 | 本番環境が安定したとき |

このように、コンティンジェンシー計画は、既知のリスクに対する具体的な予備対応です。

### トリガー条件

コンティンジェンシー計画を発動するきっかけを、トリガー条件と考えると分かりやすくなります。

```text
コスト超過が予算の10％を超える
→ 追加作業を停止する
```

```text
納期遅延が5営業日を超える
→ 応援要員を追加する
```

発動条件が曖昧だと、判断が遅れたり、必要のない対応を実行したりします。

## 科目Aでどう出る？

試験では、複数のマネジメント計画が並べられます。

| 選択肢の表現 | 対応する計画 |
|---|---|
| 条件が成立したときだけ実行する対応策 | コンティンジェンシー計画 |
| 活動ごとに必要な人員や設備 | 資源の見積り・資源マネジメント |
| 品質要求、規格、検査方法 | 品質マネジメント計画 |
| 誰に何をいつ伝えるか | コミュニケーション・マネジメント計画 |

判断するときは、次の順番で確認します。

```text
「条件が成立したら実行」
↓
通常時ではなく緊急時の対応
↓
コンティンジェンシー計画
```

### 回避・軽減との違い

ここは特に混同しやすい部分です。

| 対応 | 目的 | 例 |
|---|---|---|
| 回避 | リスクの原因をなくす | 危険な技術を採用しない |
| 軽減 | 発生確率や影響を小さくする | テスト回数を増やす |
| コンティンジェンシー計画 | 起きたときの行動を決める | 障害時に予備環境へ切り替える |

覚え方は次です。

```text
起きないようにする
→ 回避

起きにくくする・被害を小さくする
→ 軽減

起きたらどうするか決める
→ コンティンジェンシー計画
```

### コンティンジェンシー予備との違い

コンティンジェンシーという言葉は、予算や時間にも使われます。

| 用語 | 意味 |
|---|---|
| コンティンジェンシー計画 | 条件発生時に何をするか |
| コンティンジェンシー予備 | その対応に使う追加の時間や予算 |

つまり、

```text
計画
→ 行動を決める

予備
→ 行動に必要な時間・お金を確保する
```

という違いです。

さらに、予備には**マネジメント予備**もあります。プロジェクトマネジメントの考え方では、コンティンジェンシー予備は、特定済みのリスク（起きるかどうかは分からないが、想定できているもの）に対応するために確保する時間や予算です。一方、マネジメント予備は、特定できていない未知の事態に備えて、経営層などが管理する予備です。

| 用語 | 備える対象 | 管理のイメージ |
|---|---|---|
| コンティンジェンシー予備 | 特定済みのリスク | 計画に組み込んで確保する |
| マネジメント予備 | 特定できていない未知の事態 | 経営層などが別枠で管理する |

「想定済みのリスク用か、未知の事態用か」が切り分けのポイントです。

### BCP（事業継続計画）との違い

コンティンジェンシープランと混同されやすいのが、BCP（事業継続計画）です。

BCPは、災害や事故などの緊急事態でも、中核となる事業を継続するか、早期に復旧させるための方針・体制・手順を取り決めた計画です。対象は事業全体で、「どの業務を優先して、いつまでに戻すか」を決めます。

一方、コンティンジェンシープランは、特定のリスクについて「この条件が起きたら、この代替手順を実行する」と決める計画です。BCPの中で、初動や代替手段として組み込まれる関係にあります。

<table class="study-comparison study-comparison--pair" id="fe-contingency-bcp-pair" role="table" aria-label="コンティンジェンシープランとBCPの違い">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader">観点</th><th scope="col" role="columnheader" id="fe-contingency-bcp-pair-col-1">コンティンジェンシープラン</th><th scope="col" role="columnheader" id="fe-contingency-bcp-pair-col-2">BCP（事業継続計画）</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-contingency-bcp-pair-row-1">対象</th>
      <td role="cell" headers="fe-contingency-bcp-pair-row-1 fe-contingency-bcp-pair-col-1"><span class="study-comparison__label" aria-hidden="true">コンティンジェンシープラン</span>特定のリスクや事態</td>
      <td role="cell" headers="fe-contingency-bcp-pair-row-1 fe-contingency-bcp-pair-col-2"><span class="study-comparison__label" aria-hidden="true">BCP（事業継続計画）</span>中核事業全体の継続・早期復旧</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-contingency-bcp-pair-row-2">決めること</th>
      <td role="cell" headers="fe-contingency-bcp-pair-row-2 fe-contingency-bcp-pair-col-1"><span class="study-comparison__label" aria-hidden="true">コンティンジェンシープラン</span>発動条件と、条件成立時に実行する代替手順</td>
      <td role="cell" headers="fe-contingency-bcp-pair-row-2 fe-contingency-bcp-pair-col-2"><span class="study-comparison__label" aria-hidden="true">BCP（事業継続計画）</span>優先する業務、目標復旧時間、体制や代替策の方針</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-contingency-bcp-pair-row-3">関係</th>
      <td role="cell" headers="fe-contingency-bcp-pair-row-3 fe-contingency-bcp-pair-col-1"><span class="study-comparison__label" aria-hidden="true">コンティンジェンシープラン</span>BCPの初動・代替手段として組み込まれる</td>
      <td role="cell" headers="fe-contingency-bcp-pair-row-3 fe-contingency-bcp-pair-col-2"><span class="study-comparison__label" aria-hidden="true">BCP（事業継続計画）</span>事業継続全体を扱う包括的な計画</td>
    </tr>
  </tbody>
</table>

試験では、「事業全体をどう継続・復旧するか」ならBCP、「決めた条件が起きたら代替手順を実行する」ならコンティンジェンシープラン、と切り分けます。

## どんな場面で使う？

コンティンジェンシー計画は、影響が大きく、事前に対応を決めておく必要があるリスクに使います。

### システム障害

```text
本番サーバが停止
→ 予備サーバへ切り替える
```

### 要員不足

```text
主要担当者が長期間不在
→ 代替担当者へ引き継ぐ
```

### 納期遅延

```text
外部委託先の納品が遅延
→ 代替業者へ切り替える
```

### コスト超過

```text
予算超過が一定割合を超える
→ 作業範囲を見直す
```

### 災害や停電

```text
拠点が利用できない
→ 別拠点またはクラウド環境へ切り替える
```

すべてのリスクに詳細な計画を作るのではなく、影響が大きいものを優先します。

### 具体例：サーバ障害時の切り替え（架空の例）

コンティンジェンシープランは、次のように1枚にまとめると判断しやすくなります。以下は架空の例です。

<table class="study-comparison study-comparison--stack" id="fe-contingency-example" role="table" aria-label="コンティンジェンシープランの具体例">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader">項目</th><th scope="col" role="columnheader" id="fe-contingency-example-col-1">内容</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-contingency-example-row-1">想定するリスク</th>
      <td role="cell" headers="fe-contingency-example-row-1 fe-contingency-example-col-1">本番サーバの停止で、受注処理が止まる</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-contingency-example-row-2">発動条件</th>
      <td role="cell" headers="fe-contingency-example-row-2 fe-contingency-example-col-1">本番サーバの停止が10分を超え、復旧見込みが立たない</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-contingency-example-row-3">判断する人</th>
      <td role="cell" headers="fe-contingency-example-row-3 fe-contingency-example-col-1">運用責任者（不在時は当番リーダー）</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-contingency-example-row-4">初動アクション</th>
      <td role="cell" headers="fe-contingency-example-row-4 fe-contingency-example-col-1">予備サーバへ切り替え、関係部署へ切り替え完了を連絡する</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-contingency-example-row-5">連絡先</th>
      <td role="cell" headers="fe-contingency-example-row-5 fe-contingency-example-col-1">運用チーム、業務部門の責任者、外部委託先の窓口</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-contingency-example-row-6">復帰条件</th>
      <td role="cell" headers="fe-contingency-example-row-6 fe-contingency-example-col-1">本番サーバが安定稼働し、データの整合性確認が終わったとき</td>
    </tr>
  </tbody>
</table>

ポイントは、発動条件・判断する人・初動・復帰条件がそろっていることです。どれかが欠けると、緊急時に「誰が決めるのか」「いつ戻すのか」で迷います。

### 策定手順

1. 影響の大きいリスクを洗い出し、優先順位を付ける
2. リスクごとに、発動条件（トリガー）を数値などで明確にする
3. 条件が成立したときの代替手順、判断する人、実行する人を決める
4. 連絡先と復帰条件を決め、関係者へ周知する
5. 訓練や見直しで、条件や手順が現状に合っているか確認する

## よくある誤解・混同

### 問題が起きてから作る計画

違います。

コンティンジェンシー計画は、問題が起きる前に準備します。

### 通常作業の手順書

違います。

通常時ではなく、特定の条件が成立したときだけ使います。

### 発動条件は必要ない

誤りです。

発動条件がなければ、いつ計画を使うか判断できません。

### リスク回避と同じ

違います。

回避はリスクを起こさないための対応です。コンティンジェンシー計画は、リスクが起きた後の対応を事前に決めます。

### コンティンジェンシー予備と同じ

違います。

計画は行動、予備は時間や予算です。

### BCPと同じ

違います。

BCPは事業全体の継続・早期復旧を扱う包括的な計画です。コンティンジェンシープランは、特定のリスクについて発動条件と代替手順を決める計画で、BCPの初動や代替手段として組み込まれます。

## 確認問題（FE試験対策）

**問1**　コンティンジェンシープランの説明として、最も適切なものはどれか。

- ア. リスクの原因となる活動そのものをやめて、リスクが発生しないようにする計画
- イ. あらかじめ決めた条件が成立したときに実行する、緊急時の代替手順を定めた計画
- ウ. 特定できていない未知の事態に備えて、経営層が管理する予備予算
- エ. 通常時の作業手順を標準化し、誰でも同じ品質で作業できるようにする計画

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

### 解説

- ア：不適切。リスクの原因をなくすのは「回避」です。
- イ：適切。発動条件と代替手順を事前にセットで決め、条件成立時だけ実行するのがコンティンジェンシープランです。
- ウ：不適切。未知の事態に備える予備はマネジメント予備です。計画そのものではありません。
- エ：不適切。通常時の手順書ではなく、特定の条件が成立したときだけ使う緊急時の計画です。

👉 判断ポイント
「条件が成立したら実行」という表現が、コンティンジェンシープランの手掛かりです。

</details>

**問2**　BCP（事業継続計画）とコンティンジェンシープランの関係として、最も適切なものはどれか。

- ア. BCPは特定のリスクの代替手順であり、コンティンジェンシープランは事業全体の継続方針である。
- イ. 両者は同じ意味であり、使い分ける必要はない。
- ウ. BCPは中核事業の継続・早期復旧を扱う包括的な計画であり、コンティンジェンシープランはその初動や代替手段として組み込まれる。
- エ. コンティンジェンシープランは問題が起きてから作る計画であり、BCPは事前に作る計画である。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：ウ**

### 解説

- ア：不適切。対象の大きさが逆です。事業全体を扱うのがBCP、特定のリスクの代替手順がコンティンジェンシープランです。
- イ：不適切。対象と決める内容が異なるため、使い分けます。
- ウ：適切。BCPの中で、発動条件付きの初動・代替手順としてコンティンジェンシープランが位置付けられます。
- エ：不適切。コンティンジェンシープランも、問題が起きる前に準備する計画です。

👉 判断ポイント
「事業全体の継続・復旧」ならBCP、「決めた条件で代替手順を実行」ならコンティンジェンシープランです。

</details>

## まとめ（試験直前用）

- コンティンジェンシー計画は緊急時の対応計画
- 既知のリスクに対して事前に作る
- 発動条件と対応策をセットで決める
- 回避は起きないようにする対応
- 軽減は発生確率や影響を小さくする対応
- コンティンジェンシー予備は特定済みリスク用の追加の時間や予算、マネジメント予備は未知の事態用
- BCPは事業全体の継続・早期復旧、コンティンジェンシープランはその初動・代替手順
- 「ある条件のときだけ実行」が判断ワード

最後に、試験中の切り分けを一文で確認します。

> **条件付きで発動する予備対応が、コンティンジェンシー計画。**

## 参考資料

- [IPA：基本情報技術者試験（レベル2）シラバス Ver.1.9.2](https://www.ipa.go.jp/shiken/syllabus/dbu78f0000005ve1-att/syllabus_fe_ver1_9_2.pdf)
  - 情報セキュリティ継続の用語例として「緊急時対応計画（コンティンジェンシー計画）」が挙げられています。Ver.1.9.2はバージョン体系の変更による表記で、用語の見直しなどの変更はないとIPAが注記しています（2026年12月22日掲載）。
- [中小企業庁：中小企業BCP策定運用指針 1.1 BCP（事業継続計画）とは](https://www.chusho.meti.go.jp/bcp/contents/level_c/bcpgl_01_1.html)
  - BCPを、中核事業の継続あるいは早期復旧を可能とするために取り決めておく計画と説明しています。
- [内閣府防災担当：事業継続ガイドライン（令和5年3月）](https://www.bousai.go.jp/kyoiku/kigyou/pdf/guideline202303.pdf)
  - BCPを、重要な事業を中断させない、または短期間で復旧させるための方針・体制・手順等を示した計画と定義しています。
- [PMI：A model to develop and use risk contingency reserve](https://www.pmi.org/learning/library/model-risk-contingency-reserve-9310)
  - コンティンジェンシー予備は特定済みリスク（known unknowns）、マネジメント予備は未知の事態（unknown unknowns）に対応するという区別の根拠です。
- [IPA：NIST SP 800-34 ITシステムにおける緊急時対応計画ガイド（日本語訳）](https://www.ipa.go.jp/security/reports/oversea/nist/ug65p90000019cp4-att/000025327.pdf)
- [NIST：SP 800-34 Rev.1 Contingency Planning Guide for Federal Information Systems](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)

{% include fe_article_footer.html %}
