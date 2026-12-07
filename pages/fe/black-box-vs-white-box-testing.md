---
layout: page
title: ブラックボックステストとホワイトボックステストの違い｜FE試験での見分け方【基本情報技術者試験】
description: ブラックボックステストとホワイトボックステストの違いを「何を基準にテストケースを設計するか」で比較し、仕様・入出力と内部構造・処理経路を見分ける判断軸、代表手法、FE試験のひっかけを整理します。
permalink: /fe/black-box-vs-white-box-testing/
tags: [fe, fe-technology, programming, testing]
fe_section: テクノロジ系
fe_subsection: システム開発技術
fe_order: 25
date: 2026-08-09
last_modified_at: 2026-12-07
---

## まず結論

ブラックボックステストとホワイトボックステストの違いは、**何を基準にテストケースを設計するか**です。

```text
仕様・入力・出力を見る
→ ブラックボックステスト

内部構造・処理手順・分岐を見る
→ ホワイトボックステスト
```

FE試験では、誰がテストするか、いつテストするかよりも、**テストケース設計の根拠**を見ると選択肢を切りやすくなります。

迷ったら、次の1問を自分に聞きます。

> **このテストケースを作るために、プログラムの中身を見る必要があるか？**

- 見なくても仕様から作れる → ブラックボックステスト
- 中のロジックや経路を見る → ホワイトボックステスト

このページは、**2つのテスト手法を横並びにして、FE試験で選択肢を切ること**に重点を置いています。

個別の仕組みを詳しく確認したい場合は、[ブラックボックステストとは？](/fe/black-box-testing/) と [ホワイトボックステストとは？](/fe/white-box-testing/) を参照してください。

## 直感的な説明

自動販売機をテストする場面で考えてみます。

### ブラックボックステスト

自動販売機の中は見ません。

```text
100円を入れる
↓
100円の商品を選ぶ
↓
商品が出るか確認する
```

見るのは、**入力と結果**です。

### ホワイトボックステスト

自動販売機の中の制御まで見ます。

```text
金額判定を通ったか
↓
商品選択の分岐を通ったか
↓
商品排出の処理が実行されたか
```

見るのは、**内部でどの処理を通ったか**です。

つまり、同じ製品をテストしていても、注目する場所が違います。

```text
外から見る → ブラック
中まで見る → ホワイト
```

## 定義・仕組み

両者を比較すると、違いがはっきりします。

<table class="study-comparison study-comparison--pair" role="table">
<thead role="rowgroup"><tr role="row"><th id="testcmp-point" scope="col" role="columnheader">比較ポイント</th><th id="testcmp-black" scope="col" role="columnheader">ブラックボックステスト</th><th id="testcmp-white" scope="col" role="columnheader">ホワイトボックステスト</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="testcmp-r0" scope="row" role="rowheader">主に見るもの</th><td role="cell" headers="testcmp-r0 testcmp-black"><span class="study-comparison__label" aria-hidden="true">ブラックボックステスト</span>外部仕様</td><td role="cell" headers="testcmp-r0 testcmp-white"><span class="study-comparison__label" aria-hidden="true">ホワイトボックステスト</span>内部構造</td></tr>
<tr role="row"><th id="testcmp-r1" scope="row" role="rowheader">テスト設計の基準</th><td role="cell" headers="testcmp-r1 testcmp-black"><span class="study-comparison__label" aria-hidden="true">ブラックボックステスト</span>機能、入力、出力、インタフェース</td><td role="cell" headers="testcmp-r1 testcmp-white"><span class="study-comparison__label" aria-hidden="true">ホワイトボックステスト</span>ソースコード、処理手順、分岐、経路</td></tr>
<tr role="row"><th id="testcmp-r2" scope="row" role="rowheader">中身を見る必要</th><td role="cell" headers="testcmp-r2 testcmp-black"><span class="study-comparison__label" aria-hidden="true">ブラックボックステスト</span>基本的にない</td><td role="cell" headers="testcmp-r2 testcmp-white"><span class="study-comparison__label" aria-hidden="true">ホワイトボックステスト</span>ある</td></tr>
<tr role="row"><th id="testcmp-r3" scope="row" role="rowheader">代表的な考え方</th><td role="cell" headers="testcmp-r3 testcmp-black"><span class="study-comparison__label" aria-hidden="true">ブラックボックステスト</span>同値分割、境界値分析（限界値分析）</td><td role="cell" headers="testcmp-r3 testcmp-white"><span class="study-comparison__label" aria-hidden="true">ホワイトボックステスト</span>命令網羅、判定条件網羅、条件網羅</td></tr>
<tr role="row"><th id="testcmp-r4" scope="row" role="rowheader">試験での合図</th><td role="cell" headers="testcmp-r4 testcmp-black"><span class="study-comparison__label" aria-hidden="true">ブラックボックステスト</span>仕様、入力、出力、境界</td><td role="cell" headers="testcmp-r4 testcmp-white"><span class="study-comparison__label" aria-hidden="true">ホワイトボックステスト</span>ロジック、分岐、条件、経路</td></tr>
</tbody>
</table>

