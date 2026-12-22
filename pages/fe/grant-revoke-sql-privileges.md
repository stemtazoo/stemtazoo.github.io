---
layout: page
title: GRANT文とREVOKE文とは？SQLの権限付与・取消しを整理【基本情報技術者試験】
description: SQLのGRANT文とREVOKE文について、SELECT・INSERT・UPDATE・DELETEとの違い、ユーザーやロールへの権限付与・取消し、基本情報技術者試験での見分け方を初心者向けに整理します。
permalink: /fe/grant-revoke-sql-privileges/
tags: [fe, fe-technology, database, sql, security]
fe_section: テクノロジ系
fe_subsection: データベース
fe_order: 40
date: 2026-09-15
last_modified_at: 2026-12-22
---

## まず結論

SQLで、**特定のユーザーやロールに表などを操作する権限を与える**ときに使うのが `GRANT` 文です。

逆に、**与えた権限を取り消す**ときに使うのが `REVOKE` 文です。

基本情報技術者試験では、まず次のように切り分けると判断しやすくなります。

```text
データを実際に更新する
→ UPDATE

更新してよい権限を与える
→ GRANT UPDATE

与えた更新権限を取り消す
→ REVOKE UPDATE
```

特に重要なのは、**操作そのものを行うSQLと、その操作を許可するSQLを混同しないこと**です。

## 直感的な説明

データベースを「共有の書類棚」と考えてみます。

`SELECT` や `UPDATE` は、実際に書類を読んだり書き換えたりする操作です。

一方、`GRANT` は、管理者が利用者に対して、

- この表は読んでよい
- この表は更新してよい
- この表には追加してよい

と、**操作する許可を与える**ための命令です。

つまり、

```text
UPDATE
→ 書き換える

GRANT UPDATE
→ 書き換えてよいと許可する
```

という違いです。

## 定義・仕組み

### GRANT文

`GRANT` は、ユーザーやロールにデータベースオブジェクトへの権限を付与するときに使います。

基本形は次のように考えます。

```sql
GRANT 権限
ON オブジェクト
TO ユーザーまたはロール;
```

たとえば、利用者 `user_a` に `employees` 表を更新する権限を与えるなら、概念的には次の形です。

```sql
GRANT UPDATE
ON employees
TO user_a;
```

### GRANT文の使い方：何を・どの表に・誰に

構文は、次の3つの項目に分けて読むと理解しやすくなります。

- `GRANT UPDATE`：何を許可するか（更新）
- `ON employees`：どの表に対する権限か（従業員表）
- `TO user_a`：誰に許可するか（利用者A）

次の例では、表と利用者が既に存在し、実行者には権限を付与できる権限があるものとします。まずはそれぞれ独立した例として読みましょう。

#### 1つの権限を与える

```sql
GRANT SELECT ON employees TO user_a;
GRANT INSERT ON employees TO user_a;
GRANT UPDATE ON employees TO user_a;
GRANT DELETE ON employees TO user_a;
```

上から順に、閲覧、行の追加、値の更新、行の削除を許可します。例えば `GRANT SELECT` を実行しても検索結果が表示されるわけではありません。利用者がその後に `SELECT` 文を実行できるようにする命令です。

#### 複数の権限をまとめて与える

```sql
GRANT SELECT, INSERT
ON employees
TO user_a;
```

閲覧と追加の2つの権限を一度に付与します。この命令だけでは更新や削除の権限は付与されません。

`ALL PRIVILEGES` を指定すると対象オブジェクトについて付与可能なすべての権限をまとめて指定できます。ただし、必要のない権限まで与えないよう、通常は必要な権限だけを選ぶことが重要です。

#### WITH GRANT OPTION：ほかの利用者にも権限を与えられる

```sql
GRANT SELECT ON employees
TO user_a WITH GRANT OPTION;
```

通常の権限付与では利用者A自身が表を参照できます。さらに `WITH GRANT OPTION` を指定すると、利用者Aはその参照権限を別の利用者にも付与できます。

- 通常の GRANT：管理者 → A（参照できる）
- WITH GRANT OPTION：管理者 → A → B（AがBにも参照権限を付与できる）

