---
layout: page
title: システム移行計画とは？切り戻し・並行運用・データ移行の考え方【基本情報技術者試験】
description: システム移行計画を、切り戻し基準、データ移行、並行運用、移行確認の観点で整理し、FE科目Aで適切な記述を選ぶ判断基準を解説します。
permalink: /fe/system-migration-plan/
tags: [fe, fe-management, system-development]
fe_section: マネジメント系
fe_subsection: システム開発技術
fe_order: 80
date: 2026-07-22
last_modified_at: 2026-12-08
---

## まず結論

システム移行計画とは、旧システムから新システムへ業務やデータを安全に移すための計画です。

システム移行計画では、**新システムへの切替え手順だけでなく、失敗した場合に旧システムへ戻す条件と手順まで決めておくこと**が重要です。

基本情報技術者試験では、次のように判断します。

```text
移行失敗時の判断基準・復旧手順
→ 必要

大量データを切替え直前に一括移行
→ リスクが高い

新旧システムの一部環境を共有
→ 確認しにくくなる場合がある

新旧システムを並行運用
→ 結果を比較しやすいが、費用は増えやすい
```

## 直感的な説明

システム移行は、引っ越しに似ています。

新しい家へ荷物を運ぶだけでなく、次のことも考える必要があります。

- いつ引っ越すか
- 何を先に運ぶか
- 荷物が足りないときにどう確認するか
- 新居で生活できないときに元へ戻れるか

システム移行でも同じです。

```text
旧システム
↓ データ・業務・設定を移す
新システム
```

ただし、切替え後に重大な障害が起きると、業務が止まる可能性があります。

そのため、移行計画では、

```text
どの状態なら移行成功とするか
どの状態なら切り戻すか
誰が判断するか
どうやって旧システムへ戻すか
```

まで決めておきます。

## 定義・仕組み

システム移行計画とは、旧システムから新システムへ、業務、データ、プログラム、利用環境などを安全に移すための計画です。

主な検討事項は次のとおりです。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="migration-table-1-c0">検討事項</th><th role="columnheader" scope="col" id="migration-table-1-c1">内容</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-1-r0" headers="migration-table-1-c0">移行対象</th><td role="cell" headers="migration-table-1-r0 migration-table-1-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>データ、プログラム、設定、端末、業務手順など</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-1-r1" headers="migration-table-1-c0">移行方式</th><td role="cell" headers="migration-table-1-r1 migration-table-1-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>一括移行、段階移行、並行運用など</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-1-r2" headers="migration-table-1-c0">移行手順</th><td role="cell" headers="migration-table-1-r2 migration-table-1-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>実施順序、担当者、日時、作業時間</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-1-r3" headers="migration-table-1-c0">確認方法</th><td role="cell" headers="migration-table-1-r3 migration-table-1-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>件数、金額、データ内容、処理結果の照合</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-1-r4" headers="migration-table-1-c0">切替え条件</th><td role="cell" headers="migration-table-1-r4 migration-table-1-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>新システムへ切り替えてよい判断基準</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-1-r5" headers="migration-table-1-c0">切り戻し条件</th><td role="cell" headers="migration-table-1-r5 migration-table-1-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>旧システムへ戻す判断基準</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-1-r6" headers="migration-table-1-c0">復旧手順</th><td role="cell" headers="migration-table-1-r6 migration-table-1-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>旧システムへ戻す具体的な方法</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-1-r7" headers="migration-table-1-c0">教育・周知</th><td role="cell" headers="migration-table-1-r7 migration-table-1-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>利用者への説明、操作教育、問い合わせ対応</td></tr>
  </tbody>
</table>

### 切り戻しとは

切り戻しとは、移行に失敗した場合や重大な問題が発生した場合に、**移行を中止して旧システムの状態へ戻すこと**です。

切り戻しでは、次を事前に決めておきます。

```text
切り戻しを判断する基準
判断する責任者
切り戻しを開始する時刻
旧システムの再開手順
新旧データの整合方法
利用者への連絡方法
```

判断基準がないと、問題が起きたときに「このまま新システムを使うか」「旧システムへ戻すか」を決められません。

### 一括移行と段階移行

#### 一括移行

