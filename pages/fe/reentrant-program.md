---
layout: page
title: 再入可能とは？再帰的・再使用可能・再配置可能との違い【基本情報技術者試験】
description: 再入可能（リエントラント）を「実行中でも別の処理から再度呼び出されて正しく動作できる性質」として整理し、再帰的・再使用可能・再配置可能との違いを、同時呼出し・自己呼出し・再利用・再配置の判断軸でFE科目A向けに解説します。
permalink: /fe/reentrant-program/
tags: [fe, fe-technology, programming, software]
fe_section: テクノロジ系
fe_subsection: ソフトウェア
fe_order: 170
date: 2026-08-14
last_modified_at: 2026-12-23
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/reentrant-program.png
  width: 1734
  height: 907
  alt: "タスクAとタスクBが共通の手続を呼び出し、それぞれのデータA・データBを分離して持つため、実行中の再呼出しでも互いの途中状態を壊さない。"
---

## まず結論

再入可能とは、**あるプログラムが実行中でも、別の処理から再度呼び出されて正しく動作できる性質**です。

再入可能は、英語では **reentrant（リエントラント）** と呼ばれます。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/reentrant-program.png" width="1734" height="907" alt="タスクAとタスクBが共通の手続を呼び出し、それぞれのデータA・データBを分離して持つため、実行中の再呼出しでも互いの途中状態を壊さない。" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

基本情報技術者試験では、次の4語を切り分けられるようにしておくと判断しやすくなります。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="reentrant-table-1-c0" scope="col" role="columnheader">用語</th><th id="reentrant-table-1-c1" scope="col" role="columnheader">一言でいうと</th><th id="reentrant-table-1-c2" scope="col" role="columnheader">問題文の合図</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="reentrant-table-1-r0" headers="reentrant-table-1-c0" scope="row" role="rowheader">再入可能（リエントラント）</th><td role="cell" headers="reentrant-table-1-r0 reentrant-table-1-c1"><span class="study-comparison__label" aria-hidden="true">一言でいうと</span>同時に呼ばれても安全</td><td role="cell" headers="reentrant-table-1-r0 reentrant-table-1-c2"><span class="study-comparison__label" aria-hidden="true">問題文の合図</span>同時実行、並行、干渉しない</td></tr>
    <tr role="row"><th id="reentrant-table-1-r1" headers="reentrant-table-1-c0" scope="row" role="rowheader">再帰的（リカーシブ）</th><td role="cell" headers="reentrant-table-1-r1 reentrant-table-1-c1"><span class="study-comparison__label" aria-hidden="true">一言でいうと</span>自分自身を呼び出す</td><td role="cell" headers="reentrant-table-1-r1 reentrant-table-1-c2"><span class="study-comparison__label" aria-hidden="true">問題文の合図</span>再帰、自己呼出し</td></tr>
    <tr role="row"><th id="reentrant-table-1-r2" headers="reentrant-table-1-c0" scope="row" role="rowheader">再使用可能（リユーザブル）</th><td role="cell" headers="reentrant-table-1-r2 reentrant-table-1-c1"><span class="study-comparison__label" aria-hidden="true">一言でいうと</span>実行後に再び使える</td><td role="cell" headers="reentrant-table-1-r2 reentrant-table-1-c2"><span class="study-comparison__label" aria-hidden="true">問題文の合図</span>再使用、再ロード不要</td></tr>
    <tr role="row"><th id="reentrant-table-1-r3" headers="reentrant-table-1-c0" scope="row" role="rowheader">再配置可能（リロケータブル）</th><td role="cell" headers="reentrant-table-1-r3 reentrant-table-1-c1"><span class="study-comparison__label" aria-hidden="true">一言でいうと</span>配置場所を変えて使える</td><td role="cell" headers="reentrant-table-1-r3 reentrant-table-1-c2"><span class="study-comparison__label" aria-hidden="true">問題文の合図</span>再配置、別アドレス</td></tr>
  </tbody>
</table>

試験中は、次の対応で切るのが最も簡単です。

- **同時に呼ばれても大丈夫**：再入可能

- **自分自身を呼ぶ**：再帰的

- **もう一度使える**：再使用可能

- **別のアドレスへ移して使える**：再配置可能

## 直感的な説明

同じ手順書を、2人が同時に使う場面を考えます。

手順書の中に、利用者ごとに分けずに共有して書き換えるメモ欄があるとします。

利用者Aがメモを書く  
↓  
利用者Bも同じ欄を書き換える  
↓  
Aの途中状態が壊れる

これでは、同時に使うと正しく動きません。

