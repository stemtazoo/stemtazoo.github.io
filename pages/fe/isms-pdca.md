---
layout: page
title: ISMSのPDCAとは？Plan・Do・Check・Actの切り分け【基本情報技術者試験】
description: ISMSのPDCAを、リスクアセスメントはPlan、運用や対策実施はDo、監視・レビューはCheck、是正・改善はActとして整理し、「評価」という言葉だけでCheckと判断しないための科目Aの切り分けを解説します。
permalink: /fe/isms-pdca/
tags: [fe, fe-technology, security]
fe_section: 情報セキュリティ
fe_subsection: セキュリティ管理
fe_order: 20
date: 2026-08-14
last_modified_at: 2026-12-07
---

## まず結論

ISMSのPDCAでは、**何をしているか**で4段階を切り分けます。

```text
Plan
→ 方針を決める
→ リスクを評価する
→ 対策を計画する

Do
→ 決めた対策を実施・運用する

Check
→ 実施状況を監視・レビュー・評価する

Act
→ 問題を是正し、改善する
```

基本情報技術者試験で特に注意したいのは、**リスクアセスメントは「評価」という言葉を含んでいてもPlan**だという点です。

```text
これから何をすべきか決めるための評価
→ Plan

実施した結果を確認するための評価
→ Check
```

## 直感的な説明

PDCAは、仕事を継続的に改善するときの流れです。

例えば、会社の情報セキュリティ対策を考える場面なら、次のようになります。

```text
危険なところを調べる
↓
対策を決める
↓
実際に対策する
↓
うまくできたか確認する
↓
問題があれば直す
```

これをPDCAに当てはめると、

```text
危険を調べて計画する
→ Plan

対策を実行する
→ Do

結果を確認する
→ Check

問題を直す
→ Act
```

となります。

試験では、英単語を暗記するよりも、**「実施前なのか、実施中なのか、実施後の確認なのか、改善なのか」**を見ると判断しやすくなります。

## 定義・仕組み

PDCAは、次の4段階を繰り返して、業務や管理の仕組みを継続的に改善する考え方です。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="isms-pdca-def-stage">段階</th><th role="columnheader" scope="col" id="isms-pdca-def-meaning">意味</th><th role="columnheader" scope="col" id="isms-pdca-def-example">ISMSでの例</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="isms-pdca-def-plan" headers="isms-pdca-def-stage">Plan</th>
      <td role="cell" headers="isms-pdca-def-plan isms-pdca-def-meaning"><span class="study-comparison__label" aria-hidden="true">意味</span>計画</td>
      <td role="cell" headers="isms-pdca-def-plan isms-pdca-def-example"><span class="study-comparison__label" aria-hidden="true">ISMSでの例</span>リスクアセスメント、方針や対策の計画</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="isms-pdca-def-do" headers="isms-pdca-def-stage">Do</th>
      <td role="cell" headers="isms-pdca-def-do isms-pdca-def-meaning"><span class="study-comparison__label" aria-hidden="true">意味</span>実行</td>
      <td role="cell" headers="isms-pdca-def-do isms-pdca-def-example"><span class="study-comparison__label" aria-hidden="true">ISMSでの例</span>セキュリティ対策の実施、運用</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="isms-pdca-def-check" headers="isms-pdca-def-stage">Check</th>
      <td role="cell" headers="isms-pdca-def-check isms-pdca-def-meaning"><span class="study-comparison__label" aria-hidden="true">意味</span>点検・評価</td>
      <td role="cell" headers="isms-pdca-def-check isms-pdca-def-example"><span class="study-comparison__label" aria-hidden="true">ISMSでの例</span>実施状況の監視、レビュー</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="isms-pdca-def-act" headers="isms-pdca-def-stage">Act</th>
      <td role="cell" headers="isms-pdca-def-act isms-pdca-def-meaning"><span class="study-comparison__label" aria-hidden="true">意味</span>改善</td>
      <td role="cell" headers="isms-pdca-def-act isms-pdca-def-example"><span class="study-comparison__label" aria-hidden="true">ISMSでの例</span>是正、見直し、改善</td>
    </tr>
  </tbody>
