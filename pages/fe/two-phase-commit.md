---
layout: page
title: 2相コミットプロトコルとは？目的と仕組みを図解【基本情報技術者試験】
description: 2相コミットプロトコル（2PC）の目的は、分散トランザクションの原子性を守り、一部だけ更新が確定することを防ぐことです。送金例と操作教材で準備確認・確定指示の2段階を学び、調停者の障害時に決定待ちが生じる理由や、排他制御・ロールバックとの違いを整理します。
permalink: /fe/two-phase-commit/
tags: [fe, fe-technology, database]
fe_section: テクノロジ系
fe_subsection: データベース
fe_order: 20
date: 2026-06-27
last_modified_at: 2026-12-21
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/two-phase-commit.png"
  width: 1734
  height: 907
  alt: "2相コミットの流れ。第1相では参加者A・B・Cの準備可否を確認するが確定はしない。第2相では全員OKなら全員コミット、1人でもNGなら全員中止する。"
---

## まず結論

2相コミットプロトコル（Two-Phase Commit：2PC）とは、**分散データベースで、複数サイトの更新を「全員で確定」または「全員で中止」にそろえる仕組み**です。

目的は、分散トランザクションの**原子性（Atomicity）**を守ることです。原子性とは、一連の処理を全部確定するか、全部取り消すかのどちらかにする性質です。

基本情報技術者試験では、次の表現が決め手になります。

```text
複数サイトへ更新可能か問い合わせる
＋
すべてのサイトが可能なら確定する
→ 2相コミット
```

いきなり更新を確定せず、まず全参加者へ確認し、その後に全体を確定または中止する点が重要です。

<figure style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)"
            srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/two-phase-commit-mobile.png"
            width="1122" height="1402">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/two-phase-commit.png" width="1734" height="907"
         alt="2相コミットは第1相で参加者の準備可否を確認し、まだ確定しない。第2相では全員OKなら全員コミット、1人でもNGなら全員中止を指示する。"
         loading="lazy" decoding="async"
         style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
  <figcaption style="margin-top:8px;font-size:0.88em;line-height:1.5;color:#64748b;">第1相の「準備OK」は、まだコミット完了ではありません。第2相で全員OKなら全員コミット、1人でもNGなら全員中止します。</figcaption>
</figure>

## 直感的な説明

2相コミットは、**全員に準備できたか確認してから、一斉に実行する仕組み**と考えると分かりやすいです。

例えば、複数の支店で同じ取引に関するデータを更新するとします。

```text
支店A：更新成功
支店B：更新失敗
```

このように一部だけ更新されると、データのつじつまが合わなくなります。

そこで、最初に全支店へ確認します。

```text
調停者：
「全員、更新を確定できる状態ですか？」
```

全員が「できます」と答えた場合だけ、確定を指示します。

```text
全員が可
→ 全員コミット
```

1つでも「できません」があれば、全体を中止します。

```text
1つでも不可
→ 全員ロールバック
```

### 送金の例：2つのデータベースで結果をそろえる

例えば、A銀行の口座からB銀行の口座へ1万円を送金する処理を考えます。

```text
A銀行のDB：残高を1万円減らす
B銀行のDB：残高を1万円増やす
```

A銀行だけ更新され、B銀行の更新が失敗すると、1万円が消えたような不整合が生じます。

そこで2相コミットでは、次の順番で判断します。

```text
【第1相：準備・確認】
調停者「A銀行、B銀行とも確定できますか？」
        ↓
A銀行：可       B銀行：可
        ↓
【第2相：確定】
調停者「両方ともコミットしてください」
```

一方、B銀行が「不可」と回答した場合は、**A銀行も含めて更新を中止**します。第1相の「可」は、更新をすでに確定したという意味ではありません。

```text
A銀行：可       B銀行：不可
        ↓
調停者「両方ともロールバックしてください」
```

**「確認する段階」と「確定・中止を指示する段階」を分ける**ことが、2相コミットの名前の由来です。


### 触って覚える：2相コミットの準備と最終決定

