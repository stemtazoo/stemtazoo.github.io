---
layout: page
title: アクティビティ図とは？処理の流れ・分岐を表すUML図【基本情報技術者試験】
description: UMLのアクティビティ図について、処理の実行順序や条件分岐、ワークフローを表す図という役割を整理し、シーケンス図・ユースケース図・状態遷移図との違いをFE科目Aで切り分ける視点から解説します。
permalink: /fe/uml-activity-diagram/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/uml-activity-diagram.png
  width: 1734
  height: 907
  alt: "注文を受け、在庫があれば出荷する、なければ入荷を待つ。どちらか一方の処理後に合流して終了するアクティビティ図。"
tags: [fe, fe-technology, software-engineering, uml]
fe_section: テクノロジ系
fe_subsection: ソフトウェア
fe_order: 70
date: 2026-10-05
last_modified_at: 2026-12-07
---

<style>
.activity-flow {
  display: none;
  margin: 1.2rem 0;
  padding: .5rem;
  border: 1px solid #d8dee4;
  border-radius: 10px;
  background: #fff;
}
.activity-flow svg {
  display: block;
  width: 100%;
  max-width: 420px;
  height: auto;
  margin: 0 auto;
}
.uml-judge {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: .7rem;
  margin: 1rem 0;
}
.uml-card {
  padding: .8rem;
  border: 1px solid #d8dee4;
  border-radius: 8px;
}
@media (max-width: 640px) {
  .activity-eyecatch { display: none; }
  .activity-flow { display: block; }
}
@media (max-width: 600px) {
  .uml-judge {
    grid-template-columns: 1fr;
  }
}
</style>

## まず結論

**アクティビティ図（activity diagram）**は、処理や業務の**実行順序・条件分岐・並行処理などの流れ**を表すUML図です。

FEの科目Aでは、問題文に次のような表現があれば有力候補になります。

> **「処理の流れ」「実行順序」「条件による分岐」「ワークフロー」→ アクティビティ図**

図の名前だけを暗記するより、**何を表したい図なのか**で判断するのがポイントです。

## 直感的な説明

アクティビティ図は、処理の流れを追う図です。

例えば、注文を受けて在庫を確認する業務を考えてみます。

<figure class="activity-eyecatch" style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/uml-activity-diagram.png" width="1734" height="907" alt="注文を受け、在庫があれば出荷する、なければ入荷を待つ。どちらか一方の処理後に合流して終了するアクティビティ図。" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

<div class="activity-flow">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 352" width="300" height="352" role="img" aria-labelledby="activity-order-title activity-order-desc">
    <title id="activity-order-title">注文処理のアクティビティ図</title>
    <desc id="activity-order-desc">開始から注文を受け、在庫の有無で分岐する。在庫ありなら出荷する、なしなら入荷を待つ。どちらか一方の処理後に合流し、この例の処理範囲を終了する。</desc>
    <defs>
      <marker id="activity-order-arrow" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto" viewBox="0 0 7 6">
        <path d="M0 0 L6 3 L0 6" fill="none" stroke="#24292f" stroke-width="1.2"/>
      </marker>
    </defs>
    <g fill="none" stroke="#24292f" stroke-width="1.5" marker-end="url(#activity-order-arrow)">
      <path d="M150 32 V54"/>
      <path d="M150 94 V116"/>
      <path d="M103 148 H75 V202"/>
      <path d="M197 148 H225 V202"/>
      <path d="M75 244 V280 H130"/>
      <path d="M225 244 V280 H170"/>
      <path d="M150 296 V320"/>
    </g>
    <circle cx="150" cy="22" r="10" fill="#24292f"/>
    <rect x="82" y="54" width="136" height="40" rx="9" fill="#f6f8fa" stroke="#8c959f"/>
    <path d="M150 116 L197 148 L150 180 L103 148 Z" fill="#fff3d7" stroke="#8c733e" stroke-width="1.5"/>
    <rect x="8" y="202" width="134" height="42" rx="9" fill="#e6f3eb" stroke="#63836e"/>
    <rect x="158" y="202" width="134" height="42" rx="9" fill="#f6f8fa" stroke="#8c959f"/>
    <path d="M150 264 L170 280 L150 296 L130 280 Z" fill="#fff" stroke="#24292f" stroke-width="1.5"/>
    <circle cx="150" cy="333" r="11" fill="#fff" stroke="#24292f" stroke-width="1.8"/>
    <circle cx="150" cy="333" r="7" fill="#24292f"/>
    <g fill="#24292f" font-size="15" text-anchor="middle">
      <text x="150" y="79">注文を受ける</text>
      <text x="150" y="153">在庫？</text>
      <text x="47" y="174" font-size="14">[あり]</text>
      <text x="253" y="174" font-size="14">[なし]</text>
      <text x="75" y="228">出荷する</text>
      <text x="225" y="228">入荷を待つ</text>
    </g>
  </svg>