旧システムから新システムへ、ある時点でまとめて切り替える方式です。

```text
短期間で切替え可能
ただし失敗時の影響が大きい
```

#### 段階移行

業務、拠点、機能、データなどを分けて、複数回に分けて移行する方式です。

```text
影響範囲を小さくできる
ただし移行期間が長くなりやすい
```

大量のデータを扱う場合は、事前移行と差分移行を組み合わせることがあります。

```text
事前に大部分を移行
↓
切替え直前に差分だけ移行
```

これにより、切替え時の作業時間と失敗時の影響を抑えられます。

### 並行運用とは

並行運用とは、一定期間、旧システムと新システムを同時に動かし、結果を比較しながら移行する方式です。

```text
旧システムの結果
      と比較
新システムの結果
```

新旧の結果を照合できるため、移行時のリスクを抑えやすくなります。ただし、旧システムに戻せるかどうかは、データの整合性や復旧手順にも依存します。

一方で、二つのシステムを維持するため、次の負担が増えます。

- 運用費
- 入力作業
- データ管理
- 利用者の負担

したがって、並行運用は一般に「費用を低減する方式」ではありません。

### 一斉移行・段階移行・並行運用の比較

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="migration-table-2-c0">観点</th><th role="columnheader" scope="col" id="migration-table-2-c1">一斉移行（一括移行）</th><th role="columnheader" scope="col" id="migration-table-2-c2">段階移行</th><th role="columnheader" scope="col" id="migration-table-2-c3">並行運用</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-2-r0" headers="migration-table-2-c0">切替え方</th><td role="cell" headers="migration-table-2-r0 migration-table-2-c1"><span class="study-comparison__label" aria-hidden="true">一斉移行（一括移行）</span>ある時点で全体を切り替える</td><td role="cell" headers="migration-table-2-r0 migration-table-2-c2"><span class="study-comparison__label" aria-hidden="true">段階移行</span>部門・機能などを順番に切り替える</td><td role="cell" headers="migration-table-2-r0 migration-table-2-c3"><span class="study-comparison__label" aria-hidden="true">並行運用</span>一定期間、新旧を同時に動かして比較する</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-2-r1" headers="migration-table-2-c0">移行期間</th><td role="cell" headers="migration-table-2-r1 migration-table-2-c1"><span class="study-comparison__label" aria-hidden="true">一斉移行（一括移行）</span>比較的短い</td><td role="cell" headers="migration-table-2-r1 migration-table-2-c2"><span class="study-comparison__label" aria-hidden="true">段階移行</span>長くなりやすい</td><td role="cell" headers="migration-table-2-r1 migration-table-2-c3"><span class="study-comparison__label" aria-hidden="true">並行運用</span>二重運用期間が必要</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-2-r2" headers="migration-table-2-c0">トラブル時の影響</th><td role="cell" headers="migration-table-2-r2 migration-table-2-c1"><span class="study-comparison__label" aria-hidden="true">一斉移行（一括移行）</span>全体に及びやすい</td><td role="cell" headers="migration-table-2-r2 migration-table-2-c2"><span class="study-comparison__label" aria-hidden="true">段階移行</span>切替えた範囲に限定しやすい</td><td role="cell" headers="migration-table-2-r2 migration-table-2-c3"><span class="study-comparison__label" aria-hidden="true">並行運用</span>旧システムを利用できる場合がある</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-2-r3" headers="migration-table-2-c0">新旧間の連携</th><td role="cell" headers="migration-table-2-r3 migration-table-2-c1"><span class="study-comparison__label" aria-hidden="true">一斉移行（一括移行）</span>原則として必須ではない</td><td role="cell" headers="migration-table-2-r3 migration-table-2-c2"><span class="study-comparison__label" aria-hidden="true">段階移行</span>移行中に連携が必要な場合がある</td><td role="cell" headers="migration-table-2-r3 migration-table-2-c3"><span class="study-comparison__label" aria-hidden="true">並行運用</span>結果照合やデータ同期の負担がある</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-2-r4" headers="migration-table-2-c0">運用コスト</th><td role="cell" headers="migration-table-2-r4 migration-table-2-c1"><span class="study-comparison__label" aria-hidden="true">一斉移行（一括移行）</span>二重運用の負担を抑えやすい</td><td role="cell" headers="migration-table-2-r4 migration-table-2-c2"><span class="study-comparison__label" aria-hidden="true">段階移行</span>併存期間の管理が必要な場合がある</td><td role="cell" headers="migration-table-2-r4 migration-table-2-c3"><span class="study-comparison__label" aria-hidden="true">並行運用</span>二重運用のコストが増えやすい</td></tr>
  </tbody>
