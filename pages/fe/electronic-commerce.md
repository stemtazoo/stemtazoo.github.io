---
layout: page
title: ECとは？BtoB・BtoC・CtoCの違いと見分け方【基本情報技術者試験】
description: ECのBtoB・BtoC・CtoCは取引主体、逆オークションは価格決定方式、バーチャルモールは取引の場に着目する用語です。通常のオークションと逆オークションで条件を提示する側と競争する側の違いを整理し、eマーケットプレイス・O2O・SCM・EDIとの区別もFE科目A向けに解説します。
permalink: /fe/electronic-commerce/
tags: [fe, fe-strategy, business-strategy]
fe_section: ストラテジ系
fe_subsection: 経営戦略・業務システム
fe_order: 51
date: 2026-07-27
last_modified_at: 2026-12-07
---

## まず結論

EC（Electronic Commerce：電子商取引）とは、**インターネットなどの電子的なネットワークを利用して、商品やサービスの取引を行うこと**です。

基本情報技術者試験では、次のように判断すると選択肢を切りやすくなります。

```text
ネットワークを利用する
＋
商品・サービスを取引する
→ EC
```

代表的な取引形態は、次の3つです。

<table id="ec-table-1" class="study-comparison study-comparison--stack" role="table" aria-label="分類・取引する当事者・代表例">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="ec-table-1-col-0">分類</th><th scope="col" role="columnheader" id="ec-table-1-col-1">取引する当事者</th><th scope="col" role="columnheader" id="ec-table-1-col-2">代表例</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-1-row-0" headers="ec-table-1-col-0">BtoB</th>
      <td role="cell" headers="ec-table-1-row-0 ec-table-1-col-1"><span class="study-comparison__label" aria-hidden="true">取引する当事者</span>企業と企業</td>
      <td role="cell" headers="ec-table-1-row-0 ec-table-1-col-2"><span class="study-comparison__label" aria-hidden="true">代表例</span>部品の電子発注、Web-EDI</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-1-row-1" headers="ec-table-1-col-0">BtoC</th>
      <td role="cell" headers="ec-table-1-row-1 ec-table-1-col-1"><span class="study-comparison__label" aria-hidden="true">取引する当事者</span>企業と消費者</td>
      <td role="cell" headers="ec-table-1-row-1 ec-table-1-col-2"><span class="study-comparison__label" aria-hidden="true">代表例</span>ネットショップ、バーチャルモール</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-1-row-2" headers="ec-table-1-col-0">CtoC</th>
      <td role="cell" headers="ec-table-1-row-2 ec-table-1-col-1"><span class="study-comparison__label" aria-hidden="true">取引する当事者</span>消費者と消費者</td>
      <td role="cell" headers="ec-table-1-row-2 ec-table-1-col-2"><span class="study-comparison__label" aria-hidden="true">代表例</span>フリマアプリ、ネットオークション</td>
    </tr>
  </tbody>
</table>

単にITを利用するだけではなく、**商取引そのものを電子的に行っているか**を見るのがポイントです。

ECの関連用語は、**誰が取引するか・どう価格を決めるか・どこで取引するか**を分けて判断します。買い手が購入条件を提示し、売り手が価格などを競う方式は逆オークションです。

## 直感的な説明

ECは、店舗や紙の注文書だけに頼らず、ネットワーク上で売買を行う仕組みです。

例えば、次のような取引がECに当たります。

- 企業がWebサイトで商品を販売する
- 企業同士がネットワーク経由で部品を発注する
- 個人同士がフリマアプリで商品を売買する

一方、会社のWebサイトで商品情報を閲覧しただけでは、必ずしもECとはいえません。

```text
情報を見るだけ
→ ECとは限らない

注文・契約・決済などを行う
→ EC
```

ECでは、誰と誰が取引するかによって、BtoB・BtoC・CtoCなどに分類されます。

## 定義・仕組み

ECは、Electronic Commerce の略です。

```text
Electronic
→ 電子的な

Commerce
→ 商取引
```

### BtoB

BtoBは、Business to Business の略で、企業同士の取引です。

```text
企業
↓
企業
```

例えば、メーカーが部品会社へ材料を発注する取引などが当てはまります。

Web-EDIのように、企業間で注文書や請求書などの取引データを交換する仕組みも、BtoBと関係します。

### BtoC

BtoCは、Business to Consumer の略で、企業と消費者の取引です。

```text
企業
↓
消費者
```

