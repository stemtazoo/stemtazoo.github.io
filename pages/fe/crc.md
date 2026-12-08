---
layout: page
title: CRC方式とは？生成多項式で誤りを検出する方法【基本情報技術者試験】
description: CRC方式を「生成多項式による割り算の余りを送信データに付加して誤りを検出する方式」として整理し、パリティチェック、チェックサム、ハミング符号との違いをFE試験向けに解説します。
permalink: /fe/crc/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/crc.png
  width: 1200
  height: 630
  alt: 送信側で生成多項式による余りをデータに付加し、受信側で同じ多項式による余りが0でなければ誤りを検出する図。
tags: [fe, fe-technology, network]
fe_section: テクノロジ系
fe_subsection: ネットワーク
fe_order: 10
date: 2026-06-25
last_modified_at: 2026-12-08
---

## まず結論

CRC方式とは、**生成多項式による割り算の余りを送信データに付加し、受信側で誤りを検出する方式**です。

基本情報技術者試験では、CRC方式は **生成多項式** というキーワードで判断しやすいです。

CRC方式は、誤りを「訂正する」方式ではなく、主に誤りを「検出する」方式として押さえます。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/crc.png" width="1200" height="630" loading="lazy" decoding="async" alt="送信側で生成多項式による余りをデータに付加し、受信側で同じ多項式による余りが0でなければ誤りを検出する図。" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

CRC方式は、**データに検査用の合い言葉を付けて送る**イメージです。

送信側は、送るデータから決まったルールで検査用の値を作ります。  
この検査用の値が、CRCで使う「余り」にあたります。

受信側は、受け取ったデータを同じルールで確認します。

- 送信側で作った検査用の値
- 受信側で計算した検査用の値

この2つが合わなければ、途中でデータが変わった可能性があります。

つまり、CRC方式は **送信側と受信側で同じ計算をして、データが壊れていないかを確認する方法** です。

## 定義・仕組み

CRC方式は、Cyclic Redundancy Check の略で、日本語では **巡回冗長検査** と呼ばれます。

CRC方式では、あらかじめ決めた **生成多項式** を使って、送信データから検査用の余りを計算します。

そのときの余りを、誤り検出用のデータとして送信データに付加します。

流れは次のようになります。

1. 送信側で、元データの末尾に生成多項式の次数と同じ個数の0を追加する。
2. 生成多項式で割り、余りを求める。ここでの割り算は、引き算の代わりにXOR（排他的論理和）を使う。
3. 元データに余りを付加して送信する。
4. 受信側で、受信したビット列全体を同じ生成多項式で割る。余りが0以外なら誤りを検出し、0なら誤りを検出しなかったと判断する。

これは初期値などを単純化した学習用のCRCモデルです。実際の規格では初期値や最終処理などが異なる場合があります。余りが0でも、誤りがないことを保証するわけではありません。

試験では、細かい多項式計算そのものよりも、次の対応を押さえることが大切です。

<table class="study-comparison study-comparison--stack" role="table" aria-label="用語とCRC方式での意味">
  <thead role="rowgroup"><tr role="row"><th id="crc-table-1-c0" scope="col" role="columnheader">用語</th><th id="crc-table-1-c1" scope="col" role="columnheader">CRC方式での意味</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="crc-table-1-r0" scope="row" role="rowheader" headers="crc-table-1-c0">生成多項式</th><td role="cell" headers="crc-table-1-r0 crc-table-1-c1"><span class="study-comparison__label" aria-hidden="true">CRC方式での意味</span>CRC方式で使う割り算のルール</td></tr>
    <tr role="row"><th id="crc-table-1-r1" scope="row" role="rowheader" headers="crc-table-1-c0">余り</th><td role="cell" headers="crc-table-1-r1 crc-table-1-c1"><span class="study-comparison__label" aria-hidden="true">CRC方式での意味</span>誤り検出用として付加する値</td></tr>
    <tr role="row"><th id="crc-table-1-r2" scope="row" role="rowheader" headers="crc-table-1-c0">受信側の確認</th><td role="cell" headers="crc-table-1-r2 crc-table-1-c1"><span class="study-comparison__label" aria-hidden="true">CRC方式での意味</span>同じ生成多項式で割り切れるかを見る</td></tr>
    <tr role="row"><th id="crc-table-1-r3" scope="row" role="rowheader" headers="crc-table-1-c0">主な目的</th><td role="cell" headers="crc-table-1-r3 crc-table-1-c1"><span class="study-comparison__label" aria-hidden="true">CRC方式での意味</span>誤りの検出</td></tr>
  </tbody>
