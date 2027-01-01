---
layout: page
title: スループットとは？ターンアラウンドタイム・レスポンスタイムとの違い【基本情報技術者試験】
description: スループットを「単位時間当たりに処理できる仕事の量」として整理し、ターンアラウンドタイム、レスポンスタイム、タイムスライスとの違いをFE科目A向けに解説します。
permalink: /fe/throughput/
tags: [fe, fe-technology, computer-system, performance]
fe_section: テクノロジ系
fe_subsection: コンピュータシステム
fe_order: 130
date: 2026-08-14
last_modified_at: 2027-01-01
---

## まず結論

スループットとは、**単位時間当たりに完了できる仕事の量**です。「1秒間に何件」「1分間に何ジョブ」のように、時間ではなく**処理量**を見ます。

$$
\text{スループット} = \frac{\text{完了した処理量}}{\text{測定時間}}
$$

科目Aでの判断ポイントは、**1件にかかる時間が短いことと、一定時間に完了する件数が多いことは同じではない**点です。並列に処理できれば、1件の処理時間が長くてもスループットは高くなる場合があります。

このページではスループットという性能指標そのものを中心に扱います。最初の応答までの時間は[レスポンスタイム](/fe/response-time/)、ジョブの到着から完了までは[ターンアラウンドタイム](/fe/turnaround-time/)、スプーリングで待ちを減らす関係は[スループットとスプーリング](/fe/throughput-spooling/)で整理しています。

## 直感的な説明

工場にたとえると、スループットは「1時間に何個作れるか」という生産能力です。1個作るのにかかる時間とは別の見方をします。

次の2つのシステムを、最初の12秒間だけ切り取って比べます。どちらも処理待ちの仕事が十分にあり、共有資源の競合やオーバーヘッドはない前提です。ブロック1つが1件の処理で、右端が完了時点です。

<div style="border:1px solid rgba(75,94,128,.35);border-radius:12px;padding:1rem;margin:1rem 0;color:#1a1a1a;background:#ffffff;">
<p style="margin:0 0 .5rem;"><strong>システムA：1件2秒、1件ずつ処理</strong>（12秒で6件完了 → 30件/分）</p>
<div style="display:flex;gap:2px;" role="img" aria-label="システムAは1件2秒の処理を1件ずつ行い、12秒間に6件完了します">
<span style="flex:1;background:#dbeafe;border:1px solid #1d6fb8;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">2秒</span>
<span style="flex:1;background:#dbeafe;border:1px solid #1d6fb8;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">2秒</span>
<span style="flex:1;background:#dbeafe;border:1px solid #1d6fb8;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">2秒</span>
<span style="flex:1;background:#dbeafe;border:1px solid #1d6fb8;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">2秒</span>
<span style="flex:1;background:#dbeafe;border:1px solid #1d6fb8;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">2秒</span>
<span style="flex:1;background:#dbeafe;border:1px solid #1d6fb8;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">2秒</span>
</div>
<p style="margin:.9rem 0 .5rem;"><strong>システムB：1件4秒、4件並列処理</strong>（12秒で12件完了 → 60件/分）</p>
<div style="display:grid;gap:4px;" role="img" aria-label="システムBは1件4秒の処理を4件並列に行い、各レーンで12秒間に3件、合計12件完了します">
<div style="display:flex;gap:2px;"><span style="flex:1;background:#dcfce7;border:1px solid #15803d;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">4秒</span><span style="flex:1;background:#dcfce7;border:1px solid #15803d;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">4秒</span><span style="flex:1;background:#dcfce7;border:1px solid #15803d;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">4秒</span></div>
<div style="display:flex;gap:2px;"><span style="flex:1;background:#dcfce7;border:1px solid #15803d;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">4秒</span><span style="flex:1;background:#dcfce7;border:1px solid #15803d;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">4秒</span><span style="flex:1;background:#dcfce7;border:1px solid #15803d;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">4秒</span></div>
<div style="display:flex;gap:2px;"><span style="flex:1;background:#dcfce7;border:1px solid #15803d;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">4秒</span><span style="flex:1;background:#dcfce7;border:1px solid #15803d;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">4秒</span><span style="flex:1;background:#dcfce7;border:1px solid #15803d;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">4秒</span></div>
<div style="display:flex;gap:2px;"><span style="flex:1;background:#dcfce7;border:1px solid #15803d;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">4秒</span><span style="flex:1;background:#dcfce7;border:1px solid #15803d;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">4秒</span><span style="flex:1;background:#dcfce7;border:1px solid #15803d;border-right:3px solid #1a1a1a;border-radius:4px;text-align:center;padding:.35rem 0;font-size:.8rem;">4秒</span></div>
</div>
<p style="display:flex;justify-content:space-between;margin:.3rem 0 0;font-size:.85rem;"><span>0秒</span><span>12秒</span></p>
</div>

