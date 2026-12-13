---
layout: page
title: RFIDとは？無線チップで人や物を識別・管理する技術【基本情報技術者試験】
description: RFIDを「ICタグを電波や電磁界で非接触に読み取って人や物を識別・管理する技術」として整理し、バーコード・QRコード・電子マネー・バイオメトリクス認証・GPS・NFCとの違い、梱包の外から読める理由や読取り条件をFE科目A向けに解説します。
permalink: /fe/rfid/
tags: [fe, fe-technology, network]
fe_section: テクノロジ系
fe_subsection: ネットワーク
fe_order: 40
date: 2026-07-09
last_modified_at: 2026-12-13
related_articles:
  - /fe/qr-code-barcode/
  - /fe/tamper-resistance/
  - /fe/input-devices/
---

## まず結論

RFIDとは、**ICタグを電波や電磁界で非接触に読み取って、人や物を識別・管理する技術**です。

基本情報技術者試験では、次の表現が出たらRFIDを疑います。

- ICタグ、RFタグ
- 電波による非接触読取り
- 人や物の識別・管理
- タグが直接見えなくても読み取れる
- 複数タグをまとめて読み取る

一言で覚えるなら、次のとおりです。

> **RFIDは、電波で読めるIC付きの名札。**

## 直感的な説明

RFIDは、物に小さな名札を付けて、少し離れた場所から無線で読む仕組みです。

<svg viewBox="0 0 320 164" role="img" aria-labelledby="rfid-diagram-title" style="display:block;width:100%;max-width:540px;height:auto;margin:1rem auto">
  <title id="rfid-diagram-title">箱の中のICタグとリーダーが電波で通信し、ID情報を取得する図</title>
  <rect x="8" y="30" width="102" height="86" rx="6" fill="#fef3c7" stroke="#92400e"/>
  <rect x="27" y="49" width="64" height="39" rx="4" fill="#dbeafe" stroke="#1d4ed8" stroke-dasharray="4 3"/>
  <rect x="36" y="56" width="46" height="25" rx="3" fill="none" stroke="#1d4ed8"/>
  <rect x="52" y="62" width="14" height="13" fill="#1d4ed8"/>
  <text x="59" y="104" text-anchor="middle" font-size="12" fill="#78350f">ICタグ</text>
  <text x="59" y="135" text-anchor="middle" font-size="13" fill="currentColor">段ボール箱</text>
  <text x="160" y="24" text-anchor="middle" font-size="12" fill="currentColor">電波・電磁界</text>
  <path d="M122 55 Q145 74 122 93 M140 45 Q177 74 140 103 M160 35 Q211 74 160 113" fill="none" stroke="#0d9488" stroke-width="2.5"/>
  <rect x="224" y="30" width="88" height="86" rx="6" fill="#e2e8f0" stroke="#475569"/>
  <rect x="234" y="44" width="68" height="34" rx="3" fill="#dcfce7" stroke="#15803d"/>
  <text x="268" y="65" text-anchor="middle" font-size="13" fill="#166534">ID: 001</text>
  <circle cx="268" cy="96" r="5" fill="#15803d"/>
  <text x="268" y="135" text-anchor="middle" font-size="12" fill="currentColor">リーダー</text>
  <text x="160" y="157" text-anchor="middle" font-size="12" fill="currentColor">取得したIDを管理システムへ</text>
</svg>

バーコードやQRコードは印刷された模様を光で読み取ります。一方、RFIDは電波や電磁界を使うため、段ボールなどでタグが隠れていても、条件が合えば読み取れます。

### 触って覚える：箱の中のタグは読める？

段ボールで識別情報を覆ったとき、RFIDとバーコードのどちらが読み取れるか予想してみましょう。「読み取る」を押すと結果を確認できます。

