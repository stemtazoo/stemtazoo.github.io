---
layout: page
title: タスクスケジューリング方式とは？プリエンプティブとノンプリエンプティブの違い【基本情報技術者試験】
description: タスクスケジューリング方式を、OSが実行中タスクを中断できるプリエンプティブ方式と、タスクが自らCPUを手放すまで切り替えないノンプリエンプティブ方式に分けて整理し、ラウンドロビン、優先順位、残余処理時間順との違いをFE試験向けに解説します。
permalink: /fe/task-scheduling/
tags: [fe, fe-technology, operating-system, scheduling]
fe_section: テクノロジ系
fe_subsection: オペレーティングシステム
fe_order: 20
date: 2026-07-05
last_modified_at: 2026-12-25
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/task-scheduling.png
  width: 1734
  height: 907
  alt: "プリエンプティブ方式では実行中のタスクAをOSが中断してBを実行し、Aを再開できる例、ノンプリエンプティブ方式ではAがCPUを手放すまで待ってBへ切り替える例を比較した図。"
related_articles:
  - /fe/job-vs-task/
  - /fe/preemptive-scheduling/
  - /fe/cpu-scheduling/
---

## まず結論

タスクスケジューリング方式とは、**OSが、どのタスクにCPUを使わせるかを決める方法**です。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/task-scheduling.png" width="1734" height="907" alt="プリエンプティブ方式では実行中のタスクAをOSが中断してBを実行し、Aを再開できる例、ノンプリエンプティブ方式ではAがCPUを手放すまで待ってBへ切り替える例を比較した図。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

基本情報技術者試験では、まず次のように切り分けます。

```text
OSが実行中タスクを途中で止められる → プリエンプティブ
タスクがCPUを手放すまで待つ       → ノンプリエンプティブ
```

「実行中のタスクが、自分で待ち状態に移るか終了するまで、他のタスクを実行できない」と出たら、**ノンプリエンプティブ** と判断します。

このページは、**プリエンプティブとノンプリエンプティブの違いを理解する入口記事**です。到着順・ラウンドロビン・処理時間順・優先度方式の比較は[CPUスケジューリング方式](/fe/cpu-scheduling/)、プリエンプティブ方式の状態遷移は[プリエンプティブスケジューリング](/fe/preemptive-scheduling/)で確認できます。

## 直感的な説明

CPUは、同時にたくさんのタスクを実行しているように見えます。

でも実際には、CPUを使うタスクを短い時間で切り替えながら処理しています。

ここで大事なのは、**誰の判断でタスクを切り替えるか** です。

```text
OSの判断で切り替える
→ プリエンプティブ

プログラム側がCPUを手放すまで待つ
→ ノンプリエンプティブ
```

たとえるなら、プリエンプティブは先生が時間を見て発表者を交代させるイメージです。

ノンプリエンプティブは、発表者が話し終わるまで、次の人に交代できないイメージです。

英語では、preemptive は「先に割り込む」、non-preemptive は「割り込まない」という感覚です。

## 定義・仕組み

タスクスケジューリングでは、OSが実行可能状態のタスクの中から、次に実行するタスクを選びます。

代表的な用語を整理すると、次のようになります。

<table class="study-comparison study-comparison--stack" role="table" aria-label="用語・判断のポイント">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-task-scheduling-definition-c0">用語</th><th role="columnheader" scope="col" id="fe-task-scheduling-definition-c1">判断のポイント</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-definition-r0" headers="fe-task-scheduling-definition-c0">プリエンプティブ</th>
      <td role="cell" headers="fe-task-scheduling-definition-r0 fe-task-scheduling-definition-c1"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>OSが実行中タスクを中断して、別のタスクに切り替えられる</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-definition-r1" headers="fe-task-scheduling-definition-c0">ノンプリエンプティブ</th>
      <td role="cell" headers="fe-task-scheduling-definition-r1 fe-task-scheduling-definition-c1"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>実行中タスクがCPUを手放すまで、他のタスクへ切り替えない</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-definition-r2" headers="fe-task-scheduling-definition-c0">ラウンドロビン方式</th>
      <td role="cell" headers="fe-task-scheduling-definition-r2 fe-task-scheduling-definition-c1"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>一定時間ごとに順番にCPUを割り当てる</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-definition-r3" headers="fe-task-scheduling-definition-c0">優先順位方式</th>
      <td role="cell" headers="fe-task-scheduling-definition-r3 fe-task-scheduling-definition-c1"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>優先度が高いタスクを先に実行する</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-definition-r4" headers="fe-task-scheduling-definition-c0">残余処理時間順方式</th>
      <td role="cell" headers="fe-task-scheduling-definition-r4 fe-task-scheduling-definition-c1"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>残りの処理時間が短いタスクを先に実行する</td>
    </tr>
  </tbody>
