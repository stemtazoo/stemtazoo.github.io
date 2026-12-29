---
layout: page
title: リアルタイムシステムとRTOSとは？デッドラインを守る仕組み【基本情報技術者試験】
description: リアルタイムシステムを「高速なシステム」ではなく「決められた時間内に処理を完了するシステム」として整理し、RTOS、デッドライン、ハード・ソフトリアルタイム、スループットとの違いをFE科目A向けに解説します。
permalink: /fe/real-time-system/
tags: [fe, fe-technology, computer-system]
fe_section: テクノロジ系
fe_subsection: コンピュータシステム
fe_order: 41
date: 2026-09-09
last_modified_at: 2026-12-29
---

## まず結論

リアルタイムシステムとは、**必要な処理を、決められた時間までに完了させることを重視するシステム**です。

基本情報技術者試験では、次の切り分けを最初に覚えておくと判断しやすくなります。

- **リアルタイム性**：決められた時間内に処理を完了する
- **スループット**：一定時間にどれだけ多く処理できるか

つまり、**「リアルタイム＝とにかく高速」ではありません。**

## 直感的な説明

例えば、自動車のエンジン制御を考えます。

センサから異常を検出したのに、制御信号を何秒も後に出したのでは役に立ちません。

流れは「センサから入力 → 制御処理 → 決められた時間内にアクチュエータへ出力」です。

ここでは、平均的に速く処理できることより、**必要なタイミングまでに確実に処理を終えること**が重要です。

この「いつまでに終える必要があるか」という期限を **デッドライン（deadline）** と呼びます。

### 平均が速くても期限を守れるとは限らない

センサー入力から制御信号出力までの期限を10msとした、架空の設備で考えます。数値は学習用の架空例であり、実際の設備の仕様や安全基準ではありません。

<table class="study-comparison study-comparison--stack" role="table" aria-label="期限10msに対するシステムAとBの所要時間比較">
  <thead role="rowgroup">
    <tr role="row"><th id="fe-real-time-deadline-c0" scope="col" role="columnheader">システム</th><th id="fe-real-time-deadline-c1" scope="col" role="columnheader">3回の所要時間</th><th id="fe-real-time-deadline-c2" scope="col" role="columnheader">平均所要時間</th><th id="fe-real-time-deadline-c3" scope="col" role="columnheader">最大観測時間</th><th id="fe-real-time-deadline-c4" scope="col" role="columnheader">期限10msの違反</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="fe-real-time-deadline-r0" scope="row" role="rowheader" headers="fe-real-time-deadline-c0">A</th><td role="cell" headers="fe-real-time-deadline-r0 fe-real-time-deadline-c1"><span class="study-comparison__label" aria-hidden="true">3回の所要時間</span>3ms、3ms、12ms</td><td role="cell" headers="fe-real-time-deadline-r0 fe-real-time-deadline-c2"><span class="study-comparison__label" aria-hidden="true">平均所要時間</span>6ms</td><td role="cell" headers="fe-real-time-deadline-r0 fe-real-time-deadline-c3"><span class="study-comparison__label" aria-hidden="true">最大観測時間</span>12ms</td><td role="cell" headers="fe-real-time-deadline-r0 fe-real-time-deadline-c4"><span class="study-comparison__label" aria-hidden="true">期限10msの違反</span>1回（期限違反）</td></tr>
    <tr role="row"><th id="fe-real-time-deadline-r1" scope="row" role="rowheader" headers="fe-real-time-deadline-c0">B</th><td role="cell" headers="fe-real-time-deadline-r1 fe-real-time-deadline-c1"><span class="study-comparison__label" aria-hidden="true">3回の所要時間</span>8ms、8ms、8ms</td><td role="cell" headers="fe-real-time-deadline-r1 fe-real-time-deadline-c2"><span class="study-comparison__label" aria-hidden="true">平均所要時間</span>8ms</td><td role="cell" headers="fe-real-time-deadline-r1 fe-real-time-deadline-c3"><span class="study-comparison__label" aria-hidden="true">最大観測時間</span>8ms</td><td role="cell" headers="fe-real-time-deadline-r1 fe-real-time-deadline-c4"><span class="study-comparison__label" aria-hidden="true">期限10msの違反</span>0回（すべて期限内）</td></tr>
  </tbody>
</table>

平均所要時間はA（6ms）の方がB（8ms）より短いのに、Aは3回目に12msかかり、期限10msを過ぎています。つまり、**平均が速いことと、毎回期限内に終わることは別**です。