企業が運営するネットショップや動画配信サービス、複数の電子店舗が集まる**バーチャルモール**などが代表例です。

### CtoC

CtoCは、Consumer to Consumer の略で、消費者同士の取引です。

```text
消費者
↓
消費者
```

フリマアプリやネットオークションなどが代表例です。

CtoCでは取引相手を直接よく知らない場合があるため、代金の受渡しを第三者が仲介する**エスクローサービス**が使われることがあります。

[エスクローサービスとは？第三者が代金を預かる決済の仕組み]({{ '/fe/escrow-service/' | relative_url }})


### オークションと逆オークション

一般的な競り上げ式オークションでは、売り手が商品を出品し、買い手が購入価格を競います。**逆オークション（リバースオークション、reverse auction）**では、買い手が購入したい商品・数量・納期などの条件を提示し、売り手が供給価格などを競います。

例えば、同じ条件の品物について3人が価格を提示する場合を考えます。

<figure style="max-width:420px;margin:1em auto;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 330" role="img" aria-labelledby="ec-auction-title ec-auction-desc" style="width:100%;height:auto;display:block;">
<title id="ec-auction-title">通常のオークションと逆オークション</title>
<desc id="ec-auction-desc">通常は売り手が出品し買い手が競い、最高値が有利。逆方式では買い手が条件を提示し売り手が競い、最低値が有利。価格のみで選ぶ場合の例。</desc>
<defs><marker id="ec-arrow" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 Z" fill="#64748b"/></marker></defs>
<g font-size="13" text-anchor="middle" fill="#1e293b">
<rect x="2" y="2" width="316" height="157" rx="9" fill="#f1f5f9" stroke="#94a3b8"/>
<text x="160" y="21" font-weight="bold">通常のオークション（競り上げ）</text>
<rect x="101" y="31" width="118" height="35" rx="5" fill="#dbeafe" stroke="#2563eb"/>
<text x="160" y="53">売り手：出品</text>
<g stroke="#64748b" fill="none" marker-end="url(#ec-arrow)"><path d="M52 97 L120 68"/><path d="M160 97 V68"/><path d="M268 97 L200 68"/></g>
<rect x="8" y="99" width="88" height="38" rx="5" fill="#ccfbf1" stroke="#0f766e"/><rect x="116" y="99" width="88" height="38" rx="5" fill="#ccfbf1" stroke="#0f766e"/><rect x="224" y="99" width="88" height="38" rx="5" fill="#ccfbf1" stroke="#0f766e" stroke-width="2.5"/>
<text x="52" y="114">買い手A</text><text x="52" y="129">8,000円</text><text x="160" y="114">買い手B</text><text x="160" y="129">9,000円</text><text x="268" y="114">買い手C</text><text x="268" y="129">10,000円</text>
<text x="160" y="151" font-weight="bold">最高値：Cが有利</text>
<rect x="2" y="171" width="316" height="157" rx="9" fill="#f1f5f9" stroke="#94a3b8"/>
<text x="160" y="190" font-weight="bold">逆オークション</text>
<rect x="81" y="200" width="158" height="35" rx="5" fill="#ccfbf1" stroke="#0f766e"/>
<text x="160" y="222">買い手：購入条件提示</text>
<g stroke="#64748b" fill="none" marker-end="url(#ec-arrow)"><path d="M52 266 L120 237"/><path d="M160 266 V237"/><path d="M268 266 L200 237"/></g>
<rect x="8" y="268" width="88" height="38" rx="5" fill="#dbeafe" stroke="#2563eb" stroke-width="2.5"/><rect x="116" y="268" width="88" height="38" rx="5" fill="#dbeafe" stroke="#2563eb"/><rect x="224" y="268" width="88" height="38" rx="5" fill="#dbeafe" stroke="#2563eb"/>
<text x="52" y="283">売り手A</text><text x="52" y="298">8,000円</text><text x="160" y="283">売り手B</text><text x="160" y="298">9,000円</text><text x="268" y="283">売り手C</text><text x="268" y="298">10,000円</text>
<text x="160" y="320" font-weight="bold">最低値：Aが有利</text>
</g></svg>
<figcaption>矢印は価格の提示方向。価格のみで比較する場合の例です。</figcaption>
</figure>

実際の逆オークションでは、品質や納期などの条件も満たす必要があり、最低価格だけで必ず契約が成立するわけではありません。

### 触って覚える：価格決定方式の違い