</table>

適切な生成多項式を選ぶと、CRC方式は単純なパリティチェックでは見逃す複数ビットの誤りや連続した誤りも検出できます。検出能力は生成多項式などの条件に依存します。

このテーマは、基本情報技術者試験の「ネットワーク」や「データ伝送の誤り制御」と関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

### 触って覚える：CRCによる誤り検出

元データを `1101`、生成多項式を `1011`（3次）とします。末尾に0を3個付けた `1101000` をXORで割ると、余りは `001` です。送信するビット列は `1101001` になります。

**見るポイント：** 受信側のビットを1つ反転させると、割り算の余りはどう変わるでしょうか？ 余りは検査結果を表す3ビットです。

<link rel="stylesheet" href="{{ '/assets/css/fe-crc-demo.css' | relative_url }}?v=2">

<div id="fe-crc-demo" class="fe-crc-demo">
  <p><strong>生成多項式：</strong><code>1011</code></p>
  <p><strong>送信側：</strong> 元データ + CRC</p>
  <div class="fe-crc-demo__bits" aria-label="送信ビット列 1101001">
    <span>1</span><span>1</span><span>0</span><span>1</span><span class="fe-crc-demo__check">0</span><span class="fe-crc-demo__check">0</span><span class="fe-crc-demo__check">1</span>
  </div>
  <p class="fe-crc-demo__legend">左4ビット：元データ ／ 右3ビット：CRC</p>
  <p class="fe-crc-demo__arrow" aria-hidden="true">↓ 通信経路</p>
  <p><strong>受信側：</strong> ビットを押して反転</p>
  <div class="fe-crc-demo__bits" id="fe-crc-received" role="group" aria-label="受信ビット列"></div>
  <p class="fe-crc-demo__legend">「反」の印が付いたビットは送信時と異なります。</p>
  <div class="fe-crc-demo__result" role="status" aria-live="polite">
    <p>割り算の余り：<strong id="fe-crc-remainder">000</strong></p>
    <p><strong id="fe-crc-status">誤りを検出しなかった</strong></p>
    <p id="fe-crc-detail">送信時と同じビット列です。</p>
  </div>
  <div class="fe-crc-demo__actions">
    <button type="button" id="fe-crc-single">1ビット誤りの例</button>
    <button type="button" id="fe-crc-missed">検出できない誤りの例</button>
    <button type="button" id="fe-crc-reset">リセット</button>
  </div>
  <section class="fe-crc-demo__trace" id="fe-crc-trace" aria-label="XORによる割り算の過程" hidden>
    <p><strong>割り算を1ステップずつ確認</strong></p>
    <p>同じビット同士のXORは0、異なるビット同士は1です。左から4ビットずつ確認します。</p>
    <p id="fe-crc-step" aria-live="polite"></p>
    <div class="fe-crc-demo__trace-grid" id="fe-crc-trace-grid" role="group" aria-label="現在の計算"></div>
    <p class="fe-crc-demo__legend">枠内：今回の計算対象 ／ 下線：最後に残る3ビット</p>
    <p id="fe-crc-explanation" aria-live="polite"></p>
    <div class="fe-crc-demo__actions">
      <button type="button" id="fe-crc-back">戻る</button>
      <button type="button" id="fe-crc-next">次の計算へ</button>
      <button type="button" id="fe-crc-restart">最初の計算へ</button>
    </div>
  </section>
  <noscript><p>操作にはJavaScriptが必要です。例えば末尾を反転した 1101000 の余りは001となり、誤りを検出します。</p></noscript>
