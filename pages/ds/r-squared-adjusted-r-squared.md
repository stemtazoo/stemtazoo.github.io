---
layout: page
title: 自由度調整済み決定係数とは？決定係数との違い【DS検定】
description: "自由度調整済み決定係数は、回帰モデルの説明力を、説明変数の数に応じて調整した指標です。決定係数が変数追加で下がりにくい理由、不要な変数で値が下がる仕組み、負の値、AIC・BICや予測精度との違いをDS検定向けに整理します。"
permalink: /ds/r-squared-adjusted-r-squared/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/r-squared-adjusted-r-squared.png
  width: 1200
  height: 630
  alt: "同じ学習データに不要な説明変数を追加した場合、切片を含む最小二乗回帰では決定係数は維持または上昇するが、自由度調整済み決定係数は下がることもある。"
categories: [data-science]
tags: [ds, modeling, evaluation]
ds_area: datascience
ds_section: modeling
prev: /ds/evaluation-metrics-comparison/
next: /ds/average-methods-comparison/
last_modified_at: 2026-12-22
ds_breadcrumb: standard
---

## まず結論

**自由度調整済み決定係数（Adjusted R²）**とは、回帰モデルの説明力を表す決定係数に対して、**説明変数の数による見かけの改善を差し引いた指標**です。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/r-squared-adjusted-r-squared.png" width="1200" height="630" alt="同じ学習データに不要な説明変数を追加した場合、切片を含む最小二乗回帰では決定係数は維持または上昇するが、自由度調整済み決定係数は下がることもある。" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

DS検定では、次の切り分けが重要です。

<table class="study-comparison study-comparison--stack" id="ds-r2-metric" role="table" aria-label="決定係数と自由度調整済み決定係数の判断ポイント">
  <thead role="rowgroup">
    <tr role="row">
      <th scope="col" role="columnheader" id="ds-r2-metric-col-1">指標</th>
      <th scope="col" role="columnheader" id="ds-r2-metric-col-2">見ていること</th>
      <th scope="col" role="columnheader" id="ds-r2-metric-col-3">試験での判断ポイント</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ds-r2-metric-row-1">決定係数（R²）</th>
      <td role="cell" headers="ds-r2-metric-row-1 ds-r2-metric-col-2"><span class="study-comparison__label" aria-hidden="true">見ていること</span>回帰モデルの説明力</td>
      <td role="cell" headers="ds-r2-metric-row-1 ds-r2-metric-col-3"><span class="study-comparison__label" aria-hidden="true">試験での判断ポイント</span>説明変数を増やすと基本的に下がりにくい</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ds-r2-metric-row-2">自由度調整済み決定係数</th>
      <td role="cell" headers="ds-r2-metric-row-2 ds-r2-metric-col-2"><span class="study-comparison__label" aria-hidden="true">見ていること</span>変数数を考慮した説明力</td>
      <td role="cell" headers="ds-r2-metric-row-2 ds-r2-metric-col-3"><span class="study-comparison__label" aria-hidden="true">試験での判断ポイント</span>不要な変数を追加すると下がることがある</td>
    </tr>
  </tbody>
</table>

迷ったら、**説明変数の数が異なる回帰モデルを比べる話なら、自由度調整済み決定係数**を考えます。

---

## 直感的な説明

売上を説明する回帰モデルを考えます。

最初は、説明変数が「広告費」だけだったとします。そこへ次の変数を追加します。

- 気温
- 曜日
- 店舗面積
- SNS投稿数
- 担当者の人数

説明変数を増やすほど、モデルは手元のデータに合わせやすくなります。そのため、決定係数だけを見ると、モデルが良くなったように見えやすくなります。

しかし、追加した変数が本当に役立っているとは限りません。

- 決定係数：どれくらいデータに当てはまっているかを見る
- 自由度調整済み決定係数：変数を増やした効果が、複雑さに見合うかも見る

自由度調整済み決定係数は、**不要な説明変数を追加して数字だけを良く見せることを防ぐためのチェック**と考えると分かりやすいです。

---

## 定義・仕組み

### 決定係数（R²）