まず「取引方式」を切り替え、青の売り手と緑の買い手が入れ替わる様子を確認しましょう。価格スライダーを動かすと、有利な参加者も変わります。価格だけで選ぶモデルです。

<div data-ec-auction-demo hidden data-ec-mode="normal" class="ec-auction-demo">
<label for="ec-auction-mode">取引方式</label>
<select id="ec-auction-mode">
<option value="normal">通常のオークション</option>
<option value="reverse">逆オークション</option>
</select>
<div class="ec-auction-party" data-ec-offer-box data-ec-party="seller">
<span class="ec-auction-party-caption">条件を提示する側（1人）</span>
<strong data-ec-offer-role>売り手</strong>
<span data-ec-condition>商品を出品する</span>
</div>
<div class="ec-auction-direction" aria-hidden="true">↑ 価格を提示</div>
<div class="ec-auction-party" data-ec-bid-box data-ec-party="buyer">
<span class="ec-auction-party-caption">価格を競う側（3人）</span>
<strong data-ec-bid-role>買い手</strong>
<span data-ec-bid-text>高い購入価格を競う</span>
<div class="ec-auction-participant" data-ec-participant><label for="ec-auction-A"><strong><span data-ec-role>買い手</span>A</strong>：<output for="ec-auction-A" data-ec-value>8,000円</output><span data-ec-winner hidden>（有利）</span></label><input id="ec-auction-A" type="range" min="5000" max="15000" step="500" value="8000"></div>
<div class="ec-auction-participant" data-ec-participant><label for="ec-auction-B"><strong><span data-ec-role>買い手</span>B</strong>：<output for="ec-auction-B" data-ec-value>9,000円</output><span data-ec-winner hidden>（有利）</span></label><input id="ec-auction-B" type="range" min="5000" max="15000" step="500" value="9000"></div>
<div class="ec-auction-participant" data-ec-participant><label for="ec-auction-C"><strong><span data-ec-role>買い手</span>C</strong>：<output for="ec-auction-C" data-ec-value>10,000円</output><span data-ec-winner hidden>（有利）</span></label><input id="ec-auction-C" type="range" min="5000" max="15000" step="500" value="10000"></div>
</div>
<p data-ec-result role="status" aria-live="polite"></p>
<button type="button" data-ec-reset>初期状態に戻す</button>
</div>
<link rel="stylesheet" href="{{ '/assets/css/fe-ec-auction-visualizer.css' | relative_url }}">
<script src="{{ '/assets/js/fe-ec-auction-visualizer.js' | relative_url }}" defer></script>

### eマーケットプレイスとバーチャルモールの関係

**eマーケットプレイス（electronic marketplace）は、インターネット上で複数の売り手と買い手が出会い、商品・サービスなどを取引するための電子的な市場**です。

例えば、複数の部品メーカーと購入企業が参加する企業間の取引サイトを考えます。

~~~text
売り手：部品メーカーA・B・C
             ↓ 出品・条件提示
    eマーケットプレイス
             ↑ 検索・発注
買い手：製造会社X・Y
~~~

市場の運営者が売り手と買い手を結び付け、商品検索や発注、決済などの仕組みを提供する場合があります。**「直接取引」は、必ずしもプラットフォーム運営者の支援が一切ないという意味ではありません。**

**バーチャルモール（ECモール）**は、複数の電子店舗が集まったオンライン上の商業施設をイメージすると分かりやすい用語です。eマーケットプレイスと重なる仕組みですが、FEでは次の点を区別します。

<table id="ec-table-2" class="study-comparison study-comparison--pair" role="table" aria-label="観点・eマーケットプレイス・バーチャルモール">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="ec-table-2-col-0">観点</th><th scope="col" role="columnheader" id="ec-table-2-col-1">eマーケットプレイス</th><th scope="col" role="columnheader" id="ec-table-2-col-2">バーチャルモール</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-2-row-0" headers="ec-table-2-col-0">着目点</th>
      <td role="cell" headers="ec-table-2-row-0 ec-table-2-col-1"><span class="study-comparison__label" aria-hidden="true">eマーケットプレイス</span>多くの売り手・買い手が取引する<strong>市場</strong></td>
      <td role="cell" headers="ec-table-2-row-0 ec-table-2-col-2"><span class="study-comparison__label" aria-hidden="true">バーチャルモール</span>複数のオンライン店舗が集まる<strong>商業施設</strong></td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-2-row-1" headers="ec-table-2-col-0">取引形態の例</th>
      <td role="cell" headers="ec-table-2-row-1 ec-table-2-col-1"><span class="study-comparison__label" aria-hidden="true">eマーケットプレイス</span>BtoB・BtoC・CtoCなど</td>
      <td role="cell" headers="ec-table-2-row-1 ec-table-2-col-2"><span class="study-comparison__label" aria-hidden="true">バーチャルモール</span>消費者向けBtoCの例が多い</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-2-row-2" headers="ec-table-2-col-0">具体例</th>
      <td role="cell" headers="ec-table-2-row-2 ec-table-2-col-1"><span class="study-comparison__label" aria-hidden="true">eマーケットプレイス</span>部品の企業間取引市場</td>
      <td role="cell" headers="ec-table-2-row-2 ec-table-2-col-2"><span class="study-comparison__label" aria-hidden="true">バーチャルモール</span>複数の小売店が出店するECモール</td>
    </tr>
  </tbody>
