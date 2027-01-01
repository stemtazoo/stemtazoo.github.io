---
layout: page
title: Early Stoppingとは？検証性能で過学習を防ぐ【G検定対策】
description: "Early Stopping（早期終了）は、検証損失などの改善が止まったところで学習を打ち切り、過学習を抑える手法です。テストデータではなく検証データを監視する理由、patienceの考え方、L1・L2やDropoutとの違いをG検定向けに整理します。"
permalink: /gk/early-stopping/
tags: [gk, neural_network, regularization]
gk_section: ディープラーニングの概要/正則化
gk_order: 4
last_modified_at: 2027-01-01
---

## まず結論

Early Stopping（早期終了）は、**検証データでの性能改善が止まったら学習を終了し、過学習を抑える方法**です。

G検定では、

> **検証性能を監視して、学習を止める**

と書かれていたらEarly Stoppingを疑います。ここで大切なのは、**学習を止めた時点（停止エポック）と、最も検証性能が良かった時点（最良エポック）は同じとは限らない**ことです。

## 直感的な説明

学習を続けると、訓練データへの当てはまりは良くなり続けることがあります。しかし途中から、訓練データを細かく覚えすぎて、まだ見ていないデータでは性能が悪化することがあります。これが[過学習](/gk/overfitting/)です。

[学習曲線](/gk/learning-curve/)で見ると、次のような形が典型的です。

- **訓練損失**：学習に使っているデータでの誤差。エポックが進むにつれて下がり続けることが多い
- **検証損失**：学習には使わない検証データでの誤差。最初は下がるが、ある時点から上がり始めることがある

損失は「小さいほど良い」数値です。訓練損失だけを見ると「まだ良くなっている」と思えても、検証損失が上がり始めていたら、未知のデータへの当てはまり（汎化性能）は悪くなり始めている可能性があります。つまり、**訓練性能ではなく汎化性能側を見て止める**のがポイントです。

## 定義・仕組み

一般的な流れは次のとおりです。

1. 訓練データでパラメータを更新する
2. 各エポックの終わりに、検証データで性能を確認する
3. 検証指標が改善しなくなったら、一定回数待ってから停止する
4. 必要に応じて、最も検証性能が良かった時点のモデル（重み）を採用する

### 訓練・検証・テストデータの役割

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row">
      <th id="gk-es-data-c0" scope="col" role="columnheader">データ</th>
      <th id="gk-es-data-c1" scope="col" role="columnheader">役割と注意点</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="gk-es-data-r0" scope="row" role="rowheader" headers="gk-es-data-c0">訓練データ</th>
      <td role="cell" headers="gk-es-data-r0 gk-es-data-c1"><span class="study-comparison__label" aria-hidden="true">役割と注意点</span>パラメータ（重み）の更新に使う。訓練損失はここで測るため、覚え込むほど下がりやすい。</td>
    </tr>
    <tr role="row">
      <th id="gk-es-data-r1" scope="row" role="rowheader" headers="gk-es-data-c0">検証データ</th>
      <td role="cell" headers="gk-es-data-r1 gk-es-data-c1"><span class="study-comparison__label" aria-hidden="true">役割と注意点</span>重みの更新には使わず、<strong>停止判断やモデル選択</strong>に使う。検証損失の推移を監視する。</td>
    </tr>
    <tr role="row">
      <th id="gk-es-data-r2" scope="row" role="rowheader" headers="gk-es-data-c0">テストデータ</th>
      <td role="cell" headers="gk-es-data-r2 gk-es-data-c1"><span class="study-comparison__label" aria-hidden="true">役割と注意点</span><strong>最終評価</strong>にだけ使う。停止判断に繰り返し使うと、そのデータに合わせた選択になり、評価が楽観的になってしまう。</td>
    </tr>
  </tbody>
</table>

重要なのは、**テストデータを停止判断に使わない**ことです。テストデータを見ながら「いつ止めるか」を決めると、テストデータ自体がモデル選択に使われてしまい、未知のデータに対する性能を正直に測れなくなります。停止判断には通常、検証データを使います。

