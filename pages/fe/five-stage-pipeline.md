---
layout: page
title: 5段パイプラインとは？IF・ID・EX・MEM・WBの順番を整理【基本情報技術者試験】
description: 5段パイプラインを、IF・ID・EX・MEM・WBの順に命令を分割して処理する仕組みとして整理し、命令フェッチとデータメモリアクセスの違い、EXでのアドレス生成、科目Aの並べ替え問題を切る判断軸を解説します。
permalink: /fe/five-stage-pipeline/
redirect_from:
  - /fe/risc-five-stage-pipeline/
tags: [fe, fe-technology, computer-architecture, cpu]
fe_section: テクノロジ系
fe_subsection: コンピュータ構成要素
fe_order: 30
date: 2026-08-16
last_modified_at: 2026-12-03
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/five-stage-pipeline.png
  width: 1734
  height: 907
  alt: "5段パイプラインはIF（命令取得）、ID（命令解読）、EX（演算・アドレス生成）、MEM（データ読み書き）、WB（レジスタ書戻し）の順に進む。IFは命令、MEMはデータを扱う。"
---

## まず結論

5段パイプラインでは、1つの命令を次の5段階に分けて処理します。

```text
IF → ID → EX → MEM → WB
```

日本語では、次のように対応させると分かりやすいです。

```text
命令を取る
→ 命令を解読する
→ 演算する・アドレスを求める
→ データメモリにアクセスする
→ 結果を書き戻す
```

基本情報技術者試験では、**IF → ID → EX → MEM → WB の順番**と、それぞれの役割を対応させられることが重要です。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/five-stage-pipeline.png"
       width="1734" height="907" loading="lazy" decoding="async"
       alt="5段パイプラインはIF（命令取得）、ID（命令解読）、EX（演算・アドレス生成）、MEM（データ読み書き）、WB（レジスタ書戻し）の順に進む。IFは命令、MEMはデータを扱う。"
       style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

5段パイプラインは、仕事を5つの工程に分けて流れ作業にするイメージです。

例えば、工場で製品を作るときに、

```text
材料を受け取る
→ 作業内容を確認する
→ 加工する
→ 必要な部品を出し入れする
→ 完成品を所定の場所へ戻す
```

という工程に分ければ、前の製品が次の工程へ進んだあと、次の製品を最初の工程に入れられます。

CPUのパイプラインも同じで、命令をいくつかの段階に分け、**複数の命令の処理を少しずつ重ねて進める**ことで、処理効率を高めます。

ただし、FE試験の順序問題では、まず「複数命令を重ねる」という話よりも、**1命令の中で各段階がどの順に並ぶか**を押さえることを優先します。

## 定義・仕組み

代表的な5段パイプラインは、次の5ステージで構成されます。

| 略称 | 英語 | 主な役割 |
|---|---|---|
| IF | Instruction Fetch | 命令を取り出す |
| ID | Instruction Decode | 命令を解読し、レジスタを読み出す |
| EX | Execute | 演算やアドレス生成を行う |
| MEM | Memory Access | データメモリを読み書きする |
| WB | Write Back | 結果をレジスタへ書き戻す |

### IF：命令フェッチ

次に実行する命令を取り出します。

```text
プログラムカウンタ
↓
次の命令の場所を確認
↓
命令を読み出す
```

ここで取り出すのは、**処理対象のデータではなく命令そのもの**です。

CPUの一般的な命令実行サイクルは、[CPUの命令実行サイクル](/fe/cpu-instruction-cycle/)でも整理しています。

### ID：命令デコードとレジスタ読出し

読み出した命令を解読し、どの演算をするのか、どのレジスタを使うのかを判断します。

```text
命令を解読
＋
必要なレジスタの値を読み出す
```

5段パイプラインでは、**命令デコードとレジスタファイル読出しを同じステージで扱う**形がよく使われます。

### EX：実行とアドレス生成

演算を実行します。

例えば、加算命令なら足し算を行います。

また、ロード命令やストア命令では、メモリにアクセスするための**実効アドレスを計算**します。

```text
ベースアドレス + オフセット
→ アクセス先アドレスを求める
```

ここで重要なのは、**EXでアドレスを求め、MEMでそのアドレスへ実際にアクセスする**という順番です。

### MEM：メモリアクセス

ロード命令やストア命令などで、データメモリへアクセスします。

```text
ロード
→ メモリからデータを読む

ストア
→ メモリへデータを書く
```

すべての命令が必ずデータメモリを読み書きするわけではありません。

例えば、レジスタ同士の単純な加算なら、MEMステージでは実質的にメモリ操作を行わない場合があります。

