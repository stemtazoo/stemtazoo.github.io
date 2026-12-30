---
layout: page
title: パリティチェックとは？偶数パリティ・奇数パリティと16進数問題の解き方【基本情報技術者試験】
description: パリティチェックは、データ中の1の個数を偶数または奇数にそろえて通信の誤りを検出する方式です。7ビット文字コードにパリティビットを追加する計算を16進数の例で確認し、単純なパリティでは偶数個のビット誤りを見逃す理由や、垂直・水平パリティ、CRC、ハミング符号との違いを整理します。
permalink: /fe/parity-check/
tags: [fe, fe-technology, network, error-detection]
fe_section: テクノロジ系
fe_subsection: ネットワーク
fe_order: 30
date: 2026-06-25
last_modified_at: 2026-12-30
related_articles:
  - /fe/crc/
  - /fe/hamming-code/
  - /fe/checksum/
  - /fe/parity-circuit/
  - /fe/hex-binary-conversion/
---

## まず結論

パリティチェックとは、**データに1ビットの検査用ビットを付け、1の個数の偶奇を利用して誤りを検出する方式**です。

- **偶数パリティ**：データとパリティビットを合わせた1の総数を偶数にする。
- **奇数パリティ**：データとパリティビットを合わせた1の総数を奇数にする。

パリティビットは1ビット分の領域を追加するという意味で、値は `0` または `1` です。必ず1を付けるわけではありません。

単純なパリティチェックでは、奇数個のビットの反転を検出できますが、偶数個の反転は検出できません。

## 直感的な説明

偶数パリティで、4ビットのデータ `1011` を送る例を考えましょう。

1. 送信側：元データの1は3個なので、先頭にパリティビットの1を追加します。
2. 送信データ：`11011`（1が4個）になります。
3. 受信側：受信した5ビット全体の1を数え、偶数かどうかを確認します。

例えば、通信中に右端の1が0へ変化して `11010` になると、1の総数は3個に変わります。偶数パリティの規則に合わなくなるため、受信側で誤りを検出できます。

ただし、規則に合っていることは「誤りがない」という保証ではありません。

## 定義・仕組み

### 偶数パリティと奇数パリティ

元データ中の1の個数を数え、**パリティビットを含めた全体**が指定された偶奇になるように追加ビットを選びます。

<table class="study-comparison study-comparison--pair" role="table" aria-label="パリティビットの選び方">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="parity-mode-c0">元データの1の個数</th><th role="columnheader" scope="col" id="parity-mode-c1">偶数パリティ</th><th role="columnheader" scope="col" id="parity-mode-c2">奇数パリティ</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="parity-mode-r0" headers="parity-mode-c0">偶数個</th>
      <td role="cell" headers="parity-mode-r0 parity-mode-c1"><span class="study-comparison__label" aria-hidden="true">偶数パリティ</span><code>0</code> を追加</td>
      <td role="cell" headers="parity-mode-r0 parity-mode-c2"><span class="study-comparison__label" aria-hidden="true">奇数パリティ</span><code>1</code> を追加</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="parity-mode-r1" headers="parity-mode-c0">奇数個</th>
      <td role="cell" headers="parity-mode-r1 parity-mode-c1"><span class="study-comparison__label" aria-hidden="true">偶数パリティ</span><code>1</code> を追加</td>
      <td role="cell" headers="parity-mode-r1 parity-mode-c2"><span class="study-comparison__label" aria-hidden="true">奇数パリティ</span><code>0</code> を追加</td>
    </tr>
  </tbody>
</table>

例えば、7ビットのデータ `1011010` は1が4個です。偶数パリティなら `0`、奇数パリティなら `1` を追加します。

元データを数値として見たときの偶数・奇数ではなく、**ビット列の中にある1の個数**で判断するのがポイントです。

### 誤り検出の限界

偶数パリティで送信する8ビットを `01011010`（1が4個）とします。

- 誤りなし：`01011010` → 1が4個 → 規則に一致。
- 1ビット反転：`01011011` → 1が5個 → 誤りを検出。
- 2ビット反転：`01011001` → 1が4個 → 誤りを検出できない。

1ビットが反転するたびに、1の個数は1増えるか1減ります。そのため、反転の回数が奇数なら偶奇が変わり、偶数なら元の偶奇に戻ります。

