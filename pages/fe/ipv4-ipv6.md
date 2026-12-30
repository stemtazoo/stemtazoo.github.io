---
layout: page
title: IPv4とIPv6の違いとは？32ビット・128ビットと表記方法の見分け方【基本情報技術者試験】
description: IPv4の32ビットとIPv6の128ビットを、同じ尺度の図と表記例で比較します。IPv6のアドレス種別・省略表記・IPv4との対応関係を図解し、サブネットの混同を防ぎ、プレフィックス長、40バイトの基本ヘッダー、IPsecのサポートと実際の暗号化の違いをFE科目A向けに整理します。
permalink: /fe/ipv4-ipv6/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/ipv4-ipv6.png
  width: 1200
  height: 630
  alt: "IPv4は32ビット・10進数のドット区切り（192.168.1.10）、IPv6は128ビット・16進数のコロン区切り（2001:db8::1）。32ビットを1枠として長さを比較。"
tags: [fe, fe-technology, network, ip-address, ipv6]
fe_section: テクノロジ系
fe_subsection: ネットワーク
fe_order: 100
date: 2026-09-01
last_modified_at: 2026-12-30
---

## まず結論

IPv4とIPv6は、ネットワークでパケットを届けるためのIP（Internet Protocol）の異なるバージョンです。最大の違いは**アドレスの長さと表せる組合せの数**で、IPv4は32ビット、IPv6は128ビットです。

<picture>
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/ipv4-ipv6.png"
       width="1200" height="630"
       alt="IPv4は32ビット・10進数のドット区切り（192.168.1.10）、IPv6は128ビット・16進数のコロン区切り（2001:db8::1）。32ビットを1枠として長さを比較。"
       loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

基本情報技術者試験では、まず次の対応を押さえます。

<table id="ipv4-ipv6-comparison" class="study-comparison study-comparison--pair" role="table" aria-label="IPv4とIPv6の特徴比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader">項目</th><th scope="col" role="columnheader" id="ipv4-comparison-col">IPv4</th><th scope="col" role="columnheader" id="ipv6-comparison-col">IPv6</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ipv4-ipv6-row-1">アドレス長</th>
      <td role="cell" headers="ipv4-ipv6-row-1 ipv4-comparison-col"><span class="study-comparison__label" aria-hidden="true">IPv4</span>32ビット</td>
      <td role="cell" headers="ipv4-ipv6-row-1 ipv6-comparison-col"><span class="study-comparison__label" aria-hidden="true">IPv6</span>128ビット</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ipv4-ipv6-row-count">アドレスの組合せ総数</th>
      <td role="cell" headers="ipv4-ipv6-row-count ipv4-comparison-col"><span class="study-comparison__label" aria-hidden="true">IPv4</span>2<sup>32</sup>通り（約43億）</td>
      <td role="cell" headers="ipv4-ipv6-row-count ipv6-comparison-col"><span class="study-comparison__label" aria-hidden="true">IPv6</span>2<sup>128</sup>通り（約340澗）</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ipv4-ipv6-row-2">主な表記</th>
      <td role="cell" headers="ipv4-ipv6-row-2 ipv4-comparison-col"><span class="study-comparison__label" aria-hidden="true">IPv4</span>10進数</td>
      <td role="cell" headers="ipv4-ipv6-row-2 ipv6-comparison-col"><span class="study-comparison__label" aria-hidden="true">IPv6</span>16進数</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ipv4-ipv6-row-3">区切り記号</th>
      <td role="cell" headers="ipv4-ipv6-row-3 ipv4-comparison-col"><span class="study-comparison__label" aria-hidden="true">IPv4</span><code>.</code>（ドット）</td>
      <td role="cell" headers="ipv4-ipv6-row-3 ipv6-comparison-col"><span class="study-comparison__label" aria-hidden="true">IPv6</span><code>:</code>（コロン）</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ipv4-ipv6-row-4">表記例</th>
      <td role="cell" headers="ipv4-ipv6-row-4 ipv4-comparison-col"><span class="study-comparison__label" aria-hidden="true">IPv4</span><code>192.168.1.10</code></td>
      <td role="cell" headers="ipv4-ipv6-row-4 ipv6-comparison-col"><span class="study-comparison__label" aria-hidden="true">IPv6</span><code>2001:db8::1</code></td>
    </tr>
  </tbody>