### patience・min_delta・最良重みの復元

検証損失はエポックごとに少し揺れるため、一度悪化しただけですぐ止めるとは限りません。代表的な設定は次の3つです。

- **patience（忍耐回数）**：改善しないエポックを何回まで待つか。例えばpatience=2なら、改善しないエポックが2回続いた時点で停止します。
- **min_delta（最小改善幅）**：改善とみなす最小の変化量。例えばmin_delta=0.01なら、検証損失が0.005下がっただけでは「改善」と数えません。小さな揺れに振り回されにくくなります。
- **最良重みの復元（restore_best_weights）**：停止した時点の重みではなく、検証性能が最も良かった時点の重みに戻すかどうかです。

ここで**停止エポックと最良エポックの違い**に注意しましょう。patienceで待っている間も学習は続くため、停止エポックは最良エポックより後になることが普通です。最良重みを復元しなければ、採用されるのは停止時点の（少し悪化した）モデルです。

実装例として、Keras 3の`EarlyStopping`では、監視指標`monitor`のデフォルトは`"val_loss"`（検証損失）、`min_delta`と`patience`のデフォルトはどちらも0、そして**`restore_best_weights`のデフォルトは`False`**です。つまり、設定しなければ最良時点の重みには戻らず、学習終了時点の重みが使われます。「止めたら自動で最良モデルになる」と思い込まないことが大切です。

### 触って覚える：patienceで停止時点がどう変わる？

操作の前に、用語と数値の意味を確認しましょう。

- **エポック**：訓練データを1周学習する単位。横軸は1〜8エポック目です。
- **損失**：誤差の大きさで、小さいほど良い数値です。縦軸が損失です。
- **訓練損失（青）**：訓練データでの損失。下がり続けています。
- **検証損失（橙）**：検証データでの損失。4エポック目に一度悪化し、5エポック目に改善したあと、再び悪化します。
- **最良エポック**：検証損失が最も小さかったエポック。**停止エポック**：patience回改善せず、学習を止めるエポックです。

まず初期設定のpatience=2で、最良エポックと停止エポックの位置を見てください。次にpatienceを1と3に変えて、停止時点と最良モデルがどう変わるかを比べましょう。

この教材は実際のモデル学習ではなく、固定した架空の損失データによる説明用シミュレーションです。検証損失は0.90、0.70、0.55、0.57、0.52、0.53、0.56、0.58、訓練損失も架空の値で、min_delta=0、1エポック目から監視する前提です。停止後の区間は、実際には実行されないため点線で示します。

<link rel="stylesheet" href="{{ '/assets/css/gk-early-stopping-demo.css' | relative_url }}">

