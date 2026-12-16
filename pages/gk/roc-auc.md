---
layout: page
title: ROC曲線・AUCとは？TPRとFPRで分類性能を比較【G検定】
description: "ROC曲線を「しきい値を動かしたときのTPRとFPRの関係」として整理し、AUCがその曲線全体を1つの値で要約する指標であることをG検定向けに解説します。Precision-Recall曲線との使い分けや、AUCが高くても特定しきい値で誤検知が少ないとは限らない点も確認します。"
permalink: /gk/roc-auc/
tags: [gk, 機械学習, 評価指標, 頻出]
gk_section: 機械学習の概要/モデルの選択・評価/分類の評価指標
gk_order: 6
last_modified_at: 2026-12-02
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/roc-auc.png"
  width: 1200
  height: 630
  alt: "横軸FPR（偽陽性率）、縦軸TPR（真陽性率）のROC曲線と、その下を塗りつぶしたAUC。対角線はランダムな分類の基準"
---

## まず結論

ROC曲線は、**分類のしきい値を変えたときの TPR（真陽性率）と FPR（偽陽性率）の関係を見るグラフ**です。

AUCは、そのROC曲線の下の面積で、**しきい値全体を通した識別性能を1つの値で要約**します。

試験ではまず、

- **縦軸：** TPR（Recall）
- **横軸：** FPR
- **曲線全体を要約：** AUC

と切り分けます。

<figure class="gk-eyecatch" style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/roc-auc-mobile.png" width="1122" height="1402">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/roc-auc.png" width="1200" height="630" alt="横軸FPR（偽陽性率）、縦軸TPR（真陽性率）のROC曲線と、その下を塗りつぶしたAUC。対角線はランダムな分類の基準" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
</figure>

## 直感的な説明

陽性と判定するしきい値を緩くすると、多くの陽性を拾いやすくなりますが、陰性を誤って陽性とするケースも増えやすくなります。

```text
しきい値を緩くする
→ TPR は上がりやすい
→ FPR も上がりやすい
```

逆に、しきい値を厳しくすると誤検知は減りやすい一方、見逃しが増えることがあります。

ROC曲線は、この**拾いやすさと誤検知のトレードオフを、しきい値全体で見る**ためのものです。

## 定義・仕組み

ROC曲線の軸は次のとおりです。

<table class="study-comparison study-comparison--stack" role="table" aria-label="ROC曲線の軸と評価指標">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="gk-roc-axis-metrics-c0">指標</th><th role="columnheader" scope="col" id="gk-roc-axis-metrics-c1">式</th><th role="columnheader" scope="col" id="gk-roc-axis-metrics-c2">意味</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-roc-axis-metrics-r0" headers="gk-roc-axis-metrics-c0">TPR</th>
      <td role="cell" headers="gk-roc-axis-metrics-r0 gk-roc-axis-metrics-c1"><span class="study-comparison__label" aria-hidden="true">式</span>TP / (TP + FN)</td>
      <td role="cell" headers="gk-roc-axis-metrics-r0 gk-roc-axis-metrics-c2"><span class="study-comparison__label" aria-hidden="true">意味</span>実際の陽性をどれだけ拾えたか。Recallと同じ</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-roc-axis-metrics-r1" headers="gk-roc-axis-metrics-c0">FPR</th>
      <td role="cell" headers="gk-roc-axis-metrics-r1 gk-roc-axis-metrics-c1"><span class="study-comparison__label" aria-hidden="true">式</span>FP / (FP + TN)</td>
      <td role="cell" headers="gk-roc-axis-metrics-r1 gk-roc-axis-metrics-c2"><span class="study-comparison__label" aria-hidden="true">意味</span>実際の陰性をどれだけ誤って陽性にしたか</td>
    </tr>
  </tbody>
</table>

AUC（Area Under the Curve）はROC曲線の下の面積です。

- **AUC = 1.0 に近い**：陽性と陰性をうまく順位付けできている
- **AUC = 0.5 付近**：ランダムな順位付けに近い

AUCは、**1つの固定しきい値でのAccuracyやPrecisionではなく、スコアの順位付け性能をしきい値全体で要約する指標**と考えると分かりやすいです。

### 数値例：しきい値を変えるとROC曲線の点はどう動く？

ある二値分類モデルが、4件に対して「陽性らしさ」のスコアを出したとします。以下は説明用に作ったデータです。

スコアがしきい値以上なら陽性と判定します。実際の陽性2件・陰性2件は固定です。

### 触って覚える：しきい値とROC曲線

まず「しきい値」を0.80から0.70に下げて、陰性のBが陽性判定になり、グラフの点が右へ動くことを確認しましょう。

