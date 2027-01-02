---
layout: page
title: COUNT DISTINCTとは？ユニーク数を数える方法【DS検定】
description: COUNT DISTINCTは、重複を除いたユニークな値の件数を数えるSQLの集計方法です。COUNT(*)、COUNT(列)、COUNT(DISTINCT 列)の違い、NULLの扱い、GROUP BYとの組み合わせ、DS検定で問われやすい判断ポイントを整理します。
permalink: /ds/sql-count-distinct/
categories: [data-engineering]
tags: [ds, data-processing, sql]
ds_area: dataengineering
ds_section: data-processing
prev: /ds/sql-count-diff/
next: /ds/sql-ddl-dml/
last_modified_at: 2027-01-01
ds_breadcrumb: standard
---

## まず結論
`COUNT(DISTINCT 列名)` とは、**指定した列について、重複を除いたユニークな値の件数を数えるSQLの集計方法**です。

DS検定では、`COUNT(*)`、`COUNT(列名)`、`COUNT(DISTINCT 列名)` の違いを見分けることが重要です。

| 書き方 | 数えるもの | NULLの扱い |
|---|---|---|
| `COUNT(*)` | 行数を数える | NULLを含む行も数える |
| `COUNT(列名)` | 指定列がNULLでない行数を数える | NULLは数えない |
| `COUNT(DISTINCT 列名)` | 指定列のユニークな非NULL値を数える | NULLは数えない |

試験では、**「全部の件数」なのか「ユニーク数」なのか**を見抜くのがポイントです。

---

## 直感的な説明
次のような購入履歴があるとします。

| 行 | 顧客ID |
|---|---|
| 1 | A |
| 2 | A |
| 3 | B |
| 4 | A |

このとき、購入履歴の行数は4件です。

しかし、購入した顧客の種類は `A` と `B` の2人だけです。

```sql
SELECT COUNT(*) FROM sales;
```

結果は `4` です。  
すべての行を数えます。

```sql
SELECT COUNT(DISTINCT customer_id) FROM sales;
```

結果は `2` です。  
重複した `A` を1つとして数えるため、ユニークな顧客数は2になります。

つまり、`COUNT(DISTINCT)` は**種類の数**や**ユニーク数**を知りたいときに使います。

---

## COUNT / COUNT(列) / COUNT(DISTINCT 列) の違い
COUNT系の関数は似ていますが、数える対象が違います。

### COUNT(*)
`COUNT(*)` は、条件に一致した行の数を数えます。

```sql
SELECT COUNT(*) FROM sales;
```

行そのものを数えるため、列にNULLが含まれていても、その行はカウントされます。

### COUNT(列名)
`COUNT(列名)` は、指定した列がNULLでない行の数を数えます。

```sql
SELECT COUNT(customer_id) FROM sales;
```

`customer_id` がNULLの行は数えません。

### COUNT(DISTINCT 列名)
`COUNT(DISTINCT 列名)` は、指定した列について、NULLを除いたユニークな値の数を数えます。

```sql
SELECT COUNT(DISTINCT customer_id) FROM sales;
```

同じ顧客IDが何度出てきても、1種類として数えます。

---

## 実データで確認する
次の売上テーブルを考えます。

| order_id | customer_id | product |
|---|---|---|
| 1 | A | book |
| 2 | A | pen |
| 3 | B | book |
| 4 | NULL | notebook |
| 5 | C | book |
| 6 | C | book |

このテーブルに対して、次のSQLを実行すると結果は次のようになります。

| SQL | 結果 | 意味 |
|---|---:|---|
| `COUNT(*)` | 6 | 全部の行数 |
| `COUNT(customer_id)` | 5 | `customer_id` がNULLでない行数 |
| `COUNT(DISTINCT customer_id)` | 3 | ユニークな顧客ID数（A、B、C） |
| `COUNT(DISTINCT product)` | 3 | ユニークな商品数（book、pen、notebook） |

`customer_id` のNULLは、`COUNT(customer_id)` でも `COUNT(DISTINCT customer_id)` でも数えません。

---

## NULLの扱い
`COUNT(DISTINCT 列名)` では、NULLはユニークな値として数えません。

たとえば、`customer_id` が次のようになっているとします。

| customer_id |
|---|
| A |
| A |
| B |
| NULL |
| NULL |

```sql
SELECT COUNT(DISTINCT customer_id) FROM sales;
```

結果は `2` です。

`A` と `B` だけが数えられ、NULLは除外されます。  
NULLが2行あっても、「NULLという1種類」として数えるわけではありません。

DS検定では、**COUNT(DISTINCT)はNULLを含めて数える**という選択肢が出たら誤りです。対象の値がすべてNULLの場合は、結果は0になります。

NULLも「1種類」として数えたい場合は、`COALESCE` でNULLを実データと衝突しない値に置き換えてから数えます。

```sql
SELECT COUNT(DISTINCT COALESCE(customer_id, '__NULL__')) FROM sales;
```