<div class="gk-es-demo" data-gk-early-stopping-demo>
  <p class="gk-es-demo__title">patienceを変えて、停止時点を比べよう</p>
  <p class="gk-es-demo__lead">見るポイント：patience=1では一時的な悪化で止めてしまい、patience=3では最良モデルは変わらないまま停止だけが遅れます。</p>

  <div class="gk-es-demo__controls" role="group" aria-label="patienceの選択">
    <span class="gk-es-demo__controls-label">patience：</span>
    <button type="button" class="gk-es-demo__button" data-es-patience="1" aria-pressed="false" disabled>1</button>
    <button type="button" class="gk-es-demo__button" data-es-patience="2" aria-pressed="true" disabled>2</button>
    <button type="button" class="gk-es-demo__button" data-es-patience="3" aria-pressed="false" disabled>3</button>
    <button type="button" class="gk-es-demo__button" data-es-reset disabled>初期設定（patience=2）に戻す</button>
  </div>

  <p class="gk-es-demo__readout" role="status" aria-live="polite" aria-atomic="true" data-es-readout>patience=2：最良エポック 5（最良検証損失 0.52）／停止エポック 7</p>
  <p class="gk-es-demo__note" data-es-note>4エポック目の悪化を1回待つことで、5エポック目の改善（0.52）に到達できます。その後2回改善しなかった7エポック目で停止し、最良モデルは5エポック目です。</p>

  <ul class="gk-es-demo__legend">
    <li><span class="gk-es-demo__swatch gk-es-demo__swatch--train" aria-hidden="true"></span>訓練損失（実線：実行された区間）</li>
    <li><span class="gk-es-demo__swatch gk-es-demo__swatch--val" aria-hidden="true"></span>検証損失（実線：実行された区間）</li>
    <li><span class="gk-es-demo__swatch gk-es-demo__swatch--dashed" aria-hidden="true"></span>停止後の未実行区間（点線）</li>
  </ul>

  <svg class="gk-es-demo__chart" data-es-chart viewBox="0 0 640 360" role="img" aria-label="訓練損失と検証損失の学習曲線。patience=2では、最良は5エポック目（検証損失0.52）、停止は7エポック目です。停止後の区間は点線です。">
    <line class="gk-es-demo__grid" x1="70" y1="280" x2="600" y2="280"></line>
    <line class="gk-es-demo__grid" x1="70" y1="220" x2="600" y2="220"></line>
    <line class="gk-es-demo__grid" x1="70" y1="160" x2="600" y2="160"></line>
    <line class="gk-es-demo__grid" x1="70" y1="100" x2="600" y2="100"></line>
    <line class="gk-es-demo__grid" x1="70" y1="40" x2="600" y2="40"></line>
    <line class="gk-es-demo__axis" x1="70" y1="40" x2="70" y2="310"></line>
    <line class="gk-es-demo__axis" x1="70" y1="310" x2="600" y2="310"></line>
    <text class="gk-es-demo__tick" x="58" y="285" text-anchor="end">0.2</text>
    <text class="gk-es-demo__tick" x="58" y="225" text-anchor="end">0.4</text>
    <text class="gk-es-demo__tick" x="58" y="165" text-anchor="end">0.6</text>
    <text class="gk-es-demo__tick" x="58" y="105" text-anchor="end">0.8</text>
    <text class="gk-es-demo__tick" x="58" y="45" text-anchor="end">1.0</text>
    <text class="gk-es-demo__tick" x="70" y="335" text-anchor="middle">1</text>
    <text class="gk-es-demo__tick" x="145.7" y="335" text-anchor="middle">2</text>
    <text class="gk-es-demo__tick" x="221.4" y="335" text-anchor="middle">3</text>
    <text class="gk-es-demo__tick" x="297.1" y="335" text-anchor="middle">4</text>
    <text class="gk-es-demo__tick" x="372.9" y="335" text-anchor="middle">5</text>
    <text class="gk-es-demo__tick" x="448.6" y="335" text-anchor="middle">6</text>
    <text class="gk-es-demo__tick" x="524.3" y="335" text-anchor="middle">7</text>
    <text class="gk-es-demo__tick" x="600" y="335" text-anchor="middle">8</text>
    <text class="gk-es-demo__axis-title" x="335" y="356" text-anchor="middle">エポック</text>
    <text class="gk-es-demo__axis-title" x="20" y="175" text-anchor="middle" transform="rotate(-90 20 175)">損失</text>
    <path class="gk-es-demo__line gk-es-demo__line--train" data-es-train-solid d="M70.0,85.0 L145.7,154.0 L221.4,196.0 L297.1,220.0 L372.9,238.0 L448.6,253.0 L524.3,265.0"></path>
    <path class="gk-es-demo__line gk-es-demo__line--train gk-es-demo__line--dashed" data-es-train-dashed d="M524.3,265.0 L600.0,274.0"></path>
    <path class="gk-es-demo__line gk-es-demo__line--val" data-es-val-solid d="M70.0,70.0 L145.7,130.0 L221.4,175.0 L297.1,169.0 L372.9,184.0 L448.6,181.0 L524.3,172.0"></path>
    <path class="gk-es-demo__line gk-es-demo__line--val gk-es-demo__line--dashed" data-es-val-dashed d="M524.3,172.0 L600.0,166.0"></path>
    <circle class="gk-es-demo__best-point" data-es-best-point cx="372.9" cy="184" r="8"></circle>
    <text class="gk-es-demo__point-label" data-es-best-label x="372.9" y="214">最良：5エポック目</text>
    <rect class="gk-es-demo__stop-point" data-es-stop-point x="517.3" y="165" width="14" height="14"></rect>
    <text class="gk-es-demo__point-label" data-es-stop-label x="524.3" y="154">停止：7エポック目</text>
  </svg>