</table>

### Plan

Planでは、現状やリスクを把握し、これから何をするか決めます。

代表的な内容は次のとおりです。

- 情報資産を把握する
- リスクを特定・分析・評価する
- セキュリティ方針を決める
- 必要な対策を計画する

ここで重要なのが**リスクアセスメント**です。

リスクアセスメントは危険度を「評価」しますが、目的は**これから必要な対策を決めること**なので、Planに分類します。


#### ISMSの確立手順：Planの中で何を先に行う？

ISMSを確立するときは、リスクを把握してから必要な管理策を選び、その結果を適用宣言書（SoA：Statement of Applicability）にまとめます。

<div style="max-width:34rem;margin:1rem auto;text-align:center;line-height:1.6">
  <div style="border:2px solid #648c96;border-radius:12px;padding:.8rem;background:#f1f7f8;color:#223b41">
    <strong>Plan（計画）の流れ</strong>
    <div style="border:1px solid #b4c6c9;border-radius:8px;background:white;padding:.6rem;margin-top:.6rem">適用範囲・方針を決める</div>
    <div aria-hidden="true">↓</div>
    <div style="border:1px solid #b4c6c9;border-radius:8px;background:white;padding:.6rem">リスクアセスメント<br>特定・分析・評価</div>
    <div aria-hidden="true">↓</div>
    <div style="border:1px solid #b4c6c9;border-radius:8px;background:white;padding:.6rem">リスク対応を決め、必要な管理策を選ぶ</div>
    <div aria-hidden="true">↓</div>
    <div style="border:1px solid #b4c6c9;border-radius:8px;background:white;padding:.6rem">適用宣言書を作成する</div>
  </div>
  <div aria-hidden="true">↓</div>
  <div style="border:1px solid #648c96;border-radius:8px;padding:.6rem">Do：計画した対策の実施・運用</div>
</div>

適用宣言書には、必要な管理策、採用理由、実施状況、附属書Aの管理策を除外する場合の理由などを整理します。管理策の抜け漏れがないか附属書Aと比較することも重要です。

例えば、架空の会社で機密ファイルの漏えいを防ぐ場合を考えます。

1. **リスクの分析・評価**：権限のない人がファイルを閲覧できる可能性と影響を調べ、対応の必要性を判断する。
2. **管理策の選択**：アクセス権の制限など、リスクを低減するための対策を選ぶ。
3. **適用宣言書の作成**：アクセス制限を採用する理由と実施状況を記録する。