<div id="gk-roc-demo">
  <label for="gk-roc-threshold">しきい値：<output id="gk-roc-value" for="gk-roc-threshold">0.80</output></label>
  <input id="gk-roc-threshold" type="range" min="0" max="100" step="1" value="80" disabled>
  <div class="gk-roc-results" aria-live="polite">
    <div><strong>TPR（真陽性率）</strong><output id="gk-roc-tpr">50%</output><span id="gk-roc-tpr-calc">1 / 2</span></div>
    <div><strong>FPR（偽陽性率）</strong><output id="gk-roc-fpr">0%</output><span id="gk-roc-fpr-calc">0 / 2</span></div>
  </div>
  <figure class="gk-roc-figure">
    <svg viewBox="0 0 300 286" width="300" height="286" role="img" aria-labelledby="gk-roc-title gk-roc-desc">
      <title id="gk-roc-title">ROC曲線と現在のしきい値</title>
      <desc id="gk-roc-desc">AUCは0.75。現在のFPRは0、TPRは0.5。</desc>
      <path d="M48 234 V129 H153 V24 H258 V234 Z" fill="#e2eefb"/>
      <g stroke="#cbd5e1" stroke-width="1" fill="none"><path d="M48 129 H258 M48 24 H258 M153 24 V234 M258 24 V234"/></g>
      <path d="M48 234 L258 24" stroke="#64748b" stroke-dasharray="5 4" fill="none"/>
      <path d="M48 24 V234 H258" stroke="#475569" stroke-width="1.5" fill="none"/>
      <path id="gk-roc-curve" d="M48 234 V129 H153 V24 H258" stroke="#527ba5" stroke-width="3" fill="none" stroke-linejoin="round"/>
      <circle id="gk-roc-point" cx="48" cy="129" r="6" fill="#94601e" stroke="#fff" stroke-width="1.5"/>
      <g font-size="13" fill="#263746">
        <g text-anchor="end"><text x="39" y="238">0</text><text x="39" y="133">0.5</text><text x="39" y="28">1</text></g>
        <g text-anchor="middle"><text x="48" y="252">0</text><text x="153" y="252">0.5</text><text x="258" y="252">1</text><text x="153" y="275">FPR（偽陽性率）</text><text transform="translate(13 129) rotate(-90)">TPR（真陽性率）</text></g>
        <text x="207" y="191" text-anchor="middle" font-weight="700">AUC = 0.75</text>
      </g>
    </svg>
    <figcaption>青い線：ROC曲線、青い面積：AUC、茶色の点：現在のしきい値、破線：ランダム分類の基準。点だけが動き、曲線とAUCは固定です。</figcaption>
  </figure>
  <table class="gk-roc-table">
    <thead><tr><th scope="col">データ</th><th scope="col">実際</th><th scope="col">スコア</th><th scope="col">判定</th></tr></thead>
    <tbody>
      <tr data-positive="1" data-score="90"><th scope="row">A</th><td>陽性</td><td>0.9</td><td data-result>陽性（TP）</td></tr>
      <tr data-positive="0" data-score="70"><th scope="row">B</th><td>陰性</td><td>0.7</td><td data-result>陰性（TN）</td></tr>
      <tr data-positive="1" data-score="60"><th scope="row">C</th><td>陽性</td><td>0.6</td><td data-result>陰性（FN）</td></tr>
      <tr data-positive="0" data-score="20"><th scope="row">D</th><td>陰性</td><td>0.2</td><td data-result>陰性（TN）</td></tr>
    </tbody>
  </table>
  <p id="gk-roc-counts">TP：1、FN：1、FP：0、TN：2</p>
  <p id="gk-roc-feedback">Aだけが陽性判定です。陽性のCを見逃しています。</p>
  <button type="button" id="gk-roc-reset" disabled>最初の設定に戻す</button>
