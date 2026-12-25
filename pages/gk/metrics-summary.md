---
layout: page
title: 分類の評価指標まとめ｜Accuracy・Precision・Recall・F1・ROC・PR【G検定】
description: "分類の主要評価指標を、全体正解率・誤検知・見逃し・PrecisionとRecallのバランス・しきい値全体という観点で整理します。Accuracy、Precision、Recall、F1、ROC-AUC、PR曲線をG検定で選択肢から切り分ける判断基準を確認できます。"
permalink: /gk/metrics-summary/
tags: [gk, 機械学習, 評価指標, まとめ, 頻出]
gk_section: 機械学習の概要/モデルの選択・評価/分類の評価指標
gk_order: 0
last_modified_at: 2026-12-25
---

## まず結論

分類の評価指標は、分類モデルの予測がどれだけ目的に合っているかを数値や曲線で評価するものです。**同じモデルでも、どの失敗を重く見るかによって選ぶ指標は変わります。**

<table class="study-comparison study-comparison--stack" role="table" aria-label="分類評価指標の目的と注意点">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="gk-metrics-choice-c0">指標</th><th role="columnheader" scope="col" id="gk-metrics-choice-c1">何を評価するか</th><th role="columnheader" scope="col" id="gk-metrics-choice-c2">注意点</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-choice-r0" headers="gk-metrics-choice-c0"><a href="/gk/accuracy/">Accuracy（正解率）</a></th>
      <td role="cell" headers="gk-metrics-choice-r0 gk-metrics-choice-c1"><span class="study-comparison__label" aria-hidden="true">何を評価するか</span>全件の正解割合</td>
      <td role="cell" headers="gk-metrics-choice-r0 gk-metrics-choice-c2"><span class="study-comparison__label" aria-hidden="true">注意点</span>多数派だけ当てるモデルでも高くなり得る</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-choice-r1" headers="gk-metrics-choice-c0"><a href="/gk/precision/">Precision（適合率）</a></th>
      <td role="cell" headers="gk-metrics-choice-r1 gk-metrics-choice-c1"><span class="study-comparison__label" aria-hidden="true">何を評価するか</span>陽性と予測した中での正解割合（誤検知を意識）</td>
      <td role="cell" headers="gk-metrics-choice-r1 gk-metrics-choice-c2"><span class="study-comparison__label" aria-hidden="true">注意点</span>陽性を少ししか拾わなくても高くなり得る</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-choice-r2" headers="gk-metrics-choice-c0"><a href="/gk/recall/">Recall（再現率）</a></th>
      <td role="cell" headers="gk-metrics-choice-r2 gk-metrics-choice-c1"><span class="study-comparison__label" aria-hidden="true">何を評価するか</span>実際の陽性を拾えた割合（見逃しを意識）</td>
      <td role="cell" headers="gk-metrics-choice-r2 gk-metrics-choice-c2"><span class="study-comparison__label" aria-hidden="true">注意点</span>全件を陽性と判定しても1になる（陽性が存在する場合）</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-choice-r3" headers="gk-metrics-choice-c0"><a href="/gk/f1-score/">F1-score</a></th>
      <td role="cell" headers="gk-metrics-choice-r3 gk-metrics-choice-c1"><span class="study-comparison__label" aria-hidden="true">何を評価するか</span>PrecisionとRecallの調和平均</td>
      <td role="cell" headers="gk-metrics-choice-r3 gk-metrics-choice-c2"><span class="study-comparison__label" aria-hidden="true">注意点</span>TNを直接評価しない。誤検知と見逃しの費用は別に検討する</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-choice-r4" headers="gk-metrics-choice-c0"><a href="/gk/roc-auc/">ROC-AUC</a></th>
      <td role="cell" headers="gk-metrics-choice-r4 gk-metrics-choice-c1"><span class="study-comparison__label" aria-hidden="true">何を評価するか</span>ROC曲線の下の面積。スコアの識別・順位付け性能</td>
      <td role="cell" headers="gk-metrics-choice-r4 gk-metrics-choice-c2"><span class="study-comparison__label" aria-hidden="true">注意点</span>特定のしきい値での性能や確率の正確さは保証しない</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-choice-r5" headers="gk-metrics-choice-c0"><a href="/gk/precision-recall-curve/">PR曲線</a></th>
      <td role="cell" headers="gk-metrics-choice-r5 gk-metrics-choice-c1"><span class="study-comparison__label" aria-hidden="true">何を評価するか</span>しきい値ごとのPrecisionとRecallの関係</td>
      <td role="cell" headers="gk-metrics-choice-r5 gk-metrics-choice-c2"><span class="study-comparison__label" aria-hidden="true">注意点</span>陽性率にも影響される。比較条件をそろえる</td>
    </tr>
  </tbody>
