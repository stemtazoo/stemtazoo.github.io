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
<svg viewBox="0 0 320 225" role="img" aria-label="DRAMのメモリセル。ビット線からトランジスタを経由してコンデンサに接続し、ワード線でトランジスタを制御する。" style="width:100%;height:auto;">
  <rect x="4" y="4" width="312" height="217" rx="10" fill="#f8fafc" stroke="#94a3b8"/>
  <g fill="#1e293b" font-size="13">
    <text x="15" y="24">ビット線</text>
    <text x="112" y="24">ワード線</text>
    <text x="80" y="78">トランジスタ</text>
    <text x="194" y="105">コンデンサ</text>
    <text x="194" y="123">電荷を保持</text>
    <text x="80" y="153">読み書きの制御</text>
    <text x="194" y="204">基準電位</text>
  </g>
  <g fill="none" stroke="#334155" stroke-width="2.5" stroke-linecap="round">
    <path d="M42 34 V197 M42 105 H113 M113 105 H128 M154 105 H180 V146"/>
    <path d="M128 105 H154" stroke-width="5"/>
    <path d="M128 94 H154 M141 94 V34"/>
    <path d="M166 146 H194 M166 157 H194 M180 157 V184 H218"/>
  </g>
  <circle cx="42" cy="105" r="4" fill="#334155"/>
  <rect x="164" y="140" width="32" height="23" rx="4" fill="none" stroke="#0f766e" stroke-width="2"/>
</svg>
</div>

ビット線はデータを読み書きするための信号線、ワード線は対象のメモリセルを選択する信号線です。図は接続関係を示す簡略図です。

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
      <button type="button" data-dram-refresh style="min-height:44px;padding:8px 12px;">リフレッシュ</button>
      <button type="button" data-dram-off style="min-height:44px;padding:8px 12px;">電源OFF</button>
      <button type="button" data-dram-reset style="min-height:44px;padding:8px 12px;">電源ON・1を書込む</button>
    </div>
  </div>
  <p data-dram-status role="status" aria-live="polite">1を書き込んだ直後です。</p>
  <noscript><p>操作教材はJavaScriptが必要です。電荷量100から時間経過で80、60、40、20と減るモデルでは、60の時点でリフレッシュすると100に戻ります。20まで減ると元の1を保証できません。</p></noscript>
</div>
<script src="{{ '/assets/js/fe-dram-visualizer.js' | relative_url }}" defer></script>

見るポイント：電荷が減っても1を判別できるうちにリフレッシュすれば、情報を保持できます。判別できなくなった後では、元の1を保証できません。電源OFFでは情報を保持できません。

この教材は1を書き込んだセルを対象とする簡略モデルです。電荷の減少量・判定下限は実機の仕様ではありません。実際のDRAMでは電源を切った瞬間にすべての電荷がゼロになるとは限りませんが、データの保持は保証されません。

DRAMのメモリセルは比較的単純なので、同じ面積に多くのビットを集積しやすく、ビット単価を安くできます。そのため、大容量が必要な主記憶に広く使われています。

| 特徴 | DRAM |
|---|---|
| 揮発性 | あり。電源を切ると内容が消える |
| リフレッシュ | 必要 |
| 集積度 | 高くしやすい |
| ビット単価 | 安い |
| 速度 | SRAMより遅い |
| 主な用途 | 主記憶 |

このテーマは、基本情報技術者試験の「コンピュータシステム」や「メモリ」と関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、メモリの特徴を示す記述から、DRAM・SRAM・フラッシュメモリなどを選ぶ問題が出ます。

| 問題文の表現 | 選びたい用語 |
|---|---|
| コンデンサの電荷で1ビットを保持 | DRAM |
| フリップフロップ回路で情報を保持 | SRAM |
| リフレッシュが必要 | DRAM |
| 高集積化しやすく、ビット単価が安い | DRAM |
| 主記憶として使われる | DRAM |
| 高速で、リフレッシュ不要 | SRAM |
| キャッシュメモリに使われる | SRAM |
| 電源を切っても内容が残る | ROM・フラッシュメモリなど |
| ブロック単位で消去・書換えする | フラッシュメモリ |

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

| 混同 | 正しい切り分け |
|---|---|
| DRAMは電源を切っても内容を保持する | DRAMは揮発性なので、電源を切ると内容が消える |
| トランジスタが電荷を保持する | DRAMではコンデンサが記憶を担い、トランジスタは読み書きを制御する |
| DRAMはリフレッシュ不要 | リフレッシュが必要なのがDRAM |
| DRAMはキャッシュメモリに使われる | キャッシュメモリには高速なSRAMが代表的 |
| SRAMは不揮発性である | SRAMもDRAMも基本的に揮発性 |
| 高速ならDRAM | 高速なのはSRAM。DRAMは高集積・安価が強み |
| ブロック単位で消去するのがDRAM | ブロック単位で消去するのはフラッシュメモリ |

DRAMとSRAMは、どちらも電源を切ると内容が消える点に注意してください。

違いは、リフレッシュの有無、速度、集積度、価格、用途です。

| 比較項目 | DRAM | SRAM |
|---|---|---|
| リフレッシュ | 必要 | 不要 |
| 速度 | 遅い | 速い |
| 集積度 | 高くしやすい | 低くなりやすい |
| ビット単価 | 安い | 高い |
| 主な用途 | 主記憶 | キャッシュメモリ |

補足：抵抗値の変化を情報の保持に利用するメモリはReRAM（抵抗変化メモリ）です。一般的なDRAMのコンデンサによる記憶とは異なります。

## 確認問題（基本情報技術者試験対策）

電源が入っている間も、記憶した情報が時間とともに失われないよう定期的にリフレッシュを行うメモリがある。このメモリの一般的な1ビットの記憶セルで、情報の保持を担う素子はどれか。

- ア：トランジスタ（読み書き用スイッチ）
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