一方、利用者ごとの途中状態を別々に持てるなら、同じ手順書を同時に使っても互いに干渉しません。

```text
共通の処理手順
├─ 利用者Aの状態
└─ 利用者Bの状態

→ 同時に使っても干渉しない
```

これが再入可能のイメージです。

重要なのは、**「複数回使える」ではなく「重なって呼び出されても安全」**という点です。

FEの問題では、さらに **「手続部分は共有し、呼出しごとのデータを分離する」** という説明が再入可能の重要な判断材料になります。

```text
              共通の手続部分
             ↗            ↖
       プロセスA          プロセスB
       データA            データB
```

処理手順は共有しても、途中状態は混ぜません。

同じ処理を複数のプロセスが利用しても、それぞれのデータを分けて持てれば、互いの途中状態を壊しにくくなります。

## 定義・仕組み

再入可能なプログラムは、ある実行が終わる前に別の実行から再び呼び出されても、各実行が互いに影響せず正しく動作できます。

```text
タスクA ─┐
          ├→ 同じ処理X
タスクB ─┘
```

このとき、処理Xが途中経過を共有して無秩序に書き換えると、結果が壊れる可能性があります。

そのため、再入可能な処理では、次のような考え方が重要になります。

- 呼出しごとの状態を分ける
- 共有する書換え可能データを安易に使わない
- 引数やローカル変数など、呼出しごとに分かれる状態を利用する

FE試験では実装条件を細かく暗記するより、**「複数の処理から重なって呼び出されても干渉しない」**という意味を押さえることが優先です。

### 触って覚える：途中状態が上書きされるとどうなる？

入力値を一時変数に保存し、その値を2倍にして返す処理を考えます。タスクAの入力は10（期待値20）、タスクBの入力は20（期待値40）です。

見るポイント：まず「次の処理へ」を押して、Aの処理途中でBが値を保存したときの変数と結果を確認しましょう。その後、個別変数に切り替えて比較します。

<div id="reentrant-demo" style="border:1px solid #aab5c0;border-radius:10px;padding:12px;margin:16px 0;">
  <label for="reentrant-mode">一時変数の持ち方</label>
  <select id="reentrant-mode" disabled style="max-width:100%;margin:8px 0;">
    <option value="shared">共有変数（1つのメモ欄）</option>
    <option value="local">個別変数（呼出しごとのメモ欄）</option>
  </select>
  <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:8px 0;">
    <div style="border:2px solid #3677b5;border-radius:8px;padding:8px;overflow-wrap:anywhere;">
      <strong>タスクA</strong><p>入力：10<br>期待値：20</p><p id="reentrant-a">結果：未実行</p>
    </div>
    <div style="border:2px solid #258477;border-radius:8px;padding:8px;overflow-wrap:anywhere;">
      <strong>タスクB</strong><p>入力：20<br>期待値：40</p><p id="reentrant-b">結果：未実行</p>
    </div>
  </div>
  <p id="reentrant-memory">共有変数：未設定</p>
  <p id="reentrant-event" role="status" aria-live="polite">開始前（0 / 4）</p>
  <div style="display:flex;flex-wrap:wrap;gap:8px;">
    <button type="button" id="reentrant-next" disabled style="padding:10px 14px;background:#245b91;color:white;border:1px solid #245b91;border-radius:6px;">次の処理へ</button>
    <button type="button" id="reentrant-reset" disabled style="padding:10px 14px;">同じ条件で最初から</button>
  </div>
  <noscript>操作にはJavaScriptが必要です。以下の説明で結果を確認できます。</noscript>