### WB：書戻し

演算結果や、ロード命令で読み出した値をレジスタへ書き戻します。

```text
演算結果
または
メモリから読み出した値
↓
レジスタへ書き戻す
```

ここまでで1命令の処理が完了します。

このテーマは、基本情報技術者試験の「コンピュータ構成要素」と関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、5つの処理を並べ替える問題や、各ステージの役割を問う問題に注意します。

まずは、次の順番を基準にします。

```text
IF
命令フェッチ
↓
ID
命令デコード・レジスタ読出し
↓
EX
実行・アドレス生成
↓
MEM
メモリアクセス
↓
WB
書戻し
```

### 並べ替えは前後関係で切る

順番を忘れた場合は、処理の依存関係から復元できます。

```text
命令を取っていない
→ 解読できない

命令を解読していない
→ 何を実行するか分からない

アドレスを求めていない
→ その場所へメモリアクセスできない

結果が出ていない
→ 書戻しできない
```

したがって、

```text
フェッチ → デコード → 実行 → メモリアクセス → 書戻し
```

という流れになります。

### EXとMEMを混同しない

特に引っかかりやすいのが、ロード・ストア命令です。

```text
EX
→ アクセス先のアドレスを計算

MEM
→ そのアドレスのメモリを読み書き
```

**アドレス生成が先、実際のメモリアクセスが後**です。

### IFとMEMを混同しない

どちらもメモリから何かを読むイメージがあるため、混同しやすいです。

```text
IF
→ 命令を取り出す

MEM
→ 命令が扱うデータにアクセスする
```

「命令なのか、データなのか」で切り分けます。

### 触って覚える：5段パイプラインを1サイクルずつ動かす

**6命令を5段のパイプラインで処理すると、どの命令が同時に動くでしょうか？**

1. 命令数を選び、次のサイクルで完了している命令の数を予想します。
2. 「1サイクル進める」で、各命令がIF・ID・EX・MEM・WBのどこにいるかを確認します。
3. 5サイクル目には命令1がWB、命令5がIFです。前後に戻って違いを比べます。

この教材は**各ステージ1サイクル・途中停止なし**の基本モデルです。MEMにいる命令が必ずデータメモリを読み書きするという意味ではありません。

<link rel="stylesheet" href="{{ '/assets/css/fe-five-stage-pipeline-demo.css' | relative_url }}">

<div class="fe-pipe-demo" id="fe-pipe-demo">
  <p class="fe-pipe-demo__step">① 命令数と予想</p>
  <div class="fe-pipe-demo__controls">
    <label for="fe-pipe-count">命令数
      <select id="fe-pipe-count"><option value="1">1命令</option><option value="3">3命令</option><option value="6" selected>6命令</option><option value="10">10命令</option></select>
    </label>
    <label for="fe-pipe-guess">次のサイクルの完了命令数
      <select id="fe-pipe-guess"><option value="">予想なしで進む</option><option value="0">0</option><option value="1">1</option><option value="2">2</option><option value="3">3</option><option value="4">4</option><option value="5">5</option><option value="6">6</option><option value="7">7</option><option value="8">8</option><option value="9">9</option><option value="10">10</option></select>
    </label>
  </div>
  <p class="fe-pipe-demo__step">② 進める・戻る</p>
  <div class="fe-pipe-demo__actions">
    <button type="button" id="fe-pipe-next" class="fe-pipe-demo__primary">1サイクル進める</button>
    <button type="button" id="fe-pipe-back" disabled>1サイクル戻る</button>
    <button type="button" id="fe-pipe-finish">最終サイクルへ</button>
    <button type="button" id="fe-pipe-reset">最初から</button>
  </div>
  <div class="fe-pipe-demo__status">
    <p>現在：<output id="fe-pipe-cycle">0 / 10 サイクル</output></p>
    <p>完了：<output id="fe-pipe-completed">0 / 6 命令完了</output></p>
    <p id="fe-pipe-feedback" class="fe-pipe-demo__feedback" role="status" aria-live="polite">次のサイクルで命令1がIFに入ります。</p>
  </div>
  <p class="fe-pipe-demo__step">③ 命令とステージを確認</p>
  <p class="fe-pipe-demo__hint">行は命令、列はステージ。青いマスが現在の処理、—は処理していない状態です。</p>
  <div class="fe-pipe-demo__tablewrap">
    <table id="fe-pipe-table">
      <thead><tr><th scope="col">命令</th><th scope="col">IF</th><th scope="col">ID</th><th scope="col">EX</th><th scope="col">MEM</th><th scope="col">WB</th></tr></thead>
      <tbody><tr><th scope="row">命令1</th><td>—</td><td>—</td><td>—</td><td>—</td><td>—</td></tr></tbody>
    </table>
  </div>
  <div class="fe-pipe-demo__stage" id="fe-pipe-explanation"><p>命令はまだ処理を開始していません。</p></div>