決定係数は、回帰モデルが目的変数のばらつきをどれくらい説明できているかを表します。

切片を含み、学習に使ったデータへの当てはまりを見る基本的な場面では、0から1の範囲で考えることが多いです。

- 1に近い：モデルの説明力が高い
- 0に近い：モデルの説明力が低い

ただし、未知データで評価した場合や、切片を含まないモデルなどでは、決定係数が負になることがあります。負の決定係数は、**目的変数の平均値を予測し続ける単純な方法よりも当てはまりが悪い**ことを示します。

決定係数の注意点は、説明変数を追加すると基本的に下がりにくいことです。役に立たない変数を加えても、手元のデータへの当てはまりは維持または改善しやすくなります。

### 自由度調整済み決定係数（Adjusted R²）

自由度調整済み決定係数は、決定係数に対して、データ数と説明変数の数を考慮した調整を加えます。

説明変数を追加したときの動きは、次のように整理できます。

<table class="study-comparison study-comparison--stack" id="ds-r2-added-variable" role="table" aria-label="追加した説明変数と指標の動き">
  <thead role="rowgroup">
    <tr role="row">
      <th scope="col" role="columnheader" id="ds-r2-added-variable-col-1">追加した変数</th>
      <th scope="col" role="columnheader" id="ds-r2-added-variable-col-2">自由度調整済み決定係数の動き</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ds-r2-added-variable-row-1">モデルの説明に十分役立つ</th>
      <td role="cell" headers="ds-r2-added-variable-row-1 ds-r2-added-variable-col-2"><span class="study-comparison__label" aria-hidden="true">自由度調整済み決定係数の動き</span>上がることがある</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ds-r2-added-variable-row-2">ほとんど役立たない</th>
      <td role="cell" headers="ds-r2-added-variable-row-2 ds-r2-added-variable-col-2"><span class="study-comparison__label" aria-hidden="true">自由度調整済み決定係数の動き</span>下がることがある</td>
    </tr>
  </tbody>
</table>

同じモデルでは、自由度調整済み決定係数は通常、決定係数以下になります。また、モデルの説明力が低い場合は負の値になることもあります。

DS検定では、細かい計算式よりも、次の関係を押さえることが重要です。

<table class="study-comparison study-comparison--pair" id="ds-r2-comparison" role="table" aria-label="状況別の決定係数と自由度調整済み決定係数">
  <thead role="rowgroup">
    <tr role="row">
      <th scope="col" role="columnheader" id="ds-r2-comparison-col-1">状況</th>
      <th scope="col" role="columnheader" id="ds-r2-comparison-col-2">決定係数</th>
      <th scope="col" role="columnheader" id="ds-r2-comparison-col-3">自由度調整済み決定係数</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ds-r2-comparison-row-1">説明変数を追加する</th>
      <td role="cell" headers="ds-r2-comparison-row-1 ds-r2-comparison-col-2"><span class="study-comparison__label" aria-hidden="true">決定係数</span>基本的に下がりにくい</td>
      <td role="cell" headers="ds-r2-comparison-row-1 ds-r2-comparison-col-3"><span class="study-comparison__label" aria-hidden="true">自由度調整済み決定係数</span>不要な変数なら下がることがある</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ds-r2-comparison-row-2">モデルの当てはまりを見る</th>
      <td role="cell" headers="ds-r2-comparison-row-2 ds-r2-comparison-col-2"><span class="study-comparison__label" aria-hidden="true">決定係数</span>使える</td>
      <td role="cell" headers="ds-r2-comparison-row-2 ds-r2-comparison-col-3"><span class="study-comparison__label" aria-hidden="true">自由度調整済み決定係数</span>使える</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ds-r2-comparison-row-3">変数数が異なるモデルを比較する</th>
      <td role="cell" headers="ds-r2-comparison-row-3 ds-r2-comparison-col-2"><span class="study-comparison__label" aria-hidden="true">決定係数</span>注意が必要</td>
      <td role="cell" headers="ds-r2-comparison-row-3 ds-r2-comparison-col-3"><span class="study-comparison__label" aria-hidden="true">自由度調整済み決定係数</span>より適している</td>
    </tr>
  </tbody>