自分が操作できることと、その操作を他人に許可できることは別の権限です。

### REVOKE文

`REVOKE` は、付与済みの権限を取り消すときに使います。

```sql
REVOKE 権限
ON オブジェクト
FROM ユーザーまたはロール;
```

たとえば、更新権限を取り消すなら次のように考えます。

```sql
REVOKE UPDATE
ON employees
FROM user_a;
```

### よく使う権限

試験では、細かなDBMSごとの差より、次の基本的な操作との対応を押さえる方が重要です。

| 権限 | できること |
|---|---|
| SELECT | データを読む |
| INSERT | データを追加する |
| UPDATE | データを変更する |
| DELETE | データを削除する |

これらの操作を**許可する**ときに `GRANT` を組み合わせます。

```text
読む権限を与える
→ GRANT SELECT

追加する権限を与える
→ GRANT INSERT

更新する権限を与える
→ GRANT UPDATE

削除する権限を与える
→ GRANT DELETE
```

### GRANTとREVOKEを続けて使う例

入力担当者に閲覧・追加を許可した後、閲覧だけの担当になった場合を考えます。

```sql
GRANT SELECT, INSERT
ON employees TO user_a;

REVOKE INSERT
ON employees FROM user_a;
```

- 付与前：閲覧も追加も不可
- GRANT後：閲覧と追加が可能
- REVOKE後：閲覧は可能、追加は不可

REVOKEは権限を取り消す命令であり、過去に追加した行を削除する命令ではありません。構文では、付与先を指定する `TO` と取消し対象を指定する `FROM` を区別しましょう。

ここでは他のロールなどから権限を得ていない場合を想定しています。実際のDBMSでは別のロールや全員向けの権限が残っていると、直接付与した権限を取り消しても操作できる場合があります。SQLの細かな構文や権限体系はDBMSによって異なります。