</table>

Accuracy・Precision・Recall・F1は、あるしきい値で得られた分類結果を評価します。ROC曲線・PR曲線は、しきい値を動かしたときの性能を比較します。この違いがG検定での重要な判断軸です。

## 直感的な説明

工場で製品1,000個を画像検査するとします。説明用の架空の数値で、実際には不良品20個、良品980個が含まれています。不良品を陽性、良品を陰性とします。

もしAIがすべてを良品と判定すると、980個は正解なのでAccuracyは98%です。しかし、**不良品20個をすべて見逃すため、Recallは0%**です。

- 不良品を見逃さず検出したい → Recall
- 不良品と判定された製品の再検査を効率化したい → Precision
- 誤検知・見逃しの両方をバランスよく扱いたい → F1

正解率が高いだけで、良い検査モデルとは言い切れません。

## 定義・仕組み

### 混同行列と4つの分類結果

ある二値分類モデルAの判定結果を、[混同行列](/gk/confusion-matrix/)に整理します。

| 実際＼予測 | 不良（陽性） | 良品（陰性） |
| --- | ---: | ---: |
| 不良 | TP：18 | FN：2 |
| 良品 | FP：12 | TN：968 |

- TP（真陽性）：不良品を正しく検出した18個
- TN（真陰性）：良品を正しく判定した968個
- FP（偽陽性）：良品を不良品と誤検知した12個
- FN（偽陰性）：不良品を良品と見逃した2個

**PrecisionとRecallは分子が同じTPで、分母が違います。** 以下では同じ混同行列から4つの指標を求め、どこに注目しているかを見比べます。

### Accuracy（正解率）：全件が分母

$$
\mathrm{Accuracy}=\frac{TP+TN}{TP+TN+FP+FN}
$$

$$
=\frac{18+968}{1000}=98.6\%
$$

全件のうち正しく判定した割合です。良品が大多数を占める場合、良品の正解数に強く影響されます。

### Precision（適合率）：予測陽性が分母

$$
\mathrm{Precision}=\frac{TP}{TP+FP}
$$

$$
=\frac{18}{18+12}=60\%
$$

不良品と判定した30個のうち、本当に不良品だったのは18個です。再検査に回した製品がどれだけ的確だったかを表します。

### Recall（再現率）：実際陽性が分母

$$
\mathrm{Recall}=\frac{TP}{TP+FN}
$$

$$
=\frac{18}{18+2}=90\%
$$

実際の不良品20個のうち18個を検出できました。RecallはTPR（真陽性率）とも呼ばれます。

### F1-score：PrecisionとRecallを両立させる

Precisionを $P$、Recallを $R$ とすると、F1は次の調和平均です。

$$
F_1=\frac{2PR}{P+R}
$$

$$
=\frac{2\times0.6\times0.9}{0.6+0.9}
=0.72
$$

F1は72%です。算術平均の75%ではありません。片方だけが高くても、もう片方が低いと高くなりにくい指標です。

分母が0になる場合には指標が数学的に未定義となることがあります。例えば1件も陽性と予測しなければPrecisionの分母は0です。ツールの扱い（0として表示するなど）と区別します。

### ROC曲線とPR曲線：しきい値全体の比較

「不良らしさ」のスコアがしきい値以上なら不良と判定する場合を考えます。

- しきい値を下げると、陽性と判定する製品が増え、RecallとFPRは下がりません。
- しきい値を上げると、陽性判定が減り、見逃しが増える場合があります。
- Precisionは高いしきい値で上がりやすい傾向がありますが、データの順位によって変わるため単調に増えるとは限りません。

FPR（偽陽性率）は、実際の陰性のうち誤って陽性とした割合です。

$$
\mathrm{FPR}=\frac{FP}{FP+TN}
$$

モデルAでは12個を誤検知しているため、FPRは12 ÷ 980 ≒ 1.22%です。Precisionが60%でもFPRは低い、ということが起こります。PrecisionとFPRは分母が異なるためです。