システムBは1件に4秒かかり、Aの2秒より遅いのに、4件が並行して進むため、60秒ではBが60件、Aが30件完了します。**1件の速さではなく、一定時間の完了件数で比べる**のがスループットの見方です。

## 定義・仕組み

### 計算式と単位換算

スループットは「完了した処理量 ÷ 測定時間」で求めます。例えば、2分間に120件完了したシステムのスループットは、120件 ÷ 2分 = **60件/分**です。

単位換算は次のとおりです。

- 件/分を件/秒にする：**60で割る**（60件/分 ÷ 60 = 1件/秒）
- 件/秒を件/分にする：**60を掛ける**（0.2件/秒 × 60 = 12件/分）

計算問題では、まず「何件が、どれだけの時間で完了したか」をそろえ、答えの単位（件/秒か件/分か）に合わせて換算します。

### 触って覚える：同時処理数と処理時間を変えよう

下の教材では、60秒間の処理状況を表示します。**同時処理数**は並行して進む処理の数、**1件の処理時間**は1件が完了するまでの秒数、**完了件数**は60秒間に終わる件数の合計です。ブロック1つが1件の処理で、太い右端が完了時点です。十分な負荷があり、共有資源の競合やオーバーヘッドがない前提の、固定条件による説明用シミュレーションです。

見るポイント：同時処理数を増やしたとき、1件の処理時間と完了件数のどちらが変わるかを確認してください。

<link rel="stylesheet" href="{{ '/assets/css/fe-throughput-demo.css' | relative_url }}">

<div class="fe-tp-demo" data-fe-throughput-demo>
  <p class="fe-tp-demo__title">60秒間で何件完了する？</p>
  <p class="fe-tp-demo__lead">初期設定は同時処理数2、1件10秒です。1レーンで60秒間に6件完了し、2レーンで合計12件、つまり0.2件/秒（12件/分）です。</p>
  <div class="fe-tp-demo__controls">
    <span class="fe-tp-demo__controls-label">同時処理数</span>
    <button type="button" class="fe-tp-demo__button" data-tp-parallel="1" aria-pressed="false" disabled>1</button>
    <button type="button" class="fe-tp-demo__button" data-tp-parallel="2" aria-pressed="true" disabled>2</button>
    <button type="button" class="fe-tp-demo__button" data-tp-parallel="3" aria-pressed="false" disabled>3</button>
    <button type="button" class="fe-tp-demo__button" data-tp-parallel="4" aria-pressed="false" disabled>4</button>
  </div>
  <div class="fe-tp-demo__controls">
    <span class="fe-tp-demo__controls-label">1件の処理時間</span>
    <button type="button" class="fe-tp-demo__button" data-tp-seconds="5" aria-pressed="false" disabled>5秒</button>
    <button type="button" class="fe-tp-demo__button" data-tp-seconds="10" aria-pressed="true" disabled>10秒</button>
    <button type="button" class="fe-tp-demo__button" data-tp-seconds="15" aria-pressed="false" disabled>15秒</button>
    <button type="button" class="fe-tp-demo__button" data-tp-seconds="20" aria-pressed="false" disabled>20秒</button>
    <button type="button" class="fe-tp-demo__button" data-tp-reset disabled>初期設定に戻す</button>
  </div>
  <p class="fe-tp-demo__readout" data-tp-readout role="status" aria-live="polite">同時処理数2、1件10秒：60秒間の完了件数 12件／0.2件/秒／12件/分</p>
  <p class="fe-tp-demo__segment-legend" data-tp-segment-legend>1ブロック＝10秒（太い右端が完了時点）</p>
  <div class="fe-tp-demo__lanes" data-tp-lanes>
    <div class="fe-tp-demo__lane"><span class="fe-tp-demo__lane-label">レーン1</span><div class="fe-tp-demo__track" role="img" aria-label="レーン1：1件10秒の処理を60秒間に6件完了します"><span class="fe-tp-demo__segment" aria-hidden="true"><span class="fe-tp-demo__segment-label">10秒</span></span><span class="fe-tp-demo__segment" aria-hidden="true"><span class="fe-tp-demo__segment-label">10秒</span></span><span class="fe-tp-demo__segment" aria-hidden="true"><span class="fe-tp-demo__segment-label">10秒</span></span><span class="fe-tp-demo__segment" aria-hidden="true"><span class="fe-tp-demo__segment-label">10秒</span></span><span class="fe-tp-demo__segment" aria-hidden="true"><span class="fe-tp-demo__segment-label">10秒</span></span><span class="fe-tp-demo__segment" aria-hidden="true"><span class="fe-tp-demo__segment-label">10秒</span></span></div></div>
    <div class="fe-tp-demo__lane"><span class="fe-tp-demo__lane-label">レーン2</span><div class="fe-tp-demo__track" role="img" aria-label="レーン2：1件10秒の処理を60秒間に6件完了します"><span class="fe-tp-demo__segment" aria-hidden="true"><span class="fe-tp-demo__segment-label">10秒</span></span><span class="fe-tp-demo__segment" aria-hidden="true"><span class="fe-tp-demo__segment-label">10秒</span></span><span class="fe-tp-demo__segment" aria-hidden="true"><span class="fe-tp-demo__segment-label">10秒</span></span><span class="fe-tp-demo__segment" aria-hidden="true"><span class="fe-tp-demo__segment-label">10秒</span></span><span class="fe-tp-demo__segment" aria-hidden="true"><span class="fe-tp-demo__segment-label">10秒</span></span><span class="fe-tp-demo__segment" aria-hidden="true"><span class="fe-tp-demo__segment-label">10秒</span></span></div></div>
  </div>
  <p class="fe-tp-demo__axis" aria-hidden="true"><span>0秒</span><span>60秒</span></p>
  <p class="fe-tp-demo__note" data-tp-note>この教材では、十分な負荷があり、共有資源の競合やオーバーヘッドがない前提で、1件の処理時間を10秒で一定としています。そのため同時処理数を増やしても1件の処理時間は短くならず、完了件数が増えるのは複数の処理が並行して進むためです。実際のシステムでは、並列数の変更に伴う競合などで1件の処理時間が変わる場合もあります。</p>