</div>
<script defer src="{{ '/assets/js/fe-crc-demo.js' | relative_url }}?v=2"></script>

「リセット」「1ビット誤りの例」「検出できない誤りの例」を切り替えて、各ビット列を同じルールで4ステップ計算してみましょう。受信データを変更すると計算は最初に戻ります。正常な1101001と誤りを含む1100010は、どちらも最後の3ビットが000になります。CRCは元の送信データと直接比較するのではなく、この余りだけで検査するため、区別できません。誤りのパターン自体が生成多項式で割り切れる場合、ビット列が変わっても余りは0になります。CRCは誤り検出の仕組みであり、誤り位置を特定して訂正する仕組みではありません。

## 科目Aでどう出る？

科目Aでは、CRC方式はほかの誤り検出・誤り訂正方式と並べて出題されやすいです。

判断するときは、**何を付加するか・何を計算するか** を見ると切り分けやすくなります。

<table class="study-comparison study-comparison--stack" role="table" aria-label="問題文の合図と判断">
  <thead role="rowgroup"><tr role="row"><th id="crc-table-2-c0" scope="col" role="columnheader">問題文の合図</th><th id="crc-table-2-c1" scope="col" role="columnheader">判断</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="crc-table-2-r0" scope="row" role="rowheader" headers="crc-table-2-c0">生成多項式で割る・余りを付加</th><td role="cell" headers="crc-table-2-r0 crc-table-2-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>CRC方式</td></tr>
    <tr role="row"><th id="crc-table-2-r1" scope="row" role="rowheader" headers="crc-table-2-c0">パリティビット・1の個数の偶数／奇数</th><td role="cell" headers="crc-table-2-r1 crc-table-2-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>パリティチェック方式</td></tr>
    <tr role="row"><th id="crc-table-2-r2" scope="row" role="rowheader" headers="crc-table-2-c0">水平方向・垂直方向のパリティ</th><td role="cell" headers="crc-table-2-r2 crc-table-2-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>パリティチェック方式</td></tr>
    <tr role="row"><th id="crc-table-2-r3" scope="row" role="rowheader" headers="crc-table-2-c0">合計値・総和・補数</th><td role="cell" headers="crc-table-2-r3 crc-table-2-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>チェックサム方式</td></tr>
    <tr role="row"><th id="crc-table-2-r4" scope="row" role="rowheader" headers="crc-table-2-c0">1ビット誤りを訂正・誤り位置を特定</th><td role="cell" headers="crc-table-2-r4 crc-table-2-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>ハミング符号方式</td></tr>
  </tbody>
</table>

つまり、方式名を丸暗記するよりも、**検査用データをどう作るか** を見ます。

例えば、次のような説明はCRC方式です。

> 送信側では、生成多項式による割り算で求めた余りを付加して送信する。受信側では、同じ生成多項式で割り切れるかどうかを確認する。

この説明では、**生成多項式** と **余り** が出ています。  
そのため、CRC方式と判断できます。

一方で、次のような説明はCRC方式ではありません。

> データに検査用のパリティビットを付加して、1の個数が偶数か奇数かを確認する。

この説明は、パリティチェック方式です。

科目Aでは、**生成多項式が出たらCRC方式** と考えると、選択肢をかなり切りやすくなります。

## どんな場面で使う？

ビット列や通信の誤り検出を読む問題では、CRC方式の考え方が役立ちます。

CRC方式で大事なのは、送信側と受信側が **同じルールで確認する** ことです。

例えば、次のような流れをイメージします。

- **送信側：** 生成多項式で計算した余りを元データに付けて送る。
- **受信側：** 受け取ったビット列全体を同じ生成多項式で割り、余りを確認する。

