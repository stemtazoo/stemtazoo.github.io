---
layout: page
title: CRISP-DM・CRISP-ML(Q)・機械学習パイプラインの違い【G検定対策】
description: "CRISP-DM、CRISP-ML(Q)、機械学習パイプラインを、プロジェクト全体の進め方、MLライフサイクルと品質保証、技術的な処理の流れという違いで比較します。G検定で迷いやすい3者の役割を整理します。"
permalink: /gk/crisp-dm-vs-ml-pipeline/
tags: [gk, crisp-dm, ml_pipeline, comparison]
gk_section: AIの社会実装に向けて/プロセス・方法論
gk_order: 3
last_modified_at: 2026-12-29
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/crisp-dm-vs-ml-pipeline.png
  width: 1200
  height: 630
  alt: "CRISP-DMがプロジェクトの進め方、CRISP-ML(Q)がライフサイクルと品質保証、機械学習パイプラインが技術的な処理の流れであることを比較した図。"
---

## まず結論

3つは、**見ている範囲と役割が違います**。

- **CRISP-DM**：データ分析プロジェクト全体の進め方を示すプロセスモデル
- **CRISP-ML(Q)**：機械学習の開発から運用・保守までを、品質保証とともに整理するプロセスモデル
- **機械学習パイプライン**：前処理・学習・評価・推論などの技術的な処理をつなぐ仕組み

G検定では、

**CRISP-DM＝プロジェクトの進め方**  
**CRISP-ML(Q)＝MLライフサイクル＋品質保証**  
**MLパイプライン＝処理の流れ**

と切り分けると迷いにくくなります。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/crisp-dm-vs-ml-pipeline.png" width="1200" height="630" alt="CRISP-DMがプロジェクトの進め方、CRISP-ML(Q)がライフサイクルと品質保証、機械学習パイプラインが技術的な処理の流れであることを比較した図。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

料理にたとえると、次のような違いです。

- **CRISP-DM**：何を作るか決め、材料を確認し、調理して提供するまでの「仕事全体の進め方」
- **CRISP-ML(Q)**：さらに、提供後も品質を確認し、問題があれば改善するところまで含めた「継続運用の進め方」
- **MLパイプライン**：材料を洗う → 切る → 加熱する、のように「実際の処理をつないだ流れ」

3つは競合するものではありません。

**CRISP-ML(Q)のプロジェクトの中で、MLパイプラインを利用する**こともできます。

### 同じ工場プロジェクトを3つの視点で見る

以下は実測データではなく、説明のための架空の例です。ある工場で、設備のセンサーデータから故障の兆候を検知し、計画外停止を減らすシステムを作るとします。

- **CRISP-DMの視点**：「計画外停止を減らす」という業務目的を決め、保全記録やセンサーデータを理解し、故障予知モデルを構築・評価して、現場へ展開します。
- **CRISP-ML(Q)の視点**：同じ流れに加えて、センサー欠測などのデータ品質、誤警報（正常なのに警報）と見逃し（故障の兆候を検知できない）の許容水準、展開後の監視・保守まで、各工程のリスクと品質を管理します。
- **MLパイプラインの視点**：センサーデータの取得 → 前処理 → 特徴量作成 → 学習 → 評価、という技術的な処理を再現可能な形でつなぎます。

- 業務目的・プロジェクト全体の進め方 → **CRISP-DM**
- 品質保証＋運用後の監視・保守まで → **CRISP-ML(Q)**
- データ取得 → 前処理 → 学習 → 評価の連携 → **MLパイプライン**

同じプロジェクトでも、見ている範囲が違うことが分かります。

## 定義・仕組み

