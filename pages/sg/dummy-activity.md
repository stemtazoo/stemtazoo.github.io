---
layout: page
article_toc: true
title: ダミー作業とは？PERT図で依存関係を表すための作業【SG試験】
description: ダミー作業は、PERT図やアローダイアグラムで作業の依存関係だけを表すための仮の作業です。SG試験で迷いやすい実作業や所要日数との違いを整理します。 試験対策として重要語の定義・具体例・よくある誤解をまとめ、短時間で復習できるように整理しています。
permalink: /sg/dummy-activity/
tags: [sg, sg-management, project_management]
last_modified_at: 2026-12-28
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/dummy-activity.png
  width: 1731
  height: 909
  alt: "アローダイアグラムの例。実作業Aは①から②、Bは①から③、Cは②から④、Dは③から④へ進む。②から③への0日の点線矢印は、DがAとBの完了を待つことを示すダミー作業。"
---

## まず結論

- **ダミー作業**とは、PERT図やアローダイアグラムで、作業の前後関係や依存関係だけを表すために使う仮の作業です。
- SG試験では、ダミー作業を「実際に時間がかかる作業」と考えないことが重要です。
- 選択肢では、実作業、所要日数、クリティカルパス、作業の依存関係と混同させてくることがあります。

ダミー作業は、実際に人が作業するものではありません。

PERT図やアローダイアグラムで、作業の順序を正しく表すために使います。

通常、ダミー作業の所要日数は **0** として扱います。

つまり、ダミー作業は、時間を表すためではなく、**作業同士の関係を表すための記号**です。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/dummy-activity.png" width="1731" height="909" alt="①から②へA、①から③へB、②から④へC、③から④へD。②から③に所要0日の点線矢印があり、CはAだけ、DはAとBの完了を待つことを示すPERT図" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
  <figcaption style="margin-top:8px;font-size:0.88em;line-height:1.5;color:#64748b;">この図は作業A〜Dを使った独立した例です。CはAの完了だけを待ち、DはBと、点線のダミー作業（0日）を通じたAの両方の完了を待ちます。点線の矢印そのものには作業時間がかかりません。</figcaption>
</figure>

---

## 直感的な説明

ダミー作業は、図の中で使う **つなぎ線** のようなものです。

たとえば、料理の準備で考えてみます。

カレーを作るとき、次のような作業があるとします。

- 野菜を切る
- 肉を炒める
- ご飯を炊く
- カレーを盛り付ける

「カレーを盛り付ける」は、カレーができているだけでなく、ご飯も炊けている必要があります。

このように、ある作業を始めるために、複数の作業が終わっている必要がある場合があります。

PERT図やアローダイアグラムでは、この依存関係を正しく表すために、実際には存在しない仮の矢印を使うことがあります。

それがダミー作業です。

つまり、ダミー作業は、**作業を追加するためのものではなく、関係を正しく見せるためのもの**です。

---

## 定義・仕組み

ダミー作業は、PERT図やアローダイアグラムで、作業の依存関係を表すために使う仮の作業です。

アローダイアグラムでは、矢印が作業を表します。

しかし、作業同士の前後関係が複雑になると、実際の作業だけでは正しく関係を表しにくいことがあります。

そのようなときに、ダミー作業を使います。

SG試験向けには、次のように押さえると分かりやすいです。

<table class="study-comparison study-comparison--stack" role="table" aria-label="ダミー作業の特徴">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="sg-dummy-activity-definition-c0">項目</th><th scope="col" role="columnheader" id="sg-dummy-activity-definition-c1">内容</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="sg-dummy-activity-definition-r0" headers="sg-dummy-activity-definition-c0">役割</th><td role="cell" headers="sg-dummy-activity-definition-r0 sg-dummy-activity-definition-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>作業の依存関係を表す</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="sg-dummy-activity-definition-r1" headers="sg-dummy-activity-definition-c0">実体</th><td role="cell" headers="sg-dummy-activity-definition-r1 sg-dummy-activity-definition-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>実際の作業ではない</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="sg-dummy-activity-definition-r2" headers="sg-dummy-activity-definition-c0">所要日数</th><td role="cell" headers="sg-dummy-activity-definition-r2 sg-dummy-activity-definition-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>通常は0</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="sg-dummy-activity-definition-r3" headers="sg-dummy-activity-definition-c0">表し方</th><td role="cell" headers="sg-dummy-activity-definition-r3 sg-dummy-activity-definition-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>点線の矢印などで表すことが多い</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="sg-dummy-activity-definition-r4" headers="sg-dummy-activity-definition-c0">注意点</th><td role="cell" headers="sg-dummy-activity-definition-r4 sg-dummy-activity-definition-c1"><span class="study-comparison__label" aria-hidden="true">内容</span>全体日数に加えない</td></tr>
  </tbody>