図解と具体例で確認した順序を、[触って覚える：ISMSの確立手順](#isms-sequence-practice)で試してみましょう。

この図は試験対策用に簡略化したものです。実務ではリスク対応計画の作成や残留リスクの受容、承認、見直しも行います。

旧規格 JIS Q 27001:2006 を前提とする過去問では、管理目的及び管理策の選択という表現が使われます。現行の JIS Q 27001:2023 と2025年の追補では、リスク対応に必要な管理策を特定する考え方を押さえましょう。PDCAへの対応付けは学習用の整理であり、現行規格がこの図の順番を一律に要求するという意味ではありません。

公式情報：[ISMS-AC：ISMS適合性評価制度の概要](https://isms.jp/isms/about.html)、[JIPDEC：ISMSユーザーズガイド](https://www.jipdec.or.jp/library/smpo_doc.html)。

リスクの特定・分析・評価の違いは、[リスクアセスメントとは？](/fe/risk-assessment-process/)で確認できます。適用宣言書の内容を詳しく学ぶ場合は、[SG：適用宣言書とは？](/sg/statement-of-applicability/)も参考になります。


### Do

Doでは、Planで決めた内容を実行します。

- セキュリティ対策を実施する
- 教育や訓練を行う
- 日常の運用を行う
- 決められた手順に従って管理する

キーワードは、**実施・運用・実行**です。

### Check

Checkでは、実施した内容が予定どおり機能しているか確認します。

- 運用状況を監視する
- 実施状況をレビューする
- 有効性を評価する
- 問題がないか確認する

キーワードは、**監視・点検・レビュー・確認**です。

### Act

Actでは、Checkで見つかった問題を是正し、仕組みを改善します。

- 問題を是正する
- 改善策を実施する
- 方針や手順を見直す
- 次のPDCAにつなげる

キーワードは、**是正・見直し・改善**です。

公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)から確認できます。

## 科目Aでどう出る？

科目Aでは、ISMSの活動を見て、PDCAのどこに当たるかを選ぶ問題が考えられます。

まずは、動作を見ます。

<table class="study-trace-table">
  <thead>
    <tr><th scope="col">問題文の表現</th><th scope="col">判断</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">リスクを特定・分析・評価する</th><td>Plan</td></tr>
    <tr><th scope="row">方針や対策を決める</th><td>Plan</td></tr>
    <tr><th scope="row">対策を実施する</th><td>Do</td></tr>
    <tr><th scope="row">運用する</th><td>Do</td></tr>
    <tr><th scope="row">実施状況を監視する</th><td>Check</td></tr>
    <tr><th scope="row">レビューする</th><td>Check</td></tr>
    <tr><th scope="row">問題を是正する</th><td>Act</td></tr>
    <tr><th scope="row">改善策を実施する</th><td>Act</td></tr>
  </tbody>
</table>

### 「評価」という言葉だけでCheckにしない

最も迷いやすいポイントです。

```text
リスクを評価する
→ これからの対策を決めるため
→ Plan
```

一方で、

```text
実施した対策の有効性を評価する
→ 実施結果を確認するため
→ Check
```

となります。

つまり、同じ「評価」でも、**何を評価しているか**を確認します。


### 触って覚える：ISMSの確立手順
{: #isms-sequence-practice }

最初に行う作業から順に選び、3つそろったら「判定する」を押してください。

<link rel="stylesheet" href="{{ '/assets/css/fe-three-tier-processing-order.css' | relative_url }}">
<div class="fe-order-demo" id="fe-isms-sequence" hidden>
  <div class="fe-order-demo__choices">
    <button type="button" data-step="2" aria-pressed="false">適用宣言書を作成する</button>
    <button type="button" data-step="1" aria-pressed="false">必要な管理策を選ぶ</button>
    <button type="button" data-step="0" aria-pressed="false">リスクを分析・評価する</button>
  </div>
  <strong>選んだ順序</strong>
  <ol class="fe-order-demo__sequence"></ol>
  <div class="fe-order-demo__controls">
    <button type="button" data-check>判定する</button>
    <button type="button" data-undo>一つ戻す</button>
    <button type="button" data-reset>リセット</button>
  </div>
  <p class="fe-order-demo__status" role="status" aria-live="polite"></p>
</div>
<noscript>リスクの分析・評価 → 管理策の選択 → 適用宣言書の作成、の順です。</noscript>
<script>
(function () {
  var root = document.getElementById('fe-isms-sequence');
  if (!root) return;
  var buttons = Array.from(root.querySelectorAll('[data-step]'));
  var sequence = root.querySelector('ol');
  var status = root.querySelector('[role="status"]');
  var check = root.querySelector('[data-check]');
  var undo = root.querySelector('[data-undo]');
  var reset = root.querySelector('[data-reset]');
  var picked = [];
  function render() {
    buttons.forEach(function (button) {
      var used = picked.indexOf(button) !== -1;
      button.disabled = used;
      button.setAttribute('aria-pressed', String(used));
    });
    sequence.textContent = '';
    picked.forEach(function (button) {
      var item = document.createElement('li');
      item.textContent = button.textContent;
      sequence.appendChild(item);
    });
    check.disabled = picked.length !== 3;
    undo.disabled = reset.disabled = picked.length === 0;
    status.dataset.result = '';
    status.textContent = picked.length === 3 ? '判定するを押して確認しましょう。' : picked.length + ' / 3 件選択中。次の作業を選んでください。';
  }
  buttons.forEach(function (button) {
    button.addEventListener('click', function () {
      if (picked.indexOf(button) !== -1 || picked.length === 3) return;
      picked.push(button);
      render();
      var next = buttons.find(function (b) { return !b.disabled; });
      (next || check).focus();
    });
  });
  check.addEventListener('click', function () {
    if (picked.length !== 3) return;
    var correct = picked.every(function (b, i) { return Number(b.dataset.step) === i; });
    status.dataset.result = correct ? 'ok' : 'retry';
    status.textContent = correct ? '正解です。危険を評価してから対策を選び、その根拠を文書にまとめます。' : '順序を見直しましょう。対策を選ぶにはリスクの評価が必要で、適用宣言書には選んだ管理策を記載します。';
  });
  undo.addEventListener('click', function () { if (picked.length) { var last = picked.pop(); render(); last.focus(); } });
  reset.addEventListener('click', function () { picked = []; render(); buttons[0].focus(); });
  render();
  root.hidden = false;
})();
</script>


### 試験中の判断順

迷ったときは、次の順番で考えます。

```text
1. これから何をするか決めている？
→ Plan

2. 決めたことを実行している？
→ Do

3. 実行した結果を確認している？
→ Check

4. 問題を直している？
→ Act
```

この順番なら、用語だけに引っ張られにくくなります。

## どんな場面で使う？

PDCAは、ISMSに限らず、組織の管理や改善を継続的に行う場面で使われます。

ISMSでは、例えば次の流れです。

```text
リスクを把握する
↓
必要な対策を計画する
↓
対策を実施する
↓
実施状況を確認する
↓
改善する
↓
再びリスクや計画を見直す
```

一度対策を実施して終わりではなく、環境の変化や新しい脅威に合わせて見直していくことが重要です。

FEでは、PDCA一般の意味だけでなく、**具体的な作業を4段階のどこへ置くか**を判断できるようにしておくと対応しやすくなります。

## よくある誤解・混同

### リスクアセスメントは「評価」だからCheck？

違います。

```text
リスクアセスメント
→ これから対策を考えるための評価
→ Plan
```

```text
対策の実施状況を評価
→ 実施後の確認
→ Check
```

「評価」という単語ではなく、**評価の目的とタイミング**で切り分けます。

### 改善策を「実施」するからDo？

ここもひっかけになりやすいところです。

「実施」という言葉だけを見るとDoに見えますが、改善策の実施は**問題を是正・改善する活動**なのでActです。

```text
計画したセキュリティ対策を実施
→ Do

問題を受けて改善策を実施
→ Act
```

### 運用状況を「管理」するからCheck？

「管理」という言葉は広いので、それだけでは判断しません。

日常的な運用を実施・維持する活動ならDoです。

一方、運用が適切かを監視・評価するならCheckです。

```text
運用する
→ Do

運用状況を監視・レビューする
→ Check
```

### PDCAは一度回せば終わり？

PDCAは繰り返して改善する考え方です。

```text
Plan → Do → Check → Act
                  ↓
              次のPlanへ
```

Actで改善した内容は、次のPlanにつながります。

## 確認問題（基本情報技術者試験対策）

ISMSのPDCAにおいて、Planに該当する活動として最も適切なものはどれか。

- ア. 情報セキュリティ対策の運用を行う
- イ. 実施した対策の有効性をレビューする
- ウ. 発見した問題に対する改善策を実施する
- エ. 情報資産に対するリスクを特定・分析・評価する

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：エ**

リスクアセスメントは、これから必要な対策を決めるためにリスクを特定・分析・評価する活動なので、Planに該当します。

- アはDoです。
- イはCheckです。
- ウはActです。

「評価」という言葉だけでCheckと判断せず、**実施前のリスク評価なのか、実施後の結果評価なのか**を確認することがポイントです。

</details>

## まとめ（試験直前用）

- Plan：リスクアセスメント、方針・対策の計画
- Do：対策の実施、運用
- Check：監視、点検、レビュー、実施結果の評価
- Act：是正、見直し、改善
- **リスクアセスメントは「評価」でもPlan**
- **ISMS確立時は、リスク評価 → 管理策の選択 → 適用宣言書の作成**
- **改善策の実施は「実施」でもAct**
- 単語だけでなく、「実施前・実施中・実施後・改善」のどこかで判断する

{% include fe_article_footer.html %}