</table>

表の組合せ総数は理論上のビット列の数であり、すべてを端末に割り当てられるわけではありません。IPv6だから必ず通信が速くなるという意味でもありません。

試験中は、次の一言に置き換えると判断しやすくなります。

```text
32ビット・ドット区切り
→ IPv4

128ビット・コロン区切り
→ IPv6
```

## 直感的な説明

IPアドレスは、ネットワーク上の機器を識別するための「住所」のようなものです。

IPv4では32ビットで住所を表していましたが、インターネットの普及によって使えるアドレスが不足してきました。

そこで、より多くのアドレスを表せるようにしたのがIPv6です。

```text
IPv4
32ビット
↓
アドレス不足
↓
IPv6
128ビット
```

つまり、IPv6は単に数字が大きくなったのではなく、**利用できるIPアドレスの数を大幅に増やすためにアドレス長が拡張された**と考えると覚えやすくなります。

### 同じ尺度でアドレス長を比べる

**見るポイント：一つの枠は32ビット。IPv4は1枠、IPv6は4枠です。** この図はアドレスの長さを比べるもので、アドレス数を面積で表したものではありません。

<link rel="stylesheet" href="{{ '/assets/css/fe-visualizer.css' | relative_url }}">

<div class="fe-learning-demo fe-ip-length" aria-label="IPv4は32ビット、IPv6は128ビット。同じ尺度で長さを比較">
  <p class="fe-learning-demo__title">アドレス長：IPv6はIPv4の4倍</p>
  <p>IPv4：32ビット</p>
  <div class="fe-ip-length__track">
    <span class="fe-ip-length__part">32</span>
  </div>
  <p>IPv6：128ビット（32ビット × 4）</p>
  <div class="fe-ip-length__track">
    <span class="fe-ip-length__part">32</span><span class="fe-ip-length__part">32</span><span class="fe-ip-length__part">32</span><span class="fe-ip-length__part">32</span>
  </div>
  <p class="fe-ip-length__note">図の区切りは比較用の32ビット単位です。IPv6の通常の16進表記は、16ビットずつ8組に分けます。</p>
</div>

長さは4倍ですが、表せる組合せの数は4倍ではありません。1ビットは0または1の2通り、2ビットは00・01・10・11の4通りです。ビットが一つ増えるたびに組合せは2倍になります。

## 定義・仕組み

### IPv4

IPv4（Internet Protocol version 4）は、IPアドレスを**32ビット**で表します。

32ビットを8ビットずつ4つに分け、それぞれを10進数で表し、ドットで区切るのが一般的です。

```text
192.168.1.10

192 . 168 . 1 . 10
```

IPv4では各区切りが8ビットなので、10進数で0〜255を表します。4区切りを合わせた長さは次のとおりです。

$$
8\times 4=32\quad\text{（ビット）}
$$

FE試験では、IPv4について次の表現が手掛かりになります。

- 32ビット
- 10進数
- 8ビットずつ4つ
- ドット区切り

### IPv6

IPv6（Internet Protocol version 6）は、IPアドレスを**128ビット**で表します。

IPv6では、128ビットを16ビットずつ8つに分け、それぞれを16進数で表してコロンで区切ります。

```text
2001:0db8:0000:0000:0000:0000:0000:0001
```

1区切りは16進数4桁分の16ビットです。省略表記を使う場合も、展開すると8区切りになるため、アドレス全体の長さは次のとおりです。

$$
16\times 8=128\quad\text{（ビット）}
$$

FE試験では、IPv6について次の表現が手掛かりになります。

- 128ビット
- 16進数
- 16ビットずつ8つ
- コロン区切り

### IPv6では0を省略できる

IPv6はそのまま書くと長いため、表記を短くするルールがあります。

各16ビットの組の先頭の0は省略できます。また、連続する0の組をまとめて `::` と表せます。`::` は一つのアドレス内で1回だけ使えます。

```text
2001:0db8:0000:0000:0000:0000:0000:0001

↓

2001:db8::1
```

このため、IPv6のアドレスを見たときに「8ブロックないからIPv6ではない」と判断しないよう注意します。

### IPv6アドレスの種類を区別する

IPv6のアドレスが**すべてインターネットで使えるグローバルアドレスというわけではありません**。通信できる範囲と用途が異なります。