</table>

ダミー作業で特に重要なのは、**所要日数を加算しないこと**です。

ダミー作業は、時間がかかる作業ではありません。

そのため、クリティカルパスや全体所要日数を考えるとき、ダミー作業そのものの日数を足すものではありません。

### 触って覚える：ダミー作業で開始条件が変わる
{: .article-toc-entry }

冒頭の作業A〜Dの図を使います。Aが未完了でBが完了した状態を例に、「ダミー作業あり・なし」を切り替えて、作業Dを開始できる条件を比べましょう。

<div id="sg-dummy-demo">
  <fieldset><legend>ダミー作業</legend>
    <label><input type="radio" name="sg-dummy-mode" value="off"> なし</label>
    <label><input type="radio" name="sg-dummy-mode" value="on" checked> あり（0日）</label>
  </fieldset>
  <fieldset><legend>先行作業の完了状況</legend>
    <label><input type="checkbox" data-dummy-a> 作業Aが完了</label>
    <label><input type="checkbox" data-dummy-b checked> 作業Bが完了</label>
  </fieldset>
  <figure>
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 220" width="300" height="220" role="img" aria-labelledby="sg-dummy-title sg-dummy-desc">
      <title id="sg-dummy-title">作業AからDのアローダイアグラム</title>
      <desc id="sg-dummy-desc">Aは1から2、Bは1から3、Cは2から4、Dは3から4。ダミー作業は2から3への点線矢印。開始条件と完了状況は図の下にも表示する。</desc>
      <defs>
        <marker id="sg-dummy-arrow" viewBox="0 0 8 8" markerWidth="7" markerHeight="7" refX="7" refY="4" orient="auto"><path d="M1 1 L7 4 L1 7" fill="none" stroke="#475569"/></marker>
        <marker id="sg-dummy-orange" viewBox="0 0 8 8" markerWidth="7" markerHeight="7" refX="7" refY="4" orient="auto"><path d="M1 1 L7 4 L1 7" fill="none" stroke="#94601e"/></marker>
      </defs>
      <g fill="none" stroke="#475569" stroke-width="1.7" marker-end="url(#sg-dummy-arrow)">
        <path d="M42 99 L134 43"/><path d="M42 121 L134 177"/><path d="M166 43 L258 99"/><path d="M166 177 L258 121"/>
      </g>
      <g data-dummy-edge visibility="visible">
        <path d="M150 52 V168" fill="none" stroke="#94601e" stroke-width="2.2" stroke-dasharray="5 4" marker-end="url(#sg-dummy-orange)"/>
        <rect x="158" y="88" width="91" height="42" rx="5" fill="#fff0ce"/>
        <text x="203" y="104" font-size="12">ダミー作業</text><text x="203" y="121" font-size="14">0日</text>
      </g>
      <g class="dummy-nodes" fill="#e2eefb" stroke="#527ba5" stroke-width="1.5">
        <circle cx="26" cy="110" r="19"/><circle cx="150" cy="33" r="19"/><circle cx="150" cy="187" r="19"/><circle cx="274" cy="110" r="19"/>
      </g>
      <g font-size="16" font-weight="700"><text x="26" y="116">1</text><text x="150" y="39">2</text><text x="150" y="193">3</text><text x="274" y="116">4</text></g>
      <g font-size="13"><text x="75" y="47">作業A</text><text x="75" y="64" data-dummy-label-a>未完了</text><text x="75" y="165">作業B</text><text x="75" y="182" data-dummy-label-b>完了</text><text x="225" y="47">作業C</text><text x="225" y="64" data-dummy-label-c>待ち</text><text x="225" y="165">作業D</text><text x="225" y="182" data-dummy-label-d>待ち</text></g>
    </svg>
    <figcaption>丸は結合点、実線は実作業、点線は依存関係だけを表します。</figcaption>
  </figure>
  <div class="dummy-results" aria-live="polite">
    <p>作業C：<strong data-dummy-c>開始不可</strong>（Aの完了が必要）</p>
    <p>作業D：<strong data-dummy-d>開始不可</strong>（<span data-dummy-condition>AとB</span>の完了が必要）</p>
    <p data-dummy-reason>Bは完了していますが、Aが未完了なのでDは待ちます。</p>
  </div>
  <button type="button" data-dummy-reset>最初から</button>
