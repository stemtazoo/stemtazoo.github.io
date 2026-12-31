---
layout: page
title: "DNSとは？名前解決の仕組みとセキュリティのポイント【SG試験】"
description: DNSは、ドメイン名とIPアドレスを対応づける名前解決の仕組みです。権威DNSサーバ、キャッシュDNSサーバ、DNSキャッシュポイズニング、DNSSECとの関係を押さえ、SG試験で通信障害や攻撃対策を見分ける基準を整理します。SG試験の出題文で迷いやすい判断ポイントも確認します。
permalink: /sg/dns/
tags: [sg, sg-technology, network, unauthorized_access]
next: /sg/domain-hijacking/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/DNS%E3%82%A2%E3%82%A4%E3%82%AD%E3%83%A3%E3%83%83%E3%83%81.png
  width: 1200
  height: 630
  alt: "DNSはドメイン名をIPアドレスに変換する名前解決の仕組みであり、インターネットの住所録であることを示す図"
last_modified_at: 2026-12-31
---

## まず結論
- DNSとは、**ドメイン名（例：google.com）をIPアドレスに変換する仕組み**であり、SG試験では「通信の流れ」と「なりすまし攻撃との関係」を判断させる問題として出題される。

---

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/DNS%E3%82%A2%E3%82%A4%E3%82%AD%E3%83%A3%E3%83%83%E3%83%81.png" alt="DNSはドメイン名をIPアドレスに変換する名前解決の仕組みであり、インターネットの住所録であることを示す図" width="1200" height="630" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## このページで切り分けること（先にここだけ）

このページは、**DNSの基本役割（名前解決）**を中心に整理します。

- DNS：接続先IPアドレスを調べる
- HTTPS/TLS：通信内容を暗号化して保護する
- DNSSEC：DNS応答が改ざんされていないかを検証する

> 迷ったら、**「接続先を決める話か、通信内容を守る話か」**を見ます。

## SG試験で選択肢を切る判断軸（DNS編）

- 「ドメイン名をIPアドレスへ変換する」が出る  
  → DNSの話

- 「通信本文を暗号化する」と書かれている  
  → 誤り。これはHTTPS/TLSの役割

- 「偽の接続先に誘導される」が出る  
  → DNS周辺（キャッシュポイズニング等）を疑う

## 関連記事との役割分担（混同防止）

- DNSSECとの違いを確認したい → [DNSSECとは？DNS応答の正当性と完全性を確認する仕組み【SG試験】](/sg/dnssec/)
- DNSキャッシュポイズニングの攻撃像を確認したい → [DNSキャッシュポイズニングとは？偽サイトへ誘導する攻撃【SG試験】](/sg/dns-cache-poisoning/)
- 権威DNSとキャッシュDNSの役割差を確認したい → [権威DNSサーバとキャッシュDNSサーバの違い【SG試験】](/sg/authoritative-dns-vs-cache-dns/)

---

## 直感的な説明
DNSは「インターネットの住所録」です。

例えば、
- 「google.com」を入力すると  
👉 DNSが「IPアドレス（例：111.202.22.22）」を教えてくれる

👉 その情報をもとにWebサーバにアクセスします。

---

## 定義・仕組み
DNS（Domain Name System）は、

👉 人が覚えやすい名前（ドメイン名）  
👉 コンピュータが使う住所（IPアドレス）

を対応付ける仕組みです。

---

### 基本的な流れ
1. ユーザがURLを入力  
2. DNSサーバに問い合わせ  
3. IPアドレスを取得  
4. Webサーバに接続  
5. ページが表示される

👉 「DNS → Web通信」の順番が重要

---

## どんな場面で使う？
### 使う場面
- Webサイト閲覧（HTTP/HTTPS）
- メール送受信
- 社内システムへのアクセス

👉 ほぼすべてのネットワーク通信で使われる

---

### SG試験での考え方
- DNSは「通信の前段階」
- DNSが正しくないと  
👉 **間違ったサーバに接続してしまう**

---

## よくある誤解・混同
### ❌ 誤解①：DNSが通信している
👉 ⭕ 違う  
- DNSは「住所を調べるだけ」  
- 実際の通信はHTTP/HTTPS

---

### ❌ 誤解②：DNS＝セキュリティ機能
👉 ⭕ 基本は違う  
- ただの名前解決の仕組み

---

### ❌ 誤解③：安全な仕組み
👉 ⭕ ここが重要  
- DNSは改ざんされると危険

---

### SG試験のひっかけポイント
- DNSの問題で「通信内容」について問う選択肢  
→ ❌ DNSは通信内容には関与しない

👉 正しくは  
- 「どこに接続するか」を決める仕組み

---

## セキュリティ上の重要ポイント
- **DNSキャッシュポイズニング**  
  → 偽のIPアドレスを返して、偽サイトへ誘導

👉 フィッシングや中間者攻撃の入口になる

---

## 確認問題（SG試験対策）

次のうち、DNSの役割として最も適切なものはどれか。

- ア. Webページの本文を暗号化し、盗聴や改ざんを防ぐ。
- イ. ドメイン名に対応するIPアドレスを調べ、接続先を決めるために使う。
- ウ. 利用者の本人確認を行い、正しいパスワードかどうかを判定する。
- エ. 攻撃者の通信を本番環境へ誘導し、操作内容を記録する。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

### 解説
- ア：HTTPSやTLSによる通信保護の説明です。DNSは通信内容を暗号化しません。
- イ：正解です。DNSは名前をIPアドレスに変換する仕組みです。
- ウ：認証の説明です。DNSは本人確認を行う仕組みではありません。
- エ：ハニーポットの説明に近く、DNSの役割ではありません。

👉 判断ポイント  
DNSは「通信内容を守る」ものではなく、「どこに接続するかを調べる」仕組みです。

</details>

## まとめ（試験直前用）

- DNS＝「名前→IPアドレス」の変換
- 通信の前に必ず使われる仕組み
- DNSが改ざんされると  
  👉 偽サイトに誘導される
- 試験では  
  👉 「名前解決か通信か」を切り分ける

## 公式情報・参考リンク

- [RFC 1034 - Domain Names - Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034.html)
  - DNSの概念、名前空間、ネームサーバなどの基本を定義するInternet Standardです。
- [RFC 1035 - Domain Names - Implementation and Specification](https://www.rfc-editor.org/rfc/rfc1035.html)
  - DNSメッセージや問い合わせなど、実装上の基本仕様を定義するInternet Standardです。

{% include sg_article_footer.html %}