</div>
<noscript><p>JavaScriptが無効な場合は、続く静的タイムチャートで確認できます。6命令は10サイクルで完了します。</p></noscript>
<script src="{{ '/assets/js/fe-five-stage-pipeline-demo.js' | relative_url }}" defer></script>

## パイプラインの処理サイクル数を求める

科目Aでは、ステージの順番だけでなく、**複数の命令を何サイクルで処理できるか**を問われることがあります。

例えば、次の条件を考えます。

```text
命令数：6
ステージ数：5
各ステージ：1サイクル
途中停止：なし
```

### まず図で考える

5段パイプラインを、1マス＝1サイクルとして並べると次のようになります。

<div class="fe-pipeline-chart" aria-label="5段パイプラインのタイムチャート">
  <div class="fe-pipeline-chart__scroll">
    <table class="fe-pipeline-chart__table">
      <thead>
        <tr>
          <th>命令＼サイクル</th>
          <th>1</th><th>2</th><th>3</th><th>4</th><th>5</th>
          <th>6</th><th>7</th><th>8</th><th>9</th><th>10</th>
        </tr>
      </thead>
      <tbody>
        <tr><th>命令1</th><td class="stage-if">IF</td><td class="stage-id">ID</td><td class="stage-ex">EX</td><td class="stage-mem">MEM</td><td class="stage-wb">WB</td><td></td><td></td><td></td><td></td><td></td></tr>
        <tr><th>命令2</th><td></td><td class="stage-if">IF</td><td class="stage-id">ID</td><td class="stage-ex">EX</td><td class="stage-mem">MEM</td><td class="stage-wb">WB</td><td></td><td></td><td></td><td></td></tr>
        <tr><th>命令3</th><td></td><td></td><td class="stage-if">IF</td><td class="stage-id">ID</td><td class="stage-ex">EX</td><td class="stage-mem">MEM</td><td class="stage-wb">WB</td><td></td><td></td><td></td></tr>
        <tr><th>命令4</th><td></td><td></td><td></td><td class="stage-if">IF</td><td class="stage-id">ID</td><td class="stage-ex">EX</td><td class="stage-mem">MEM</td><td class="stage-wb">WB</td><td></td><td></td></tr>
        <tr><th>命令5</th><td></td><td></td><td></td><td></td><td class="stage-if">IF</td><td class="stage-id">ID</td><td class="stage-ex">EX</td><td class="stage-mem">MEM</td><td class="stage-wb">WB</td><td></td></tr>
        <tr><th>命令6</th><td></td><td></td><td></td><td></td><td></td><td class="stage-if">IF</td><td class="stage-id">ID</td><td class="stage-ex">EX</td><td class="stage-mem">MEM</td><td class="stage-wb">WB</td></tr>
      </tbody>
    </table>
  </div>
  <div class="fe-pipeline-chart__legend" aria-label="ステージの凡例">
    <span class="stage-if">IF</span><small>フェッチ</small>
    <span class="stage-id">ID</span><small>デコード</small>
    <span class="stage-ex">EX</span><small>実行</small>
    <span class="stage-mem">MEM</span><small>メモリ</small>
    <span class="stage-wb">WB</span><small>書戻し</small>
  </div>
</div>

この図で見ると、**最初の命令が完成するのは5サイクル目**です。

その後はパイプラインに命令が並んでいるので、1サイクルごとに次の命令が完成します。

```text
5サイクル目  → 命令1 完了
6サイクル目  → 命令2 完了
7サイクル目  → 命令3 完了
8サイクル目  → 命令4 完了
9サイクル目  → 命令5 完了
10サイクル目 → 命令6 完了
```

したがって、

```text
最初の命令
5サイクル

＋

残り5命令
5サイクル

＝ 10サイクル
```

となります。

### 公式は図から導く

命令数を **N**、ステージ数を **D** とします。

最初の1命令を完成させるまでに D サイクル必要です。

その後、残りの N－1 命令は1サイクルごとに完成します。

```text
D + (N - 1)
= N + D - 1
```

したがって、各ステージが1サイクルで、途中停止がない場合は、

> **必要サイクル数 ＝ 命令数 ＋ ステージ数 － 1**

と求められます。

例えば20命令を5段パイプラインで処理するなら、

```text
20 + 5 - 1
= 24サイクル
```

です。

### なぜ「命令数 × ステージ数」ではない？

