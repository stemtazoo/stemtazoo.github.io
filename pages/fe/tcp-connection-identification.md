---
layout: page
title: TCPコネクションを識別する4つの情報とは？MAC・IP・ポート番号の違い【基本情報技術者試験】
description: TCPコネクションを識別する送信元IPアドレス・送信元ポート番号・宛先IPアドレス・宛先ポート番号の4つを、MACアドレスとの違いとあわせてFE科目A向けに整理します。
permalink: /fe/tcp-connection-identification/
tags: [fe, fe-technology, network, tcp-ip]
fe_section: テクノロジ系
fe_subsection: ネットワーク
fe_order: 230
date: 2026-08-12
last_modified_at: 2026-12-07
---

## まず結論

TCPコネクションは、**送信元IPアドレス・送信元TCPポート番号・宛先IPアドレス・宛先TCPポート番号の4つの組合せ**で識別します。

```text
送信元IPアドレス
＋
送信元TCPポート番号
＋
宛先IPアドレス
＋
宛先TCPポート番号
↓
TCPコネクションを識別
```

この4つの組合せは、**4タプル（four-tuple）**と呼ばれます。

基本情報技術者試験では、次のように切り分けると判断しやすくなります。

```text
MACアドレス
→ TCPコネクションの識別には不要

IPアドレスが送信元・宛先の両方ある
＋
TCPポート番号が送信元・宛先の両方ある
→ TCPコネクションを識別できる
```

## 直感的な説明

TCP通信は、**「どのコンピュータの、どのアプリケーションから、どのコンピュータの、どのアプリケーションへ通信しているか」**を区別する必要があります。

```text
IPアドレス
→ どのホストか

ポート番号
→ そのホスト内のどのアプリケーションか
```

たとえば、1台のPCから同じWebサーバへ複数のTCP通信を行うことがあります。

```text
192.168.1.10:50001  →  203.0.113.10:443
192.168.1.10:50002  →  203.0.113.10:443
192.168.1.10:50003  →  203.0.113.10:443
```

宛先IPアドレスと宛先ポート番号は同じでも、送信元ポート番号が異なるため、別々のTCPコネクションとして区別できます。

つまり、宛先だけを見るのではなく、**送信元と宛先の両方を見る**ことがポイントです。

### 触って覚える：4タプルで通信を区別する

基準の通信Aと、比較する通信Bを見比べます。まず「送信元TCPポート番号」を50002に変えてみましょう。

見るポイント：宛先が同じでも、4つの情報のどれかが異なれば別のTCPコネクションとして区別できます。

<div id="fe-tcp-tuple-demo" class="tcp-demo">
  <p>各項目の選択欄が通信Bの値です。</p>
  <label class="tcp-demo-row"><span>送信元IPアドレス</span><span>基準：192.168.1.10</span><select data-tcp-field="0" disabled><option value="192.168.1.10">192.168.1.10</option><option value="192.168.1.20">192.168.1.20</option></select><span data-tcp-match>一致</span></label>
  <label class="tcp-demo-row"><span>送信元TCPポート番号</span><span>基準：50001</span><select data-tcp-field="1" disabled><option value="50001">50001</option><option value="50002">50002</option></select><span data-tcp-match>一致</span></label>
  <label class="tcp-demo-row"><span>宛先IPアドレス</span><span>基準：203.0.113.10</span><select data-tcp-field="2" disabled><option value="203.0.113.10">203.0.113.10</option><option value="203.0.113.20">203.0.113.20</option></select><span data-tcp-match>一致</span></label>
  <label class="tcp-demo-row"><span>宛先TCPポート番号</span><span>基準：443</span><select data-tcp-field="3" disabled><option value="443">443</option><option value="80">80</option></select><span data-tcp-match>一致</span></label>
  <p role="status" data-tcp-result>4項目が一致：同じTCPコネクションの識別情報です。</p>
  <button type="button" data-tcp-reset disabled>リセット</button>
  <noscript><p>操作にはJavaScriptが必要です。送信元ポートだけを50002に変えた通信は、基準とは別の接続として区別できます。</p></noscript>
</div>