| 種類 | 代表的な範囲 | 主な用途 |
|---|---|---|
| グローバルユニキャスト | `2000::/3`（現在の代表的な割当範囲） | グローバルに経路制御できるユニキャスト通信 |
| リンクローカル | `fe80::/10` | 同じリンク内の通信。ルータを越えて転送しない |
| ユニークローカル | `fc00::/7` | 組織内などのローカル通信。通常はグローバルインターネットへ経路広告しない |

以下は用途の違いを表す概念図です。アドレス範囲を網羅する図ではありません。

<div class="fe-learning-demo" role="img" aria-label="グローバルユニキャストは広域での経路制御、リンクローカルは同じリンク内、ユニークローカルは組織内などで使うという違い">
  <p class="fe-learning-demo__title">IPv6は全部グローバル？ → いいえ</p>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.75rem">
    <div style="padding:1rem;border:1px solid #94a3b8;border-radius:.65rem;background:#f8fafc">
      <strong>グローバル</strong><p>広域ネットワーク</p><small>2000::/3</small>
    </div>
    <div style="padding:1rem;border:1px solid #94a3b8;border-radius:.65rem;background:#f8fafc">
      <strong>リンクローカル</strong><p>同じリンク内</p><small>fe80::/10</small>
    </div>
    <div style="padding:1rem;border:1px solid #94a3b8;border-radius:.65rem;background:#f8fafc">
      <strong>ユニークローカル</strong><p>組織内など</p><small>fc00::/7</small>
    </div>
  </div>
</div>

なお、IPv6にはこれらのほか、複数の宛先に届ける**マルチキャスト**や、複数の機器のうち経路上で選ばれた機器に届ける**エニーキャスト**もあります。

### IPv4とIPv6は必ず1対1で対応する？

**対応しません。** IPv4は32ビット、IPv6は128ビットで、アドレス体系も異なります。IPv6のアドレス空間が大きいからといって、すべてのIPv6アドレスに対応するIPv4アドレスが存在するわけではありません。

IPv4とIPv6を併用・接続するために、デュアルスタックや変換技術などがあります。ただし、これらは**全アドレスが自動的に1対1対応する**という意味ではありません。

### 16進数4文字が16ビットになる理由

16進数1文字は4ビットなので、**4文字 × 4ビット = 16ビット**です。

```text
2001 : 0db8 : 0000 : 0000 : 0000 : 0000 : 0000 : 0001
 16     16     16     16     16     16     16     16  ビット
                     合計128ビット

省略形：2001:db8::1
```

`::` は連続するゼロのグループを省略した記法です。**見た目が短くてもアドレス長は128ビット**のままです。