</table>

**段階移行**は「どの単位で、どの順番に切り替えるか」、**並行運用**は「新旧を同時に動かす期間があるか」という別の観点です。例えば、部門ごとに段階移行しながら、その部門では一時的に新旧を並行運用することもできます。

また、一斉移行で**新旧システムをつなぐ専用アプリが必ず必要というわけではありません**。連携の必要性は、システム構成や切替えの方法によって変わります。

### 触って覚える：システム移行方式

3部門を移行する例です。「次へ」を押して、どの部門が旧システム・新システムを使っているかを確認しましょう。

<div id="fe-migration-demo" hidden>
  <fieldset>
    <legend>移行方式</legend>
    <label for="fe-migration-mode">比較する方式：</label>
    <select id="fe-migration-mode">
      <option value="all">一斉移行</option>
      <option value="phase">段階移行</option>
      <option value="parallel">並行運用</option>
    </select>
  </fieldset>
  <p id="fe-migration-step">開始前（0 / 3）</p>
  <div class="fe-migration-grid" aria-label="各部門の稼働状況">
    <div><strong>部門A</strong><span data-migration-state>旧システム</span></div>
    <div><strong>部門B</strong><span data-migration-state>旧システム</span></div>
    <div><strong>部門C</strong><span data-migration-state>旧システム</span></div>
  </div>
  <div class="fe-migration-controls">
    <button type="button" data-migration-action="back">戻る</button>
    <button type="button" data-migration-action="next">次へ</button>
    <button type="button" data-migration-action="reset">最初から</button>
  </div>
  <p id="fe-migration-feedback" role="status" aria-live="polite"></p>
  <button type="button" data-migration-action="failure" aria-pressed="false">新システムで障害を発生させる</button>
  <p id="fe-migration-failure" role="status" aria-live="polite"></p>
</div>
<link rel="stylesheet" href="{{ '/assets/css/fe-system-migration-demo.css' | relative_url }}">
<script src="{{ '/assets/js/fe-system-migration-demo.js' | relative_url }}" defer></script>

この例では、一斉移行は移行②で全3部門を切り替え、段階移行は1部門ずつ切り替えます。並行運用は移行①・②で新旧を同時に稼働させ、移行完了で新システムだけにします。

※ 部門間の依存関係や実際の復旧時間は省略した学習用モデルです。段階移行と並行運用は組み合わせることができます。障害時に旧システムを利用できるかどうかは、データの整合性や切り戻し条件によります。

実務上の移行方式の考え方は、[AWS公式：一斉切替えと段階切替え](https://docs.aws.amazon.com/prescriptive-guidance/latest/best-practices-migration-cutover/cutover-stage.html)でも説明されています。

公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)から確認できます。

## 科目Aでどう出る？

科目Aでは、移行計画として適切な記述を選ぶ問題が出ます。

### 選択肢を切る判断基準

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="migration-table-3-c0">問題文の表現</th><th role="columnheader" scope="col" id="migration-table-3-c1">判断</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-3-r0" headers="migration-table-3-c0">失敗時に旧システムへ戻す判断基準を決める</th><td role="cell" headers="migration-table-3-r0 migration-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>適切</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-3-r1" headers="migration-table-3-c0">大量データを切替え直前にすべて一括移行する</th><td role="cell" headers="migration-table-3-r1 migration-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>リスクが高い</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-3-r2" headers="migration-table-3-c0">新旧システムで環境の一部を共有する</th><td role="cell" headers="migration-table-3-r2 migration-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>確認が難しくなる可能性</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-3-r3" headers="migration-table-3-c0">並行運用すると費用が低減する</th><td role="cell" headers="migration-table-3-r3 migration-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>誤り</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-3-r4" headers="migration-table-3-c0">一斉移行は切替え失敗時の影響が全体に及びやすい</th><td role="cell" headers="migration-table-3-r4 migration-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>正しい</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-3-r5" headers="migration-table-3-c0">段階移行と並行運用は必ず同じ方式を指す</th><td role="cell" headers="migration-table-3-r5 migration-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>誤り。組み合わせることもできる</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="migration-table-3-r6" headers="migration-table-3-c0">一斉移行には新旧システム間の接続アプリが必須</th><td role="cell" headers="migration-table-3-r6 migration-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>誤り。構成による</td></tr>
  </tbody>