<table class="study-comparison study-comparison--pair" role="table" aria-label="ROC曲線とPR曲線の比較">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="gk-metrics-curves-c0">比較軸</th><th role="columnheader" scope="col" id="gk-metrics-curves-c1">ROC曲線</th><th role="columnheader" scope="col" id="gk-metrics-curves-c2">PR曲線</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-curves-r0" headers="gk-metrics-curves-c0">横軸</th>
      <td role="cell" headers="gk-metrics-curves-r0 gk-metrics-curves-c1"><span class="study-comparison__label" aria-hidden="true">ROC曲線</span>FPR（偽陽性率）</td>
      <td role="cell" headers="gk-metrics-curves-r0 gk-metrics-curves-c2"><span class="study-comparison__label" aria-hidden="true">PR曲線</span>Recall（再現率）</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-curves-r1" headers="gk-metrics-curves-c0">縦軸</th>
      <td role="cell" headers="gk-metrics-curves-r1 gk-metrics-curves-c1"><span class="study-comparison__label" aria-hidden="true">ROC曲線</span>TPR（真陽性率＝Recall）</td>
      <td role="cell" headers="gk-metrics-curves-r1 gk-metrics-curves-c2"><span class="study-comparison__label" aria-hidden="true">PR曲線</span>Precision（適合率）</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-curves-r2" headers="gk-metrics-curves-c0">見たい性能</th>
      <td role="cell" headers="gk-metrics-curves-r2 gk-metrics-curves-c1"><span class="study-comparison__label" aria-hidden="true">ROC曲線</span>陽性と陰性の識別</td>
      <td role="cell" headers="gk-metrics-curves-r2 gk-metrics-curves-c2"><span class="study-comparison__label" aria-hidden="true">PR曲線</span>陽性予測の正確さと検出の両立</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-curves-r3" headers="gk-metrics-curves-c0">代表的な要約</th>
      <td role="cell" headers="gk-metrics-curves-r3 gk-metrics-curves-c1"><span class="study-comparison__label" aria-hidden="true">ROC曲線</span>ROC-AUC（曲線下の面積）</td>
      <td role="cell" headers="gk-metrics-curves-r3 gk-metrics-curves-c2"><span class="study-comparison__label" aria-hidden="true">PR曲線</span>AP（Average Precision）など</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-curves-r4" headers="gk-metrics-curves-c0">ランダムな順位付けの基準</th>
      <td role="cell" headers="gk-metrics-curves-r4 gk-metrics-curves-c1"><span class="study-comparison__label" aria-hidden="true">ROC曲線</span>対角線（AUC 0.5）</td>
      <td role="cell" headers="gk-metrics-curves-r4 gk-metrics-curves-c2"><span class="study-comparison__label" aria-hidden="true">PR曲線</span>陽性の割合が基準</td>
    </tr>
  </tbody>
</table>

ROC-AUCは、同じスコアと正解ラベルに対して1つのしきい値を変更しても変わりません。PR曲線のAPはPrecisionの値をRecallの増加量で重みづけして要約する代表的な指標です。台形則で求めるPR曲線の面積と必ずしも同じではありません。

陽性が少ない不均衡データでは、陰性が多いためFPRが低く見えても、陽性と判定された中に多くの誤検知が含まれることがあります。陽性クラスの性能を重視したいときは、ROC-AUCに加えてPR曲線を確認すると有用です。

## いつ使う？（得意・不得意）

### 同じデータでモデルAとBを比較

前の1,000個のテストデータに対して、モデルBは不良品を10個検出し、良品を2個だけ誤検知したとします（TP＝10、FN＝10、FP＝2、TN＝978）。比較するデータと陽性の定義は同じです。

| 指標 | モデルA | モデルB |
| --- | ---: | ---: |
| Accuracy | 98.6% | 98.8% |
| Precision | 60.0% | 83.3% |
| Recall | 90.0% | 50.0% |
| F1 | 72.0% | 62.5% |
| FP（個） | 12 | 2 |
| FN（個） | 2 | 10 |

※ 表示値は必要に応じて小数第1位に丸めています。

モデルBは全体正解率と適合率で上回りますが、不良品の半分を見逃します。モデルAは再検査の負担が大きい代わりに、見逃しを抑えています。

- 見逃しを抑えたい工程 → モデルA（Recallを優先）
- 誤検知による再検査を減らしたい工程 → モデルB（PrecisionとFPを確認）
- 両方の割合をまとめて比較したい → F1ではモデルA

Precisionだけで誤検知件数そのものを比較できるとは限りません。業務ではFP・FNの実数や費用も確認します。

### モデルとしきい値を一緒に選ぶ：製品の外観検査

別の検査工程で、不良品を画像から検出し、判定結果を20 ms以内に返せるモデルを候補C・Dから選ぶとします。見逃しを抑えるため、**不良品のRecallを95%以上**にします。検証用データで各モデルのしきい値を調整したあと、別の製造ロットの画像と実機相当の装置で比較します。

