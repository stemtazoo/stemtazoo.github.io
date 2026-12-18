---
layout: page
title: "ARPとDHCPの違いとは？MACアドレス解決とIPアドレス配布を整理【SG試験】"
description: "ARPとDHCPはどちらもネットワーク接続で使われる仕組みですが、ARPはIPアドレスからMACアドレスを調べ、DHCPはIPアドレスなどの設定情報を自動で配布します。SG試験・情報セキュリティマネジメント試験で混同しやすい役割、使われる場面、ARPスプーフィングとの違いを整理します。"
permalink: /sg/arp-vs-dhcp/
tags: [sg, sg-security-measures, network_security, access_control, it_security_operations]
prev: /sg/arp-vs-dns/
next: /sg/arp-spoofing/
last_modified_at: 2026-05-06
---

## まず結論
ARPとDHCPは、どちらもネットワーク接続で使われる仕組みですが、役割が違います。

- **ARP**：IPアドレスからMACアドレスを調べる
- **DHCP**：PCなどにIPアドレスなどの設定情報を自動で配る

SG試験では、次の一文で切り分けると判断しやすくなります。

> IPからMACを調べるならARP、IPアドレスを配るならDHCP

---

## 直感的な説明
PCがネットワークを使うには、まず自分のIPアドレスなどの設定が必要です。

この設定を自動で配ってくれるのがDHCPです。

- PC：ネットワークに参加したいです。IPアドレスをください。
- DHCP：では、このIPアドレスを使ってください。

一方、ARPは、通信するときに相手へ実際に届けるための確認です。

- PC：このIPアドレスの機器のMACアドレスは何ですか？
- ARP：そのIPアドレスのMACアドレスはこれです。

つまり、DHCPは**通信を始めるための設定を配る仕組み**、ARPは**通信を届ける相手を確認する仕組み**です。

---

## 定義・仕組み
ARPとDHCPの違いを表で整理すると、次のようになります。

<table class="study-comparison study-comparison--pair" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t1-c0" scope="col" role="columnheader">項目</th><th id="sg-arp-dhcp-t1-c1" scope="col" role="columnheader">ARP</th><th id="sg-arp-dhcp-t1-c2" scope="col" role="columnheader">DHCP</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t1-r0" scope="row" role="rowheader" headers="sg-arp-dhcp-t1-c0">正式名称</th><td role="cell" headers="sg-arp-dhcp-t1-r0 sg-arp-dhcp-t1-c1"><span class="study-comparison__label" aria-hidden="true">ARP</span>Address Resolution Protocol</td><td role="cell" headers="sg-arp-dhcp-t1-r0 sg-arp-dhcp-t1-c2"><span class="study-comparison__label" aria-hidden="true">DHCP</span>Dynamic Host Configuration Protocol</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t1-r1" scope="row" role="rowheader" headers="sg-arp-dhcp-t1-c0">主な役割</th><td role="cell" headers="sg-arp-dhcp-t1-r1 sg-arp-dhcp-t1-c1"><span class="study-comparison__label" aria-hidden="true">ARP</span>IPアドレスからMACアドレスを調べる</td><td role="cell" headers="sg-arp-dhcp-t1-r1 sg-arp-dhcp-t1-c2"><span class="study-comparison__label" aria-hidden="true">DHCP</span>IPアドレスなどを自動で割り当てる</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t1-r2" scope="row" role="rowheader" headers="sg-arp-dhcp-t1-c0">使われる場面</th><td role="cell" headers="sg-arp-dhcp-t1-r2 sg-arp-dhcp-t1-c1"><span class="study-comparison__label" aria-hidden="true">ARP</span>LAN内で通信先を確認するとき</td><td role="cell" headers="sg-arp-dhcp-t1-r2 sg-arp-dhcp-t1-c2"><span class="study-comparison__label" aria-hidden="true">DHCP</span>ネットワーク接続時に設定を受け取るとき</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t1-r3" scope="row" role="rowheader" headers="sg-arp-dhcp-t1-c0">関係する情報</th><td role="cell" headers="sg-arp-dhcp-t1-r3 sg-arp-dhcp-t1-c1"><span class="study-comparison__label" aria-hidden="true">ARP</span>IPアドレス、MACアドレス</td><td role="cell" headers="sg-arp-dhcp-t1-r3 sg-arp-dhcp-t1-c2"><span class="study-comparison__label" aria-hidden="true">DHCP</span>IPアドレス、サブネットマスク、デフォルトゲートウェイ、DNSサーバなど</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t1-r4" scope="row" role="rowheader" headers="sg-arp-dhcp-t1-c0">保存される情報</th><td role="cell" headers="sg-arp-dhcp-t1-r4 sg-arp-dhcp-t1-c1"><span class="study-comparison__label" aria-hidden="true">ARP</span>ARPテーブル</td><td role="cell" headers="sg-arp-dhcp-t1-r4 sg-arp-dhcp-t1-c2"><span class="study-comparison__label" aria-hidden="true">DHCP</span>DHCPリース情報</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t1-r5" scope="row" role="rowheader" headers="sg-arp-dhcp-t1-c0">関連する攻撃</th><td role="cell" headers="sg-arp-dhcp-t1-r5 sg-arp-dhcp-t1-c1"><span class="study-comparison__label" aria-hidden="true">ARP</span>ARPスプーフィング</td><td role="cell" headers="sg-arp-dhcp-t1-r5 sg-arp-dhcp-t1-c2"><span class="study-comparison__label" aria-hidden="true">DHCP</span>不正DHCPサーバ、DHCPスプーフィングなど</td></tr>
  </tbody>