</div>

在庫の有無でどちらか一方の処理に進み、合流して終了します。この例では入荷待ちまでを処理範囲とし、入荷後の出荷は省略しています。

見るべきなのは、

~~~text
何をする？
↓
次に何をする？
↓
条件によってどちらへ進む？
~~~

という**動き**です。

フローチャートに似ていますが、アクティビティ図はUMLで処理や業務の流れをモデル化するときに使います。

## 定義・仕組み

アクティビティ図はUML（Unified Modeling Language）の図の一つで、アクティビティの流れを表します。

代表的な要素として、

- 開始
- アクション（処理）
- 制御フロー
- 判断・分岐
- 合流
- フォーク・ジョイン
- 終了

などがあります。

例えば、

~~~text
開始
 ↓
申請を受け付ける
 ↓
内容を確認する
 ↓
承認できる？
 ├─ Yes → 承認する
 └─ No  → 差し戻す
 ↓
終了
~~~

のように、処理の順序と条件による進み方を表せます。

### 条件分岐と並行処理の違い

条件分岐では、条件に応じて一つの経路を選びます。一方、並行処理では複数の経路を進めることができます。

例えば、注文受付後に在庫確認と決済確認を並行して行い、両方の確認が終わってから出荷可否を判定する業務を考えます。

<figure style="margin:1rem 0;">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 285" width="300" height="285" role="img" aria-labelledby="activity-parallel-title activity-parallel-desc" style="display:block;width:100%;max-width:420px;height:auto;margin:0 auto;background:#fff;border:1px solid #d8dee4;border-radius:10px;">
    <title id="activity-parallel-title">フォークとジョインによる並行処理</title>
    <desc id="activity-parallel-desc">注文受付後、フォークで在庫確認と決済確認に分かれる。ジョインで両方の完了を待ってから出荷可否を判定し終了する。</desc>
    <defs>
      <marker id="activity-parallel-arrow" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto" viewBox="0 0 7 6">
        <path d="M0 0 L6 3 L0 6" fill="none" stroke="#24292f" stroke-width="1.2"/>
      </marker>
    </defs>
    <g fill="none" stroke="#24292f" stroke-width="1.5" marker-end="url(#activity-parallel-arrow)">
      <path d="M150 24 V35"/>
      <path d="M150 67 V88"/>
      <path d="M75 94 V123"/>
      <path d="M225 94 V123"/>
      <path d="M75 159 V190"/>
      <path d="M225 159 V190"/>
      <path d="M150 196 V218"/>
      <path d="M150 250 V263"/>
    </g>
    <circle cx="150" cy="16" r="8" fill="#24292f"/>
    <g fill="#f6f8fa" stroke="#8c959f">
      <rect x="80" y="35" width="140" height="32" rx="9"/>
      <rect x="8" y="123" width="134" height="36" rx="9"/>
      <rect x="158" y="123" width="134" height="36" rx="9"/>
      <rect x="80" y="218" width="140" height="32" rx="9"/>
    </g>
    <g fill="#24292f">
      <rect x="50" y="88" width="200" height="6"/>
      <rect x="50" y="190" width="200" height="6"/>
    </g>
    <circle cx="150" cy="274" r="9" fill="#fff" stroke="#24292f" stroke-width="1.5"/>
    <circle cx="150" cy="274" r="5" fill="#24292f"/>
    <g fill="#24292f" font-size="14" text-anchor="middle">
      <text x="150" y="56">注文受付</text>
      <text x="160" y="83" font-size="12" text-anchor="start">フォーク</text>
      <text x="75" y="145">在庫確認</text>
      <text x="225" y="145">決済確認</text>
      <text x="160" y="185" font-size="12" text-anchor="start">ジョイン</text>
      <text x="150" y="239">出荷可否を判定</text>
    </g>
  </svg>
  <figcaption>並行する二つの確認処理を、ジョインで同期する例</figcaption>
</figure>

- **フォーク（fork）**：一つの流れを複数の並行する流れに分ける。
- **ジョイン（join）**：通常はすべての入力経路の完了を待って、次の処理に進む。

