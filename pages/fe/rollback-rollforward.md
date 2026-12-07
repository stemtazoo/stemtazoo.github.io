---
layout: page
title: ロールバックとロールフォワードとは？更新前ログ・更新後ログの違い【基本情報技術者試験】
description: ロールバックとロールフォワードを「取り消して戻す処理」と「バックアップ後の更新を再実行する処理」として整理し、更新前ログ、更新後ログ、バックアップファイルとの違いをFE試験向けに解説します。
permalink: /fe/rollback-rollforward/
tags: [fe, fe-technology, database]
fe_section: テクノロジ系
fe_subsection: データベース
fe_order: 170
date: 2026-07-02
last_modified_at: 2026-12-07
---

## まず結論

ロールバックとは、**トランザクションの途中で異常終了したとき、処理を取り消して開始前の状態に戻す処理**です。

基本情報技術者試験では、次の対応を押さえると判断しやすいです。

```text
ロールバック
→ 更新を取り消す
→ 更新前ログを使う

ロールフォワード
→ 更新をやり直して進める
→ 更新後ログを使う
```

データベース更新の途中で異常終了し、未コミットの処理を取り消す場合は、**ログファイルの更新前情報**を使ってロールバックします。

このページは、**更新前ログと更新後ログをどう使い分けるか**を中心に扱います。バックアップのリストアから媒体障害を回復する全体手順は、[データベースのロールフォワードとロールバック](/fe/database-recovery-rollforward-rollback/) で整理しています。

## 直感的な説明

ロールバックは、作業を途中でやめて、作業前の状態に戻すイメージです。

例えば、表計算ソフトで編集中に間違えたとき、元に戻す操作をします。

```text
変更する
↓
途中で問題が起きる
↓
変更前の状態に戻す
```

これがロールバックの考え方です。

一方、ロールフォワードは、バックアップ時点から、ログに残っている更新内容を使って先へ進めるイメージです。

```text
バックアップ時点に戻す
↓
その後の更新をログで再現する
↓
障害直前の状態へ近づける
```

つまり、ロールバックは **戻す**、ロールフォワードは **進める** と考えると分かりやすいです。

## 定義・仕組み

データベースでは、更新処理を安全に行うために、ログファイルに更新情報を記録します。

ログには、主に次のような情報があります。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="recovery-table-1-c0">情報</th><th role="columnheader" scope="col" id="recovery-table-1-c1">役割</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-1-r0" headers="recovery-table-1-c0">更新前情報</th><td role="cell" headers="recovery-table-1-r0 recovery-table-1-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>更新する前の値。取り消しに使う</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-1-r1" headers="recovery-table-1-c0">更新後情報</th><td role="cell" headers="recovery-table-1-r1 recovery-table-1-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>更新した後の値。再実行に使う</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-1-r2" headers="recovery-table-1-c0">トランザクション開始情報</th><td role="cell" headers="recovery-table-1-r2 recovery-table-1-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>処理が始まったことを示す</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-1-r3" headers="recovery-table-1-c0">コミット情報</th><td role="cell" headers="recovery-table-1-r3 recovery-table-1-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>処理が正常に完了したことを示す</td></tr>
  </tbody>
</table>

ロールバックでは、更新を取り消す必要があります。

そのため、更新後の値ではなく、更新前の値を使います。

```text
更新前：在庫 10
更新後：在庫 8

異常終了したので取り消す
↓
更新前の在庫 10 に戻す
```

ロールフォワードでは、バックアップ時点から更新を再現する必要があります。

そのため、更新後の値を使います。

```text
バックアップ時点：在庫 10
更新後ログ：在庫 8

更新を再現する
↓
在庫 8 に進める
```

このテーマは、基本情報技術者試験の「データベース」や「トランザクション処理」と関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、障害回復に使う情報を選ぶ問題として出題されやすいです。

次の表現があれば、ロールバックを疑います。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="recovery-table-2-c0">問題文の表現</th><th role="columnheader" scope="col" id="recovery-table-2-c1">判断</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-2-r0" headers="recovery-table-2-c0">トランザクションの途中で異常終了</th><td role="cell" headers="recovery-table-2-r0 recovery-table-2-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>ロールバック</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-2-r1" headers="recovery-table-2-c0">更新を取り消す</th><td role="cell" headers="recovery-table-2-r1 recovery-table-2-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>ロールバック</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-2-r2" headers="recovery-table-2-c0">開始直前の状態に戻す</th><td role="cell" headers="recovery-table-2-r2 recovery-table-2-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>ロールバック</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-2-r3" headers="recovery-table-2-c0">更新前情報を使う</th><td role="cell" headers="recovery-table-2-r3 recovery-table-2-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>ロールバック</td></tr>
  </tbody>
