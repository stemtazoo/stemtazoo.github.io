---
layout: page
title: 記憶階層とは？レジスタ・キャッシュ・主記憶・SSD/HDDの速度順【基本情報技術者試験】
description: 記憶階層を、CPUレジスタ・L1/L2/L3キャッシュ・主記憶・SSD/HDDの速度と容量の違いから整理し、主記憶と補助記憶を操作から切り分ける判断基準も解説します。
permalink: /fe/memory-hierarchy/
tags: [fe, fe-technology, computer-architecture, memory]
fe_section: テクノロジ系
fe_subsection: コンピュータ構成要素
fe_order: 24
date: 2026-09-20
last_modified_at: 2026-12-28
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/memory-hierarchy.png
  width: 1200
  height: 630
  alt: レジスタ、L1・L2・L3キャッシュ、主記憶、SSD、HDDの順に、CPUに近いほど高速で小容量、離れるほど低速で大容量になる記憶階層を示す図。
---

<link rel="stylesheet" href="{{ '/assets/css/fe-visualizer.css' | relative_url }}">

## まず結論

記憶階層では、一般に**CPUに近い役割の記憶ほど高速で小容量、離れるほど低速で大容量**になります。

基本情報技術者試験では、次の順序を押さえると選択肢を切りやすくなります。

```text
高速
↑
CPUレジスタ
L1キャッシュ（1次キャッシュ）
L2キャッシュ（2次キャッシュ）
L3キャッシュ（3次キャッシュ）
主記憶
SSD
HDD
↓
低速
```

今回のように、

- CPUの2次キャッシュ
- CPUのレジスタ
- 磁気ディスク
- 主記憶

が並んでいれば、**最もアクセス時間が短いのはCPUレジスタ**です。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/memory-hierarchy.png" width="1200" height="630" loading="lazy" decoding="async" alt="レジスタ、L1・L2・L3キャッシュ、主記憶、SSD、HDDの順に、CPUに近いほど高速で小容量、離れるほど低速で大容量になる記憶階層を示す図。" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

机の上で仕事をすると考えてみます。

```text
手元に持っているメモ
→ レジスタ

机の引き出し
→ キャッシュ

本棚
→ 主記憶

倉庫
→ SSD / HDD
```

よく使うものほど近くに置いておけば、すぐ取り出せます。

同じようにコンピュータでも、CPUが頻繁に使う情報ほど高速な記憶領域に置くことで、処理を速くしています。

<div class="fe-learning-demo fe-memory-role-demo" aria-label="主記憶と補助記憶の役割比較">
  <p class="fe-learning-demo__title">主記憶と補助記憶を「作業机」と「倉庫」で分ける</p>
  <p class="fe-learning-demo__lead"><strong>見るポイント：</strong>「実行中のもの」なら主記憶、「保存しておくもの」なら補助記憶をまず疑います。</p>

  <div class="fe-memory-role-demo__grid">
    <section class="fe-memory-role-demo__card is-main" aria-label="主記憶">
      <span class="fe-memory-role-demo__badge">主記憶（RAM）</span>
      <strong>作業机</strong>
      <p>実行中のプログラムや、処理中のデータを置く。</p>
      <div class="fe-memory-role-demo__examples">アプリを開く<br>常駐プログラムを動かす</div>
    </section>

    <div class="fe-memory-role-demo__arrow" aria-hidden="true">⇄</div>

    <section class="fe-memory-role-demo__card is-storage" aria-label="補助記憶">
      <span class="fe-memory-role-demo__badge">補助記憶（SSD / HDD）</span>
      <strong>倉庫</strong>
      <p>ファイルやプログラムを、電源を切った後も保存する。</p>
      <div class="fe-memory-role-demo__examples">ファイルを保存<br>アーカイブ・ディスク管理</div>
    </section>
  </div>

  <p class="fe-learning-demo__hint">試験では、操作名そのものより「実行中の領域を空けたいのか」「保存領域を整理したいのか」で切り分けると迷いにくくなります。</p>
