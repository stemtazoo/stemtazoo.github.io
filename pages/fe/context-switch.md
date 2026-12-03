---
layout: page
article_toc: true
title: コンテキストスイッチとは？プロセスの退避・選択・回復の仕組み【基本情報技術者試験】
description: コンテキストスイッチでCPUがプロセスAからBへ切り替わるときの退避・選択・回復を解説。実行・実行可能・待ち状態の違いと、段階的に操作できる教材で理解できます。
permalink: /fe/context-switch/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/context-switch.png
  width: 1200
  height: 630
  alt: "コンテキストスイッチの基本手順。プロセスAの状態を退避し、Bを選択して、Bの状態を回復する。"
tags: [fe, fe-technology, operating-system, scheduling]
fe_section: テクノロジ系
fe_subsection: オペレーティングシステム
fe_order: 63
date: 2026-11-17
last_modified_at: 2026-12-03
related_articles:
  - /fe/cpu-scheduling/
  - /fe/program-counter-interrupt/
  - /fe/internal-external-interrupts/
---

## まず結論

**コンテキストスイッチ（Context Switch）とは、CPUが実行するプロセスやスレッドを切り替えるとき、前の実行状態を保存し、次の実行状態を復元する処理**です。

基本情報技術者試験（FE）科目Aでは、あるプロセスAからBへの切替えを、代表的には **「Aの状態を退避 → 次に実行するBを選択 → Bの状態を回復」** と整理します。

<picture>
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/context-switch.png"
       width="1200" height="630"
       alt="コンテキストスイッチの基本手順。プロセスAの状態を退避し、Bを選択して、Bの状態を回復する。"
       loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

## 直感的な説明

作業中の机を思い浮かべてください。作業Aを中断して作業Bへ移るには、Aの続きから再開できるように現在の作業位置を残しておき、Bの作業位置を読み出す必要があります。

~~~text
プロセスAを実行中
  ↓ Aの途中経過を保存（退避）
次に実行するプロセスBを選択
  ↓ Bの途中経過を読み出す（回復）
プロセスBの実行を開始・再開
~~~

**Aの処理が終わったわけではありません。** Aは実行可能な状態になり、あとでCPUが割り当てられれば続きから再開できます。ここではタイマー割込みをきっかけに、AからBへ切り替える例を考えます。

## 定義・仕組み

### 何を退避・回復する？

代表的には、次のようなCPUの状態を保存・復元します。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th id="context-table-1-term" scope="col" role="columnheader">情報</th><th id="context-table-1-detail" scope="col" role="columnheader">役割</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="context-table-1-row-0" scope="row" role="rowheader" headers="context-table-1-term">プログラムカウンタ（PC）</th><td role="cell" headers="context-table-1-row-0 context-table-1-detail"><span class="study-comparison__label" aria-hidden="true">役割</span>次に実行する命令の位置を示す</td></tr>
    <tr role="row"><th id="context-table-1-row-1" scope="row" role="rowheader" headers="context-table-1-term">CPUレジスタ</th><td role="cell" headers="context-table-1-row-1 context-table-1-detail"><span class="study-comparison__label" aria-hidden="true">役割</span>計算途中の値などを保持する</td></tr>
    <tr role="row"><th id="context-table-1-row-2" scope="row" role="rowheader" headers="context-table-1-term">スタックポインタ（SP）</th><td role="cell" headers="context-table-1-row-2 context-table-1-detail"><span class="study-comparison__label" aria-hidden="true">役割</span>スタックの現在位置を示す</td></tr>
    <tr role="row"><th id="context-table-1-row-3" scope="row" role="rowheader" headers="context-table-1-term">その他の実行コンテキスト</th><td role="cell" headers="context-table-1-row-3 context-table-1-detail"><span class="study-comparison__label" aria-hidden="true">役割</span>CPUやOSが切替えに必要とする情報</td></tr>
  </tbody>
</table>

実際の保存先や保存する情報の範囲は、CPUとOSの実装によって異なります。「すべてのプログラム変数を毎回コピーする」という意味ではありません。

詳しくは[プログラムカウンタと割込み](/fe/program-counter-interrupt/)を参照してください。

### 実行・実行可能・待ちの状態を区別する

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th id="context-table-2-term" scope="col" role="columnheader">状態</th><th id="context-table-2-detail" scope="col" role="columnheader">意味</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="context-table-2-row-0" scope="row" role="rowheader" headers="context-table-2-term">実行状態（Running）</th><td role="cell" headers="context-table-2-row-0 context-table-2-detail"><span class="study-comparison__label" aria-hidden="true">意味</span>今まさにCPUを使って処理している</td></tr>
    <tr role="row"><th id="context-table-2-row-1" scope="row" role="rowheader" headers="context-table-2-term">実行可能状態（Ready）</th><td role="cell" headers="context-table-2-row-1 context-table-2-detail"><span class="study-comparison__label" aria-hidden="true">意味</span>CPUの割当てを待っている</td></tr>
    <tr role="row"><th id="context-table-2-row-2" scope="row" role="rowheader" headers="context-table-2-term">待ち状態（Waiting / Blocked）</th><td role="cell" headers="context-table-2-row-2 context-table-2-detail"><span class="study-comparison__label" aria-hidden="true">意味</span>入出力完了など、特定の事象を待っている</td></tr>
  </tbody>
