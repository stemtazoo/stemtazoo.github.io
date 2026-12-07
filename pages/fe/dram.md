---
layout: page
title: DRAMとは？リフレッシュが必要な主記憶の仕組み【基本情報技術者試験】
description: DRAMを、コンデンサの電荷を定期的に補うリフレッシュが必要な揮発性メモリとして整理します。高集積化しやすく安価で主記憶に使われる理由と、SRAM・フラッシュメモリとの違いを科目Aの判断軸で解説します。
permalink: /fe/dram/
tags: [fe, fe-technology, computer-system]
fe_section: テクノロジ系
fe_subsection: コンピュータシステム
fe_order: 52
date: 2026-07-17
last_modified_at: 2026-12-07
---

## まず結論

DRAMは、**コンデンサに電荷を蓄えて情報を記憶する、揮発性の半導体メモリ**です。

電荷は少しずつ失われるため、内容を保つには**リフレッシュ**が必要です。基本情報技術者試験では、次の組合せを覚えると選択肢を切りやすくなります。

```text
リフレッシュが必要
＋
高集積化しやすい
＋
ビット単価が安い
＋
主記憶に使われる
→ DRAM
```

このページでは、**DRAMそのものの仕組み・リフレッシュ・主記憶としての特徴**を中心に扱います。SRAMとの違いを横並びで確認したい場合は、[SRAMとDRAMの違い](/fe/sram-dram/) を参照してください。

## 直感的な説明

DRAMは、穴の空いた小さなバケツに水をためているような記憶です。

```text
水が入っている
→ 1

水が入っていない
→ 0
```

ただし、バケツの水は少しずつ漏れます。そのままにすると、入っていたかどうか分からなくなります。

そこで、一定間隔で水を入れ直すように、電荷を補い直します。これが**リフレッシュ**です。

## 定義・仕組み

DRAMは、Dynamic Random Access Memoryの略です。

### 1ビットを記憶するメモリセル

一般的なDRAMのメモリセル（1ビットの記憶単位）は、1個のトランジスタと1個のコンデンサから構成されます。1T1C構造と呼ばれます。

<div style="max-width:420px;margin:1rem auto;">
<svg viewBox="0 0 320 280" role="img" aria-label="DRAMの1T1C構造の簡略図。ビット線とコンデンサの間にスイッチがあり、ワード線で制御する。" style="width:100%;height:auto;">
  <rect x="4" y="4" width="312" height="272" rx="10" fill="#f8fafc" stroke="#94a3b8"/>
  <g fill="#1e293b" font-size="13" text-anchor="middle">
    <text x="44" y="28">ビット線</text>
    <text x="143" y="28">ワード線</text>
    <text x="115" y="139" font-weight="bold">トランジスタ</text>
    <text x="115" y="157">読み書きの制御</text>
    <text x="251" y="166" font-weight="bold">コンデンサ</text>
    <text x="251" y="184">電荷を保持</text>
    <text x="190" y="254">基準電位</text>
  </g>
  <g fill="none" stroke="#334155" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <path d="M44 41 V232 M44 100 H111 M167 100 H190 V173"/>
    <path d="M111 100 H124 M154 100 H167 M124 100 L151 88"/>
    <circle cx="124" cy="100" r="3" fill="#f8fafc"/>
    <circle cx="154" cy="100" r="3" fill="#f8fafc"/>
    <path d="M143 41 V78" stroke-dasharray="4 4"/>
    <path d="M143 78 L139 72 M143 78 L147 72"/>
    <path d="M176 173 H204 M176 185 H204" stroke="#0f766e" stroke-width="3"/>
    <path d="M190 185 V232 M178 232 H202"/>
  </g>
  <circle cx="44" cy="100" r="4" fill="#334155"/>
</svg>
</div>

ビット線はデータを読み書きするための信号線、ワード線は対象のメモリセルを選択する信号線です。図ではトランジスタをスイッチとして簡略化し、ワード線による制御を破線で示しています。実際のMOSトランジスタの回路記号とは異なります。