</div>
<script>
(function () {
  'use strict';
  const root = document.getElementById('reentrant-demo');
  if (!root) return;
  const el = (name) => root.querySelector('#reentrant-' + name);
  const mode = el('mode'), next = el('next'), reset = el('reset');
  let step = 0, shared = null, a = null, b = null, resultA = null, resultB = null;
  const show = (v) => v === null ? '未設定' : String(v);
  function render() {
    const local = mode.value === 'local';
    el('memory').textContent = local ? '個別変数 A：' + show(a) + ' ／ B：' + show(b) : '共有変数：' + show(shared);
    el('a').textContent = resultA === null ? '結果：未実行' : '結果：' + resultA + (resultA === 20 ? '（✓ 正しい）' : '（✕ 誤り）');
    el('b').textContent = resultB === null ? '結果：未実行' : '結果：' + resultB + (resultB === 40 ? '（✓ 正しい）' : '（✕ 誤り）');
    const messages = ['開始前', 'Aが10を保存', local ? 'Bが自身の変数に20を保存（Aは10のまま）' : 'Bが共有変数を20に上書き', local ? 'Aが10を2倍して20を返す' : 'Aが上書きされた20を2倍して40を返す（期待値20と不一致）', local ? 'Bも40を返す。両方とも正しい' : 'Bは40を返すが、Aの結果は誤り'];
    el('event').textContent = '手順 ' + step + ' / 4：' + messages[step];
    next.disabled = step === 4;
  }
  function restart() {
    step = 0; shared = a = b = resultA = resultB = null; render();
  }
  next.addEventListener('click', function () {
    if (step === 4) return;
    step += 1;
    const local = mode.value === 'local';
    if (step === 1) { if (local) a = 10; else shared = 10; }
    if (step === 2) { if (local) b = 20; else shared = 20; }
    if (step === 3) resultA = 2 * (local ? a : shared);
    if (step === 4) resultB = 2 * (local ? b : shared);
    render();
  });
  mode.addEventListener('change', restart);
  reset.addEventListener('click', restart);
  mode.disabled = reset.disabled = false;
  restart();
}());
</script>

共有変数の場合、Bが20に上書きしてからAが計算すると、Aは期待値20ではなく40を返します。個別変数の場合、Aは10、Bは20を保持できるため、Aは20、Bは40を返します。この例では呼出しごとに途中状態を分けることで干渉を防げます。

### 再帰的（リカーシブ）

再帰的とは、**処理の中から自分自身を呼び出せる性質**です。

```text
f()
 └→ f()
      └→ f()
```

これは同時実行の安全性ではなく、**自己呼出し**の話です。

再帰処理の実行順序や終了条件は、[再帰処理とは？呼び出しと戻りを追う方法](/fe/recursion/)で詳しく整理しています。

### 再使用可能（リユーザブル）

再使用可能とは、**一度実行したプログラムを、再ロードなどの特別な準備をせず再び使用できる性質**です。

1回目の実行  
↓  
終了  
↓  
再び実行

ポイントは、**1回目が終わってから2回目を使える**という再使用の話であり、同時に使えるかどうかとは別です。

再使用できる  
≠  
同時に使用しても安全

<svg viewBox="0 0 320 206" role="img" aria-label="再使用の例はAの終了後にBが開始し、再入の例はAの終了前にBが開始する" style="width:100%;height:auto;max-width:560px;display:block;margin:16px auto;">
  <g fill="currentColor" font-size="13"><text x="8" y="17">再使用可能だけの場合の例</text><text x="8" y="42">A</text><text x="8" y="68">B</text><text x="8" y="115">再入可能の場合の例</text><text x="8" y="140">A</text><text x="8" y="166">B</text></g>
  <g fill="#3677b5"><rect x="32" y="25" width="110" height="22" rx="4"/><rect x="32" y="123" width="174" height="22" rx="4"/></g>
  <g fill="#258477"><rect x="148" y="51" width="126" height="22" rx="4"/><rect x="112" y="149" width="162" height="22" rx="4"/></g>
  <g fill="white" font-size="12" text-anchor="middle"><text x="87" y="40">実行</text><text x="211" y="66">実行</text><text x="119" y="138">実行中</text><text x="193" y="164">実行</text></g>
  <g stroke="currentColor" fill="none"><path d="M32 84 H291 l-6 -4 m6 4 l-6 4"/><path d="M32 188 H291 l-6 -4 m6 4 l-6 4"/><path d="M112 173 v5 h94 v-5" stroke-dasharray="3 2"/></g>
  <g fill="currentColor" font-size="11"><text x="280" y="99">時間</text><text x="280" y="202">時間</text><text x="117" y="202">実行期間が重なる</text></g>
</svg>

再入可能では、Aの終了前にBが開始しても正しく動作できることが重要です。時間軸は呼出しから終了までの期間を表し、CPUを常に同時に使用するという意味ではありません。

### 再配置可能（リロケータブル）

再配置可能とは、**プログラムを主記憶上の別のアドレスへ配置しても実行できる性質**です。

- **アドレス1000番地に配置**：実行可能

- **アドレス5000番地に配置**：実行可能

これは実行回数や同時実行ではなく、**メモリ上の配置場所**の話です。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="reentrant-table-2-c0" scope="col" role="columnheader">種類</th><th id="reentrant-table-2-c1" scope="col" role="columnheader">判断の合図</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="reentrant-table-2-r0" headers="reentrant-table-2-c0" scope="row" role="rowheader">静的再配置可能</th><td role="cell" headers="reentrant-table-2-r0 reentrant-table-2-c1"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>ロード時にアドレスを調整する</td></tr>
    <tr role="row"><th id="reentrant-table-2-r1" headers="reentrant-table-2-c0" scope="row" role="rowheader">動的再配置可能</th><td role="cell" headers="reentrant-table-2-r1 reentrant-table-2-c1"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>実行中も配置場所を変更できる</td></tr>
  </tbody>
