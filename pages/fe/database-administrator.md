---
layout: page
title: データベース管理者（DBA）とは？データベースを安定運用する役割【基本情報技術者試験】
description: データベース管理者（DBA）の役割を、設計・構築・保守・監視・バックアップ・障害復旧という観点で整理し、開発者・運用担当・プロジェクトマネージャとの違いをFE科目A向けに解説します。
permalink: /fe/database-administrator/
tags: [fe, fe-technology, database, management]
fe_section: テクノロジ系
fe_subsection: データベース
fe_order: 95
date: 2026-08-31
last_modified_at: 2026-12-16
---

## まず結論

**データベース管理者（DBA：Database Administrator）**とは、データベースを安全かつ安定して使える状態に保つ役割です。

基本情報技術者試験では、次のような語が出てきたらDBAを疑います。

```text
データベースの設計
データベースの構築
運用監視
バックアップ
障害復旧
アクセス権管理
性能管理
→ DBA
```

最初に覚えるなら、次の一文で十分です。

> **「DBそのものを設計し、守り、安定して動かす」のがDBA。**

## 直感的な説明

データベースを大きな倉庫だと考えてみます。

アプリケーション開発者は、その倉庫にデータを出し入れする仕組みを作ります。

一方、DBAは倉庫そのものについて、

- どのように配置するか
- 誰がどこまで使えるか
- 壊れたときにどう戻すか
- 遅くなっていないか
- データを失わないようにどう備えるか

を管理します。

つまり、DBAは**データベース基盤の管理担当**です。

## 定義・仕組み

DBAは、データベースの設計から運用まで幅広く担当します。

代表的な役割を整理すると、次のようになります。

### データベースの設計・構築

論理データモデルやシステム要件をもとに、実際に利用するデータベースを設計・構築します。

たとえば、

- テーブル構成
- インデックス
- ストレージ配置
- DBMSの設定

などを検討します。

### 運用監視

稼働中のデータベースが安定して動作しているかを確認します。

```text
応答時間が遅くなっていないか
容量が不足していないか
異常な負荷が発生していないか
```

といった点を監視します。

### バックアップと障害復旧

障害によってデータが失われた場合に備えて、バックアップを取得し、必要に応じて復旧します。

```text
障害発生
↓
原因を確認
↓
バックアップなどから復旧
↓
正常稼働を確認
```

### アクセス権管理

誰がどのデータを利用できるかを管理します。

必要以上の権限を与えず、安全にデータベースを利用できるようにします。

### 性能管理

SQLの実行状況やインデックス、メモリ使用量などを確認し、性能低下を防ぎます。

このテーマは基本情報技術者試験のデータベース分野に関係します。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、「誰の役割か」を選ぶ問題として出題されることがあります。

次のように切り分けると判断しやすくなります。

<table class="study-comparison study-comparison--stack" role="table" aria-label="科目Aで問われる作業と担当者">
  <thead role="rowgroup">
    <tr role="row">
      <th id="fe-dba-role-task" scope="col" role="columnheader">問題文の中心</th>
      <th id="fe-dba-role-owner" scope="col" role="columnheader">主な役割</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="fe-dba-role-r1" scope="row" role="rowheader" headers="fe-dba-role-task">DBの設計・保守・監視・復旧</th>
      <td role="cell" headers="fe-dba-role-r1 fe-dba-role-owner"><span class="study-comparison__label" aria-hidden="true">主な役割</span>DBA</td>
    </tr>
    <tr role="row">
      <th id="fe-dba-role-r2" scope="row" role="rowheader" headers="fe-dba-role-task">アプリケーションを作る</th>
      <td role="cell" headers="fe-dba-role-r2 fe-dba-role-owner"><span class="study-comparison__label" aria-hidden="true">主な役割</span>開発者</td>
    </tr>
    <tr role="row">
      <th id="fe-dba-role-r3" scope="row" role="rowheader" headers="fe-dba-role-task">納品物を受け入れる</th>
      <td role="cell" headers="fe-dba-role-r3 fe-dba-role-owner"><span class="study-comparison__label" aria-hidden="true">主な役割</span>発注・運用側</td>
    </tr>
    <tr role="row">
      <th id="fe-dba-role-r4" scope="row" role="rowheader" headers="fe-dba-role-task">要員・資源を配分し全体を管理する</th>
      <td role="cell" headers="fe-dba-role-r4 fe-dba-role-owner"><span class="study-comparison__label" aria-hidden="true">主な役割</span>プロジェクトマネージャ</td>
    </tr>
  </tbody>