</table>

OLTP（オンラインのトランザクション処理）中の異常終了でも、未コミットの更新を取り消す場合はロールバックです。

一方で、次の表現ならロールフォワードを疑います。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="recovery-table-3-c0">問題文の表現</th><th role="columnheader" scope="col" id="recovery-table-3-c1">判断</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-3-r0" headers="recovery-table-3-c0">データベースをバックアップから復元</th><td role="cell" headers="recovery-table-3-r0 recovery-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>ロールフォワードの可能性</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-3-r1" headers="recovery-table-3-c0">バックアップ後の更新を反映する</th><td role="cell" headers="recovery-table-3-r1 recovery-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>ロールフォワード</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-3-r2" headers="recovery-table-3-c0">障害直前の状態へ近づける</th><td role="cell" headers="recovery-table-3-r2 recovery-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>ロールフォワード</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-3-r3" headers="recovery-table-3-c0">更新後情報を使う</th><td role="cell" headers="recovery-table-3-r3 recovery-table-3-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>ロールフォワード</td></tr>
  </tbody>
</table>

次の流れなら、更新を取り消すために **ログファイルの更新前情報** を使います。

```text
データベース更新の途中で異常終了
↓
ロールバックで復元
```

### 触って覚える：更新前ログと更新後ログ

在庫を100個から80個に変更する例です。障害の種類を選び、「更新前ログを適用」か「更新後ログを適用」を押して、正誤と在庫の変化を確認しましょう。