置き換えに使う値が実際の `customer_id` に存在すると、別の値と同一視されてしまうため、衝突しない値を選ぶことが前提です。NULLの行数だけを知りたい場合は、`COUNT(*) - COUNT(customer_id)` で求められます。

---

## GROUP BYと組み合わせる例
`COUNT(DISTINCT)` は、`GROUP BY` と組み合わせると「グループごとのユニーク数」を求められます。

たとえば、商品ごとのユニーク顧客数を求める場合は次のように書きます。

```sql
SELECT
  product,
  COUNT(DISTINCT customer_id) AS unique_customers
FROM sales
GROUP BY product;
```

このSQLは、商品ごとに「その商品を購入した顧客の種類数」を数えます。

| product | unique_customers |
|---|---:|
| book | 3 |
| pen | 1 |
| notebook | 0 |

`notebook` の行では `customer_id` がNULLなので、ユニーク顧客数は0になります。

総購入回数を知りたいなら `COUNT(*)`、購入した顧客の種類数を知りたいなら `COUNT(DISTINCT customer_id)` を使います。

注意点として、グループごとのユニーク数を合計しても、全体のユニーク数と一致するとは限りません。この例では商品ごとの合計は3＋1＋0＝4ですが、全体のユニーク顧客数は3です。顧客Aがbookとpenの両方に現れるため、グループ別では両方に数えられます。全体のユニーク数が必要な場合は、グループ化せずに `COUNT(DISTINCT customer_id)` を実行します。

条件を満たす行だけのユニーク数を数える場合は、`CASE` で対象外の行をNULLにすると、NULLが数えられない性質を利用できます。次はbookを購入したユニーク顧客数を求める例です。

```sql
SELECT COUNT(DISTINCT CASE WHEN product = 'book' THEN customer_id END)
FROM sales;
```

---

## 複数列の組み合わせを数える

「顧客IDと商品の組み合わせが何種類あるか」のように、複数列の組み合わせのユニーク数を数えたい場合があります。書き方はデータベースによって異なります。MySQLでは `COUNT(DISTINCT customer_id, product)` のようにカンマで並べられますが、PostgreSQLではこの書き方は使えず、タプルとして `COUNT(DISTINCT (customer_id, product))` と書きます。

データベースに依存しない書き方は、サブクエリで組み合わせの一覧を作ってから行数を数える方法です。

```sql
SELECT COUNT(*) AS pair_count
FROM (
  SELECT DISTINCT customer_id, product
  FROM sales
) AS pairs;
```

実データの例では、組み合わせは（A, book）、（A, pen）、（B, book）、（NULL, notebook）、（C, book）の5種類です。`SELECT DISTINCT` ではNULLを含む組も1行として残るため、NULLを含む組み合わせも数えられます。NULLを含む組を除きたい場合は、サブクエリの中で `WHERE customer_id IS NOT NULL` のように条件を加えます（この例では4種類になります）。

NULLを含む組み合わせの扱いは、書き方によって結果が変わります。

| 書き方 | 結果 | 理由 |
|---|---:|---|
| MySQLの `COUNT(DISTINCT customer_id, product)` | 4 | NULLを含む組み合わせは数えられない |
| PostgreSQLの `COUNT(DISTINCT (customer_id, product))` | 5 | （NULL, notebook）も1つの組み合わせとして数えられる |
| サブクエリ＋`SELECT DISTINCT`＋`COUNT(*)` | 5 | NULLを含む組も1行として残る |

MySQL公式ドキュメントでは、複数式を指定した `COUNT(DISTINCT)` は「NULLを含まない組み合わせの数」を返すとされています。同じsalesテーブルでも、MySQLの書き方では4、PostgreSQLのタプルやサブクエリでは5になるため、NULLを含む組を数えるかどうかを先に決めることが重要です。

列を文字列連結して数える方法（例：`customer_id || product`）は、区切りがあっても値の組み合わせによっては別の組が同じ文字列になり、誤って同一視されることがあるため避けます。

---

## SELECT DISTINCTとの違い
`SELECT DISTINCT` と `COUNT(DISTINCT)` は、どちらも重複を除くという点では似ています。

ただし、目的が違います。

| 書き方 | 目的 | 返すもの |
|---|---|---|
| `SELECT DISTINCT 列名` | 重複を除いた値の一覧を出す | 値の一覧 |
| `COUNT(DISTINCT 列名)` | 重複を除いた値の件数を出す | 件数 |

たとえば、顧客IDの一覧を見たい場合は次のように書きます。

```sql
SELECT DISTINCT customer_id FROM sales;
```

ユニークな顧客数だけを知りたい場合は次のように書きます。

```sql
SELECT COUNT(DISTINCT customer_id) FROM sales;
```

DS検定では、**一覧を出すのか、件数を出すのか**を区別します。

---

## どんな場面で使う？
`COUNT(DISTINCT)` は、重複を除いた数を知りたい場面でよく使います。