</table>

ここで重要なのは、**BtoB・BtoC・CtoCは「誰と誰が取引するか」の分類で、eマーケットプレイスは「どのような場所・仕組みで取引するか」の説明**だということです。eマーケットプレイス＝必ずBtoB、と決め付けないようにしましょう。

このテーマは、基本情報技術者試験の「ビジネスインダストリ」や「経営戦略」と関係します。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)から確認できます。

### BtoB・BtoC・CtoC以外の取引形態

ECでは「**誰から誰へ**」で取引の種類を判断します。

<table id="ec-table-3" class="study-comparison study-comparison--stack" role="table" aria-label="分類・取引主体・例">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="ec-table-3-col-0">分類</th><th scope="col" role="columnheader" id="ec-table-3-col-1">取引主体</th><th scope="col" role="columnheader" id="ec-table-3-col-2">例</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-3-row-0" headers="ec-table-3-col-0">GtoC</th>
      <td role="cell" headers="ec-table-3-row-0 ec-table-3-col-1"><span class="study-comparison__label" aria-hidden="true">取引主体</span>行政機関から個人</td>
      <td role="cell" headers="ec-table-3-row-0 ec-table-3-col-2"><span class="study-comparison__label" aria-hidden="true">例</span>行政による個人向けサービス提供</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-3-row-1" headers="ec-table-3-col-0">GtoB</th>
      <td role="cell" headers="ec-table-3-row-1 ec-table-3-col-1"><span class="study-comparison__label" aria-hidden="true">取引主体</span>行政機関から企業</td>
      <td role="cell" headers="ec-table-3-row-1 ec-table-3-col-2"><span class="study-comparison__label" aria-hidden="true">例</span>行政による企業向けオンライン手続</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-3-row-2" headers="ec-table-3-col-0">CtoG</th>
      <td role="cell" headers="ec-table-3-row-2 ec-table-3-col-1"><span class="study-comparison__label" aria-hidden="true">取引主体</span>個人から行政機関</td>
      <td role="cell" headers="ec-table-3-row-2 ec-table-3-col-2"><span class="study-comparison__label" aria-hidden="true">例</span>個人による電子申請</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-3-row-3" headers="ec-table-3-col-0">BtoG</th>
      <td role="cell" headers="ec-table-3-row-3 ec-table-3-col-1"><span class="study-comparison__label" aria-hidden="true">取引主体</span>企業から行政機関</td>
      <td role="cell" headers="ec-table-3-row-3 ec-table-3-col-2"><span class="study-comparison__label" aria-hidden="true">例</span>企業による電子入札への参加</td>
    </tr>
  </tbody>
</table>

行政との電子的な手続は広い意味で電子政府・電子行政に関わりますが、**すべてが商取引（EC）に当たるわけではありません**。GtoCなどは取引・サービス提供の関係者を区別する分類として覚えます。行政サービスは[電子行政サービスの記事](/fe/e-government-digital-services/)で確認してください。

### オムニチャネル・ショールーミング・ロングテール

