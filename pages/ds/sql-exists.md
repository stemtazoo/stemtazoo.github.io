---
layout: page
title: EXISTSとは？サブクエリの存在判定を理解する【DS検定】
description: "EXISTSは、サブクエリが1行でも結果を返せばTRUEになる存在判定で、返す値そのものは見ません。注文がある顧客を残す例と、該当行がないことを探すNOT EXISTS、値が候補集合に含まれるかを見るINとの違い、外側の行ごとに条件を対応付ける読み方を確認します。"
permalink: /ds/sql-exists/
categories: [data-engineering]
tags: [ds, sql]
ds_area: dataengineering
ds_section: sql
prev: /ds/sql-distinct/
next: /ds/sql-where/
last_modified_at: 2027-01-02
ds_breadcrumb: standard
---

## まず結論

**EXISTS**は、サブクエリが**1行でも結果を返すか**を判定するSQL構文です。

DS検定では、**値そのものを比較するのではなく「該当データが存在するか」を見る**点が重要です。

## 直感的な説明

「注文したことがある顧客だけを出したい」とします。

このとき知りたいのは、注文金額そのものではありません。

> その顧客に対応する注文が**1件でもあるか？**

を確認できれば十分です。

これがEXISTSの考え方です。

## 定義・仕組み

基本形は次の通りです。

```sql
SELECT *
FROM customers A
WHERE EXISTS (
    SELECT 1
    FROM orders B
    WHERE A.customer_id = B.customer_id
);
```

このSQLでは、各顧客について対応する注文が1件でも見つかれば、その顧客を残します。

### SELECT 1 の意味

EXISTSが見るのは、サブクエリの**返す値ではなく、行が存在するかどうか**です。

そのため、存在判定という意味では `SELECT 1` の値そのものに意味はありません。

### NOT EXISTS

該当する行が**1件も存在しない**ことを確認したい場合は `NOT EXISTS` を使います。

```sql
SELECT *
FROM customers A
WHERE NOT EXISTS (
    SELECT 1
    FROM orders B
    WHERE A.customer_id = B.customer_id
);
```

これは「注文履歴がない顧客」を探す例です。

## どんな場面で使う？

### 関連データがある行だけ残したい

- 注文がある顧客
- 在庫がある商品
- 対応履歴がある問い合わせ

### 関連データがない行を探したい

`NOT EXISTS` を使います。

- 注文がない顧客
- 未処理の案件

## よくある誤解・混同

### ❌ EXISTSとINは同じ

目的が似る場合はありますが、判断軸が違います。

| 構文 | 見ているもの |
|---|---|
| `EXISTS` | 条件を満たす行が存在するか |
| `IN` | 値が候補集合に含まれるか |

### ❌ サブクエリが返す値が重要

EXISTSでは、**行が返るかどうか**が重要です。

### ❌ EXISTSは常に全行を最後まで調べる

実装最適化はDBMSに依存しますが、EXISTSの論理上の目的は「存在確認」です。試験では、**1件でも存在すれば条件を満たす**と理解すれば十分です。

### ❌ NOT EXISTSは値の不一致を調べる

NOT EXISTSは、条件を満たす行が**存在しないこと**を確認します。

## まとめ（試験直前用）

- `EXISTS` = **存在判定**
- サブクエリが1行でも返ればTRUE
- 値ではなく「行があるか」を見る
- `NOT EXISTS` = 該当行が存在しない
- **EXISTS = 存在 / IN = 値**で切り分ける

## 公式情報・参考リンク

- [PostgreSQL Documentation｜Subquery Expressions](https://www.postgresql.org/docs/current/functions-subquery.html)
  - EXISTSがサブクエリから1行以上返るかどうかで真偽を判定することを確認できる公式リファレンスです。

## 対応スキル項目（ver.6 データエンジニアリング）

- **分類**：ITエンジニアリング
- **スキルカテゴリ**：プログラミング
- **サブカテゴリ**：SQL
- **必須スキル**：◯
- ★ SQLの構文を一通り知っていて、記述・実行できる（DML・DDLの理解、各種JOINの使い分け、集計関数とGROUP BY、CASE文を使用した縦横変換、副問合せやEXISTSの活用など）
- [ver.6 ★1スキルチェックで確認する](/ds/engineering-skillcheck/)