<div id="rfid-learning" style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:1rem 0;max-width:100%;box-sizing:border-box">
  <fieldset style="min-width:0;margin:0 0 12px;padding:8px;border:1px solid #94a3b8">
    <legend>読取り方式</legend>
    <label style="display:block;padding:6px"><input type="radio" name="rfid-method" value="rfid" checked> RFID（ICタグ）</label>
    <label style="display:block;padding:6px"><input type="radio" name="rfid-method" value="barcode"> バーコード</label>
  </fieldset>
  <label style="display:block;margin:8px 0;padding:6px"><input type="checkbox" data-cover checked> 段ボールで覆う</label>
  <svg viewBox="0 0 300 122" role="img" aria-labelledby="rfid-demo-title" style="display:block;width:100%;height:auto;max-width:460px;margin:8px auto">
    <title id="rfid-demo-title">段ボールで覆ったICタグと読取り装置</title>
    <rect x="8" y="12" width="110" height="80" rx="6" fill="#fef3c7" stroke="#92400e"/>
    <g data-tag><rect x="28" y="30" width="70" height="42" rx="4" fill="#dbeafe" stroke="#1d4ed8"/><rect x="35" y="37" width="56" height="28" rx="3" fill="none" stroke="#1d4ed8"/><rect x="55" y="44" width="16" height="14" fill="#1d4ed8"/></g>
    <g data-barcode style="display:none"><rect x="25" y="30" width="76" height="42" fill="white"/><path d="M33 36v30 M39 36v30 M47 36v30 M51 36v30 M60 36v30 M68 36v30 M72 36v30 M82 36v30 M90 36v30" stroke="#111827" stroke-width="3"/></g>
    <g data-mask><rect x="17" y="21" width="92" height="62" rx="4" fill="#a16207"/><text x="63" y="57" text-anchor="middle" font-size="13" fill="white">覆いあり</text></g>
    <path data-wave d="M130 35 Q154 52 130 69 M148 26 Q183 52 148 78" stroke="#0d9488" stroke-width="2.5" fill="none"/>
    <path data-light d="M210 52 L120 35 L120 69 Z" fill="#fca5a5" stroke="#b91c1c" style="display:none"/>
    <rect x="210" y="12" width="82" height="80" rx="6" fill="#e2e8f0" stroke="#475569"/>
    <rect x="218" y="30" width="66" height="34" rx="3" fill="#fff" stroke="#64748b"/>
    <text data-screen x="251" y="51" text-anchor="middle" font-size="12" fill="#1e293b">未読取り</text>
    <text x="63" y="111" text-anchor="middle" font-size="12" fill="currentColor">識別情報</text>
    <text x="251" y="111" text-anchor="middle" font-size="12" fill="currentColor">読取り装置</text>
  </svg>
  <button type="button" data-read style="background:#1d4ed8;color:white;border:0;border-radius:6px;padding:10px 16px;font:inherit;min-height:44px;cursor:pointer">読み取る</button>
  <p data-result role="status" aria-live="polite" style="margin:12px 0 0;overflow-wrap:anywhere">条件を選び、「読み取る」を押してください。</p>
  <noscript>この教材はJavaScriptを使用します。下の説明で読取り条件を確認できます。</noscript>
</div>
<script>
(function () {
  var root = document.getElementById('rfid-learning');
  if (!root) return;
  var cover = root.querySelector('[data-cover]');
  var result = root.querySelector('[data-result]');
  var screen = root.querySelector('[data-screen]');
  function isRFID() { return root.querySelector('input[name="rfid-method"]:checked').value === 'rfid'; }
  function show(selector, visible) { root.querySelector(selector).style.display = visible ? '' : 'none'; }
  function reset() {
    var radio = isRFID();
    show('[data-tag]', radio);
    show('[data-barcode]', !radio);
    show('[data-mask]', cover.checked);
    show('[data-wave]', radio);
    show('[data-light]', !radio);
    root.querySelector('#rfid-demo-title').textContent = (cover.checked ? '段ボールで覆った' : '覆いのない') + (radio ? 'ICタグ' : 'バーコード') + 'と読取り装置';
    screen.textContent = '未読取り';
    result.textContent = '条件を選び、「読み取る」を押してください。';
  }
  root.querySelectorAll('input').forEach(function (input) { input.addEventListener('change', reset); });
  root.querySelector('[data-read]').addEventListener('click', function () {
    var radio = isRFID();
    var success = radio || !cover.checked;
    screen.textContent = success ? 'ID: 001' : '読取不可';
    result.textContent = radio ? (cover.checked ? '読取り成功：電波を利用するため、段ボール越しでも読める場合があります。' : '読取り成功：ICタグと無線で通信します。') : (success ? '読取り成功：印刷面を光学的に読み取ります。' : '読取り失敗：段ボールで印刷面が隠れ、光学的に読み取れません。');
  });
  reset();
})();
</script>