<table class="study-comparison study-comparison--stack" role="table" aria-label="単純パリティの誤り検出条件">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="parity-errors-c0">同じ検査対象内の反転数</th><th role="columnheader" scope="col" id="parity-errors-c1">受信側の判定</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="parity-errors-r0" headers="parity-errors-c0">1ビット・奇数個</th>
      <td role="cell" headers="parity-errors-r0 parity-errors-c1"><span class="study-comparison__label" aria-hidden="true">受信側の判定</span>偶奇が変わるため検出できる。</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="parity-errors-r1" headers="parity-errors-c0">2ビット・偶数個</th>
      <td role="cell" headers="parity-errors-r1 parity-errors-c1"><span class="study-comparison__label" aria-hidden="true">受信側の判定</span>偶奇が変わらないため検出できない。</td>
    </tr>
  </tbody>
</table>

偶数パリティと奇数パリティで、単純なパリティチェックの誤り検出能力は変わりません。また、単一のパリティビットだけでは、誤り位置を特定して訂正することはできません。

### 触って覚える：送信するパリティビットと誤り検出

**見るポイント：** 送信前後のビット列と、受信側の1の総数が偶数・奇数の規則を満たすかを比べましょう。

1. 元の7ビットとパリティ方式を選び、追加するビットを予想して「8ビットで送信」を押します。
2. 送信した8ビットの左端（青い枠）がパリティビットです。残り7ビットが元データです。
3. 誤りなし・1ビット反転・2ビット反転のいずれかを選びます。反転する位置は固定で、黄色の枠で示します。
4. 検出できるか予想し、「受信側で確認」を押します。受信した1の個数と選んだパリティ方式を照合した結果が表示されます。

おすすめは、初期データのまま偶数パリティで送信し、1ビット反転と2ビット反転を順に試すことです。反転ボタンは毎回、元の送信データを基準に変更します。黄色の位置表示は教材用であり、実際の単純パリティ検査で誤り位置が分かるわけではありません。

<link rel="stylesheet" href="{{ '/assets/css/fe-parity-demo.css' | relative_url }}">

<div id="fe-parity-demo" class="fe-parity-demo" aria-label="パリティビットを追加して誤り検出を確かめる教材">
  <p class="fe-parity-demo__step">① 送るデータとパリティを選ぶ</p>
  <div class="fe-parity-demo__controls">
    <label for="fe-parity-preset">データ例
      <select id="fe-parity-preset">
        <option value="1011010">1011010（1が4個）</option>
        <option value="1111010">1111010（1が5個）</option>
        <option value="0000000">0000000（1が0個）</option>
        <option value="1111111">1111111（1が7個）</option>
      </select>
    </label>
    <label for="fe-parity-data">7ビットのデータ
      <input id="fe-parity-data" type="text" value="1011010" maxlength="7" pattern="[01]{7}" inputmode="text" spellcheck="false" autocomplete="off">
    </label>
    <label for="fe-parity-mode">パリティ方式
      <select id="fe-parity-mode">
        <option value="even">偶数パリティ</option>
        <option value="odd">奇数パリティ</option>
      </select>
    </label>
  </div>
  <p id="fe-parity-error" class="fe-parity-demo__error" role="alert" hidden></p>
  <p class="fe-parity-demo__step">② 先頭のパリティビットを予想して送る</p>
  <div class="fe-parity-demo__controls">
    <label for="fe-parity-guess-bit">追加されるパリティビットは？
      <select id="fe-parity-guess-bit">
        <option value="">予想しなくても進められます</option>
        <option value="0">0</option><option value="1">1</option>
      </select>
    </label>
  </div>
  <div class="fe-parity-demo__actions">
    <button type="button" id="fe-parity-send" class="fe-parity-demo__primary">8ビットで送信</button>
    <button type="button" id="fe-parity-reset">最初から</button>
  </div>
  <div class="fe-parity-demo__result">
    <p><strong>送信する8ビット：</strong><output id="fe-parity-sent-text">送信前（予想して送信ボタンを押してください）</output></p>
    <div id="fe-parity-sent" class="fe-parity-demo__bits" aria-hidden="true"></div>
    <p class="fe-parity-demo__hint">左端の青い枠がパリティビットです。</p>
  </div>
  <p class="fe-parity-demo__step">③ 通信中に誤りを入れる</p>
  <div class="fe-parity-demo__actions">
    <button type="button" id="fe-parity-none" disabled>誤りなし</button>
    <button type="button" id="fe-parity-one" disabled>1ビット反転</button>
    <button type="button" id="fe-parity-two" disabled>2ビット反転</button>
  </div>
  <div class="fe-parity-demo__result">
    <p><strong>受信した8ビット：</strong><output id="fe-parity-received-text">受信前</output></p>
    <div id="fe-parity-received" class="fe-parity-demo__bits" aria-hidden="true"></div>
    <p class="fe-parity-demo__hint">黄色の枠が通信中に反転したビットです（教材で反転位置が分かるよう表示しています）。実際の単純なパリティ検査で反転位置が分かるわけではありません。</p>
  </div>
  <p class="fe-parity-demo__step">④ 検出できるか予想して確かめる</p>
  <div class="fe-parity-demo__controls">
    <label for="fe-parity-guess-detect">受信側は誤りを検出する？
      <select id="fe-parity-guess-detect" disabled>
        <option value="">予想しなくても進められます</option>
        <option value="yes">検出する</option>
        <option value="no">検出しない</option>
      </select>
    </label>
  </div>
  <div class="fe-parity-demo__actions">
    <button type="button" id="fe-parity-check" class="fe-parity-demo__primary" disabled>受信側で確認</button>
  </div>
  <div class="fe-parity-demo__result">
    <p id="fe-parity-info">元データの1の個数：4個。追加するパリティビットを予想しましょう。</p>
    <p id="fe-parity-feedback" class="fe-parity-demo__feedback" role="status" aria-live="polite">パリティビットを予想しましょう。</p>
    <p id="fe-parity-verdict">送信前です。</p>
  </div>