</div>

<noscript><p>操作にはJavaScriptが必要です。下の静的な表で、patienceごとの最良エポックと停止エポックを確認できます。</p></noscript>

<script src="{{ '/assets/js/gk-early-stopping-demo.js?v=20270101' | relative_url }}" defer></script>

同じ架空データでの結果を表にまとめると、次のとおりです。

| patience | 最良エポック | 最良検証損失 | 停止エポック |
|---|---|---|---|
| 1 | 3 | 0.55 | 4 |
| 2 | 5 | 0.52 | 7 |
| 3 | 5 | 0.52 | 8 |

patienceが小さすぎると一時的な悪化で止めてしまい、大きすぎると学習時間が長くなるだけで最良モデルは変わらないことがあります。「待つ」ことには、改善を取り逃がさない意味と、無駄な学習を続けるコストの両面があります。

## いつ使う？（得意・不得意）

### 得意な場面

- エポック数を事前に決めにくい
- 学習を続けると過学習しやすい
- 検証性能を監視できる

### 注意点

- 検証データや監視指標が必要で、検証データが小さいと判断が揺れやすい
- 偶然の変動ですぐ停止しない工夫（patienceやmin_delta）が必要
- 早く止めすぎると十分に学習できない（未学習）
- 停止時点と最良時点は別なので、最良重みを使うなら復元設定を確認する

Early Stoppingは過学習対策ですが、L1・L2のように**損失関数へ重みの罰則を直接加える手法ではありません**。学習の進め方（いつ止めるか）を変える手法です。

## G検定ひっかけポイント

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row">
      <th id="gk-es-compare-c0" scope="col" role="columnheader">手法</th>
      <th id="gk-es-compare-c1" scope="col" role="columnheader">仕組みと判断キーワード</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="gk-es-compare-r0" scope="row" role="rowheader" headers="gk-es-compare-c0"><a href="/gk/regularization-l1-l2/">L1・L2正則化</a></th>
      <td role="cell" headers="gk-es-compare-r0 gk-es-compare-c1"><span class="study-comparison__label" aria-hidden="true">仕組みと判断キーワード</span>損失関数に<strong>重みの罰則項</strong>を加え、重みが大きくなりすぎないようにする。「罰則項」「重みの絶対値・二乗」がキーワード。</td>
    </tr>
    <tr role="row">
      <th id="gk-es-compare-r1" scope="row" role="rowheader" headers="gk-es-compare-c0"><a href="/gk/dropout/">Dropout</a></th>
      <td role="cell" headers="gk-es-compare-r1 gk-es-compare-c1"><span class="study-comparison__label" aria-hidden="true">仕組みと判断キーワード</span>学習時に<strong>ニューロンをランダムに無効化</strong>し、特定の経路への依存を抑える。「ランダムに無効化」がキーワード。</td>
    </tr>
    <tr role="row">
      <th id="gk-es-compare-r2" scope="row" role="rowheader" headers="gk-es-compare-c0">Early Stopping</th>
      <td role="cell" headers="gk-es-compare-r2 gk-es-compare-c1"><span class="study-comparison__label" aria-hidden="true">仕組みと判断キーワード</span><strong>検証性能を監視</strong>し、改善が止まったら学習を終了する。「検証性能＋停止」がキーワード。</td>
    </tr>
  </tbody>
</table>

### ❌ テストデータの性能を見ながら停止する

テストデータを繰り返しモデル選択に使うと、最終評価としての独立性が失われ、評価が楽観的になります。停止判断には通常、**検証データ**を使います。

### ❌ 検証損失が一度上がったら必ず即停止

実務では揺らぎがあるため、patienceで一定期間改善を待つことがあります。試験では細かな実装より、**検証性能の悪化を見て過学習前後で止める**という目的を押さえます。

