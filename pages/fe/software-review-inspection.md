---
layout: page
title: インスペクションとは？ウォークスルー・ラウンドロビン・パスアラウンドとの違い【基本情報技術者試験】
description: ソフトウェアレビューの代表手法であるインスペクションを、ウォークスルー・ラウンドロビン・パスアラウンドとの違いから整理します。モデレータ、役割分担、チェックリスト、正式な記録という判断語をFE科目A向けに解説します。
permalink: /fe/software-review-inspection/
tags: [fe, fe-technology, software-engineering, review]
fe_section: テクノロジ系
fe_subsection: ソフトウェア開発管理技術
fe_order: 545
date: 2026-09-08
last_modified_at: 2026-12-14
---

## まず結論

**インスペクション**は、参加者の役割をあらかじめ明確にし、モデレータの進行の下で、チェックリストなどを使って成果物を確認し、正式な記録を残すレビュー手法です。

基本情報技術者試験では、次の判断語をセットで覚えると切り分けやすくなります。

```text
役割を明確にする
+ モデレータ
+ チェックリスト
+ 正式な記録
→ インスペクション
```

このページは、**インスペクション・ウォークスルー・ラウンドロビン・パスアラウンドを比較して見分ける記事**です。ウォークスルー単体の進め方や狙いは、[ウォークスルーとは？](/fe/walkthrough-review/) を参照してください。

## 直感的な説明

ソフトウェアレビューは、設計書やプログラムなどの成果物を複数人で確認し、欠陥や問題点を早い段階で見つける活動です。

レビュー手法によって、進め方の「正式さ」が異なります。

```text
作成者が説明しながら確認
→ ウォークスルー

参加者が順番に発言・司会
→ ラウンドロビン

役割を決めて正式に確認
→ インスペクション

成果物を回覧してコメント
→ パスアラウンド
```

インスペクションは、この中でも特に**形式的なレビュー**です。

## 定義・仕組み

インスペクションでは、レビュー参加者がそれぞれ明確な役割を持ちます。

代表的な役割には、次のようなものがあります。

- モデレータ：レビュー全体を進行・調整する
- オーナー／作成者：成果物を作成し、レビュー後に必要な修正を行う
- インスペクタ／レビューア：問題点を確認する
- プレゼンタ：成果物の内容を説明する
- スクライブ：指摘事項や結果を記録する

実際の名称や役割分担は組織や手法によって異なることがありますが、FE試験では、**役割が明確に決められている**ことが重要な特徴です。

### インスペクションの5つの役割を見分ける

設計書のレビューを例にすると、モデレータ（モデレーター）が会議を進行し、プレゼンタが資料を説明します。インスペクタが欠陥を発見し、スクライブが指摘事項を記録します。オーナーはその指摘を受けて成果物を修正します。

<table class="study-comparison study-comparison--stack">
  <thead><tr><th scope="col">担当者</th><th scope="col">役割と判断語</th></tr></thead>
  <tbody>
    <tr><th scope="row">モデレータ（Moderator）</th><td>進行：レビューを主導し、参加者の役割を調整する。</td></tr>
    <tr><th scope="row">オーナー（Owner）</th><td>修正：成果物の作成者として、発見された欠陥に対応する。</td></tr>
    <tr><th scope="row">インスペクタ（Inspector）</th><td>発見：成果物を評価し、欠陥を見つける。</td></tr>
    <tr><th scope="row">プレゼンタ（Presenter）</th><td>説明：レビュー対象の資料を参加者に説明する。</td></tr>
    <tr><th scope="row">スクライブ（Scribe）</th><td>記録：欠陥や課題、コメントを記録する。</td></tr>
  </tbody>
</table>

**進行と説明、発見と記録、発見と修正は別の役割**として覚えましょう。これらは役割の区別であり、必ず5人の別々の参加者が必要という意味ではありません。

また、インスペクションでは、チェックリストなどの基準を使って成果物を確認し、レビュー結果を正式に記録します。