</table>

今回のような**タイムスライス満了での切替え**では、Aは実行状態から実行可能状態へ移ります。**割込みが起きたら必ず待ち状態になるわけではありません。** 一方、入出力を要求して完了を待つ場合には、待ち状態へ移ることがあります。

### 切替えで何が起こる？

ここではCPUが1個で、AとBがともに実行可能な状況を単純化して考えます。Aの次の命令位置を「120」、Bの保存済みの次の命令位置を「320」とします。これらは**説明用の架空の命令位置**です。

横にスクロールすると、各段階のA・Bの状態を比較できます。

| 段階 | CPUの状況 | Aの状況 | Bの状況 |
|---|---|---|---|
| 最初 | Aを実行 | 実行状態 | 実行可能状態 |
| ① Aの状態を退避 | OSが切替え処理中 | 実行再開に必要な状態を保存 | 実行可能状態 |
| ② Bを選択 | OSが次の対象を決定 | 実行可能状態 | 選択される |
| ③ Bの状態を回復 | B用のCPU状態を復元 | 実行可能状態 | 実行開始の準備 |
| 完了 | Bを実行 | 実行可能状態 | 実行状態 |

OS自身の切替え処理を簡略化した表であり、CPUが実際に何も実行していないという意味ではありません。

### 触って覚える：AからBへ一段階ずつ切り替える
{: .article-toc-entry }

**予想：** AからBへ切り替えるとき、Bの状態を回復する前に、Aの状態を保存する必要があるのはなぜでしょうか？

「次へ」で段階を進め、**現在CPUで動く対象・AとBの状態・保存された命令位置**がどう変わるか確認してください。

<link rel="stylesheet" href="{{ '/assets/css/fe-context-switch-demo.css' | relative_url }}">

<section class="fe-context-demo" data-fe-context-demo aria-label="コンテキストスイッチのステップ教材">
  <p>「次へ」でCPUと保存されたPCの変化を見てみましょう。</p>
  <div class="fe-context-demo__step" data-context-step aria-live="polite">開始前：プロセスAがCPUで実行中</div>
  <div class="fe-context-demo__visual" aria-hidden="true">
    <div class="fe-context-demo__route">
      <span data-context-phase="0" class="is-current">A実行</span><span data-context-phase="1">退避</span><span data-context-phase="2">選択</span><span data-context-phase="3">回復</span><span data-context-phase="4">B実行</span>
    </div>
    <div class="fe-context-demo__chip" data-context-chip data-owner="a"><strong>CPU</strong><span data-context-chip-value>A・PC=120</span></div>
    <div class="fe-context-demo__transfer" data-context-transfer>Aを実行中・BはCPU待ち</div>
    <div class="fe-context-demo__storage">
      <div data-context-store-a data-kind="a"><strong>プロセスA</strong><span data-context-store-a-value>未退避</span></div>
      <div data-context-store-b data-kind="b"><strong>プロセスB</strong><span data-context-store-b-value>保存 PC=320</span></div>
    </div>
  </div>
  <div class="fe-context-demo__actions">
    <button type="button" data-context-next>次へ：Aの退避</button>
    <button type="button" data-context-back disabled>一つ戻る</button>
    <button type="button" data-context-reset>最初に戻す</button>
  </div>
  <div class="fe-context-demo__grid">
    <div class="fe-context-demo__panel">
      <h4>CPUとOS</h4>
      <p data-context-cpu>CPU：Aを実行中（PC=120）</p>
      <p data-context-action>割込み前。Aの命令を実行しています。</p>
    </div>
    <div class="fe-context-demo__panel">
      <h4>プロセスの状態</h4>
      <p data-context-a>A：実行状態（PC=120）</p>
      <p data-context-b>B：実行可能状態（保存済みPC=320）</p>
    </div>
  </div>
  <p class="fe-context-demo__note" data-context-note>見るポイント：切替え前にAの状態を保存し、Bの保存済み状態を復元します。</p>
  <noscript><p>JavaScriptが無効でも、直前の手順表と次の流れで学習できます：Aが実行中 → Aを退避 → Bを選択 → Bの状態を回復 → Bが実行中。Aの再開位置は保存されます。</p></noscript>
</section>
<script src="{{ '/assets/js/fe-context-switch-demo.js' | relative_url }}" defer></script>