</table>

ポイントは、どちらもネットワークの基本ですが、**配る仕組み**と**調べる仕組み**で役割が違うことです。

---

## 通信の流れで見る違い
PCがネットワークに接続してWebサイトを見るまでの流れで考えると、DHCPとARPの位置づけが分かりやすくなります。

### 1. DHCPでIPアドレスをもらう
PCがネットワークに接続すると、まず自分が使うIPアドレスなどの設定が必要です。

DHCPを使うと、手動で設定しなくても、DHCPサーバから必要な情報を受け取れます。

受け取る代表的な情報は次のとおりです。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t2-c0" scope="col" role="columnheader">情報</th><th id="sg-arp-dhcp-t2-c1" scope="col" role="columnheader">役割</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t2-r0" scope="row" role="rowheader" headers="sg-arp-dhcp-t2-c0">IPアドレス</th><td role="cell" headers="sg-arp-dhcp-t2-r0 sg-arp-dhcp-t2-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>PC自身のネットワーク上の住所</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t2-r1" scope="row" role="rowheader" headers="sg-arp-dhcp-t2-c0">サブネットマスク</th><td role="cell" headers="sg-arp-dhcp-t2-r1 sg-arp-dhcp-t2-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>同じネットワークの範囲を判断する情報</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t2-r2" scope="row" role="rowheader" headers="sg-arp-dhcp-t2-c0">デフォルトゲートウェイ</th><td role="cell" headers="sg-arp-dhcp-t2-r2 sg-arp-dhcp-t2-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>外部ネットワークへ出るためのルータ</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t2-r3" scope="row" role="rowheader" headers="sg-arp-dhcp-t2-c0">DNSサーバ</th><td role="cell" headers="sg-arp-dhcp-t2-r3 sg-arp-dhcp-t2-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>ドメイン名をIPアドレスに変換するためのサーバ</td></tr>
  </tbody>
</table>

DHCPは、PCに**通信するための初期設定を渡す役割**です。

---

### 2. ARPでMACアドレスを調べる
IPアドレスなどの設定を受け取ったあと、PCは実際に通信を行います。

このとき、同じLAN内で通信を届けるには、相手のMACアドレスが必要です。

そこでARPを使って、IPアドレスに対応するMACアドレスを調べます。

外部のWebサイトへ通信する場合は、通常、PCはWebサーバのMACアドレスではなく、まず**デフォルトゲートウェイのMACアドレス**をARPで調べます。

---