<table class="study-comparison study-comparison--stack" role="table" aria-label="異なる検査モデルの運用性能">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="gk-metrics-operation-c0">モデル</th><th role="columnheader" scope="col" id="gk-metrics-operation-c1">Recall</th><th role="columnheader" scope="col" id="gk-metrics-operation-c2">誤検知</th><th role="columnheader" scope="col" id="gk-metrics-operation-c3">判定時間</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-operation-r0" headers="gk-metrics-operation-c0">C</th>
      <td role="cell" headers="gk-metrics-operation-r0 gk-metrics-operation-c1"><span class="study-comparison__label" aria-hidden="true">Recall</span>98%</td>
      <td role="cell" headers="gk-metrics-operation-r0 gk-metrics-operation-c2"><span class="study-comparison__label" aria-hidden="true">誤検知</span>40件</td>
      <td role="cell" headers="gk-metrics-operation-r0 gk-metrics-operation-c3"><span class="study-comparison__label" aria-hidden="true">判定時間</span>12 ms</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-metrics-operation-r1" headers="gk-metrics-operation-c0">D</th>
      <td role="cell" headers="gk-metrics-operation-r1 gk-metrics-operation-c1"><span class="study-comparison__label" aria-hidden="true">Recall</span>97%</td>
      <td role="cell" headers="gk-metrics-operation-r1 gk-metrics-operation-c2"><span class="study-comparison__label" aria-hidden="true">誤検知</span>25件</td>
      <td role="cell" headers="gk-metrics-operation-r1 gk-metrics-operation-c3"><span class="study-comparison__label" aria-hidden="true">判定時間</span>35 ms</td>
    </tr>
  </tbody>
</table>

同じテスト画像で測ったとすると、モデルDは良品の誤検知が少なく、モデルCはRecallと判定時間の両方の条件を満たします。この設備ではモデルCが候補です。判定時間の制約が緩く、手作業の再検査を減らしたい工程では、モデルDも選べます。

実際にはしきい値の調整と最終性能の評価で別のデータを使い、評価データに合わせすぎないようにします。

## G検定ひっかけポイント

- ❌ **Accuracyが高いなら不良品の検出性能も高い** → クラス不均衡ではRecallなどを確認する。
- ❌ **Precisionは実際の陽性をどれだけ拾えたか** → それはRecall。Precisionは予測陽性が分母。
- ❌ **F1はPrecisionとRecallの算術平均** → 調和平均。TNを式に直接含まない。
- ❌ **ROC曲線の横軸はPrecision** → 横軸はFPR、縦軸はTPR。PR曲線は横軸Recall・縦軸Precision。
- ❌ **ROC-AUCが高ければ特定のしきい値でも必ず最適** → しきい値全体の性能であり、運用条件に合うとは限らない。
- ❌ **すべての分類指標は1つの混同行列から計算できる** → ROC-AUCやPR曲線には通常、複数のしきい値での評価に必要なスコアと正解ラベルが必要。

## まとめ（試験直前用）

- Accuracy＝全件の正解割合。多数派に偏るときは注意。
- Precision＝予測陽性が分母。Recall＝実際陽性が分母。
- F1＝PrecisionとRecallの調和平均。
- ROC曲線＝横軸FPR・縦軸Recall。PR曲線＝横軸Recall・縦軸Precision。
- 指標を選ぶときはFP（誤検知）とFN（見逃し）のどちらが問題になるかを考える。

### 次に読むなら

- FPやFNを実際に変えて、評価指標がどう変わるか → [混同行列の操作教材](/gk/confusion-matrix/)
- しきい値を動かしたとき、ROC曲線の点がどう変わるか → [ROC曲線・AUCの操作教材](/gk/roc-auc/)
- 陽性の少ないデータでの評価をさらに理解する → [Precision-Recall曲線](/gk/precision-recall-curve/)

## 参考資料

- [Metrics and scoring: quantifying the quality of predictions｜scikit-learn](https://scikit-learn.org/stable/modules/model_evaluation.html#classification-metrics)
  - 分類指標の定義、計算方法、ROC-AUCとAPがスコアを使って計算される点を確認できます。
- [Tuning the decision threshold for class prediction｜scikit-learn](https://scikit-learn.org/stable/modules/classification_threshold.html)
  - 業務目的に合わせたしきい値の調整と、調整用データを分ける必要性を確認できます。

{% include gk_article_footer.html %}