ここが典型的なひっかけです。

パイプラインを使わず、1命令を最後まで処理してから次の命令を始めるなら、

```text
5段 × 20命令
= 100サイクル
```

と考えられます。

しかし、パイプラインでは複数命令の処理を重ねます。

```text
パイプラインなし

命令1：IF → ID → EX → MEM → WB
                              ↓
命令2：                       IF → ID → EX → MEM → WB

パイプラインあり

命令1：IF → ID → EX → MEM → WB
命令2：     IF → ID → EX  → MEM → WB
命令3：          IF → ID  → EX  → MEM → WB
```

試験では、**「最初だけステージ数ぶん待ち、その後は1サイクルごとに完成」**と考えると、公式を忘れても復元できます。

> **注意：この式は、各ステージが1サイクルで、パイプラインの停止がないという条件で使います。**

## どんな場面で使う？

パイプラインは、CPUが命令処理の各段階を重ね合わせて実行し、単位時間当たりに処理できる命令数を増やすために使われます。

例えば、1命令ずつ5工程をすべて終えてから次の命令を始めるのではなく、各工程をずらして進めます。

```text
時刻1：命令A IF
時刻2：命令A ID   / 命令B IF
時刻3：命令A EX   / 命令B ID   / 命令C IF
```

このように、複数の命令が異なるステージに同時に存在できます。

ただし実際には、命令同士の依存関係や分岐などによって、理想どおりに流せないことがあります。

このような問題は**パイプラインハザード**と呼ばれます。

FE試験では、まず5段階の順番と役割を押さえ、その後に必要に応じてハザードや分岐による影響を学ぶと整理しやすいです。

## よくある誤解・混同

### 命令フェッチとメモリアクセスは同じ？

同じではありません。

```text
IF
→ 命令を取る

MEM
→ データを読み書きする
```

どちらも「メモリにアクセスする」と見えますが、**何を扱っているか**が違います。

### EXでメモリを読み出す？

5段パイプラインの基本的な整理では、EXは演算やアドレス生成を行う段階です。

ロード命令なら、

```text
EX
→ 読む場所を計算

MEM
→ その場所から読む
```

と切り分けます。

### WBは主記憶への書込み？

基本的な5段パイプラインでWBは、**レジスタへの書戻し**を表します。

一方、ストア命令で主記憶へデータを書き込む処理はMEMで行います。

```text
MEM
→ メモリへの書込み

WB
→ レジスタへの書戻し
```

「どこへ書くのか」を確認します。

### 5段パイプラインなら1命令が5倍速くなる？

そういう意味ではありません。

パイプラインの狙いは、1命令そのものの処理時間を単純に5分の1にすることではなく、**複数命令を重ねて処理してスループットを高めること**です。

```text
1命令を極端に速くする
→ ではない

複数命令を流れ作業で処理する
→ パイプライン
```

### CPUの命令実行サイクルと5段パイプラインは同じ？

関連は深いですが、学習上は分けて考えると整理しやすいです。

[CPUの命令実行サイクル](/fe/cpu-instruction-cycle/)では、命令を取り出して解読し、必要なデータを用意して実行するという基本の流れを扱います。

5段パイプラインでは、その流れを**IF・ID・EX・MEM・WBという段階に分けて並列的に進める構成**として捉えます。

## 公式技術資料で確認する

命令パイプラインの具体的な構成はCPUアーキテクチャによって異なります。実際のプロセッサの命令実行や最適化に関する公式資料として、IntelのOptimization Reference Manualがあります。

- [Intel：Optimization Reference Manual](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html)

実際のCPUは、FEで扱う単純な5段構成より複雑です。そのため、この記事の **IF → ID → EX → MEM → WB** は、CPU一般に必ずこの5段階が実装されるという意味ではなく、命令処理を理解するための代表的なモデルとして扱います。

FE試験では、**フェッチ → デコード → 実行 → メモリアクセス → 書戻し**という役割と順序を優先します。

## まとめ（試験直前用）

- 5段パイプラインの基本順序は **IF → ID → EX → MEM → WB**
- IFは命令フェッチ、IDは命令デコードとレジスタ読出し
- EXは演算・アドレス生成、MEMはデータメモリアクセス、WBはレジスタへの書戻し
- ロード・ストアでは **EXでアドレス生成 → MEMで実際にアクセス**
- IFは命令、MEMはデータを扱うと切り分ける
- パイプラインは1命令を5倍速くするのではなく、複数命令を重ねてスループットを高める仕組み
- 各ステージ1サイクル・停止なしなら、必要サイクル数は **命令数 + ステージ数 - 1**

{% include fe_article_footer.html %}
