---
layout: page
title: RAIDとは？RAID0・RAID1・RAID5の違いを整理【基本情報技術者試験】
description: RAIDの基本と、基本情報技術者試験で重要なRAID0・RAID1・RAID5の違いを、ストライピング・ミラーリング・パリティの判断軸から整理して解説します。
permalink: /fe/raid-levels/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/raid-levels.png
  width: 1200
  height: 630
  alt: RAID0はデータを分散、RAID1は同じデータを複製、RAID5はデータとパリティを複数ディスクに分散して保存する比較図。
tags: [fe, fe-technology, computer-system, storage]
fe_section: テクノロジ系
fe_subsection: コンピュータ構成要素
fe_order: 42
date: 2026-09-16
last_modified_at: 2026-12-15
---

## まず結論

RAIDは、**複数のディスクを組み合わせて、性能や信頼性を高める技術**です。

基本情報技術者試験では、まず次の3つを区別できるようにすると判断しやすくなります。

- **RAID0：** ストライピング。高速化、冗長性なし。
- **RAID1：** ミラーリング。同じデータを複製し、信頼性を高める。
- **RAID5：** データとパリティを分散し、容量効率と信頼性を両立。

特に、問題文に**「ミラーリング」**と書かれていたら、RAID1を思い出すのが重要です。

このページは、**RAIDレベルごとの高速化・冗長性・容量の違い**を比較します。データを複数ディスクへ分散した図の読み方は、[ストライピングの配置図](/fe/disk-striping/)で確認できます。

<figure style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/raid-levels-mobile.png" width="1122" height="1402">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/raid-levels.png" width="1200" height="630" loading="lazy" decoding="async" alt="RAID0はデータを分散、RAID1は同じデータを複製、RAID5はデータとパリティを複数ディスクに分散して保存する比較図。" style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
</figure>

## 直感的な説明

RAIDを、複数のノートにデータを書く方法として考えてみます。

### RAID0：分担して書く

1冊の内容を2冊に分けて、同時に書きます。

```text
ディスクA：データの一部
ディスクB：データの一部
```

同時に処理できるため高速になりますが、どちらか1台が壊れると、データ全体を復元できなくなる可能性があります。

つまり、**速いけれど冗長性はありません**。

### RAID1：同じものを2冊に書く

同じ内容を2冊のノートに書きます。

```text
ディスクA：同じデータ
ディスクB：同じデータ
```

1台が故障しても、もう1台に同じデータが残っています。

これが**ミラーリング**です。

### RAID5：データと復元用情報を分散する

複数のディスクにデータを分けて保存しながら、復元に使う**パリティ**も分散して保存します。

```text
データ + パリティ
を複数ディスクに分散
```

1台のディスクが故障しても、残ったデータとパリティを使って復元できます。

## 定義・仕組み

### RAIDとは

RAID（Redundant Array of Independent Disks）は、複数のディスクを組み合わせて、1つの記憶装置のように扱う技術です。

目的はRAIDレベルによって異なりますが、主に次の2つがあります。

- 読み書き性能を高める
- ディスク障害に備えて信頼性を高める

RAIDは「使えば必ず安全になる」わけではありません。

例えばRAID0は性能向上を目的とした方式で、冗長性はありません。

### RAID0：ストライピング

RAID0は、データを複数のディスクに分散して書き込みます。

```text
データA → ディスク1
データB → ディスク2
データC → ディスク1
データD → ディスク2
```

複数のディスクを並行して使えるため、アクセス性能を向上させやすい方式です。

一方で、復元用の情報を持たないため、1台のディスクが故障するとデータを失う可能性があります。

```text
RAID0
→ ストライピング
→ 高速化
→ 冗長性なし
```

### RAID1：ミラーリング

RAID1は、同じデータを複数のディスクに書き込みます。

```text
ディスク1：ABC
ディスク2：ABC
```

この方式を**ミラーリング**といいます。

1台が故障しても、もう1台に同じデータが残っているため、信頼性を高められます。