```text
事前準備
↓
役割分担
↓
チェックリスト等で確認
↓
指摘事項を記録
↓
修正・フォロー
```

## 科目Aでどう出る？

科目Aでは、複数のレビュー方法の説明から名称を選ばせる問題に注意します。

### インスペクション

```text
モデレータ
役割分担
チェックリスト
正式な記録
→ インスペクション
```

### ウォークスルー

ウォークスルーは、成果物の作成者が内容を説明しながら、参加者から質問やコメントを受けるレビューです。

```text
作成者が説明
+ 会議形式
+ 参加者が質問・コメント
→ ウォークスルー
```

### ラウンドロビン

ラウンドロビンは、参加者が順番に発言したり、司会・レビュー担当を交代しながら進める方法です。

```text
順番に回す
→ ラウンドロビン
```

### パスアラウンド

パスアラウンドは、レビュー対象となる成果物を複数のレビューアに配布・回覧し、コメントを集める方法です。

```text
成果物を回覧
→ パスアラウンド
```

試験中は、次の表で切り分けると分かりやすいです。

| 問題文の表現 | 判断 |
|---|---|
| 作成者が説明し、参加者が質問する | ウォークスルー |
| 順番に司会・発言を担当する | ラウンドロビン |
| モデレータ・明確な役割・チェックリスト・記録 | インスペクション |
| 成果物を回覧してコメントする | パスアラウンド |

特に迷いやすいのが、**ウォークスルーとインスペクション**です。

どちらも複数人で成果物を確認し、会議形式で実施されることがあります。したがって、**「会議をするかどうか」だけでは切り分けられません。**

試験では、次の2段階で見ると判断しやすくなります。

```text
1. 誰が中心かを見る
   作成者が説明する
   → ウォークスルー

   モデレータが進行する
   → インスペクションの可能性が高い

2. どれだけ形式的かを見る
   柔軟に質問・コメント
   → ウォークスルー

   明確な役割分担
   + チェックリスト
   + 正式な記録
   → インスペクション
```

つまり、**「作成者中心か、モデレータ中心か」→「柔軟か、形式的か」**の順に見るのがポイントです。


### 触って覚える：4つのレビュー方法を場面から見分ける

**見るポイント：**「会議形式かどうか」ではなく、**作成者の説明・順番交代・モデレータと正式な手順・成果物の回覧**のどれが中心かを読み取ります。

まず場面を読んで予想し、選択肢を押してください。選んだ後に正誤と理由が表示されます。4場面は何度でも練習でき、場面を移ると前の回答は消えます。

{% include study_choice_quiz_assets.html %}

<div id="fe-review-method-quiz" class="study-choice-quiz" data-study-choice-quiz>
  <div class="study-choice-quiz__interactive" hidden>
    <p class="study-choice-quiz__counter" data-counter>問題 1 / 4</p>
    <div class="study-choice-quiz__scenario">
      <strong>レビュー中の状況</strong>
      <p data-scenario></p>
    </div>
    <p class="study-choice-quiz__prompt">どのレビュー方法でしょうか？</p>
    <div class="study-choice-quiz__choices" role="group" aria-label="レビュー方法を選ぶ">
      <button type="button" data-answer="walkthrough" aria-pressed="false">ウォークスルー</button>
      <button type="button" data-answer="inspection" aria-pressed="false">インスペクション</button>
      <button type="button" data-answer="roundrobin" aria-pressed="false">ラウンドロビン</button>
      <button type="button" data-answer="passaround" aria-pressed="false">パスアラウンド</button>
    </div>
    <div class="study-choice-quiz__feedback" data-feedback role="status" aria-live="polite" aria-atomic="true" hidden></div>
    <div class="study-choice-quiz__nav">
      <button type="button" data-prev>前の問題</button>
      <button type="button" data-next>次の問題</button>
      <button type="button" data-reset>この問題をやり直す</button>
    </div>
  </div>
  <div class="study-choice-quiz__fallback">
    <p><strong>JavaScriptなしでも復習できます：</strong> 作成者が説明するのがウォークスルー、参加者が順番に進めるのがラウンドロビン、役割・チェックリスト・記録をそろえるのがインスペクション、成果物を回覧するのがパスアラウンドです。詳しい比較は直前の表も参照してください。</p>
  </div>