**見るポイント：** 切替えの前後では、CPUを使うプロセスがAからBへ変わります。一方、Aの再開に必要な情報は保存されたままなので、後から続きに戻れます。

### 割込みとコンテキストスイッチは同じ？

**同じではありません。** 割込み（Interrupt）は、CPUに処理の中断や優先的な対応が必要だと知らせる仕組みです。コンテキストスイッチは、**実行するプロセスなどを別のものへ切り替える処理**を指します。

例えば、割込み処理後に元のAへ戻るだけなら、**AからBへのプロセス切替えは起きていません**。逆に、タイマー割込みなどを契機にOSがBを選べば、プロセス切替えが起こります。詳しくは[内部割込みと外部割込み](/fe/internal-external-interrupts/)を参照してください。

## 科目Aでどう出る？

「プロセスAの実行中に割込みが発生し、プロセスBへCPU使用権を移す」という条件なら、次の順を基本として判断します。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th id="context-table-3-term" scope="col" role="columnheader">処理</th><th id="context-table-3-detail" scope="col" role="columnheader">なぜ必要？</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="context-table-3-row-0" scope="row" role="rowheader" headers="context-table-3-term">退避（Save）</th><td role="cell" headers="context-table-3-row-0 context-table-3-detail"><span class="study-comparison__label" aria-hidden="true">なぜ必要？</span>Aをあとから再開できるようにする</td></tr>
    <tr role="row"><th id="context-table-3-row-1" scope="row" role="rowheader" headers="context-table-3-term">選択（Select）</th><td role="cell" headers="context-table-3-row-1 context-table-3-detail"><span class="study-comparison__label" aria-hidden="true">なぜ必要？</span>次にCPUを割り当てるBを決める</td></tr>
    <tr role="row"><th id="context-table-3-row-2" scope="row" role="rowheader" headers="context-table-3-term">回復（Restore）</th><td role="cell" headers="context-table-3-row-2 context-table-3-detail"><span class="study-comparison__label" aria-hidden="true">なぜ必要？</span>Bの続きから実行できる状態にする</td></tr>
  </tbody>
</table>

現実のOSでは、割込み入口でのレジスタ保存・スケジューラによる選択・切替え処理の詳細は実装によって異なることがあります。**上の順序は基本的な学習用の整理**であり、すべてのOSの命令実行順序を規定するものではありません。

### オリジナル確認問題
{: .article-toc-entry }

CPUでタスクPを実行中にタイマー割込みが発生し、OSがタスクQへ実行を切り替える。学習用に、PのCPU状態の退避、次に実行するタスクの選択、QのCPU状態の回復を、それぞれ1つの操作として示す場合、最も適切な順序はどれか。

- ア：Qの状態を回復 → Pの状態を退避 → Qを選択
- イ：Pの状態を退避 → Qを選択 → Qの状態を回復
- ウ：Qを選択 → Qの状態を回復 → Pの状態を退避
- エ：Qの状態を回復 → Qを選択 → Pの状態を退避

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

まずPの状態を退避して再開情報を残します。次に実行可能なタスクからQを選び、Qの保存済みの状態を回復して実行を再開します。選択される前にQの状態を回復したり、Pの状態を保存せず上書きしたりするのは、この単純化モデルでは不適切です。

</details>

## どんな場面で使う？

複数のアプリケーションを交互に実行するOSで使われます。たとえば、ブラウザの処理からエディタの処理へCPU使用権が移るときなどです。

ただし、切替え処理そのものにも保存・復元などの**オーバーヘッド**が発生します。CPUの割当て方や処理順序の詳細は[CPUスケジューリング方式](/fe/cpu-scheduling/)で学びます。

## よくある誤解・混同

### 割込みが発生したら必ず別のプロセスへ切り替わる？

違います。割込み処理後、元のプロセスの実行をそのまま再開する場合もあります。

### プロセスAは切替え時点で終了する？

違います。Aは実行を中断しても、必要な状態が保存されていれば後で続きを再開できます。

### Aの情報を回復してからBを選ぶ？

違います。この例で次に実行するのはBなので、**回復するのはBの状態**です。Aについては再開用の状態を**退避**します。

### タイマー割込みの後、Aは必ず待ち状態になる？

違います。CPUの順番待ちなら実行可能状態です。I/O完了などを待つ場合の待ち状態とは区別します。

## まとめ（試験直前用）

- **コンテキストスイッチは、実行するプロセスを別のプロセスへ切り替えるときの状態保存・復元の処理**。
- FEの基本手順は **退避 → 選択 → 回復**。
- 保存するのは、PCやレジスタなど再開に必要なCPU状態。
- 実行可能状態はCPU待ち、待ち状態は事象待ち。
- **割込みは切替えのきっかけになり得るが、割込み＝必ずプロセス切替えではない**。

## 参考リンク

- [IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) — 公式試験案内・出題範囲。

{% include fe_article_footer.html %}