- **コンデンサ**：電荷を蓄えて情報を保持する。
- **トランジスタ**：スイッチとしてコンデンサへの読み書きを制御する。

FE試験では、1ビットの情報をコンデンサの電荷の有無で表すと考えます。

```text
電荷あり
→ 1

電荷なし
→ 0
```

コンデンサの電荷は時間とともに失われるため、定期的に読み出して再び書き戻す処理が必要です。この処理をリフレッシュといいます。

リフレッシュは、すべてのビットを1にする処理ではありません。読み取った0または1の情報を保つ処理です。元の情報を判別できなくなる前に実行する必要があります。

### 触って覚える：DRAMの電荷とリフレッシュ

「時間を進める」を押して、1を記憶したコンデンサの電荷が減る様子を確認しましょう。電荷量は初期値を100とした教材用の相対値です。

<div data-dram-demo style="max-width:480px;margin:1rem auto;padding:1rem;border:1px solid #94a3b8;border-radius:10px;">
  <p><strong data-dram-power>電源：ON</strong></p>
  <svg viewBox="0 0 260 112" role="img" aria-label="コンデンサの電荷量の模式図" style="width:100%;max-width:280px;height:auto;display:block;margin:0 auto 12px;">
    <rect x="12" y="8" width="236" height="96" rx="8" fill="#f8fafc" stroke="#94a3b8"/>
    <g stroke="#334155" stroke-width="3" fill="none"><path d="M130 14 V35 M45 35 H215 M45 77 H215 M130 77 V98"/></g>
    <g data-dram-plates fill="#0f766e" font-size="17" text-anchor="middle">
      <g data-dram-pair="0"><text x="70" y="51">+</text><text x="70" y="72">−</text></g>
      <g data-dram-pair="1"><text x="100" y="51">+</text><text x="100" y="72">−</text></g>
      <g data-dram-pair="2"><text x="130" y="51">+</text><text x="130" y="72">−</text></g>
      <g data-dram-pair="3"><text x="160" y="51">+</text><text x="160" y="72">−</text></g>
      <g data-dram-pair="4"><text x="190" y="51">+</text><text x="190" y="72">−</text></g>
    </g>
  </svg>
  <p><strong>コンデンサの電荷量：</strong><span data-dram-charge>100</span> / 100</p>
  <div role="img" aria-label="電荷量のイメージ" style="position:relative;height:35px;border:2px solid #64748b;border-radius:5px;overflow:hidden;">
    <div data-dram-bar style="height:100%;width:100%;background:#0f766e;"></div>
    <div aria-hidden="true" style="position:absolute;left:40%;top:0;bottom:0;border-left:3px dashed #b45309;"></div>
  </div>
  <p>破線：1を判別できる下限（40）</p>
  <p><strong data-dram-bit>記憶：1</strong></p>
  <div data-dram-controls hidden style="margin:0.75rem 0;">
    <div style="display:flex;flex-wrap:wrap;gap:8px;">
      <button type="button" data-dram-step style="min-height:44px;padding:8px 12px;background:#0f766e;color:white;border:1px solid #0f766e;border-radius:5px;">時間を進める</button>
      <button type="button" data-dram-refresh style="min-height:44px;padding:8px 12px;border:1px solid #94a3b8;border-radius:5px;">リフレッシュ</button>
      <button type="button" data-dram-off style="min-height:44px;padding:8px 12px;border:1px solid #94a3b8;border-radius:5px;">電源OFF</button>
      <button type="button" data-dram-reset style="min-height:44px;padding:8px 12px;border:1px solid #94a3b8;border-radius:5px;">電源ON・1を書込む</button>
    </div>
  </div>
  <p data-dram-status role="status" aria-live="polite">1を書き込んだ直後です。</p>
  <noscript><p>操作教材はJavaScriptが必要です。電荷量100から時間経過で80、60、40、20と減るモデルでは、60の時点でリフレッシュすると100に戻ります。20まで減ると元の1を保証できません。</p></noscript>