</div>
<noscript><p>JavaScriptが無効でも、初期設定（同時処理数2、1件10秒）では60秒間に12件完了し、0.2件/秒（12件/分）であることが上の図と説明で確認できます。この教材では競合やオーバーヘッドがない前提で1件の処理時間を一定としているため、同時処理数を増やしても1件の処理時間自体は短くならず、並行して進む処理が増える分だけ完了件数が増えます。実際のシステムでは、並列数の変更に伴う競合などで1件の処理時間が変わる場合もあります。</p></noscript>
<script src="{{ '/assets/js/fe-throughput-demo.js?v=20270101b' | relative_url }}" defer></script>

この教材の計算は、スループット（件/秒）＝同時処理数 ÷ 1件の処理時間（秒）です。例えば同時処理数2、1件10秒なら 2 ÷ 10 = 0.2件/秒で、60を掛けると12件/分になります。

### スループットに影響する要因

スループットはシステム全体の性能に影響されます。

- **CPU**：処理そのものを実行する能力。CPUが遅いと1件の処理時間が延びます。
- **入出力装置**：ディスクやネットワークなど。入出力待ちが長いと、CPUが空いていても完了件数は増えません。低速な入出力への待ちを減らす仕組みとして[スループットとスプーリング](/fe/throughput-spooling/)があります。
- **ボトルネック**：全体の中で最も遅い工程。そこが上限を決めるため、他の部分だけ速くしてもスループットはあまり上がりません。
- **オーバーヘッド**：タスク切替えや管理処理など、本来の仕事以外に付随する処理。増えると本来の仕事に使える時間が減ります。

並列化についても、**同時処理数を増やせば必ず比例して性能が上がるとは限りません**。共有資源の競合、同期や切替えのオーバーヘッド、ボトルネックとなる工程があると、増やした分だけ完了件数は増えなくなります。上の図や教材の比例関係は、競合やオーバーヘッドがない前提での計算です。

## 科目Aでどう出る？

科目Aでは、似た性能用語から正しいものを選ぶ問題や、完了件数と時間からスループットを計算する問題が出ます。「単位時間当たり」「処理量」「件数」「仕事量」がスループットのキーワードです。

