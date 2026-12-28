---
layout: page
title: フル・差分・増分バックアップの違いとは？保存範囲と復旧手順を比較【基本情報技術者試験】
description: フル・差分・増分バックアップを、何を基準に変更分を保存するか、復旧時に何が必要か、バックアップ時間と復旧時間の違いで整理します。科目Aで頻出の「フル＋最新の差分」と「フル＋増分すべて」の切り分けも解説します。
permalink: /fe/full-differential-incremental-backup/
tags: [fe, fe-technology, security, backup]
fe_section: 情報セキュリティ
fe_subsection: セキュリティ対策
fe_order: 35
date: 2026-07-18
last_modified_at: 2026-12-28
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/full-differential-incremental-backup.png
  width: 1200
  height: 630
  alt: 日曜のフルバックアップ後に、差分バックアップはフル以降の変更すべてを、増分バックアップは直前以降の変更だけを保存し、復旧に必要な組合せが異なることを比較した図。
---

## まず結論

フル・差分・増分バックアップは、**どの範囲を保存するか**と、**復旧時に何を使うか**が違います。

基本情報技術者試験では、次のように切り分けると判断しやすいです。

<table class="study-comparison study-comparison--stack" role="table" aria-label="フル・差分・増分バックアップの保存範囲と復旧時に必要なもの">
  <thead role="rowgroup">
    <tr role="row"><th id="fe-backup-summary-c0" scope="col" role="columnheader">方式</th><th id="fe-backup-summary-c1" scope="col" role="columnheader">保存する範囲</th><th id="fe-backup-summary-c2" scope="col" role="columnheader">復旧時に必要なもの</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="fe-backup-summary-r0" scope="row" role="rowheader" headers="fe-backup-summary-c0">フルバックアップ</th><td role="cell" headers="fe-backup-summary-r0 fe-backup-summary-c1"><span class="study-comparison__label" aria-hidden="true">保存する範囲</span>全データ</td><td role="cell" headers="fe-backup-summary-r0 fe-backup-summary-c2"><span class="study-comparison__label" aria-hidden="true">復旧時に必要なもの</span>フルバックアップ1個</td></tr>
    <tr role="row"><th id="fe-backup-summary-r1" scope="row" role="rowheader" headers="fe-backup-summary-c0">差分バックアップ</th><td role="cell" headers="fe-backup-summary-r1 fe-backup-summary-c1"><span class="study-comparison__label" aria-hidden="true">保存する範囲</span>最後のフル以降の変更すべて</td><td role="cell" headers="fe-backup-summary-r1 fe-backup-summary-c2"><span class="study-comparison__label" aria-hidden="true">復旧時に必要なもの</span>フル＋最新の差分</td></tr>
    <tr role="row"><th id="fe-backup-summary-r2" scope="row" role="rowheader" headers="fe-backup-summary-c0">増分バックアップ</th><td role="cell" headers="fe-backup-summary-r2 fe-backup-summary-c1"><span class="study-comparison__label" aria-hidden="true">保存する範囲</span>直前のバックアップ以降の変更</td><td role="cell" headers="fe-backup-summary-r2 fe-backup-summary-c2"><span class="study-comparison__label" aria-hidden="true">復旧時に必要なもの</span>フル＋その後の増分すべて</td></tr>
  </tbody>
</table>

覚え方は、次のとおりです。

> **差分はフルからの差、増分は前回からの増えた分。**

このページは、**フル・差分・増分の保存範囲と復旧に必要なファイルの順序**を図で理解する記事です。データの整合性、バックアップを取る時間帯、保存媒体、復旧テストなどの運用面は、[バックアップ方式と運用上の注意点](/fe/backup-methods/)で確認できます。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/full-differential-incremental-backup.png" width="1200" height="630" loading="lazy" decoding="async" alt="日曜のフルバックアップ後に、差分バックアップはフル以降の変更すべてを、増分バックアップは直前以降の変更だけを保存し、復旧に必要な組合せが異なることを比較した図。" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

ノートを毎日更新する場合で考えてみます。

日曜日に、ノート全体をコピーしました。これがフルバックアップです。

その後、月曜日、火曜日、水曜日に追記したとします。

差分バックアップは、毎回、**日曜日のコピーから現在までに変わった部分をまとめて保存**します。

```text
日曜：全体をコピー
月曜：日曜以降の変更
火曜：日曜以降の変更
水曜：日曜以降の変更
```