</div>
<script src="{{ '/assets/js/fe-dram-visualizer.js' | relative_url }}" defer></script>

見るポイント：電荷が減っても1を判別できるうちにリフレッシュすれば、情報を保持できます。判別できなくなった後では、元の1を保証できません。電源OFFでは情報を保持できません。

この教材は1を書き込んだセルを対象とする簡略モデルです。電荷の減少量・判定下限は実機の仕様ではありません。実際のDRAMでは電源を切った瞬間にすべての電荷がゼロになるとは限りませんが、データの保持は保証されません。

DRAMのメモリセルは比較的単純なので、同じ面積に多くのビットを集積しやすく、ビット単価を安くできます。そのため、大容量が必要な主記憶に広く使われています。

<table class="study-comparison study-comparison--stack" role="table" aria-label="DRAMの特徴">
  <thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="dram-table-1-c0">特徴</th><th scope="col" role="columnheader" id="dram-table-1-c1">DRAM</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-1-r0">揮発性</th><td role="cell" headers="dram-table-1-r0 dram-table-1-c1"><span class="study-comparison__label" aria-hidden="true">DRAM</span>あり。電源を切ると内容が消える</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-1-r1">リフレッシュ</th><td role="cell" headers="dram-table-1-r1 dram-table-1-c1"><span class="study-comparison__label" aria-hidden="true">DRAM</span>必要</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-1-r2">集積度</th><td role="cell" headers="dram-table-1-r2 dram-table-1-c1"><span class="study-comparison__label" aria-hidden="true">DRAM</span>高くしやすい</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-1-r3">ビット単価</th><td role="cell" headers="dram-table-1-r3 dram-table-1-c1"><span class="study-comparison__label" aria-hidden="true">DRAM</span>安い</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-1-r4">速度</th><td role="cell" headers="dram-table-1-r4 dram-table-1-c1"><span class="study-comparison__label" aria-hidden="true">DRAM</span>SRAMより遅い</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-1-r5">主な用途</th><td role="cell" headers="dram-table-1-r5 dram-table-1-c1"><span class="study-comparison__label" aria-hidden="true">DRAM</span>主記憶</td></tr>
  </tbody>
</table>

このテーマは、基本情報技術者試験の「コンピュータシステム」や「メモリ」と関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、メモリの特徴を示す記述から、DRAM・SRAM・フラッシュメモリなどを選ぶ問題が出ます。

<table class="study-comparison study-comparison--stack" role="table" aria-label="科目Aの判断基準">
  <thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="dram-table-2-c0">問題文の表現</th><th scope="col" role="columnheader" id="dram-table-2-c1">選びたい用語</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-2-r0">コンデンサの電荷で1ビットを保持</th><td role="cell" headers="dram-table-2-r0 dram-table-2-c1"><span class="study-comparison__label" aria-hidden="true">選びたい用語</span>DRAM</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-2-r1">フリップフロップ回路で情報を保持</th><td role="cell" headers="dram-table-2-r1 dram-table-2-c1"><span class="study-comparison__label" aria-hidden="true">選びたい用語</span>SRAM</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-2-r2">リフレッシュが必要</th><td role="cell" headers="dram-table-2-r2 dram-table-2-c1"><span class="study-comparison__label" aria-hidden="true">選びたい用語</span>DRAM</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-2-r3">高集積化しやすく、ビット単価が安い</th><td role="cell" headers="dram-table-2-r3 dram-table-2-c1"><span class="study-comparison__label" aria-hidden="true">選びたい用語</span>DRAM</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-2-r4">主記憶として使われる</th><td role="cell" headers="dram-table-2-r4 dram-table-2-c1"><span class="study-comparison__label" aria-hidden="true">選びたい用語</span>DRAM</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-2-r5">高速で、リフレッシュ不要</th><td role="cell" headers="dram-table-2-r5 dram-table-2-c1"><span class="study-comparison__label" aria-hidden="true">選びたい用語</span>SRAM</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-2-r6">キャッシュメモリに使われる</th><td role="cell" headers="dram-table-2-r6 dram-table-2-c1"><span class="study-comparison__label" aria-hidden="true">選びたい用語</span>SRAM</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-2-r7">電源を切っても内容が残る</th><td role="cell" headers="dram-table-2-r7 dram-table-2-c1"><span class="study-comparison__label" aria-hidden="true">選びたい用語</span>ROM・フラッシュメモリなど</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-2-r8">ブロック単位で消去・書換えする</th><td role="cell" headers="dram-table-2-r8 dram-table-2-c1"><span class="study-comparison__label" aria-hidden="true">選びたい用語</span>フラッシュメモリ</td></tr>
  </tbody>