ただし、同じデータを重複して保存するため、例えば同容量のディスク2台を使う場合、実際にデータ保存に使える容量はおおむね1台分です。

```text
RAID1
→ ミラーリング
→ 同じデータを複製
→ 信頼性が高い
```

### RAID5：分散パリティ

RAID5では、データを複数のディスクに分散するとともに、復元に使うパリティも各ディスクに分散して保存します。

1台のディスクが故障しても、残りのデータとパリティから失われたデータを復元できます。

```text
RAID5
→ ストライピング + 分散パリティ
→ 1台の故障に耐えられる
```

RAID1より容量を効率よく使いやすい一方で、パリティの計算や書込み処理が必要になります。

### 触って覚える：ディスクが1台故障したら

最初は「ディスク1を故障させる」を押し、ディスク1の内容とその下の結果を見てください。故障したまま「RAID1」「RAID5」に切り替えると、同じ故障に対する違いを比べられます。

<link rel="stylesheet" href="{{ '/assets/css/first-step-demos.css' | relative_url }}">
<div class="first-step-demo" data-first-step="raid" hidden>
  <fieldset>
    <legend>RAID方式</legend>
    <label><input type="radio" name="demo-raid-mode" value="0" checked> RAID0</label>
    <label><input type="radio" name="demo-raid-mode" value="1"> RAID1</label>
    <label><input type="radio" name="demo-raid-mode" value="5"> RAID5</label>
  </fieldset>
  <div class="first-step-demo__actions">
    <button type="button" data-action="fail">ディスク1を故障させる</button>
    <button type="button" data-action="reset">故障を解除</button>
  </div>
  <ul class="first-step-demo__disks" data-board aria-label="ディスクごとの内容"></ul>
  <p role="status" data-result></p>
</div>
<noscript><p>ディスク1台が故障すると、RAID0では失われたデータを復元できません。RAID1では同じデータの複製、RAID5では残りのデータとパリティから復元できます。</p></noscript>

ディスクの配置はデータの1組分です。RAID1は2台に同じ内容を保存する例、RAID5は3台のうち1台にこの組のパリティがある例です。RAID5では、組によってパリティの位置が変わります。

<script defer src="{{ '/assets/js/first-step-demos.js' | relative_url }}"></script>

### RAID0・RAID1・RAID5の実効容量を計算する

実効容量とは、重複データや復元用情報を除いて、利用者のデータを保存できる容量です。

同容量のディスクを $n$ 台、1台当たりのフォーマット後の容量を $C$ TBとします。管理領域などの追加消費は考えず、RAID1は2台ずつのミラーを組み合わせる試験用の容量モデルとします。

| RAID | 実効容量 |
|---|---|
| RAID0（2台以上） | $nC$ |
| RAID1（偶数台） | $nC/2$ |
| RAID5（3台以上） | $(n-1)C$ |

RAID1は同じデータを2重に保存するため、容量効率は50%です。RAID5はパリティが全ディスクに分散されますが、容量の合計ではディスク1台分を消費します。

### RAID1で必要なディスク台数を逆算する

例えば、1台2TBのディスクを使い、RAID1で6TBのデータを保存する場合を考えます。

1. データ用に6TB ÷ 2TB = 3台分が必要。
2. 同じデータの複製にも3台分が必要。
3. 合計6台のディスクが必要。

$$
\frac{6}{2}\times 2=6\text{台}
$$

必要容量が1台分の整数倍でない場合は、必要なミラーの組数を切り上げてから2倍します。例えば5TBを2TBのディスクで保存するなら、3組（6台）が必要です。

全ディスクに同一データを複製する多重ミラーでは、この2重ミラーの計算式とは異なります。

### 触って覚える：RAIDの容量計算

同じ台数・容量でRAID方式を切り替えると、実効容量はどう変わるでしょうか。操作して、データ用容量と冗長化に使う容量を比べてみましょう。