## どんな場面で使う？
ARPとDHCPは、使われるタイミングが違います。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t3-c0" scope="col" role="columnheader">場面</th><th id="sg-arp-dhcp-t3-c1" scope="col" role="columnheader">使われる仕組み</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t3-r0" scope="row" role="rowheader" headers="sg-arp-dhcp-t3-c0">PCをネットワークに接続した</th><td role="cell" headers="sg-arp-dhcp-t3-r0 sg-arp-dhcp-t3-c1"><span class="study-comparison__label" aria-hidden="true">使われる仕組み</span>DHCP</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t3-r1" scope="row" role="rowheader" headers="sg-arp-dhcp-t3-c0">IPアドレスを自動取得したい</th><td role="cell" headers="sg-arp-dhcp-t3-r1 sg-arp-dhcp-t3-c1"><span class="study-comparison__label" aria-hidden="true">使われる仕組み</span>DHCP</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t3-r2" scope="row" role="rowheader" headers="sg-arp-dhcp-t3-c0">DNSサーバやゲートウェイ情報を自動設定したい</th><td role="cell" headers="sg-arp-dhcp-t3-r2 sg-arp-dhcp-t3-c1"><span class="study-comparison__label" aria-hidden="true">使われる仕組み</span>DHCP</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t3-r3" scope="row" role="rowheader" headers="sg-arp-dhcp-t3-c0">IPアドレスからMACアドレスを知りたい</th><td role="cell" headers="sg-arp-dhcp-t3-r3 sg-arp-dhcp-t3-c1"><span class="study-comparison__label" aria-hidden="true">使われる仕組み</span>ARP</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t3-r4" scope="row" role="rowheader" headers="sg-arp-dhcp-t3-c0">LAN内で通信を届けたい</th><td role="cell" headers="sg-arp-dhcp-t3-r4 sg-arp-dhcp-t3-c1"><span class="study-comparison__label" aria-hidden="true">使われる仕組み</span>ARP</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t3-r5" scope="row" role="rowheader" headers="sg-arp-dhcp-t3-c0">ARPテーブルを確認したい</th><td role="cell" headers="sg-arp-dhcp-t3-r5 sg-arp-dhcp-t3-c1"><span class="study-comparison__label" aria-hidden="true">使われる仕組み</span>ARP</td></tr>
  </tbody>
</table>

SG試験では、問題文に「自動割当て」「IPアドレスを配布」「ネットワーク設定情報」とあればDHCPを考えます。

一方で、「MACアドレス」「ARPテーブル」「IPアドレスからMACアドレス」とあればARPを考えます。

---

## DHCPで配られる情報
DHCPは、IPアドレスだけを配る仕組みではありません。

多くの場合、ネットワーク接続に必要な複数の設定情報をまとめて配ります。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t4-c0" scope="col" role="columnheader">DHCPで配られる情報</th><th id="sg-arp-dhcp-t4-c1" scope="col" role="columnheader">意味</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t4-r0" scope="row" role="rowheader" headers="sg-arp-dhcp-t4-c0">IPアドレス</th><td role="cell" headers="sg-arp-dhcp-t4-r0 sg-arp-dhcp-t4-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>端末自身に割り当てる住所</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t4-r1" scope="row" role="rowheader" headers="sg-arp-dhcp-t4-c0">サブネットマスク</th><td role="cell" headers="sg-arp-dhcp-t4-r1 sg-arp-dhcp-t4-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>同じネットワークかどうかを判断する情報</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t4-r2" scope="row" role="rowheader" headers="sg-arp-dhcp-t4-c0">デフォルトゲートウェイ</th><td role="cell" headers="sg-arp-dhcp-t4-r2 sg-arp-dhcp-t4-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>外部ネットワークへ出る出口</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t4-r3" scope="row" role="rowheader" headers="sg-arp-dhcp-t4-c0">DNSサーバ</th><td role="cell" headers="sg-arp-dhcp-t4-r3 sg-arp-dhcp-t4-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>名前解決に使うサーバ</td></tr>
  </tbody>
</table>

ここは試験でも大事です。

DHCPは、単に「IPアドレスを配る」だけでなく、**ネットワーク設定を自動化する仕組み**として理解しておきましょう。

---

## ARPテーブルとDHCPリースの違い
ARPとDHCPは、どちらも一時的に情報を保持します。