<table id="ec-table-4" class="study-comparison study-comparison--stack" role="table" aria-label="用語・見分けるポイント">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="ec-table-4-col-0">用語</th><th scope="col" role="columnheader" id="ec-table-4-col-1">見分けるポイント</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-4-row-0" headers="ec-table-4-col-0">オムニチャネル</th>
      <td role="cell" headers="ec-table-4-row-0 ec-table-4-col-1"><span class="study-comparison__label" aria-hidden="true">見分けるポイント</span>実店舗・ECサイト・アプリなど複数の販売接点を連携し、一貫した購買体験を提供</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-4-row-1" headers="ec-table-4-col-0">ショールーミング</th>
      <td role="cell" headers="ec-table-4-row-1 ec-table-4-col-1"><span class="study-comparison__label" aria-hidden="true">見分けるポイント</span>実店舗で商品を確認し、オンラインなど別の販路で購入する行動</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-4-row-2" headers="ec-table-4-col-0">ロングテール</th>
      <td role="cell" headers="ec-table-4-row-2 ec-table-4-col-1"><span class="study-comparison__label" aria-hidden="true">見分けるポイント</span>個々の売上は小さい商品でも、多数の品目を合計すると一定の売上を生み得るという考え方</td>
    </tr>
  </tbody>
</table>

**オムニチャネルは事業者側の販売接点の連携、ショールーミングは消費者側の購買行動**です。同じ意味ではありません。

例えば、店舗で在庫を確認した商品をアプリから購入し、別の店舗で受け取れる仕組みはオムニチャネルの例です。一方、店舗で試した商品を別のネットショップで安く買う行動はショールーミングです。

ロングテールも「必ず売れ筋商品をなくす」という意味ではありません。商品群全体の売上構成を考える際の概念です。

## 科目Aでどう出る？

科目Aでは、仕組みが支援する対象を見分けます。

<table id="ec-table-5" class="study-comparison study-comparison--stack" role="table" aria-label="判断軸・着目する用語">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="ec-table-5-col-0">判断軸</th><th scope="col" role="columnheader" id="ec-table-5-col-1">着目する用語</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-5-row-0" headers="ec-table-5-col-0">誰と誰が取引するか</th>
      <td role="cell" headers="ec-table-5-row-0 ec-table-5-col-1"><span class="study-comparison__label" aria-hidden="true">着目する用語</span>BtoB・BtoC・CtoC・GtoCなど</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-5-row-1" headers="ec-table-5-col-0">どう価格を決めるか</th>
      <td role="cell" headers="ec-table-5-row-1 ec-table-5-col-1"><span class="study-comparison__label" aria-hidden="true">着目する用語</span>オークション・逆オークション</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-5-row-2" headers="ec-table-5-col-0">どこで取引するか</th>
      <td role="cell" headers="ec-table-5-row-2 ec-table-5-col-1"><span class="study-comparison__label" aria-hidden="true">着目する用語</span>eマーケットプレイス・バーチャルモール</td>
    </tr>
  </tbody>
</table>

例えば、製造会社が部品の購入条件を提示し、複数の部品メーカーが価格を競う場合、取引主体はBtoB、価格決定方式は逆オークションです。両者は排他的な分類ではありません。

<table id="ec-table-6" class="study-comparison study-comparison--stack" role="table" aria-label="問題文の中心・選ぶ用語">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="ec-table-6-col-0">問題文の中心</th><th scope="col" role="columnheader" id="ec-table-6-col-1">選ぶ用語</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-6-row-0" headers="ec-table-6-col-0">電子的ネットワーク上で商取引そのものを行う</th>
      <td role="cell" headers="ec-table-6-row-0 ec-table-6-col-1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>EC</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-6-row-1" headers="ec-table-6-col-0">買い手が購入条件を提示し、売り手が価格などを競う</th>
      <td role="cell" headers="ec-table-6-row-1 ec-table-6-col-1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>逆オークション</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-6-row-2" headers="ec-table-6-col-0">多数の売り手と買い手がインターネット上の市場で取引する</th>
      <td role="cell" headers="ec-table-6-row-2 ec-table-6-col-1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>eマーケットプレイス</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-6-row-3" headers="ec-table-6-col-0">Webの施策から実店舗への来店・購買を促す</th>
      <td role="cell" headers="ec-table-6-row-3 ec-table-6-col-1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>O2O</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-6-row-4" headers="ec-table-6-col-0">調達・製造・在庫・物流などを一連の流れで最適化する</th>
      <td role="cell" headers="ec-table-6-row-4 ec-table-6-col-1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>SCM</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-6-row-5" headers="ec-table-6-col-0">企業間で注文書・請求書などの取引データを交換する</th>
      <td role="cell" headers="ec-table-6-row-5 ec-table-6-col-1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>EDI</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-6-row-6" headers="ec-table-6-col-0">営業担当者の活動を支援する</th>
      <td role="cell" headers="ec-table-6-row-6 ec-table-6-col-1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>SFA</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-6-row-7" headers="ec-table-6-col-0">人・物・金などの経営資源を全社で統合する</th>
      <td role="cell" headers="ec-table-6-row-7 ec-table-6-col-1"><span class="study-comparison__label" aria-hidden="true">選ぶ用語</span>ERP</td>
    </tr>
  </tbody>