<div class="first-step-demo" data-raid-capacity hidden>
  <fieldset>
    <legend>RAID方式</legend>
    <label><input type="radio" name="raid-capacity-mode" value="0"> RAID0</label>
    <label><input type="radio" name="raid-capacity-mode" value="1" checked> RAID1</label>
    <label><input type="radio" name="raid-capacity-mode" value="5"> RAID5</label>
  </fieldset>
  <fieldset>
    <legend>1台の容量</legend>
    <label><input type="radio" name="raid-capacity-size" value="1" checked> 1TB</label>
    <label><input type="radio" name="raid-capacity-size" value="2"> 2TB</label>
    <label><input type="radio" name="raid-capacity-size" value="4"> 4TB</label>
  </fieldset>
  <p>ディスク台数：<strong data-count>8台</strong></p>
  <div class="first-step-demo__actions">
    <button type="button" data-action="decrease">台数を減らす</button>
    <button type="button" data-action="increase">台数を増やす</button>
    <button type="button" data-action="reset">初期状態に戻す</button>
  </div>
  <p data-constraint></p>
  <p role="status" data-result></p>
  <p data-calculation></p>
  <p>容量の内訳（ディスク1台分ずつの換算表示）</p>
  <ul class="first-step-demo__cards" data-board aria-label="容量の内訳"></ul>
  <p data-note></p>
</div>
<noscript><p>1TBのディスク8台では、RAID0は8TB、2重ミラーのRAID1は4TB、RAID5は7TBのデータを保存できます。</p></noscript>

<script defer src="{{ '/assets/js/raid-capacity-demo.js' | relative_url }}"></script>

## 科目Aでどう出る？

科目Aでは、RAIDレベルの特徴を説明文から判断する問題が出ます。

細かい数字を全部暗記するより、まず**キーワードを拾う**のが重要です。

### 「ミラーリング」が出たらRAID1

```text
同じデータを複数ディスクに保存
ミラーリング
冗長ディスクから復旧
```

このような説明なら、RAID1を考えます。

### 「ストライピング」「高速化」が出たらRAID0

```text
複数ディスクにデータを分散
並列に読み書き
性能向上
冗長性なし
```

このような説明なら、RAID0です。

### 「パリティを分散」が出たらRAID5

```text
データを分散
パリティも分散
1台故障しても復元可能
```

この組合せなら、RAID5を考えます。

### RAID0・RAID1・RAID5を比較する

| RAID | 主な仕組み | 主な目的 | 冗長性 |
|---|---|---|---|
| RAID0 | ストライピング | 高速化 | なし |
| RAID1 | ミラーリング | 信頼性向上 | あり |
| RAID5 | 分散パリティ | 容量効率と信頼性 | あり |

FEでは、この3つをまず確実に区別できるようにするのが効率的です。

### RAID2〜RAID5は「分割単位」と「復元情報の置き方」で見分ける

「データを複数のディスクに分散する」だけでは、RAID5とは判断できません。**データの分割単位**と**復元用情報をどこに置くか**をセットで確認します。

| RAID | データの分割単位 | 復元用情報の記録方法 |
|---|---|---|
| RAID2 | ビット単位 | ハミング符号（ECC）を複数のディスクに記録 |
| RAID3 | バイト単位 | パリティを専用の1台に記録 |
| RAID4 | ブロック単位 | パリティを専用の1台に記録 |
| **RAID5** | **ブロック単位** | **パリティを複数ディスクに分散** |

特に**RAID4とRAID5は、どちらもブロック単位でデータを分散します**。パリティを特定の1台に固定するならRAID4、複数のディスクに分散するならRAID5です。

RAID2のハミング符号（ECC）はエラー訂正用の情報です。パリティを使うRAID3〜5とは区別しましょう。

## どんな場面で使う？

RAIDは、サーバやストレージ装置など、複数のディスクを使う場面で利用されます。

目的によって選ぶ方式が変わります。

```text
速度を優先
→ RAID0

同じデータを複製して信頼性を高めたい
→ RAID1

容量効率と障害対策を両立したい
→ RAID5
```

ただし、RAIDはバックアップそのものではありません。

例えば、誤ってファイルを削除した場合、その削除結果もRAID構成内に反映されます。また、ランサムウェアや火災など、複数ディスクに同時に影響する障害には対応できない場合があります。

