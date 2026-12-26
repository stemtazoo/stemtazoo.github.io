---
layout: page
title: USBの転送モードとは？4種類の用途と違い【基本情報技術者試験】
description: "USBの転送タイプは、設定・制御を行うコントロール、大量データ向けのバルク、少量で応答性を重視するインタラプト、時間的な連続性を重視するアイソクロナスに分かれます。USBメモリやキーボードなどの用途を比較し、操作教材で通信の目的から適切な方式を選ぶ練習ができます。"
permalink: /fe/usb-transfer-modes/
tags: [fe, fe-technology, hardware, interface, usb]
fe_section: テクノロジ系
fe_subsection: コンピュータ構成要素
fe_order: 49
date: 2026-12-07
last_modified_at: 2026-12-26
related_articles:
  - /fe/usb/
  - /fe/usb-interface/
  - /fe/polling-control/
  - /fe/usb-hub/
---

<link rel="stylesheet" href="{{ '/assets/css/fe-usb-transfer-quiz.css' | relative_url }}">

## まず結論

USBの転送モード（転送タイプ）は、**通信の目的や時間的な制約に応じてデータを運ぶ4種類の方式**です。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="usb-transfer-mode">転送モード</th><th role="columnheader" scope="col" id="usb-transfer-criterion">判断の目印</th><th role="columnheader" scope="col" id="usb-transfer-example">代表例</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="usb-transfer-row-0" headers="usb-transfer-mode">コントロール</th><td role="cell" headers="usb-transfer-row-0 usb-transfer-criterion"><span class="study-comparison__label" aria-hidden="true">判断の目印</span>設定・制御</td><td role="cell" headers="usb-transfer-row-0 usb-transfer-example"><span class="study-comparison__label" aria-hidden="true">代表例</span>機器情報の取得</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="usb-transfer-row-1" headers="usb-transfer-mode">バルク</th><td role="cell" headers="usb-transfer-row-1 usb-transfer-criterion"><span class="study-comparison__label" aria-hidden="true">判断の目印</span>大量・正確</td><td role="cell" headers="usb-transfer-row-1 usb-transfer-example"><span class="study-comparison__label" aria-hidden="true">代表例</span>USBメモリ</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="usb-transfer-row-2" headers="usb-transfer-mode">インタラプト</th><td role="cell" headers="usb-transfer-row-2 usb-transfer-criterion"><span class="study-comparison__label" aria-hidden="true">判断の目印</span>少量・応答性</td><td role="cell" headers="usb-transfer-row-2 usb-transfer-example"><span class="study-comparison__label" aria-hidden="true">代表例</span>マウス、キーボード</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="usb-transfer-row-3" headers="usb-transfer-mode">アイソクロナス</th><td role="cell" headers="usb-transfer-row-3 usb-transfer-criterion"><span class="study-comparison__label" aria-hidden="true">判断の目印</span>時間的な連続性</td><td role="cell" headers="usb-transfer-row-3 usb-transfer-example"><span class="study-comparison__label" aria-hidden="true">代表例</span>USBマイク</td></tr>
  </tbody>
</table>

科目Aでは、単に転送速度の大小ではなく、**何を優先してデータを運ぶか**で判断します。

## 直感的な説明

パソコンにマウス、USBメモリ、USBマイクを接続した場面を考えます。

マウスの操作情報は少量ですが、反応が遅いと使いにくくなります。USBメモリのファイルは少し遅れても正確に届くことが大切です。マイクの音声は再生に間に合うように連続して届ける必要があります。

さらに、どの機器でも接続時の情報取得や設定が必要です。このように、同じUSB接続でも用途によって適した転送タイプが異なります。

## 定義・仕組み

### 4種類の転送タイプ

- **コントロール転送（Control）：** ホストが機器情報を取得したり設定を変更したりするために使います。
- **バルク転送（Bulk）：** 空いている通信帯域を利用してデータを転送します。誤りがあれば再送できる一方、転送完了時刻は保証されません。
- **インタラプト転送（Interrupt）：** ホストが周期的に通信機会を設け、少量のデータを応答性よく扱います。通信機会があっても、毎回データが発生するとは限りません。
- **アイソクロナス転送（Isochronous）：** 周期的な通信に必要な帯域を確保し、時間に依存するデータを扱います。転送エラー時の再送は行いません。