**「全員が準備OK」と「1人だけ準備NG」では、最終結果がどう変わるでしょうか？**

1. 参加者A・B・Cの準備結果を設定する。
2. 全体がコミットできるかを予想する。
3. 第1相（準備確認）、第2相（最終決定）の順に実行する。
4. 2つのケースを比べて、**全員の合意が必要な理由**を確かめる。

{% include study_demo_assets.html %}

<div id="fe-2pc-demo" class="fe-2pc-demo study-demo">
  <div class="fe-2pc-demo__presets">
    <button type="button" data-preset="all" data-demo-choice="all">全員OKの例</button>
    <button type="button" data-preset="one" data-demo-choice="one">BだけNGの例</button>
  </div>
  <fieldset class="fe-2pc-demo__responses study-demo__controls">
    <legend>各参加者の準備結果を設定する</legend>
    <label>参加者A <select data-participant="A"><option value="yes">準備OK</option><option value="no">準備NG</option></select></label>
    <label>参加者B <select data-participant="B"><option value="yes">準備OK</option><option value="no">準備NG</option></select></label>
    <label>参加者C <select data-participant="C"><option value="yes">準備OK</option><option value="no">準備NG</option></select></label>
  </fieldset>
  <fieldset class="fe-2pc-demo__prediction">
    <legend>予想：全体の最終結果は？</legend>
    <label><input type="radio" name="fe-2pc-guess" value="commit">全員コミット</label>
    <label><input type="radio" name="fe-2pc-guess" value="abort">全員中止</label>
  </fieldset>
  <figure class="fe-2pc-demo__graph">
    <figcaption><strong>調停者と参加者の通信</strong></figcaption>
  <ol class="fe-2pc-demo__phases" aria-label="2相コミットの処理段階">
    <li id="fe-2pc-phase-0">開始前</li>
    <li id="fe-2pc-phase-1">第1相</li>
    <li id="fe-2pc-phase-2">第2相</li>
  </ol>
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 230" width="300" height="230" role="img" aria-labelledby="pc-graph-title pc-graph-desc">
      <title id="pc-graph-title">2相コミットの通信と参加者の状態</title>
      <desc id="pc-graph-desc">第1相は調停者から準備確認を送り参加者から回答を返す。第2相は調停者から全員へ確定または中止を指示する。図は各段階の通信をまとめた例で、障害や応答遅延は省略する。状態は下のテキストでも確認できる。</desc>
      <rect width="300" height="230" rx="8" fill="#fff"/>
      <rect x="6" y="8" width="288" height="60" rx="8" fill="#e2eefb" stroke="#527ba5"/>
      <text x="150" y="31" class="pc-name">調停者</text>
      <text x="150" y="51" data-2pc-message>まだ問い合わせていない</text>
      <g data-2pc-request="A" visibility="hidden"><path d="M36 68 V108"/><path d="M31 101 L36 108 L41 101"/></g>
      <g data-2pc-reply="A" visibility="hidden"><path d="M64 108 V68"/><path d="M59 75 L64 68 L69 75"/></g>
      <g data-2pc-request="B" visibility="hidden"><path d="M136 68 V108"/><path d="M131 101 L136 108 L141 101"/></g>
      <g data-2pc-reply="B" visibility="hidden"><path d="M164 108 V68"/><path d="M159 75 L164 68 L169 75"/></g>
      <g data-2pc-request="C" visibility="hidden"><path d="M236 68 V108"/><path d="M231 101 L236 108 L241 101"/></g>
      <g data-2pc-reply="C" visibility="hidden"><path d="M264 108 V68"/><path d="M259 75 L264 68 L269 75"/></g>
      <g data-2pc-node="A" data-state="idle">
        <rect x="6" y="108" width="88" height="62" rx="7"/>
        <text x="50" y="128" class="pc-name">参加者A</text>
        <text x="50" y="146" data-2pc-status="A">未確認</text>
        <text x="50" y="161" data-2pc-detail="A"></text>
      </g>
      <g data-2pc-node="B" data-state="idle">
        <rect x="106" y="108" width="88" height="62" rx="7"/>
        <text x="150" y="128" class="pc-name">参加者B</text>
        <text x="150" y="146" data-2pc-status="B">未確認</text>
        <text x="150" y="161" data-2pc-detail="B"></text>
      </g>
      <g data-2pc-node="C" data-state="idle">
        <rect x="206" y="108" width="88" height="62" rx="7"/>
        <text x="250" y="128" class="pc-name">参加者C</text>
        <text x="250" y="146" data-2pc-status="C">未確認</text>
        <text x="250" y="161" data-2pc-detail="C"></text>
      </g>
      <text x="150" y="188" data-2pc-phase>開始前</text>
      <text x="150" y="206" data-2pc-flow>通信なし</text>
      <text x="150" y="222" data-2pc-flow-detail></text>
    </svg>
    <p class="fe-2pc-demo__graph-note">↓ 要求・指示　↑ 回答（各段階の通信をまとめて表示）</p>
  </figure>
  <div class="fe-2pc-demo__sr-only" aria-label="参加者ごとの状態">
    <section><h4>参加者A</h4><p id="fe-2pc-status-A">未確認</p></section>
    <section><h4>参加者B</h4><p id="fe-2pc-status-B">未確認</p></section>
    <section><h4>参加者C</h4><p id="fe-2pc-status-C">未確認</p></section>
  </div>
  <p id="fe-2pc-decision" class="fe-2pc-demo__decision" aria-live="polite">調停者の決定：まだありません。</p>
  <p id="fe-2pc-guide" class="study-demo__guide" role="status" aria-live="polite">予想したら、すぐ下の「第1相へ：準備確認」を押してください。予想せずに進めることもできます。</p>
  <div class="fe-2pc-demo__actions study-demo__actions">
    <button type="button" id="fe-2pc-next">第1相へ：準備確認</button>
    <button type="button" id="fe-2pc-prev">1段階戻る</button>
    <button type="button" id="fe-2pc-reset">最初から</button>
  </div>
  <p id="fe-2pc-feedback" role="status" aria-live="polite">予想を選んで第1相へ進めてください。</p>

  <p class="fe-2pc-demo__note">第1相の「準備OK」は、まだコミット完了ではありません。第2相で調停者が最終決定を送り、全参加者の処理を確定または中止します。ケースを変えるとシミュレーションを最初からやり直します。</p>