</div>

## 定義・仕組み

### CPUレジスタ

CPU内部にある、非常に高速で小容量の記憶領域です。

演算に使うデータやアドレス、命令に関する情報などを一時的に保持します。

```text
CPU内部
→ レジスタ
→ 最も高速
```

詳しくは、[CPUレジスタの役割](/fe/cpu-registers/)で整理しています。

### キャッシュメモリ

キャッシュメモリは、CPUと主記憶の速度差を埋めるための高速な記憶領域です。

一般に、

```text
L1
→ 最も高速・最小

L2
→ L1より大きい・少し遅い

L3
→ さらに大きい・さらに遅い
```

という関係になります。

詳しくは、[キャッシュメモリとは？](/fe/cache-memory/)で確認できます。

### 主記憶

主記憶は、実行中のプログラムやデータを保持する領域です。

一般にDRAMが使われます。

```text
CPU
↓
キャッシュ
↓
主記憶
```

という位置関係で理解すると分かりやすいです。

メモリ種類の違いは、[DRAM・SRAM・フラッシュメモリ・ROMの違い](/fe/memory-types/)で整理しています。

### SSD / HDD

SSDやHDDは、電源を切ってもデータを保持する補助記憶装置です。

主記憶より大容量にしやすい一方、アクセス時間は長くなります。

```text
主記憶
→ 実行中のデータ

SSD / HDD
→ 長期保存するデータ
```

磁気ディスクのアクセス時間は、[磁気ディスクのアクセス時間](/fe/magnetic-disk-access-time/)で確認できます。

## 記憶階層の考え方

記憶装置には、速度・容量・コストのトレードオフがあります。

<table class="study-comparison study-comparison--stack" role="table" aria-label="記憶装置ごとの速度、容量、1ビット当たりのコスト">
  <thead role="rowgroup">
    <tr role="row"><th id="fe-memory-hierarchy-tradeoff-c0" scope="col" role="columnheader">記憶装置</th><th id="fe-memory-hierarchy-tradeoff-c1" scope="col" role="columnheader">速度</th><th id="fe-memory-hierarchy-tradeoff-c2" scope="col" role="columnheader">容量</th><th id="fe-memory-hierarchy-tradeoff-c3" scope="col" role="columnheader">1ビット当たりのコスト</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="fe-memory-hierarchy-tradeoff-r0" scope="row" role="rowheader" headers="fe-memory-hierarchy-tradeoff-c0">レジスタ</th><td role="cell" headers="fe-memory-hierarchy-tradeoff-r0 fe-memory-hierarchy-tradeoff-c1"><span class="study-comparison__label" aria-hidden="true">速度</span>非常に速い</td><td role="cell" headers="fe-memory-hierarchy-tradeoff-r0 fe-memory-hierarchy-tradeoff-c2"><span class="study-comparison__label" aria-hidden="true">容量</span>非常に小さい</td><td role="cell" headers="fe-memory-hierarchy-tradeoff-r0 fe-memory-hierarchy-tradeoff-c3"><span class="study-comparison__label" aria-hidden="true">1ビット当たりのコスト</span>高い</td></tr>
    <tr role="row"><th id="fe-memory-hierarchy-tradeoff-r1" scope="row" role="rowheader" headers="fe-memory-hierarchy-tradeoff-c0">キャッシュ</th><td role="cell" headers="fe-memory-hierarchy-tradeoff-r1 fe-memory-hierarchy-tradeoff-c1"><span class="study-comparison__label" aria-hidden="true">速度</span>速い</td><td role="cell" headers="fe-memory-hierarchy-tradeoff-r1 fe-memory-hierarchy-tradeoff-c2"><span class="study-comparison__label" aria-hidden="true">容量</span>小さい</td><td role="cell" headers="fe-memory-hierarchy-tradeoff-r1 fe-memory-hierarchy-tradeoff-c3"><span class="study-comparison__label" aria-hidden="true">1ビット当たりのコスト</span>高い</td></tr>
    <tr role="row"><th id="fe-memory-hierarchy-tradeoff-r2" scope="row" role="rowheader" headers="fe-memory-hierarchy-tradeoff-c0">主記憶</th><td role="cell" headers="fe-memory-hierarchy-tradeoff-r2 fe-memory-hierarchy-tradeoff-c1"><span class="study-comparison__label" aria-hidden="true">速度</span>中程度</td><td role="cell" headers="fe-memory-hierarchy-tradeoff-r2 fe-memory-hierarchy-tradeoff-c2"><span class="study-comparison__label" aria-hidden="true">容量</span>大きい</td><td role="cell" headers="fe-memory-hierarchy-tradeoff-r2 fe-memory-hierarchy-tradeoff-c3"><span class="study-comparison__label" aria-hidden="true">1ビット当たりのコスト</span>中程度</td></tr>
    <tr role="row"><th id="fe-memory-hierarchy-tradeoff-r3" scope="row" role="rowheader" headers="fe-memory-hierarchy-tradeoff-c0">SSD / HDD</th><td role="cell" headers="fe-memory-hierarchy-tradeoff-r3 fe-memory-hierarchy-tradeoff-c1"><span class="study-comparison__label" aria-hidden="true">速度</span>遅い</td><td role="cell" headers="fe-memory-hierarchy-tradeoff-r3 fe-memory-hierarchy-tradeoff-c2"><span class="study-comparison__label" aria-hidden="true">容量</span>非常に大きい</td><td role="cell" headers="fe-memory-hierarchy-tradeoff-r3 fe-memory-hierarchy-tradeoff-c3"><span class="study-comparison__label" aria-hidden="true">1ビット当たりのコスト</span>安い</td></tr>
  </tbody>