</div>



<script type="application/json" id="fe-review-method-quiz-data">
[
  {
    "text": "成果物の作成者が設計書の処理を順に説明し、参加者がその場で質問やコメントをしている。",
    "answer": "walkthrough",
    "reason": "作成者が説明しながら確認することが中心なので、ウォークスルーです。会議形式というだけでは判断できません。"
  },
  {
    "text": "モデレータが進行し、参加者には明確な役割がある。チェックリストに従って欠陥を確認し、結果を正式に記録する。",
    "answer": "inspection",
    "reason": "モデレータ・役割分担・チェックリスト・正式な記録という組合せがインスペクションの決め手です。"
  },
  {
    "text": "参加者が順番にレビューの司会や発言を担当し、全員に順番が回るように進めている。",
    "answer": "roundrobin",
    "reason": "順番に担当や発言を回すことがラウンドロビンの特徴です。成果物の回覧とは異なります。"
  },
  {
    "text": "作成した設計書を複数のレビューアに配布・回覧し、それぞれのコメントを集めている。",
    "answer": "passaround",
    "reason": "成果物を配布・回覧して意見を集めるので、パスアラウンドです。"
  }
]
</script>

※ 学習用に特徴を強調した例です。実際のレビューでは、複数の方法に共通する運営・記録が使われることもあります。


### 触って覚える：インスペクションの役割

**見るポイント：** 作業を行う人の役割を予想し、選択肢を押して理由を確認しましょう。前のレビュー技法クイズとは別に、参加者の役割を練習します。

<div id="fe-inspection-role-quiz" class="study-choice-quiz" data-study-choice-quiz>
  <div class="study-choice-quiz__interactive" hidden>
    <p class="study-choice-quiz__counter" data-counter>問題 1 / 5</p>
    <div class="study-choice-quiz__scenario">
      <strong>レビュー中の状況</strong>
      <p data-scenario></p>
    </div>
    <p class="study-choice-quiz__prompt">この作業を担当する役割は何でしょうか？</p>
    <div class="study-choice-quiz__choices" role="group" aria-label="参加者の役割を選ぶ">
      <button type="button" data-answer="moderator" aria-pressed="false">モデレータ</button>
      <button type="button" data-answer="owner" aria-pressed="false">オーナー</button>
      <button type="button" data-answer="inspector" aria-pressed="false">インスペクタ</button>
      <button type="button" data-answer="presenter" aria-pressed="false">プレゼンタ</button>
      <button type="button" data-answer="scribe" aria-pressed="false">スクライブ</button>
    </div>
    <div class="study-choice-quiz__feedback" data-feedback role="status" aria-live="polite" aria-atomic="true" hidden></div>
    <div class="study-choice-quiz__nav">
      <button type="button" data-prev>前の問題</button>
      <button type="button" data-next>次の問題</button>
      <button type="button" data-reset>この問題をやり直す</button>
    </div>
  </div>
  <div class="study-choice-quiz__fallback" markdown="1">

仕様書の確認会議で、参加者が担当する作業を進められるよう議事を調整した人は、どの役割でしょうか。

- ア：スクライブ
- イ：モデレータ
- ウ：プレゼンタ
- エ：オーナー

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- ア：指摘事項の記録を担当します。
- イ：会議の進行と役割の調整を担当します。
- ウ：資料の説明を担当します。
- エ：成果物の修正を担当します。

</details>

  </div>
</div>