</table>

### 切り戻しの判断

次の言葉があれば、切り戻しを考えます。

```text
移行失敗
重大障害
旧システムへ戻す
中止基準
復旧手順
```

移行計画には、単に「問題が起きたら戻す」と書くだけでは不十分です。

```text
どの問題なら戻すか
いつまでなら戻せるか
誰が判断するか
どうやって戻すか
```

を具体化します。

### データ量が多い場合

データ量が多いほど、切替え直前の一括移行には次のリスクがあります。

- 作業時間が長くなる
- 切替え時間を超過する
- エラー発生時の再作業が大きい
- 検証に時間がかかる

そのため、一般には、

```text
事前移行
段階移行
差分移行
移行リハーサル
```

などを検討します。

### 環境共有の注意

新旧システムが同じデータベースや一部の環境を共有すると、どちらの処理結果なのかを分けて確認しにくくなることがあります。

```text
環境を分離する
→ 新旧の結果を比較しやすい

環境を共有する
→ 影響範囲や原因を切り分けにくい
```

「共有すれば移行確認が容易になる」とは限りません。

## どんな場面で使う？

システム移行計画は、次のような場面で必要です。

- 基幹システムの刷新
- サーバやOSの更新
- オンプレミスからクラウドへの移行
- データベースの変更
- パッケージシステムの導入
- 拠点や子会社のシステム統合

実務では、本番移行前に移行リハーサルを行い、次を確認します。

```text
手順どおりに作業できるか
予定時間内に完了するか
移行データが正しいか
切り戻しが実行できるか
```

移行リハーサルでは、成功手順だけでなく、失敗時の復旧手順も試すことが大切です。

## よくある誤解・混同

### 並行運用なら費用が安くなる

誤りです。

並行運用では、新旧二つのシステムを動かすため、通常は費用や作業量が増えます。

```text
安全性・確認性
→ 高まりやすい

費用・運用負担
→ 増えやすい
```

### データ量が多いほど直前に一括移行する

誤りです。

データ量が多いほど、事前移行や段階移行を検討し、切替え時の負担を減らします。

### 旧システムへ戻す手順だけあればよい

切り戻し手順に加えて、**いつ切り戻すのかという判断基準**が必要です。

```text
戻し方だけ決める
→ 判断が遅れる可能性

判断基準と戻し方を決める
→ 迅速に対応しやすい
```

### 新旧システムで環境を共有すれば確認しやすい

共有によって影響が混ざると、新旧の結果比較や原因切り分けが難しくなることがあります。

移行確認では、比較対象を明確にできる構成が重要です。

### バックアップがあれば切り戻し計画は不要

バックアップはデータを復元する手段の一つです。

しかし、切り戻し計画では、業務再開、システム起動、データ整合、利用者連絡なども必要です。

```text
バックアップ
→ データを戻す手段

切り戻し計画
→ 業務を旧環境で再開する全体手順
```

## まとめ（試験直前用）

- 移行計画には、切替え手順と切り戻し計画の両方が必要
- 切り戻しでは、判断基準・責任者・復旧手順を決める
- データ量が多い場合は、事前移行・段階移行・差分移行を検討する
- 並行運用は安全性を高めやすいが、費用や作業量は増えやすい
- **一斉移行はトラブル時の影響が大きい。段階移行と並行運用は別の観点**
- 新旧環境の共有は、結果比較や原因切り分けを難しくすることがある
- 「失敗時に旧システムへ戻す基準」が見えたら適切な選択肢の有力候補と考える

{% include fe_article_footer.html %}