ただし、保持する内容が違います。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t5-c0" scope="col" role="columnheader">用語</th><th id="sg-arp-dhcp-t5-c1" scope="col" role="columnheader">保存する内容</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t5-r0" scope="row" role="rowheader" headers="sg-arp-dhcp-t5-c0">ARPテーブル</th><td role="cell" headers="sg-arp-dhcp-t5-r0 sg-arp-dhcp-t5-c1"><span class="study-comparison__label" aria-hidden="true">保存する内容</span>IPアドレスとMACアドレスの対応</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t5-r1" scope="row" role="rowheader" headers="sg-arp-dhcp-t5-c0">DHCPリース</th><td role="cell" headers="sg-arp-dhcp-t5-r1 sg-arp-dhcp-t5-c1"><span class="study-comparison__label" aria-hidden="true">保存する内容</span>端末に割り当てたIPアドレスと利用期間</td></tr>
  </tbody>
</table>

ARPテーブルは、通信を効率よく行うための対応表です。

DHCPリースは、IPアドレスの重複を避けながら、一定期間その端末にIPアドレスを貸し出すための管理情報です。

---

## 攻撃との関係
ARPとDHCPは、どちらもネットワークの基本機能なので、悪用されると通信に大きな影響が出ます。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t6-c0" scope="col" role="columnheader">攻撃</th><th id="sg-arp-dhcp-t6-c1" scope="col" role="columnheader">悪用される仕組み</th><th id="sg-arp-dhcp-t6-c2" scope="col" role="columnheader">起こること</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t6-r0" scope="row" role="rowheader" headers="sg-arp-dhcp-t6-c0">ARPスプーフィング</th><td role="cell" headers="sg-arp-dhcp-t6-r0 sg-arp-dhcp-t6-c1"><span class="study-comparison__label" aria-hidden="true">悪用される仕組み</span>ARP</td><td role="cell" headers="sg-arp-dhcp-t6-r0 sg-arp-dhcp-t6-c2"><span class="study-comparison__label" aria-hidden="true">起こること</span>偽のIPとMACの対応を信じ込ませる</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t6-r1" scope="row" role="rowheader" headers="sg-arp-dhcp-t6-c0">不正DHCPサーバ</th><td role="cell" headers="sg-arp-dhcp-t6-r1 sg-arp-dhcp-t6-c1"><span class="study-comparison__label" aria-hidden="true">悪用される仕組み</span>DHCP</td><td role="cell" headers="sg-arp-dhcp-t6-r1 sg-arp-dhcp-t6-c2"><span class="study-comparison__label" aria-hidden="true">起こること</span>不正なIP設定を配布する</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t6-r2" scope="row" role="rowheader" headers="sg-arp-dhcp-t6-c0">DHCPスプーフィング</th><td role="cell" headers="sg-arp-dhcp-t6-r2 sg-arp-dhcp-t6-c1"><span class="study-comparison__label" aria-hidden="true">悪用される仕組み</span>DHCP</td><td role="cell" headers="sg-arp-dhcp-t6-r2 sg-arp-dhcp-t6-c2"><span class="study-comparison__label" aria-hidden="true">起こること</span>攻撃者のサーバから偽の設定情報を配る</td></tr>
  </tbody>
</table>

たとえば、不正DHCPサーバがネットワーク内にあると、利用者PCに攻撃者の用意したDNSサーバやゲートウェイを設定させる可能性があります。

その結果、通信が攻撃者の意図した経路を通ったり、偽サイトへ誘導されたりするおそれがあります。

---

## よくある誤解・混同

### 誤解1：ARPはIPアドレスを配る仕組み
ARPはIPアドレスを配る仕組みではありません。

ARPは、**IPアドレスからMACアドレスを調べる仕組み**です。

IPアドレスなどを自動で配るのはDHCPです。

---

### 誤解2：DHCPはMACアドレスを調べる仕組み
DHCPはMACアドレスを調べる仕組みではありません。

DHCPは、PCなどの端末にIPアドレスやゲートウェイ、DNSサーバなどの設定情報を自動で割り当てます。

---

### 誤解3：DHCPがあればARPは不要
DHCPでIPアドレスを取得しても、LAN内で実際に通信を届けるにはMACアドレスが必要です。

そのため、DHCPで設定を受け取ったあとでも、通信時にはARPが使われます。

---

### 誤解4：ARPとDHCPはどちらもセキュリティ対策の仕組み
ARPとDHCPは、どちらも本来はネットワークを動かすための基本的な仕組みです。

