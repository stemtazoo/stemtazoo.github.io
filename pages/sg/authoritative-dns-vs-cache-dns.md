---
layout: page
title: 権威DNSサーバとキャッシュDNSサーバの違い【SG試験】
description: "権威DNSサーバとキャッシュDNSサーバは、DNSの名前解決で役割が異なるサーバです。正式なDNS情報を管理するサーバと、利用者の問い合わせを代理して結果を一時保存するサーバの違いを、SG試験・情報セキュリティマネジメント試験で問われる判断ポイントとして整理します。"
permalink: /sg/authoritative-dns-vs-cache-dns/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/authoritative-dns-vs-cache-dns.png
  width: 1200
  height: 630
  alt: "権威DNSサーバは正式なDNS情報を管理する公式の住所台帳、キャッシュDNSサーバは利用者の代わりに問い合わせて結果を一時保存する案内係。"
tags: [sg, sg-security-measures, network_security, dns]
prev: /sg/dns-cache-poisoning/
next: /sg/open-resolver/
last_modified_at: 2026-12-04
---

## まず結論

権威DNSサーバとキャッシュDNSサーバの違いは、**正式なDNS情報を持っているサーバか、利用者の問い合わせを代理して調べるサーバか**です。

<picture>
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/authoritative-dns-vs-cache-dns.png"
       width="1200" height="630"
       alt="権威DNSサーバは正式なDNS情報を管理する公式の住所台帳、キャッシュDNSサーバは利用者の代わりに問い合わせて結果を一時保存する案内係。"
       loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

SG試験では、次のように整理すると判断しやすくなります。

<table class="study-comparison study-comparison--pair" id="dns-server-pair" role="table" aria-label="権威DNSサーバとキャッシュDNSサーバの比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader">観点</th><th scope="col" role="columnheader" id="dns-server-pair-col-1">権威DNSサーバ</th><th scope="col" role="columnheader" id="dns-server-pair-col-2">キャッシュDNSサーバ</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-server-pair-row-1">役割</th>
      <td role="cell" headers="dns-server-pair-row-1 dns-server-pair-col-1"><span class="study-comparison__label" aria-hidden="true">権威DNSサーバ</span>ドメインの正式なDNS情報を管理する</td>
      <td role="cell" headers="dns-server-pair-row-1 dns-server-pair-col-2"><span class="study-comparison__label" aria-hidden="true">キャッシュDNSサーバ</span>利用者の代わりにDNSを問い合わせ、結果を一時保存する</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-server-pair-row-2">たとえるなら</th>
      <td role="cell" headers="dns-server-pair-row-2 dns-server-pair-col-1"><span class="study-comparison__label" aria-hidden="true">権威DNSサーバ</span>公式の住所台帳</td>
      <td role="cell" headers="dns-server-pair-row-2 dns-server-pair-col-2"><span class="study-comparison__label" aria-hidden="true">キャッシュDNSサーバ</span>住所を調べてくれる案内係</td>
    </tr>
  </tbody>
</table>

たとえば、`example.com` の正式なIPアドレス情報を管理しているのが権威DNSサーバです。

一方、利用者のPCやスマートフォンからの問い合わせを受け取り、必要に応じて他のDNSサーバへ問い合わせ、結果を一時的に保存するのがキャッシュDNSサーバです。

---

## 直感的な説明

DNSは、ドメイン名からIPアドレスを調べる仕組みです。

たとえば、利用者がブラウザでWebサイトを開くとき、コンピュータは次のような確認をします。

> このドメイン名は、どのIPアドレスに対応しているのか？

このとき、利用者が直接すべてのDNSサーバに問い合わせるわけではありません。

通常は、まずキャッシュDNSサーバに問い合わせます。

キャッシュDNSサーバは、利用者の代わりに必要な情報を探しに行きます。そして、すでに同じ問い合わせ結果を覚えていれば、その情報をすぐ返します。

一方、権威DNSサーバは、そのドメインについての正式な情報を持っているサーバです。

イメージとしては、次のようになります。

```text
利用者
  ↓ 問い合わせ
キャッシュDNSサーバ
  ↓ 必要に応じて問い合わせ
権威DNSサーバ
  ↓ 正式なDNS情報を返す
キャッシュDNSサーバ
  ↓ 結果を利用者へ返す
利用者
```

つまり、キャッシュDNSサーバは「調べる役」、権威DNSサーバは「正式な答えを持っている役」です。

---

## 定義・仕組み

### 権威DNSサーバとは

権威DNSサーバとは、特定のドメインについて、正式なDNS情報を管理しているDNSサーバです。