</table>

単に業務でネットワークを使うだけではECとは限りません。商品やサービスの売買という**商取引そのもの**が行われているかを確認します。

### eマーケットプレイス・O2O・SCM・EDIを見分ける

同じ「電子的な取引・ビジネス」の周辺用語でも、着目する対象が違います。

<table id="ec-table-7" class="study-comparison study-comparison--stack" role="table" aria-label="用語・主な目的・判断の合図">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="ec-table-7-col-0">用語</th><th scope="col" role="columnheader" id="ec-table-7-col-1">主な目的</th><th scope="col" role="columnheader" id="ec-table-7-col-2">判断の合図</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-7-row-0" headers="ec-table-7-col-0"><strong>eマーケットプレイス</strong></th>
      <td role="cell" headers="ec-table-7-row-0 ec-table-7-col-1"><span class="study-comparison__label" aria-hidden="true">主な目的</span>売り手と買い手が取引する場を提供</td>
      <td role="cell" headers="ec-table-7-row-0 ec-table-7-col-2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>多数の売り手・買い手、インターネット上の市場</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-7-row-1" headers="ec-table-7-col-0">O2O（Online to Offline）</th>
      <td role="cell" headers="ec-table-7-row-1 ec-table-7-col-1"><span class="study-comparison__label" aria-hidden="true">主な目的</span>オンラインから実店舗への来店・購買につなぐ</td>
      <td role="cell" headers="ec-table-7-row-1 ec-table-7-col-2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>ネットのクーポン、店舗への誘導</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-7-row-2" headers="ec-table-7-col-0">SCM（Supply Chain Management）</th>
      <td role="cell" headers="ec-table-7-row-2 ec-table-7-col-1"><span class="study-comparison__label" aria-hidden="true">主な目的</span>調達から生産・在庫・物流までの全体最適</td>
      <td role="cell" headers="ec-table-7-row-2 ec-table-7-col-2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>原材料・生産・在庫・物流の連携</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-7-row-3" headers="ec-table-7-col-0">EDI（Electronic Data Interchange）</th>
      <td role="cell" headers="ec-table-7-row-3 ec-table-7-col-1"><span class="study-comparison__label" aria-hidden="true">主な目的</span>企業間の取引データを電子的に交換</td>
      <td role="cell" headers="ec-table-7-row-3 ec-table-7-col-2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>受発注・請求データ、標準化した形式</td>
    </tr>
  </tbody>
</table>

例えば、**インターネット上に市場を開いて複数企業が部品を売買**するならeマーケットプレイス、**Web広告から店舗へ誘導**するならO2Oです。取引に関わる原材料調達から配送までを最適化するのはSCM、注文データを企業間で決められた形式で交換するのはEDIです。

詳しくは[SCMの記事](/fe/scm/)と[EDIの記事](/fe/edi/)を参照してください。

### BtoB・BtoC・CtoCは「誰から誰へ？」で判断する

ECの取引形態を問う問題では、サービス名を先に覚えるより、**誰が売り手で、誰が買い手か**を確認します。

```text
企業 → 企業
→ BtoB

企業 → 消費者
→ BtoC

消費者 → 消費者
→ CtoC
```

例えば、複数の電子店舗が集まり、一般消費者に商品を販売するWebサイトは、企業から消費者への取引なので **BtoC** に当たります。

このようなサイトは、**バーチャルモール**やECモールなどと呼ばれます。

```text
電子店舗
↓
一般消費者に販売
↓
BtoC
```

### 選択肢の用語が知らなくても切れることがある

ECの問題では、BtoCとは直接関係しない用語が選択肢に混ざることがあります。