### ブラックボックステストの考え方

例えば、仕様が次のようになっているとします。

```text
入力できる値は1～100
```

この仕様から、次のような入力を考えます。

```text
0, 1, 2, 99, 100, 101
```

ここでは、ソースコードを読まなくてもテストケースを作れます。

この考え方を詳しく確認したい場合は、[ブラックボックステストとは？仕様からテストケースを設計する考え方](/fe/black-box-testing/) を参照してください。

### ホワイトボックステストの考え方

一方、プログラム内部に次のような分岐があるとします。

```text
if score >= 60
    合格の処理
else
    不合格の処理
```

このとき、真側と偽側の両方を通るか確認するには、内部の条件式を見る必要があります。

この考え方を詳しく確認したい場合は、[ホワイトボックステストとは？内部構造を見て処理経路を確認する方法](/fe/white-box-testing/) を参照してください。

さらに、命令網羅・判定条件網羅・条件網羅などを整理したい場合は、[ホワイトボックステストの網羅基準とは？](/fe/white-box-test-coverage/) へ進むと学習がつながります。

### 触って覚える：同じ入力でも選ぶ根拠が違う

0～100の整数を入力し、60点以上を合格とする仕様で考えます。ここでは有効な入力の合否境界と、内部の一つの判定だけを扱います。

分岐網羅率は、真・偽の二つの分岐のうち実行した割合です。合否境界の確認数は、59点・60点のうち実行した数です。

30点と80点だけで、両方の目標を達成できるでしょうか。まず30点を選んで「テストを実行」を押し、確認状況を見てみましょう。