たとえば、ある企業が `example.co.jp` というドメインを持っている場合、そのドメインに関する情報を管理するDNSサーバが権威DNSサーバです。

権威DNSサーバには、次のような情報が登録されます。

<table class="study-comparison study-comparison--stack" id="dns-record-types" role="table" aria-label="DNSレコードの種類">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="dns-record-types-col-1">レコード</th><th scope="col" role="columnheader" id="dns-record-types-col-2">内容</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-record-types-row-1">Aレコード</th>
      <td role="cell" headers="dns-record-types-row-1 dns-record-types-col-2"><span class="study-comparison__label" aria-hidden="true">内容</span>ドメイン名に対応するIPv4アドレス</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-record-types-row-2">AAAAレコード</th>
      <td role="cell" headers="dns-record-types-row-2 dns-record-types-col-2"><span class="study-comparison__label" aria-hidden="true">内容</span>ドメイン名に対応するIPv6アドレス</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-record-types-row-3">MXレコード</th>
      <td role="cell" headers="dns-record-types-row-3 dns-record-types-col-2"><span class="study-comparison__label" aria-hidden="true">内容</span>メール配送先のメールサーバ</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-record-types-row-4">NSレコード</th>
      <td role="cell" headers="dns-record-types-row-4 dns-record-types-col-2"><span class="study-comparison__label" aria-hidden="true">内容</span>そのドメインを管理するDNSサーバ</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-record-types-row-5">TXTレコード</th>
      <td role="cell" headers="dns-record-types-row-5 dns-record-types-col-2"><span class="study-comparison__label" aria-hidden="true">内容</span>SPFなどの文字列情報</td>
    </tr>
  </tbody>
</table>

権威DNSサーバは、ドメインの「公式な情報源」と考えるとわかりやすいです。

### キャッシュDNSサーバとは

キャッシュDNSサーバとは、利用者からの名前解決の問い合わせを受け取り、必要に応じて他のDNSサーバへ問い合わせ、結果を一時的に保存するDNSサーバです。

キャッシュDNSサーバは、リゾルバ、フルリゾルバ、DNSキャッシュサーバと呼ばれることもあります。

キャッシュDNSサーバの主な役割は、次の2つです。

- 利用者の代わりにDNS問い合わせを行う
- 一度調べた結果を一時保存し、次回以降の問い合わせを速くする

この一時保存の仕組みを、キャッシュといいます。

### キャッシュの有効期限

DNSのキャッシュには、有効期限があります。この有効期限をTTL（Time To Live）といいます。

TTLが残っている間は、キャッシュDNSサーバは保存済みの結果を返すことができます。

TTLが切れると、キャッシュDNSサーバは改めて問い合わせを行います。

<table class="study-comparison study-comparison--stack" id="dns-cache-ttl" role="table" aria-label="キャッシュとTTL">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="dns-cache-ttl-col-1">用語</th><th scope="col" role="columnheader" id="dns-cache-ttl-col-2">内容</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-cache-ttl-row-1">キャッシュ</th>
      <td role="cell" headers="dns-cache-ttl-row-1 dns-cache-ttl-col-2"><span class="study-comparison__label" aria-hidden="true">内容</span>過去の問い合わせ結果を一時的に保存すること</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-cache-ttl-row-2">TTL</th>
      <td role="cell" headers="dns-cache-ttl-row-2 dns-cache-ttl-col-2"><span class="study-comparison__label" aria-hidden="true">内容</span>キャッシュを保持してよい時間</td>
    </tr>
  </tbody>
</table>

キャッシュによって名前解決は速くなりますが、古い情報が一時的に残ることもあります。

---

## どんな場面で使う？

### Webサイトにアクセスするとき

利用者がWebサイトにアクセスするとき、まずドメイン名からIPアドレスを調べます。

このとき、利用者の端末は通常、契約しているISPや社内ネットワークで指定されたキャッシュDNSサーバに問い合わせます。

キャッシュDNSサーバは、必要に応じて権威DNSサーバなどへ問い合わせ、最終的な結果を利用者へ返します。

### 企業が自社ドメインを運用するとき

企業が自社のWebサイトやメールを運用する場合、自社ドメインに関するDNS情報を正しく管理する必要があります。

このDNS情報を管理するのが権威DNSサーバです。

たとえば、WebサイトのIPアドレスを変更した場合は、権威DNSサーバ上のAレコードなどを更新します。

### 社内ネットワークで名前解決を管理するとき

社内ネットワークでは、社内向けの名前解決を行うためにDNSサーバを運用することがあります。

この場合も、正式な情報を持つサーバと、利用者からの問い合わせを受けるサーバの役割を分けて考えることが重要です。

---

