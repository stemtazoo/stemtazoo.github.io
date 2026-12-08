---
layout: page
title: NoSQLデータストアとは？四つのデータモデルと保存・検索【DS検定】
permalink: /ds/nosql-datastore/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/nosql-datastore.png
  width: 1200
  height: 630
  alt: "NoSQLの4種類のデータモデルを比較する図。キーバリュー型はキーと値、ドキュメント型は文書、列族型は行キーと列のまとまり、グラフ型はノードと関係で表す。"
categories: [data-engineering]
tags: [ds, data-storage, database]
ds_area: dataengineering
ds_section: data-storage
next: /ds/olap/
description: "NoSQLをキーバリュー・ドキュメント・列族・グラフの保存モデルで整理します。セッションやプロフィールの例から保存・検索の形を学び、RDBとの要件比較へつなぎます。"
last_modified_at: 2026-12-08
prev: /ds/normalization-2nf-3nf/
---

<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a> ＞ {{ page.title }}
</div>

## まず結論

**NoSQLデータストアは、キーバリュー・ドキュメント・列族・グラフなど、関係データベースとは異なるデータモデルで保存・検索するデータベースの総称**です。「NoSQL」とも呼びます。

まず「どんな形でデータを保存し、どんな操作で使うか」を見ます。大量データや柔軟な構造を扱う製品も多いですが、**整合性・トランザクション・拡張方法は製品と設定によって異なります。**

このページは保存モデルの概説です。注文やログの要件から選ぶ練習は、[RDBとNoSQLの選び方](/ds/rdb-vs-nosql/)で扱います。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/nosql-datastore.png" width="1200" height="630" alt="NoSQLの4種類のデータモデルを比較する図。キーバリュー型はキーと値、ドキュメント型は文書、列族型は行キーと列のまとまり、グラフ型はノードと関係で表す。" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

顧客のプロフィールでは、ある人には電話番号があり、別の人にはSNSアカウントがあるとします。ドキュメント型では、1人分の情報をJSONのようなまとまりで扱えます。

一方、ログイン中のセッションをIDからすばやく探すなら、キーから値を取り出す形が役立ちます。同じNoSQLでも、向いているデータの形や検索は異なります。

## 定義・仕組み

NoSQLは「Not Only SQL」と説明されることがあります。SQLが禁止されているという意味ではありません。

### 代表的な4種類

| 種類 | 保存・検索の考え方 | 代表例 |
|---|---|---|
| キーバリュー型 | keyからvalueを取り出す | Redis、DynamoDB |
| ドキュメント型 | 文書単位で項目をまとめる | MongoDB、CouchDB |
| 列族型（ワイドカラム） | 行キーと列族などで大規模データを扱う | HBase、Cassandra |
| グラフ型 | ノードと関係をたどる | Neo4j |

製品には複数のモデルを扱うものもあります。また、ここでの列族型は、分析用DBの列単位の物理格納という意味の「カラム指向」と常に同じではありません。

### 分散とデータ構造

サーバー台数を増やすスケールアウトに対応する設計や、文書ごとに項目を変えやすい設計があります。ただし、**NoSQLなら必ず柔軟なスキーマ・分散構成になるわけではありません。** スキーマや制約を持つ製品もあります。

## どんな場面で使う？

| データや操作 | 検討するモデルの例 |
|---|---|
| セッションIDから状態を取り出す、キャッシュ | キーバリュー型 |
| 項目の異なるプロフィールやAPIデータ | ドキュメント型 |
| 大規模なログ・時系列データの決まったキーによるアクセス | 列族型など |
| 人や物のつながりをたどる | グラフ型 |

これは選択の入口です。実際には検索パターン、更新、必要な整合性、運用負荷を確認します。RDBにも分散構成を扱う製品があり、NoSQLにもトランザクションを扱う製品があります。

RDBと比べてどう選ぶかは、[RDBとNoSQLの比較](/ds/rdb-vs-nosql/)、保存基盤の役割の違いは[データレイクとNoSQL](/ds/datalake-vs-nosql/)で確認できます。

## よくある誤解・混同

### NoSQLは整合性を保証しない？

一律には言えません。例えばMongoDBはACIDトランザクションに対応します。保証される読み書きの性質やコストは製品・構成・設定で確認します。**「ACIDなら必ずRDB」という判定は避けます。**

### NoSQLはRDBの上位互換？

置き換えれば必ず改善するわけではありません。取引の整合性、結合した検索、分散したアクセスなど、必要な操作から選びます。「RDBは表、NoSQLは何でも入る倉庫」とだけ覚えると、制約や検索設計を見落とします。

### NoSQLには構造がない？

データモデルごとの構造があります。固定した表スキーマを求めない製品でも、項目や型、キー、アクセス方法の設計は必要です。

### APIを使えばデータ登録ができたことになる？

このページはデータモデルと用途の概説です。実際の登録には、使う製品の認証、API、項目の形式、書込み結果やエラーを確認する必要があります。

## まとめ（試験直前用）

- NoSQLはキーバリュー・文書・列族・グラフなどのモデルを持つ。
- 何をどんなキー・検索で扱うかを見る。
- SQLが一切使えないという意味ではない。
- 整合性・トランザクション・拡張性は製品と設定で確認する。
- RDBの上位互換でも、非構造データ専用でもない。

## 公式情報・参考リンク

- [MongoDB公式：Transactions](https://www.mongodb.com/docs/manual/core/transactions/)
  - NoSQLの製品でもACIDトランザクションを扱えることと、設定・構成に応じた注意を確認できます。

## 対応スキル項目（ver.6 データエンジニアリング）

- **分類**：データエンジニアリング
- **スキルカテゴリ**：データ蓄積
- **サブカテゴリ**：分散技術
- **必須スキル**：—
- ★ NoSQLデータストア（Cassandra、Mongo DB、CouchDB、Amazon DynamoDB、Azure Cosmos DB、Google Cloud Firestoreなど）にAPIを介してアクセスし、新規データを登録できる
- [ver.6 ★1スキルチェックで確認する](/ds/engineering-skillcheck/)