増分バックアップは、毎回、**直前のバックアップから新しく変わった部分だけを保存**します。

```text
日曜：全体をコピー
月曜：日曜から月曜までの変更
火曜：月曜から火曜までの変更
水曜：火曜から水曜までの変更
```

そのため、差分は復旧時に使うファイルが少なく、増分は日々の保存量が小さくなります。

### 見た目で切り分ける

差分と増分は、文章よりも**「変更部分がどう積み上がるか」**を見ると区別しやすくなります。

日曜日にフルバックアップを取り、その後、毎日新しい変更が1つずつ増えるとします。

```text
元データの変化
日  ██████████  ← フル
月  ██████████■
火  ██████████■■
水  ██████████■■■
木  ██████████■■■■
```

差分バックアップは、毎回**最後のフルから現在までの変更をまとめて保存**します。

```text
差分バックアップ
日  ██████████  ← フル
月  ■
火  ■■
水  ■■■
木  ■■■■
    ↑
    日が進むほど「太る」
```

増分バックアップは、毎回**直前のバックアップから新しく変わった部分だけ**を保存します。

```text
増分バックアップ
日  ██████████  ← フル
月  ■
火   ■
水    ■
木     ■
      ↑
      その日増えた分だけ
```

見た目の判断は、次の2つで十分です。

> **差分 → フルからの変更が累積して、だんだん太る。**  
> **増分 → 前回からの変更だけを、小分けにしてつなぐ。**

復旧するときは、この見た目がそのまま逆の特徴になります。

```text
差分
フル ██████████
＋ 最新の差分 ■■■■

増分
フル ██████████
＋ ■ ＋ ■ ＋ ■ ＋ ■
```

つまり、**差分は最新の差分1個で済み、増分は途中の増分を順番につなぐ**必要があります。

## 定義・仕組み

### フルバックアップ

対象となるデータを毎回すべて保存する方式です。

復旧時はフルバックアップ1個を戻せばよいため、手順は単純です。一方、毎回すべて保存するので、バックアップ時間と保存容量が大きくなります。

### 差分バックアップ

最後に取得したフルバックアップを基準にし、それ以降に変更されたデータを保存する方式です。

例えば、日曜日にフルバックアップを取り、水曜日に障害が発生した場合は、次の2つを使います。

```text
日曜日のフルバックアップ
＋
水曜日の差分バックアップ
```

水曜日の差分には、日曜日以降の変更がまとめて含まれているため、月曜日や火曜日の差分を順番に適用する必要はありません。

### 増分バックアップ

直前に取得したバックアップ以降に変更されたデータだけを保存する方式です。

水曜日に障害が発生した場合は、次のように復旧します。

```text
日曜日のフルバックアップ
＋
月曜日の増分
＋
火曜日の増分
＋
水曜日の増分
```

日々のバックアップ量は小さくなりますが、復旧時には複数のファイルを正しい順序で適用する必要があります。

### 増分バックアップの復元時間を求める

土曜日の午前2時にフルバックアップを取り、火曜日と木曜日の午前2時に増分バックアップを取ったとします。木曜日の正午に障害が起き、木曜日午前2時の状態へ復元する場合を考えます。

フルバックアップの復元に4時間、増分バックアップ1回の適用に15分（0.25時間）かかるなら、必要な処理は次の3回です。

```text
土曜のフル         4.00時間
火曜の増分         0.25時間
木曜の増分         0.25時間
------------------------
合計               4.50時間
```

**フル1回＋必要な増分2回**を順番に戻すので、復元時間は **4＋0.25×2＝4.50時間** です。「最後の増分だけ戻せばよい」と考えないことがポイントです。