<table class="study-comparison study-comparison--stack">
<thead>
<tr><th id="tp-cmp-term" scope="col">用語</th><th id="tp-cmp-point" scope="col">何を見るか・判断ポイント</th></tr>
</thead>
<tbody>
<tr><th id="tp-cmp-throughput" scope="row" headers="tp-cmp-term">スループット</th><td headers="tp-cmp-throughput tp-cmp-point"><span class="study-comparison__label" aria-hidden="true">何を見るか・判断ポイント</span><strong>単位時間当たりに完了する仕事の量</strong>（件/秒、件/分など）。量を見る指標で、大きいほど多く処理できます。</td></tr>
<tr><th id="tp-cmp-response" scope="row" headers="tp-cmp-term">レスポンスタイム</th><td headers="tp-cmp-response tp-cmp-point"><span class="study-comparison__label" aria-hidden="true">何を見るか・判断ポイント</span>要求してから<strong>最初の応答</strong>が返るまでの時間。詳しくは<a href="/fe/response-time/">レスポンスタイム</a>を参照してください。</td></tr>
<tr><th id="tp-cmp-turnaround" scope="row" headers="tp-cmp-term">ターンアラウンドタイム</th><td headers="tp-cmp-turnaround tp-cmp-point"><span class="study-comparison__label" aria-hidden="true">何を見るか・判断ポイント</span>ジョブの到着（投入）から<strong>処理全体が完了</strong>するまでの時間。詳しくは<a href="/fe/turnaround-time/">ターンアラウンドタイム</a>を参照してください。</td></tr>
<tr><th id="tp-cmp-access" scope="row" headers="tp-cmp-term">アクセスタイム</th><td headers="tp-cmp-access tp-cmp-point"><span class="study-comparison__label" aria-hidden="true">何を見るか・判断ポイント</span>目的のデータを<strong>読み書きできるようになるまで</strong>の時間。磁気ディスクではシーク時間・回転待ち時間・データ転送時間などを合計します（<a href="/fe/magnetic-disk-access-time/">磁気ディスクのアクセス時間</a>）。</td></tr>
<tr><th id="tp-cmp-slice" scope="row" headers="tp-cmp-term">タイムスライス</th><td headers="tp-cmp-slice tp-cmp-point"><span class="study-comparison__label" aria-hidden="true">何を見るか・判断ポイント</span>マルチタスク環境で<strong>CPUを各タスクに割り当てる時間の単位</strong>。性能そのものを表す指標ではありません。</td></tr>
<tr><th id="tp-cmp-overhead" scope="row" headers="tp-cmp-term">オーバーヘッド</th><td headers="tp-cmp-overhead tp-cmp-point"><span class="study-comparison__label" aria-hidden="true">何を見るか・判断ポイント</span>本来の処理を実現するために付随する<strong>余分な処理</strong>（OSの管理処理、タスク切替えなど）。増えるとスループット低下の要因になります。</td></tr>
</tbody>
</table>

レスポンスタイムやターンアラウンドタイムのような時間系指標は、**測定の開始点と終了点を設問の条件に従って判断**します。例えば「入力完了から出力開始まで」と指定されれば、その区間だけを合計します。定義を暗記するだけでなく、問題文の区間指定を読み取ることが大切です。