</table>

タスクの状態は、ざっくり次のように考えると分かりやすいです。

- **実行可能状態：** CPUを使える順番を待っている
- **実行状態：** 今CPUを使っている
- **待ち状態：** 入出力などを待っていて、すぐには実行できない

### スケジューリングとディスパッチの違い

「次に実行するタスクを決めること」と「実際にCPUを割り当てること」は、別の役割です。

<table class="study-comparison study-comparison--stack" role="table" aria-label="スケジューリング関連用語の役割と試験での目印">
  <thead role="rowgroup">
    <tr role="row">
      <th role="columnheader" scope="col" id="fe-task-scheduling-role-c0">用語</th>
      <th role="columnheader" scope="col" id="fe-task-scheduling-role-c1">役割</th>
      <th role="columnheader" scope="col" id="fe-task-scheduling-role-c2">試験での目印</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-role-r0" headers="fe-task-scheduling-role-c0">スケジューリング</th>
      <td role="cell" headers="fe-task-scheduling-role-r0 fe-task-scheduling-role-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>次に実行するタスクを選ぶ</td>
      <td role="cell" headers="fe-task-scheduling-role-r0 fe-task-scheduling-role-c2"><span class="study-comparison__label" aria-hidden="true">試験での目印</span>実行順序、優先度、時間片</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-role-r1" headers="fe-task-scheduling-role-c0">ディスパッチ</th>
      <td role="cell" headers="fe-task-scheduling-role-r1 fe-task-scheduling-role-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>選ばれた実行可能タスクにCPUを割り当て、実行へ移す</td>
      <td role="cell" headers="fe-task-scheduling-role-r1 fe-task-scheduling-role-c2"><span class="study-comparison__label" aria-hidden="true">試験での目印</span>CPUの使用権を割り当てる</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-role-r2" headers="fe-task-scheduling-role-c0">コンテキスト</th>
      <td role="cell" headers="fe-task-scheduling-role-r2 fe-task-scheduling-role-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>タスクを再開するために必要な実行状態の情報</td>
      <td role="cell" headers="fe-task-scheduling-role-r2 fe-task-scheduling-role-c2"><span class="study-comparison__label" aria-hidden="true">試験での目印</span>レジスタの値など</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-role-r3" headers="fe-task-scheduling-role-c0">コンテキストスイッチ</th>
      <td role="cell" headers="fe-task-scheduling-role-r3 fe-task-scheduling-role-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>切替えに伴って実行状態を保存・復元する</td>
      <td role="cell" headers="fe-task-scheduling-role-r3 fe-task-scheduling-role-c2"><span class="study-comparison__label" aria-hidden="true">試験での目印</span>保存、復元、タスク切替え</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-role-r4" headers="fe-task-scheduling-role-c0">マルチタスク</th>
      <td role="cell" headers="fe-task-scheduling-role-r4 fe-task-scheduling-role-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>複数タスクを並行して進める仕組み</td>
      <td role="cell" headers="fe-task-scheduling-role-r4 fe-task-scheduling-role-c2"><span class="study-comparison__label" aria-hidden="true">試験での目印</span>同時に動いているように見える</td>
    </tr>
  </tbody>
</table>

例えば、実行可能状態のタスクA・B・Cがあるとします。

```text
タスクA・B・Cが実行可能状態
           ↓
スケジューリング：次はBと決める
           ↓
ディスパッチ：BにCPUを割り当てる
           ↓
タスクBが実行状態になる
```

前のタスクから切り替えるときには、必要に応じてコンテキストの保存・復元も行います。