問題文で通信や誤り検出の説明を読むときは、次の順で整理すると分かりやすいです。

1. 送信側で何を付加しているかを見る
2. 受信側で同じルールを使っているかを見る
3. 誤りを検出するのか、訂正するのかを分ける
4. 生成多項式が出ていればCRC方式を疑う

CRC方式は、内部の細かい割り算を覚えるより、**余りを付加して、受信側で再計算する** という流れを押さえるのが実用的です。

## よくある誤解・混同

CRC方式で混同しやすいのは、パリティチェック方式、チェックサム方式、ハミング符号方式です。

<table class="study-comparison study-comparison--stack" role="table" aria-label="方式と主な目的と判断の合図">
  <thead role="rowgroup"><tr role="row"><th id="crc-table-3-c0" scope="col" role="columnheader">方式</th><th id="crc-table-3-c1" scope="col" role="columnheader">主な目的</th><th id="crc-table-3-c2" scope="col" role="columnheader">判断の合図</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="crc-table-3-r0" scope="row" role="rowheader" headers="crc-table-3-c0">CRC方式</th><td role="cell" headers="crc-table-3-r0 crc-table-3-c1"><span class="study-comparison__label" aria-hidden="true">主な目的</span>誤り検出</td><td role="cell" headers="crc-table-3-r0 crc-table-3-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>生成多項式、余り、巡回冗長検査</td></tr>
    <tr role="row"><th id="crc-table-3-r1" scope="row" role="rowheader" headers="crc-table-3-c0">垂直パリティチェック方式</th><td role="cell" headers="crc-table-3-r1 crc-table-3-c1"><span class="study-comparison__label" aria-hidden="true">主な目的</span>誤り検出</td><td role="cell" headers="crc-table-3-r1 crc-table-3-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>文字ごと・行方向のパリティ</td></tr>
    <tr role="row"><th id="crc-table-3-r2" scope="row" role="rowheader" headers="crc-table-3-c0">水平パリティチェック方式</th><td role="cell" headers="crc-table-3-r2 crc-table-3-c1"><span class="study-comparison__label" aria-hidden="true">主な目的</span>誤り検出</td><td role="cell" headers="crc-table-3-r2 crc-table-3-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>列方向・ブロック方向のパリティ</td></tr>
    <tr role="row"><th id="crc-table-3-r3" scope="row" role="rowheader" headers="crc-table-3-c0">チェックサム方式</th><td role="cell" headers="crc-table-3-r3 crc-table-3-c1"><span class="study-comparison__label" aria-hidden="true">主な目的</span>誤り検出</td><td role="cell" headers="crc-table-3-r3 crc-table-3-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>合計値、総和、補数</td></tr>
    <tr role="row"><th id="crc-table-3-r4" scope="row" role="rowheader" headers="crc-table-3-c0">ハミング符号方式</th><td role="cell" headers="crc-table-3-r4 crc-table-3-c1"><span class="study-comparison__label" aria-hidden="true">主な目的</span>誤り検出と訂正</td><td role="cell" headers="crc-table-3-r4 crc-table-3-c2"><span class="study-comparison__label" aria-hidden="true">判断の合図</span>1ビット誤りの訂正、検査ビット</td></tr>
  </tbody>
</table>

パリティチェック方式は、データにパリティビットを付けて、1の個数が偶数か奇数かを確認する考え方です。

垂直パリティチェックと水平パリティチェックは、パリティを付ける方向が違います。  
どちらも、基本はパリティビットによる誤り検出です。

チェックサム方式は、データを一定の単位で合計し、その値を検査用データとして使う方式です。  
説明文に **合計値** や **総和** が出てきたら、CRC方式ではなくチェックサム方式を疑います。

ハミング符号方式は、検査ビットを使って、1ビットの誤りを訂正できる方式として出題されやすいです。