<style>
#fe-test-design-demo { border:1px solid #93b0c2; border-radius:12px; padding:.75rem; margin:1rem 0 1.3rem; }
#fe-test-design-demo [hidden] { display:none !important; }
#fe-test-design-demo button { min-height:44px; min-width:0; border:1px solid #246d9b; border-radius:8px; background:transparent; color:inherit; font:inherit; padding:.4rem; cursor:pointer; overflow-wrap:anywhere; }
#fe-test-design-demo button[aria-pressed="true"], #fe-test-design-run { background:#185a91; color:#fff; font-weight:700; }
#fe-test-design-demo button:focus-visible { outline:3px solid #246d9b; outline-offset:2px; }
#fe-test-design-demo .test-mode, #fe-test-design-demo .test-checks { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:.4rem; }
#fe-test-design-demo .test-scores { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:.4rem; }
#fe-test-design-demo .test-checks > div { border:1px solid #93b0c2; border-radius:8px; padding:.4rem; text-align:center; overflow-wrap:anywhere; }
#fe-test-design-demo .test-checks strong { display:block; }
#fe-test-design-demo .test-checks .is-done { background:#e2efe8; color:#195538; border-color:#287c49; }
#fe-test-design-demo progress { width:100%; height:1rem; accent-color:#287c49; }
#fe-test-design-demo .test-flow { display:grid; grid-template-columns:minmax(0,1fr) auto minmax(0,1.5fr) auto minmax(0,1fr); align-items:center; gap:.15rem; text-align:center; margin:.75rem 0; }
#fe-test-design-demo .test-flow > div { border:1px solid #93b0c2; border-radius:6px; padding:.3rem .15rem; overflow-wrap:anywhere; }
#fe-test-design-demo .test-flow .test-box { background:#263343; color:#fff; }
#fe-test-design-demo .test-flow strong { display:block; }
#fe-test-design-demo .test-feedback { border-left:4px solid #246d9b; padding:.5rem; margin:.75rem 0; background:rgba(36,109,155,.07); overflow-wrap:anywhere; }
#fe-test-design-demo .test-feedback p { margin:.3rem 0; }
#fe-test-design-demo .test-feedback.is-done { border-color:#287c49; }
</style>
<div id="fe-test-design-demo">
  <p><strong>テスト手法を選ぶ</strong></p>
  <div class="test-mode" role="group" aria-label="テスト手法">
    <button type="button" data-mode="black" aria-pressed="false">ブラックボックス</button>
    <button type="button" data-mode="white" aria-pressed="true">ホワイトボックス</button>
  </div>
  <p id="fe-test-design-goal">目標：内部の真・偽の分岐を両方通す</p>
  <div id="fe-test-design-flow" style="margin:0.75rem 0;max-width:100%;overflow-wrap:anywhere;">
    <svg viewBox="0 0 300 150" width="100%" style="max-width:360px;display:block;margin:auto;" role="img" aria-label="点数が60以上なら合格、そうでなければ不合格となる分岐図">
      <rect x="100" y="4" width="100" height="24" rx="4" fill="#e2e8f0" stroke="#64748b"/>
      <text x="150" y="20" text-anchor="middle" font-size="12" fill="#172033">点数を入力</text>
      <path d="M150 28 V40" stroke="#64748b" fill="none"/>
      <path d="M150 40 L210 65 L150 90 L90 65 Z" fill="#e2e8f0" stroke="#64748b"/>
      <text x="150" y="69" text-anchor="middle" font-size="12" fill="#172033">60点以上？</text>
      <path id="fe-test-design-no" d="M90 65 H60 V112" fill="none" stroke="#64748b" stroke-width="2"/>
      <path id="fe-test-design-yes" d="M210 65 H240 V112" fill="none" stroke="#64748b" stroke-width="2"/>
      <text x="60" y="55" text-anchor="middle" font-size="12" fill="currentColor">偽</text><text x="240" y="55" text-anchor="middle" font-size="12" fill="currentColor">真</text>
      <rect x="12" y="112" width="96" height="28" rx="4" fill="#e2e8f0" stroke="#64748b"/><text x="60" y="130" text-anchor="middle" font-size="12" fill="#172033">不合格</text>
      <rect x="192" y="112" width="96" height="28" rx="4" fill="#e2e8f0" stroke="#64748b"/><text x="240" y="130" text-anchor="middle" font-size="12" fill="#172033">合格</text>
    </svg>
  </div>
  <div id="fe-test-design-box" class="test-flow" hidden>
    <div>入力<strong id="fe-test-design-input">—</strong></div><span aria-hidden="true">→</span>
    <div class="test-box">プログラム<br>内部非表示</div><span aria-hidden="true">→</span>
    <div>出力<strong id="fe-test-design-output">—</strong></div>
  </div>
  <p><strong>テストする点数</strong></p>
  <div class="test-scores" role="group" aria-label="入力する点数">
    <button type="button" data-score="0" aria-pressed="false">0点</button>
    <button type="button" data-score="30" aria-pressed="true">30点</button>
    <button type="button" data-score="59" aria-pressed="false">59点</button>
    <button type="button" data-score="60" aria-pressed="false">60点</button>
    <button type="button" data-score="80" aria-pressed="false">80点</button>
    <button type="button" data-score="100" aria-pressed="false">100点</button>
  </div>
  <button type="button" id="fe-test-design-run" style="width:100%;margin:.65rem 0;">テストを実行</button>
  <div id="fe-test-design-feedback" class="test-feedback">
    <p id="fe-test-design-result" role="status" aria-live="polite">まだ実行していません。</p>
    <label for="fe-test-design-progress" id="fe-test-design-metric">分岐網羅率：0%</label>
    <progress id="fe-test-design-progress" max="2" value="0"></progress>
    <div class="test-checks">
      <div id="fe-test-design-check0"><strong id="fe-test-design-label0">偽：不合格</strong><span id="fe-test-design-state0">○ 未確認</span></div>
      <div id="fe-test-design-check1"><strong id="fe-test-design-label1">真：合格</strong><span id="fe-test-design-state1">○ 未確認</span></div>
    </div>
    <p id="fe-test-design-history">実行済み：なし</p>
  </div>
  <button type="button" id="fe-test-design-reset" style="width:100%;">両モードの履歴をリセット</button>