**試験では「選ぶ＝スケジューリング」「CPUを割り当てる＝ディスパッチ」** と判断すると、似た選択肢を区別できます。

#### 具体例で判断する練習

次の説明はどの用語でしょうか。先に自分で考えてから答えを確認してください。

<table class="study-comparison study-comparison--stack" role="table" aria-label="説明・答え・判断の理由">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-task-scheduling-practice-c0">説明</th><th role="columnheader" scope="col" id="fe-task-scheduling-practice-c1">答え</th><th role="columnheader" scope="col" id="fe-task-scheduling-practice-c2">判断の理由</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-practice-r0" headers="fe-task-scheduling-practice-c0">① 優先度を比較し、次に実行する仕事を決める</th>
      <td role="cell" headers="fe-task-scheduling-practice-r0 fe-task-scheduling-practice-c1"><span class="study-comparison__label" aria-hidden="true">答え</span>スケジューリング</td>
      <td role="cell" headers="fe-task-scheduling-practice-r0 fe-task-scheduling-practice-c2"><span class="study-comparison__label" aria-hidden="true">判断の理由</span>実行する順番を決めている</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-practice-r1" headers="fe-task-scheduling-practice-c0">② 実行可能な仕事にCPUの使用権を渡す</th>
      <td role="cell" headers="fe-task-scheduling-practice-r1 fe-task-scheduling-practice-c1"><span class="study-comparison__label" aria-hidden="true">答え</span>ディスパッチ</td>
      <td role="cell" headers="fe-task-scheduling-practice-r1 fe-task-scheduling-practice-c2"><span class="study-comparison__label" aria-hidden="true">判断の理由</span>CPUを割り当てている</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-practice-r2" headers="fe-task-scheduling-practice-c0">③ 切替え前のレジスタ値を保存し、次の仕事の値を復元する</th>
      <td role="cell" headers="fe-task-scheduling-practice-r2 fe-task-scheduling-practice-c1"><span class="study-comparison__label" aria-hidden="true">答え</span>コンテキストスイッチ</td>
      <td role="cell" headers="fe-task-scheduling-practice-r2 fe-task-scheduling-practice-c2"><span class="study-comparison__label" aria-hidden="true">判断の理由</span>実行状態を保存・復元している</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-practice-r3" headers="fe-task-scheduling-practice-c0">④ 一つのCPUで複数の仕事を切り替えながら進める</th>
      <td role="cell" headers="fe-task-scheduling-practice-r3 fe-task-scheduling-practice-c1"><span class="study-comparison__label" aria-hidden="true">答え</span>マルチタスク</td>
      <td role="cell" headers="fe-task-scheduling-practice-r3 fe-task-scheduling-practice-c2"><span class="study-comparison__label" aria-hidden="true">判断の理由</span>複数の仕事を並行して扱う</td>
    </tr>
  </tbody>
</table>

なお、**コンテキストとTCB（タスク制御ブロック）は同じ意味ではありません**。コンテキストは実行再開に必要な状態情報、TCBはタスクIDや状態・優先度などを管理するデータ構造です。

### タスクの3状態と状態遷移

タスクの状態遷移は、**状態名だけでなく「何が起きて移るのか」までセット**で覚えると分かりやすくなります。

```text
                 CPUが割り当てられる
実行可能状態 ─────────────────→ 実行状態
    ↑                              │
    │                              │ 入出力を要求する
    │                              ↓
    └──── 入出力が完了する ──── 待ち状態

実行状態 ── 時間切れ・より優先度の高いタスクなど ──→ 実行可能状態
```