</table>

### AIC・BICとの違い

自由度調整済み決定係数、AIC、BICは、いずれもモデルの複雑さを意識した比較に使われますが、読み方が違います。

<table class="study-comparison study-comparison--stack" id="ds-r2-model-criteria" role="table" aria-label="自由度調整済み決定係数とAIC・BIC">
  <thead role="rowgroup">
    <tr role="row">
      <th scope="col" role="columnheader" id="ds-r2-model-criteria-col-1">指標</th>
      <th scope="col" role="columnheader" id="ds-r2-model-criteria-col-2">主な役割</th>
      <th scope="col" role="columnheader" id="ds-r2-model-criteria-col-3">良い方向</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ds-r2-model-criteria-row-1">自由度調整済み決定係数</th>
      <td role="cell" headers="ds-r2-model-criteria-row-1 ds-r2-model-criteria-col-2"><span class="study-comparison__label" aria-hidden="true">主な役割</span>回帰モデルの説明力を変数数で調整</td>
      <td role="cell" headers="ds-r2-model-criteria-row-1 ds-r2-model-criteria-col-3"><span class="study-comparison__label" aria-hidden="true">良い方向</span>大きい方がよい</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ds-r2-model-criteria-row-2">AIC</th>
      <td role="cell" headers="ds-r2-model-criteria-row-2 ds-r2-model-criteria-col-2"><span class="study-comparison__label" aria-hidden="true">主な役割</span>当てはまりと複雑さのバランスを評価</td>
      <td role="cell" headers="ds-r2-model-criteria-row-2 ds-r2-model-criteria-col-3"><span class="study-comparison__label" aria-hidden="true">良い方向</span>小さい方がよい</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ds-r2-model-criteria-row-3">BIC</th>
      <td role="cell" headers="ds-r2-model-criteria-row-3 ds-r2-model-criteria-col-2"><span class="study-comparison__label" aria-hidden="true">主な役割</span>AICより複雑なモデルへ強めのペナルティを与える</td>
      <td role="cell" headers="ds-r2-model-criteria-row-3 ds-r2-model-criteria-col-3"><span class="study-comparison__label" aria-hidden="true">良い方向</span>小さい方がよい</td>
    </tr>
  </tbody>
</table>

自由度調整済み決定係数は、原則として**同じ目的変数と同じ標本に当てはめた回帰モデル**を比較するときに使います。目的変数や評価データが異なるモデルの値を、そのまま比較してはいけません。

---

## どんな場面で使う？

### 説明変数の数が異なるモデルを比べる

自由度調整済み決定係数は、説明変数の数が異なる回帰モデルを比較するときに使います。

<table class="study-comparison study-comparison--stack" id="ds-r2-model-example" role="table" aria-label="モデルAとモデルBの説明変数">
  <thead role="rowgroup">
    <tr role="row">
      <th scope="col" role="columnheader" id="ds-r2-model-example-col-1">モデル</th>
      <th scope="col" role="columnheader" id="ds-r2-model-example-col-2">説明変数</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="ds-r2-model-example-row-1">モデルA</th>
      <td role="cell" headers="ds-r2-model-example-row-1 ds-r2-model-example-col-2"><span class="study-comparison__label" aria-hidden="true">説明変数</span>広告費だけ</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="ds-r2-model-example-row-2">モデルB</th>
      <td role="cell" headers="ds-r2-model-example-row-2 ds-r2-model-example-col-2"><span class="study-comparison__label" aria-hidden="true">説明変数</span>広告費、気温、曜日、SNS投稿数など</td>
    </tr>
  </tbody>
</table>

モデルBの決定係数が高くても、不要な変数を追加しただけかもしれません。自由度調整済み決定係数を確認すると、**変数を増やした効果が複雑さに見合うか**を判断しやすくなります。

### 変数選択の参考にする

実務では、説明変数を追加した前後で自由度調整済み決定係数を比較し、追加した変数がモデルの説明に役立っているかを確認します。

ただし、自由度調整済み決定係数だけで変数を機械的に選ぶのは危険です。業務上の意味、データ漏えい、多重共線性、因果関係、未知データでの予測性能も確認します。

