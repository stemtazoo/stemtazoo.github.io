---
layout: page
title: データベース正規化とは？第1〜第3正規形と更新時異状を理解する【基本情報技術者試験】
description: データベース正規化を、冗長性と更新時異状を防ぐ考え方として整理し、第1正規形、第2正規形、第3正規形、部分関数従属、推移的関数従属、FE試験で表を正規化する手順を解説します。
permalink: /fe/database-normalization/
tags: [fe, fe-technology, database]
fe_section: テクノロジ系
fe_subsection: データベース
fe_order: 165
date: 2026-07-02
last_modified_at: 2026-12-10
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/database-normalization.png
  width: 1200
  height: 630
  alt: "顧客情報を抜粋した注文表の分割前と分割後の比較。顧客C01の名前の更新が3か所から顧客表の1か所になり、顧客番号は表をつなぐキーとして残る。"
---

## まず結論

データベース正規化とは、**論理的なデータ構造を設計する際に、不要な重複や矛盾を減らし、データの整合性と一貫性を保つために、表を適切に分ける技法**です。

<figure style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/database-normalization-mobile.png" width="1024" height="1536">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/database-normalization.png" width="1200" height="630" alt="顧客情報を抜粋した注文表の分割前と分割後の比較。顧客C01の名前の更新が3か所から顧客表の1か所になり、顧客番号は表をつなぐキーとして残る。" style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
</figure>

FE試験では、まず第3正規形までを判断できれば十分です。

- **第1正規形**：1つのセルに1つの値
- **第2正規形**：複合主キーの一部だけで決まる項目を分ける
- **第3正規形**：主キー以外を経由して決まる項目を分ける

> **正規化の目的は、データの整合性を保つことです。レコードを短くすることや、アクセス速度・格納効率を向上させること自体が主目的ではありません。**

このページでは、**表構造を第1〜第3正規形へ整理する設計**を中心に扱います。正規化した表をSQLで集計する基本は[SQLの集計関数](/fe/sql-aggregate-functions/)、更新処理を安全にまとめる考え方は[トランザクション](/fe/transaction/)で確認できます。

## 直感的な説明

次の注文表を考えます。

| 注文番号 | 顧客番号 | 顧客名 | 商品番号 | 商品名 |
|---|---|---|---|---|
| 1 | C01 | 山田商事 | P01 | 商品A |
| 2 | C01 | 山田商事 | P02 | 商品B |
| 3 | C01 | 山田商事 | P03 | 商品C |

顧客名や商品名が何度も保存されています。

顧客名が変わったとき、すべての行を直さなければなりません。1行だけ更新し忘れると、同じ顧客番号なのに顧客名が異なる状態になります。

そこで、注文表・顧客表・商品表へ分けます。

```text
注文表：注文番号、顧客番号、商品番号
顧客表：顧客番号、顧客名
商品表：商品番号、商品名
```

こうすれば、顧客名は顧客表の1か所だけ更新すれば済みます。

ここで、**顧客番号は注文表から消しません**。

顧客番号は、分けた注文表と顧客表をつなぐために必要だからです。

```text
注文表.顧客番号
        ↓
顧客表.顧客番号
```

FE試験では、**「別表へ移す情報」と「表同士をつなぐキー」を区別する**ことが重要です。


### 触って覚える：更新異状と正規化後の違い

**顧客C01の名前を変更するとき、何行の修正が必要でしょうか？** まず「未正規化の注文表」で1行だけ変更し、同じ顧客番号なのに名前が食い違う状態を確認します。その後「正規化した表」に切り替え、顧客表の1か所だけを変更してみましょう。

この例は、注文番号が主キーで、**顧客番号 → 顧客名**、**商品番号 → 商品名**が成立するデータを使用します。注文表に顧客番号と商品番号を残して、顧客名・商品名をそれぞれ別表で管理する構造です。ここでは**更新異状**を中心に扱い、複合主キーによる第2正規化の操作までは再現しません。