</table>

判断するときは、次の順番で見ると整理しやすいです。

```text
1. 電源を切ると消えるか
2. リフレッシュが必要か
3. 主な用途は主記憶かキャッシュか
4. 高集積・安価か、高速・高価か
```

```text
電源断で消える
＋
リフレッシュ必要
＋
主記憶
→ DRAM
```

```text
電源断で消える
＋
リフレッシュ不要
＋
高速
＋
キャッシュ
→ SRAM
```

電源を切っても内容を保持するメモリについては、[フラッシュメモリとは？EEPROM・SRAM・DRAMとの違い]({{ '/fe/flash-memory/' | relative_url }})で整理しています。

## どんな場面で使う？

DRAMは、コンピュータが実行中のプログラムやデータを一時的に置いておく主記憶に使われます。

```text
CPUが処理したいプログラムやデータ
        ↓
主記憶へ読み込む
        ↓
CPUが読み書きする
```

主記憶では、大容量と価格のバランスが重要です。DRAMはSRAMより遅いものの、高集積化しやすく安価なので、大容量の主記憶に向いています。

一方、CPUのすぐ近くで高速に使うキャッシュメモリには、一般に[SRAMとは？リフレッシュ不要で高速なキャッシュメモリ]({{ '/fe/sram/' | relative_url }})が使われます。

```text
大容量・安価を優先
→ DRAM

高速を優先
→ SRAM
```

## よくある誤解・混同

<table class="study-comparison study-comparison--stack" role="table" aria-label="よくある誤解">
  <thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="dram-table-3-c0">混同</th><th scope="col" role="columnheader" id="dram-table-3-c1">正しい切り分け</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-3-r0">DRAMは電源を切っても内容を保持する</th><td role="cell" headers="dram-table-3-r0 dram-table-3-c1"><span class="study-comparison__label" aria-hidden="true">正しい切り分け</span>DRAMは揮発性なので、電源を切ると内容が消える</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-3-r1">トランジスタが電荷を保持する</th><td role="cell" headers="dram-table-3-r1 dram-table-3-c1"><span class="study-comparison__label" aria-hidden="true">正しい切り分け</span>DRAMではコンデンサが記憶を担い、トランジスタは読み書きを制御する</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-3-r2">DRAMはリフレッシュ不要</th><td role="cell" headers="dram-table-3-r2 dram-table-3-c1"><span class="study-comparison__label" aria-hidden="true">正しい切り分け</span>リフレッシュが必要なのがDRAM</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-3-r3">DRAMはキャッシュメモリに使われる</th><td role="cell" headers="dram-table-3-r3 dram-table-3-c1"><span class="study-comparison__label" aria-hidden="true">正しい切り分け</span>キャッシュメモリには高速なSRAMが代表的</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-3-r4">SRAMは不揮発性である</th><td role="cell" headers="dram-table-3-r4 dram-table-3-c1"><span class="study-comparison__label" aria-hidden="true">正しい切り分け</span>SRAMもDRAMも基本的に揮発性</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-3-r5">高速ならDRAM</th><td role="cell" headers="dram-table-3-r5 dram-table-3-c1"><span class="study-comparison__label" aria-hidden="true">正しい切り分け</span>高速なのはSRAM。DRAMは高集積・安価が強み</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-3-r6">ブロック単位で消去するのがDRAM</th><td role="cell" headers="dram-table-3-r6 dram-table-3-c1"><span class="study-comparison__label" aria-hidden="true">正しい切り分け</span>ブロック単位で消去するのはフラッシュメモリ</td></tr>
  </tbody>
