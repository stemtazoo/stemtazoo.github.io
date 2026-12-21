---
layout: page
title: ターンアラウンドタイムとは？到着時刻・待ち時間・処理時間の計算方法【基本情報技術者試験】
description: ターンアラウンドタイムを、ジョブの到着から完了までに要する時間として整理します。到着時刻・開始時刻・完了時刻・待ち時間・処理時間の関係と、到着順実行の計算手順を科目A向けに解説します。
permalink: /fe/turnaround-time/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/turnaround-time.png
  width: 1200
  height: 630
  alt: "ジョブCは3秒に到着、11秒に処理開始、14秒に完了。待ち時間8秒と処理時間3秒を合わせたターンアラウンドタイムは11秒。"
tags: [fe, fe-technology, computer-system, scheduling]
fe_section: テクノロジ系
fe_subsection: コンピュータシステム
fe_order: 70
date: 2026-08-05
last_modified_at: 2026-12-22
---

## まず結論

**ターンアラウンドタイム（TAT：Turnaround Time）**とは、処理を要求してから処理が完了するまでの全体の時間です。ジョブのスケジューリングでは、**ジョブが到着してから完了するまでの時間**を指します。

<picture>
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/turnaround-time.png"
       width="1200" height="630"
       alt="ジョブCは3秒に到着、11秒に処理開始、14秒に完了。待ち時間8秒と処理時間3秒を合わせたターンアラウンドタイムは11秒。"
       loading="lazy"
       decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

計算式は次のとおりです。

```text
ターンアラウンドタイム
=
完了時刻 − 到着時刻
```

ここで扱う、入出力待ちや実行途中の中断を考えないジョブでは、待ち時間と処理時間に分けると、次のようにも表せます。

```text
ターンアラウンドタイム
=
待ち時間 ＋ 処理時間
```

基本情報技術者試験では、完了時刻だけを見るのではなく、**対象ジョブの到着時刻を引く**ことが重要です。

レスポンスタイム（応答時間）と区別するときは、測定の終点に注目しましょう。ジョブのスケジューリングでは、最初に実行されるまでの時間が応答時間、完了までの時間がターンアラウンドタイムです。オンライン処理では入力完了から出力開始までを応答時間とする場合もあるため、設問の測定区間を確認します。

## 直感的な説明

病院の受付を考えると分かりやすいです。

患者が受付に来てから、診察が終わるまでには、次の二つの時間があります。

```text
診察が始まるまで待つ時間
＋
実際に診察を受ける時間
```

この合計が、システムでいうターンアラウンドタイムに相当します。

```text
到着
↓ 待ち時間
処理開始
↓ 処理時間
完了
```

つまり、ターンアラウンドタイムは、CPUを実際に使っている時間だけではありません。

待ち時間も含めた、到着から完了までの全体時間です。

## 定義・仕組み

ここでは、各ジョブが実行を開始すると中断されずに完了する単純なモデルを考えます。ジョブの処理では、主に次の時刻を使います。

<table class="study-comparison study-comparison--stack" role="table" aria-label="用語・意味">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="fe-turnaround-time-definition-c0">用語</th><th role="columnheader" scope="col" id="fe-turnaround-time-definition-c1">意味</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-turnaround-time-definition-r0" headers="fe-turnaround-time-definition-c0">到着時刻</th>
      <td role="cell" headers="fe-turnaround-time-definition-r0 fe-turnaround-time-definition-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>ジョブがシステムへ到着した時刻</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-turnaround-time-definition-r1" headers="fe-turnaround-time-definition-c0">開始時刻</th>
      <td role="cell" headers="fe-turnaround-time-definition-r1 fe-turnaround-time-definition-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>ジョブの実行が始まった時刻</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-turnaround-time-definition-r2" headers="fe-turnaround-time-definition-c0">完了時刻</th>
      <td role="cell" headers="fe-turnaround-time-definition-r2 fe-turnaround-time-definition-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>ジョブの実行が終わった時刻</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-turnaround-time-definition-r3" headers="fe-turnaround-time-definition-c0">処理時間</th>
      <td role="cell" headers="fe-turnaround-time-definition-r3 fe-turnaround-time-definition-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>実際にCPUなどを使って処理した時間</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-turnaround-time-definition-r4" headers="fe-turnaround-time-definition-c0">待ち時間</th>
      <td role="cell" headers="fe-turnaround-time-definition-r4 fe-turnaround-time-definition-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>到着後、実行開始まで待った時間</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="fe-turnaround-time-definition-r5" headers="fe-turnaround-time-definition-c0">ターンアラウンドタイム</th>
      <td role="cell" headers="fe-turnaround-time-definition-r5 fe-turnaround-time-definition-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>到着から完了までの時間</td>
    </tr>
  </tbody>
</table>

### 待ち時間の計算

実行途中の中断がない場合、待ち時間は次の式で求めます。

```text
待ち時間
=
開始時刻 − 到着時刻
```

### ターンアラウンドタイムの計算

ターンアラウンドタイムは、次の式で求めます。

```text
ターンアラウンドタイム
=
完了時刻 − 到着時刻
```

開始から完了までが処理時間なので、次の関係も成り立ちます。

```text
完了時刻 − 到着時刻
=
（開始時刻 − 到着時刻）
＋
（完了時刻 − 開始時刻）
```

つまり、

```text
ターンアラウンドタイム
=
待ち時間 ＋ 処理時間
```

です。

ラウンドロビンのように実行途中で中断される方式では、再び実行されるまでの待ち時間も発生します。その場合、最初の開始時刻と到着時刻の差だけでは総待ち時間を求められません。ターンアラウンドタイムは、引き続き完了時刻から到着時刻を引いて求めます。