公式の位置付けとして、2026年度までの試験制度に対応する[IPA：基本情報技術者試験シラバス Ver.1.9.2](https://www.ipa.go.jp/shiken/syllabus/gaiyou.html)では、「システムの評価指標」の用語例にレスポンスタイム、ターンアラウンドタイム、スループット、ベンチマークなどが挙げられています。なお、2027年度以降の新試験制度向け資料はバージョン体系が異なります（Ver.2.x.x）。受験する制度に合った資料を確認してください。

ベンチマークの世界でも、時間と処理量は分けて測られます。[SPEC CPU 2026 Overview（Q15）](https://www.spec.org/cpu2026/Docs/overview.html)では、SPECspeedは時間ベースの指標、SPECrateはスループット（単位時間当たりの仕事量）の指標と説明され、SPECrateでは同時に実行するコピー数を測定者が選ぶとされています。1件の速さと、並行実行での処理量を区別する考え方は、科目Aの判断とも共通します。

## どんな場面で使う？

スループットは、システムがどれくらい多くの処理をこなせるか評価したい場面で使います。

- Webサーバが1秒間に何件のリクエストを処理できるか
- データベースが1秒間に何件のトランザクションを処理できるか
- バッチ処理が1時間に何件完了できるか

ポイントは、**1件の処理時間ではなく、一定時間の中でどれだけ完了できるか**を見ることです。必要な処理量に対して能力が足りているかを見積もる場面でも使われます。

## よくある誤解・混同

### 1件が速ければスループットも高い？

必ずしもそうではありません。直感的な説明のシステムBのように、1件の処理時間が長くても、並列に処理できれば一定時間の完了件数は多くなります。逆に、最初の応答が速くても、大量の要求を同時に処理できなければスループットは高くない場合があります。

### 並列数を増やせば比例して速くなる？

競合やオーバーヘッドがない前提では比例しますが、実際には共有資源の競合、同期・切替えの負担、ボトルネックにより、増やした分だけは上がらなくなります。また、この前提では1件の処理時間を一定と置くため、同時処理数を増やしても**1件の処理時間自体は短くなりません**。実際のシステムでは、並列数の変更に伴う競合などで1件の処理時間が変わる（長くなる）場合もあります。

### タイムスライスは性能指標？

タイムスライスは性能そのものを表す指標ではなく、CPUスケジューリングで使う**時間割当単位**です。処理能力を見るスループットとは役割が違います。

### 「時間」という言葉があれば時間系の指標？

スループットにも「単位時間当たり」という表現が出てきますが、見ているのは時間ではなく**その時間内の処理量**です。「単位時間当たりに何件？」と判断します。

## 確認問題（基本情報技術者試験対策）

### 問題1

コンピュータシステムが、単位時間当たりに処理できる仕事の量を表す用語として、最も適切なものはどれか。

- ア. スループット
- イ. ターンアラウンドタイム
- ウ. タイムスライス
- エ. レスポンスタイム

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：ア**

- ア：スループットは、単位時間当たりに処理できる仕事の量を表します。
- イ：ターンアラウンドタイムは、要求してから処理全体が完了するまでの時間です。
- ウ：タイムスライスは、各タスクに割り当てるCPU時間の単位です。
- エ：レスポンスタイムは、要求してから最初の応答までの時間です。

</details>

### 問題2（計算）

あるシステムでは、3件の処理を同時に実行でき、1件の処理には15秒かかる。処理待ちの仕事が十分にあり、共有資源の競合やオーバーヘッドはないものとする。このシステムのスループットとして適切なものはどれか。

- ア. 4件/分
- イ. 12件/分
- ウ. 20件/分
- エ. 45件/分

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

1件15秒なので、1レーンでは60秒間に 60 ÷ 15 = 4件完了します。3件同時実行できるので、合計 4 × 3 = 12件/分です。スループット（件/秒）＝同時処理数 ÷ 1件の処理時間 = 3 ÷ 15 = 0.2件/秒とし、60を掛けても12件/分になります。

- ア：1件ずつ処理した場合の値で、同時実行の分を数えていません。
- イ：同時処理数と処理時間を正しく使った値です。
- ウ：15秒を分への換算などに誤って使った値で、計算式に当てはまりません。
- エ：同時処理数3と処理時間15秒を掛けた値で、単位も件/分になりません。

</details>

### 問題3（並列処理の判断）

システムAは1件2秒の処理を1件ずつ実行し、システムBは1件4秒の処理を4件同時に実行する。どちらも処理待ちの仕事が十分にあり、共有資源の競合やオーバーヘッドはないものとする。説明として適切なものはどれか。

- ア. Aの方が1件の処理時間が短いので、スループットもAの方が高い。
- イ. Bは1件の処理時間が長いが、スループットは60件/分で、Aの30件/分より高い。
- ウ. 同時処理数を増やすと、1件の処理時間も必ず比例して短くなる。
- エ. スループットは時間の指標なので、秒で表すのが適切である。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

Aは60秒間に 60 ÷ 2 = 30件、Bは1レーンで 60 ÷ 4 = 15件、4レーンで合計60件完了します。1件の処理時間はBの方が長くても、並行して進む分だけ一定時間の完了件数は多くなります。

- ア：1件の速さと一定時間の完了件数を混同しています。
- イ：両システムの完了件数を正しく比べています。
- ウ：この設問の前提（競合やオーバーヘッドなしで1件の処理時間を一定とする）では、同時処理数を増やしても1件の処理時間自体は短くなりません。実際のシステムでは競合などで処理時間が変わる場合もあり、完了件数も比例して増えるとは限りません。
- エ：スループットは処理量の指標で、件/秒や件/分のように表します。

</details>

## まとめ（試験直前用）

- スループット＝完了した処理量 ÷ 測定時間。**量を見る指標**で、件/秒・件/分で表す
- 件/分 → 件/秒は60で割り、件/秒 → 件/分は60を掛ける
- 1件の処理時間が長くても、並列処理できればスループットは高くなり得る
- 競合・オーバーヘッドがない前提では1件の処理時間を一定と置くため、同時処理数を増やしても1件の処理時間は短くならない。実際のシステムでは競合等で処理時間が変わる場合があり、比例しては上がらない
- レスポンスタイムは最初の応答まで、ターンアラウンドタイムは全完了まで。測定区間は設問の条件に従う
- アクセスタイムはデータを読み書きできるまで、タイムスライスはCPUの割当時間単位、オーバーヘッドは付随する余分な処理

{% include fe_article_footer.html %}
