---
layout: page
title: "C&Cサーバとは？ボット・ボットネットとの役割の違い【基本情報技術者試験】"
description: "C&Cサーバを「感染端末へ命令を送り、応答や情報を受け取る指令・制御基盤」として整理し、ボット、ボットネット、DDoS、CDNや認証サーバとの違いをFE試験向けに解説します。"
permalink: /fe/command-and-control/
tags: [fe, fe-technology, security, network]
fe_section: テクノロジ系
fe_subsection: セキュリティ
fe_order: 130
date: 2026-10-06
last_modified_at: 2026-12-10
---

## まず結論

**C&Cサーバ（Command and Controlサーバ）**とは、マルウェアに感染した端末へ命令を送り、応答や窃取した情報を受け取るための**指令・制御基盤**です。

FE科目Aでは、次の役割で切り分けます。

| 用語 | 役割 |
|---|---|
| ボット | 命令を受けて動く感染端末 |
| ボットネット | 多数のボットをまとめたネットワーク |
| **C&Cサーバ** | **ボットへ命令を送る指令役** |
| DDoS | 多数の端末などから大量通信を送り付ける攻撃 |

問題文に**「感染端末へ命令」「遠隔操作」「応答を受け取る」**とあれば、C&Cサーバを疑います。

## 直感的な説明

ボットネットを「指令を受けて動く集団」と考えると分かりやすいです。

<div class="cc-flow" aria-label="C&Cサーバとボットネットの関係">
  <div class="cc-box"><strong>攻撃者</strong><span>指示する人</span></div>
  <div class="cc-arrow">→</div>
  <div class="cc-box cc-main"><strong>C&Cサーバ</strong><span>命令を中継・制御</span></div>
  <div class="cc-arrow">→</div>
  <div class="cc-box"><strong>ボット</strong><span>感染端末群</span></div>
  <div class="cc-arrow">→</div>
  <div class="cc-box"><strong>攻撃など</strong><span>DDoS・情報窃取など</span></div>
</div>