ただし、3回の観測で期限違反がなかったとしても、将来も必ず期限を守れるとは保証できません。観測された最大の時間（最大観測時間）と、起こり得る最も遅い場合を考えた理論的な最悪応答時間は異なるためです。リアルタイム性では、平均だけでなく「最も遅い場合でも期限内に収まるか」という見通しが重要になります。

単位時間当たりの処理量であるスループットとの違いは、[スループットとは？](/fe/throughput/)でも確認できます。

## 定義・仕組み

リアルタイムシステムでは、外部からのイベントに対して、決められた時間内に処理を完了させることが求められます。

そのため、リアルタイムシステム向けのOSである **RTOS（Real-Time Operating System）** では、タスクを適切なタイミングで実行できるように、タスク管理やスケジューリングなどの機能が重視されます。

関連するタスクの実行順序については、[タスクスケジューリング方式とは？プリエンプティブとノンプリエンプティブの違い](/fe/task-scheduling/)もあわせて確認すると整理しやすくなります。

### 優先順位とプリエンプションの例

単一CPUの架空の設備で、データ記録タスクと制御タスクを考えます。

- 記録タスク：時刻0msに開始、CPU処理時間6ms、低優先度
- 制御タスク：時刻2msに実行可能、CPU処理時間2ms、高優先度
- 制御タスクの完了期限：絶対時刻5ms（要求発生から3ms）
- タスク切替え時間、割込み処理時間、共有資源の待ち時間は無視します

**プリエンプションがない場合**

- 記録タスク：0〜6ms
- 制御タスク：6〜8ms
- 制御完了は8msで、期限5msを過ぎて**期限違反**になります

**優先順位によるプリエンプションがある場合**

- 記録タスク：0〜2ms
- 制御タスク：2〜4ms（高優先度のため記録タスクを中断して先に実行）
- 記録タスク再開：4〜8ms
- 制御完了は4msで、期限5ms以内の**期限内**です

このように、OSが実行中のタスクを中断し、別のタスクへCPUの実行権を切り替える仕組みを**プリエンプション**といいます。上の例の高優先度タスクによる切替えはその一例で、ラウンドロビン方式でタイムスライス（割り当て時間）が終わったときに次のタスクへ切り替える場合もプリエンプションに当たります。ただし、RTOSを採用するだけで期限遵守が保証されるわけではありません。実務では、各タスクの処理時間の上限、割込み、共有資源による待ち時間、優先順位の付け方、CPU負荷などが関係します。また、すべてのRTOSが同じスケジューラや優先順位方式を持つわけではありません。例えばFreeRTOSでは、プリエンプティブ設定を用いた場合に固定優先度で高優先度タスクへ切り替える方式が説明されますが、これはその設定を用いた場合の例であり、RTOS一般の決まりではありません。

リアルタイムシステムは、デッドラインを守れなかったときの影響によって、主に次のように整理できます。

<table class="study-comparison study-comparison--stack" role="table" aria-label="ハード・ファーム・ソフトリアルタイムの違い">
  <thead role="rowgroup">
    <tr role="row"><th id="fe-real-time-types-c0" scope="col" role="columnheader">種類</th><th id="fe-real-time-types-c1" scope="col" role="columnheader">デッドラインを守れないと</th><th id="fe-real-time-types-c2" scope="col" role="columnheader">例（要求仕様による）</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="fe-real-time-types-r0" scope="row" role="rowheader" headers="fe-real-time-types-c0">ハードリアルタイム</th><td role="cell" headers="fe-real-time-types-r0 fe-real-time-types-c1"><span class="study-comparison__label" aria-hidden="true">デッドラインを守れないと</span>期限違反が許容されず、重大な影響が生じ得る</td><td role="cell" headers="fe-real-time-types-r0 fe-real-time-types-c2"><span class="study-comparison__label" aria-hidden="true">例（要求仕様による）</span>期限内に制御信号を出さなければならない設備制御</td></tr>
    <tr role="row"><th id="fe-real-time-types-r1" scope="row" role="rowheader" headers="fe-real-time-types-c0">ファームリアルタイム</th><td role="cell" headers="fe-real-time-types-r1 fe-real-time-types-c1"><span class="study-comparison__label" aria-hidden="true">デッドラインを守れないと</span>期限を過ぎた個々の処理結果は利用価値を失う</td><td role="cell" headers="fe-real-time-types-r1 fe-real-time-types-c2"><span class="study-comparison__label" aria-hidden="true">例（要求仕様による）</span>検査タイミングを過ぎた画像検査の結果</td></tr>
    <tr role="row"><th id="fe-real-time-types-r2" scope="row" role="rowheader" headers="fe-real-time-types-c0">ソフトリアルタイム</th><td role="cell" headers="fe-real-time-types-r2 fe-real-time-types-c1"><span class="study-comparison__label" aria-hidden="true">デッドラインを守れないと</span>遅れるほど結果の価値や品質が低下する</td><td role="cell" headers="fe-real-time-types-r2 fe-real-time-types-c2"><span class="study-comparison__label" aria-hidden="true">例（要求仕様による）</span>設備監視画面の表示更新</td></tr>
  </tbody>