</div>
<script>
(function () {
  var root = document.getElementById('fe-test-design-demo');
  if (!root) return;
  var get = function (name) { return document.getElementById('fe-test-design-' + name); };
  var history = {white: [], black: []};
  var last = {white: null, black: null};
  var mode = 'white', score = 30;
  function render() {
    var values = history[mode], n = last[mode], white = mode === 'white';
    var checks = white ? [values.some(function(v){return v < 60;}), values.some(function(v){return v >= 60;})] : [values.indexOf(59) !== -1, values.indexOf(60) !== -1];
    var count = Number(checks[0]) + Number(checks[1]);
    get('flow').hidden = !white;
    get('box').hidden = white;
    get('goal').textContent = white ? '目標：内部の真・偽の分岐を両方通す' : '目標：仕様上の合否境界を確認する';
    get('input').textContent = n === null ? '—' : n + '点';
    get('output').textContent = n === null ? '—' : n >= 60 ? '合格' : '不合格';
    ['no','yes'].forEach(function(key,i){
      get(key).setAttribute('stroke', white && checks[i] ? '#16a34a' : '#64748b');
      get(key).setAttribute('stroke-width', white && checks[i] ? '5' : '2');
    });
    root.querySelectorAll('[data-mode]').forEach(function(btn){btn.setAttribute('aria-pressed',String(btn.dataset.mode === mode));});
    root.querySelectorAll('[data-score]').forEach(function(btn){btn.setAttribute('aria-pressed',String(Number(btn.dataset.score) === score));});
    get('metric').textContent = white ? '分岐網羅率：' + count * 50 + '%' : '合否境界の確認：' + count + '/2';
    get('progress').value = count;
    [0,1].forEach(function(i){
      get('label'+i).textContent = (white ? ['偽：不合格','真：合格'] : ['59点：不合格','60点：合格'])[i];
      get('state'+i).textContent = checks[i] ? '✓ 確認済み' : '○ 未確認';
      get('check'+i).classList.toggle('is-done',checks[i]);
    });
    get('feedback').classList.toggle('is-done',count === 2);
    get('result').textContent = (n === null ? 'まだ実行していません。' : n + '点 → ' + (n >= 60 ? '合格' : '不合格') + '。') + ' ' + (count === 2 ? 'この教材の目標達成！' : 'あと' + (2-count) + '項目を確認しましょう。');
    get('history').textContent = '実行済み：' + (values.length ? values.join('、') + '点' : 'なし');
  }
  root.querySelectorAll('[data-mode]').forEach(function(btn){btn.addEventListener('click',function(){mode=btn.dataset.mode;render();});});
  root.querySelectorAll('[data-score]').forEach(function(btn){btn.addEventListener('click',function(){score=Number(btn.dataset.score);render();});});
  get('run').addEventListener('click',function(){if(history[mode].indexOf(score) === -1) history[mode].push(score);last[mode]=score;render();});
  get('reset').addEventListener('click',function(){history={white:[],black:[]};last={white:null,black:null};score=30;render();});
  render();
}());
</script>