<style>
.tcp-demo{border:1px solid #94a3b8;border-radius:8px;padding:1rem;margin:1rem 0 1.5rem}
.tcp-demo .tcp-demo-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:.35rem .65rem;align-items:center;padding:.65rem 0;border-bottom:1px solid #94a3b8}
.tcp-demo .tcp-demo-row>span:first-child{grid-column:1/-1;font-weight:600}
.tcp-demo select{width:100%;min-width:0;max-width:100%;min-height:44px;font:inherit;color:inherit;background:transparent;border:1px solid #94a3b8;border-radius:4px}
.tcp-demo option{color:#111;background:#fff}
.tcp-demo [data-tcp-match]{grid-column:1/-1;font-size:.9em}
.tcp-demo [data-tcp-changed="true"]{font-weight:700;text-decoration:underline}
.tcp-demo [data-tcp-result]{margin:1rem 0;font-weight:700}
.tcp-demo button{min-height:44px;padding:.4rem 1rem;font:inherit;cursor:pointer}
.tcp-demo :focus-visible{outline:2px solid #2563eb;outline-offset:2px}
@media(min-width:700px){.tcp-demo .tcp-demo-row{grid-template-columns:minmax(0,1.4fr) minmax(0,1fr) minmax(0,1fr) auto}.tcp-demo .tcp-demo-row>span:first-child,.tcp-demo [data-tcp-match]{grid-column:auto}}
</style>

<script>
(function () {
  "use strict";
  const root = document.getElementById("fe-tcp-tuple-demo");
  if (!root) return;
  const fields = Array.from(root.querySelectorAll("[data-tcp-field]"));
  const result = root.querySelector("[data-tcp-result]");
  const reset = root.querySelector("[data-tcp-reset]");
  function render() {
    const changed = [];
    fields.forEach(function (field) {
      const different = field.value !== field.options[0].value;
      const row = field.closest("label");
      const marker = row.querySelector("[data-tcp-match]");
      marker.textContent = different ? "不一致" : "一致";
      marker.setAttribute("data-tcp-changed", String(different));
      if (different) changed.push(row.firstElementChild.textContent);
    });
    result.textContent = changed.length
      ? "別のTCPコネクションとして区別できます。異なる項目：" + changed.join("・")
      : "4項目が一致：同じTCPコネクションの識別情報です。";
  }
  fields.forEach(function (field) {
    field.disabled = false;
    field.addEventListener("change", render);
  });
  reset.disabled = false;
  reset.addEventListener("click", function () {
    fields.forEach(function (field) { field.selectedIndex = 0; });
    render();
  });
  render();
})();
</script>

この教材は、同時に存在するTCP接続を同じ観測点・同じ方向で比較する例です。実際の往復通信では、返信時に送信元と宛先の組が入れ替わりますが、同じ接続です。接続終了後に同じ4タプルが再利用される場合もあります。

## 定義・仕組み

### IPアドレスの役割

IPアドレスは、ネットワーク上のホストを識別するために使います。

```text
送信元IPアドレス
→ どのホストから送られたか

宛先IPアドレス
→ どのホストへ届けるか
```

IPアドレスだけでは、同じホスト上で動いている複数のアプリケーションを区別できません。

### TCPポート番号の役割

TCPポート番号は、ホスト内の通信先となるアプリケーションやプロセスを区別するために使います。

```text
IPアドレス
→ 建物を特定するイメージ

ポート番号
→ 建物の中の部屋を特定するイメージ
```

そのため、TCPコネクションを識別するには、IPアドレスとポート番号の両方が必要です。

### 送信元と宛先の両方が必要

TCPでは、同じサーバの同じサービスへ複数のクライアントが同時に接続できます。

また、同じクライアントから同じサーバへ複数のコネクションを確立することもできます。

そのため、次の4つを組み合わせて区別します。

| 情報 | 役割 |
|---|---|
| 送信元IPアドレス | 送信側のホストを識別 |
| 送信元TCPポート番号 | 送信側の通信を識別 |
| 宛先IPアドレス | 受信側のホストを識別 |
| 宛先TCPポート番号 | 受信側のサービスや通信を識別 |

### MACアドレスはなぜ含まれない？

MACアドレスは、主に**同一リンク上でフレームを届けるための情報**です。

ルータを越える通信では、リンクごとにフレームが作り直されるため、送信元MACアドレスと宛先MACアドレスは途中で変わります。

```text
PC
↓  MACアドレスA・B
ルータ
↓  MACアドレスC・D
ルータ
↓  MACアドレスE・F
Webサーバ
```

一方、TCPコネクションを識別する4つの情報は、TCP/IP通信の端点を表します。NATなどによるアドレスやポート番号の変換がない通常のルータ転送では、これらの値は変わりません。

経路上でIPアドレスとMACアドレスがどう変わるかは、[IPアドレスとMACアドレスの違い](/fe/ip-mac-address-routing/)で詳しく確認できます。

したがって、**MACアドレスはTCPコネクションを識別する情報には含めません**。

MACアドレスとIPアドレスをネットワーク機器の役割とあわせて整理したい場合は、[ルータ・ブリッジ・リピータ・ゲートウェイの違い](/fe/router-bridge-repeater-gateway/)も確認しておくと理解しやすくなります。

## 科目Aでどう出る？

科目Aでは、MACアドレス・IPアドレス・ポート番号のうち、TCPコネクションの識別に必要な情報を選ばせる問題が出ます。

### 試験中の判断手順

```text
1. MACアドレスが必要とされていないか確認
2. 送信元IPと宛先IPがあるか確認
3. 送信元ポートと宛先ポートがあるか確認
```

次の4つがそろっていれば、TCPコネクションを識別できます。

```text
送信元IP
送信元ポート
宛先IP
宛先ポート
```

### 選択肢を切る判断表

| 選択肢の特徴 | 判断 |
|---|---|
| MACアドレスまで必須としている | TCPコネクション識別には不要 |
| 宛先IPだけ | 送信元を区別できない |
| 送信元・宛先IPだけ | 同じホスト内の複数通信を区別できない |
| IPは両側あるがポートが片側だけ | 情報不足 |
| 送信元・宛先のIPとポートが全てある | 正解候補 |

### 「IPアドレス＋ポート番号」という選択肢の読み方

問題によっては、4つの値をすべて列挙せず、「TCPコネクションを識別するために必要な**情報の種類**」を問うことがあります。

その場合は、

```text
必要な情報の種類
IPアドレス ＋ ポート番号
        ↓
実際の1本のTCPコネクション
送信元IP ＋ 送信元ポート ＋ 宛先IP ＋ 宛先ポート
```

と読み分けます。

つまり、選択肢が「IPアドレス、ポート番号」なら、**IPとポートの組合せが必要**という意味です。「2項目だけでTCPコネクションを一意に識別する」と覚えないようにします。

<div class="tcp-four-tuple" aria-label="TCPコネクションを識別する4タプル">
  <div class="tcp-endpoint"><strong>送信元</strong><span>IPアドレス</span><span>ポート番号</span></div>
  <div class="tcp-link">TCPコネクション<br>⇄</div>
  <div class="tcp-endpoint"><strong>宛先</strong><span>IPアドレス</span><span>ポート番号</span></div>
</div>

### 「宛先だけ分かればよい」に注意

パケットを宛先へ届けることと、TCPコネクションを識別することは別です。

```text
パケットを宛先ホストへ届ける
→ 宛先IPアドレスが重要

TCPコネクションを区別する
→ 送信元・宛先のIPとポートが必要
```

問題文が「TCPのコネクションを識別する」と聞いている場合は、**4タプル**を思い出します。

## どんな場面で使う？

TCPでは、Web閲覧、メール、ファイル転送など、多数の通信を同時に扱います。

たとえばWebサーバでは、多数の利用者が同じTCPポート443へ接続します。

```text
利用者A:51001 → Webサーバ:443
利用者B:52001 → Webサーバ:443
利用者C:53001 → Webサーバ:443
```

宛先ポートが同じでも、送信元IPアドレスや送信元ポート番号が異なるため、それぞれ別のTCPコネクションとして管理できます。

この仕組みによって、サーバは多数の通信を同時に区別して処理できます。

## よくある誤解・混同

### MACアドレスも通信相手を表すので必要

TCPコネクションの識別には不要です。

MACアドレスはデータリンク層で使われ、ルータを越えるたびに通信区間に応じた値へ変わります。

```text
MACアドレス
→ 近くの通信区間で使う

IPアドレス
→ ネットワーク上のホストを識別

ポート番号
→ ホスト内のアプリケーションを識別
```

### IPアドレスが2つあれば通信を一意に識別できる

同じ2台のホスト間でも複数のTCP通信を同時に行えるため、IPアドレスだけでは不足します。

ポート番号まで含めて区別します。

### 宛先ポート番号だけ分かればよい

同じサービスへ複数のクライアントが接続できるため、宛先ポート番号だけでは区別できません。

送信元側のIPアドレスとポート番号も必要です。

### ポート番号はコンピュータそのものを識別する番号

誤りです。

```text
IPアドレス
→ ホスト

ポート番号
→ ホスト内の通信先
```

この役割の違いを押さえます。

<style>
.tcp-four-tuple{display:flex;align-items:center;justify-content:center;gap:1rem;margin:1.5rem 0}
.tcp-endpoint{min-width:150px;text-align:center;border:1px solid #bbb;border-radius:8px;overflow:hidden}
.tcp-endpoint strong,.tcp-endpoint span{display:block;padding:.55rem}
.tcp-endpoint strong{background:#f3f3f3}
.tcp-endpoint span+span{border-top:1px solid #ddd}
.tcp-link{text-align:center;font-weight:700}
@media(max-width:560px){.tcp-four-tuple{flex-direction:column}.tcp-link{padding:.25rem 0}}
</style>

## 標準仕様で確認する

TCPの現在の基本仕様は、IETFの **RFC 9293「Transmission Control Protocol (TCP)」** で確認できます。

- [RFC 9293：Transmission Control Protocol (TCP)](https://www.rfc-editor.org/info/rfc9293)

RFC 9293は従来のRFC 793を置き換えた現在のTCP仕様です。TCPでは接続の両端をIPアドレスとポート番号で表すため、FE試験では次の4つを組み合わせて通信を識別すると整理できます。

```text
送信元IPアドレス
送信元ポート番号
宛先IPアドレス
宛先ポート番号
```

古いRFC番号ではなく、**IPアドレス＋ポート番号で通信の端点を識別する**という仕組みを押さえることが重要です。

## まとめ（試験直前用）

- TCPコネクションは4つの情報の組合せで識別する
- 送信元IP・送信元ポート・宛先IP・宛先ポートの4つが必要
- IPアドレスはホスト、ポート番号はホスト内の通信先を識別する
- MACアドレスはTCPコネクション識別には使わない
- MACアドレスはルータを越える通信では区間ごとに変わる
- 「TCPコネクションを識別」と出たら4タプルを思い出す

> **送信元IP＋送信元ポート＋宛先IP＋宛先ポート = TCPコネクション。**

{% include fe_article_footer.html %}