この教材は距離やタグの向きなどが適切な場合の簡易モデルです。実際のRFIDは金属、水分、距離、周波数などの影響を受けます。

## 定義・仕組み

RFIDは、Radio Frequency Identificationの略です。

主に次の要素で構成されます。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th id="rfid-mobile-1-c0" scope="col" role="columnheader">要素</th><th id="rfid-mobile-1-c1" scope="col" role="columnheader">役割</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="rfid-mobile-1-r0" scope="row" role="rowheader" headers="rfid-mobile-1-c0">ICタグ・RFタグ</th><td role="cell" headers="rfid-mobile-1-r0 rfid-mobile-1-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>ID情報などを保持する</td></tr>
    <tr role="row"><th id="rfid-mobile-1-r1" scope="row" role="rowheader" headers="rfid-mobile-1-c0">アンテナ</th><td role="cell" headers="rfid-mobile-1-r1 rfid-mobile-1-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>電波や電磁界を送受信する</td></tr>
    <tr role="row"><th id="rfid-mobile-1-r2" scope="row" role="rowheader" headers="rfid-mobile-1-c0">リーダー／ライター</th><td role="cell" headers="rfid-mobile-1-r2 rfid-mobile-1-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>タグの情報を読み取り、方式によっては書き込む</td></tr>
    <tr role="row"><th id="rfid-mobile-1-r3" scope="row" role="rowheader" headers="rfid-mobile-1-c0">管理システム</th><td role="cell" headers="rfid-mobile-1-r3 rfid-mobile-1-c1"><span class="study-comparison__label" aria-hidden="true">役割</span>読み取ったIDを在庫管理などに利用する</td></tr>
  </tbody>
</table>

### ICタグに記録する情報

RFIDタグは、商品番号や管理番号などの比較的小さな情報を内部のICに記録します。

- 商品ID
- 部品番号
- 利用者ID
- 管理番号

HDDやSSDのように、大量の画像や動画を保存する外部記憶装置ではありません。

### 非接触で読み取る

RFIDでは、タグを読取り装置へ挿入する必要はありません。

- 磁気ストライプを磁気ヘッドで読む → 磁気カード
- 近づけて非接触で読む → RFID

交通系ICカードのように、リーダーへ近づけて利用する例もあります。

### 見えなくても読み取れる理由

RFIDは光ではなく電波を使います。

そのため、バーコードのように印刷面を直接見せなくても、条件が合えば梱包の外から読み取れます。

- 光学読取り → 見通しが必要
- 電波による読取り → 見通しが不要な場合がある

また、方式や利用環境によっては、複数のタグをまとめて読み取ることもできます。

### 読取り条件と限界

RFIDの読取り性能は、周波数、距離、タグの向き、周囲の材質などに左右されます。

特に、金属や水分は電波へ影響を与えることがあります。

したがって、次のような理解は誤りです。

- どんな材質でも読める
- 無制限の距離から読める
- 必ず障害物を通過する

試験では、バーコードと比べて**見通しを必要としにくい**と捉えるのが安全です。

このテーマは、基本情報技術者試験の「ネットワーク」や「情報システムの利用技術」と関係します。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)から確認できます。

## 科目Aでどう出る？

科目Aでは、RFIDの特徴や、似た技術との違いを問う問題が出やすいです。

### まず「何を使って、何をしているか」を見る