30点と80点は真・偽の両方を通るため、この判定の分岐網羅率は100%になります。しかし、仕様上の合否境界である59点と60点はまだ確認していません。59点と60点は両方の目的に使えますが、テスト手法を区別するのは入力値そのものではなく、選んだ根拠です。分岐網羅率100%はすべての不具合が見つかったことを意味しません。また、この例では入力範囲外の検証は扱いません。

### Pythonで比べる：出力が正しくても不要な処理は残る

次の関数は、税抜価格から税込価格を求めます。

```python
def total_with_tax(price):
    tax = price * 0.10
    unused = price * 100  # 結果に使われない計算
    return price + tax

assert total_with_tax(1000) == 1100
```

`assert` による確認は成功します。入力1000に対して、期待どおり1100が返るためです。

しかし、`unused = price * 100` は結果に使われていません。

```text
外から見る
1000 → 関数 → 1100
         ↓
      出力は正しい

中を見る
tax を計算
unused を計算 ← 結果に使わない
合計を返す
```

この例で、**期待する出力を確かめる観点はブラックボックステストに相当**します。一方、不要な代入の存在を調べるには内部のコードを見る必要があります。

ただし、不要なコードを見つける方法がホワイトボックステストだけという意味ではありません。**コードレビューや静的解析**も有効です。

## 科目Aでどう出る？

科目Aでは、テストケースの設計方法を説明した選択肢を見て、ブラックボックステストかホワイトボックステストか判断する問題があります。

### まず「何を見ているか」を探す

問題文や選択肢の中で、次の言葉を探します。

**ブラックボックステスト：仕様・入出力が根拠**

- 機能仕様、インタフェース仕様
- 入力と出力
- 同値分割、境界値分析（限界値分析）

**ホワイトボックステスト：内部構造が根拠**

- ソースコード、処理手順
- 分岐・条件判定
- 命令網羅・分岐網羅

### 「検出できる不具合」で切り分ける

ブラックボックステストは内部構造を見ないので、**入力と出力に現れない内部上の問題は検出しにくい**という特徴があります。

例えば、次のようなものです。

```text
冗長なコード
使われない処理
分岐の網羅不足
```

これらは、外から見た動作が仕様どおりなら、ブラックボックステストだけでは見つけられないことがあります。

内部構造や実行経路を確認すると、入出力だけでは見えない問題を調べられます。ただし、不要な代入を見つけるにはコードレビューや静的解析も有効であり、命令や分岐を網羅しただけで発見できるとは限りません。

試験では、次のように切ります。

```text
冗長コードを検出できない
→ ブラックボックステストの特徴として正しい

命令や分岐の網羅率を使う
→ ホワイトボックステスト

内部構造に着目して実行箇所を確認する
→ ホワイトボックステスト
```

### 「いつ実施するか」では切らない

例えば、次のような表現には注意します。

```text
コーディングが終了した段階でテストする
```

これだけでは、ブラックボックステストかホワイトボックステストかは決まりません。

重要なのは、その後です。

```text
仕様を参照してテストケースを作る
→ ブラックボックス

ソースコードや内部構造を参照してテストケースを作る
→ ホワイトボックス
```

FE試験では、**時期ではなく設計根拠を見る**のが判断のコツです。

単体テスト・結合テスト・システムテストは対象や段階による分類です。ブラックボックステストとホワイトボックステストは設計根拠による分類で、単体テストでも両方を利用できます。