<style>
.cc-flow{display:flex;align-items:stretch;gap:.45rem;margin:1.2rem 0;flex-wrap:wrap}
.cc-box{flex:1 1 120px;border:1px solid #d8dee4;border-radius:10px;padding:.8rem;text-align:center;background:#f6f8fa}
.cc-box strong,.cc-box span{display:block}
.cc-box span{margin-top:.35rem;font-size:.9em}
.cc-main{border-width:2px}
.cc-arrow{display:flex;align-items:center;font-weight:700}
@media(max-width:600px){.cc-flow{flex-direction:column}.cc-arrow{justify-content:center;transform:rotate(90deg)}}
</style>

C&Cサーバ自身がDDoSの大量通信をすべて送る、と考えるのではありません。

- C&Cサーバ：命令する側
- ボット：命令を実行する側

この役割分担が重要です。

## 定義・仕組み

C&Cは **Command and Control（指令・制御）** の略です。C2と表記されることもあります。

典型的な流れは次のとおりです。

1. 端末がマルウェアに感染する
2. 感染端末がボットとして外部と通信する
3. C&Cサーバなどから命令を受け取る
4. ボットが命令を実行する
5. 実行結果や窃取情報を外部へ返す

多数のボットをまとめて制御できる状態が**ボットネット**です。

攻撃者側から感染端末へ一方的に接続する形だけではなく、**感染端末側から外部のC&C基盤へ接続し、命令を取得する方式**もあります。

そのため、セキュリティ監視では外部から内部への通信だけでなく、内部端末から外部への不審な通信も手掛かりになります。

## 科目Aでどう出る？

科目Aでは、似て見える役割からC&Cサーバを選ばせる問題に注意します。

| 問題文の表現 | 優先して考えるもの |
|---|---|
| 感染端末へ命令を送り遠隔操作する | **C&Cサーバ** |
| 多数の感染端末をまとめて利用する | ボットネット |
| 多数の端末から一斉に大量通信を送る | DDoS |
| Webコンテンツをキャッシュして配信負荷を減らす | CDN |
| 利用者が本人か確認する | 認証サーバ |

特に、C&CとCDNはどちらも「サーバ」が出てきますが、目的が全く違います。

- 命令・制御 → C&C
- コンテンツ配信・負荷軽減 → CDN
- 本人確認 → 認証

**サーバ名ではなく「何をしているか」を読む**のが判断ポイントです。

### 通信の許可と安全性は別の判断 {#cc-traffic-security}

Web閲覧などに必要な通信は、組織のファイアウォールのルールで許可される場合があります。ただし、ポート番号だけでは通信の目的や安全性は保証できません。感染端末からの外向き通信についても監視が必要です。

<figure class="cc-security-figure" aria-label="通信の許可と安全性の判断の違い">
  <div class="cc-security-step"><strong>通信要求</strong><span>社内端末から外部へ</span></div>
  <div class="cc-security-arrow" aria-hidden="true">↓</div>
  <div class="cc-security-step"><strong>ファイアウォール</strong><span>設定されたルールで許可・拒否</span></div>
  <div class="cc-security-arrow" aria-hidden="true">↓</div>
  <div class="cc-security-step"><strong>許可された通信も監視</strong><span>IDSやログで不審な兆候を確認</span></div>
  <figcaption>通信の許可は、安全性の保証ではない。</figcaption>
</figure>

<style>
.cc-security-figure{display:grid;gap:.4rem;max-width:32rem;margin:1rem auto 1.5rem;text-align:center}
.cc-security-step{padding:.8rem;border:1px solid #8eaaba;border-radius:8px;background:#eef5f8;color:#173a52;overflow-wrap:anywhere}
.cc-security-step strong,.cc-security-step span{display:block}
.cc-security-step span{margin-top:.25rem}
.cc-security-arrow{font-weight:700}
.cc-security-figure figcaption{margin-top:.4rem}
</style>

FE科目Aでは、通信の許可・拒否を行うファイアウォールと、不審な通信を検知・通知するIDSを区別します。基本的なポート番号の対応は[代表的なポート番号](/fe/tcp-udp-port-number/#common-service-ports)、監視と通信制御の違いは[IDSとファイアウォール](/fe/ids-ips-firewall/#ids-firewall-difference)を参照してください。

### 触って覚える：通信制御と安全性 {#cc-security-quiz}

選択肢を選ぶと正誤と理由が表示されます。JavaScriptが利用できない場合は、各問題の解説を開いて確認できます。

<div id="cc-quiz-ui" hidden>
  <p id="cc-quiz-progress"></p>
  <p id="cc-quiz-question" tabindex="-1"></p>
  <div class="cc-quiz-buttons" role="group" aria-label="解答の選択肢"></div>
  <p id="cc-quiz-feedback" role="status" aria-atomic="true"></p>
  <div class="cc-quiz-buttons"><button type="button" id="cc-quiz-next" disabled>次の問題</button><button type="button" id="cc-quiz-reset">最初から</button></div>
</div>

<div id="cc-quiz-fallback" markdown="1">

**問題1：** ファイアウォールで許可された通信について、適切な説明はどちらでしょうか。

- ア：許可された通信は必ず安全である。
- イ：許可された通信でも不審な兆候がないか監視する必要がある。

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

アは誤りです。通信ルールに合うことは、安全性の保証ではありません。イは適切です。外向き通信についても監視が必要です。

</details>

**問題2：** ネットワークの不審な通信を検知して管理者に通知する仕組みはどちらでしょうか。

- ア：IDS
- イ：ポート番号

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ア**

IDSは不審な通信などを検知し、通知する仕組みです。ポート番号は通信先のサービスなどを識別するための番号であり、検知機能ではありません。

</details>

</div>

<style>
#cc-quiz-ui[hidden],#cc-quiz-fallback[hidden]{display:none!important}
#cc-quiz-ui{margin:1rem 0 1.5rem;padding:1rem;border:1px solid #8eaaba;border-radius:10px}
#cc-quiz-question,#cc-quiz-progress{font-weight:700}
.cc-quiz-buttons{display:grid;gap:.6rem;margin:.7rem 0}
.cc-quiz-buttons button{min-height:44px;width:100%;white-space:normal;overflow-wrap:anywhere;font:inherit;padding:.65rem;border:1px solid #42738e;border-radius:8px;background:#fff;color:#173a52}
.cc-quiz-buttons button:focus-visible{outline:3px solid #0b6fae;outline-offset:2px}
.cc-quiz-buttons button[data-result="correct"]{background:#e5f4eb;color:#155334;border-color:#24734c}
.cc-quiz-buttons button[data-result="incorrect"]{background:#fae9e9;color:#842222;border-color:#ad3434}
.cc-quiz-buttons button:disabled:not([data-result]){background:#eef2f5;color:#52616b}
#cc-quiz-feedback:empty{display:none}
#cc-quiz-feedback{overflow-wrap:anywhere}
</style>

<script defer src="{{ '/assets/js/fe-cc-security-quiz.js' | relative_url }}"></script>

## 科目Bでどう使う？

科目Bの情報セキュリティでは、不審な通信や感染端末への対応を考える材料になります。

例えば、社内PCが一定間隔で未知の外部サーバへ接続し、その後に不審な処理を実行している場合です。

    社内PC
      ↓ 不審な外向き通信
    外部サーバ
      ↓ 命令
    社内PCが不審な処理

このような状況では、外部からの侵入通信だけを見るのではなく、**感染端末から外部へのC&C通信の可能性**も考えます。

対応では、通信を遮断するだけで終わらず、感染端末の隔離、ログ確認、影響範囲の調査などにつなげます。

## どんな場面で使う？

C&Cの仕組みは、ボットネットを利用したDDoS、スパム送信、情報窃取、追加マルウェアの取得など、感染端末を遠隔制御する場面で使われます。

FEでは攻撃手法を細かく暗記するより、次の関係を押さえる方が有効です。

    攻撃者
    ↓
    C&C：指令・制御
    ↓
    ボット：感染端末
    ↓
    ボットネット：多数のボット
    ↓
    攻撃を実行

## よくある誤解・混同

### C&Cサーバ＝ボットネット？

違います。

- C&Cサーバ：**命令する側**
- ボットネット：**命令を受けて動く感染端末群**

### C&Cサーバ＝攻撃対象サーバ？

違います。DDoSなどで被害を受けるサーバは攻撃対象です。C&Cサーバは、感染端末を指令・制御するための基盤です。

### C&Cサーバ＝認証サーバ？

違います。認証サーバは正規利用者の本人確認などを行います。C&Cサーバは感染端末を不正に制御する側です。

### 外部から社内への通信だけ見ればよい？

不十分です。感染端末側からC&C基盤へ接続する場合、**社内から外部への不審な通信**に兆候が現れます。

### ボット・ボットネット・DDoSは全部同じ？

違います。

- ボット → 1台の感染端末
- ボットネット → 感染端末の集まり
- C&C → 指令・制御
- DDoS → 実行される攻撃の一つ

「端末」「集まり」「指令役」「攻撃」を分けると迷いにくくなります。

## まとめ（試験直前用）

- C&C = **Command and Control（指令・制御）**
- C&Cサーバ = **感染端末へ命令を送る指令役**
- ボット = 命令を受けて動く感染端末
- ボットネット = 多数のボットの集まり
- DDoS = ボットネットなどが実行する攻撃の一つ
- 「命令・遠隔操作・応答」が出たらC&Cを疑う
- 感染端末から外部への不審な通信にも注意する
- ファイアウォールによる通信の許可は、安全性の保証ではない

{% include fe_article_footer.html %}
