---
layout: page
title: "JVNとは？JVN iPedia・IPAとの違いを整理【SG試験】"
description: "JVNは、国内で利用されるソフトウェアなどの脆弱性情報と対策・回避策を確認するためのポータルです。JVN iPediaとの違い、IPA・JPCERT/CCとの役割分担、CVE・CVSSとの切り分けをSG試験向けに整理します。"
permalink: /sg/jvn/
prev: /sg/vulnerability-information-jvn-cve-cvss/
next: /sg/cvss/
tags: [sg, sg-security-management, incident_management, it_security_operations]
last_modified_at: 2026-12-22
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/jvn.png
  width: 1734
  height: 907
  alt: "JVNは脆弱性の対策情報を読むポータル、JVN iPediaは蓄積された脆弱性情報を検索するデータベース。"
---

## まず結論

**JVN（Japan Vulnerability Notes）とは、ソフトウェアなどの脆弱性情報と、その対策・回避策を確認するためのポータルサイトです。**

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/jvn.png" width="1734" height="907" alt="JVNは脆弱性の対策情報を読むポータル、JVN iPediaは蓄積された脆弱性情報を検索するデータベース。" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

SG試験では、次の役割を切り分けます。

<table class="study-comparison study-comparison--stack" id="jvn-terms" role="table" aria-label="JVNに関連する用語と判断キーワード">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="jvn-terms-col-1">用語</th><th scope="col" role="columnheader" id="jvn-terms-col-2">役割</th><th scope="col" role="columnheader" id="jvn-terms-col-3">判断キーワード</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-terms-row-1" headers="jvn-terms-col-1">JVN</th>
      <td role="cell" headers="jvn-terms-row-1 jvn-terms-col-2"><span class="study-comparison__label" aria-hidden="true">役割</span>脆弱性情報や対策情報を公開するポータル</td>
      <td role="cell" headers="jvn-terms-row-1 jvn-terms-col-3"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>最新情報、影響、対策、回避策</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-terms-row-2" headers="jvn-terms-col-1">JVN iPedia</th>
      <td role="cell" headers="jvn-terms-row-2 jvn-terms-col-2"><span class="study-comparison__label" aria-hidden="true">役割</span>公開済みの脆弱性情報を蓄積・検索するデータベース</td>
      <td role="cell" headers="jvn-terms-row-2 jvn-terms-col-3"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>検索、蓄積、過去情報</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-terms-row-3" headers="jvn-terms-col-1">CVSS</th>
      <td role="cell" headers="jvn-terms-row-3 jvn-terms-col-2"><span class="study-comparison__label" aria-hidden="true">役割</span>脆弱性の深刻度を数値で表す評価指標</td>
      <td role="cell" headers="jvn-terms-row-3 jvn-terms-col-3"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>スコア、深刻度</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-terms-row-4" headers="jvn-terms-col-1">IPA・JPCERT/CC</th>
      <td role="cell" headers="jvn-terms-row-4 jvn-terms-col-2"><span class="study-comparison__label" aria-hidden="true">役割</span>JVNを共同運営する組織</td>
      <td role="cell" headers="jvn-terms-row-4 jvn-terms-col-3"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>組織、運営主体</td>
    </tr>
  </tbody>
</table>

迷ったら、**「情報を見る場所」「蓄積情報を検索する場所」「深刻度を評価する尺度」「運営する組織」**のどれかを確認します。

---

## 直感的な説明

JVNは、脆弱性に関する「お知らせページ」のようなものです。

製品に脆弱性が見つかったとき、利用者は次の情報を知る必要があります。

- どの製品やバージョンが影響を受けるか
- どのような被害が起こり得るか
- パッチやアップデートはあるか
- すぐ修正できない場合の回避策はあるか

こうした情報をまとめて確認する場所がJVNです。

一方、過去に公開された多数の脆弱性を条件指定して調べたいときは、JVN iPediaを使います。

- JVN：公開された脆弱性情報を読む
- JVN iPedia：蓄積された脆弱性情報を検索する

**「読むポータル」と「調べるデータベース」**と考えると切り分けやすくなります。

---

## 定義・仕組み

JVNは、IPA（情報処理推進機構）とJPCERT/CCが共同で運営する脆弱性対策情報のポータルです。

JVNで確認できる主な内容は次のとおりです。