- ユニークユーザー数（UU）
- 商品の種類数
- 購入した顧客数
- 利用された店舗数
- アクセスした端末の種類数
- アンケート回答者数

一方で、総件数や回数を知りたい場合に `COUNT(DISTINCT)` を使うと、意味が変わってしまいます。

たとえば「購入回数」を知りたいなら `COUNT(*)` が適切です。  
「購入した顧客数」を知りたいなら `COUNT(DISTINCT customer_id)` が適切です。

---

## DS検定ひっかけポイント

### よくある誤り1：COUNTとCOUNT DISTINCTを同じと考える
`COUNT(*)` は行数を数えます。

`COUNT(DISTINCT 列名)` は、指定列の重複を除いた値の数を数えます。

両者は同じではありません。

### よくある誤り2：NULLも1種類として数える
`COUNT(DISTINCT 列名)` はNULLを数えません。

NULLが複数行あっても、NULLを1種類としてカウントするわけではありません。

### よくある誤り3：総件数とユニーク数を混同する
アクセスログで `user_id` が同じ人が10回アクセスした場合、行数は10件ですが、ユニークユーザー数は1人です。

総件数とユニーク数は別の指標です。

### よくある誤り4：SELECT DISTINCTとCOUNT(DISTINCT)を混同する
`SELECT DISTINCT` は重複を除いた一覧を返します。

`COUNT(DISTINCT)` は重複を除いた件数を返します。

### 選択肢の判断基準
- 「全行数」→ `COUNT(*)`
- 「NULL以外の件数」→ `COUNT(列名)`
- 「重複を除いた件数」→ `COUNT(DISTINCT 列名)`
- 「値の一覧」→ `SELECT DISTINCT 列名`
- 「グループごとのユニーク数」→ `GROUP BY` と `COUNT(DISTINCT)`

---

## 確認問題（DS検定対策）

**問1**　次の `customer_id` 列について、`COUNT(DISTINCT customer_id)` の結果として正しいものはどれか。

| customer_id |
|---|
| A |
| A |
| B |
| NULL |
| C |
| C |

- ア. 6
- イ. 5
- ウ. 4
- エ. 3

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：エ**

### 解説
`COUNT(DISTINCT customer_id)` は、重複を除いた非NULLの値を数えます。

この列に含まれる非NULLのユニーク値は、`A`、`B`、`C` の3種類です。

- `A` は2回出ていますが、1種類として数えます。
- `C` も2回出ていますが、1種類として数えます。
- NULLは数えません。

したがって、答えは `3` です。

</details>

**問2**　商品ごとに `COUNT(DISTINCT customer_id)` を求め、その結果を合計した値について、正しい説明はどれか。

- ア. 全体のユニーク顧客数と必ず一致する
- イ. 同じ顧客が複数の商品を購入していると、全体のユニーク顧客数より大きくなることがある
- ウ. NULLの顧客が1種類として数えられる
- エ. 合計は `COUNT(*)` と必ず一致する

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- ア：グループをまたいで現れる顧客は各グループで数えられるため、合計は全体のユニーク数と一致するとは限りません。
- イ：同じ顧客が複数のグループに現れると、その顧客はグループの数だけ数えられ、合計が全体のユニーク顧客数より大きくなります。
- ウ：`COUNT(DISTINCT customer_id)` はNULLを数えません。
- エ：重複が除かれるため、行数である `COUNT(*)` と一致するとは限りません。

</details>

## まとめ（試験直前用）
- `COUNT(DISTINCT 列名)` は、重複を除いたユニークな値の件数を数える
- `COUNT(*)` は行数を数える
- `COUNT(列名)` は指定列がNULLでない行数を数える
- `COUNT(DISTINCT 列名)` はNULLを数えない
- `SELECT DISTINCT` は一覧、`COUNT(DISTINCT)` は件数
- `GROUP BY` と組み合わせると、グループごとのユニーク数を求められる
- 総件数かユニーク数かを見分けるのがDS検定のポイント
- グループごとのユニーク数の合計は、全体のユニーク数と一致するとは限らない
- 複数列の組み合わせは、サブクエリで `SELECT DISTINCT` してから `COUNT(*)` する書き方がデータベースに依存しない

## 公式情報・参考リンク

- [PostgreSQL公式ドキュメント：集約式（Value Expressions）](https://www.postgresql.org/docs/18/sql-expressions.html)
  - `count(distinct 列)` がNULLでない値の種類数を返すことなど、集約関数とNULLの扱いを確認できます。
- [MySQL公式ドキュメント：集約関数の説明（COUNT(DISTINCT)）](https://dev.mysql.com/doc/refman/8.0/en/aggregate-functions.html#function_count-distinct)
  - 複数式を指定した場合に、NULLを含まない組み合わせの数を返すことが明記されています。複数列の書き方はデータベースごとに異なるため、利用するデータベースの公式ドキュメントも確認してください。

{% include ds_article_footer.html %}