<table class="study-comparison study-comparison--stack" role="table" aria-label="遷移・何が起きた？">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-task-scheduling-transition-c0">遷移</th><th role="columnheader" scope="col" id="fe-task-scheduling-transition-c1">何が起きた？</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-transition-r0" headers="fe-task-scheduling-transition-c0">実行可能 → 実行</th>
      <td role="cell" headers="fe-task-scheduling-transition-r0 fe-task-scheduling-transition-c1"><span class="study-comparison__label" aria-hidden="true">何が起きた？</span>CPUが割り当てられた</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-transition-r1" headers="fe-task-scheduling-transition-c0">実行 → 待ち</th>
      <td role="cell" headers="fe-task-scheduling-transition-r1 fe-task-scheduling-transition-c1"><span class="study-comparison__label" aria-hidden="true">何が起きた？</span>入出力など、CPU以外の処理完了を待つことになった</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-transition-r2" headers="fe-task-scheduling-transition-c0">待ち → 実行可能</th>
      <td role="cell" headers="fe-task-scheduling-transition-r2 fe-task-scheduling-transition-c1"><span class="study-comparison__label" aria-hidden="true">何が起きた？</span>入出力などが完了し、CPUを使える状態になった</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-transition-r3" headers="fe-task-scheduling-transition-c0">実行 → 実行可能</th>
      <td role="cell" headers="fe-task-scheduling-transition-r3 fe-task-scheduling-transition-c1"><span class="study-comparison__label" aria-hidden="true">何が起きた？</span>タイムクォンタム終了やプリエンプトなどでCPUを手放した</td>
    </tr>
  </tbody>
</table>

特に間違えやすいのは、**待ち状態から直接実行状態へ戻るとは限らない**点です。

```text
入出力完了
→ すぐCPUを使える、ではない
→ まず「CPUを使える順番を待つ」実行可能状態へ
```

ラウンドロビンでは、タイムクォンタムを使い切ると **実行状態 → 実行可能状態** に戻され、別のタスクへCPUが割り当てられます。詳しい計算は[ラウンドロビンスケジューリング](/fe/round-robin-scheduling/)で確認できます。

また、OSが実行中のタスクを途中で中断して実行可能状態へ戻せる考え方は、[プリエンプティブスケジューリング](/fe/preemptive-scheduling/)とつながります。

ノンプリエンプティブでは、いったん実行状態になったタスクは、

```text
自分で待ち状態に移る
または
終了する
```

まで、CPUを使い続けます。

そのため、OSが途中で強制的に別のタスクへ切り替える、という説明ではありません。

公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。タスク管理やスケジューリングは、OSやコンピュータシステムの基本動作と関係が深い内容です。

## 科目Aでどう出る？

科目Aでは、説明文から該当するスケジューリング方式を選ぶ形で出題されやすいです。

まず、次の2段階で見ると選択肢を切りやすくなります。

```text
1. 実行中タスクを途中で中断するかを見る
2. 次に、時間・優先度・残り処理時間のどれを基準にするかを見る
```

つまり、最初に **「途中で止めるか」** を見てプリエンプティブかノンプリエンプティブかを切り分け、その後で **「何を基準に次のタスクを選ぶか」** を確認します。

選択肢を切るときは、次のキーワードを見ます。

<table class="study-comparison study-comparison--stack" role="table" aria-label="問題文のキーワード・選ぶ用語">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-task-scheduling-keywords-c0">問題文のキーワード</th><th role="columnheader" scope="col" id="fe-task-scheduling-keywords-c1">選ぶ用語</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-keywords-r0" headers="fe-task-scheduling-keywords-c0">OSが中断する、CPU使用時間、優先度で切替え</th>
      <td role="cell" headers="fe-task-scheduling-keywords-r0 fe-task-scheduling-keywords-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>プリエンプティブ</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-keywords-r1" headers="fe-task-scheduling-keywords-c0">自ら待ち状態に移る、終了するまで切り替えない</th>
      <td role="cell" headers="fe-task-scheduling-keywords-r1 fe-task-scheduling-keywords-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>ノンプリエンプティブ</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-keywords-r2" headers="fe-task-scheduling-keywords-c0">一定時間、時間片、次のタスクへ回す</th>
      <td role="cell" headers="fe-task-scheduling-keywords-r2 fe-task-scheduling-keywords-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>ラウンドロビン方式</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-keywords-r3" headers="fe-task-scheduling-keywords-c0">優先度が高い方を実行する</th>
      <td role="cell" headers="fe-task-scheduling-keywords-r3 fe-task-scheduling-keywords-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>優先順位方式</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-keywords-r4" headers="fe-task-scheduling-keywords-c0">残りの実行時間が短い順</th>
      <td role="cell" headers="fe-task-scheduling-keywords-r4 fe-task-scheduling-keywords-c1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>残余処理時間順方式</td>
    </tr>
  </tbody>