</div>
<noscript><p>JavaScriptが使えない場合：全員OKなら「準備確認 → 全員コミット」、BだけNGなら「準備確認 → 全員中止」です。上の本文にも同じ例を掲載しています。</p></noscript>

<style>
.fe-2pc-demo{border:1px solid #94a3b8;border-radius:12px;padding:1rem;margin:1rem 0}
.fe-2pc-demo__presets,.fe-2pc-demo__actions{display:flex;gap:.5rem;flex-wrap:wrap;margin:.7rem 0}
.fe-2pc-demo button{border:1px solid #64748b;border-radius:6px;background:#e2e8f0;color:#172033;padding:.5rem .7rem;cursor:pointer}
.fe-2pc-demo button:disabled{opacity:.45;cursor:not-allowed}
.fe-2pc-demo fieldset{border:1px solid #94a3b8;border-radius:8px;margin:.8rem 0;padding:.7rem}
.fe-2pc-demo legend{font-weight:700}
.fe-2pc-demo__responses{display:flex;flex-wrap:wrap;gap:.75rem}
.fe-2pc-demo__responses label{display:flex;flex-direction:column;gap:.3rem;flex:1 1 130px}
.fe-2pc-demo select{width:100%;padding:.45rem;border:1px solid #64748b;border-radius:6px;background:var(--background-color,#fff);color:var(--text-color,#172033)}
.fe-2pc-demo__prediction{display:flex;gap:1rem;flex-wrap:wrap}
.fe-2pc-demo__graph{margin:.65rem 0;padding:.5rem;border:1px solid #94a3b8;border-radius:8px;background:#fff;color:#263746}
.fe-2pc-demo__graph svg{display:block;width:100%;max-width:420px;height:auto;margin:.4rem auto}
.fe-2pc-demo__graph svg text{fill:#263746;font-size:13px;text-anchor:middle}
.fe-2pc-demo__graph svg .pc-name{font-size:15px;font-weight:700}
.fe-2pc-demo__graph svg [data-2pc-detail],.fe-2pc-demo__graph svg [data-2pc-flow-detail]{font-size:12px}
.fe-2pc-demo__graph svg [data-2pc-node] rect{fill:#f1f5f9;stroke:#64748b}
.fe-2pc-demo__graph svg [data-state="ready"] rect{fill:#e2eefb;stroke:#527ba5}
.fe-2pc-demo__graph svg [data-state="commit"] rect{fill:#e2f2e9;stroke:#4c806d;stroke-width:2}
.fe-2pc-demo__graph svg [data-state="no"] rect,.fe-2pc-demo__graph svg [data-state="abort"] rect{fill:#fbe5e2;stroke:#b33c32;stroke-width:2}
.fe-2pc-demo__graph svg [data-2pc-request] path,.fe-2pc-demo__graph svg [data-2pc-reply] path{fill:none;stroke:#526578;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.fe-2pc-demo__graph svg [data-2pc-reply] path{stroke:#527ba5;stroke-dasharray:4 2}
.fe-2pc-demo__graph svg [data-2pc-request][data-decision="commit"] path{stroke:#357857;stroke-width:2.5}
.fe-2pc-demo__graph svg [data-2pc-request][data-decision="abort"] path{stroke:#b33c32;stroke-width:2.5}
.fe-2pc-demo__graph-note{font-size:.88rem;margin:.25rem 0}
.fe-2pc-demo__phases{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.35rem;list-style:none;margin:.5rem 0;padding:0}
.fe-2pc-demo__phases li{margin:0;padding:.3rem .15rem;border:1px solid #cbd5e1;border-radius:5px;text-align:center;font-size:.85rem;min-width:0}
.fe-2pc-demo__phases li.is-current{border:2px solid #1764a0;background:#e2eefb;color:#163d63;font-weight:700}
.fe-2pc-demo__sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);clip-path:inset(50%);white-space:nowrap;border:0}
.fe-2pc-demo .fe-2pc-demo__actions{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.5rem}
.fe-2pc-demo .fe-2pc-demo__actions button{min-width:0;overflow-wrap:anywhere}
.fe-2pc-demo #fe-2pc-next{grid-column:1/-1;background:#1764a0;color:#fff;border-color:#1764a0;font-weight:700}
.fe-2pc-demo__decision{padding:.6rem;border-left:4px solid #2563eb;background:rgba(59,130,246,.08);font-weight:700}
.fe-2pc-demo__note{font-size:.9rem}
.fe-2pc-demo :focus-visible{outline:3px solid #2563eb;outline-offset:2px}
@media(max-width:560px){.fe-2pc-demo{padding:.65rem}}
@media(max-width:360px){.fe-2pc-demo .fe-2pc-demo__actions{grid-template-columns:minmax(0,1fr)}}
</style>
<script>
(function(){
  "use strict";
  const root=document.getElementById("fe-2pc-demo");if(!root)return;
  const $=id=>root.querySelector("#"+id),names=["A","B","C"];
  const selects=names.map(n=>root.querySelector('[data-participant="'+n+'"]'));
  const next=$("fe-2pc-next"),prev=$("fe-2pc-prev");
  let phase=0,guess=null,answer="";
  function outcome(){return selects.every(s=>s.value==="yes")?"commit":"abort";}
  function reset(message){
    phase=0;guess=null;answer=message||"予想を選んで第1相へ進めてください。";
    root.querySelectorAll('input[name="fe-2pc-guess"]').forEach(r=>r.checked=false);
    render();
  }
  function render(){
    const result=outcome();
    const preset=selects.every(s=>s.value==="yes")?"all":selects.every((s,i)=>s.value===(i===1?"no":"yes"))?"one":null;
    StudyDemoUI.selectChoice(root,preset);
    for(let i=0;i<3;i++){
      const name=names[i],status=$("fe-2pc-status-"+name);
      status.textContent=phase===0?"未確認":phase===1?(selects[i].value==="yes"?"準備OK（未確定）":"準備NG（未確定）"):(result==="commit"?"コミット確定":"中止・ロールバック");
      const phaseItem=$("fe-2pc-phase-"+i);
      phaseItem.classList.toggle("is-current",phase===i);
      if(phase===i)phaseItem.setAttribute("aria-current","step");else phaseItem.removeAttribute("aria-current");
    }
    $("fe-2pc-decision").textContent=phase===0?"調停者の決定：まだありません。":phase===1?"調停者の決定：全員の回答を確認中。まだ最終決定していません。":"調停者の決定："+(result==="commit"?"全員にCOMMITを指示":"全員にABORTを指示");
    const graph=root.querySelector(".fe-2pc-demo__graph");
    const set=(key,value)=>graph.querySelector("[data-2pc-"+key+"]").textContent=value;
    set("phase",["開始前","第1相：準備確認（未確定）","第2相：最終決定"][phase]);
    set("message",phase===0?"まだ問い合わせていない":phase===1?"準備結果を確認":"全員に"+(result==="commit"?"COMMIT":"ABORT")+"を指示");
    set("flow",phase===0?"通信なし":phase===1?"↓ 準備確認 / ↑ 回答":"↓ "+(result==="commit"?"COMMIT":"ABORT"));
    set("flow-detail",phase===1?"まだ最終決定していない":phase===2?"全参加者に同じ指示":"");
    names.forEach((name,i)=>{
      const node=graph.querySelector('[data-2pc-node="'+name+'"]');
      const state=phase===0?"idle":phase===1?(selects[i].value==="yes"?"ready":"no"):result;
      node.setAttribute("data-state",state);
      node.querySelector("[data-2pc-status]").textContent=phase===0?"未確認":phase===1?(state==="ready"?"準備OK":"準備NG"):(result==="commit"?"コミット":"中止");
      node.querySelector("[data-2pc-detail]").textContent=phase===1?"未確定":phase===2?(result==="commit"?"確定":"ロールバック"):"";
      const request=graph.querySelector('[data-2pc-request="'+name+'"]');
      request.setAttribute("visibility",phase>0?"visible":"hidden");
      request.setAttribute("data-decision",phase===2?result:"none");
      graph.querySelector('[data-2pc-reply="'+name+'"]').setAttribute("visibility",phase===1?"visible":"hidden");
    });
    $("fe-2pc-feedback").textContent=answer;
    next.textContent=phase===0?"第1相へ：準備確認":phase===1?"第2相へ：最終決定":"全操作完了";
    StudyDemoUI.nextAction(next,$("fe-2pc-guide"),[
      "予想したら、すぐ下の「第1相へ：準備確認」を押してください。予想せずに進めることもできます。",
      "次は、すぐ下の「第2相へ：最終決定」を押して全体の結果を確認してください。",
      "確認は完了です。別の例を選ぶか、「最初から」で同じ設定を試せます。"
    ][phase]);
    next.disabled=phase===2;prev.disabled=phase===0;
    selects.forEach(s=>s.disabled=phase!==0);
    root.querySelectorAll('input[name="fe-2pc-guess"]').forEach(r=>r.disabled=phase!==0);
  }
  next.addEventListener("click",()=>{
    if(phase===0){
      const selected=root.querySelector('input[name="fe-2pc-guess"]:checked');
      guess=selected?selected.value:null;phase=1;
      answer="第1相：参加者の準備結果を集めました。『準備OK』はコミット済みではありません。";
    }else if(phase===1){
      phase=2;const result=outcome();
      const verdict=result==="commit"?"全員コミット":"全員中止";
      answer=(guess?(guess===result?"予想正解！ ":"予想と違いました。 "):"")+"第2相：調停者は「"+verdict+"」を指示しました。"+(result==="commit"?"全員が準備OKだったためです。":"準備NGが1人以上いたためです。");
    }
    render();
  });
  prev.addEventListener("click",()=>{
    if(phase>0)phase--;
    answer="1段階戻しました。最終確定前と確定後の違いを確認しましょう。";
    render();
  });
  $("fe-2pc-reset").addEventListener("click",()=>reset("最初からやり直します。"));
  root.querySelectorAll("[data-preset]").forEach(button=>button.addEventListener("click",()=>{
    selects.forEach((s,i)=>s.value=button.dataset.preset==="one"&&i===1?"no":"yes");
    reset(button.dataset.preset==="one"?"Bだけ準備NGの例です。最終結果を予想してください。":"全員準備OKの例です。最終結果を予想してください。");
  }));
  selects.forEach(s=>s.addEventListener("change",()=>reset("準備結果を変更しました。最終結果を予想してください。")));
  reset();
})();
</script>

## 定義・仕組み

2相コミットでは、中心となる**調停者**と、更新に参加する**参加者**が登場します。

| 役割 | すること |
|---|---|
| 調停者 | 各参加者へ可否を問い合わせ、最終指示を出す |
| 参加者 | 更新を確定できるか回答し、最終指示に従う |

処理は2段階に分かれます。

### 第1相：準備・確認

調停者が、各参加者にコミット可能か問い合わせます。

参加者は、更新を確定できる状態なら「可」、できない場合は「不可」と回答します。

この段階では、まだ最終確定しません。

```text
調停者
→ 参加者A：コミット可能？
→ 参加者B：コミット可能？
→ 参加者C：コミット可能？
```

### 第2相：確定・中止

すべての参加者が「可」なら、調停者は全員へコミットを指示します。

```text
A：可
B：可
C：可
→ 全員コミット
```

1つでも「不可」がある場合は、全員へロールバックを指示します。

```text
A：可
B：不可
C：可
→ 全員ロールバック
```

2相コミットは、この仕組みによって、分散環境でもトランザクションの原子性を保とうとします。

```text
全サイト更新
または
全サイト未更新
```

のどちらかにそろえます。

公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)から確認できます。

## 科目Aでどう出る？

科目Aでは、問題文の表現から方式を選ばせる問題が中心です。

| 問題文の表現 | 選ぶ用語 |
|---|---|
| 複数サイトに更新可能か問い合わせる | 2相コミット |
| 全参加者の合意後に一斉に確定する | 2相コミット |
| 同じデータへの同時アクセスを制限する | 排他制御 |
| 未確定の更新を処理前へ戻す | ロールバック |
| ログを使って更新を再実行し復旧する | ロールフォワード |
| SQLや処理手順をDBMS側に保存する | ストアドプロシージャ |

試験では、次の3つを見つけます。

```text
複数サイト
全参加者へ確認
全員可なら確定
```

この3つがそろえば、2相コミットを疑います。

### 調停者と参加者を読み分ける

```text
問い合わせる側
→ 調停者

可否を回答する側
→ 参加者
```

調停者は、全参加者から「可」を受け取ったときだけコミットを指示します。

### 第1相と第2相を読み分ける

```text
第1相
→ コミット可能か確認する

第2相
→ コミットまたはロールバックを指示する
```

「確認」と「確定」を混同しないことがポイントです。

## どんな場面で使う？

2相コミットは、1つのトランザクションが複数のデータベースやサイトにまたがる場合に使います。

例えば、次のような処理です。

```text
拠点Aの在庫を減らす
＋
拠点Bの配送情報を登録する
＋
本部の売上を記録する
```

一部だけ成功すると不整合が起こるため、全体の結果をそろえる必要があります。

ただし、複数サイトとの通信や応答待ちが必要になるため、単一サイトの通常のコミットより処理は複雑になります。

### 調停者が停止するとどうなる？（ブロッキング）

例えば、送金処理で両方のDBが準備OKを返した後、最終決定を受信する前に調停者が停止したとします。

- 第1相：A銀行・B銀行ともに準備OK（まだ確定していない）。
- 第2相：調停者の障害により、参加者は最終決定が分からない。
- 復旧後：記録された決定を確認し、コミットまたは中止の結果をそろえる。

参加者は、調停者が既にコミットを決定している可能性があるため、準備OKを返した後に通信が途絶えても、独断でロールバックできません。最終決定が確認できるまで待つことがあり、これを**ブロッキング**と呼びます。

例えば PostgreSQL の2相コミットでは、準備済みトランザクションは確定または中止されるまで取得したロックを保持します（[PostgreSQL 公式ドキュメント：PREPARE TRANSACTION](https://www.postgresql.org/docs/current/sql-prepare-transaction.html)）。

2相コミットは原子性を守るための仕組みであり、障害時でも処理が必ずすぐ終了する仕組みではありません。

## よくある誤解・混同

### 2相コミットと排他制御

どちらもデータの整合性を守りますが、**防ぐ問題が異なります**。

| 用語 | 防ぎたいこと | 問題文の手掛かり |
|---|---|---|
| **2相コミット** | 複数サイトで一部だけ更新が確定する | 全サイトに問い合わせる・全員が可なら確定 |
| **排他制御** | 複数の処理が同じデータを同時更新して矛盾する | ロックする・他の処理を待たせる |

例えば、2相コミットは「A銀行では送金額を減らしたのに、B銀行では増えていない」という**サイト間の確定結果の食い違い**を防ぎます。

一方、排他制御は「同じ口座残高を2つの処理が同時に更新し、片方の変更が失われる」という**処理同士の衝突**を防ぎます。

```text
複数サイトで全員の合意を取る
→ 2相コミット

同じデータを更新中、他の処理を待たせる
→ 排他制御
```

2相コミットの処理中にロックを使う場合もあります。**両者は対立する方式ではなく、目的が違う仕組み**です。

### 2相コミットとロールバック

ロールバックは、処理を取り消して開始前の状態へ戻す操作です。

2相コミットでは、1つでも「不可」があればロールバックを指示しますが、2相コミットそのものは**全参加者へ確認して、全体の最終結果を決める方式**です。

```text
更新前ログで元に戻す
→ ロールバック

複数サイトへ可否を確認する
→ 2相コミット
```

### 2相コミットとロールフォワード

ロールフォワードは、更新後ログを使って、バックアップ取得後の更新を再実行する復旧方法です。

| 用語 | 向き |
|---|---|
| ロールバック | 更新を取り消して戻す |
| ロールフォワード | ログで更新を進めて復旧する |
| 2相コミット | 複数サイトの確定・中止をそろえる |

### 2相コミットと通常のコミット

```text
通常のコミット
→ 1つのトランザクション結果を確定する

2相コミット
→ 複数サイトの合意を確認して全体を確定する
```

「コミット」という名前だけで判断せず、複数サイトと可否確認があるかを見ます。

### 2相コミットとストアドプロシージャ

[ストアドプロシージャ](/fe/stored-procedure/)は、SQLやデータベース処理をDBMS側に保存し、クライアントからまとめて呼び出す仕組みです。

| 用語 | 判断の中心 |
|---|---|
| 2相コミット | 複数サイトの更新結果をそろえる |
| ストアドプロシージャ | DBMS側に処理を保存して呼び出す |

```text
全参加者へ更新可能か確認する
→ 2相コミット

よく使う命令群をDBMS側に保存する
→ ストアドプロシージャ
```

## まとめ（試験直前用）

- 2相コミットは、分散DBで複数サイトの更新結果をそろえる方式
- 第1相でコミット可能か確認する
- 第2相でコミットまたはロールバックを指示する
- 全参加者が可ならコミット、1つでも不可ならロールバック
- 準備OK後に最終決定が不明になると、参加者は決定待ちになることがある
- SQLや処理手順をDBMS側に保存するのはストアドプロシージャ

{% include fe_article_footer.html %}