</table>

この関係を、

```text
速い
→ 小さい
→ 高価

遅い
→ 大きい
→ 安価
```

と整理すると、記憶階層を理解しやすくなります。

## 科目Aでどう出る？

科目Aでは、記憶装置のアクセス時間や速度順を問う問題として出ます。

### まずCPUに近いものを探す

```text
レジスタ
→ CPU内部

キャッシュ
→ CPUと主記憶の間

主記憶
→ CPUの外側

SSD / HDD
→ 補助記憶
```

したがって、速度の順は、

```text
レジスタ
↓
キャッシュ
↓
主記憶
↓
SSD / HDD
```

と判断できます。

### 1次・2次・3次キャッシュとL1・L2・L3

まず名称を対応させます。

```text
1次キャッシュ ＝ L1
2次キャッシュ ＝ L2
3次キャッシュ ＝ L3
```

キャッシュ同士では、

```text
L1
→ 最速

L2
→ 次

L3
→ その次
```

と覚えます。

問題で「CPUの2次キャッシュ」と書かれていたら、L2キャッシュを指します。

レジスタよりは遅いですが、主記憶よりは高速です。

### 選択肢を切る判断表

<table class="study-comparison study-comparison--stack" role="table" aria-label="問題文の表現と記憶装置の判断">
  <thead role="rowgroup">
    <tr role="row"><th id="fe-memory-hierarchy-judgment-c0" scope="col" role="columnheader">問題文の表現</th><th id="fe-memory-hierarchy-judgment-c1" scope="col" role="columnheader">判断</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="fe-memory-hierarchy-judgment-r0" scope="row" role="rowheader" headers="fe-memory-hierarchy-judgment-c0">CPU内部で演算に直接使う</th><td role="cell" headers="fe-memory-hierarchy-judgment-r0 fe-memory-hierarchy-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>レジスタ</td></tr>
    <tr role="row"><th id="fe-memory-hierarchy-judgment-r1" scope="row" role="rowheader" headers="fe-memory-hierarchy-judgment-c0">CPUと主記憶の速度差を埋める</th><td role="cell" headers="fe-memory-hierarchy-judgment-r1 fe-memory-hierarchy-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>キャッシュ</td></tr>
    <tr role="row"><th id="fe-memory-hierarchy-judgment-r2" scope="row" role="rowheader" headers="fe-memory-hierarchy-judgment-c0">実行中のプログラムやデータを保持</th><td role="cell" headers="fe-memory-hierarchy-judgment-r2 fe-memory-hierarchy-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>主記憶</td></tr>
    <tr role="row"><th id="fe-memory-hierarchy-judgment-r3" scope="row" role="rowheader" headers="fe-memory-hierarchy-judgment-c0">電源断後も長期保存</th><td role="cell" headers="fe-memory-hierarchy-judgment-r3 fe-memory-hierarchy-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>SSD / HDD</td></tr>
  </tbody>