</table>

例えば、

```text
実行状態としたタスクが自ら待ち状態に遷移するか終了するまで、
他のタスクを実行状態にできない
```

という説明なら、ポイントは **自ら待ち状態に遷移するか終了するまで** です。

これはOSが途中で奪うのではなく、タスクがCPUを手放すまで待つ説明なので、ノンプリエンプティブです。

一方、

```text
決められた時間内に待ち状態に遷移しないとき、
そのタスクを中断して次のタスクを実行する
```

なら、ラウンドロビン方式の説明です。

## どんな場面で使う？

問題文でタスクスケジューリングが出る場合は、用語名そのものよりも、**タスクの状態変化や実行順序を追う力** が大切です。

例えば、次のような情報が与えられることがあります。

- タスクの到着時刻
- 処理時間
- 優先度
- タイムクォンタム
- 待ち状態に入るタイミング

このときは、どの方式で動いているかを先に確認します。

```text
ラウンドロビン → 時間切れで次へ回す
優先順位方式   → 優先度を見る
ノンプリエンプティブ → 実行中タスクが手放すまで続く
```

方式を確認しないまま実行順序を追うと、途中でタスクを切り替えるべきかどうかを間違えやすくなります。

特に、ノンプリエンプティブでは、より優先度が高いタスクが実行可能状態になっても、実行中のタスクがCPUを手放すまで切り替えない場合があります。

## よくある誤解・混同

一番多い混同は、**ノンプリエンプティブでも、優先度が高いタスクが来たらすぐ切り替える** と思ってしまうことです。

<table class="study-comparison study-comparison--stack" role="table" aria-label="混同しやすい点・正しい理解">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-task-scheduling-misconceptions-c0">混同しやすい点</th><th role="columnheader" scope="col" id="fe-task-scheduling-misconceptions-c1">正しい理解</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-misconceptions-r0" headers="fe-task-scheduling-misconceptions-c0">ノンプリエンプティブでもOSが途中で止める</th>
      <td role="cell" headers="fe-task-scheduling-misconceptions-r0 fe-task-scheduling-misconceptions-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>ノンプリエンプティブでは、基本的にタスクが手放すまで待つ</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-misconceptions-r1" headers="fe-task-scheduling-misconceptions-c0">ラウンドロビンは優先度順で実行する</th>
      <td role="cell" headers="fe-task-scheduling-misconceptions-r1 fe-task-scheduling-misconceptions-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>ラウンドロビンは一定時間ごとに順番に回す</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-misconceptions-r2" headers="fe-task-scheduling-misconceptions-c0">残余処理時間順は到着順で実行する</th>
      <td role="cell" headers="fe-task-scheduling-misconceptions-r2 fe-task-scheduling-misconceptions-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>残り時間が短いタスクを優先する</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-task-scheduling-misconceptions-r3" headers="fe-task-scheduling-misconceptions-c0">優先順位方式は必ずプリエンプティブである</th>
      <td role="cell" headers="fe-task-scheduling-misconceptions-r3 fe-task-scheduling-misconceptions-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>優先順位方式にも、切替えルールの違いがあり得る</td>
    </tr>
  </tbody>
</table>

プリエンプティブとノンプリエンプティブを見分けるコツは、**中断の主導権がどこにあるか** です。

```text
OSが中断できる
→ プリエンプティブ

タスクがCPUを手放すまで待つ
→ ノンプリエンプティブ
```

また、ラウンドロビン方式は、プリエンプティブな方式の代表例として扱われることが多いです。

決められた時間を使い切ったら、実行中のタスクをいったん中断して、実行待ち行列の後ろに回します。

## まとめ（試験直前用）

- タスクスケジューリングは、OSがCPUをどのタスクに使わせるかを決める方法
- OSが途中で中断できるなら **プリエンプティブ**
- タスクが待ち状態に移るか終了するまで待つなら **ノンプリエンプティブ**
- 一定時間ごとに順番に回すなら **ラウンドロビン方式**
- 優先度なら **優先順位方式**、残り時間なら **残余処理時間順方式**

{% include fe_article_footer.html %}