</div>
<noscript>
  <p>JavaScriptが無効な場合も、本文の例で確認できます。7ビット <code>1111010</code> は1が5個なので、偶数パリティの先頭ビットは1、送信値は <code>11111010</code> です。1ビット反転は検出できますが、2ビット反転は偶奇が変わらず検出できません。</p>
</noscript>
<script src="{{ '/assets/js/fe-parity-demo.js' | relative_url }}" defer></script>

### 垂直パリティと水平パリティ

<table class="study-comparison study-comparison--stack" role="table" aria-label="垂直パリティと水平パリティ">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="parity-direction-c0">種類</th><th role="columnheader" scope="col" id="parity-direction-c1">検査する単位</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="parity-direction-r0" headers="parity-direction-c0">垂直パリティ</th>
      <td role="cell" headers="parity-direction-r0 parity-direction-c1"><span class="study-comparison__label" aria-hidden="true">検査する単位</span>文字などのデータ単位ごとに検査ビットを付ける。</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="parity-direction-r1" headers="parity-direction-c0">水平パリティ</th>
      <td role="cell" headers="parity-direction-r1 parity-direction-c1"><span class="study-comparison__label" aria-hidden="true">検査する単位</span>複数のデータを並べ、同じビット位置（列）ごとに検査ビットを付ける。</td>
    </tr>
  </tbody>
</table>

複数のデータを行列状に並べ、行と列の両方を偶数パリティで検査する例です。次の表は受信後、データ部分の2行目・2列目が反転した状態です（単一ビット誤りを仮定）。

| データ | 1列 | 2列 | 3列 | 行パリティ |
|---|---|---|---|---|
| 1行目 | 1 | 0 | 1 | 0 |
| 2行目 | 0 | **0** | 1 | 0 |
| 3行目 | 1 | 1 | 0 | 0 |
| 列パリティ | 0 | 0 | 0 | 0 |

スマホでは表を横にスクロールして行・列の対応を確認できます。

- 2行目：1が1個で奇数なので異常。
- 2列目：1が1個で奇数なので異常。
- 交点の0を1に戻すと、両方のパリティが一致します。

垂直水平パリティは、単一ビット誤りと分かっている場合、異常な行と列の交点から誤り位置を特定して訂正できます。複数ビット誤りまで常に訂正できるわけではありません。

## 科目Aでどう出る？

### 16進数で出題されたときの手順

7ビット文字コードの先頭にパリティビットを付ける問題では、次の順に解きます。

1. 偶数パリティか奇数パリティかを確認する。
2. 16進数を2進数に直す（16進数1桁は2進数4ビット）。
3. 元の7ビットに含まれる1を数える。
4. 先頭にパリティビットを付け、8ビットにする。
5. 8ビットを16進数に戻す。

16進数と2進数の変換に不安がある場合は、[16進数と2進数の変換](/fe/hex-binary-conversion/)も確認してください。

### 7ビット文字コードへ偶数パリティを付ける例

16進数 `5A` は2進数で `0101 1010` です。元の7ビットは `1011010` で1が4個なので、先頭に `0` を付けます。

**結果：** `0` + `1011010` → `0101 1010` → `5A`

0を追加しても8ビットになっていますが、16進数で表した数値は変わりません。

### 16進数 30・3F・7A の例