在庫確認が先に終わっても、決済確認が終わるまでは出荷可否の判定に進みません。並行処理は、必ずしも物理的に同時に実行されるという意味ではありません。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="activity-symbol-c0" scope="col" role="columnheader">記号・要素</th><th id="activity-symbol-c1" scope="col" role="columnheader">役割</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="activity-symbol-r0" headers="activity-symbol-c0" scope="row" role="rowheader">ひし形（デシジョン）</th>
      <td headers="activity-symbol-r0 activity-symbol-c1" role="cell"><span class="study-comparison__label" aria-hidden="true">役割</span>条件で経路を選ぶ</td>
    </tr>
    <tr role="row">
      <th id="activity-symbol-r1" headers="activity-symbol-c0" scope="row" role="rowheader">ひし形（マージ）</th>
      <td headers="activity-symbol-r1 activity-symbol-c1" role="cell"><span class="study-comparison__label" aria-hidden="true">役割</span>選択された経路を合流させる</td>
    </tr>
    <tr role="row">
      <th id="activity-symbol-r2" headers="activity-symbol-c0" scope="row" role="rowheader">太い棒（フォーク）</th>
      <td headers="activity-symbol-r2 activity-symbol-c1" role="cell"><span class="study-comparison__label" aria-hidden="true">役割</span>並行する経路に分ける</td>
    </tr>
    <tr role="row">
      <th id="activity-symbol-r3" headers="activity-symbol-c0" scope="row" role="rowheader">太い棒（ジョイン）</th>
      <td headers="activity-symbol-r3 activity-symbol-c1" role="cell"><span class="study-comparison__label" aria-hidden="true">役割</span>並行する経路を同期する</td>
    </tr>
  </tbody>
</table>

**マージは選択された経路を合流させるだけで、ジョインのようにすべての経路の完了を待つわけではありません。**

### ビジネスでもプログラムでも使える

アクティビティ図は、プログラム内部の処理だけを表す図ではありません。

~~~text
業務プロセス
  → 申請 → 審査 → 承認

プログラム処理
  → 入力 → 判定 → 出力
~~~

どちらも「処理の流れ」という共通点があります。

そのため、**ビジネスモデリングでワークフローを表したい**という場面でも候補になります。

## 科目Aでどう出る？

科目Aでは、複数のUML図から目的に合うものを選ばせる問題に注意します。

まず、図の見た目より**何を表すか**を読み取ります。

<div class="uml-judge">
  <div class="uml-card"><strong>処理・業務の流れ</strong><br>実行順序・条件分岐・ワークフロー<br>→ アクティビティ図</div>
  <div class="uml-card"><strong>ある時点の具体的なオブジェクト</strong><br>インスタンス間の関係<br>→ オブジェクト図</div>
  <div class="uml-card"><strong>クラス・属性・クラス間の関係</strong><br>→ クラス図</div>
  <div class="uml-card"><strong>ソフトウェア部品・依存関係</strong><br>→ コンポーネント図</div>
</div>

試験中は、

> **「何という図か？」ではなく「何を表したいのか？」**

と考えると選択肢を切りやすくなります。

### 振る舞い図の4種類を切り分ける

同じログイン処理でも、何を知りたいかによって使う図が変わります。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="activity-behavior-c0" scope="col" role="columnheader">図</th><th id="activity-behavior-c1" scope="col" role="columnheader">注目するもの</th><th id="activity-behavior-c2" scope="col" role="columnheader">判断の言葉</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="activity-behavior-r0" headers="activity-behavior-c0" scope="row" role="rowheader">アクティビティ図</th>
      <td headers="activity-behavior-r0 activity-behavior-c1" role="cell"><span class="study-comparison__label" aria-hidden="true">注目するもの</span>入力→認証→画面表示などの処理の流れ</td>
      <td headers="activity-behavior-r0 activity-behavior-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">判断の言葉</span>制御フロー・作業順序・分岐</td>
    </tr>
    <tr role="row">
      <th id="activity-behavior-r1" headers="activity-behavior-c0" scope="row" role="rowheader">シーケンス図</th>
      <td headers="activity-behavior-r1 activity-behavior-c1" role="cell"><span class="study-comparison__label" aria-hidden="true">注目するもの</span>利用者・画面・認証サーバ間のメッセージ</td>
      <td headers="activity-behavior-r1 activity-behavior-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">判断の言葉</span>オブジェクト間・時系列</td>
    </tr>
    <tr role="row">
      <th id="activity-behavior-r2" headers="activity-behavior-c0" scope="row" role="rowheader">ユースケース図</th>
      <td headers="activity-behavior-r2 activity-behavior-c1" role="cell"><span class="study-comparison__label" aria-hidden="true">注目するもの</span>利用者がログイン機能を使う関係</td>
      <td headers="activity-behavior-r2 activity-behavior-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">判断の言葉</span>アクタ・機能</td>
    </tr>
    <tr role="row">
      <th id="activity-behavior-r3" headers="activity-behavior-c0" scope="row" role="rowheader">状態遷移図</th>
      <td headers="activity-behavior-r3 activity-behavior-c1" role="cell"><span class="study-comparison__label" aria-hidden="true">注目するもの</span>未ログイン→ログイン中などの状態変化</td>
      <td headers="activity-behavior-r3 activity-behavior-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">判断の言葉</span>状態・イベント</td>
    </tr>
  </tbody>