<table class="study-comparison study-comparison--stack" id="jvn-information" role="table" aria-label="JVNで確認できる内容">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="jvn-information-col-1">内容</th><th scope="col" role="columnheader" id="jvn-information-col-2">確認できること</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-information-row-1" headers="jvn-information-col-1">脆弱性の概要</th>
      <td role="cell" headers="jvn-information-row-1 jvn-information-col-2"><span class="study-comparison__label" aria-hidden="true">確認できること</span>どのような問題があるか</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-information-row-2" headers="jvn-information-col-1">影響を受ける製品</th>
      <td role="cell" headers="jvn-information-row-2 jvn-information-col-2"><span class="study-comparison__label" aria-hidden="true">確認できること</span>対象製品やバージョン</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-information-row-3" headers="jvn-information-col-1">想定される影響</th>
      <td role="cell" headers="jvn-information-row-3 jvn-information-col-2"><span class="study-comparison__label" aria-hidden="true">確認できること</span>情報漏えい、サービス停止など</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-information-row-4" headers="jvn-information-col-1">対策</th>
      <td role="cell" headers="jvn-information-row-4 jvn-information-col-2"><span class="study-comparison__label" aria-hidden="true">確認できること</span>パッチ適用、アップデートなど</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-information-row-5" headers="jvn-information-col-1">回避策</th>
      <td role="cell" headers="jvn-information-row-5 jvn-information-col-2"><span class="study-comparison__label" aria-hidden="true">確認できること</span>機能停止、設定変更、アクセス制限など</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-information-row-6" headers="jvn-information-col-1">参考情報</th>
      <td role="cell" headers="jvn-information-row-6 jvn-information-col-2"><span class="study-comparison__label" aria-hidden="true">確認できること</span>ベンダ情報、識別番号、関連リンクなど</td>
    </tr>
  </tbody>
</table>

