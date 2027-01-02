---
layout: page
title: LRUとは？FIFO・LFU・NRUとの違いとキャッシュ置換の判断方法【基本情報技術者試験】
description: LRUを、最後に参照されてから最も時間が経ったブロックを置き換える方式として整理し、FIFO・LFU・NRUとの違いと参照列の読み方を解説します。
permalink: /fe/lru/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/lru.png
  width: 1200
  height: 630
  alt: "満杯のキャッシュの最終参照時刻を比較し、A（09:18）、B（09:14）、C（09:11）、D（09:20）のうちCを置換対象とする図。"
tags: [fe, fe-technology, computer-architecture, cache-memory]
fe_section: テクノロジ系
fe_subsection: コンピュータ構成要素
fe_order: 85
date: 2026-08-02
last_modified_at: 2027-01-02
---

## まず結論

LRUとは、**最後に参照されてから最も長い時間が経過したデータを置き換える方式**です。

<picture>
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/lru.png"
       width="1200" height="630"
       alt="満杯のキャッシュの最終参照時刻を比較し、A（09:18）、B（09:14）、C（09:11）、D（09:20）のうちCを置換対象とする図。"
       loading="lazy"
       decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

LRUは、Least Recently Usedの略です。

基本情報技術者試験では、次の対応で切り分けます。

- 最後に参照されてから最も長い → **LRU**
- 参照回数が最も少ない → **LFU**
- 最初に読み込まれた → **FIFO**
- 最近使われていない → **NRU**

覚える一文はこれです。

> **LRUは最後に使ってから最も時間が経ったものを追い出す。**