</table>

DRAMとSRAMは、どちらも電源を切ると内容が消える点に注意してください。

違いは、リフレッシュの有無、速度、集積度、価格、用途です。

<table class="study-comparison study-comparison--pair" role="table" aria-label="DRAMとSRAMの比較">
  <thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="dram-table-4-c0">比較項目</th><th scope="col" role="columnheader" id="dram-table-4-c1">DRAM</th><th scope="col" role="columnheader" id="dram-table-4-c2">SRAM</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-4-r0">リフレッシュ</th><td role="cell" headers="dram-table-4-r0 dram-table-4-c1"><span class="study-comparison__label" aria-hidden="true">DRAM</span>必要</td><td role="cell" headers="dram-table-4-r0 dram-table-4-c2"><span class="study-comparison__label" aria-hidden="true">SRAM</span>不要</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-4-r1">速度</th><td role="cell" headers="dram-table-4-r1 dram-table-4-c1"><span class="study-comparison__label" aria-hidden="true">DRAM</span>遅い</td><td role="cell" headers="dram-table-4-r1 dram-table-4-c2"><span class="study-comparison__label" aria-hidden="true">SRAM</span>速い</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-4-r2">集積度</th><td role="cell" headers="dram-table-4-r2 dram-table-4-c1"><span class="study-comparison__label" aria-hidden="true">DRAM</span>高くしやすい</td><td role="cell" headers="dram-table-4-r2 dram-table-4-c2"><span class="study-comparison__label" aria-hidden="true">SRAM</span>低くなりやすい</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-4-r3">ビット単価</th><td role="cell" headers="dram-table-4-r3 dram-table-4-c1"><span class="study-comparison__label" aria-hidden="true">DRAM</span>安い</td><td role="cell" headers="dram-table-4-r3 dram-table-4-c2"><span class="study-comparison__label" aria-hidden="true">SRAM</span>高い</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="dram-table-4-r4">主な用途</th><td role="cell" headers="dram-table-4-r4 dram-table-4-c1"><span class="study-comparison__label" aria-hidden="true">DRAM</span>主記憶</td><td role="cell" headers="dram-table-4-r4 dram-table-4-c2"><span class="study-comparison__label" aria-hidden="true">SRAM</span>キャッシュメモリ</td></tr>
  </tbody>
</table>

補足：抵抗値の変化を情報の保持に利用するメモリはReRAM（抵抗変化メモリ）です。一般的なDRAMのコンデンサによる記憶とは異なります。

## 確認問題（基本情報技術者試験対策）

電源が入っている間も、記憶した情報が時間とともに失われないよう定期的にリフレッシュを行うメモリがある。このメモリの一般的な1ビットの記憶セルで、情報の保持を担う素子はどれか。

- ア：トランジスタ
- イ：コンデンサ
- ウ：フリップフロップ回路
- エ：抵抗値が変化する記憶素子

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- ア：DRAMのトランジスタは読み書きを制御する。
- イ：コンデンサに蓄えた電荷で情報を保持する。電荷が減るためリフレッシュが必要になる。
- ウ：SRAMの代表的な記憶方式。
- エ：ReRAMの記憶原理。

</details>

## まとめ（試験直前用）

- DRAMは、コンデンサの電荷で情報を記憶する揮発性メモリ
- 一般的なセルは1トランジスタ・1コンデンサ。記憶を担うのはコンデンサ
- 電荷が失われるため、リフレッシュが必要
- メモリセルが単純で、高集積化しやすくビット単価が安い
- 主記憶にはDRAM、キャッシュメモリにはSRAM
- 電源を切っても保持するのは、フラッシュメモリなどの不揮発性メモリ
- **リフレッシュ・高集積・安価・主記憶ならDRAM**

{% include fe_article_footer.html %}