<table id="ec-table-8" class="study-comparison study-comparison--stack" role="table" aria-label="用語・見るポイント">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="ec-table-8-col-0">用語</th><th scope="col" role="columnheader" id="ec-table-8-col-1">見るポイント</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-8-row-0" headers="ec-table-8-col-0">バーチャルモール</th>
      <td role="cell" headers="ec-table-8-row-0 ec-table-8-col-1"><span class="study-comparison__label" aria-hidden="true">見るポイント</span>複数の電子店舗が集まるECサイト</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-8-row-1" headers="ec-table-8-col-0">Web-EDI</th>
      <td role="cell" headers="ec-table-8-row-1 ec-table-8-col-1"><span class="study-comparison__label" aria-hidden="true">見るポイント</span>Web技術を使った企業間のデータ交換</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-8-row-2" headers="ec-table-8-col-0">バーチャルカンパニー</th>
      <td role="cell" headers="ec-table-8-row-2 ec-table-8-col-1"><span class="study-comparison__label" aria-hidden="true">見るポイント</span>ネットワークを活用して企業などが連携する形態</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-8-row-3" headers="ec-table-8-col-0">CALS</th>
      <td role="cell" headers="ec-table-8-row-3 ec-table-8-col-1"><span class="study-comparison__label" aria-hidden="true">見るポイント</span>製品・技術情報などを電子化して共有・活用する考え方</td>
    </tr>
  </tbody>
</table>

試験では、

```text
一般消費者に商品を販売
↓
企業 → 消費者
↓
BtoC
↓
バーチャルモール
```

という順で考えると判断しやすくなります。

用語名を丸暗記するより、**「誰から誰への取引か？」を先に決める**のがポイントです。

## どんな場面で使う？

ECは、商品やサービスの販売、発注、契約、決済などをネットワーク上で行う場面で使われます。

代表的な例は次のとおりです。

```text
企業間の電子発注
オンラインショップ
バーチャルモール
オンライン予約
電子チケット販売
フリマアプリ
ネットオークション
```

基本情報技術者試験では、ECそのものの定義だけでなく、似た用語との切り分けも問われます。

<table id="ec-table-9" class="study-comparison study-comparison--stack" role="table" aria-label="用語・何をするものか・判断の合図">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="ec-table-9-col-0">用語</th><th scope="col" role="columnheader" id="ec-table-9-col-1">何をするものか</th><th scope="col" role="columnheader" id="ec-table-9-col-2">判断の合図</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-9-row-0" headers="ec-table-9-col-0">EC</th>
      <td role="cell" headers="ec-table-9-row-0 ec-table-9-col-1"><span class="study-comparison__label" aria-hidden="true">何をするものか</span>電子的な商取引</td>
      <td role="cell" headers="ec-table-9-row-0 ec-table-9-col-2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>ネットワーク、商品取引、サービス取引</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-9-row-1" headers="ec-table-9-col-0">SFA</th>
      <td role="cell" headers="ec-table-9-row-1 ec-table-9-col-1"><span class="study-comparison__label" aria-hidden="true">何をするものか</span>営業活動を支援</td>
      <td role="cell" headers="ec-table-9-row-1 ec-table-9-col-2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>商談、営業効率、営業支援</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-9-row-2" headers="ec-table-9-col-0">ERP</th>
      <td role="cell" headers="ec-table-9-row-2 ec-table-9-col-1"><span class="study-comparison__label" aria-hidden="true">何をするものか</span>経営資源を統合管理</td>
      <td role="cell" headers="ec-table-9-row-2 ec-table-9-col-2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>人・物・金・情報、全社、一元管理</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-9-row-3" headers="ec-table-9-col-0">リテールサポート</th>
      <td role="cell" headers="ec-table-9-row-3 ec-table-9-col-1"><span class="study-comparison__label" aria-hidden="true">何をするものか</span>小売店の経営を支援</td>
      <td role="cell" headers="ec-table-9-row-3 ec-table-9-col-2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>売場づくり、販売支援、店舗支援</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ec-table-9-row-4" headers="ec-table-9-col-0">EDI</th>
      <td role="cell" headers="ec-table-9-row-4 ec-table-9-col-1"><span class="study-comparison__label" aria-hidden="true">何をするものか</span>企業間で取引データを交換</td>
      <td role="cell" headers="ec-table-9-row-4 ec-table-9-col-2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>注文書、請求書、データ交換</td>
    </tr>
  </tbody>
</table>

特に、ECとEDIは混同しやすい用語です。

- **EC**：電子的に商取引を行う広い概念
- **EDI**：企業間で注文書や請求書などのデータを交換する仕組み

EDIは、BtoBのECを支える手段として使われることがあります。

## よくある誤解・混同

### インターネットを使えば、すべてECになる

違います。

インターネットを利用していても、単に情報を閲覧しているだけなら、商取引を行っているとは限りません。

```text
会社案内を見る
→ ECとは限らない

商品を注文する
→ EC
```