セキュリティ対策そのものではありません。

ただし、悪用されるとARPスプーフィングや不正DHCPサーバのような攻撃につながるため、管理・監視が重要になります。

---

## SG試験での判断ポイント
SG試験では、問題文のキーワードを見ればかなり切り分けられます。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t7-c0" scope="col" role="columnheader">キーワード</th><th id="sg-arp-dhcp-t7-c1" scope="col" role="columnheader">判断する用語</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="sg-arp-dhcp-t7-r0" scope="row" role="rowheader" headers="sg-arp-dhcp-t7-c0">IPアドレスを自動割当て</th><td role="cell" headers="sg-arp-dhcp-t7-r0 sg-arp-dhcp-t7-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>DHCP</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t7-r1" scope="row" role="rowheader" headers="sg-arp-dhcp-t7-c0">ネットワーク設定を自動配布</th><td role="cell" headers="sg-arp-dhcp-t7-r1 sg-arp-dhcp-t7-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>DHCP</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t7-r2" scope="row" role="rowheader" headers="sg-arp-dhcp-t7-c0">デフォルトゲートウェイやDNSサーバを配る</th><td role="cell" headers="sg-arp-dhcp-t7-r2 sg-arp-dhcp-t7-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>DHCP</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t7-r3" scope="row" role="rowheader" headers="sg-arp-dhcp-t7-c0">IPアドレスからMACアドレスを取得</th><td role="cell" headers="sg-arp-dhcp-t7-r3 sg-arp-dhcp-t7-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>ARP</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t7-r4" scope="row" role="rowheader" headers="sg-arp-dhcp-t7-c0">ARPテーブル</th><td role="cell" headers="sg-arp-dhcp-t7-r4 sg-arp-dhcp-t7-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>ARP</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t7-r5" scope="row" role="rowheader" headers="sg-arp-dhcp-t7-c0">偽のARP応答</th><td role="cell" headers="sg-arp-dhcp-t7-r5 sg-arp-dhcp-t7-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>ARPスプーフィング</td></tr>
    <tr role="row"><th id="sg-arp-dhcp-t7-r6" scope="row" role="rowheader" headers="sg-arp-dhcp-t7-c0">不正なDHCPサーバ</th><td role="cell" headers="sg-arp-dhcp-t7-r6 sg-arp-dhcp-t7-c1"><span class="study-comparison__label" aria-hidden="true">判断する用語</span>DHCP関連の攻撃</td></tr>
  </tbody>
</table>

特に、次の2つを混同しないようにしましょう。

- **DHCP**：端末にIPアドレスなどを配る
- **ARP**：通信先のMACアドレスを調べる

---

## 確認問題
PCを社内LANに接続したところ、IPアドレス、サブネットマスク、デフォルトゲートウェイ、DNSサーバの情報が自動的に設定された。その後、PCはLAN内で通信するために、通信先IPアドレスに対応するMACアドレスを調べた。この2つの処理で使われる仕組みの組合せとして、最も適切なものはどれか。

- ア　DHCP、ARP
- イ　ARP、DHCP
- ウ　DNS、DHCP
- エ　SMTP、ARP

<details>
<summary>回答と解説</summary>

正解は、**ア　DHCP、ARP**です。

IPアドレス、サブネットマスク、デフォルトゲートウェイ、DNSサーバなどの設定情報を自動で配布する仕組みはDHCPです。

IPアドレスからMACアドレスを調べる仕組みはARPです。

この問題では、

- IPアドレスなどを自動設定：DHCP
- IPアドレスからMACアドレスを取得：ARP

という対応関係が決め手になります。

</details>

---

## まとめ（試験直前用）
ARPとDHCPは、どちらもネットワーク接続で使われる基本的な仕組みですが、役割が違います。

試験直前には、次の3点で整理しましょう。

- **IPアドレスを配るならDHCP**
- **IPからMACを調べるならARP**
- **DHCPで設定を受け取ったあと、通信時にARPが使われる**

問題文で「自動割当て」「設定情報の配布」が出てきたらDHCP、「MACアドレス」「ARPテーブル」が出てきたらARPを考えると、選択肢を切りやすくなります。

{% include sg_article_footer.html %}