</div>

<style>
#sg-dummy-demo{box-sizing:border-box;padding:.75rem;border:1px solid #94a3b8;border-radius:9px;background:#f8fafc;color:#263746}
#sg-dummy-demo fieldset{min-width:0;margin:.45rem 0;padding:.5rem;border:1px solid #aab5c0;border-radius:6px}
#sg-dummy-demo legend{font-weight:700}
#sg-dummy-demo label{display:flex;align-items:center;gap:.4rem;min-height:40px;cursor:pointer}
#sg-dummy-demo input{flex:none;accent-color:#1764a0}
#sg-dummy-demo figure{margin:.6rem 0;padding:.35rem;border:1px solid #cbd5e1;border-radius:7px;background:#fff}
#sg-dummy-demo svg{display:block;width:100%;height:auto;max-width:440px;margin:auto}
#sg-dummy-demo svg text{fill:#263746;text-anchor:middle}
#sg-dummy-demo figcaption{font-size:.85rem;line-height:1.5}
#sg-dummy-demo .dummy-results{padding:.5rem;background:#fff;border-radius:6px;overflow-wrap:anywhere}
#sg-dummy-demo .dummy-results p{margin:.3rem 0}
#sg-dummy-demo [data-ready="true"]{color:#28684b}
#sg-dummy-demo [data-ready="false"]{color:#9c392e}
#sg-dummy-demo button{width:100%;min-height:44px;margin-top:.5rem;border:1px solid #64748b;border-radius:6px;background:#fff;color:#263746;cursor:pointer}
#sg-dummy-demo :focus-visible{outline:2px solid #1764a0;outline-offset:2px}
</style>

<script>
(function(){
  const root=document.getElementById("sg-dummy-demo");
  if(!root)return;
  const get=s=>root.querySelector(s);
  const a=get("[data-dummy-a]"),b=get("[data-dummy-b]");
  function update(){
    const dummy=get('input[name="sg-dummy-mode"]:checked').value==="on";
    const c=a.checked,d=b.checked&&(!dummy||a.checked);
    get("[data-dummy-edge]").setAttribute("visibility",dummy?"visible":"hidden");
    get("[data-dummy-label-a]").textContent=a.checked?"完了":"未完了";
    get("[data-dummy-label-b]").textContent=b.checked?"完了":"未完了";
    for(const [key,ready] of [["c",c],["d",d]]){
      get("[data-dummy-label-"+key+"]").textContent=ready?"開始可":"待ち";
      const result=get("[data-dummy-"+key+"]");
      result.textContent=ready?"開始可能":"開始不可";
      result.dataset.ready=String(ready);
    }
    get("[data-dummy-condition]").textContent=dummy?"AとB":"B";
    get("[data-dummy-reason]").textContent=d?"Dの開始条件を満たしています。":!b.checked?"Bが未完了なのでDは待ちます。":"Bは完了していますが、Aが未完了なのでDは待ちます。";
  }
  root.querySelectorAll("input").forEach(el=>el.addEventListener("change",update));
  get("[data-dummy-reset]").addEventListener("click",()=>{
    get('input[value="on"]').checked=true;
    a.checked=false;b.checked=true;update();
  });
  update();
})();
</script>