<div class="fe-normalization-demo" id="fe-normalization-demo">
  <fieldset class="fe-normalization-demo__modes">
    <legend>表の構造を選ぶ</legend>
    <label><input type="radio" name="fe-norm-mode" value="flat" checked>分割前：注文表に顧客名も保存</label>
    <label><input type="radio" name="fe-norm-mode" value="normalized">分割後：顧客表と商品表へ分離</label>
  </fieldset>
  <p class="fe-normalization-demo__step" id="fe-norm-tip">予想：C01の顧客名を変更するには、何行を修正する必要がある？</p>
  <div class="fe-normalization-demo__buttons">
    <button type="button" id="fe-norm-update-one">C01の名前を1行だけ変更</button>
    <button type="button" id="fe-norm-update-all">C01の名前をすべて変更</button>
    <button type="button" id="fe-norm-reset">初期状態へ戻す</button>
  </div>
  <p id="fe-norm-feedback" role="status" aria-live="polite">初期状態：同じ顧客番号は同じ名前です。</p>
  <div class="fe-normalization-demo__scroll">
    <table>
      <caption id="fe-norm-orders-caption">注文表（分割前）</caption>
      <thead><tr id="fe-norm-orders-head"></tr></thead>
      <tbody id="fe-norm-orders-body"></tbody>
    </table>
  </div>
  <div id="fe-norm-dimensions" class="fe-normalization-demo__dimensions" hidden>
    <div class="fe-normalization-demo__scroll">
      <table>
        <caption>顧客表：顧客番号が主キー</caption>
        <thead><tr><th scope="col">顧客番号</th><th scope="col">顧客名</th></tr></thead>
        <tbody id="fe-norm-customers"></tbody>
      </table>
    </div>
    <div class="fe-normalization-demo__scroll">
      <table>
        <caption>商品表：商品番号が主キー</caption>
        <thead><tr><th scope="col">商品番号</th><th scope="col">商品名</th></tr></thead>
        <tbody id="fe-norm-products"></tbody>
      </table>
    </div>
  </div>
  <p id="fe-norm-check" class="fe-normalization-demo__check" aria-live="polite">整合性：一致しています。</p>
  <p class="fe-normalization-demo__note">「1行だけ変更」は分割前の<strong>更新漏れを意図的に再現する操作</strong>です。分割後は顧客表の該当1行を変更し、注文表の顧客番号で参照します。既存の注文が指す顧客名もすべて新しい値になります。実際のDBMSのSQL実行や制約の自動検証を行うものではありません。</p>
</div>
<noscript><p>JavaScriptを使わない場合：分割前の注文表にC01が3行あれば、1行だけ名前を変更すると「山田商事」と「山田工業」が混在します。分割後は顧客表でC01の名前を1か所変更し、注文表には顧客番号だけを保存します。</p></noscript>

