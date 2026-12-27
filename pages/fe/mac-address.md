---
layout: page
title: MACアドレスとは？48ビットの構成とOUIの役割【基本情報技術者試験】
description: EthernetやWi-Fiで使う48ビットのMACアドレスを整理し、OUIを使うMA-L方式の「先頭24ビット＋後続24ビット」と、ローカル管理アドレスの違いを説明します。IPアドレスを含む構成ではないことも確認します。
permalink: /fe/mac-address/
tags: [fe, fe-technology, network]
fe_section: テクノロジ系
fe_subsection: ネットワーク
fe_order: 59
date: 2026-07-11
last_modified_at: 2026-12-27
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/mac-address.png
  width: 1200
  height: 630
  alt: "MA-L方式の48ビットMACアドレスの例。先頭3バイト（00:1A:2B）がOUI（ベンダID）24ビット、後続3バイト（3C:4D:5E）が組織の管理する個別識別番号24ビット。"
---

## まず結論

MACアドレスとは、**EthernetやWi-Fiなどで、ネットワークインターフェースを識別するために使うアドレス**です。

このページでは、EthernetやWi-Fiで一般的な**48ビットのMACアドレス**を扱います。FEの構成問題でよく使うのは、IEEEからOUIを割り当てられる **MA-L方式の個別アドレス**です。以下の「24＋24ビット」は、この方式を前提にしています。

<table class="study-comparison study-comparison--stack" role="table" aria-label="MA-L方式のMACアドレス構成">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-mac-address-structure-c0">部分</th><th role="columnheader" scope="col" id="fe-mac-address-structure-c1">ビット数</th><th role="columnheader" scope="col" id="fe-mac-address-structure-c2">意味</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-structure-r0" headers="fe-mac-address-structure-c0">先頭24ビット</th>
      <td role="cell" headers="fe-mac-address-structure-r0 fe-mac-address-structure-c1"><span class="study-comparison__label" aria-hidden="true">ビット数</span>24ビット</td>
      <td role="cell" headers="fe-mac-address-structure-r0 fe-mac-address-structure-c2"><span class="study-comparison__label" aria-hidden="true">意味</span>OUI（ベンダID）</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-structure-r1" headers="fe-mac-address-structure-c0">後続24ビット</th>
      <td role="cell" headers="fe-mac-address-structure-r1 fe-mac-address-structure-c1"><span class="study-comparison__label" aria-hidden="true">ビット数</span>24ビット</td>
      <td role="cell" headers="fe-mac-address-structure-r1 fe-mac-address-structure-c2"><span class="study-comparison__label" aria-hidden="true">意味</span>固有製造番号</td>
    </tr>
  </tbody>
</table>

OUIを使うMA-L方式の構成を聞かれたら、次の対応を選びます。

```text
先頭24ビット：OUI（ベンダID）
後続24ビット：固有製造番号
```

後続24ビットは、OUIを割り当てられた組織が重複しないように管理する番号です。試験では「固有製造番号」と表現されますが、製品本体の製造番号と同じ値という意味ではありません。

MACアドレスの中に、IPアドレスが入っているわけではありません。

このページでは、**MACアドレスそのものの構造・OUI・機器識別**を中心に扱います。IPアドレスとの違いや、ルータを越えるときに宛先MACがどう変わるかは、[IPアドレスとMACアドレスの違い](/fe/ip-mac-address-routing/) で整理しています。

## 直感的な説明

MACアドレスは、ネットワーク機器に付けられた **機器の識別番号** のようなものです。

OUIを使うMA-L方式では、ざっくり言うと、前半で「どのメーカーか」、後半で「そのメーカーの中のどの機器か」を表します。

- **前半24ビット：** メーカー・ベンダを表す
- **後半24ビット：** そのベンダ内での個別番号を表す

イメージとしては、次のような構成です。

```text
メーカー番号 + 製造番号
```

このため、問題文で **OUI** や **ベンダID** が出てきたら、MACアドレスの前半部分を疑います。

## 定義・仕組み

MACアドレスは、Media Access Control address の略です。

Ethernetなどのネットワークで、機器を識別するために使われます。

代表的には48ビットで表され、16進数で次のように書かれます。

```text
00-1A-2B-3C-4D-5E
```

ハイフンで区切った6組には、1組につき16進数が2桁あります。16進数1桁は4ビットなので、12桁で48ビットになります。