<table class="study-comparison study-comparison--stack" role="table" aria-label="フル・差分・増分バックアップの保存量、時間、復旧の比較">
  <thead role="rowgroup">
    <tr role="row"><th id="fe-backup-comparison-c0" scope="col" role="columnheader">観点</th><th id="fe-backup-comparison-c1" scope="col" role="columnheader">フル</th><th id="fe-backup-comparison-c2" scope="col" role="columnheader">差分</th><th id="fe-backup-comparison-c3" scope="col" role="columnheader">増分</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="fe-backup-comparison-r0" scope="row" role="rowheader" headers="fe-backup-comparison-c0">毎回の保存量</th><td role="cell" headers="fe-backup-comparison-r0 fe-backup-comparison-c1"><span class="study-comparison__label" aria-hidden="true">フル</span>大きい</td><td role="cell" headers="fe-backup-comparison-r0 fe-backup-comparison-c2"><span class="study-comparison__label" aria-hidden="true">差分</span>日数とともに増える</td><td role="cell" headers="fe-backup-comparison-r0 fe-backup-comparison-c3"><span class="study-comparison__label" aria-hidden="true">増分</span>小さい</td></tr>
    <tr role="row"><th id="fe-backup-comparison-r1" scope="row" role="rowheader" headers="fe-backup-comparison-c0">バックアップ時間</th><td role="cell" headers="fe-backup-comparison-r1 fe-backup-comparison-c1"><span class="study-comparison__label" aria-hidden="true">フル</span>長い</td><td role="cell" headers="fe-backup-comparison-r1 fe-backup-comparison-c2"><span class="study-comparison__label" aria-hidden="true">差分</span>中程度</td><td role="cell" headers="fe-backup-comparison-r1 fe-backup-comparison-c3"><span class="study-comparison__label" aria-hidden="true">増分</span>短い</td></tr>
    <tr role="row"><th id="fe-backup-comparison-r2" scope="row" role="rowheader" headers="fe-backup-comparison-c0">復旧に使うファイル数</th><td role="cell" headers="fe-backup-comparison-r2 fe-backup-comparison-c1"><span class="study-comparison__label" aria-hidden="true">フル</span>1個</td><td role="cell" headers="fe-backup-comparison-r2 fe-backup-comparison-c2"><span class="study-comparison__label" aria-hidden="true">差分</span>2個</td><td role="cell" headers="fe-backup-comparison-r2 fe-backup-comparison-c3"><span class="study-comparison__label" aria-hidden="true">増分</span>複数</td></tr>
    <tr role="row"><th id="fe-backup-comparison-r3" scope="row" role="rowheader" headers="fe-backup-comparison-c0">復旧のしやすさ</th><td role="cell" headers="fe-backup-comparison-r3 fe-backup-comparison-c1"><span class="study-comparison__label" aria-hidden="true">フル</span>最も簡単</td><td role="cell" headers="fe-backup-comparison-r3 fe-backup-comparison-c2"><span class="study-comparison__label" aria-hidden="true">差分</span>比較的簡単</td><td role="cell" headers="fe-backup-comparison-r3 fe-backup-comparison-c3"><span class="study-comparison__label" aria-hidden="true">増分</span>手順が多い</td></tr>
  </tbody>
</table>

### 一次情報で確認すると

IPAが公開しているNIST文書の日本語版「ITシステム緊急時対応計画ガイド」でも、バックアップ方法として完全（フル）・増分・差分バックアップが整理されています。

特に試験対策で重要なのは、**何を基準に変更分を保存するか**です。

- 増分バックアップ：直前のバックアップ以降に作成・変更されたファイルを保存
- 差分バックアップ：直前の完全バックアップ以降に作成・変更されたファイルを保存

また、差分バックアップは次の完全バックアップまで保存量が増えていく一方、復旧では完全バックアップと最後の差分バックアップを利用できることも説明されています。

このため、この記事で使っている **「差分はフルから累積して太る／増分は前回からの変更だけ」** という見方は、試験中の切り分けとしても使いやすい整理です。