### ECはBtoCだけを指す

違います。

一般消費者向けのネットショップはBtoCですが、企業間取引のBtoBや、個人間取引のCtoCもECに含まれます。

### eマーケットプレイスとEDIは同じ？

違います。**eマーケットプレイスは取引の場**、**EDIは企業間で取引データを交換する仕組み**です。eマーケットプレイスで成立した取引にEDIが使われることはありますが、役割は異なります。

### eマーケットプレイスは必ずBtoB？

違います。もともと企業間の電子取引を説明する場面でよく使われますが、BtoCやCtoCを含む仕組みにも広がっています。**取引の場の形態と売り手・買い手の分類を分けて考えます。**

### 逆オークションは必ず消費者向け？

違います。逆オークションは取引主体ではなく、買い手が条件を示して売り手が競う価格決定方式です。企業間の調達（BtoB）にも使えます。

### Web-EDIはBtoCのサービス？

基本的には違います。

Web-EDIは、Web技術を使って企業間で注文や請求などの取引データを交換する仕組みです。

```text
企業 ↔ 企業
→ Web-EDI
→ BtoB寄り

企業 → 一般消費者
→ BtoC
```

「Webを使っているからBtoC」と判断しないようにします。

### キャッシュレス決済がECそのものである

キャッシュレス決済は、ECを支える仕組みの一つです。

ECは、注文・契約・決済などを含む、電子的な商取引全体を指します。

### SFAやERPもECである

違います。

```text
SFA
→ 営業活動を効率化する

ERP
→ 経営資源を統合管理する

EC
→ 電子的なネットワークで商取引する
```

「何を支援・管理しているか」を見ると切り分けやすくなります。

## まとめ（試験直前用）

- ECは、**電子的なネットワークを利用した商取引**
- BtoBは企業間、BtoCは企業と消費者、CtoCは消費者間
- BtoB・BtoC・CtoCは、まず **「誰から誰への取引か」** で判断する
- **逆オークションは買い手が条件を提示し、売り手が競う方式**。価格だけで比べるなら安値が有利
- **eマーケットプレイスはネット上の取引市場**。BtoBなどの取引主体の分類とは別
- **O2Oはネットから実店舗へ誘導、SCMは供給全体の最適化、EDIは企業間のデータ交換**
- バーチャルモールは、企業が一般消費者に販売する **BtoCの代表例**
- 営業活動の支援はSFA、経営資源の統合管理はERP
- 小売店の経営支援はリテールサポート
- EDIは企業間で注文書や請求書などのデータを交換する仕組み
- 判断の決め手は、**ネットワーク上で商品やサービスを取引しているか**
- CtoCでは、第三者が代金を預かる**エスクローサービス**が使われることがある

## 確認問題（科目A・オリジナル）

複数の工作機械部品メーカーが商品を登録し、複数の購入企業が同じWebサービス上で商品を探して直接発注できる。このサービスの仕組みを表す用語として、最も適切なものはどれか。

- ア：O2O
- イ：eマーケットプレイス
- ウ：SCM
- エ：EDI

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- **ア：誤り。** O2Oはネット上の施策から実店舗への来店・購買につなぐ考え方です。
- **イ：正しい。** 複数の売り手と買い手が集まり、ネット上の市場で取引する仕組みです。
- **ウ：誤り。** SCMは調達・生産・在庫・物流などを全体として最適化する取り組みです。
- **エ：誤り。** EDIは注文などのデータを企業間で電子的に交換する仕組みです。

**判断のコツ：** 取引する市場か、店舗への誘導か、供給の最適化か、データ交換かを区別します。

</details>

### 確認問題：取引主体と価格決定方式

ある製造会社が工具100本の仕様と希望納期を公開し、複数の工具メーカーが見積価格を提示して競争する。この価格決定方式を表す用語として、最も適切なものはどれか。

- ア：BtoB
- イ：通常の競り上げ式オークション
- ウ：バーチャルモール
- エ：逆オークション

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：エ**

- **ア：誤り。** 取引主体の分類としてはBtoBですが、価格決定方式を表す用語ではありません。
- **イ：誤り。** 通常の競り上げ式では、売り手が出品し、買い手が価格を競います。
- **ウ：誤り。** バーチャルモールは複数の電子店舗が集まった取引の場です。
- **エ：正しい。** 買い手が購入条件を提示し、売り手が競争する方式です。

</details>

{% include fe_article_footer.html %}