<table class="study-comparison study-comparison--stack" role="table" aria-label="CRISP-DM・CRISP-ML(Q)・機械学習パイプラインの比較">
  <thead role="rowgroup">
    <tr role="row">
      <th id="gk-crisp-compare-c0" scope="col" role="columnheader">観点</th>
      <th id="gk-crisp-compare-c1" scope="col" role="columnheader">CRISP-DM</th>
      <th id="gk-crisp-compare-c2" scope="col" role="columnheader">CRISP-ML(Q)</th>
      <th id="gk-crisp-compare-c3" scope="col" role="columnheader">機械学習パイプライン</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="gk-crisp-compare-r0" scope="row" role="rowheader" headers="gk-crisp-compare-c0">主な対象</th>
      <td role="cell" headers="gk-crisp-compare-r0 gk-crisp-compare-c1"><span class="study-comparison__label" aria-hidden="true">CRISP-DM</span>データ分析プロジェクト全体</td>
      <td role="cell" headers="gk-crisp-compare-r0 gk-crisp-compare-c2"><span class="study-comparison__label" aria-hidden="true">CRISP-ML(Q)</span>MLアプリケーションのライフサイクル</td>
      <td role="cell" headers="gk-crisp-compare-r0 gk-crisp-compare-c3"><span class="study-comparison__label" aria-hidden="true">機械学習パイプライン</span>データ・モデルの技術処理</td>
    </tr>
    <tr role="row">
      <th id="gk-crisp-compare-r1" scope="row" role="rowheader" headers="gk-crisp-compare-c0">出発点</th>
      <td role="cell" headers="gk-crisp-compare-r1 gk-crisp-compare-c1"><span class="study-comparison__label" aria-hidden="true">CRISP-DM</span>ビジネス理解</td>
      <td role="cell" headers="gk-crisp-compare-r1 gk-crisp-compare-c2"><span class="study-comparison__label" aria-hidden="true">CRISP-ML(Q)</span>ビジネス・データ理解（統合）</td>
      <td role="cell" headers="gk-crisp-compare-r1 gk-crisp-compare-c3"><span class="study-comparison__label" aria-hidden="true">機械学習パイプライン</span>入力データや処理工程</td>
    </tr>
    <tr role="row">
      <th id="gk-crisp-compare-r2" scope="row" role="rowheader" headers="gk-crisp-compare-c0">主な目的</th>
      <td role="cell" headers="gk-crisp-compare-r2 gk-crisp-compare-c1"><span class="study-comparison__label" aria-hidden="true">CRISP-DM</span>プロジェクトを整理する</td>
      <td role="cell" headers="gk-crisp-compare-r2 gk-crisp-compare-c2"><span class="study-comparison__label" aria-hidden="true">CRISP-ML(Q)</span>開発・運用と品質保証を整理する</td>
      <td role="cell" headers="gk-crisp-compare-r2 gk-crisp-compare-c3"><span class="study-comparison__label" aria-hidden="true">機械学習パイプライン</span>再現性・自動化・一貫性を高める</td>
    </tr>
    <tr role="row">
      <th id="gk-crisp-compare-r3" scope="row" role="rowheader" headers="gk-crisp-compare-c0">運用・保守</th>
      <td role="cell" headers="gk-crisp-compare-r3 gk-crisp-compare-c1"><span class="study-comparison__label" aria-hidden="true">CRISP-DM</span>展開フェーズ内で監視・保守を計画する</td>
      <td role="cell" headers="gk-crisp-compare-r3 gk-crisp-compare-c2"><span class="study-comparison__label" aria-hidden="true">CRISP-ML(Q)</span><strong>監視・保守が独立したフェーズ</strong></td>
      <td role="cell" headers="gk-crisp-compare-r3 gk-crisp-compare-c3"><span class="study-comparison__label" aria-hidden="true">機械学習パイプライン</span>構成によって含めることがある</td>
    </tr>
    <tr role="row">
      <th id="gk-crisp-compare-r4" scope="row" role="rowheader" headers="gk-crisp-compare-c0">品質保証</th>
      <td role="cell" headers="gk-crisp-compare-r4 gk-crisp-compare-c1"><span class="study-comparison__label" aria-hidden="true">CRISP-DM</span>プロジェクト内で考慮できる</td>
      <td role="cell" headers="gk-crisp-compare-r4 gk-crisp-compare-c2"><span class="study-comparison__label" aria-hidden="true">CRISP-ML(Q)</span><strong>各フェーズで明示的に扱う</strong></td>
      <td role="cell" headers="gk-crisp-compare-r4 gk-crisp-compare-c3"><span class="study-comparison__label" aria-hidden="true">機械学習パイプライン</span>パイプライン自体の中心概念ではない</td>
    </tr>
    <tr role="row">
      <th id="gk-crisp-compare-r5" scope="row" role="rowheader" headers="gk-crisp-compare-c0">自動化</th>
      <td role="cell" headers="gk-crisp-compare-r5 gk-crisp-compare-c1"><span class="study-comparison__label" aria-hidden="true">CRISP-DM</span>必須ではない</td>
      <td role="cell" headers="gk-crisp-compare-r5 gk-crisp-compare-c2"><span class="study-comparison__label" aria-hidden="true">CRISP-ML(Q)</span>必須ではない</td>
      <td role="cell" headers="gk-crisp-compare-r5 gk-crisp-compare-c3"><span class="study-comparison__label" aria-hidden="true">機械学習パイプライン</span>よく利用されるが必須ではない</td>
    </tr>
  </tbody>