$$
6 \times 2 = 12\quad\text{（桁）}
$$

$$
12 \times 4 = 48\quad\text{（ビット）}
$$

OUIを使うMA-L方式では、次の構成が重要です。

```text
先頭24ビット：OUI（ベンダID）
後続24ビット：固有製造番号
```

OUIは、Organizationally Unique Identifier の略です。

IEEEから組織へ割り当てられる識別子で、メーカーやベンダを表す番号として使われます。


### 図で確認：16進数6組を前半3組と後半3組に分ける

一般的な48ビットMACアドレスは、**16進数2桁が1バイト（8ビット）**なので、合計6組で表せます。次は**OUIを使うMA-L方式の説明用の値**です。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/mac-address.png" width="1200" height="630" alt="MA-L方式の48ビットMACアドレスの例。先頭3バイト（00:1A:2B）がOUI（ベンダID）24ビット、後続3バイト（3C:4D:5E）が組織の管理する個別識別番号24ビット。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

<table class="study-comparison study-comparison--stack" role="table" aria-label="16進数の表記と対応">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-mac-address-hex-c0">表記</th><th role="columnheader" scope="col" id="fe-mac-address-hex-c1">区切る場所</th><th role="columnheader" scope="col" id="fe-mac-address-hex-c2">対応</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-hex-r0" headers="fe-mac-address-hex-c0"><code>00:1A:2B</code></th>
      <td role="cell" headers="fe-mac-address-hex-r0 fe-mac-address-hex-c1"><span class="study-comparison__label" aria-hidden="true">区切る場所</span>先頭3組（3バイト）</td>
      <td role="cell" headers="fe-mac-address-hex-r0 fe-mac-address-hex-c2"><span class="study-comparison__label" aria-hidden="true">対応</span>OUI：24ビット</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-hex-r1" headers="fe-mac-address-hex-c0"><code>3C:4D:5E</code></th>
      <td role="cell" headers="fe-mac-address-hex-r1 fe-mac-address-hex-c1"><span class="study-comparison__label" aria-hidden="true">区切る場所</span>後続3組（3バイト）</td>
      <td role="cell" headers="fe-mac-address-hex-r1 fe-mac-address-hex-c2"><span class="study-comparison__label" aria-hidden="true">対応</span>組織が割り当てる識別部分：24ビット</td>
    </tr>
  </tbody>
</table>

**16進数2桁＝8ビット**なので、`2桁 × 3組 = 6桁 = 24ビット` です。ここでの「固有製造番号」はFE問題の表現であり、機器のシリアル番号そのものとは限りません。

この図は**MA-L方式の説明に限定**しています。MA-M・MA-Sやローカル管理アドレスでは、必ずしもこの分け方を適用しません。

### すべてのMACアドレスが「ベンダID＋製造番号」とは限らない

IEEEにはMA-L以外にMA-M・MA-Sという割当方式もあり、組織側が管理する範囲の分け方が異なります。また、管理者やOSなどが設定する**ローカル管理アドレス**もあります。ローカル管理かどうかは、先頭オクテットのU/Lビットで区別します。

したがって、MACアドレスの先頭24ビットから、常に機器メーカーを特定できるわけではありません。FEでは、まず問題文の割当方式や構成の前提を確認します。