### 多重度1とは

多重度1とは、**同時に実行できるジョブが一つだけ**という意味です。

一つのジョブが実行中なら、後から到着したジョブは待ちます。

```text
ジョブAを実行中
↓
ジョブBが到着
↓
Bは待つ
```

到着順に実行する条件なら、先に到着したジョブから順番に処理します。

このテーマは、基本情報技術者試験の「コンピュータシステム」に関係します。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)から確認できます。

## 科目Aでどう出る？

科目Aでは、複数のジョブについて、到着時刻と処理時間が与えられ、特定ジョブの待ち時間やターンアラウンドタイムを求める問題が出ます。

### まず実行順を決める

到着順に実行する場合は、到着時刻の早い順に並べます。

例えば、次の3ジョブを考えます。

| ジョブ | 到着時刻 | 処理時間 |
|---|---:|---:|
| A | 0秒 | 5秒 |
| B | 2秒 | 6秒 |
| C | 3秒 | 3秒 |

多重度1で到着順実行なら、順番は次です。

```text
A → B → C
```

### 開始時刻と完了時刻を求める

| ジョブ | 到着 | 開始 | 完了 |
|---|---:|---:|---:|
| A | 0 | 0 | 5 |
| B | 2 | 5 | 11 |
| C | 3 | 11 | 14 |

時系列で書くと、次のようになります。

```text
時刻 0        5           11      14
     |--- A ---|----- B -----|-- C --|
```

### 対象ジョブの到着時刻を引く

ジョブCのターンアラウンドタイムは、

```text
完了時刻 − 到着時刻
=
14 − 3
=
11秒
```

です。

システム全体の開始時刻0秒から数えるのではなく、**ジョブCが到着した3秒から数える**のがポイントです。

### 作業表を作る

試験中は、次の4列を書くと整理しやすくなります。

| ジョブ | 到着 | 開始 | 完了 |
|---|---:|---:|---:|
| A |  |  |  |
| B |  |  |  |
| C |  |  |  |

その後、聞かれている時間に応じて計算します。

```text
待ち時間
→ 開始 − 到着

ターンアラウンドタイム
→ 完了 − 到着
```

## どんな場面で使う？

ターンアラウンドタイムは、処理要求を出してから結果が得られるまでの全体時間を評価するときに使います。

### バッチ処理

大量のデータをまとめて処理するバッチ処理では、ジョブを投入してから結果が得られるまでの時間を確認します。

```text
ジョブ投入
↓
待ち行列
↓
実行
↓
結果出力
```

この全体が長いと、利用者は結果を得るまで長く待つことになります。

### ジョブスケジューリングの比較

実行順序の決め方によって、各ジョブの待ち時間やターンアラウンドタイムは変わります。

例えば、次のような方式があります。

- 到着順
- [処理時間の短い順（処理時間順方式）](/fe/shortest-job-first-scheduling/)
- 優先度順
- ラウンドロビン

同じジョブでも、スケジューリング方式が違えば完了時刻が変わります。

### システム性能の評価

処理速度だけでなく、待ち時間を含めて利用者がどれだけ待つかを見る指標として使われます。

ただし、対話型システムでは、最初の応答が返るまでの**応答時間**も重要です。

## よくある誤解・混同

### 誤解1：完了時刻がそのままターンアラウンドタイム

完了時刻は、時間軸上の位置です。

ターンアラウンドタイムは、到着から完了までの長さです。

```text
完了時刻
≠
ターンアラウンドタイム
```

到着時刻が0でない場合は、必ず引き算が必要です。

### 誤解2：処理時間だけを答える

処理時間は、実際にCPUなどを使っている時間です。

ターンアラウンドタイムには、実行開始までの待ち時間も含まれます。

```text
ターンアラウンドタイム
=
待ち時間 ＋ 処理時間
```

### 誤解3：到着したらすぐ実行される

多重度1では、同時に一つのジョブしか実行できません。

前のジョブが実行中なら、後から到着したジョブは待ちます。

### 誤解4：到着時刻が早いほど必ずすぐ終わる

到着順実行なら先に到着したジョブから処理されますが、処理時間が長ければ完了は遅くなります。

到着時刻と処理時間は分けて考えます。

### 誤解5：応答時間とターンアラウンドタイムは同じ

ターンアラウンドタイムは、到着から処理全体の完了までです。

ジョブのスケジューリングでは、応答時間を到着から最初の実行開始までの時間として扱います。先ほどのジョブCなら、応答時間は `11 − 3 = 8秒`、ターンアラウンドタイムは `14 − 3 = 11秒` です。

オンライン処理では、最初の実行開始と最初の結果出力は同じとは限りません。入力・処理・出力の測定範囲の違いは、[レスポンスタイムとターンアラウンドタイムの操作教材](/fe/response-time/)で時間軸を変えながら確認できます。

### 誤解6：OSのオーバーヘッドを必ず加える

問題文で「OSのオーバーヘッドは考慮しない」と指定されている場合は、加えません。

試験では、問題文の条件を優先します。

## まとめ（試験直前用）

- ターンアラウンドタイムは、**ジョブの到着から完了までの時間**
- 計算は `完了時刻 − 到着時刻`
- 中断や入出力待ちがないジョブでは、待ち時間は `開始時刻 − 到着時刻`
- この条件では、`ターンアラウンドタイム = 待ち時間 + 処理時間`
- スケジューリングの応答時間は最初の実行開始まで、TATは完了まで
- 多重度1では、同時に実行できるジョブは一つだけ
- 到着順実行では、先に到着したジョブから処理する
- 迷ったら、`ジョブ｜到着｜開始｜完了` の表を書く

{% include fe_article_footer.html %}