先頭に偶数パリティを追加する計算例です。IPAの[令和7年度12月実施分 修了認定試験（基本情報技術者試験に係る問題）問3](https://www.ipa.go.jp/shiken/about/gmcbt800000077l9-att/tokurei_Mondai_20251214_FE.pdf#page=4)でも、この3つの文字コードが扱われています。

計算の対応を保つため、表はスマホで横にスクロールできます。

| 元コード | 7ビット | 1の数 | 追加ビット | 8ビット結果 |
|---|---|---:|---:|---|
| `30` | `0110000` | 2 | 0 | `00110000` = `30` |
| `3F` | `0111111` | 6 | 0 | `00111111` = `3F` |
| `7A` | `1111010` | 5 | 1 | `11111010` = `FA` |

**答えは 30・3F・FA。** 7Aだけ1が奇数個なので先頭に1を追加し、FAになります。

### CRC・チェックサム・ハミング符号との切り分け

<table class="study-comparison study-comparison--stack" role="table" aria-label="誤り制御方式の違い">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="parity-methods-c0">方式</th><th role="columnheader" scope="col" id="parity-methods-c1">試験での判断の合図</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="parity-methods-r0" headers="parity-methods-c0">パリティチェック</th>
      <td role="cell" headers="parity-methods-r0 parity-methods-c1"><span class="study-comparison__label" aria-hidden="true">試験での判断の合図</span>1の個数の偶奇を利用して誤りを検出。</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="parity-methods-r1" headers="parity-methods-c0">CRC</th>
      <td role="cell" headers="parity-methods-r1 parity-methods-c1"><span class="study-comparison__label" aria-hidden="true">試験での判断の合図</span>生成多項式で割った余りを利用して誤りを検出。</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="parity-methods-r2" headers="parity-methods-c0">チェックサム</th>
      <td role="cell" headers="parity-methods-r2 parity-methods-c1"><span class="study-comparison__label" aria-hidden="true">試験での判断の合図</span>データの合計値や補数を利用して誤りを検出。</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="parity-methods-r3" headers="parity-methods-c0">ハミング符号</th>
      <td role="cell" headers="parity-methods-r3 parity-methods-c1"><span class="study-comparison__label" aria-hidden="true">試験での判断の合図</span>複数の検査ビットで、1ビット誤りの位置を特定して訂正。</td>
    </tr>
  </tbody>
</table>

## どんな場面で使う？

シリアル通信（UART・USART）やメモリなどで、データの誤りを簡易的に検出するためにパリティが使われることがあります。

例えば、[Microchipの公式技術資料「Parity」](https://onlinedocs.microchip.com/oxy/GUID-010260B4-17F3-4FE8-8E04-90F3705BF991-en-US-15/GUID-0E513134-A72C-4F19-A8EA-7558C1FE7357.html)では、USARTの送信側で偶数・奇数の規則に従ってパリティビットを生成し、受信側で一致しない場合にエラーフラグを設定する仕組みが説明されています。

実際の通信では、パリティビットの有無や送信順序は方式・設定によって異なります。この記事の16進数計算例では、問題の指定に従って7ビット文字コードの先頭へ付けています。

出題範囲は[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)のシラバスも参照してください。

## よくある誤解・混同

- **パリティビットを付ける＝必ず1を付ける？** いいえ。追加する値は0または1です。
- **偶数パリティでは偶数個の誤りを検出できる？** いいえ。偶数は正常時の1の総数を表します。
- **16進数のまま1を数えればよい？** いいえ。Aは2進数で `1010` なので、1は2個です。
- **検査結果が一致すれば元データと同じ？** いいえ。同じ検査対象内で偶数個のビットが反転しても一致します。
- **単純なパリティチェックで訂正できる？** いいえ。異常を知らせるだけで、反転位置を特定できません。

## 確認問題（FE試験対策）

7ビット文字コード `1001011` の先頭に奇数パリティビットを付けると、8ビットの値はどれか。

- ア. `01001011`
- イ. `11001011`
- ウ. `10010110`
- エ. `10010111`

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

元データの1は4個（偶数）です。奇数パリティにするには先頭に1を加えて5個にします。

- ア：1が4個で偶数のまま。
- イ：1が5個になり、元の7ビットも維持されている。
- ウ・エ：先頭に付加する条件に合わず、元の7ビットが維持されていない。

</details>

## まとめ（試験直前用）

- 偶数・奇数パリティは、追加後の全体の1の総数を指定の偶奇にする。
- 追加する1ビットの値は0または1。16進数の問題では一度2進数へ直す。
- 単純なパリティは奇数個の反転を検出できるが、偶数個の反転は検出できず、訂正もできない。
- 生成多項式ならCRC、合計値ならチェックサム、1ビット訂正ならハミング符号を判断の手掛かりにする。

{% include fe_article_footer.html %}