<style>
#fe-recovery-log-demo .recovery-choice { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:8px; margin:12px 0; }
#fe-recovery-log-demo button { min-height:44px; white-space:normal; overflow-wrap:anywhere; font:inherit; border:1px solid #54738a; border-radius:6px; padding:8px; background:#eef5fa; color:#173a52; cursor:pointer; }
#fe-recovery-log-demo button:disabled { opacity:.55; cursor:default; }
#fe-recovery-log-demo button:focus-visible, #fe-recovery-log-demo input:focus-visible { outline:3px solid #2666b0; outline-offset:2px; }
#fe-recovery-log-demo .recovery-values { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:8px; margin:12px 0; }
#fe-recovery-log-demo .recovery-value { text-align:center; padding:8px; border:1px solid #c5d4df; border-radius:6px; background:#f1f6fa; color:#173a52; }
#fe-recovery-log-demo .recovery-value strong { display:block; font-size:1.25em; }
#fe-recovery-log-demo .recovery-stock { text-align:center; padding:8px; border:1px solid #c5d4df; border-radius:6px; margin:12px 0; }
#fe-recovery-log-demo .recovery-stock strong { font-size:1.4em; }
#fe-recovery-log-demo .recovery-feedback { margin:12px 0; padding:10px; border:1px solid #c5d4df; border-radius:6px; }
#fe-recovery-log-demo .recovery-feedback[data-result="correct"] { background:#e8f5ed; color:#14532d; border-color:#23804b; }
#fe-recovery-log-demo .recovery-feedback[data-result="incorrect"] { background:#fff0ef; color:#861c1c; border-color:#b53a3a; }
#fe-recovery-log-demo .recovery-feedback strong { display:block; }
#fe-recovery-log-demo p { margin:8px 0; }
#fe-recovery-log-demo label { padding:6px 0; }
@media(max-width:640px) { #fe-recovery-log-demo .recovery-choice { grid-template-columns:minmax(0,1fr); } }
</style>

<div id="fe-recovery-log-demo" style="border:1px solid #888;border-radius:8px;padding:1rem">
  <fieldset style="min-width:0;border:0;padding:0;margin:0">
    <legend>障害の種類を選ぶ</legend>
    <label style="display:block"><input type="radio" name="fe-recovery-log-mode" value="undo" checked disabled> 未コミットの処理が異常終了</label>
    <label style="display:block"><input type="radio" name="fe-recovery-log-mode" value="redo" disabled> コミット後の媒体障害（リストア済み）</label>
  </fieldset>
  <div class="recovery-values"><div class="recovery-value">更新前ログ<strong>100個</strong></div><div class="recovery-value">更新後ログ<strong>80個</strong></div></div>
  <div class="recovery-stock">現在の在庫：<strong data-stock>80個</strong><p data-transition hidden></p></div>
  <p data-context>未コミットの更新が残っています。</p>
  <p>どちらのログを使うと正しい状態に戻るでしょうか？</p>
  <div class="recovery-choice">
    <button type="button" data-action="before" style="min-height:44px" disabled>更新前ログを適用</button>
    <button type="button" data-action="after" style="min-height:44px" disabled>更新後ログを適用</button>
  </div>
  <div class="recovery-feedback" role="status" aria-live="polite" aria-atomic="true" data-result="pending"><strong data-verdict>未回答</strong><p data-feedback>ログを選んで結果を確認しましょう。</p></div>
  <button type="button" data-action="reset" disabled>リセット</button>
  <noscript>操作にはJavaScriptが必要です。下の比較表で復旧結果を確認できます。</noscript>
</div>
<script>
(function () {
  const root = document.getElementById('fe-recovery-log-demo');
  if (!root) return;
  const stock = root.querySelector('[data-stock]');
  const context = root.querySelector('[data-context]');
  const feedback = root.querySelector('[data-feedback]');
  const verdict = root.querySelector('[data-verdict]');
  const panel = root.querySelector('.recovery-feedback');
  const transition = root.querySelector('[data-transition]');
  const buttons = Array.from(root.querySelectorAll('button'));
  const modes = Array.from(root.querySelectorAll('input'));
  let done = false;
  function mode() { return modes.find(function (r) { return r.checked; }).value; }
  function reset() {
    done = false;
    const undo = mode() === 'undo';
    stock.textContent = undo ? '80個' : '100個';
    context.textContent = undo ? '未コミットの更新が残っています。' : 'コミット済みの出庫があり、バックアップをリストアした直後です。';
    transition.hidden = true;
    transition.textContent = '';
    panel.dataset.result = 'pending';
    verdict.textContent = '未回答';
    feedback.textContent = 'ログを選んで結果を確認しましょう。';
    buttons.forEach(function (b) { b.disabled = false; });
  }
  modes.forEach(function (r) { r.disabled = false; r.addEventListener('change', reset); });
  buttons.forEach(function (b) {
    b.addEventListener('click', function () {
      const action = b.dataset.action;
      if (action === 'reset') { reset(); return; }
      if (done) return;
      const undo = mode() === 'undo';
      if ((undo && action !== 'before') || (!undo && action !== 'after')) {
        panel.dataset.result = 'incorrect';
        verdict.textContent = '× 不正解';
        feedback.textContent = undo ? '更新後の値では未コミットの変更を取り消せません。もう一方のログを選びましょう。' : '更新前の値では確定済みの出庫を再現できません。もう一方のログを選びましょう。';
        return;
      }
      stock.textContent = undo ? '100個' : '80個';
      transition.textContent = undo ? '復旧前 80個 → 復旧後 100個' : '復旧前 100個 → 復旧後 80個';
      transition.hidden = false;
      panel.dataset.result = 'correct';
      verdict.textContent = '✓ 正解！';
      context.textContent = '復旧完了';
      feedback.textContent = undo ? 'ロールバック：更新前の100個に戻しました。' : 'ロールフォワード：更新後の80個を再反映しました。';
      done = true;
      buttons.forEach(function (item) { item.disabled = item.dataset.action !== 'reset'; });
    });
  });
  reset();
}());
</script>

<details markdown="1">
<summary>復旧方向の比較表を見る</summary>

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="recovery-table-4-c0">場面</th><th role="columnheader" scope="col" id="recovery-table-4-c1">復旧の方向</th><th role="columnheader" scope="col" id="recovery-table-4-c2">使用する情報</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-4-r0" headers="recovery-table-4-c0">出庫処理が未コミットのまま異常終了</th><td role="cell" headers="recovery-table-4-r0 recovery-table-4-c1"><span class="study-comparison__label" aria-hidden="true">復旧の方向</span>80 → 100</td><td role="cell" headers="recovery-table-4-r0 recovery-table-4-c2"><span class="study-comparison__label" aria-hidden="true">使用する情報</span>更新前ログ</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-4-r1" headers="recovery-table-4-c0">出庫をコミットした後に媒体障害が発生</th><td role="cell" headers="recovery-table-4-r1 recovery-table-4-c1"><span class="study-comparison__label" aria-hidden="true">復旧の方向</span>100 → 80</td><td role="cell" headers="recovery-table-4-r1 recovery-table-4-c2"><span class="study-comparison__label" aria-hidden="true">使用する情報</span>更新後ログ（リストア後）</td></tr>
  </tbody>
</table>

</details>

この教材は一つのトランザクションを対象とした簡略モデルです。バックアップと必要なログが利用できることを前提とし、実際のDBMSの復旧アルゴリズムや複数トランザクションの処理順序は扱いません。

### 確認問題

商品在庫が50個の時点でバックアップを取得した。その後、10個の出庫をコミットし、さらに5個の出庫処理中に媒体障害が発生した。必要なログは保存されている。復旧後の正しい在庫と処理の組合せはどれか。

- ア：50個。バックアップのリストアだけで終了する。
- イ：40個。リストア後、コミット済みの出庫を更新後ログで再反映する。
- ウ：35個。未コミットの出庫も含めて再反映する。
- エ：50個。コミット済みの出庫も更新前ログで取り消す。

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- ア：バックアップ後の確定済み更新が失われるため誤り。
- イ：50個から確定済みの10個の出庫を反映するので40個となる。
- ウ：未コミットの5個の出庫を有効にするため誤り。
- エ：確定済みの出庫を取り消すため誤り。

</details>

## どんな場面で使う？

問題文では、トランザクションの途中で障害が起きたときに、どの処理を有効にするかを判断する場面があります。

例えば、次のような流れを考えます。

```text
トランザクション開始
↓
データを更新
↓
異常終了
↓
コミットしていない
```

この場合、途中まで行った更新は確定していません。

そのため、更新を取り消して、開始前の状態に戻します。

```text
未コミットの更新
↓
ロールバック
↓
更新前情報で戻す
```

一方で、すでにコミット済みの更新を、バックアップから復元したDBに反映したい場合は、ロールフォワードの考え方になります。

```text
バックアップから復元
↓
コミット済み更新をログで反映
↓
更新後情報で進める
```

問題文では、まず **取り消すのか、再現するのか** を読むのが大切です。

## よくある誤解・混同

ロールバックとロールフォワードでよくある誤解は、**どちらもログを使うので、更新前情報と更新後情報を混同してしまうこと** です。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="recovery-table-5-c0">誤解</th><th role="columnheader" scope="col" id="recovery-table-5-c1">正しい理解</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-5-r0" headers="recovery-table-5-c0">ロールバックは更新後情報を使う</th><td role="cell" headers="recovery-table-5-r0 recovery-table-5-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>ロールバックは更新前情報を使う</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-5-r1" headers="recovery-table-5-c0">ロールフォワードは更新前情報を使う</th><td role="cell" headers="recovery-table-5-r1 recovery-table-5-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>ロールフォワードは更新後情報を使う</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-5-r2" headers="recovery-table-5-c0">バックアップファイルだけで常に最新状態に戻せる</th><td role="cell" headers="recovery-table-5-r2 recovery-table-5-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>バックアップ後の更新はログで補う必要がある</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-5-r3" headers="recovery-table-5-c0">異常終了した未コミット処理は反映する</th><td role="cell" headers="recovery-table-5-r3 recovery-table-5-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>未コミット処理は取り消す</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="recovery-table-5-r4" headers="recovery-table-5-c0">コミット済み更新も必ず取り消す</th><td role="cell" headers="recovery-table-5-r4 recovery-table-5-c1"><span class="study-comparison__label" aria-hidden="true">正しい理解</span>コミット済み更新は原則として有効にする</td></tr>
  </tbody>
</table>

試験では、次の切り分けを残しておくと強いです。

- 取り消す → ロールバック → 更新前情報
- 進める → ロールフォワード → 更新後情報

バックアップファイルやスナップショットは、ある時点の状態を戻すための情報です。

しかし、トランザクション途中の取り消しでは、更新前ログが重要になります。

ログには試験で扱う基本モデルでは更新前・更新後の情報の両方を記録します。ダンプ（バックアップ）の書き戻しだけはリストアであり、ロールフォワードではありません。古いバックアップほど再適用するログが増える場合があります。また、二重化は可用性を高める対策で、過去の状態を保存するバックアップとは目的が異なります。

実際のログ形式や復旧手順はDBMSによって異なります。

## まとめ（試験直前用）

- ロールバックは、未完了の更新を取り消して開始前に戻す処理
- ロールバックでは、ログファイルの更新前情報を使う
- ロールフォワードは、バックアップ後の更新をログで再現して進める処理
- ロールフォワードでは、ログファイルの更新後情報を使う
- 途中で異常終了した未コミット処理は取り消す
- バックアップから戻した後に進めるならロールフォワード
- 「取り消すなら更新前、進めるなら更新後」で判断する

{% include fe_article_footer.html %}