[同じデータでLRU・FIFO・LFUの置換対象を比べる](#fe-lru-compare)と、方式によって判断に使う列がどう変わるか確認できます。

📌 **Instagramでも5枚のカルーセルで復習できます。**
[InstagramでLRUを復習する](https://www.instagram.com/p/DhqE09BjjY6/)

---

## 直感的な説明

机の上に、よく使う資料だけを置いていると考えます。

机がいっぱいの状態で、新しい資料を置きたいとします。

このとき、

- **最近使った資料**：また使う可能性が高いので残す。
- **長い間使っていない資料**：すぐには使わない可能性が高いので片付ける。

と考えます。

これがLRUです。

LRUは、「最近使われたものは、また近いうちに使われやすい」という考え方を利用しています。

## 定義・仕組み

### LRUの意味

LRUは、置換候補の中から、**最後に参照された時刻が最も古いもの**を選びます。

- 最後の参照が新しい → 残す
- 最後の参照が古い → 置換候補

ここで重要なのは、読み込まれた時刻ではなく、**最後に使われた時刻**を見ることです。

### キャッシュ置換とは

キャッシュメモリには容量の上限があります。

新しいブロックを読み込みたいのに空きがない場合、キャッシュ内の既存ブロックのどれかを置き換える必要があります。

その際、変更済みデータが主記憶にまだ反映されていなければ、必要に応じて書き戻します。**置換対象を選ぶことと、データを書き戻すことは別の判断**です。主記憶と同じ内容のブロックなら、必ず書き戻すわけではありません。

このとき、どのブロックを置き換えるかを決める方式を、キャッシュ置換方式といいます。

- キャッシュに空きがある → そのまま格納
- キャッシュに空きがない → 置換対象を選ぶ

仮想記憶でページ参照列を1件ずつ追う計算問題は、[LRUページ置換の手順](/fe/lru-page-replacement/) で詳しく説明しています。**LRUとFIFO・LFU・NRUの比較や、キャッシュ置換の考え方はこのページ**で確認できます。

### ページ置換との関係

LRUは、キャッシュメモリだけでなく、仮想記憶のページ置換でも使われる考え方です。

- キャッシュメモリ → ブロックを置き換える
- 仮想記憶 → ページを置き換える

対象は異なりますが、「最も長く使われていないものを追い出す」という判断は同じです。

### 時間的局所性

LRUは、時間的局所性を利用しています。

時間的局所性とは、**最近使ったデータは、近いうちに再び使われる可能性が高い**という性質です。

- 最近使った → また使う可能性が高い
- 長く使っていない → 当面使わない可能性が高い

LRUは、この性質を前提に置換対象を決めます。

このテーマは、基本情報技術者試験のキャッシュメモリや仮想記憶に関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

<table class="study-comparison study-comparison--stack" role="table" aria-label="置換方式と判断基準">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-lru-method-c0">方式</th><th role="columnheader" scope="col" id="fe-lru-method-c1">置換の判断に使うもの</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="fe-lru-method-r0" headers="fe-lru-method-c0">LRU</th><td role="cell" headers="fe-lru-method-r0 fe-lru-method-c1"><span class="study-comparison__label" aria-hidden="true">置換の判断に使うもの</span><strong>最後に参照した時刻</strong>が最も古い</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="fe-lru-method-r1" headers="fe-lru-method-c0">FIFO</th><td role="cell" headers="fe-lru-method-r1 fe-lru-method-c1"><span class="study-comparison__label" aria-hidden="true">置換の判断に使うもの</span><strong>読み込んだ順番</strong>が最も古い</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="fe-lru-method-r2" headers="fe-lru-method-c0">LFU</th><td role="cell" headers="fe-lru-method-r2 fe-lru-method-c1"><span class="study-comparison__label" aria-hidden="true">置換の判断に使うもの</span><strong>参照回数</strong>が最も少ない</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="fe-lru-method-r3" headers="fe-lru-method-c0">NRU</th><td role="cell" headers="fe-lru-method-r3 fe-lru-method-c1"><span class="study-comparison__label" aria-hidden="true">置換の判断に使うもの</span><strong>最近参照したかどうか</strong></td></tr>
  </tbody>
</table>



科目Aでは、LRUの説明として正しいものを選ぶ問題が出題されます。

### 表に複数の列があるとき：どの列を見る？

科目Aでは、同じキャッシュ状態に対して、**読み込んだ時刻・最後に参照した時刻・参照回数**がまとめて示される場合があります。まず、求める置換方式がどの列を使うかを決めましょう。

次は説明用の独自例です。キャッシュの4ブロックはすべて使用中で、新たなブロックを一つ読み込むため、どれかを置き換えるとします。時刻はすべて同日のものです。

### 触って覚える：置換方式によって見る列が変わる

満杯のキャッシュに新しいブロックEを入れるとします。「置換方式」でFIFO・LRU・LFUを切り替え、強調される列と置換対象を比べましょう。各方式は同じ置換前の状態で比較します。

<div id="fe-lru-compare">
  <label for="fe-lru-mode">置換方式</label>
  <select id="fe-lru-mode" disabled>
    <option value="LRU">LRU（最終参照時刻）</option>
    <option value="FIFO">FIFO（読込み時刻）</option>
    <option value="LFU">LFU（参照回数）</option>
  </select>
  <p id="fe-lru-criterion">見る列：最終参照時刻</p>
  <table class="fe-lru-table">
    <thead><tr><th scope="col">ブロック</th><th scope="col">読込み時刻</th><th scope="col" class="is-criterion">最終参照時刻</th><th scope="col">参照回数</th></tr></thead>
    <tbody>
      <tr><th scope="row">A</th><td>09:00</td><td class="is-criterion">09:18</td><td>8回</td></tr>
      <tr><th scope="row">B</th><td>09:05</td><td class="is-criterion">09:14</td><td>2回</td></tr>
      <tr class="is-target"><th scope="row">C</th><td>09:09</td><td class="is-criterion is-answer">09:11</td><td>5回</td></tr>
      <tr><th scope="row">D</th><td>09:12</td><td class="is-criterion">09:20</td><td>4回</td></tr>
    </tbody>
  </table>
  <div class="fe-lru-result" aria-live="polite">
    <strong id="fe-lru-result">置換対象：C</strong>
    <p id="fe-lru-reason">最終参照時刻09:11が最も古いためです。</p>
  </div>
  <figure class="fe-lru-flow">
    <svg viewBox="0 0 320 158" width="320" height="158" role="img" aria-labelledby="fe-lru-title fe-lru-desc">
      <title id="fe-lru-title">キャッシュの置換前と置換後</title>
      <desc id="fe-lru-desc">Cを取り除きEを格納する例。</desc>
      <g fill="#263746" font-size="14" text-anchor="middle">
        <text x="160" y="17" font-weight="700">置換前（満杯）</text>
        <text x="160" y="102" font-weight="700">置換後</text>
        <g data-lru-before="0"><rect x="8" y="25" width="70" height="32" rx="5" fill="#e2eefb" stroke="#527ba5" stroke-width="1"/><text x="43" y="46" font-weight="700">A</text></g>
        <g data-lru-after="0"><rect x="8" y="111" width="70" height="32" rx="5" fill="#e2eefb" stroke="#527ba5" stroke-width="1"/><text x="43" y="132" font-weight="700">A</text></g>
        <g data-lru-before="1"><rect x="86" y="25" width="70" height="32" rx="5" fill="#e2eefb" stroke="#527ba5" stroke-width="1"/><text x="121" y="46" font-weight="700">B</text></g>
        <g data-lru-after="1"><rect x="86" y="111" width="70" height="32" rx="5" fill="#e2eefb" stroke="#527ba5" stroke-width="1"/><text x="121" y="132" font-weight="700">B</text></g>
        <g data-lru-before="2"><rect x="164" y="25" width="70" height="32" rx="5" fill="#fbe5e2" stroke="#a43d36" stroke-width="2"/><text x="199" y="46" font-weight="700">C</text></g>
        <g data-lru-after="2"><rect x="164" y="111" width="70" height="32" rx="5" fill="#e2f2e9" stroke="#4c806d" stroke-width="2"/><text x="199" y="132" font-weight="700">E</text></g>
        <g data-lru-before="3"><rect x="242" y="25" width="70" height="32" rx="5" fill="#e2eefb" stroke="#527ba5" stroke-width="1"/><text x="277" y="46" font-weight="700">D</text></g>
        <g data-lru-after="3"><rect x="242" y="111" width="70" height="32" rx="5" fill="#e2eefb" stroke="#527ba5" stroke-width="1"/><text x="277" y="132" font-weight="700">D</text></g>
        <text x="160" y="79" id="fe-lru-transition">↓ Cを取り除きEを格納</text>
      </g>
    </svg>
    <figcaption>赤枠は置換対象、緑枠は新しく格納したブロックです。書戻し処理は省略しています。</figcaption>
  </figure>
</div>
<style>
#fe-lru-compare{border:1px solid #94a3b8;border-radius:8px;padding:.65rem;min-width:0}
#fe-lru-compare label{display:block;font-weight:700}
#fe-lru-mode{display:block;width:100%;max-width:100%;box-sizing:border-box;min-height:44px;margin:.35rem 0;font:inherit}
#fe-lru-mode:focus-visible{outline:2px solid #1764a0;outline-offset:2px}
#fe-lru-compare .fe-lru-table{width:100%;table-layout:fixed;border-collapse:collapse;font-size:.9em}
#fe-lru-compare .fe-lru-table th,#fe-lru-compare .fe-lru-table td{padding:.35rem .15rem;text-align:center;overflow-wrap:anywhere;border:1px solid #94a3b8}
#fe-lru-compare .fe-lru-table th:first-child{width:18%}
#fe-lru-compare .is-criterion{background:#e2eefb;color:#263746}
#fe-lru-compare .is-target th,#fe-lru-compare .is-answer{background:#fff0ce;color:#78551e;font-weight:700}
#fe-lru-compare .fe-lru-result{margin:.6rem 0}
#fe-lru-compare .fe-lru-result p{margin:.2rem 0}
#fe-lru-compare .fe-lru-flow{margin:.6rem 0 0;padding:.35rem;border:1px solid #cbd5e1;border-radius:8px;background:#fff;color:#263746}
#fe-lru-compare svg{display:block;width:100%;height:auto;max-width:420px;margin:auto}
#fe-lru-compare figcaption{font-size:.85em;line-height:1.6}
</style>
<script>
(function(){
  const root=document.getElementById("fe-lru-compare");
  if(!root)return;
  const select=root.querySelector("#fe-lru-mode");
  const table=root.querySelector("table");
  const rows=Array.from(table.tBodies[0].rows);
  const criteria={LRU:{col:2,label:"最終参照時刻",suffix:"が最も古いためです。"},FIFO:{col:1,label:"読込み時刻",suffix:"が最も古いためです。"},LFU:{col:3,label:"参照回数",suffix:"が最も少ないためです。"}};
  function render(){
    const c=criteria[select.value];
    const value=row=>c.col===3?parseInt(row.cells[c.col].textContent,10):Number(row.cells[c.col].textContent.replace(":",""));
    const target=rows.reduce((best,row,i)=>value(row)<value(rows[best])?i:best,0);
    const name=rows[target].cells[0].textContent;
    Array.from(table.rows).forEach((row,i)=>{
      row.classList.toggle("is-target",i===target+1);
      Array.from(row.cells).forEach((cell,j)=>{
        cell.classList.toggle("is-criterion",j===c.col);
        cell.classList.toggle("is-answer",i===target+1&&j===c.col);
      });
    });
    root.querySelector("#fe-lru-criterion").textContent="見る列："+c.label;
    root.querySelector("#fe-lru-result").textContent="置換対象："+name;
    root.querySelector("#fe-lru-reason").textContent=c.label+rows[target].cells[c.col].textContent+c.suffix;
    root.querySelector("#fe-lru-transition").textContent="↓ "+name+"を取り除きEを格納";
    root.querySelector("#fe-lru-desc").textContent=name+"を取り除きEを格納する例。";
    rows.forEach((row,i)=>{
      const before=root.querySelector('[data-lru-before="'+i+'"] rect');
      const after=root.querySelector('[data-lru-after="'+i+'"] rect');
      before.setAttribute("fill",i===target?"#fbe5e2":"#e2eefb");
      before.setAttribute("stroke",i===target?"#a43d36":"#527ba5");
      before.setAttribute("stroke-width",i===target?"2":"1");
      after.setAttribute("fill",i===target?"#e2f2e9":"#e2eefb");
      after.setAttribute("stroke",i===target?"#4c806d":"#527ba5");
      after.setAttribute("stroke-width",i===target?"2":"1");
      root.querySelector('[data-lru-after="'+i+'"] text').textContent=i===target?"E":row.cells[0].textContent;
    });
  }
  select.disabled=false;
  select.addEventListener("change",render);
  render();
})();
</script>
<noscript><p>LRUはC、FIFOはA、LFUはBが置換対象です。上の表と本文で理由を確認できます。</p></noscript>

<section class="fe-lru-review" aria-labelledby="fe-lru-review-title">
  <h3 id="fe-lru-review-title">置換方式ごとの判断基準</h3>
  <table>
    <thead><tr><th scope="col">方式</th><th scope="col">置換対象の選び方</th></tr></thead>
    <tbody>
      <tr><th scope="row">LRU</th><td>最終参照時刻が最も古い</td></tr>
      <tr><th scope="row">FIFO</th><td>読込み時刻が最も古い</td></tr>
      <tr><th scope="row">LFU</th><td>参照回数が最も少ない</td></tr>
      <tr><th scope="row">LIFO</th><td>読込み時刻が最も新しい</td></tr>
    </tbody>
  </table>
</section>
<style>
.fe-lru-review{margin-top:24px;min-width:0;max-width:100%}
.fe-lru-review h3{margin-top:0}
.fe-lru-review table{display:table;width:100%;max-width:100%;table-layout:fixed;border-collapse:collapse}
.fe-lru-review th,.fe-lru-review td{white-space:normal;overflow-wrap:anywhere;padding:.45rem .4rem;box-sizing:border-box}
.fe-lru-review th:first-child{width:26%}
</style>

**LRUなら「最終参照時刻」の列だけを確認すればよく、読み込んだ時刻や参照回数に引っ張られない**のがポイントです。例えば、Aは最も早く読み込まれていますが、09:18にも使われたため、LRUでは置換されません。

※ この例では各方式の対象が一意に決まるようにしています。同率の参照回数や同じ時刻がある場合の扱いは、問題文に指定された規則を優先します。**LIFO**は最後に読み込んだものを先に出す方式で、ここでは参考として併記しています。NRUは「最近参照されたか」の情報が必要なので、この表だけでは一般に置換対象を特定できません。

### 判断キーワード

次の表現があれば、LRUを考えます。

```text
最後に参照されてから
最も長い時間が経過
最近最も使われていない
最終参照時刻が最も古い
```

特に、

> **最後に参照されてから最も長い**

が決め手です。

### FIFOとの違い

FIFOは、First In First Outの略です。

最初に読み込まれたものを、最初に置き換えます。

```text
読み込んだ順番を見る
→ FIFO

最後に参照した時刻を見る
→ LRU
```

例えば、A、B、Cの順に読み込まれ、その後Aが何度も参照されたとします。

- **FIFO**：最初に入ったAを置き換える。
- **LRU**：最近使われたAは残す。BまたはCのうち、最後の参照が古い方を置き換える。

### LFUとの違い

LFUは、Least Frequently Usedの略です。

参照された回数が最も少ないものを置き換えます。

```text
最後に使った時刻
→ LRU

使われた回数
→ LFU
```

過去に多く使われたが、最近は使われていないデータがある場合、LRUとLFUでは判断が異なることがあります。

### NRUとの違い

NRUは、Not Recently Usedの略です。

最近使われたかどうかを基準に、置換候補を分類します。

- 最も長く使われていないものを特定 → **LRU**
- 最近使われていないものから選ぶ → **NRU**

LRUの方が、参照順序を細かく管理します。

## 参照列から判断する方法

LRUでは、各ブロックの「最後に使われた順番」を追います。

例えば、キャッシュに3ブロック格納でき、参照列が次のとおりだとします。

```text
A → B → C → A → D
```

最初にA、B、Cが入ります。

```text
[A, B, C]
```

その後Aが再び参照されます。

この時点で、最後に使われた順番は次のようになります。

```text
最も新しい
A

その次
C

最も古い
B
```

次にDを入れるとき、キャッシュは満杯です。

そのため、最後に参照されてから最も時間が経ったBを置き換えます。

```text
[A, D, C]
```

### 書き方のコツ

参照列の問題では、各参照のたびに順番を書き直すと安全です。

```text
A参照
→ A

B参照
→ A, B

C参照
→ A, B, C

A参照
→ B, C, A

D参照
→ C, A, D
```

左を最も古い、右を最も新しいとして並べると、左端が置換対象です。

## どんな場面で使う？

### キャッシュメモリ

CPUがよく使うデータを高速なキャッシュへ置いておく場合に、どのブロックを入れ替えるか判断します。

### 仮想記憶

主記憶に空きがない場合、どのページを補助記憶へ追い出すか判断します。

### ソフトウェアのキャッシュ

Webブラウザ、データベース、アプリケーションなどでも、限られたキャッシュ領域を管理するためにLRUの考え方が使われます。

## よくある誤解・混同

### 読み込んでから最も長いものがLRU

誤りです。

それはFIFOの考え方です。

```text
読み込んだ時刻
→ FIFO

最後に参照した時刻
→ LRU
```

### 参照回数が少ないものがLRU

誤りです。

参照回数を見るのはLFUです。

```text
時間
→ LRU

回数
→ LFU
```

### 一定時間使われていないものがLRU

似ていますが、試験ではNRUと切り分けます。

- 最近使われていないかを分類 → **NRU**
- 最終参照時刻を比較して最も古いものを選ぶ → **LRU**

### 最初に入ったものは必ず最初に出る

これはFIFOです。

LRUでは、途中で再び参照されれば、そのデータは最近使われたものとして残りやすくなります。

### LRUは常に最良の方式

LRUは時間的局所性を利用できる有効な方式ですが、参照順序の管理が必要です。

そのため、実装コストや管理負荷とのバランスを考える必要があります。

### LRUはキャッシュメモリだけで使う

違います。

仮想記憶のページ置換や、ソフトウェアのキャッシュ管理でも使われます。

## 科目Bでどう使う？

科目Bでは、参照順序を配列やリストで管理する処理として出題される可能性があります。

考え方は次のとおりです。

- データが既にある → いったん取り除いて末尾へ移動
- データがない場合：
  - 空きがあれば追加
  - 空きがなければ先頭の最も古いデータを削除して追加

Pythonで単純に表すと、次のようになります。

```python
capacity = 3
cache = []

references = ["A", "B", "C", "A", "D"]

for item in references:
    if item in cache:
        cache.remove(item)
        cache.append(item)
    else:
        if len(cache) >= capacity:
            cache.pop(0)
        cache.append(item)

    print(cache)
```

左端を最も古く、右端を最も新しい参照として管理しています。

## まとめ（試験直前用）

- LRUはLeast Recently Usedの略
- 最後に参照されてから最も時間が経ったものを置き換える
- LRUは最後の参照時刻を見る
- FIFOは読み込まれた順番を見る
- LFUは参照回数を見る
- NRUは最近使われたかどうかを見る
- LRUは時間的局所性を利用する
- キャッシュ置換とページ置換の両方で使われる
- 参照列問題では、最後に使われた順番を毎回更新する
- 「時間・回数・読込み順」のどれを見ているかで切り分ける

> **LRUは最後に使った時刻、LFUは使用回数、FIFOは読み込んだ順番。**

{% include fe_article_footer.html %}