- [IPA：ITシステム緊急時対応計画ガイド（NIST SP 800-34 日本語版）](https://www.ipa.go.jp/security/reports/oversea/nist/ug65p90000019cp4-att/000025327.pdf)

なお、この資料は基本概念を確認する資料として有効ですが、原文が古いNIST文書であるため、現在の具体的な製品・運用方法ではなく、**フル・差分・増分の基本的な違いを確認する根拠**として参照します。

バックアップは障害対策だけでなく、情報セキュリティ対策としても重要です。IPAの「情報セキュリティ10大脅威」関連資料では、共通する基本対策の一つとしてバックアップの適切な運用が示されています。

- [IPA：情報セキュリティ対策の基本と共通対策](https://www.ipa.go.jp/security/10threats/ps6vr70000009r3e-att/kihontokyoutsuu_2023.pdf)

このテーマは、基本情報技術者試験の情報セキュリティやシステム運用に関係します。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、バックアップ方式の説明文から、差分か増分かを選ぶ問題が出ます。

判断するときは、**何を基準に変更分を保存しているか**を確認します。

<table class="study-comparison study-comparison--stack" role="table" aria-label="選択肢の表現とバックアップ方式の判断">
  <thead role="rowgroup">
    <tr role="row"><th id="fe-backup-judgment-c0" scope="col" role="columnheader">選択肢の表現</th><th id="fe-backup-judgment-c1" scope="col" role="columnheader">判断</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="fe-backup-judgment-r0" scope="row" role="rowheader" headers="fe-backup-judgment-c0">最後のフルバックアップ以降の変更を保存</th><td role="cell" headers="fe-backup-judgment-r0 fe-backup-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>差分バックアップ</td></tr>
    <tr role="row"><th id="fe-backup-judgment-r1" scope="row" role="rowheader" headers="fe-backup-judgment-c0">前回のバックアップ以降の変更を保存</th><td role="cell" headers="fe-backup-judgment-r1 fe-backup-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>増分バックアップ</td></tr>
    <tr role="row"><th id="fe-backup-judgment-r2" scope="row" role="rowheader" headers="fe-backup-judgment-c0">毎回すべてのデータを保存</th><td role="cell" headers="fe-backup-judgment-r2 fe-backup-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>フルバックアップ</td></tr>
    <tr role="row"><th id="fe-backup-judgment-r3" scope="row" role="rowheader" headers="fe-backup-judgment-c0">フルを戻した後、最新の差分を適用</th><td role="cell" headers="fe-backup-judgment-r3 fe-backup-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>差分バックアップの復旧</td></tr>
    <tr role="row"><th id="fe-backup-judgment-r4" scope="row" role="rowheader" headers="fe-backup-judgment-c0">フルを戻した後、その後の変更分をすべて順番に適用</th><td role="cell" headers="fe-backup-judgment-r4 fe-backup-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>増分バックアップの復旧</td></tr>
  </tbody>
</table>

特に重要なのは、次の切り分けです。

問題文に「最初のバックアップ」「最後のフル」とあれば**差分**、「直前に行ったバックアップ」「前回」とあれば**増分**を疑います。

```text
最初のフルから
→ 差分

直前のバックアップから
→ 増分
```

```text
フル＋最新の1個
→ 差分

フル＋その後の全部
→ 増分
```

また、差分バックアップについて「差分だけを適用すれば復旧できる」という説明は誤りです。

差分には変更された部分しか入っていないため、土台となるフルバックアップが必要です。

## 科目Bでどう使う？

科目Bでは、バックアップ方式そのものの名称だけでなく、障害時にどのファイルをどの順序で使うかを判断する場面があります。

例えば、次の構成を考えます。

```text
日曜：フル
月曜：増分1
火曜：増分2
水曜：増分3
```

水曜日の終了時点へ戻すには、日曜日のフルを適用した後、増分1、増分2、増分3を順番に適用します。

途中の増分2が破損していると、それより後の状態まで正しく復旧できない可能性があります。

一方、差分方式なら、日曜日のフルと水曜日の差分を使います。

問題文を読むときは、次の順で確認します。

1. フルバックアップを取得した時点を確認する
2. 変更分が「フル以降」か「前回以降」かを見る
3. 復旧に必要なファイルを時系列で並べる
4. 欠けているバックアップがないか確認する

## よくある誤解・混同

### 差分バックアップだけで復旧できる

できません。

差分バックアップは変更分だけなので、元になるフルバックアップが必要です。

### 差分は毎日の変更分だけを保存する

それは増分バックアップです。

差分は、最後のフルバックアップから現在までの変更を毎回まとめて保存します。

### 増分は復旧が最も速い

一般に、日々のバックアップは速いですが、復旧には複数の増分ファイルを順番に適用するため時間がかかります。

### 差分と増分はどちらか一方しか使えない

運用方針に応じて使い分けます。フルバックアップと組み合わせて運用するのが基本です。

### バックアップ時間が短い方式は、復旧時間も短い

必ずしもそうではありません。

増分はバックアップ時間を短くしやすい一方、復旧時の手順は多くなります。

## まとめ（試験直前用）

- フルは、毎回すべて保存する
- 差分は、最後のフル以降の変更を保存する
- 増分は、前回のバックアップ以降の変更を保存する
- 差分の復旧は、**フル＋最新の差分**
- 増分の復旧は、**フル＋その後の増分すべて**

関連する考え方は、[バックアップと冗長化の違い](/fe/backup-redundancy/)でも整理しています。

{% include fe_article_footer.html %}