</table>

試験直前は、次の形で整理できます。

```text
DBそのものを守る・動かす
→ DBA

アプリを作る
→ 開発者

人・予算・資源を管理する
→ プロジェクトマネージャ
```

### 「データを扱う」だけでは決めない

DBAはデータに関わる職種ですが、単にデータを利用する人ではありません。

判断するときは、**データベース基盤そのものを管理しているか**を確認します。

```text
DBの運用・監視・復旧
→ DBA

DBを使ったアプリの作成
→ 開発者
```

### 確認問題

通販サイトで注文データベースを使っています。次のうち、データベース管理者（DBA）の職務に当たるものはどれか。

- ア：注文履歴を表示する画面を作る。
- イ：新しい注文画面が要求仕様どおりに動くか、受入検査で確認する。
- ウ：注文データベースの空き容量を監視し、障害時に備えてバックアップから復旧できることを確認する。
- エ：注文機能の改修に必要な開発メンバーを割り当てる。

<details markdown="1">
<summary>正解と解説を見る</summary>

**正解：ウ**

- ア：注文データを使って画面を作る、アプリケーション開発者の仕事です。
- イ：画面が要求を満たすかを確認する、受入側の仕事です。
- ウ：容量監視と復旧の確認は、注文データベースを安定して使うためのDBAの仕事です。
- エ：開発メンバーの割当ては、プロジェクトマネージャの仕事です。

</details>

## どんな場面で使う？

DBAは、業務システムやWebサービスなど、データベースを継続的に利用する環境で重要な役割を担います。

たとえば、次のような場面です。

- データベースサーバを新しく構築する
- データ量の増加に備えて容量を管理する
- 性能低下の原因を調査する
- バックアップを取得する
- 障害発生時に復旧する
- 利用者ごとの権限を設定する

データベースは多くのシステムの中心にあるため、DBAは安定運用を支える役割です。

## よくある誤解・混同

### DBAはアプリケーションを作る人

違います。

```text
アプリケーションの作成
→ 開発者

データベースの設計・運用・保守
→ DBA
```

DBAがSQLやスクリプトを使うことはありますが、役割の中心はアプリケーション開発ではありません。

### DBAはプロジェクト全体を管理する人

違います。

プロジェクト全体の要員・費用・日程・資源などを管理するのは、主にプロジェクトマネージャです。

```text
DB基盤の管理
→ DBA

プロジェクト全体の管理
→ プロジェクトマネージャ
```

### DBAはバックアップだけを担当する

バックアップは重要な仕事の一つですが、それだけではありません。

DBAの役割には、設計・監視・性能管理・アクセス権管理・障害復旧なども含まれます。

### データ管理者（DA）とDBAは同じ

似ていますが、役割の視点が異なります。

一般に、データ管理者（DA：Data Administrator）は、組織全体のデータをどのように定義・管理するかという**データそのものの方針や論理設計寄り**の役割です。

一方、DBAは、DBMS上で実際に稼働するデータベースを構築・運用する**技術的な管理寄り**の役割です。

```text
データの意味・定義・方針
→ DA

実際のDBの構築・運用・保守
→ DBA
```

FEでは細かな組織差よりも、この役割の違いを押さえておけば十分です。

## まとめ（試験直前用）

- DBAはデータベースを安全・安定して運用する役割
- DBの設計・構築・保守・監視・障害復旧はDBAを疑う
- バックアップやアクセス権管理、性能管理もDBAの代表的な仕事
- アプリケーション開発は開発者の役割
- 人や資源を含むプロジェクト全体の管理はプロジェクトマネージャ
- DAはデータの定義や方針寄り、DBAは実際のDB運用寄り

> **「DBそのものを設計し、守り、動かす」ならDBA。**

{% include fe_article_footer.html %}