参考：[PostgreSQL公式マニュアル：GRANT](https://www.postgresql.org/docs/current/sql-grant.html)、[REVOKE](https://www.postgresql.org/docs/current/sql-revoke.html)（表の権限、再付与の例）。

### 触って覚える：権限の付与・取消し

見るポイント：ボタンを押して、利用者Aが行える操作とSQL文がどのように変わるか確認しましょう。最初は閲覧のみ可能です。ほかの経路からの権限付与はないと仮定した学習用モデルであり、実際のデータベースには接続しません。

{% include study_demo_assets.html %}

<div id="fe-grant-demo" class="study-demo" hidden>
  <p><strong>対象：</strong> employees 表 / user_a</p>
  <div class="fe-grant-controls">
    <button type="button" data-priv="SELECT">SELECT：許可済み（取消す）</button>
    <button type="button" data-priv="INSERT">INSERT：未許可（付与する）</button>
    <button type="button" data-priv="UPDATE">UPDATE：未許可（付与する）</button>
    <button type="button" data-priv="DELETE">DELETE：未許可（付与する）</button>
  </div>
  <p><strong>直前のSQL</strong></p>
  <pre class="fe-grant-sql"><code id="fe-grant-sql">初期状態（SELECTのみ許可）</code></pre>
  <p id="fe-grant-status" role="status" aria-live="polite">現在の許可：SELECT</p>
  <button type="button" id="fe-grant-reset">最初から</button>
</div>

<style>
#fe-grant-demo{margin:1rem 0;padding:12px;border:1px solid #94a3b8;border-radius:10px}
#fe-grant-demo .fe-grant-controls{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
#fe-grant-demo button{min-width:0;min-height:44px;padding:8px;border:1px solid #64748b;border-radius:6px;background:#f1f5f9;color:#172033;white-space:normal;overflow-wrap:anywhere;font:inherit;cursor:pointer}
#fe-grant-demo button[data-allowed="true"]{background:#dcfce7;border-color:#15803d;color:#14532d}
#fe-grant-demo button:focus-visible{outline:3px solid #2563eb;outline-offset:2px}
#fe-grant-demo .fe-grant-sql,#fe-grant-demo .fe-grant-sql code{white-space:pre-wrap;overflow-wrap:anywhere;max-width:100%}
@media(max-width:640px){#fe-grant-demo .fe-grant-controls{grid-template-columns:minmax(0,1fr)}}
</style>
<script>
(function(){
  "use strict";
  const root=document.getElementById("fe-grant-demo");
  if(!root)return;
  const buttons=Array.from(root.querySelectorAll("[data-priv]"));
  const sql=root.querySelector("#fe-grant-sql");
  const status=root.querySelector("#fe-grant-status");
  let allowed=new Set(["SELECT"]);
  function render(message){
    buttons.forEach(button=>{
      const p=button.dataset.priv,yes=allowed.has(p);
      button.dataset.allowed=String(yes);
      button.textContent=p+(yes?"：許可済み（取消す）":"：未許可（付与する）");
    });
    sql.textContent=message;
    status.textContent="現在の許可："+(buttons.map(b=>b.dataset.priv).filter(p=>allowed.has(p)).join("、")||"なし");
  }
  buttons.forEach(button=>button.addEventListener("click",()=>{
    const p=button.dataset.priv,yes=allowed.has(p);
    if(yes)allowed.delete(p);else allowed.add(p);
    render(yes?"REVOKE "+p+"\nON employees FROM user_a;":"GRANT "+p+"\nON employees TO user_a;");
  }));
  root.querySelector("#fe-grant-reset").addEventListener("click",()=>{
    allowed=new Set(["SELECT"]);render("初期状態（SELECTのみ許可）");
  });
  render("初期状態（SELECTのみ許可）");
  root.hidden=false;
})();
</script>

## 科目Aでどう出る？

科目Aでは、SQL文の役割を見分ける問題として出ることがあります。

### 判断軸1：実際に操作するのか、操作権限を与えるのか

まずここを切り分けます。

```text
表のデータを更新する
→ UPDATE

利用者に表を更新する権限を与える
→ GRANT UPDATE
```

「更新」という言葉だけを見て `UPDATE` を選ばないことがポイントです。

### 判断軸2：権限を与えるのか、取り消すのか

```text
許可する
→ GRANT

取り消す
→ REVOKE
```

この対比はそのまま覚えて大丈夫です。

### 判断軸3：制約と権限管理を混同しない

参照制約や整合性制約は、データの内容や表同士の関係を正しく保つためのものです。

一方、`GRANT` / `REVOKE` は、**誰が何をしてよいか**を管理します。

```text
データの正しさを守る
→ 制約

利用者の操作範囲を決める
→ GRANT / REVOKE
```

## どんな場面で使う？

データベースでは、全員に同じ権限を与えるとは限りません。

たとえば、

- 閲覧担当者はSELECTだけ
- 入力担当者はINSERTも可能
- 管理担当者はUPDATEやDELETEも可能

のように、役割に応じて権限を分けます。

これはセキュリティの基本である**最小権限の原則**にもつながります。

```text
必要な人に
必要な操作だけ
許可する
```

という考え方です。

## よくある誤解・混同

### UPDATE文で更新権限を与える

誤りです。

`UPDATE` は、実際にデータを書き換えるSQLです。

権限を与えるなら `GRANT UPDATE` と考えます。

### CREATE TABLEの参照制約で利用者を制限する

誤りです。

参照制約は、表同士の整合性を保つための仕組みです。

「誰が更新してよいか」という利用者の権限管理には使いません。

### GRANTは接続だけを許可する文である

誤りです。

`GRANT` は、DBMSや権限体系に応じて、表などのオブジェクトに対する操作権限を付与するために使われます。

### GRANTとREVOKEを逆に覚える

次の形で覚えると混同しにくいです。

```text
GRANT
→ 与える

REVOKE
→ 取り消す
```

## まとめ（試験直前用）

- `GRANT` は、ユーザーやロールに権限を与える
- `REVOKE` は、与えた権限を取り消す
- `UPDATE` は実際の更新、`GRANT UPDATE` は更新権限の付与
- `SELECT`・`INSERT`・`UPDATE`・`DELETE` は操作の種類
- 制約はデータの整合性、GRANT / REVOKE は利用者の権限管理
- 問題文に「特定の利用者だけ」「権限を与える」とあれば、まず `GRANT` を疑う

{% include fe_article_footer.html %}