</table>

ファームリアルタイムで期限違反がどの程度許容されるかは、要求仕様によります。また、分類は機器名で決まるのではなく、**各処理に要求される時間制約**によって決まります。同じ設備でも、制御処理はハード、監視画面の更新はソフト、というように処理ごとに異なる場合があります。特定の設備の安全要求を一律に断定はできません。

なお、ハードリアルタイムの「ハード」はハードウェアという意味ではなく、時間制約が厳しいことを表します。

公的な教材として、JST JREC-IN Portalの[リアルタイムOS](https://jrecin.jst.go.jp/html/compass/e-learning/40-641/data/7-%E3%83%AA%E3%82%A2%E3%83%AB%E3%82%BF%E3%82%A4%E3%83%A0OS/index.html)と[RTOSの使い方](https://jrecin.jst.go.jp/html/compass/e-learning/40-641/data/8-RTOS%E3%81%AE%E4%BD%BF%E3%81%84%E6%96%B9/index.html)では、組込みシステムにおけるリアルタイムOSの考え方や使い方が解説されています。

また、IPAの[時間保護機能をもつ組込みシステム向けRTOSの開発](https://www.ipa.go.jp/jinzai/mitou/esp/2005/jod03a0000003cmt-att/seikagaiyou_nm-1.pdf)は2005年の歴史的な開発事例であり、最新RTOSの仕様や試験範囲の根拠ではありません。

概念の整理には、[Real-Time Systems（2011年・著者プレプリント）§1.1〜1.2](https://mobile.aau.at/publications/fonseca-lobello-elmenreich-2011-real-time_systems.pdf)で、正しさは結果の内容だけでなく得られる時刻にも依存すること、高速化（平均応答時間の最小化）とリアルタイム性（最悪応答時間や予測可能性）が異なること、ハード・ファーム・ソフトの分類を確認できます。

RTOSの実例として、[FreeRTOS Fundamentals](https://learn.freertos.org/Documentation/01-FreeRTOS-quick-start/01-Beginners-guide/01-RTOS-fundamentals)ではタスクとスケジューラの基本が解説されています。一方、[Espressif ESP-IDF Programming Guide v5.5](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/system/freertos_idf.html)はESP32などのデュアルコアSMP向けのESP-IDF固有実装の説明であり、マルチコアでの挙動を上記の単一CPUの学習例にそのまま当てはめることはできません。

公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)から確認できます。

## 科目Aでどう出る？

科目Aでは、リアルタイムシステムやRTOSの目的を説明した選択肢から、適切なものを選ぶ問題が考えられます。

最も重要な判断基準は、**時間制約が書かれているか**です。

<table class="study-comparison study-comparison--stack" role="table" aria-label="選択肢のキーワードと判断">
  <thead role="rowgroup"><tr role="row"><th id="fe-real-time-keywords-c0" scope="col" role="columnheader">選択肢のキーワード</th><th id="fe-real-time-keywords-c1" scope="col" role="columnheader">判断</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="fe-real-time-keywords-r0" scope="row" role="rowheader" headers="fe-real-time-keywords-c0">決められた時間内、期限、デッドライン</th><td role="cell" headers="fe-real-time-keywords-r0 fe-real-time-keywords-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>リアルタイムシステム</td></tr>
    <tr role="row"><th id="fe-real-time-keywords-r1" scope="row" role="rowheader" headers="fe-real-time-keywords-c0">一定時間に多くの処理を実行</th><td role="cell" headers="fe-real-time-keywords-r1 fe-real-time-keywords-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>スループット</td></tr>
    <tr role="row"><th id="fe-real-time-keywords-r2" scope="row" role="rowheader" headers="fe-real-time-keywords-c0">複数のプログラムを同時並行に実行</th><td role="cell" headers="fe-real-time-keywords-r2 fe-real-time-keywords-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>マルチタスク・並列処理</td></tr>
    <tr role="row"><th id="fe-real-time-keywords-r3" scope="row" role="rowheader" headers="fe-real-time-keywords-c0">メモリへの不正アクセスを防止</th><td role="cell" headers="fe-real-time-keywords-r3 fe-real-time-keywords-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>メモリ保護</td></tr>
  </tbody>
</table>

例えば、

「定められた時間内にイベントに対応した処理を完了させる」

とあれば、リアルタイム処理の説明と判断できます。

一方、

「単位時間当たりの処理件数を増やす」

なら、リアルタイム性ではなくスループットの話です。

## どんな場面で使う？

リアルタイムシステムは、処理の結果だけでなく、**結果を出すタイミングそのものが重要なシステム**で使われます。

代表例は次のとおりです。

- 自動車のエンジン制御やブレーキ制御
- 工場の機械・ロボット制御
- 医療機器の制御
- 通信機器の制御
- センサを使った組込みシステム

共通しているのは、処理が正しくても、遅すぎると意味がなくなる点です。

## よくある誤解・混同

最も重要なのは、**リアルタイムと高速処理を同じ意味だと思わないこと**です。

<table class="study-comparison study-comparison--stack" role="table" aria-label="混同しやすい考え方と正しい理解">
  <thead role="rowgroup"><tr role="row"><th id="fe-real-time-misconceptions-c0" scope="col" role="columnheader">混同しやすい考え方</th><th id="fe-real-time-misconceptions-c1" scope="col" role="columnheader">正しい理解</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="fe-real-time-misconceptions-r0" scope="row" role="rowheader" headers="fe-real-time-misconceptions-c0">リアルタイム＝処理速度が速い</th><td role="cell" headers="fe-real-time-misconceptions-r0 fe-real-time-misconceptions-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>決められた時間内に処理を終えることが重要</td></tr>
    <tr role="row"><th id="fe-real-time-misconceptions-r1" scope="row" role="rowheader" headers="fe-real-time-misconceptions-c0">スループットが高ければリアルタイムである</th><td role="cell" headers="fe-real-time-misconceptions-r1 fe-real-time-misconceptions-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>処理量が多くてもデッドラインを守れるとは限らない</td></tr>
    <tr role="row"><th id="fe-real-time-misconceptions-r2" scope="row" role="rowheader" headers="fe-real-time-misconceptions-c0">RTOSは複数プログラムを動かすためだけのOS</th><td role="cell" headers="fe-real-time-misconceptions-r2 fe-real-time-misconceptions-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>時間制約を満たすためのタスク管理・スケジューリングが重要</td></tr>
    <tr role="row"><th id="fe-real-time-misconceptions-r3" scope="row" role="rowheader" headers="fe-real-time-misconceptions-c0">ハードリアルタイムの「ハード」はハードウェアの意味</th><td role="cell" headers="fe-real-time-misconceptions-r3 fe-real-time-misconceptions-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>デッドライン違反の影響が厳しいという意味</td></tr>
  </tbody>
</table>

試験では、**「速いか」ではなく「期限を守るか」**を見るのがポイントです。

## 確認問題

### 問1

期限10msの処理について、システムAの所要時間が3ms、3ms、12ms、システムBが8ms、8ms、8msでした。最も適切な説明はどれですか。

- ア：Aは平均6msでBより速いので、期限を必ず守れる
- イ：Aは平均が短くても、12msの回は期限違反である
- ウ：Bは平均8msなので、将来も期限違反は起こらないと保証できる
- エ：平均所要時間が短い方が、常にリアルタイム性が高い

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

Aの平均は（3＋3＋12）÷3＝6msですが、12msの回は期限10msを過ぎています。Bも3回の観測だけでは将来の期限遵守を保証できません。

</details>

### 問2

期限を過ぎた個々の処理結果は利用価値を失うが、期限違反がどの程度許容されるかは要求仕様による分類はどれですか。

- ア：ハードリアルタイム
- イ：ファームリアルタイム
- ウ：ソフトリアルタイム
- エ：スループット

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

ハードは期限違反が許容されず、ソフトは遅れるほど価値や品質が低下します。分類は機器名ではなく、各処理の時間制約で決まります。

</details>

## まとめ（試験直前用）

- リアルタイムシステムは、**決められた時間内に処理を完了する**ことを重視する
- 処理の期限を **デッドライン** という
- RTOSは、時間制約を守るためのタスク管理・スケジューリングを重視する
- リアルタイムと **高速処理・スループット** を混同しない。平均が速くても期限違反は起こり得る
- ハード（違反不可）・ファーム（過ぎた結果は価値なし）・ソフト（遅れると価値低下）は処理ごとの時間制約で決まる
- プリエンプションはOSが実行中のタスクを中断して別のタスクへ切り替える仕組み（高優先度タスクへの切替えや、ラウンドロビンのタイムスライス終了時の切替えなど）。RTOSだけでは期限遵守は保証されない
- 科目Aでは「決められた時間内」「デッドライン」が強い判断キーワード

{% include fe_article_footer.html %}