似た技術が並んだときは、用途だけでなく、**使っている媒体・仕組みと目的の組合せ**で判断します。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th id="rfid-mobile-2-c0" scope="col" role="columnheader">問題文の中心</th><th id="rfid-mobile-2-c1" scope="col" role="columnheader">用語</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="rfid-mobile-2-r0" scope="row" role="rowheader" headers="rfid-mobile-2-c0">ICタグ＋アンテナ＋無線で人や物を識別</th><td role="cell" headers="rfid-mobile-2-r0 rfid-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">用語</span>RFID</td></tr>
    <tr role="row"><th id="rfid-mobile-2-r1" scope="row" role="rowheader" headers="rfid-mobile-2-c0">ICカードなどに貨幣的価値を記録して決済</th><td role="cell" headers="rfid-mobile-2-r1 rfid-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">用語</span>電子マネー</td></tr>
    <tr role="row"><th id="rfid-mobile-2-r2" scope="row" role="rowheader" headers="rfid-mobile-2-c0">白黒の格子状パターンを光学的に読み取る</th><td role="cell" headers="rfid-mobile-2-r2 rfid-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">用語</span>QRコード</td></tr>
    <tr role="row"><th id="rfid-mobile-2-r3" scope="row" role="rowheader" headers="rfid-mobile-2-c0">指紋・静脈など身体的特徴で本人確認</th><td role="cell" headers="rfid-mobile-2-r3 rfid-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">用語</span>バイオメトリクス認証</td></tr>
    <tr role="row"><th id="rfid-mobile-2-r4" scope="row" role="rowheader" headers="rfid-mobile-2-c0">人工衛星からの信号で現在位置を求める</th><td role="cell" headers="rfid-mobile-2-r4 rfid-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">用語</span>GPS</td></tr>
    <tr role="row"><th id="rfid-mobile-2-r5" scope="row" role="rowheader" headers="rfid-mobile-2-c0">磁気ストライプを磁気ヘッドで読む</th><td role="cell" headers="rfid-mobile-2-r5 rfid-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">用語</span>磁気カード</td></tr>
    <tr role="row"><th id="rfid-mobile-2-r6" scope="row" role="rowheader" headers="rfid-mobile-2-c0">印刷されたバーの太さや間隔を光で読む</th><td role="cell" headers="rfid-mobile-2-r6 rfid-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">用語</span>バーコード</td></tr>
    <tr role="row"><th id="rfid-mobile-2-r7" scope="row" role="rowheader" headers="rfid-mobile-2-c0">フラッシュメモリにデータを保存する</th><td role="cell" headers="rfid-mobile-2-r7 rfid-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">用語</span>メモリカード</td></tr>
    <tr role="row"><th id="rfid-mobile-2-r8" scope="row" role="rowheader" headers="rfid-mobile-2-c0">スマートフォンなどを近距離でかざして通信</th><td role="cell" headers="rfid-mobile-2-r8 rfid-mobile-2-c1"><span class="study-comparison__label" aria-hidden="true">用語</span>NFC</td></tr>
  </tbody>
</table>

試験中は、次のように切り分けると判断しやすくなります。

- ICタグ＋無線＋識別 → RFID
- 貨幣的価値＋決済 → 電子マネー
- 白黒パターン＋光学読取り → QRコード
- 指紋・静脈＋本人確認 → バイオメトリクス認証

### RFIDを見抜く判断語

- ICタグ RFタグ アンテナ 無線 非接触 識別 電子荷札 在庫管理 → RFID

「電子荷札」という用途だけで覚えるより、**ICタグを無線で読み取って識別する**という仕組みまでセットで覚えると、別の聞かれ方にも対応できます。

### GPSとの違い

RFIDはタグを識別する技術です。

GPSは人工衛星からの信号を使って位置を求める技術です。

- 人や物を識別する → RFID
- 緯度・経度を求める → GPS

RFIDリーダーを設置した場所から、タグがどこを通過したかを管理することはできますが、RFID自体がGPSと同じ方法で位置を測るわけではありません。

### NFCとの関係

NFCは、非常に近い距離で通信する近距離無線通信です。

- RFID → ICタグを無線で読み取り、識別・管理する広い技術
- NFC → 近距離で通信する方式の一つ

スマートフォンのかざす決済など、距離の短い具体例ではNFCが選択肢になることがあります。

## どんな場面で使う？

RFIDは、人や物を自動的に識別し、その情報を管理システムへ取り込む場面で使います。

### 在庫・物流管理

1. 商品にICタグを付ける
2. 入荷・出荷時にリーダーで読み取る
3. 商品IDを確認する
4. 在庫や配送状況を更新する

複数タグを一括で読み取れる場合があるため、棚卸しや検品の効率化に使われます。

### 入退室管理

社員証などのICカードを使い、利用者の識別や入退室記録に利用します。

### 交通系ICカード・電子マネー

カードを読取り装置へ近づけ、非接触で情報をやり取りします。

ここで注意したいのは、**RFIDと電子マネーは同じ意味ではない**ことです。

RFIDやNFCは情報を非接触でやり取りするための技術であり、電子マネーはそのような技術を利用して貨幣的価値を扱う決済サービスです。

### 製造現場

部品、治具、製品などにタグを付け、工程管理や取り違え防止に使います。

- 部品の識別
- 工程の通過確認
- 工具や治具の管理
- 保守履歴とのひも付け