参考：[RFC 4291：IPv6 Addressing Architecture](https://www.rfc-editor.org/rfc/rfc4291.html)、[RFC 4193：Unique Local IPv6 Unicast Addresses](https://www.rfc-editor.org/rfc/rfc4193.html)

### ネットワーク範囲はプレフィックス長で示す

IPアドレスのうち、先頭から何ビットをネットワークの識別に使うかを示すのが**プレフィックス長**です。

| 表記例 | 意味 |
|---|---|
| IPv4：`192.0.2.10/24` | 32ビット中、先頭24ビットがネットワークを識別する部分 |
| IPv6：`2001:db8:1234:5678::1/64` | 128ビット中、先頭64ビットがネットワークを識別する部分 |

IPv4の `/24` は、サブネットマスク `255.255.255.0` と同じ区切りを表します。IPv6では、このようなドット区切りのマスクではなく、通常 `/64` などのプレフィックス長で範囲を示します。

`/64` はIPv6でよく使われる例ですが、**IPv6のすべてのプレフィックスが64ビットとは限りません**。例えばIPv6の `/32` は128ビットのうち先頭32ビットを示すもので、IPv4の32ビットアドレスとは意味が異なります。`/64` や `/32` が付いてもIPv6アドレス全体の長さは128ビットのままです。

サブネットに分ける考え方自体はIPv4にもあります。「ネットワーク部分を区別するようになった」がIPv6だけの変更点とは判断しません。

### 固定長なのは基本ヘッダー

ヘッダーは、アドレスなど、パケットを届けるための制御情報を持つ部分です。IPv6の**基本ヘッダーは40バイトの固定長**です。必要に応じて、その後に拡張ヘッダーを付けられます。

したがって、「IPv6のヘッダーは固定長」と覚えるときは、**基本ヘッダーの話**だと押さえます。拡張ヘッダーを含むヘッダー全体や、パケット全体が常に40バイトという意味ではありません。

### IPv4とIPv6のアドレス数

1ビットごとに0と1の2通りを選べるので、アドレスが $n$ ビットであれば、ビット列の組合せ総数は $2^n$ 通りです。

**IPv4（32ビット）：約43億通り**

$$
2^{32}=4,294,967,296
$$

**IPv6（128ビット）：約340澗（かん）通り**

$$
2^{128}\approx 3.4\times 10^{38}
$$

澗は $10^{36}$ を表す単位です。IPv6のアドレス長はIPv4の4倍ですが、組合せ総数の比は次のようになります。

$$
\frac{2^{128}}{2^{32}}=2^{96}
$$

予約済み・特殊用途のアドレスなども含む理論上の総数であり、実際に端末に割り当てられる数とは異なります。試験では巨大な数そのものを暗記するよりも、**ビット数が増えると組合せ数は指数的に増える**ことを押さえましょう。

このテーマは、基本情報技術者試験のネットワーク分野でIPアドレスや通信プロトコルを理解する基礎になります。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

IPアドレスとMACアドレスの役割の違いは、[IPアドレスとMACアドレスの違いとは？ルータ経由の宛先を切り分ける](/fe/ip-mac-address-routing/)で整理しています。

## 科目Aでどう出る？

科目Aでは、IPv4とIPv6について**数字や表記方法を組み合わせて問う問題**が出ます。

まず、次の判断表で切り分けます。

| 問題文の表現 | 判断 |
|---|---|
| IPアドレスは32ビット | IPv4 |
| IPアドレスは128ビット | IPv6 |
| 10進数をドットで区切る | IPv4 |
| 16進数をコロンで区切る | IPv6 |
| `192.168.1.1` のような表記 | IPv4 |
| `2001:db8::1` のような表記 | IPv6 |

特に、

```text
IPv4 = 32
IPv6 = 128
```

はそのまま問われることがあるため、迷わず答えられるようにします。

### IPv6で変わった点か、IPv4にもある点か

「IPv4にはなく、IPv6で追加・変更された仕様」を問われたら、機能の有無だけでなく、**IPv4と比べて何が変わったか**を確認します。

| 説明 | 判断 |
|---|---|
| アドレス長を32ビットから128ビットへ拡張 | IPv6での変更点 |
| 基本ヘッダーを40バイトの固定長にした | IPv6での変更点。拡張ヘッダーは別 |
| サブネットマスクでネットワークを区切る | IPv4にもある。IPv6では通常プレフィックス長で範囲を示す |
| ネットワーク部分と端末を識別する部分を分ける | IPv4にもある考え方 |
| プライベートアドレスを使う | IPv4にもある。IPv6で初めて導入されたものではない |

IPv4のプライベートアドレスの範囲は、[IPv4のグローバルIP・プライベートIPの見分け方](/fe/ipv4-global-private-address/)で確認できます。

**アドレスを有効利用する工夫**と、**アドレスそのものを長くして空間を広げる変更**を分けるのがポイントです。サブネットマスクやプライベートアドレスという語だけでIPv6を選ばないようにします。

### 「64ビット」に引っ張られない

IPv6では、ネットワーク部分やインタフェース識別子を64ビットずつ扱う構成を目にすることがあります。

しかし、**IPv6アドレス全体の長さは128ビット**です。

問題文が「IPv6のIPアドレスは何ビットか」と聞いている場合は、128ビットを選びます。

## どんな場面で使う？

IPv4とIPv6は、どちらもネットワーク上で通信相手を識別し、パケットを届けるために使われます。

現在はIPv4とIPv6が併存しており、ネットワークやサービスによって利用状況が異なります。

### IPv6はなぜ速いといわれる？ PPPoEとIPoEの違い

IPv6を利用するだけで、インターネットの通信速度が必ず上がるわけではありません。IPのバージョンと、回線の接続方式は異なる観点です。

<p><strong>見るポイント：</strong>上段は通信に使うIPの規格、下段は回線を通じてネットワークに接続する方式です。上下の列が一対一で対応する図ではありません。</p>

<div class="fe-learning-demo" id="ipv4-ipv6-connection" aria-label="IPの規格と接続方式を区別する比較図">
  <div style="display:grid;gap:.65rem">
    <div style="border:1px solid #94a3b8;border-radius:.6rem;padding:.65rem;min-width:0">
      <p style="margin:0 0 .45rem"><strong>IPの規格</strong>：アドレス・パケットの仕様</p>
      <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.5rem;text-align:center">
        <div style="background:#dbeafe;color:#1e3a8a;border-radius:.4rem;padding:.5rem"><strong>IPv4</strong><br>32ビット</div>
        <div style="background:#ccfbf1;color:#134e4a;border-radius:.4rem;padding:.5rem"><strong>IPv6</strong><br>128ビット</div>
      </div>
    </div>
    <p style="text-align:center;margin:0;font-weight:700">規格と接続方式は別の観点</p>
    <div style="border:1px solid #94a3b8;border-radius:.6rem;padding:.65rem;min-width:0">
      <p style="margin:0 0 .45rem"><strong>接続方式</strong>：回線からの接続方法</p>
      <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.5rem;text-align:center">
        <div style="border:1px solid #94a3b8;border-radius:.4rem;padding:.5rem;overflow-wrap:anywhere"><strong>PPPoE</strong></div>
        <div style="border:1px solid #94a3b8;border-radius:.4rem;padding:.5rem;overflow-wrap:anywhere"><strong>IPoE</strong></div>
      </div>
    </div>
  </div>
</div>

- **PPPoE（PPP over Ethernet）**：イーサネット上でPPPを利用して接続する方式。日本の一部の光回線では網終端装置を経由します。
- **IPoE（IP over Ethernet）**：イーサネット上でIPを扱う方式。フレッツ光のIPv6 IPoE接続ではPPPoEの網終端装置を経由しないため、その設備の混雑を回避しやすい場合があります。

IPv6でもPPPoE接続は可能です。また、IPoEの利用でも回線や事業者の設備、通信先の混雑などによって実際の速度は変わります。「IPv6＝必ず高速」「IPv4＝必ず低速」とは判断しません。

接続方式の具体的な違いは、[JPNIC：IPv6におけるPPPoE方式とIPoE方式とは](https://www.nic.ad.jp/ja/newsletter/No70/0800.html)で確認できます。

### IPv4 over IPv6とは？ IPv4対応サービスとの共存

IPv6の通信だけでは、そのままIPv4にしか対応していないサービスと通信できません。両方の規格を利用するデュアルスタックや、IPv4パケットをIPv6パケットで包んで運ぶIPv4 over IPv6などが使われます。

<p><strong>見るポイント：</strong>包んだ後も内側のIPv4パケットはIPv4です。IPv6網を通過した後に取り出し、IPv4対応サービスへ届ける仕組みの一例です。</p>

<div class="fe-learning-demo" id="ipv4-over-ipv6-flow" aria-label="IPv4パケットをIPv6網で運ぶカプセル化の概念図">
  <div style="display:grid;gap:.35rem;text-align:center;max-width:30rem;margin:0 auto">
    <div style="border:1px solid #94a3b8;border-radius:.6rem;padding:.65rem"><strong>端末・対応ルータ</strong><div style="background:#dbeafe;color:#1e3a8a;border-radius:.35rem;margin:.4rem auto 0;padding:.4rem;max-width:14rem">IPv4パケット</div></div>
    <div aria-hidden="true" style="font-size:1.35rem;line-height:1.3">↓</div>
    <div style="border:2px solid #0d9488;border-radius:.6rem;padding:.65rem;background:#ccfbf1;color:#134e4a">
      <strong>IPv6ネットワーク</strong>
      <div style="border:1px solid #0d9488;border-radius:.4rem;margin:.5rem auto 0;padding:.5rem;max-width:20rem">
        <div>外側：IPv6パケット</div>
        <div style="background:#dbeafe;color:#1e3a8a;border-radius:.35rem;margin:.35rem 0 0;padding:.4rem">内側：IPv4パケット</div>
      </div>
    </div>
    <div aria-hidden="true" style="font-size:1.35rem;line-height:1.3">↓</div>
    <div style="border:1px solid #94a3b8;border-radius:.6rem;padding:.65rem"><strong>事業者側の装置でIPv4を取り出す</strong></div>
    <div aria-hidden="true" style="font-size:1.35rem;line-height:1.3">↓</div>
    <div style="background:#dbeafe;color:#1e3a8a;border-radius:.6rem;padding:.65rem"><strong>IPv4対応サービスへ</strong><div>IPv4パケット</div></div>
  </div>
  <p style="margin:.65rem 0 0">代表的なカプセル化の概念図です。アドレス変換など方式ごとの詳細は省略しています。</p>
</div>

実際にはDS-LiteやMAP-Eなどの方式があり、利用可否は契約サービスや対応機器によって異なります。[IPoE協議会：IPoEサービスについて](https://ipoe-c.jp/ipoe/)では、IPv6 IPoEとIPv4 over IPv6の関係が説明されています。

科目Aでは、IPのバージョン、接続方式、異なるIPの規格を共存させる技術を区別できるようにしましょう。

また、IPv6ではIPv4のARPをそのまま使うのではなく、近隣探索の仕組みが使われます。ARPとの関係は、[ARPとは？IPアドレスからMACアドレスを調べる仕組み](/fe/arp/)もあわせて確認すると理解しやすくなります。

## よくある誤解・混同

### IPv6はIPv4の2倍の長さ？

違います。

```text
IPv4 = 32ビット
IPv6 = 128ビット
```

なので、IPv6のアドレス長はIPv4の**4倍**です。

### IPv6は10進数で書く？

基本的には違います。

IPv6では16進数を使い、コロンで区切ります。

```text
IPv4
192.168.1.1

IPv6
2001:db8::1
```

### IPv6は必ず8ブロック全部を書く？

違います。

0が連続する部分などは省略表記を使えるため、短いIPv6アドレスもあります。

### IPv6ならARPを使う？

IPv4でIPアドレスからMACアドレスを調べる代表的な仕組みがARPです。

IPv6ではARPをそのまま使わず、近隣探索（Neighbor Discovery）の仕組みを利用します。

ネットワーク機器とIPアドレスの関係も整理したい場合は、[ルータ・リピータ・ブリッジ・スイッチングハブの違いとは？OSI参照モデルで見分ける方法](/fe/network-devices-router-repeater-bridge-switch/)も参考になります。

### IPv6なら自動的に暗号化される？

IPv6を使うだけで、通信が自動的に暗号化されるわけではありません。[IPsec](/fe/ipsec/)はIPv4でもIPv6でも使える仕組みであり、利用には適切な設定や鍵の管理が必要です。

IPv6ノード要件のRFC 8504では、IPsecのサポートは推奨（SHOULD）です。**サポートの要件と、実際の通信で暗号化を使っているかは別**に判断します。「IPv6だから必ず安全」とは考えません。

## 標準仕様で確認する

IPv6の基本仕様は、IETFのInternet Standardである **RFC 8200「Internet Protocol, Version 6 (IPv6) Specification」** で確認できます。

- [RFC 8200：Internet Protocol, Version 6 (IPv6) Specification](https://www.rfc-editor.org/info/rfc8200/)

RFC 8200では、IPv6がIPv4の後継として設計され、IPアドレスの大きさを **32ビットから128ビットへ拡張**したことが説明されています。

なお、IPv6アドレスの形式や表記規則そのものは、別の仕様であるRFC 4291で定義されています。

- [RFC 4291：IP Version 6 Addressing Architecture](https://www.rfc-editor.org/info/rfc4291/)

IPsecのサポート要件は、[RFC 8504：IPv6 Node Requirements（13.1節）](https://www.rfc-editor.org/rfc/rfc8504.html#section-13.1)で確認できます。

FE試験では、まず **IPv4＝32ビット、IPv6＝128ビット** を判断軸にし、IPv4にもある仕組みをIPv6だけの特徴として選ばないようにします。

## まとめ（試験直前用）

- IPv4は32ビット・10進数のドット区切り、IPv6は128ビット・16進数のコロン区切り
- 組合せ総数はIPv4が約43億通り、IPv6が約340澗通り。アドレス長は4倍だが、組合せ総数は2の96乗倍
- サブネットやプライベートアドレスはIPv4にもあり、IPv6だけの導入事項ではない
- IPv6の基本ヘッダーは40バイト。プレフィックス長とアドレス全体の長さも区別する
- IPv4・IPv6とPPPoE・IPoEは別の観点。IPv6を使うだけで高速化・暗号化されるわけではない

{% include fe_article_footer.html %}