ここで大切なのは、CRC方式を「何となく強い誤り検出方式」とだけ覚えないことです。

FE試験では、次のように切り分けます。

- 生成多項式で割るなら、CRC方式
- パリティビットなら、パリティチェック方式
- 合計値や総和なら、チェックサム方式
- 1ビット誤りを訂正するなら、ハミング符号方式

## さらに注意したいひっかけ

CRC方式では、次のようなひっかけにも注意します。

<table class="study-comparison study-comparison--stack" role="table" aria-label="ひっかけ表現となぜ注意する？">
  <thead role="rowgroup"><tr role="row"><th id="crc-table-4-c0" scope="col" role="columnheader">ひっかけ表現</th><th id="crc-table-4-c1" scope="col" role="columnheader">なぜ注意する？</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="crc-table-4-r0" scope="row" role="rowheader" headers="crc-table-4-c0">誤りを自動的に訂正する</th><td role="cell" headers="crc-table-4-r0 crc-table-4-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>CRC方式は主に誤り検出。訂正まで行うとは考えない</td></tr>
    <tr role="row"><th id="crc-table-4-r1" scope="row" role="rowheader" headers="crc-table-4-c0">データを暗号化する</th><td role="cell" headers="crc-table-4-r1 crc-table-4-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>CRC方式は誤り検出であり、暗号化ではない</td></tr>
    <tr role="row"><th id="crc-table-4-r2" scope="row" role="rowheader" headers="crc-table-4-c0">データを圧縮する</th><td role="cell" headers="crc-table-4-r2 crc-table-4-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>CRC方式はデータ量を減らす方式ではない</td></tr>
    <tr role="row"><th id="crc-table-4-r3" scope="row" role="rowheader" headers="crc-table-4-c0">受信側だけで誤り検査用データを作る</th><td role="cell" headers="crc-table-4-r3 crc-table-4-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>送信側で余りを付加し、受信側で確認する</td></tr>
    <tr role="row"><th id="crc-table-4-r4" scope="row" role="rowheader" headers="crc-table-4-c0">生成多項式ではなく合計値を使う</th><td role="cell" headers="crc-table-4-r4 crc-table-4-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>チェックサム方式の説明になりやすい</td></tr>
    <tr role="row"><th id="crc-table-4-r5" scope="row" role="rowheader" headers="crc-table-4-c0">誤りを必ず検出できる</th><td role="cell" headers="crc-table-4-r5 crc-table-4-c1"><span class="study-comparison__label" aria-hidden="true">なぜ注意する？</span>CRC方式でも、すべての誤りを必ず検出できるとは限らない</td></tr>
  </tbody>
</table>

特に、**CRC方式は暗号化でも圧縮でもない** という点は押さえておくと安心です。

CRC方式は、通信中にビット列が変わっていないかを確認するための仕組みです。  
データの内容を秘密にする仕組みではありません。

また、CRC方式は誤り検出能力が高い方式ですが、万能ではありません。  
FE試験では「誤り検出方式」として扱い、「必ずすべての誤りを検出する」とまでは考えないようにします。

## まとめ（試験直前用）

- CRC方式は、生成多項式による割り算の余りを付加して誤りを検出する方式
- 「生成多項式」「余り」「巡回冗長検査」が出たらCRC方式を疑う
- CRC方式は、主に誤り検出のための方式で、暗号化や圧縮ではない
- パリティビットならパリティチェック、合計値ならチェックサム、1ビット訂正ならハミング符号と切り分ける

## 関連記事

誤り制御方式は、似た用語を並べて切り分けると覚えやすくなります。

- [パリティチェックとは？偶数・奇数と垂直・水平パリティの考え方](/fe/parity-check/)
- [ハミング符号方式とは？1ビット誤りを訂正できる考え方](/fe/hamming-code/)
- [チェックサム方式とは？合計値で誤りを検出する方法](/fe/checksum/)

{% include fe_article_footer.html %}