</table>

### 「主記憶」か「補助記憶」かを操作から切り分ける

古い過去問では、主記憶の効率的な利用について、ディスク操作と混ぜて問われることがあります。

このときは、まず **その操作が主記憶を直接使う話か、補助記憶を扱う話か** を確認します。

<table class="study-comparison study-comparison--stack" role="table" aria-label="問題文に出る操作と主記憶・補助記憶の判断">
  <thead role="rowgroup">
    <tr role="row"><th id="fe-memory-hierarchy-operation-c0" scope="col" role="columnheader">問題文に出る操作</th><th id="fe-memory-hierarchy-operation-c1" scope="col" role="columnheader">まず結び付けるもの</th><th id="fe-memory-hierarchy-operation-c2" scope="col" role="columnheader">判断</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th id="fe-memory-hierarchy-operation-r0" scope="row" role="rowheader" headers="fe-memory-hierarchy-operation-c0">不要なアプリやウィンドウを閉じる</th><td role="cell" headers="fe-memory-hierarchy-operation-r0 fe-memory-hierarchy-operation-c1"><span class="study-comparison__label" aria-hidden="true">まず結び付けるもの</span>主記憶</td><td role="cell" headers="fe-memory-hierarchy-operation-r0 fe-memory-hierarchy-operation-c2"><span class="study-comparison__label" aria-hidden="true">判断</span>実行中のプログラムが使う領域を減らす</td></tr>
    <tr role="row"><th id="fe-memory-hierarchy-operation-r1" scope="row" role="rowheader" headers="fe-memory-hierarchy-operation-c0">常駐プログラムを減らす</th><td role="cell" headers="fe-memory-hierarchy-operation-r1 fe-memory-hierarchy-operation-c1"><span class="study-comparison__label" aria-hidden="true">まず結び付けるもの</span>主記憶</td><td role="cell" headers="fe-memory-hierarchy-operation-r1 fe-memory-hierarchy-operation-c2"><span class="study-comparison__label" aria-hidden="true">判断</span>RAMの使用量を減らす</td></tr>
    <tr role="row"><th id="fe-memory-hierarchy-operation-r2" scope="row" role="rowheader" headers="fe-memory-hierarchy-operation-c0">ファイルをアーカイブする</th><td role="cell" headers="fe-memory-hierarchy-operation-r2 fe-memory-hierarchy-operation-c1"><span class="study-comparison__label" aria-hidden="true">まず結び付けるもの</span>補助記憶</td><td role="cell" headers="fe-memory-hierarchy-operation-r2 fe-memory-hierarchy-operation-c2"><span class="study-comparison__label" aria-hidden="true">判断</span>保存ファイルを整理・保管する</td></tr>
    <tr role="row"><th id="fe-memory-hierarchy-operation-r3" scope="row" role="rowheader" headers="fe-memory-hierarchy-operation-c0">デフラグを行う</th><td role="cell" headers="fe-memory-hierarchy-operation-r3 fe-memory-hierarchy-operation-c1"><span class="study-comparison__label" aria-hidden="true">まず結び付けるもの</span>補助記憶</td><td role="cell" headers="fe-memory-hierarchy-operation-r3 fe-memory-hierarchy-operation-c2"><span class="study-comparison__label" aria-hidden="true">判断</span>HDD上のファイル配置を整理する</td></tr>
    <tr role="row"><th id="fe-memory-hierarchy-operation-r4" scope="row" role="rowheader" headers="fe-memory-hierarchy-operation-c0">ディスクのエラーを検査する</th><td role="cell" headers="fe-memory-hierarchy-operation-r4 fe-memory-hierarchy-operation-c1"><span class="study-comparison__label" aria-hidden="true">まず結び付けるもの</span>補助記憶</td><td role="cell" headers="fe-memory-hierarchy-operation-r4 fe-memory-hierarchy-operation-c2"><span class="study-comparison__label" aria-hidden="true">判断</span>ファイルシステムやディスク側を確認する</td></tr>
  </tbody>