RFIDの役割は、通信速度を上げることではなく、**対象を識別して管理につなげること**です。

## よくある誤解・混同

### ICタグ・磁気カード・バーコード・メモリカードの違い

選択肢にこれらの媒体が並んだときは、情報をどう記録し、どう読み取るかで区別します。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th id="rfid-h-medium" scope="col" role="columnheader">媒体</th><th id="rfid-h-method" scope="col" role="columnheader">仕組み・目的</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="rfid-r-tag" scope="row" role="rowheader">ICタグ</th><td headers="rfid-r-tag rfid-h-method" role="cell"><span class="study-comparison__label" aria-hidden="true">仕組み・目的</span>電波や電磁界で非接触にIDを読み取る。RFIDに利用する。</td></tr>
    <tr role="row"><th id="rfid-r-mag" scope="row" role="rowheader">磁気カード</th><td headers="rfid-r-mag rfid-h-method" role="cell"><span class="study-comparison__label" aria-hidden="true">仕組み・目的</span>磁気ストライプに記録し、磁気ヘッドで読み取る。</td></tr>
    <tr role="row"><th id="rfid-r-bar" scope="row" role="rowheader">バーコード</th><td headers="rfid-r-bar rfid-h-method" role="cell"><span class="study-comparison__label" aria-hidden="true">仕組み・目的</span>印刷された模様を光学的に読み取る。</td></tr>
    <tr role="row"><th id="rfid-r-memory" scope="row" role="rowheader">メモリカード</th><td headers="rfid-r-memory rfid-h-method" role="cell"><span class="study-comparison__label" aria-hidden="true">仕組み・目的</span>フラッシュメモリに写真やファイルなどを保存する。</td></tr>
  </tbody>
</table>

ICタグとメモリカードはどちらも半導体を利用しますが、RFIDの判断軸は **無線で識別すること** です。

### 非接触なら必ず読める？

RFIDはバーコードより見通しを必要としにくく、方式によっては複数タグの一括読取りも可能です。ただし、遮蔽物の材質や距離によっては読み取れません。

### 用途と技術を混同しない

電子マネーは決済の仕組み、GPSは位置測定、生体認証は身体的特徴などによる本人確認です。RFIDを使ったカードが決済や入退室管理に使われても、RFIDそのものの役割は識別情報の取得です。

### RFIDはBluetoothと同じである

Bluetoothは、スマートフォンやヘッドフォンなどの機器同士を接続する近距離無線通信です。

RFIDは、ICタグを読み取って人や物を識別・管理することが中心です。

## 確認問題（基本情報技術者試験対策）

RFIDの特徴として、最も適切なものはどれか。

- ア. ICカードなどに貨幣的価値を記録し、決済に利用する
- イ. ICタグの情報を電波で非接触に読み取り、人や物を識別する
- ウ. 白黒の格子状パターンをカメラで読み取り、情報を取得する
- エ. 指紋や静脈などの身体的特徴を使って本人確認する

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

RFIDは、ICタグに記録された情報を、電波や電磁界を使って非接触で読み取る技術です。

- アは電子マネーの説明です。
- ウはQRコードの説明です。
- エはバイオメトリクス認証の説明です。

</details>

### もう一問：媒体を見分ける

倉庫で、段ボール箱を開けずに中の商品IDを無線で取得したい。適した媒体はどれか。

- ア：磁気ストライプカード
- イ：SDメモリカード
- ウ：RFID用ICタグ
- エ：印刷されたバーコード

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

- ア：磁気ヘッドによる読取りが必要です。
- イ：ファイルなどの記録を目的とした記憶媒体です。
- ウ：条件が合えば段ボール越しに無線で識別情報を取得できます。
- エ：印刷面を光学的に読み取る必要があります。

</details>

## まとめ（試験直前用）

- RFIDは、ICタグを電波や電磁界で非接触に読み取る技術
- 主な目的は、人や物の識別・管理
- 「ICタグ＋アンテナ＋無線＋識別」が重要な判断軸
- 電子マネーは決済、QRコードは光学読取り、バイオメトリクス認証は身体的特徴による本人確認
- タグが直接見えなくても読み取れる場合がある
- 複数タグを同時に読み取れる場合がある
- GPSは位置測定、RFIDは識別
- 金属、水分、距離、向きなどの影響を受けることがある

{% include fe_article_footer.html %}