- [IEEE：MAC Addresses](https://standards.ieee.org/products-programs/regauth/mac/)では、MA-L・MA-M・MA-Sの違いを確認できます。
- [IEEE：EUI・OUI・CIDの利用ガイド](https://standards-support.ieee.org/hc/en-us/articles/4888705676564-Guidelines-for-Use-of-Extended-Unique-Identifier-EUI-Organizationally-Unique-Identifier-OUI-and-Company-ID-CID)では、OUIと後続の識別子、ローカル管理アドレスの区別を確認できます。

このテーマは、基本情報技術者試験の「ネットワーク」と関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、MACアドレスの構成や、IPアドレスとの違いを問う形で出やすいです。

次の2表は、OUIを使うMA-L方式の構成問題を前提にしています。

<table class="study-comparison study-comparison--stack" role="table" aria-label="問題文の表現と判断">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-mac-address-judgment-c0">問題文の表現</th><th role="columnheader" scope="col" id="fe-mac-address-judgment-c1">判断</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-judgment-r0" headers="fe-mac-address-judgment-c0">先頭24ビットがOUI（ベンダID）</th>
      <td role="cell" headers="fe-mac-address-judgment-r0 fe-mac-address-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>MACアドレス</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-judgment-r1" headers="fe-mac-address-judgment-c0">後続24ビットが固有製造番号</th>
      <td role="cell" headers="fe-mac-address-judgment-r1 fe-mac-address-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>MACアドレス</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-judgment-r2" headers="fe-mac-address-judgment-c0">48ビットの識別番号</th>
      <td role="cell" headers="fe-mac-address-judgment-r2 fe-mac-address-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>MACアドレス</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-judgment-r3" headers="fe-mac-address-judgment-c0">ドメイン名とIPアドレスを対応付ける</th>
      <td role="cell" headers="fe-mac-address-judgment-r3 fe-mac-address-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>DNS</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-judgment-r4" headers="fe-mac-address-judgment-c0">IPアドレスを自動で割り当てる</th>
      <td role="cell" headers="fe-mac-address-judgment-r4 fe-mac-address-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>DHCP</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-judgment-r5" headers="fe-mac-address-judgment-c0">プライベートIPをグローバルIPに変換する</th>
      <td role="cell" headers="fe-mac-address-judgment-r5 fe-mac-address-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>NAT</td>
    </tr>
  </tbody>
</table>

似た選択肢は、次のように切ります。

<table class="study-comparison study-comparison--stack" role="table" aria-label="選択肢の方向性と判断">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-mac-address-choices-c0">選択肢の方向性</th><th role="columnheader" scope="col" id="fe-mac-address-choices-c1">判断</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-choices-r0" headers="fe-mac-address-choices-c0">グローバルエリアID + IPアドレス</th>
      <td role="cell" headers="fe-mac-address-choices-r0 fe-mac-address-choices-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>MACアドレスの構成ではない</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-choices-r1" headers="fe-mac-address-choices-c0">グローバルエリアID + 固有製造番号</th>
      <td role="cell" headers="fe-mac-address-choices-r1 fe-mac-address-choices-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>先頭24ビットが違う</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-choices-r2" headers="fe-mac-address-choices-c0">OUI（ベンダID） + IPアドレス</th>
      <td role="cell" headers="fe-mac-address-choices-r2 fe-mac-address-choices-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>後続24ビットが違う</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-choices-r3" headers="fe-mac-address-choices-c0">OUI（ベンダID） + 固有製造番号</th>
      <td role="cell" headers="fe-mac-address-choices-r3 fe-mac-address-choices-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>正しい</td>
    </tr>
  </tbody>
</table>

特に、**MACアドレスの中にIPアドレスは入らない** という点を押さえます。

## どんな場面で使う？


ネットワーク構成や通信の流れを読むときに、MACアドレスとIPアドレスの違いは役立ちます。

例えば、同じLAN内で通信するときは、最終的には相手のMACアドレスが必要になります。

一方、ネットワークをまたいで通信先を指定するときは、IPアドレスが重要になります。

問題文では、次のように整理すると読みやすいです。

- **MACアドレス：** 同じネットワーク内で機器を識別するために使う
- **IPアドレス：** ネットワーク上の通信先を指定するために使う
- **DNS：** 名前からIPアドレスを調べる
- **DHCP：** 端末にIPアドレスを配る

つまり、MACアドレスは **機器の識別**、IPアドレスは **通信先の住所** と分けて考えます。

## よくある誤解・混同

MACアドレスで混同しやすいのは、IPアドレス、DNS、DHCPです。以下の24＋24ビットの説明は、OUIを使うMA-L方式についてのものです。

<table class="study-comparison study-comparison--stack" role="table" aria-label="よくある混同と正しい切り分け">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-mac-address-confusion-c0">混同</th><th role="columnheader" scope="col" id="fe-mac-address-confusion-c1">正しい切り分け</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-confusion-r0" headers="fe-mac-address-confusion-c0">MACアドレスの後半がIPアドレスだと思う</th>
      <td role="cell" headers="fe-mac-address-confusion-r0 fe-mac-address-confusion-c1"><span class="study-comparison__label" aria-hidden="true">正しい切り分け</span>後半24ビットは固有製造番号</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-confusion-r1" headers="fe-mac-address-confusion-c0">MACアドレスとIPアドレスを同じだと思う</th>
      <td role="cell" headers="fe-mac-address-confusion-r1 fe-mac-address-confusion-c1"><span class="study-comparison__label" aria-hidden="true">正しい切り分け</span>MACは機器識別、IPは通信先の住所</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-confusion-r2" headers="fe-mac-address-confusion-c0">DNSがMACアドレスを調べる仕組みだと思う</th>
      <td role="cell" headers="fe-mac-address-confusion-r2 fe-mac-address-confusion-c1"><span class="study-comparison__label" aria-hidden="true">正しい切り分け</span>DNSは名前とIPアドレスを対応付ける</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-confusion-r3" headers="fe-mac-address-confusion-c0">DHCPがMACアドレスを作る仕組みだと思う</th>
      <td role="cell" headers="fe-mac-address-confusion-r3 fe-mac-address-confusion-c1"><span class="study-comparison__label" aria-hidden="true">正しい切り分け</span>DHCPはIPアドレスなどを自動割当する</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-confusion-r4" headers="fe-mac-address-confusion-c0">OUIをIPアドレスの一部だと思う</th>
      <td role="cell" headers="fe-mac-address-confusion-r4 fe-mac-address-confusion-c1"><span class="study-comparison__label" aria-hidden="true">正しい切り分け</span>OUIはMACアドレスの先頭24ビット</td>
    </tr>
  </tbody>
</table>

特に、次の切り分けは重要です。

```text
MACアドレス
→ 48ビット
→ 先頭24ビットはOUI
→ 後続24ビットは固有製造番号

IPアドレス
→ ネットワーク上の住所
```

## さらに注意したいひっかけ

OUIを使うMA-L方式の構成問題では、次のひっかけにも注意します。

<table class="study-comparison study-comparison--stack" role="table" aria-label="ひっかけ表現と注意点">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-mac-address-traps-c0">ひっかけ表現</th><th role="columnheader" scope="col" id="fe-mac-address-traps-c1">なぜ注意する？</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-traps-r0" headers="fe-mac-address-traps-c0">先頭24ビットがIPアドレス</th>
      <td role="cell" headers="fe-mac-address-traps-r0 fe-mac-address-traps-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>MACアドレスの構成ではない</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-traps-r1" headers="fe-mac-address-traps-c0">後続24ビットがIPアドレス</th>
      <td role="cell" headers="fe-mac-address-traps-r1 fe-mac-address-traps-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>後続24ビットは固有製造番号</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-traps-r2" headers="fe-mac-address-traps-c0">グローバルエリアID</th>
      <td role="cell" headers="fe-mac-address-traps-r2 fe-mac-address-traps-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>MACアドレスの標準的な構成としては選ばない</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-traps-r3" headers="fe-mac-address-traps-c0">ドメイン名を対応付ける</th>
      <td role="cell" headers="fe-mac-address-traps-r3 fe-mac-address-traps-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>DNSの説明</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-mac-address-traps-r4" headers="fe-mac-address-traps-c0">IPアドレスを割り当てる</th>
      <td role="cell" headers="fe-mac-address-traps-r4 fe-mac-address-traps-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>DHCPの説明</td>
    </tr>
  </tbody>
</table>

FE試験では、用語を細かく深掘りするより、**OUIが前、固有製造番号が後ろ** と覚えると選択肢を切りやすいです。

## まとめ（試験直前用）

- EthernetやWi-Fiでは、一般に48ビットのMACアドレスを使う
- OUIを使うMA-L方式では、先頭24ビットがOUI、後続24ビットが組織側で管理する番号
- ローカル管理アドレスなどもあり、常に先頭24ビットからメーカーが分かるわけではない
- OUIは、Organizationally Unique Identifier の略
- MACアドレスの中にIPアドレスは入らない
- MACアドレスは機器識別、IPアドレスは通信先の住所
- 「OUI + 固有製造番号」が出たらMACアドレスの構成を疑う

## 関連記事

ネットワーク用語は、役割の違いで切り分けると覚えやすくなります。

- [DNSとは？ドメイン名とIPアドレスを対応付ける名前解決の仕組み](/fe/dns/)
- [DHCPとは？IPアドレスを自動で割り当てる仕組み](/fe/dhcp/)
- [NATとは？プライベートIPアドレスをグローバルIPアドレスへ変換する仕組み](/fe/nat/)

{% include fe_article_footer.html %}