## 科目Bでどう使う？

科目Bでは、仕様とプログラムの両方を読む場面があります。

このとき、ブラックボックスとホワイトボックスの考え方を分けると、何を確認しているのか整理しやすくなります。

例えば、仕様が次のようになっているとします。

```text
1～100なら正常処理
それ以外はエラー
```

仕様だけから、`0, 1, 100, 101` などを選ぶならブラックボックス的な考え方です。

一方、プログラム内部の条件式を見て、真側と偽側の両方を通る入力を探すならホワイトボックス的な考え方です。

```text
仕様から入力を決める
→ ブラックボックス

分岐から入力を決める
→ ホワイトボックス
```

ホワイトボックス側の分岐の追い方を詳しく練習する場合は、[判定条件網羅（分岐網羅）とは？](/fe/branch-coverage/) を続けて読むと理解しやすくなります。

## よくある誤解・混同

### 誤解1：ブラックボックスは完成後、ホワイトボックスは開発中

実施時期だけでは区別できません。

```text
何を基準にテストケースを作るか
```

で判断します。

### 誤解2：開発者が行えばホワイトボックス

誰が実施するかも、本質的な判断基準ではありません。

内部構造やソースコードを基準にするならホワイトボックス、仕様を基準にするならブラックボックスです。

### 誤解3：「条件」という言葉があればホワイトボックス

条件の意味を確認します。

```text
入力条件の範囲を仕様から確認
→ ブラックボックス

プログラム内部の条件式の真偽を確認
→ ホワイトボックス
```

### 誤解4：ブラックボックスでも冗長コードを見つけられる

必ずしも見つけられるわけではありません。

ブラックボックステストは内部構造を見ないため、**入出力に影響しない冗長コードや不要な処理は検出できないことがあります**。

```text
外から見て仕様どおり
→ ブラックボックスでは合格し得る

内部に不要な処理が残っている
→ ホワイトボックス側で確認しやすい
```

### 誤解5：両方はどちらか一方だけ使う

ブラックボックステストとホワイトボックステストは、目的が異なります。

外から見える仕様だけでは内部の経路を十分に確認できず、内部の経路だけでは利用者から見た仕様どおりの振る舞いを十分に確認できない場合があります。

試験では、**どちらが優れているかではなく、何を確認する方法か**を切り分けます。

### ブラックボックス・ホワイトボックスと静的・動的は同じ分類？

違います。ブラックボックス・ホワイトボックスは**何を基にテストケースを設計するか**、静的・動的は**プログラムを実行して調べるか**という別の軸です。

例えば、内部の分岐からテストケースを作り、実際にプログラムを動かして網羅率を測る場合、ホワイトボックステストであり、測定は動的です。コードを実行せずに不要な代入を調べる静的解析とは区別します。

ツールの役割は[テスト支援ツールの違い](/fe/test-support-tools/)で確認できます。

## まとめ（試験直前用）

- **仕様・入力・出力**を見る → ブラックボックステスト
- **内部構造・処理手順・分岐**を見る → ホワイトボックステスト
- ブラックボックスでは、入出力に現れない冗長コードなどは検出しにくい
- 「いつ」「誰が」ではなく、**何を基準にテストケースを設計するか**で判断する
- 同値分割・限界値分析 → ブラックボックス側
- 命令網羅・判定条件網羅・条件網羅 → ホワイトボックス側

使い分けは次のように考えると迷いにくくなります。

- ブラックボックステスト自体を学ぶ → [ブラックボックステスト](/fe/black-box-testing/)
- ホワイトボックステスト自体を学ぶ → [ホワイトボックステスト](/fe/white-box-testing/)
- 2つを試験で見分ける → **このページ**
- 網羅基準を詳しく学ぶ → [ホワイトボックステストの網羅基準](/fe/white-box-test-coverage/)

{% include fe_article_footer.html %}