</div>
<style>
#gk-roc-demo{border:1px solid #94a3b8;border-radius:9px;padding:.65rem;margin:1rem 0 1.5rem;min-width:0}
#gk-roc-demo label{display:block;font-weight:700}
#gk-roc-threshold{display:block;width:100%;box-sizing:border-box;min-height:44px;accent-color:#527ba5}
#gk-roc-demo input:focus-visible,#gk-roc-demo button:focus-visible{outline:2px solid #1764a0;outline-offset:2px}
#gk-roc-demo .gk-roc-results{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.4rem;margin:.4rem 0}
#gk-roc-demo .gk-roc-results>div{border:1px solid #94a3b8;border-radius:6px;padding:.4rem;overflow-wrap:anywhere}
#gk-roc-demo .gk-roc-results output{display:block;font-size:1.5em;font-weight:700}
#gk-roc-demo .gk-roc-results span{display:block}
#gk-roc-demo .gk-roc-figure{margin:.7rem 0;padding:.25rem;border:1px solid #cbd5e1;border-radius:8px;background:#fff;color:#263746}
#gk-roc-demo svg{display:block;width:100%;height:auto;max-width:440px;margin:auto}
#gk-roc-demo figcaption{font-size:.85em;line-height:1.6;padding:.25rem}
#gk-roc-demo .gk-roc-table{display:table;width:100%;max-width:100%;table-layout:fixed;border-collapse:collapse;font-size:.9em}
#gk-roc-demo .gk-roc-table th,#gk-roc-demo .gk-roc-table td{white-space:normal;overflow-wrap:anywhere;padding:.35rem .1rem;text-align:center;box-sizing:border-box}
#gk-roc-demo .gk-roc-table th:first-child{width:19%}
#gk-roc-demo .gk-roc-table th:last-child{width:30%}
#gk-roc-demo [data-result].is-error{background:#fbe5e2;color:#78332e}
#gk-roc-demo [data-result].is-positive{background:#e2f2e9;color:#263746}
#gk-roc-reset{width:100%;min-height:44px;font:inherit}
</style>
<script>
(function(){
  const root=document.getElementById("gk-roc-demo");
  if(!root)return;
  const get=id=>root.querySelector("#gk-roc-"+id);
  const slider=get("threshold"), reset=get("reset");
  const rows=Array.from(root.querySelectorAll("tbody tr"));
  function render(){
    const threshold=Number(slider.value);
    const counts={TP:0,FN:0,FP:0,TN:0};
    const positives=[];
    rows.forEach(row=>{
      const actual=row.dataset.positive==="1";
      const predicted=Number(row.dataset.score)>=threshold;
      const key=actual?(predicted?"TP":"FN"):(predicted?"FP":"TN");
      counts[key]++;
      if(predicted)positives.push(row.cells[0].textContent);
      const cell=row.querySelector("[data-result]");
      cell.textContent=(predicted?"陽性":"陰性")+"（"+key+"）";
      cell.classList.toggle("is-error",key==="FP"||key==="FN");
      cell.classList.toggle("is-positive",key==="TP");
    });
    const tpr=counts.TP/2,fpr=counts.FP/2;
    get("value").textContent=(threshold/100).toFixed(2);
    get("tpr").textContent=tpr*100+"%";
    get("fpr").textContent=fpr*100+"%";
    get("tpr-calc").textContent=counts.TP+" / 2";
    get("fpr-calc").textContent=counts.FP+" / 2";
    get("point").setAttribute("cx",48+210*fpr);
    get("point").setAttribute("cy",234-210*tpr);
    get("desc").textContent="AUCは0.75。現在のFPRは"+fpr+"、TPRは"+tpr+"。";
    get("counts").textContent="TP："+counts.TP+"、FN："+counts.FN+"、FP："+counts.FP+"、TN："+counts.TN;
    get("feedback").textContent=(positives.length?positives.join("・")+"が陽性判定です。":"陽性判定はありません。")+" 見逃し"+counts.FN+"件、誤検知"+counts.FP+"件。スコアをまたがない範囲では判定も点も変わりません。";
  }
  slider.disabled=false;reset.disabled=false;
  slider.addEventListener("input",render);
  reset.addEventListener("click",()=>{slider.value="80";render();});
  render();
})();
</script>

しきい値0.80ではAだけが陽性判定で、TPRは1/2、FPRは0/2です。0.70ではBも陽性判定になり、FPRが0.5になります。さらに0.60ではCを拾い、TPRが1になります。0.20では全件が陽性判定です。

この例のAUCは0.75です。青い面積は、横幅0.5・高さ0.5の部分と、横幅0.5・高さ1の部分の合計（0.25＋0.50）です。同じスコアと正解ラベルを使う限り、しきい値を動かしてもAUCは変わりません。ROC曲線の定義としきい値の扱いは[scikit-learn公式ドキュメント](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_curve.html)でも確認できます。

> 数値例は仕組みの理解用です。4件だけで実際のモデル性能を評価するのは適切ではありません。

## いつ使う？（得意・不得意）

### 得意なこと

- 複数モデルの識別性能を、しきい値を固定する前に比較する
- しきい値全体での傾向を見る
- TPRとFPRの関係を確認する

### 苦手・注意点

AUCが高くても、実運用で使う**特定のしきい値**において誤検知が十分少ないとは限りません。

また、陽性クラスが非常に少なく、陽性予測の質を重視したい場合は、ROC曲線だけでなく[Precision-Recall曲線](/gk/precision-recall-curve/)も確認します。

```text
ROC
→ TPR と FPR

PR曲線
→ Precision と Recall
```

クラス不均衡だから必ずROCが不適切、または必ずPRが優れる、と機械的に決めるのではなく、**何を評価したいか**を見ることが大切です。

## G検定ひっかけポイント

### ROC曲線の横軸をPrecisionとしない

誤りです。

```text
縦軸 → TPR（Recall）
横軸 → FPR
```

### AUCが高い＝特定しきい値で誤検知が少ない

誤りです。AUCはしきい値全体を要約した指標です。

### AUCはAccuracyと同じ

違います。

- Accuracy：1つの判定結果で、全体の正解割合を見る
- ROC-AUC：しきい値全体で、陽性と陰性の識別性能を見る

### 「しきい値に依存しない」の意味

AUCは複数のしきい値を通した曲線全体を要約するので、**1つのしきい値だけに固定された指標ではない**という意味です。

## まとめ（試験直前用）

- ROC曲線：**TPR と FPR** の関係
- 縦軸は TPR＝Recall、横軸は FPR
- AUC：ROC曲線全体を1つの値で要約
- AUCが高くても特定しきい値の誤検知率までは分からない
- 陽性クラス重視ではPR曲線との使い分けも確認する

{% include gk_article_footer.html %}