## よくある誤解・混同

### 誤解1：DNSサーバは全部同じ役割である

これは誤りです。

DNSサーバには、正式な情報を持つ権威DNSサーバと、利用者の問い合わせを代理するキャッシュDNSサーバがあります。

SG試験では、単に「DNSサーバ」と書かれていても、文脈からどちらの役割を指しているかを判断することが大切です。

### 誤解2：キャッシュDNSサーバが正式な情報を管理している

これも誤りです。

キャッシュDNSサーバは、問い合わせ結果を一時的に保存しますが、ドメインの正式な管理者ではありません。

正式なDNS情報を管理するのは、権威DNSサーバです。

### 誤解3：権威DNSサーバは利用者からのすべての問い合わせを直接受ける

通常、利用者の端末はまずキャッシュDNSサーバに問い合わせます。

キャッシュDNSサーバが必要に応じて権威DNSサーバへ問い合わせる流れになります。

そのため、権威DNSサーバは「正式な答えを持つサーバ」、キャッシュDNSサーバは「利用者の代わりに調べるサーバ」と分けて理解しましょう。

### 誤解4：DNSSECはキャッシュDNSサーバと権威DNSサーバの二重化である

これも誤りです。

DNSSECは、DNS応答の正当性と完全性を確認するための仕組みです。

一方、権威DNSサーバとキャッシュDNSサーバの違いは、DNSにおける役割の違いです。

DNSSECは「署名検証」、キャッシュDNSサーバは「問い合わせ代理と一時保存」、権威DNSサーバは「正式情報の管理」と切り分けましょう。

---

## SG試験での判断ポイント

SG試験では、DNS関連の選択肢で次のような言葉が出ることがあります。

<table class="study-comparison study-comparison--stack" id="dns-exam-keywords" role="table" aria-label="DNS関連キーワード">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="dns-exam-keywords-col-1">キーワード</th><th scope="col" role="columnheader" id="dns-exam-keywords-col-2">関連する内容</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-keywords-row-1">権威DNSサーバ</th>
      <td role="cell" headers="dns-exam-keywords-row-1 dns-exam-keywords-col-2"><span class="study-comparison__label" aria-hidden="true">関連する内容</span>ドメインの正式なDNS情報を管理する</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-keywords-row-2">コンテンツDNSサーバ</th>
      <td role="cell" headers="dns-exam-keywords-row-2 dns-exam-keywords-col-2"><span class="study-comparison__label" aria-hidden="true">関連する内容</span>権威DNSサーバとほぼ同じ意味で使われることがある</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-keywords-row-3">キャッシュDNSサーバ</th>
      <td role="cell" headers="dns-exam-keywords-row-3 dns-exam-keywords-col-2"><span class="study-comparison__label" aria-hidden="true">関連する内容</span>利用者の問い合わせを代理し、結果を一時保存する</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-keywords-row-4">リゾルバ</th>
      <td role="cell" headers="dns-exam-keywords-row-4 dns-exam-keywords-col-2"><span class="study-comparison__label" aria-hidden="true">関連する内容</span>名前解決を行う仕組み。文脈により端末側やキャッシュDNSサーバ側を指す</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-keywords-row-5">再帰問い合わせ</th>
      <td role="cell" headers="dns-exam-keywords-row-5 dns-exam-keywords-col-2"><span class="study-comparison__label" aria-hidden="true">関連する内容</span>キャッシュDNSサーバが利用者の代わりに最終結果まで調べる問い合わせ</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-keywords-row-6">オープンリゾルバ</th>
      <td role="cell" headers="dns-exam-keywords-row-6 dns-exam-keywords-col-2"><span class="study-comparison__label" aria-hidden="true">関連する内容</span>不特定多数からの再帰問い合わせを受け付ける危険な状態</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-keywords-row-7">TTL</th>
      <td role="cell" headers="dns-exam-keywords-row-7 dns-exam-keywords-col-2"><span class="study-comparison__label" aria-hidden="true">関連する内容</span>DNSキャッシュの有効期限</td>
    </tr>
  </tbody>
</table>

特に、次の切り分けが重要です。