<noscript><p>ダミー作業なしではDはBの完了だけで開始できます。ありではDはAとBの両方の完了が必要です。Cはどちらの場合もAの完了が必要です。</p></noscript>

**見るポイント：** ダミー作業は0日でも、Dの開始条件を変えます。ダミー作業自体の時間は0ですが、先行作業を待つことで全体の所要期間が変わる場合があります。


---

## どんな場面で使う？

ダミー作業は、作業の依存関係を正しく表す必要がある場面で使います。

たとえば、次のような場面です。

- ある作業を始める前に、複数の作業が完了している必要がある
- 作業同士の前後関係を図で正しく表したい
- 実作業はないが、順序関係だけを示したい
- クリティカルパスを正しく求めたい
- PERT図やアローダイアグラムの構造を整理したい

SG試験では、アローダイアグラムの問題で、ダミー作業が図に含まれていることがあります。

たとえば、システム導入プロジェクトで考えます。

| 作業 | 内容 |
|---|---|
| A | 要件確認 |
| B | 設計 |
| C | 手順書作成 |
| D | 利用者教育 |
| E | 本番導入 |

本番導入には、設計や設定だけでなく、利用者教育が終わっていることも必要になる場合があります。

このような関係を図で正確に表すために、ダミー作業を使うことがあります。

ダミー作業は、実作業を増やすのではなく、**どの作業が終わっていないと次に進めないか**を明確にするために使います。

---

## よくある誤解・混同

### 誤解1：ダミー作業は実際に行う作業である

ダミー作業は、実際に人が行う作業ではありません。

作業の依存関係を表すための仮の作業です。

選択肢で「ダミー作業は実際に行う作業である」と書かれていたら注意です。

### 誤解2：ダミー作業には所要日数があると考える

ダミー作業は、通常、所要日数を0として扱います。

時間がかかる作業ではないため、全体日数に加えるものではありません。

SG試験では、ダミー作業の日数を足してしまうと、クリティカルパスや全体期間を誤って判断することがあります。

### 誤解3：ダミー作業は作業量を増やすために使う

ダミー作業は、作業量を増やすために使うものではありません。

あくまで、作業の順序や依存関係を正しく表すために使います。

つまり、ダミー作業を追加しても、実際の作業が増えるわけではありません。

### 誤解4：アローダイアグラムと同じものだと考える

アローダイアグラムは、作業順序や所要日数を表す図全体です。

ダミー作業は、その図の中で依存関係を表すために使う仮の作業です。

つまり、

- 図全体 → アローダイアグラム
- 図の中の仮の矢印 → ダミー作業

と切り分けます。

### 誤解5：クリティカルパス上にダミー作業があると日数が増える

ダミー作業は所要日数0として扱うため、経路上にあっても、それ自体で日数は増えません。

ただし、ダミー作業があることで、どの作業が終わらないと次に進めないかが明確になります。

SG試験では、ダミー作業の存在に惑わされず、**実際に日数がある作業を足す**ことが大切です。

### 誤解6：ダミー作業は不要なものなので無視してよい

ダミー作業は、所要日数は0ですが、意味がないわけではありません。

作業の依存関係を表す役割があります。

そのため、日数には加えませんが、作業順序を読むときには確認が必要です。

つまり、

- 日数計算では0として扱う
- 作業順序の確認では無視しない

という切り分けが重要です。

---

## まとめ（試験直前用）

- ダミー作業は、PERT図やアローダイアグラムで依存関係を表すための仮の作業です。
- 実際に人が行う作業ではなく、通常、所要日数は0です。
- クリティカルパスや全体日数を求めるとき、ダミー作業の日数は加算しません。
- ただし、作業順序を読むうえでは、ダミー作業の依存関係を確認する必要があります。
- SG試験では、**日数には足さないが、関係は読む**と覚えると判断しやすいです。

📌 **Instagramでも5枚のカルーセルで復習できます。**  
[ダミー作業｜SG試験対策カルーセルを見る](https://www.instagram.com/p/DhfCuZCjI8-/)

---

{% include sg_article_footer.html %}