### 通信機会の違い

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 244" role="img" aria-label="コントロールは設定要求と応答、バルクは空き帯域、インタラプトは周期的な短い通信機会、アイソクロナスは周期的に確保した帯域" style="width:100%;height:auto;max-width:540px;display:block;margin:1rem auto;color:inherit">
  <g fill="currentColor" font-size="13">
    <text x="8" y="16">コントロール：要求・応答</text>
    <text x="8" y="70">バルク：空き帯域を利用</text>
    <text x="8" y="124">インタラプト：周期的に確認</text>
    <text x="8" y="178">アイソクロナス：周期的に帯域確保</text>
    <text x="255" y="237">時間 →</text>
  </g>
  <g stroke="currentColor" stroke-opacity=".45"><path d="M8 42 H310 M8 96 H310 M8 150 H310 M8 204 H310"/></g>
  <g fill="#64748b"><rect x="10" y="25" width="35" height="15" rx="2"/><rect x="58" y="25" width="52" height="15" rx="2"/><rect x="120" y="25" width="26" height="15" rx="2"/></g>
  <g fill="#2563eb"><rect x="10" y="79" width="70" height="15" rx="2"/><rect x="103" y="79" width="42" height="15" rx="2"/><rect x="220" y="79" width="80" height="15" rx="2"/></g>
  <g fill="none" stroke="#16a34a" stroke-width="2"><rect x="10" y="133" width="14" height="15"/><rect x="75" y="133" width="14" height="15"/><rect x="140" y="133" width="14" height="15"/><rect x="205" y="133" width="14" height="15"/><rect x="270" y="133" width="14" height="15"/></g>
  <g fill="#16a34a"><rect x="75" y="133" width="14" height="15"/><rect x="205" y="133" width="14" height="15"/></g>
  <g fill="#d97706"><rect x="10" y="187" width="35" height="15"/><rect x="75" y="187" width="35" height="15"/><rect x="140" y="187" width="35" height="15"/><rect x="205" y="187" width="35" height="15"/><rect x="270" y="187" width="35" height="15"/></g>
</svg>

模式図です。枠だけのインタラプト転送はデータがない通信機会を表します。長さや間隔は実際のパケット長・転送周期を示すものではありません。