### 予測モデルを評価する

自由度調整済み決定係数は、未知データでの予測精度を保証する指標ではありません。

予測性能を確認するときは、次のような方法も組み合わせます。

- 検証データやテストデータで評価する
- 交差検証を行う
- MAEやMSEなどの誤差指標を確認する

---

## よくある誤解・混同

### 誤解1：決定係数が高ければ必ず良いモデル

これは誤りです。

決定係数は、説明変数を増やすと高く見えやすくなります。過学習しているモデルでも、学習データ上の決定係数だけを見ると良く見えることがあります。

### 誤解2：自由度調整済み決定係数は決定係数より高い

これも誤りです。

自由度調整済み決定係数には変数数への調整が入るため、同じモデルでは通常、決定係数以下になります。

### 誤解3：自由度調整済み決定係数が最大なら予測精度も最高

自由度調整済み決定係数は、主に回帰モデルの説明力と複雑さを見る指標です。未知データでの予測誤差を直接表すわけではありません。

### 誤解4：説明変数を追加すると必ず値が上がる

決定係数は基本的に下がりにくい一方で、自由度調整済み決定係数は、役に立たない変数を追加すると下がることがあります。

### 誤解5：相関係数と同じ指標である

相関係数は、2つの変数の直線的な関係の強さと向きを表します。決定係数と自由度調整済み決定係数は、回帰モデルの説明力を評価する指標です。

単回帰では決定係数と相関係数の2乗が一致することがありますが、役割は同じではありません。

### 選択肢の判断基準

- 「説明変数を増やすと下がりにくい」→ 決定係数
- 「説明変数の数を考慮する」→ 自由度調整済み決定係数
- 「変数数が異なる回帰モデルを比較する」→ 自由度調整済み決定係数
- 「値が小さいモデルを選ぶ」→ AICやBICの可能性
- 「未知データの予測誤差」→ MAEやMSE、交差検証を考える

---

## 確認問題（DS検定対策）

説明変数の数が異なる複数の回帰モデルを比較するとき、最も適切な考え方はどれか。

- ア. 決定係数が少しでも高いモデルを、常に最も良いモデルとする。
- イ. 説明変数を増やすほど、自由度調整済み決定係数は必ず上がる。
- ウ. 自由度調整済み決定係数を用いて、説明変数の数も考慮して比較する。
- エ. 自由度調整済み決定係数は、分類モデルの正解率を表す。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：ウ**

### 解説

- ア：不適切です。決定係数は説明変数を増やすと高く見えやすいため、常に最良とは判断できません。
- イ：不適切です。役に立たない変数を追加すると、自由度調整済み決定係数は下がることがあります。
- ウ：適切です。自由度調整済み決定係数は、説明変数の数を考慮して回帰モデルを比較する指標です。
- エ：不適切です。自由度調整済み決定係数は、回帰モデルの説明力を評価する指標です。

判断ポイントは、**説明変数の数が異なる回帰モデルの比較なら、自由度調整済み決定係数を考える**ことです。

</details>

---

## まとめ（試験直前用）

- 決定係数は、回帰モデルの説明力を見る指標
- 説明変数を増やすと、決定係数は基本的に下がりにくい
- 自由度調整済み決定係数は、説明変数の数を考慮する
- 不要な変数を追加すると、自由度調整済み決定係数は下がることがある
- AIC・BICは小さい方、自由度調整済み決定係数は大きい方を選ぶ

迷ったら、**「変数を増やしただけで良く見えていないか？」**を確認します。

## 参考情報

- scikit-learn公式ドキュメント：[R²（決定係数）の定義と負の値になる場合](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.r2_score.html)

## 対応スキル項目（ver.6 データサイエンス）

- **分類**：解析技術
- **スキルカテゴリ**：モデル化
- **サブカテゴリ**：回帰・分類
- **必須スキル**：—
- ★ 重回帰分析において偏回帰係数と標準偏回帰係数、重相関係数、自由度調整済み決定係数について説明できる
- [ver.6 ★1スキルチェックで確認する](/ds/datascience-skillcheck/)