</table>

試験中は、次のように短く置き換えると判断しやすくなります。

```text
実行中・アプリ・常駐・RAM
→ 主記憶

保存・ファイル・アーカイブ・ディスク
→ 補助記憶
```

なお、古い問題では「デスクトップ上の利用頻度の少ないアイコンを削除する」といった表現が、主記憶の利用を軽くする選択肢として扱われることがあります。

現在のPCで主記憶を空ける方法としては、**ショートカットアイコンを削除することより、不要なアプリやブラウザタブを閉じる、不要な常駐プログラムを減らす**と考える方が直接的です。

そのため古い過去問では、表現をそのまま実務のベストプラクティスとして覚えるより、**ほかの選択肢が補助記憶の操作かどうかを先に切る**のがおすすめです。

アーカイブとの違いは、[アーカイブとは？](/fe/archive/)でも整理しています。

## どんな場面で使う？

記憶階層の考え方は、コンピュータの処理を高速化するために使われます。

例えば、CPUが毎回HDDから直接データを読むと、処理は非常に遅くなります。

そこで、

```text
よく使うデータ
→ レジスタ・キャッシュ

実行中のデータ
→ 主記憶

長期保存
→ SSD / HDD
```

と役割分担します。

## よくある誤解・混同

### CPUに物理的に近ければ必ず速い？

単純に物理距離だけで決まるわけではありません。

FEでは、

> **記憶階層としてCPUに近い位置の記憶ほど高速な傾向がある**

と理解するのが安全です。

実際の速度は、回路構成、接続方式、CPU設計などにも左右されます。

### 主記憶はキャッシュより速い？

逆です。

```text
キャッシュ
→ CPUと主記憶の速度差を埋めるための高速記憶

主記憶
→ キャッシュより遅い
```

### L2キャッシュはレジスタより速い？

通常はレジスタの方が高速です。

```text
レジスタ
→ CPU内部で直接使う

L2キャッシュ
→ レジスタより大きいが、速度は遅い
```

### SSDは主記憶より速い？

主記憶の方が高速です。

```text
主記憶
→ 実行中のデータを高速に扱う

SSD
→ 永続保存
```

SSDはHDDより高速ですが、主記憶とは役割も速度も異なります。

## まとめ（試験直前用）

- 記憶階層は、**高速・小容量・高価 ↔ 低速・大容量・安価**の関係で考える
- 最も高速なのはCPUレジスタ
- キャッシュはCPUと主記憶の速度差を埋める
- **1次＝L1、2次＝L2、3次＝L3**
- L1 → L2 → L3の順に一般に遅く・大容量になる
- 主記憶はキャッシュより遅く、SSD/HDDより速い
- SSD/HDDは長期保存向け
- **実行中のアプリ・常駐 → 主記憶、保存ファイル・ディスク操作 → 補助記憶**で切り分ける
- 古い過去問の表現は、現在の実務上の操作と分けて読む
- FEでは、**レジスタ → キャッシュ → 主記憶 → SSD/HDD**の順をまず押さえる

```text
最速
→ レジスタ

次
→ キャッシュ

その次
→ 主記憶

長期保存
→ SSD / HDD
```

{% include fe_article_footer.html %}