</table>

詳しくは[再配置の仕組み](/fe/relocation/)を参照してください。

### 4語を比較する
{: #program-properties-comparison}

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="reentrant-table-3-c0" scope="col" role="columnheader">性質</th><th id="reentrant-table-3-c1" scope="col" role="columnheader">判断する観点</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="reentrant-table-3-r0" headers="reentrant-table-3-c0" scope="row" role="rowheader">再入可能</th><td role="cell" headers="reentrant-table-3-r0 reentrant-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断する観点</span>実行中の再呼出しでも正しく動くか</td></tr>
    <tr role="row"><th id="reentrant-table-3-r1" headers="reentrant-table-3-c0" scope="row" role="rowheader">再帰的</th><td role="cell" headers="reentrant-table-3-r1 reentrant-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断する観点</span>自分自身を呼び出すか</td></tr>
    <tr role="row"><th id="reentrant-table-3-r2" headers="reentrant-table-3-c0" scope="row" role="rowheader">再使用可能</th><td role="cell" headers="reentrant-table-3-r2 reentrant-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断する観点</span>終了後、再ロードせずに使えるか</td></tr>
    <tr role="row"><th id="reentrant-table-3-r3" headers="reentrant-table-3-c0" scope="row" role="rowheader">再配置可能</th><td role="cell" headers="reentrant-table-3-r3 reentrant-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断する観点</span>主記憶上の配置アドレスを変えられるか</td></tr>
  </tbody>
</table>

このテーマは、基本情報技術者試験の「ソフトウェア」「オペレーティングシステム」と関係します。公式の出題範囲やシラバスは、[IPA：試験要綱・シラバスについて](https://www.ipa.go.jp/shiken/syllabus/gaiyou.html)から確認できます。

## 科目Aでどう出る？

科目Aでは、説明文から該当するプログラムの性質を選ばせる問題が出ます。

長い定義文を丸暗記するより、中心となる言葉を拾います。

複数のプロセスやタスクから同時に呼び出す  
互いに干渉しない  
→ 再入可能

- **自分自身を呼び出す**：再帰的

- **実行後に再ロードせず再び使える**：再使用可能

- **主記憶上の別の場所へ配置しても実行できる**：再配置可能

### 「手続部分」と「データ部分」が出たらどう考える？

問題文に、**手続部分とデータ部分を分離し、データをプロセスごとに持つ**という説明があれば、再入可能を考えます。

- **手続部分**：複数の処理で共有

- **データ部分**：プロセスごとに分ける

結果  
→ 同じ手続へ重なって入っても状態が混ざりにくい  
→ 再入可能

ここでのポイントは、単に「プログラムを分割する」ことではありません。**同時・並行して利用したときに、各呼出しの状態を混ぜないための分離**だと考えます。

### 「再」という文字だけで判断しない

4語とも日本語では「再」が付くため、文字だけで覚えると混同しやすくなります。

- **再入可能**：実行中にもう一度入れる

- **再帰的**：自分自身へ戻って呼ぶ

- **再使用可能**：もう一度使う

- **再配置可能**：場所を変える

**何が再び起きるのか**を見るのがポイントです。

### 並行処理という言葉があれば再入可能を疑う

複数のタスクやプロセスが同じ処理を重なって利用する説明なら、まず再入可能を疑います。

OSが複数タスクへCPUを割り当てる仕組み自体は、[CPUスケジューリング方式とは？](/fe/cpu-scheduling/)で整理しています。

- **複数タスクを実行する順番を決める**：CPUスケジューリング

- **同じ処理を重なって使っても安全**：再入可能

役割は別なので混同しないようにします。

## どんな場面で使う？

再入可能性は、同じ処理が複数のタスクやスレッドから使われる可能性がある場面で重要です。

例えば、

- OSの共通処理
- ライブラリ関数
- マルチスレッドプログラム
- サーバプログラム
- 割込み処理で呼ばれる関数

などです。

複数の処理を本当に同時に実行できるハードウェアのイメージは、[マルチコアプロセッサとは？](/fe/multicore-processor/)も合わせて読むと理解しやすくなります。

ただし、マルチコアであることと再入可能であることは別です。

- **マルチコア**：複数の処理を並列実行できるハードウェア側の仕組み

- **再入可能**：同じ処理が重なって呼ばれても安全というプログラム側の性質

## よくある誤解・混同

### 再入可能と再帰的は同じ？

違います。

- **再入可能**：複数の実行主体から重なって呼び出されても安全

- **再帰的**：自分自身を呼び出す

「再び呼ばれる」という点だけで混同しないようにします。

### 再使用可能なら再入可能でもある？

必ずしもそうではありません。

一度の実行が終わったあとに再使用できても、2つの実行を重ねたときに共有状態が壊れるなら再入可能ではありません。

- **順番に何度も使える**：再使用可能

- **重ねて使っても安全**：再入可能

### 再配置可能は物理的な場所を変えること？

違います。

ここでいう「場所」は、**主記憶上の配置アドレス**です。

PCやサーバそのものを別の場所へ移動する話ではありません。

### オーバーレイとの違い

オーバーレイは、**大きなプログラムを複数の部分に分け、実行時に必要な部分だけ主記憶へ読み込む方式**です。再入可能とは、解決する問題が異なります。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="reentrant-table-4-c0" scope="col" role="columnheader">判断する用語</th><th id="reentrant-table-4-c1" scope="col" role="columnheader">問題文の合図</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="reentrant-table-4-r0" headers="reentrant-table-4-c0" scope="row" role="rowheader"><strong>再入可能</strong></th><td role="cell" headers="reentrant-table-4-r0 reentrant-table-4-c1"><span class="study-comparison__label" aria-hidden="true">問題文の合図</span>複数のタスクから重なって呼び出されても正しい結果を返す</td></tr>
    <tr role="row"><th id="reentrant-table-4-r1" headers="reentrant-table-4-c0" scope="row" role="rowheader">再帰的</th><td role="cell" headers="reentrant-table-4-r1 reentrant-table-4-c1"><span class="study-comparison__label" aria-hidden="true">問題文の合図</span>手続の中から自分自身を呼び出す</td></tr>
    <tr role="row"><th id="reentrant-table-4-r2" headers="reentrant-table-4-c0" scope="row" role="rowheader">再配置可能</th><td role="cell" headers="reentrant-table-4-r2 reentrant-table-4-c1"><span class="study-comparison__label" aria-hidden="true">問題文の合図</span>主記憶の別アドレスへ配置して実行する</td></tr>
    <tr role="row"><th id="reentrant-table-4-r3" headers="reentrant-table-4-c0" scope="row" role="rowheader"><strong>オーバーレイ</strong></th><td role="cell" headers="reentrant-table-4-r3 reentrant-table-4-c1"><span class="study-comparison__label" aria-hidden="true">問題文の合図</span>主記憶に収まらないプログラムの必要部分だけを読み込む</td></tr>
  </tbody>
</table>

特に、**「プログラムを分割する」だけで再入可能と判断しない**ことが大切です。

- **手続部分を共有し、呼出しごとのデータを分ける**：再入可能（同時利用で状態を混ぜない）

- **必要なプログラム部分を交代で読み込む**：オーバーレイ（主記憶を節約する）

オーバーレイの仕組みは、[オーバーレイ・ページング・スワッピング](/fe/overlay-paging-swapping/)で詳しく整理しています。

### 再入可能なら必ずスレッドセーフ？

完全に同じ意味ではありません。

再入可能は、実行中に再度呼び出されても正しく動ける性質です。

スレッドセーフは、複数スレッドから同時に利用しても正しく動作することを広く表す言葉です。

FEでは、まず次の判断で十分です。

- **実行中に別の処理から再度呼び出されても正しく動く**：再入可能

### 再入可能なら共有資源の競合は絶対に起こらない？

そういう意味ではありません。

再入可能は、**その処理が重なって呼び出されても正しく動くように設計されている性質**を表します。

システム全体で共有資源の競合そのものが存在しない、という意味ではありません。

## まとめ（試験直前用）

- **再入可能**：実行中でも別の処理から再度呼び出されて正しく動く
- **再帰的**：自分自身を呼び出す
- **再使用可能**：実行後に再び使用できる
- **再配置可能**：主記憶上の別アドレスへ再配置できる
- 「同時」「並行」「干渉しない」が出たら再入可能を第一候補にする
- 4語は、**同時呼出し・自己呼出し・再使用・再配置**のどれを説明しているかで切り分ける

一言で覚えるなら、

> **同時なら再入可能、自分なら再帰、もう一度なら再使用、場所なら再配置。**

{% include fe_article_footer.html %}