</table>

### CRISP-DMとCRISP-ML(Q)

CRISP-ML(Q)は、CRISP-DMの考え方を機械学習アプリケーション向けに拡張したプロセスモデルです。

CRISP-DMでは、

**ビジネス理解 → データ理解 → データ準備 → モデリング → 評価 → 展開**

と整理します。

一方CRISP-ML(Q)では、**ビジネス理解とデータ理解を統合**し、さらに**Monitoring and Maintenance（監視・保守）**を独立したフェーズとして明示します。

ここで注意したいのは、CRISP-DMに監視・保守がまったくないわけではない点です。CRISP-DM 1.0の展開フェーズには「監視・保守の計画」が含まれます。違いは、CRISP-ML(Q)がそれを**独立したフェーズとして明示し、運用中のモデル劣化への対応までライフサイクルに組み込んだ**点にあります。

また「Q」は **Quality assurance（品質保証）** を表します。品質保証は最後のモデル精度の評価だけではなく、ビジネス・データ理解から監視・保守まで、**各フェーズでリスクを洗い出して対策する**考え方です。

なお、CRISP-DMもCRISP-ML(Q)も、フェーズを一度だけ順に進める直線的な手順ではありません。評価結果を見て前のフェーズへ戻るなど、**反復的に進める**ことができます。

詳しくは、[CRISP-DMとは？](/gk/crisp-dm/) と [CRISP-ML(Q)とは？](/gk/crisp-ml/) で確認できます。

### 機械学習パイプライン

機械学習パイプラインは、プロジェクト方法論ではなく、**技術的な処理をつなぐ仕組み**です。

たとえば、

**データ取得 → 前処理 → 学習 → 評価 → デプロイ**

のような処理を再現可能な形でつなぎます。

具体的な構成はシステムによって異なり、必ず「学習→推論」までを1本にするとは限りません。学習用、推論（予測）用、監視用など、目的ごとにパイプラインを分けることもあります。構成は固定ではなく、システムの要件に応じて設計します。

つまり3つは排他的な選択肢ではありません。CRISP-DMやCRISP-ML(Q)でプロジェクト全体を整理しながら、その中でMLパイプラインを使って処理を自動化・再現可能にする、という組み合わせができます。

## いつ使う？（得意・不得意）

### CRISP-DM

- ビジネス目的からデータ活用全体を整理したい
- データ分析プロジェクトの抜け漏れを防ぎたい

### CRISP-ML(Q)

- 機械学習モデルを長期運用したい
- デプロイ後の監視・保守まで整理したい
- 各工程で品質上のリスクを考えたい

### 機械学習パイプライン

- 前処理と学習を同じ手順で再実行したい
- 学習・評価・デプロイなどを自動化したい
- MLOpsで再現性を高めたい

## G検定ひっかけポイント

### 「プロセスモデル」か「処理の仕組み」か

❌ CRISP-DMやCRISP-ML(Q)は、前処理や学習を自動実行するツール  
⭕ **プロジェクトを整理するプロセスモデル**

