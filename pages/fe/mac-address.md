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
last_modified_at: 2026-12-08
---

## まず結論

MACアドレスとは、**EthernetやWi-Fiなどで、ネットワークインターフェースを識別するために使うアドレス**です。

このページでは、EthernetやWi-Fiで一般的な**48ビットのMACアドレス**を扱います。FEの構成問題でよく使うのは、IEEEからOUIを割り当てられる **MA-L方式の個別アドレス**です。以下の「24＋24ビット」は、この方式を前提にしています。

| 部分 | ビット数 | 意味 |
|---|---:|---|
| 先頭24ビット | 24ビット | OUI（ベンダID） |
| 後続24ビット | 24ビット | 固有製造番号 |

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

```text
前半24ビット
→ メーカー・ベンダを表す

後半24ビット
→ そのベンダ内での個別番号を表す
```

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

<figure>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 156" width="100%" role="img" aria-labelledby="mac-oui-diagram-title mac-oui-diagram-desc" style="display:block;max-width:600px;height:auto;margin:auto">
    <title id="mac-oui-diagram-title">48ビットMACアドレスの24ビットずつの分割</title>
    <desc id="mac-oui-diagram-desc">例 00:1A:2B:3C:4D:5E。先頭3バイトの00:1A:2Bが24ビットのOUI、後続3バイトの3C:4D:5Eが組織の管理する24ビットの固有識別部分。</desc>
    <rect x="0" y="0" width="360" height="156" fill="#ffffff" rx="8"/>
    <rect x="12" y="13" width="167" height="34" rx="6" fill="#dceefb"/>
    <rect x="181" y="13" width="167" height="34" rx="6" fill="#def4e9"/>
    <text x="95" y="27" font-size="12" text-anchor="middle" fill="#173d60">先頭24ビット</text>
    <text x="95" y="41" font-size="11" text-anchor="middle" fill="#173d60">OUI（ベンダID）</text>
    <text x="265" y="27" font-size="12" text-anchor="middle" fill="#194b35">後続24ビット</text>
    <text x="265" y="41" font-size="11" text-anchor="middle" fill="#194b35">固有識別部分</text>
    <g font-size="20" font-weight="600" text-anchor="middle">
      <rect x="12" y="59" width="54" height="39" fill="#dceefb" stroke="#457ea7"/>
      <rect x="68" y="59" width="54" height="39" fill="#dceefb" stroke="#457ea7"/>
      <rect x="124" y="59" width="54" height="39" fill="#dceefb" stroke="#457ea7"/>
      <rect x="182" y="59" width="54" height="39" fill="#def4e9" stroke="#48866a"/>
      <rect x="238" y="59" width="54" height="39" fill="#def4e9" stroke="#48866a"/>
      <rect x="294" y="59" width="54" height="39" fill="#def4e9" stroke="#48866a"/>
      <text x="39" y="85" fill="#173d60">00</text><text x="95" y="85" fill="#173d60">1A</text><text x="151" y="85" fill="#173d60">2B</text>
      <text x="209" y="85" fill="#194b35">3C</text><text x="265" y="85" fill="#194b35">4D</text><text x="321" y="85" fill="#194b35">5E</text>
    </g>
    <g font-size="13" text-anchor="middle" fill="#263d4a">
      <text x="95" y="119">3バイト = 24ビット</text>
      <text x="265" y="119">3バイト = 24ビット</text>
      <text x="180" y="144" font-weight="600">合計6バイト = 48ビット</text>
    </g>
  </svg>
  <figcaption>例：<code>00:1A:2B:3C:4D:5E</code>。色だけでなく、文字と区切りでも前半・後半が分かるようにしています。実際の製品の製造番号を示すものではありません。</figcaption>
</figure>

| 表記 | 区切る場所 | 対応 |
|---|---|---|
| `00:1A:2B` | 先頭3組（3バイト） | OUI：24ビット |
| `3C:4D:5E` | 後続3組（3バイト） | 組織が割り当てる識別部分：24ビット |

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

| 問題文の表現 | 判断 |
|---|---|
| 先頭24ビットがOUI（ベンダID） | MACアドレス |
| 後続24ビットが固有製造番号 | MACアドレス |
| 48ビットの識別番号 | MACアドレス |
| ドメイン名とIPアドレスを対応付ける | DNS |
| IPアドレスを自動で割り当てる | DHCP |
| プライベートIPをグローバルIPに変換する | NAT |

似た選択肢は、次のように切ります。

| 選択肢の方向性 | 判断 |
|---|---|
| グローバルエリアID + IPアドレス | MACアドレスの構成ではない |
| グローバルエリアID + 固有製造番号 | 先頭24ビットが違う |
| OUI（ベンダID） + IPアドレス | 後続24ビットが違う |
| OUI（ベンダID） + 固有製造番号 | 正しい |

特に、**MACアドレスの中にIPアドレスは入らない** という点を押さえます。

## どんな場面で使う？


ネットワーク構成や通信の流れを読むときに、MACアドレスとIPアドレスの違いは役立ちます。

例えば、同じLAN内で通信するときは、最終的には相手のMACアドレスが必要になります。

一方、ネットワークをまたいで通信先を指定するときは、IPアドレスが重要になります。

問題文では、次のように整理すると読みやすいです。

```text
MACアドレス
→ 同じネットワーク内で機器を識別するために使う

IPアドレス
→ ネットワーク上の通信先を指定するために使う

DNS
→ 名前からIPアドレスを調べる

DHCP
→ 端末にIPアドレスを配る
```

つまり、MACアドレスは **機器の識別**、IPアドレスは **通信先の住所** と分けて考えます。

## よくある誤解・混同

MACアドレスで混同しやすいのは、IPアドレス、DNS、DHCPです。以下の24＋24ビットの説明は、OUIを使うMA-L方式についてのものです。

| 混同 | 正しい切り分け |
|---|---|
| MACアドレスの後半がIPアドレスだと思う | 後半24ビットは固有製造番号 |
| MACアドレスとIPアドレスを同じだと思う | MACは機器識別、IPは通信先の住所 |
| DNSがMACアドレスを調べる仕組みだと思う | DNSは名前とIPアドレスを対応付ける |
| DHCPがMACアドレスを作る仕組みだと思う | DHCPはIPアドレスなどを自動割当する |
| OUIをIPアドレスの一部だと思う | OUIはMACアドレスの先頭24ビット |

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

| ひっかけ表現 | なぜ注意する？ |
|---|---|
| 先頭24ビットがIPアドレス | MACアドレスの構成ではない |
| 後続24ビットがIPアドレス | 後続24ビットは固有製造番号 |
| グローバルエリアID | MACアドレスの標準的な構成としては選ばない |
| ドメイン名を対応付ける | DNSの説明 |
| IPアドレスを割り当てる | DHCPの説明 |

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
