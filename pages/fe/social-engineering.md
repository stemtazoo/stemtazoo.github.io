---
layout: page
title: ソーシャルエンジニアリングとは？人の心理や不注意を狙う攻撃【基本情報技術者試験】
description: なりすまし、ショルダーハッキング、トラッシングを人の信頼や情報管理の隙という観点で整理し、バックドアの悪用や総当たり攻撃などと区別する科目Aの判断基準を学びます。
permalink: /fe/social-engineering/
tags: [fe, fe-technology, security, social-engineering, cyberattack]
fe_section: 情報セキュリティ
fe_subsection: セキュリティ技術
fe_order: 117
date: 2026-12-07
last_modified_at: 2026-12-07
related_articles:
  - /fe/cyberattack-methods-comparison/
  - /fe/phishing/
  - /fe/brute-force-attack/
  - /fe/physical-security-measures-comparison/
  - /fe/security-threat-countermeasures/
---

<link rel="stylesheet" href="{{ '/assets/css/fe-social-engineering-quiz.css' | relative_url }}">

## まず結論

**ソーシャルエンジニアリング（Social Engineering）**とは、人の心理・信頼・不注意や情報管理の隙を悪用して、認証情報などを不正に入手したり、不正な行動を取らせたりする手口です。

科目Aでは、情報を盗むという目的だけでなく、**何を利用して攻撃が成立するか**を確認します。

## 直感的な説明

鍵の掛かった部屋を想像してください。鍵の仕組みを破るのと、鍵を持つ人を信用させて開けてもらうのとでは、利用している弱点が違います。後者がソーシャルエンジニアリングの考え方です。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="se-table-1-term">着目する弱点</th><th role="columnheader" scope="col" id="se-table-1-desc">攻撃の例</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="se-table-1-r0" headers="se-table-1-term">人の信頼・判断</th><td role="cell" headers="se-table-1-r0 se-table-1-desc"><span class="study-comparison__label" aria-hidden="true">攻撃の例</span>関係者を装って秘密情報を求める</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="se-table-1-r1" headers="se-table-1-term">人の不注意・情報管理</th><td role="cell" headers="se-table-1-r1 se-table-1-desc"><span class="study-comparison__label" aria-hidden="true">攻撃の例</span>放置された書類や画面から情報を得る</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="se-table-1-r2" headers="se-table-1-term">技術的な仕組み</th><td role="cell" headers="se-table-1-r2 se-table-1-desc"><span class="study-comparison__label" aria-hidden="true">攻撃の例</span>プログラムの脆弱性や認証候補の総当たりを利用する</td></tr>
  </tbody>
</table>

<figure class="se-classification" aria-label="攻撃が成立する要因の比較">
  <div class="se-classification__root">何を利用して攻撃が成立する？</div>
  <div class="se-classification__branches">
    <div><strong>人の心理・情報管理の隙</strong><span>↓</span><b>ソーシャルエンジニアリング</b></div>
    <div><strong>技術的な仕組み・欠陥</strong><span>↓</span><b>技術的な攻撃</b></div>
  </div>
</figure>

攻撃の分類は排他的ではなく、実際には人をだます手口と技術的な手口が組み合わされることもあります。

## 定義・仕組み

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="se-table-2-term">代表的な手口</th><th role="columnheader" scope="col" id="se-table-2-desc">判断の手掛かり</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="se-table-2-r0" headers="se-table-2-term">なりすまし</th><td role="cell" headers="se-table-2-r0 se-table-2-desc"><span class="study-comparison__label" aria-hidden="true">判断の手掛かり</span>管理者などを装い、相手の信頼を悪用する</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="se-table-2-r1" headers="se-table-2-term">ショルダーハッキング</th><td role="cell" headers="se-table-2-r1 se-table-2-desc"><span class="study-comparison__label" aria-hidden="true">判断の手掛かり</span>画面や入力操作を直接盗み見る</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="se-table-2-r2" headers="se-table-2-term">トラッシング（スキャビンジング）</th><td role="cell" headers="se-table-2-r2 se-table-2-desc"><span class="study-comparison__label" aria-hidden="true">判断の手掛かり</span>廃棄物に残された情報を取得する</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="se-table-2-r3" headers="se-table-2-term">のぞき見</th><td role="cell" headers="se-table-2-r3 se-table-2-desc"><span class="study-comparison__label" aria-hidden="true">判断の手掛かり</span>放置された印刷物やメモなどを見る</td></tr>
  </tbody>
</table>

ショルダーハッキングはのぞき見の一種です。対面や電話だけでなく、メールや偽サイトを介した誘導にもソーシャルエンジニアリングの要素があります。

## 科目Aでどう出る？

攻撃対象ではなく、情報取得の方法を確認しましょう。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="se-table-3-term">手口</th><th role="columnheader" scope="col" id="se-table-3-desc">何を利用するか</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="se-table-3-r0" headers="se-table-3-term">ソーシャルエンジニアリング</th><td role="cell" headers="se-table-3-r0 se-table-3-desc"><span class="study-comparison__label" aria-hidden="true">何を利用するか</span>人の信頼や不注意、情報管理の隙</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="se-table-3-r1" headers="se-table-3-term">バックドアの悪用</th><td role="cell" headers="se-table-3-r1 se-table-3-desc"><span class="study-comparison__label" aria-hidden="true">何を利用するか</span>正規の認証などを迂回する侵入口</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="se-table-3-r2" headers="se-table-3-term"><a href="/fe/brute-force-attack/">ブルートフォース攻撃</a></th><td role="cell" headers="se-table-3-r2 se-table-3-desc"><span class="study-comparison__label" aria-hidden="true">何を利用するか</span>パスワードなどの候補の総当たり</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="se-table-3-r3" headers="se-table-3-term">バッファオーバーフロー攻撃</th><td role="cell" headers="se-table-3-r3 se-table-3-desc"><span class="study-comparison__label" aria-hidden="true">何を利用するか</span>メモリ領域外への書込みなどにつながるソフトウェアの欠陥</td></tr>
  </tbody>