そのため、RAIDによる冗長化とバックアップは別に考えます。

## よくある誤解・混同

### RAIDならすべて障害に強い

違います。

RAID0には冗長性がありません。

```text
RAID0
→ 高速化
→ 障害対策ではない
```

### ミラーリングはRAID0

違います。

ミラーリングはRAID1です。

```text
RAID1
→ 1つのデータをもう1つ複製
→ mirror
```

試験では、この対応をすぐ思い出せるようにしておくと判断しやすくなります。

### RAID1は容量を2倍使える

同じデータを2台に保存するので、容量がそのまま2倍になるわけではありません。

例えば1TBのディスクを2台使ってRAID1を構成すると、実際に保存できるデータ容量はおおむね1TBです。

### RAID5はデータ専用のパリティディスクを1台置く

RAID5では、パリティを特定の1台に固定せず、複数のディスクに分散します。

「パリティを分散」という点が判断材料です。

### RAIDはバックアップと同じ

違います。

RAIDは主にディスク障害への耐性を高める仕組みです。

バックアップは、元データとは別にコピーを保存して、削除・破損・災害などから復旧できるようにする考え方です。

```text
RAID
→ 稼働を続けるための冗長化

バックアップ
→ 失ったデータを戻すためのコピー
```

## 標準資料で確認する

RAIDの用語や各レベルの定義を確認する一次資料として、Storage Networking Industry Association（SNIA）の技術資料があります。

- [SNIA：Dictionary](https://www.snia.org/education/online-dictionary)
- [SNIA：Common RAID Disk Data Format (DDF)](https://www.snia.org/tech_activities/standards/curr_standards/ddf)
- [IBM：RAID level descriptions - Servers](https://www.ibm.com/support/pages/raid-level-descriptions-servers)

RAIDはレベルによってデータ配置・冗長性・性能特性が異なります。また、RAIDはバックアップそのものではありません。

FE試験では実装仕様まで追わず、**RAID0＝ストライピング、RAID1＝ミラーリング、RAID5＝分散パリティ**という切り分けを優先します。

## 確認問題

### 問題1：必要なディスク台数

1台のフォーマット後の容量が2TBのディスクを用い、2重ミラーのRAID1で10TBのデータを保存する。管理領域の追加消費を考えない場合、最低何台必要か。

- ア：5台
- イ：6台
- ウ：8台
- エ：10台

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：エ（10台）**

データ用に5台分、複製用にも5台分が必要です。

$$
\frac{10}{2}\times 2=10\text{台}
$$

アは複製分を考慮していません。イ・ウも実効容量がそれぞれ6TB・8TBとなり、10TBに届きません。

</details>

### 問題2：RAID方式と実効容量

1台2TBのディスク6台を使用するとき、RAID0、2重ミラーのRAID1、RAID5の実効容量の組合せとして正しいものはどれか。管理領域の追加消費は考えない。

- ア：12TB、6TB、10TB
- イ：12TB、12TB、10TB
- ウ：6TB、12TB、10TB
- エ：12TB、6TB、8TB

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ア**

RAID0は全容量の12TB、RAID1は半分の6TB、RAID5はディスク1台分を除いた10TBです。

イ・ウはRAID1の複製容量を考慮していません。エはRAID5で2台分を差し引いており、RAID6の容量計算と混同しています。

</details>

## まとめ（試験直前用）

- RAIDは複数ディスクを組み合わせる技術
- RAID0はストライピングで高速化、冗長性なし
- RAID1はミラーリングで同じデータを複製
- RAID5はデータとパリティを分散
- 「ミラーリング」と出たらRAID1をまず考える
- 容量計算は、RAID0は全容量、2重ミラーのRAID1は半分、RAID5は1台分を引く
- RAIDとバックアップは別の仕組み

```text
RAID0
→ 分ける・速い

RAID1
→ 複製・ミラーリング

RAID5
→ 分散パリティ
```

{% include fe_article_footer.html %}