<style>
.fe-normalization-demo{border:1px solid #94a3b8;border-radius:12px;padding:1rem;margin:1.2rem 0}
.fe-normalization-demo__modes{display:flex;flex-direction:column;gap:.5rem;border:1px solid #94a3b8;border-radius:8px;padding:.7rem}
.fe-normalization-demo__modes legend{font-weight:700}
.fe-normalization-demo__buttons{display:flex;gap:.5rem;flex-wrap:wrap;margin:.8rem 0}
.fe-normalization-demo button{padding:.55rem .75rem;border:1px solid #64748b;background:#e2e8f0;color:#172033;border-radius:6px;cursor:pointer}
.fe-normalization-demo__scroll{overflow-x:auto;max-width:100%;margin:.8rem 0}
.fe-normalization-demo table{width:100%;min-width:430px;border-collapse:collapse}
.fe-normalization-demo th,.fe-normalization-demo td{border:1px solid #94a3b8;padding:.45rem;text-align:left}
.fe-normalization-demo td.is-changed{background:#fef3c7;color:#78350f;font-weight:700}
.fe-normalization-demo__dimensions{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.6rem}
.fe-normalization-demo__dimensions[hidden]{display:none}
.fe-normalization-demo__step{font-weight:700}
.fe-normalization-demo__check{padding:.6rem;border-left:4px solid #64748b;background:rgba(100,116,139,.08)}
.fe-normalization-demo__check[data-state="ok"]{border-color:#15803d;background:#dcfce7;color:#14532d;font-weight:700}
.fe-normalization-demo__check[data-state="error"]{border-color:#b91c1c;background:#fee2e2;color:#7f1d1d;font-weight:700}
.fe-normalization-demo__note{font-size:.9rem}
.fe-normalization-demo :focus-visible{outline:3px solid #2563eb;outline-offset:2px}
@media(max-width:650px){.fe-normalization-demo{padding:.65rem}.fe-normalization-demo__dimensions{grid-template-columns:1fr}.fe-normalization-demo__buttons button{flex:1 1 45%}}
</style>
<script>
(function(){
  "use strict";
  const root=document.getElementById("fe-normalization-demo");if(!root)return;
  const $=id=>root.querySelector("#"+id);
  const original=[
    {order:1,customer:"C01",name:"山田商事",product:"P01",productName:"商品A"},
    {order:2,customer:"C01",name:"山田商事",product:"P02",productName:"商品B"},
    {order:3,customer:"C01",name:"山田商事",product:"P03",productName:"商品C"},
    {order:4,customer:"C02",name:"田中商店",product:"P01",productName:"商品A"}
  ];
  let flat=[],customerName="山田商事";
  function mode(){return root.querySelector('input[name="fe-norm-mode"]:checked').value;}
  function reset(){
    flat=original.map(row=>({...row}));customerName="山田商事";
    $("fe-norm-feedback").textContent="初期状態：C01の名前は全行で一致しています。";
    render();
  }
  function makeRow(values,highlightIndex){
    const tr=document.createElement("tr");
    values.forEach((value,i)=>{
      const td=document.createElement("td");td.textContent=String(value);
      if(i===highlightIndex)td.className="is-changed";
      tr.appendChild(td);
    });
    return tr;
  }
  function render(){
    const normalized=mode()==="normalized";
    $("fe-norm-dimensions").hidden=!normalized;
    $("fe-norm-orders-caption").textContent=normalized?"注文表：顧客番号・商品番号で各表を参照":"注文表（分割前）：顧客名・商品名が重複";
    const head=$("fe-norm-orders-head");head.replaceChildren();
    const headers=normalized?["注文番号（主キー）","顧客番号（外部キー）","商品番号（外部キー）"]:["注文番号（主キー）","顧客番号","顧客名","商品番号","商品名"];
    headers.forEach(label=>{const th=document.createElement("th");th.scope="col";th.textContent=label;head.appendChild(th)});
    const body=$("fe-norm-orders-body");body.replaceChildren();
    original.forEach((row,i)=>{
      const source=flat[i],values=normalized?[row.order,row.customer,row.product]:[row.order,row.customer,source.name,row.product,source.productName];
      body.appendChild(makeRow(values,!normalized&&source.name!==row.name?2:-1));
    });
    const customers=$("fe-norm-customers");customers.replaceChildren();
    customers.appendChild(makeRow(["C01",customerName],customerName!=="山田商事"?1:-1));
    customers.appendChild(makeRow(["C02","田中商店"],-1));
    const products=$("fe-norm-products");products.replaceChildren();
    [["P01","商品A"],["P02","商品B"],["P03","商品C"]].forEach(row=>products.appendChild(makeRow(row,-1)));
    const names=new Set(flat.filter(r=>r.customer==="C01").map(r=>r.name));
    const inconsistent=!normalized&&names.size>1;
    $("fe-norm-check").dataset.state=inconsistent?"error":"ok";
    $("fe-norm-check").textContent=inconsistent?"不整合あり：同じC01に異なる顧客名が混在しています。":normalized?"整合性OK：C01の顧客名は顧客表の1か所で管理しています。":"整合性OK：C01の顧客名は全行で一致しています。";
    $("fe-norm-tip").textContent=normalized?"C01の名前を変えるには、顧客表の1行だけ更新すればよい。":"C01は3行に重複しています。1行だけ更新するとどうなる？";
    $("fe-norm-update-one").textContent=normalized?"顧客表のC01を更新":"C01の名前を1行だけ変更";
    $("fe-norm-update-all").hidden=normalized;
  }
  $("fe-norm-update-one").addEventListener("click",()=>{
    if(mode()==="normalized"){
      customerName="山田工業";
      $("fe-norm-feedback").textContent="顧客表のC01を1行更新。注文表の3件から参照する名前がすべて変わります。";
    }else{
      flat[0].name="山田工業";
      $("fe-norm-feedback").textContent="注文1だけ更新しました。同じC01の他の注文には旧名が残り、更新異状が発生します。";
    }
    render();
  });
  $("fe-norm-update-all").addEventListener("click",()=>{
    flat.filter(row=>row.customer==="C01").forEach(row=>row.name="山田工業");
    $("fe-norm-feedback").textContent="C01の3行をすべて変更。整合性は戻りますが、同じ情報を3回更新する必要がありました。";
    render();
  });
  root.querySelectorAll('input[name="fe-norm-mode"]').forEach(r=>r.addEventListener("change",reset));
  $("fe-norm-reset").addEventListener("click",reset);
  reset();
})();
</script>

## 定義・仕組み

正規化の中心は、**一つの事実を一つの場所で管理すること**です。

正規化によって、次の更新時異状を減らせます。

| 異状 | 内容 |
|---|---|
| 更新異状 | 同じ情報を複数箇所で直す必要があり、更新漏れで不整合が起きる |
| 挿入異状 | 別の情報がないと、登録したい情報を追加できない |
| 削除異状 | 行を削除すると、残したい情報まで失われる |

### 第1正規形

**1つの項目に1つの値だけを入れる**状態です。

```text
電話番号：090-xxxx、080-xxxx
```

のように1セルへ複数値が入っている場合は、第1正規形ではありません。

判断ワードは、繰返し項目・複数値・原子値・1セル1値です。

### 第2正規形

**複合主キーの一部だけに依存する属性を分離**します。

主キーが、

```text
注文番号 + 商品番号
```

で、商品名が商品番号だけで決まるなら、次の関係があります。

```text
商品番号 → 商品名
```

これを部分関数従属といいます。商品番号と商品名を商品表へ分けることで、第2正規形になります。

### 第3正規形

**主キー以外の属性を経由して決まる属性を分離**します。

```text
社員番号 → 部門番号 → 部門名
```

部門名は、社員番号から直接ではなく、部門番号を経由して決まっています。これを推移的関数従属といいます。

部門番号と部門名を部門表へ分けることで、第3正規形になります。

このテーマは、基本情報技術者試験の「データベース」「データベース設計」と関係します。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)から確認できます。

## 科目Aでどう出る？

| 問題文・選択肢の表現 | 判断 |
|---|---|
| 1つのセルに複数の値がある | 第1正規形を疑う |
| 複合主キーの一部だけで属性が決まる | 第2正規形を疑う |
| 主キー以外の属性を経由して決まる | 第3正規形を疑う |
| 論理的なデータ構造を設計し、不要な重複や矛盾を防ぐ | 正規化の目的 |
| 検索性能のために重複を持たせる | 非正規化を疑う |

「第3正規形まで正規化する目的」を問われた場合は、次の流れで判断します。

```text
冗長性を減らす
↓
更新時異状を防ぐ
```

一方、次の説明は外します。

- アクセス効率を向上させるためのチューニングである
- レコードをできるだけ短く分割する
- 整合性制約を不要にする
- ロック待ちをなくす
- 格納効率の向上を主目的とする

### 正規化問題を解く順番

FE試験では、正規化後の表を選ぶ問題もあります。

このタイプは、いきなり完成形を考えるより、**第1正規形 → 第2正規形 → 第3正規形の順に、何によって項目が決まるかを確認する**と整理しやすくなります。

```text
① 繰返し項目を探す
② 1行を特定する主キーを決める
③ 複合主キーなら、片方だけで決まる項目を探す
④ 主キー以外の項目から決まる項目を探す
```

例えば、1枚の伝票に複数の商品が記録されるデータを考えます。

```text
伝票番号
日付
顧客コード
顧客名
住所
商品コード
単位
数量
単価
```

#### ① 繰返し項目をなくす

1枚の伝票に商品1、商品2、商品3……という繰返しがあるなら、まず商品ごとに行を分けます。

```text
伝票123 ─ 商品A
伝票123 ─ 商品B
伝票123 ─ 商品C
```

この時点では、同じ伝票番号を持つ行が複数あります。

そのため1行を特定するには、例えば次の複合主キーが必要です。

```text
伝票番号 + 商品コード
```

> 第1正規化では、**繰返しをなくした結果、主キーが何になるか**まで確認すると次へ進みやすくなります。

#### ② 複合主キーの一部だけで決まる項目を探す

次に、複合主キーの全部を使わなくても決まる項目を探します。

```text
伝票番号
  ↓
日付
顧客コード
顧客名
住所
```

```text
商品コード
  ↓
単位
単価
```

このように、複合主キーの片方だけで決まる項目があります。

これが**部分関数従属**です。

第2正規化では、これらを別表へ分けます。

```text
伝票表
伝票番号｜日付｜顧客コード｜顧客名｜住所

明細表
伝票番号｜商品コード｜数量

商品表
商品コード｜単位｜単価
```

ここでの判断は、

> **「主キーが2項目なら、片方だけで決まるものはないか？」**

です。

#### ③ 主キー以外から決まる項目を探す

第2正規化後の伝票表をもう一度見ます。

```text
伝票番号
  ↓
顧客コード
  ↓
顧客名・住所
```

顧客名と住所は、伝票番号そのものではなく、**顧客コードによって決まる情報**です。

つまり、主キー以外の項目を経由して値が決まっています。

これが**推移的関数従属**です。

そこで第3正規化では、顧客情報も別表へ分けます。

```text
伝票表
伝票番号｜日付｜顧客コード

顧客表
顧客コード｜顧客名｜住所

明細表
伝票番号｜商品コード｜数量

商品表
商品コード｜単位｜単価
```

試験では、第2正規形と第3正規形を次のように切り分けます。

```text
第2正規形
→ 主キーの「一部」で決まるものを探す

第3正規形
→ 主キー「以外」から決まるものを探す
```

「何表に分ければよいか」を暗記するより、**矢印で「Aが決まればBも決まる」と書いてみる**方が、別の表が出題されても対応しやすくなります。

### 推移的関数従属は「矢印を2本つなぐ」

推移的関数従属を選択肢から見つける問題では、**右辺の属性を次の左辺としてつなげられるか**を見ると判断しやすくなります。

例えば、

```text
注文コード → 顧客コード
顧客コード → 顧客住所
```

が成り立つなら、

```text
注文コード → 顧客コード → 顧客住所
```

とたどれるため、

```text
注文コード → 顧客住所
```

が推移的に成り立ちます。

試験では、次の順番で確認します。

```text
① A → B を探す
② B → C を探す
③ 両方あれば A → C が推移的に成立
```

逆に、途中の矢印が1本でもなければ、推移的関数従属とは判断できません。

```text
A → B
C → D
```

のように、つながらない矢印を無理に結び付けないことが重要です。

> **矢印は、問題文に示された関数従属だけを使ってつなぐ。**

### 第3正規化で「両方の表に残す属性」を選ぶ

正規化問題では、表を分けたあとに**どの属性を両方の表に残すか**を問われることがあります。

例えば、次のような受注データを考えます。

```text
受注表
注文番号
注文年月日
顧客ID
顧客名
顧客住所
品目
数量
送付先
支払方法
受注金額
```

注文番号が主キーで、次の関係があるとします。

```text
注文番号 → 顧客ID → 顧客名・顧客住所
```

顧客名と顧客住所は、注文番号ではなく顧客IDによって決まっています。

そこで、第3正規化では顧客情報を別表へ分けます。

```text
注文表
注文番号｜注文年月日｜顧客ID｜品目｜数量｜送付先｜支払方法｜受注金額

顧客表
顧客ID｜顧客名｜顧客住所
```

ここで重要なのは、**顧客IDは注文表にも残す**ことです。

顧客IDまで注文表から消してしまうと、どの注文がどの顧客のものか分からなくなります。

```text
注文表.顧客ID
        ↓
顧客表.顧客ID
```

顧客表では顧客IDが**主キー**になり、注文表では顧客表を参照する**外部キー**になります。

試験では、次のように考えると選択肢を切りやすくなります。

```text
顧客名・顧客住所
→ 重複を減らすため顧客表へ移す

顧客ID
→ 表同士をつなぐため両方に残す
```

> **Keep the key that links the tables.**  
> 表同士をつなぐキーは残す。

「分離する情報」と「関連付けるキー」は役割が違う、と整理しておきましょう。

### 関数従属図から表を選ぶときの判断手順

問題によっては、項目同士の関係が矢印で示され、正規化後の表の組合せを選ぶ形式があります。

このときは、矢印の数ではなく、**矢印の出発点が主キーのどこにあるか**を見ます。

例えば、主キーが `(A, B)` で、次の関係だけが示されているとします。

```text
B → F
```

`F` は複合主キー全体 `(A, B)` ではなく、主キーの一部 `B` だけで決まります。

```text
(A, B) が主キー
   ↓
B だけで F が決まる
   ↓
部分関数従属
   ↓
第2正規化で分離
```

したがって、表は次のように分けます。

```text
(A, B, C, D, E)
(B, F)
```

ここで重要なのは、**「第3正規形まで正規化する」と書かれていても、必ず3回表を分けるわけではない**ことです。

第2正規化で部分関数従属を取り除いたあと、

```text
C → D
D → E
```

のような「主キー以外の項目から別の項目が決まる関係」がなければ、その時点で第3正規形の条件も満たします。

試験中は、次の順番で確認すると判断しやすくなります。

```text
① 主キーを確認する
② 矢印の出発点を見る
③ 主キーの一部から出ている → 第2正規化
④ 主キー以外から出ている → 第3正規化
⑤ 示されていない依存関係を勝手に追加しない
```

## どんな場面で使う？

- 顧客情報や商品情報を一元管理する
- 注文データの重複を減らす
- 更新漏れによる不整合を防ぐ
- データベース設計を見直す

正規化は、データの整合性を保ちやすくするための設計です。

## よくある誤解・混同

### 正規化すると必ず高速になる

表を分けると結合処理が増えるため、読取り性能が下がる場合もあります。

検索を速くする仕組みとの違いまで整理したい場合は、[インデックスとは？検索を速くするデータベースの索引](/fe/database-index/)も確認すると、役割を切り分けやすくなります。

### 表を多く分けるほどよい

必要以上に分けることが目的ではありません。重複や更新時異状を防ぐために分けます。

### 別表に移す情報は、元の表から全部消す

顧客名や顧客住所のような重複情報は別表へ移しますが、**顧客IDのように表同士をつなぐキーは元の表にも残します**。

```text
顧客名・顧客住所 → 顧客表へ移す
顧客ID             → 顧客表と注文表の両方に残す
```

「別表へ移す」と「元の表から完全に消す」は同じ意味ではありません。

### 第2正規形は主キーが1項目でも必ず問題になる

部分関数従属は、複合主キーの一部だけに依存する関係です。主キーが1項目なら、この形の部分関数従属は発生しません。

### 推移的関数従属で、示されていない矢印を補ってしまう

選択肢にそれらしい項目が並んでいても、問題文に

```text
A → B
B → C
```

の両方が示されていなければ、A → C を推移的に導くことはできません。

例えば、

```text
商品コード → 仕入先コード
```

があっても、

```text
仕入先コード → 商品販売価格
```

が示されていなければ、

```text
商品コード → 仕入先コード → 商品販売価格
```

とは判断しません。

### 第2正規形と第3正規形が混ざる

迷ったら「何が決定元か」を見ます。

```text
複合主キーの一部 → 第2正規形
主キーではない項目 → 第3正規形
```

例えば、

```text
商品コード → 単価
```

が複合主キーの一部なら第2正規形の話です。

一方、

```text
顧客コード → 顧客名
```

のように主キー以外の項目から決まるなら、第3正規形で分けます。

### 正規化と非正規化は反対なので、非正規化は誤り

非正規化は、性能上の理由などで意図的に重複を持たせる設計です。目的と影響を理解して行います。

正規化によって更新・追加・削除時の不整合がなぜ減るのかまで確認したい場合は、[SG：正規化とは？データの重複を減らして整合性を保つ考え方](/sg/database-normalization/)も参考になります。

## 原典で確認する

正規化の理論的な出発点も、E. F. Coddによる関係モデルの研究にあります。1970年の論文では、関係をより単純な形にするnormalizationの考え方が扱われています。

- [IBM Research：A Relational Model of Data for Large Shared Data Banks](https://research.ibm.com/publications/a-relational-model-of-data-for-large-shared-data-banks)
- [DOI：10.1145/362384.362685](https://doi.org/10.1145/362384.362685)

ただし、現在学ぶ第1・第2・第3正規形などの体系を1970年論文だけですべて説明できるわけではありません。

FE試験では歴史を暗記するより、**部分関数従属・推移的関数従属を見て、どの正規形まで進んでいるかを判断する**ことを優先します。

## まとめ（試験直前用）

- 正規化は論理データ設計の技法であり、不要な重複や矛盾を減らして整合性・一貫性を保つことが目的
- 第1正規形は繰返しをなくし、1セル1値にする
- 第2正規形は複合主キーの一部だけで決まる項目を分離する
- 第3正規形は主キー以外の項目から決まる項目を分離する
- 表問題では「繰返し → 主キー → 主キーの一部 → 主キー以外」の順で確認する
- 第3正規化で表を分けても、**表同士をつなぐIDは両方に残す**
- 関数従属図では、矢印の出発点が「主キーの一部」か「主キー以外」かを見る
- 推移的関数従属は **A → B、B → C** と矢印がつながるかを見る
- 問題文にない関数従属を勝手に補わない
- 正規化しても必ず高速になるわけではない

{% include fe_article_footer.html %}