公式情報は、[JVN](https://jvn.jp/)で確認できます。

### JVNとJVN iPediaの違い

<table class="study-comparison study-comparison--pair" id="jvn-ipedia-comparison" role="table" aria-label="JVNとJVN iPediaの比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="jvn-ipedia-comparison-col-1">観点</th><th scope="col" role="columnheader" id="jvn-ipedia-comparison-col-2">JVN</th><th scope="col" role="columnheader" id="jvn-ipedia-comparison-col-3">JVN iPedia</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-ipedia-comparison-row-1" headers="jvn-ipedia-comparison-col-1">主な役割</th>
      <td role="cell" headers="jvn-ipedia-comparison-row-1 jvn-ipedia-comparison-col-2"><span class="study-comparison__label" aria-hidden="true">JVN</span>脆弱性情報と対策情報を公開する</td>
      <td role="cell" headers="jvn-ipedia-comparison-row-1 jvn-ipedia-comparison-col-3"><span class="study-comparison__label" aria-hidden="true">JVN iPedia</span>脆弱性情報を蓄積して検索できるようにする</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-ipedia-comparison-row-2" headers="jvn-ipedia-comparison-col-1">向いている使い方</th>
      <td role="cell" headers="jvn-ipedia-comparison-row-2 jvn-ipedia-comparison-col-2"><span class="study-comparison__label" aria-hidden="true">JVN</span>新しい情報や個別の注意事項を確認する</td>
      <td role="cell" headers="jvn-ipedia-comparison-row-2 jvn-ipedia-comparison-col-3"><span class="study-comparison__label" aria-hidden="true">JVN iPedia</span>製品名などの条件から過去情報を調べる</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-ipedia-comparison-row-3" headers="jvn-ipedia-comparison-col-1">試験キーワード</th>
      <td role="cell" headers="jvn-ipedia-comparison-row-3 jvn-ipedia-comparison-col-2"><span class="study-comparison__label" aria-hidden="true">JVN</span>公開、注意喚起、対策・回避策</td>
      <td role="cell" headers="jvn-ipedia-comparison-row-3 jvn-ipedia-comparison-col-3"><span class="study-comparison__label" aria-hidden="true">JVN iPedia</span>データベース、検索、蓄積</td>
    </tr>
  </tbody>
</table>

JVN iPediaは、[JVN iPedia 脆弱性対策情報データベース](https://jvndb.jvn.jp/)で確認できます。

### 関連する用語との役割分担

<table class="study-comparison study-comparison--stack" id="jvn-roles" role="table" aria-label="関連する用語と組織の役割分担">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="jvn-roles-col-1">用語・組織</th><th scope="col" role="columnheader" id="jvn-roles-col-2">主な役割</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-roles-row-1" headers="jvn-roles-col-1">IPA</th>
      <td role="cell" headers="jvn-roles-row-1 jvn-roles-col-2"><span class="study-comparison__label" aria-hidden="true">主な役割</span>情報セキュリティの支援、啓発、制度運用などを行う組織</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-roles-row-2" headers="jvn-roles-col-1">JPCERT/CC</th>
      <td role="cell" headers="jvn-roles-row-2 jvn-roles-col-2"><span class="study-comparison__label" aria-hidden="true">主な役割</span>インシデント対応や脆弱性情報の調整を行う組織</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-roles-row-3" headers="jvn-roles-col-1">JVN</th>
      <td role="cell" headers="jvn-roles-row-3 jvn-roles-col-2"><span class="study-comparison__label" aria-hidden="true">主な役割</span>調整された脆弱性情報や対策情報を公開するサイト</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-roles-row-4" headers="jvn-roles-col-1">CVE</th>
      <td role="cell" headers="jvn-roles-row-4 jvn-roles-col-2"><span class="study-comparison__label" aria-hidden="true">主な役割</span>脆弱性を識別するための共通番号</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="jvn-roles-row-5" headers="jvn-roles-col-1">CVSS</th>
      <td role="cell" headers="jvn-roles-row-5 jvn-roles-col-2"><span class="study-comparison__label" aria-hidden="true">主な役割</span>脆弱性の深刻度を評価する尺度</td>
    </tr>
  </tbody>
</table>

SG試験では、**組織・公開サイト・識別番号・評価指標**を混同しないことが重要です。

---

## どんな場面で使う？

### 自社製品が影響を受けるか確認する

利用中のソフトウェアや機器に脆弱性が公表された場合、対象バージョンや影響を確認します。

### 対策や回避策を確認する

パッチやアップデートがあれば、適用方法や注意事項を確認します。

すぐにパッチを適用できない場合は、機能停止、設定変更、アクセス制限などのワークアラウンドが示されることもあります。

### 過去の脆弱性を検索する

特定の製品について過去の脆弱性をまとめて調べたい場合は、JVN iPediaを使います。

### 脆弱性管理へつなげる

JVNで情報を見るだけでは対応は完了しません。

実務では、次の流れにつなげます。

1. 自社で対象製品を利用しているか確認する
2. 影響と緊急度を判断する
3. パッチまたは回避策を実施する
4. 実施結果を確認・記録する

JVNは、脆弱性管理の判断に使う**情報源**です。

---

## よくある誤解・混同

### 誤解1：JVNは脆弱性を検査するツールである

JVNは検査ツールではありません。

- 脆弱性を検査する → 脆弱性診断ツールなど
- 脆弱性情報や対策を確認する → JVN

### 誤解2：JVNが製品を修正する

JVNは情報を公開するサイトです。実際にパッチを作成するのは、原則として製品ベンダです。

### 誤解3：JVNとJVN iPediaは同じ役割である

関係するサービスですが、役割が違います。

- JVN：脆弱性情報や対策情報を公開する
- JVN iPedia：蓄積された情報を検索する

### 誤解4：JVNとCVSSは同じである

JVNは情報源、CVSSは評価指標です。

- 「脆弱性の内容や対策を見る」→ JVN
- 「深刻度をスコアで表す」→ CVSS

### 誤解5：JVNを見れば対応は完了する

情報を確認しただけでは、リスクは下がりません。

対象資産の確認、パッチ適用、回避策、実施後の確認まで行う必要があります。

### SG試験での判断軸

- **脆弱性の概要・影響・対策を見る** → JVN
- **公開済み情報を条件検索する** → JVN iPedia
- **脆弱性を番号で識別する** → CVE
- **深刻度を数値化する** → CVSS
- **インシデント対応を調整する組織** → JPCERT/CC

---

## まとめ（試験直前用）

- JVNは、**脆弱性情報と対策・回避策を確認するポータルサイト**
- JVN iPediaは、**蓄積された脆弱性情報を検索するデータベース**
- CVEは識別番号、CVSSは深刻度の評価指標
- IPAとJPCERT/CCはJVNの共同運営主体
- 試験では、**公開サイト・データベース・組織・評価指標**で切り分ける

{% include sg_article_footer.html %}