USBの転送タイプは、[Microsoft Learn：USBエンドポイントとパイプ](https://learn.microsoft.com/en-us/windows-hardware/drivers/usbcon/usb-endpoints-and-their-pipes)で確認できます。規格の公式資料は[USB-IF：USB 2.0 Specification](https://www.usb.org/document-library/usb-20-specification)です。

## 科目Aでどう出る？

問題文から優先する条件を拾います。

- 機器の設定や状態取得 → コントロール転送
- 大量のファイルを正確に届ける → バルク転送
- 入力操作に素早く反応する → インタラプト転送
- 音声などを時間に合わせて届ける → アイソクロナス転送

### 確認問題

USBで連続した音声を取り込む。誤りがあったデータの再送より、後続の音声データを予定どおり届けることを優先したい。適切な転送タイプはどれか。

- ア：バルク転送
- イ：コントロール転送
- ウ：アイソクロナス転送
- エ：インタラプト転送

<details class="usb-answer" markdown="1">
<summary>▶ 正解と解説を見る（タップして開く）</summary>

**正解：ウ**

- ア：正確な大量データ転送向けで、転送時刻は保証されません。
- イ：機器情報の取得や設定向けです。
- ウ：時間に依存する連続データ向けです。
- エ：操作情報などの少量データに周期的な通信機会を設ける方式です。

</details>

## どんな場面で使う？

### 触って覚える：用途から転送モードを判断する

各事例を読み、4種類の転送モードから1つ選びましょう。回答すると正誤と理由が表示されます。最後に5問中の正解数を確認できます。

<script defer src="{{ '/assets/js/fe-usb-transfer-quiz.js' | relative_url }}"></script>

<div class="fe-learning-demo usb-quiz" data-usb-quiz hidden>
  <p data-usb-progress>第1問 / 5問</p>
  <p class="usb-quiz__question" data-usb-question tabindex="-1"></p>
  <div class="usb-quiz__choices" role="group" aria-label="転送モードの選択">
    <button type="button" class="usb-quiz__button" data-usb-choice="control">コントロール転送</button>
    <button type="button" class="usb-quiz__button" data-usb-choice="bulk">バルク転送</button>
    <button type="button" class="usb-quiz__button" data-usb-choice="interrupt">インタラプト転送</button>
    <button type="button" class="usb-quiz__button" data-usb-choice="isochronous">アイソクロナス転送</button>
  </div>
  <p class="usb-quiz__feedback" data-usb-feedback role="status" aria-atomic="true"></p>
  <div class="usb-quiz__actions">
    <button type="button" class="usb-quiz__button usb-quiz__next" data-usb-next disabled>次の問題</button>
    <button type="button" class="usb-quiz__button" data-usb-reset>最初から</button>
  </div>
</div>

<div data-usb-fallback markdown="1">

**事例1：** USB機器を接続した直後に、機器情報を取得する。

<details markdown="1" data-usb-case="control">
<summary>▶ 転送モードと理由を確認する（タップして開く）</summary>

コントロール転送。機器情報の取得や設定が目的です。

</details>

**事例2：** 外付け記憶装置へ大きなファイルをコピーする。

<details markdown="1" data-usb-case="bulk">
<summary>▶ 転送モードと理由を確認する（タップして開く）</summary>

バルク転送。完了時刻よりデータの正確性を重視します。

</details>

**事例3：** ゲームコントローラーのボタン操作を素早く伝える。

<details markdown="1" data-usb-case="interrupt">
<summary>▶ 転送モードと理由を確認する（タップして開く）</summary>

インタラプト転送。少量の操作情報を周期的な通信機会で扱います。

</details>

**事例4：** USBオーディオ機器へ音声を連続して送り、再送より時間的な連続性を優先する。

<details markdown="1" data-usb-case="isochronous">
<summary>▶ 転送モードと理由を確認する（タップして開く）</summary>

アイソクロナス転送。時間に依存するデータを扱い、エラー時に再送しません。

</details>

**事例5：** マウスに操作情報があるか、ホストが周期的に確認する。

<details markdown="1" data-usb-case="interrupt">
<summary>▶ 転送モードと理由を確認する（タップして開く）</summary>

インタラプト転送。毎回データが発生するとは限らず、周期的な通信機会を設けます。

</details>

</div>

一つのUSB機器が複数の転送タイプを利用することもあります。機器名だけでなく、実際に何を転送するかを考えましょう。

## よくある誤解・混同

### インタラプト転送はCPUへの割込みと同じ？

USBのインタラプト転送では、ホスト側が周期的に通信機会を設けます。周辺機器が任意の時刻にCPUへ割込みをかける仕組みそのものではありません。[ポーリング制御](/fe/polling-control/)との関係も整理すると理解しやすくなります。

### 周期的ならインタラプト転送とアイソクロナス転送は同じ？

異なります。操作に対する応答性を重視する場合はインタラプト転送、連続データを時間に合わせて届ける場合はアイソクロナス転送が代表的です。

### Low Speedなども4種類の転送モードに含まれる？

Low Speed、Full Speed、High Speedは通信速度の区分です。4種類の転送タイプは通信の目的や性質の区分であり、同じ分類ではありません。速度の詳細は[USBの速度区分とインタフェース比較](/fe/usb-interface/)で確認できます。なお、速度区分によって利用可能な転送タイプには制約があります。

## まとめ（試験直前用）

- コントロール：設定・制御
- バルク：大量データを正確に
- インタラプト：少量の操作情報と応答性
- アイソクロナス：音声などの時間的な連続性
- 通信速度の区分と転送タイプを混同しない

{% include fe_article_footer.html %}