<script type="application/json" id="fe-inspection-role-quiz-data">
[
  {
    "text": "設計書を読み、仕様と処理の矛盾を見つけた。",
    "answer": "inspector",
    "reason": "欠陥を発見するのがインスペクタです。記録や修正とは区別します。"
  },
  {
    "text": "会議の進行を調整し、各参加者が担当の作業を行えるようにした。",
    "answer": "moderator",
    "reason": "会議を主導し、役割を調整するのがモデレータです。資料の説明役とは異なります。"
  },
  {
    "text": "会議で挙がった欠陥とコメントを記録した。",
    "answer": "scribe",
    "reason": "指摘事項を記録するのがスクライブです。欠陥を発見する役割とは異なります。"
  },
  {
    "text": "レビュー後に指摘を受けて、自分が作成した設計書を修正した。",
    "answer": "owner",
    "reason": "成果物を作成し、必要な修正を行うのがオーナーです。"
  },
  {
    "text": "参加者が確認できるよう、設計書の処理内容を説明した。",
    "answer": "presenter",
    "reason": "資料を説明するのがプレゼンタです。会議全体の進行役とは異なります。"
  }
]
</script>

## どんな場面で使う？

インスペクションは、設計書や仕様書、プログラムなどの成果物について、重要な欠陥を早期に発見したい場面で使われます。

開発の後工程で欠陥が見つかるほど、修正の影響範囲やコストは大きくなりやすいため、レビューによって早めに問題を見つけることが重要です。

```text
実装後に欠陥発見
→ 修正範囲が大きくなりやすい

設計・レビュー段階で欠陥発見
→ 早い段階で修正できる
```

FE試験では、レビューの細かな運用手順よりも、**どのレビュー手法がどの特徴を持つか**を見分けられることが重要です。

## よくある誤解・混同

### インスペクションとウォークスルーは同じ？

違います。

ウォークスルーは、作成者が説明しながら進める比較的柔軟なレビューです。

一方、インスペクションは、役割分担や進行方法をあらかじめ決めて実施する、より形式的なレビューです。

```text
作成者の説明が中心
→ ウォークスルー

役割分担・モデレータ・記録
→ インスペクション
```

### 会議形式ならウォークスルー？

いいえ。

ウォークスルーもインスペクションも、複数人が集まってレビューすることがあります。

そのため、**「会議形式」という言葉だけでは判断しません。**

```text
会議形式
+ 作成者が説明
→ ウォークスルー

会議形式
+ モデレータ
+ 明確な役割
+ チェックリスト・正式記録
→ インスペクション
```

### モデレータがいれば必ずインスペクション？

モデレータという語は強い手掛かりですが、それだけで判断せず、**明確な役割分担、チェックリスト、正式な記録**と組み合わせて見ます。

### パスアラウンドは会議形式？

基本的には、成果物を回覧してコメントを集める方式です。

```text
会議で作成者が説明
→ ウォークスルー

成果物を回してコメント
→ パスアラウンド
```

### ラウンドロビンとパスアラウンドは同じ？

違います。

```text
人の順番を回す
→ ラウンドロビン

成果物を回す
→ パスアラウンド
```

この違いで覚えると整理しやすくなります。

## まとめ（試験直前用）

- 作成者が説明する → ウォークスルー
- 参加者が順番に発言・司会する → ラウンドロビン
- モデレータ・役割分担・チェックリスト・正式な記録 → インスペクション
- 成果物を回覧してコメントする → パスアラウンド
- 「会議形式」だけではウォークスルーとインスペクションを区別できない
- インスペクションは、他のレビュー手法より形式的
- 役割の区別は、進行＝モデレータ、修正＝オーナー、発見＝インスペクタ、説明＝プレゼンタ、記録＝スクライブ

```text
説明する
→ ウォークスルー

順番に回す
→ ラウンドロビン

正式・役割・モデレータ
→ インスペクション

回覧する
→ パスアラウンド
```

> **「説明・順番・正式・回覧」で切り分ける。**

{% include fe_article_footer.html %}