❌ MLパイプラインは、ビジネス課題を定義する方法論  
⭕ **技術的な処理をつなぐ仕組み**

### CRISP-DMとCRISP-ML(Q)

❌ CRISP-ML(Q)はCRISP-DMとまったく同じ6フェーズ  
⭕ **監視・保守や品質保証を明示し、MLライフサイクルを扱う**

### 「Q」の意味

❌ Q＝モデルの予測精度だけを評価する  
⭕ Q＝**Quality assurance（品質保証）**

### 監視・保守の扱い

❌ CRISP-DMには監視・保守の考え方がまったくない  
⭕ 展開フェーズ内に**監視・保守の計画**が含まれる。CRISP-ML(Q)はそれを**独立したフェーズ**として明示する

❌ CRISP-ML(Q)はビジネス理解とデータ理解を別々のフェーズで行う  
⭕ 両者を**統合したフェーズ**として扱う

### 3者の関係

❌ 3つのうち、どれか1つだけを選んで使う  
⭕ **役割や粒度が違うため併用できる**

❌ MLパイプラインの構成は「取得→前処理→学習→推論」の1本に固定されている  
⭕ 学習・推論・監視など、**目的ごとに分けることもある**

### 確認問題

次のうち、CRISP-ML(Q)の説明として適切なものはどれか。

- ア：ビジネス理解とデータ理解を統合し、監視・保守を独立したフェーズとして明示する
- イ：前処理から学習までを自動実行するツールそのものを指す
- ウ：品質保証とは、完成したモデルの精度を最後に評価することだけを指す

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ア**

- ア：CRISP-ML(Q)ではビジネス理解とデータ理解が統合され、監視・保守が独立したフェーズとして明示されます。
- イ：処理を自動実行する仕組みはMLパイプラインの役割です。CRISP-ML(Q)はプロジェクトを整理するプロセスモデルです。
- ウ：「Q」の品質保証は各フェーズで行われ、最後の精度評価だけではありません。

</details>

工場の故障予知システムで、「センサーデータの取得→前処理→特徴量作成→学習→評価」を再現可能な形でつなぐ仕組みはどれか。

- ア：CRISP-DM
- イ：CRISP-ML(Q)
- ウ：機械学習パイプライン

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

- ア：CRISP-DMは業務目的から展開までのプロジェクト全体の進め方です。
- イ：CRISP-ML(Q)は品質保証と監視・保守まで含めたMLライフサイクルの進め方です。
- ウ：技術的な処理の連携そのものは機械学習パイプラインの役割です。

</details>

## まとめ（試験直前用）

- CRISP-DM＝**データ分析プロジェクト全体の進め方**
- CRISP-ML(Q)＝**MLライフサイクル＋品質保証**
- MLパイプライン＝**技術的な処理の流れ**
- CRISP-ML(Q)は**監視・保守**を独立したフェーズとして明示する（CRISP-DMにも展開内の監視・保守計画はある）
- CRISP-ML(Q)は**ビジネス理解とデータ理解を統合**する
- 「Q」＝**Quality assurance（品質保証）**で、各フェーズで行う
- 両プロセスモデルとも**反復的**に進められる
- 3者は**置き換え関係ではなく、併用できる**

## 参考資料

- [CRISP-DM 1.0: Step-by-step data mining guide（2000）](https://www.kde.cs.uni-kassel.de/lehre/ws2012-13/kdd/files/CRISPWP-0800.pdf#page=60)：CRISP-DMの原典。6.2に展開フェーズ内の監視・保守計画が示されています。
- [Studer et al. (2021), Towards CRISP-ML(Q)](https://doi.org/10.3390/make3020020)：CRISP-ML(Q)の原論文。ビジネス・データ理解の統合、監視・保守フェーズ、各フェーズの品質保証の根拠です。
- [Google Cloud, MLOps: Continuous delivery and automation pipelines in machine learning](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)：原典ではなく、MLパイプラインやMLOpsの実装・運用の考え方を示す公式資料です。

{% include gk_article_footer.html %}