</table>

### 触って覚える：攻撃の判断基準

各事例で何を利用した攻撃かを予想し、2つの選択肢から選びましょう。回答後に理由を確認できます。最後に5問中の正解数が表示されます。

<script defer src="{{ '/assets/js/fe-social-engineering-quiz.js' | relative_url }}"></script>

<div class="fe-learning-demo se-quiz" data-se-quiz hidden>
  <p data-se-progress>第1問 / 5問</p>
  <p class="se-quiz__question" data-se-question tabindex="-1"></p>
  <div class="se-quiz__choices" role="group" aria-label="攻撃の分類">
    <button type="button" class="se-quiz__button" data-se-choice="human">ソーシャルエンジニアリング</button>
    <button type="button" class="se-quiz__button" data-se-choice="technical">技術的な攻撃</button>
  </div>
  <p class="se-quiz__feedback" data-se-feedback role="status" aria-atomic="true"></p>
  <div class="se-quiz__actions">
    <button type="button" class="se-quiz__button se-quiz__next" data-se-next disabled>次の問題</button>
    <button type="button" class="se-quiz__button" data-se-reset>最初から</button>
  </div>
</div>

<div data-se-fallback markdown="1">

**事例1：** 保守担当者を名乗る人物が利用者に秘密情報を求めた。

<details markdown="1" data-se-case="human">
<summary>▶ 分類と理由を確認する（タップして開く）</summary>

ソーシャルエンジニアリング。相手の信頼を利用するなりすましです。

</details>

**事例2：** 認証情報の候補を機械的に総当たりした。

<details markdown="1" data-se-case="technical">
<summary>▶ 分類と理由を確認する（タップして開く）</summary>

技術的な攻撃。ブルートフォース攻撃です。人から情報を聞き出す手口とは異なります。

</details>

**事例3：** 廃棄された書類から機密情報を取得した。

<details markdown="1" data-se-case="human">
<summary>▶ 分類と理由を確認する（タップして開く）</summary>

ソーシャルエンジニアリング。情報管理の隙を利用するトラッシングです。

</details>

**事例4：** プログラムのメモリ管理の欠陥を利用して不正な処理を行った。

<details markdown="1" data-se-case="technical">
<summary>▶ 分類と理由を確認する（タップして開く）</summary>

技術的な攻撃。バッファオーバーフローなどの脆弱性を悪用する事例です。

</details>

**事例5：** 周囲の人物が端末の入力操作を盗み見た。

<details markdown="1" data-se-case="human">
<summary>▶ 分類と理由を確認する（タップして開く）</summary>

ソーシャルエンジニアリング。ショルダーハッキングに該当します。

</details>

</div>

## 科目Bでどう使う？

情報セキュリティの対策を選ぶ問題では、情報が漏れる経路と対策の目的を対応させます。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="se-table-4-term">情報漏えいの経路</th><th role="columnheader" scope="col" id="se-table-4-desc">適切な対策の例</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="se-table-4-r0" headers="se-table-4-term">関係者を装った連絡</th><td role="cell" headers="se-table-4-r0 se-table-4-desc"><span class="study-comparison__label" aria-hidden="true">適切な対策の例</span>既知の正規連絡先で本人確認し、パスワードを伝えない</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="se-table-4-r1" headers="se-table-4-term">画面の盗み見</th><td role="cell" headers="se-table-4-r1 se-table-4-desc"><span class="study-comparison__label" aria-hidden="true">適切な対策の例</span>画面の配置やのぞき見防止、離席時の画面ロック</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="se-table-4-r2" headers="se-table-4-term">廃棄書類</th><td role="cell" headers="se-table-4-r2 se-table-4-desc"><span class="study-comparison__label" aria-hidden="true">適切な対策の例</span>機密書類の適切な廃棄処理</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="se-table-4-r3" headers="se-table-4-term">机上の放置資料</th><td role="cell" headers="se-table-4-r3 se-table-4-desc"><span class="study-comparison__label" aria-hidden="true">適切な対策の例</span>クリアデスク</td></tr>
  </tbody>
</table>

例えば、電話でパスワードを求められるリスクに対し、通信の暗号化だけでは相手のなりすましを防げません。本人確認の手順と秘密情報を伝えない運用が必要です。[物理的セキュリティ対策](/fe/physical-security-measures-comparison/)も合わせて確認しましょう。

## よくある誤解・混同

**フィッシングとソーシャルエンジニアリングは別々の攻撃とは限りません。** [フィッシング](/fe/phishing/)は偽の連絡やサイトなどで利用者を誘導する具体的な手口で、人をだますという点でソーシャルエンジニアリングの一種と考えられます。

また、なりすましという言葉だけで判断するのは危険です。人が管理者を装う事例と、IPパケットの送信元を偽装する事例では、悪用している仕組みが異なります。

## まとめ（試験直前用）

- ソーシャルエンジニアリングは、人の心理・信頼・不注意や情報管理の隙を利用する。
- なりすまし、ショルダーハッキング、トラッシングが代表例。
- 総当たり攻撃やソフトウェアの脆弱性の悪用とは、利用する弱点で区別する。
- 実際の攻撃では複数の手口が組み合わされることもある。

{% include fe_article_footer.html %}