</table>

特に混同しやすいのはアクティビティ図と状態遷移図です。どちらも矢印でつながりますが、**処理から処理へ進む**のか、**状態から状態へ変わる**のかを見ます。

~~~text
注文を受ける → 在庫を確認する → 発送する
→ アクティビティ図（作業の流れ）

注文受付済み → 出荷済み → 配達完了
→ 状態遷移図（状態の変化）
~~~

関連：[UMLの図の全体像](/fe/uml/)・[状態遷移図](/fe/state-transition-diagram/)・[シーケンス図とコミュニケーション図](/fe/sequence-communication-diagram/)

## どんな場面で使う？

アクティビティ図は、処理や業務の流れを整理したい場面に向いています。

例えば、

- 注文から出荷までの業務フロー
- 申請から承認までのワークフロー
- ユーザー登録処理
- 条件によって処理が変わるプログラム
- 複数の処理が並行して進む流れ

などです。

「誰が何を持っているか」という静的な構造よりも、**時間とともに処理がどう進むか**を見たいときに使う、と考えると分かりやすいです。

## よくある誤解・混同

### 誤解1：クラス図も矢印があるので処理の流れを表す

クラス図の線や矢印は、基本的にクラス間の関係を表します。

~~~text
アクティビティ図
→ 処理がどう進むか

クラス図
→ システムがどんなクラスで構成されるか
~~~

**動きか、構造か**で切り分けます。

### 誤解2：オブジェクト図はオブジェクトの動きを表す

名前に「オブジェクト」とありますが、オブジェクト図は主に**ある時点での具体的なインスタンスとその関係**を表す静的な図です。

~~~text
処理の流れ
→ アクティビティ図

ある時点の具体例
→ オブジェクト図
~~~

### 誤解3：コンポーネント図は処理を部品ごとに並べる図

コンポーネント図の中心は、処理順序ではなく**ソフトウェアを構成する部品とその依存関係**です。

~~~text
順番・分岐
→ アクティビティ図

部品・依存関係
→ コンポーネント図
~~~

### 誤解4：アクティビティ図はプログラム専用

アクティビティ図は、プログラムの制御フローだけでなく**ビジネスプロセスや業務ワークフロー**のモデル化にも利用できます。

問題文に「ビジネスモデリング」と書かれていても、それだけで候補から外さないようにします。

## まとめ（試験直前用）

- アクティビティ図は、**処理・業務の流れを表すUML図**
- **実行順序・条件分岐・並行処理・ワークフロー**が重要なキーワード。マージは選択経路の合流、ジョインは並行経路の同期
- 試験では図の名前より、**「何を表したい？」で選ぶ**
- ビジネスプロセスにもプログラムの処理にも利用できる

振る舞い図は「何を表すか」で区別します。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="activity-review-c0" scope="col" role="columnheader">図</th><th id="activity-review-c1" scope="col" role="columnheader">判断基準</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="activity-review-r0" headers="activity-review-c0" scope="row" role="rowheader">アクティビティ図</th>
      <td headers="activity-review-r0 activity-review-c1" role="cell"><span class="study-comparison__label" aria-hidden="true">判断基準</span>処理の流れ</td>
    </tr>
    <tr role="row">
      <th id="activity-review-r1" headers="activity-review-c0" scope="row" role="rowheader">シーケンス図</th>
      <td headers="activity-review-r1 activity-review-c1" role="cell"><span class="study-comparison__label" aria-hidden="true">判断基準</span>相互作用の時系列</td>
    </tr>
    <tr role="row">
      <th id="activity-review-r2" headers="activity-review-c0" scope="row" role="rowheader">ユースケース図</th>
      <td headers="activity-review-r2 activity-review-c1" role="cell"><span class="study-comparison__label" aria-hidden="true">判断基準</span>利用者と機能</td>
    </tr>
    <tr role="row">
      <th id="activity-review-r3" headers="activity-review-c0" scope="row" role="rowheader">状態遷移図</th>
      <td headers="activity-review-r3 activity-review-c1" role="cell"><span class="study-comparison__label" aria-hidden="true">判断基準</span>状態の変化</td>
    </tr>
  </tbody>
</table>

公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

{% include fe_article_footer.html %}