<table class="study-comparison study-comparison--stack" id="dns-exam-decisions" role="table" aria-label="DNS関連の試験判断基準">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="dns-exam-decisions-col-1">問われている内容</th><th scope="col" role="columnheader" id="dns-exam-decisions-col-2">関連する用語</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-decisions-row-1">正式なDNS情報を持つ</th>
      <td role="cell" headers="dns-exam-decisions-row-1 dns-exam-decisions-col-2"><span class="study-comparison__label" aria-hidden="true">関連する用語</span>権威DNSサーバ</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-decisions-row-2">利用者の代わりに名前解決する</th>
      <td role="cell" headers="dns-exam-decisions-row-2 dns-exam-decisions-col-2"><span class="study-comparison__label" aria-hidden="true">関連する用語</span>キャッシュDNSサーバ</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-decisions-row-3">結果を一時保存する</th>
      <td role="cell" headers="dns-exam-decisions-row-3 dns-exam-decisions-col-2"><span class="study-comparison__label" aria-hidden="true">関連する用語</span>キャッシュDNSサーバ</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-decisions-row-4">DNS応答の正当性と完全性を検証する</th>
      <td role="cell" headers="dns-exam-decisions-row-4 dns-exam-decisions-col-2"><span class="study-comparison__label" aria-hidden="true">関連する用語</span>DNSSEC</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-decisions-row-5">DNSの可用性を高めるために複数台構成にする</th>
      <td role="cell" headers="dns-exam-decisions-row-5 dns-exam-decisions-col-2"><span class="study-comparison__label" aria-hidden="true">関連する用語</span>セカンダリDNSサーバなど</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dns-exam-decisions-row-6">不特定多数からの再帰問い合わせを受ける</th>
      <td role="cell" headers="dns-exam-decisions-row-6 dns-exam-decisions-col-2"><span class="study-comparison__label" aria-hidden="true">関連する用語</span>オープンリゾルバ</td>
    </tr>
  </tbody>
</table>

---

## ミニ問題

DNSにおける権威DNSサーバとキャッシュDNSサーバの説明として、最も適切なものはどれか。

<div class="sg-question">
  <p><strong>ア</strong> 権威DNSサーバは利用者の問い合わせ結果を一時保存し、キャッシュDNSサーバはドメインの正式なDNS情報を管理する。</p>
  <p><strong>イ</strong> 権威DNSサーバはドメインの正式なDNS情報を管理し、キャッシュDNSサーバは利用者の代わりに名前解決を行って結果を一時保存する。</p>
  <p><strong>ウ</strong> 権威DNSサーバはDNS通信を暗号化し、キャッシュDNSサーバはWeb通信を暗号化する。</p>
  <p><strong>エ</strong> 権威DNSサーバとキャッシュDNSサーバはどちらも同じ役割であり、名称だけが異なる。</p>
</div>

<details>
<summary>回答と解説</summary>

正解は、<strong>イ</strong>です。

権威DNSサーバは、そのドメインに関する正式なDNS情報を管理するサーバです。

キャッシュDNSサーバは、利用者からの問い合わせを受け取り、必要に応じて他のDNSサーバへ問い合わせ、結果を一時的に保存するサーバです。

- ア：役割が逆です。
- ウ：DNS通信やWeb通信の暗号化の説明ではありません。
- エ：同じDNSサーバでも役割が異なります。

SG試験では、権威DNSサーバを「正式情報の管理」、キャッシュDNSサーバを「問い合わせ代理と一時保存」と覚えると判断しやすくなります。

</details>

---

## 確認問題（SG試験対策）

権威DNSサーバとキャッシュDNSサーバの違いとして適切なものはどれか。

- ア. 権威DNSは正式ゾーン情報を保持し、キャッシュDNSは問い合わせ結果を一時保持する。
- イ. どちらも必ず同一組織でしか運用できない。
- ウ. キャッシュDNSは名前解決を行わない。
- エ. 権威DNSは外部公開してはいけない。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：ア**

### 解説
- ア：適切。
- イ：不適切。
- ウ：不適切。
- エ：不適切。

👉 判断ポイント  
用語の役割・対象・実施タイミングを分けて判断する。

</details>

## まとめ（試験直前用）

権威DNSサーバとキャッシュDNSサーバは、DNSの名前解決で役割が異なります。

試験直前には、次の3点を押さえておきましょう。

- 権威DNSサーバは、ドメインの正式なDNS情報を管理する
- キャッシュDNSサーバは、利用者の代わりに名前解決し、結果を一時保存する
- DNSSEC、セカンダリDNS、オープンリゾルバとは別の観点で切り分ける

SG試験では、「DNSサーバ」という言葉だけで判断せず、**正式な情報を持つ話なのか、利用者の問い合わせを代理する話なのか**を確認することが大切です。

**権威DNSサーバ＝公式情報、キャッシュDNSサーバ＝代理問い合わせと一時保存**と覚えておきましょう。

## 公式情報・参考リンク

- [RFC 1034 - Domain Names - Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034.html)
  - DNSの名前空間、権威情報、ネームサーバ、リゾルバなどの基本概念を定義するInternet Standardです。

{% include sg_article_footer.html %}