### ❌ 止めた時点のモデルが自動で最良モデルになる

停止エポックは最良エポックより後になることが普通です。Kerasの`restore_best_weights`はデフォルトが`False`なので、設定しなければ終了時点の重みが使われます。

## 確認問題

### 問題1

検証損失がエポック1から順に0.80、0.60、0.62、0.58、0.61、0.63と推移しました。patience=2、min_delta=0で監視し、最良重みを復元する設定（restore_best_weights=True）のとき、停止エポックと復元される最良エポックの組合せとして正しいものはどれか。

- ア：停止エポック4、最良エポック4
- イ：停止エポック5、最良エポック4
- ウ：停止エポック6、最良エポック4
- エ：停止エポック6、最良エポック6

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

検証損失の最小値はエポック4の0.58です。その後エポック5（0.61）とエポック6（0.63）で2回続けて改善しなかったため、patience=2によりエポック6で停止します。復元されるのは最良のエポック4の重みです。

- ア：エポック4は最良時点であり、停止時点ではありません。
- イ：改善しない回数はエポック5の時点でまだ1回で、patience=2には達していません。
- ウ：正しい組合せです。停止エポックと最良エポックが異なる点がポイントです。
- エ：停止時点は最良時点とは限らず、エポック6の検証損失0.63は最良ではありません。

</details>

### 問題2

Early Stoppingに関する説明として、最も適切なものはどれか。

- ア：停止判断にはテストデータを使うと、最終評価の精度も高くなる
- イ：patienceを大きくすれば、汎化性能は必ず改善する
- ウ：KerasのEarlyStoppingでは、restore_best_weightsのデフォルトはFalseであり、設定しなければ学習終了時点の重みが使われる
- エ：min_delta=0.01のとき、検証損失が0.005下がれば必ず改善と数えられる

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

- ア：テストデータを停止判断に使うとモデル選択に使われてしまい、最終評価が楽観的になります。停止判断には検証データを使います。
- イ：長く待つことで一時的な悪化の先の改善に届くこともありますが、最良モデルが変わらないまま学習時間だけが長くなることもあります。必ず改善するとは限りません。
- ウ：正しい説明です。最良時点の重みに戻したい場合は、明示的に有効化する必要があります。
- エ：min_deltaより小さい変化は改善とみなされません。0.005の低下はmin_delta=0.01未満のため、改善とは数えられません。

</details>

## まとめ（試験直前用）

- Early Stopping＝**検証性能を見て学習を止める**
- 目的は過学習を抑え、汎化性能を保つこと
- 停止判断にテストデータを使わない（テストは最終評価用）
- patience＝改善しないエポックを待つ回数、min_delta＝改善とみなす最小幅
- **停止エポックと最良エポックは別**。最良重みの復元は設定次第（KerasではデフォルトFalse）
- L1/L2のような罰則項追加ではなく、Dropoutのようなランダム無効化でもない

## 参考資料（原論文・公式ドキュメント）

- [Automatic early stopping using cross validation: quantifying the criteria｜Neural Networks (1998)](https://doi.org/10.1016/S0893-6080(98)00010-0)
  - Prechelt（1998）。検証誤差を使って過学習の始まりを検出し、収束前に学習を止める考え方のもとで、14種類の自動停止基準を12の課題で実証的に比較した論文です。ゆっくり止める基準は汎化性能が平均で約4%改善する一方、学習時間は約4倍かかるという、待つことの利点とコストのトレードオフを示しています。Early Stoppingの最初の発明と断定するものではなく、停止基準の選び方を定量化した研究として位置づけられます。
- [EarlyStopping｜Keras 3 APIドキュメント](https://keras.io/api/callbacks/early_stopping/)
  - `monitor`（デフォルト`"val_loss"`）、`min_delta`と`patience`（デフォルトはどちらも0）、`restore_best_weights`（デフォルト`False`）の仕様を確認できる公式ドキュメントです。本文の「停止時点と最良時点は別」という注意点の裏付けになります。

{% include gk_article_footer.html %}
