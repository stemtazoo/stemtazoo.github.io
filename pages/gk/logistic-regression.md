---
layout: page
title: ロジスティック回帰とは？分類・シグモイド・logitを整理【G検定】
description: "ロジスティック回帰を、説明変数の線形結合から二値クラスの確率をモデル化する教師あり分類手法として整理します。sigmoid、logit、線形な決定境界、しきい値を押さえ、名前に回帰とあっても分類に使う点をG検定向けに確認します。"
permalink: /gk/logistic-regression/
tags: [gk, machine_learning, supervised_learning]
gk_section: 機械学習の概要/代表的な手法/教師あり学習/分類・回帰
gk_order: 3
last_modified_at: 2026-12-30
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/logistic-regression.png
  width: 1200
  height: 630
  alt: "線形予測値zをシグモイド関数で確率pに変換し、しきい値0.5でクラス0とクラス1に分けるロジスティック回帰の二値分類を示す図。"
---

## まず結論

**ロジスティック回帰（Logistic Regression）は、説明変数から事象が起こる確率を推定する教師あり学習の手法**です。名前に「回帰」とありますが、代表的な用途は二値分類です。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/logistic-regression.png" alt="線形予測値zをシグモイド関数で確率pに変換し、しきい値0.5でクラス0とクラス1に分けるロジスティック回帰の二値分類を示す図。" width="1200" height="630" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

G検定では次の3つを区別します。

- 入力の重み付き和をシグモイド関数で確率に変換する。
- 確率を対数オッズに変換すると、説明変数に対して線形になる。
- 予測確率からクラスを決めるにはしきい値を使う。0.5は固定ルールではない。

## 直感的な説明

工場の検査で、センサーから得た温度や振動などの特徴量を使い、製品が不良かどうかを判定する場面を考えます。

1. 温度や振動などに、学習した重みを掛けて足し合わせる。
2. シグモイド関数で「不良品である確率」に変換する。
3. 設定したしきい値と確率を比較して判定する。

例えば、不良品である予測確率が約82%なら、しきい値50%では不良品、90%では正常品と判定されます。同じ予測確率でも、分類結果は変わります。これは説明用の仮想例です。

[線形回帰](/gk/linear-regression/)は売上や温度などの連続値を予測するのに対して、ロジスティック回帰は確率を介して分類します。通常の線形回帰の予測値は0未満や1より大きくなることもあるため、そのまま確率としては扱えません。

## 定義・仕組み

### ① 線形予測値を計算する

特徴量を $x_1,x_2,\ldots,x_d$、学習する重みを $w_1,w_2,\ldots,w_d$、切片（バイアス）を $b$ とします。

$$
z=b+\sum_{j=1}^{d}w_jx_j
$$

線形予測値 $z$ は実数を取り、まだ確率ではありません。特徴量が2個なら $z=b+w_1x_1+w_2x_2$ となります。

### ② シグモイド関数で確率を求める

二値分類では、正解ラベルを正常品 $y=0$、不良品 $y=1$ とします。特徴量をまとめて $\boldsymbol{x}$ と書くと、不良品である予測確率は次の式で求められます。

$$
p=P(y=1\mid\boldsymbol{x})
$$

$$
p=\sigma(z)=\frac{1}{1+e^{-z}}
$$

$e$ は自然対数の底です。有限の $z$ に対して $0<p<1$ となり、グラフはS字形になります。

- $z=0$ のとき、$p=0.5$。
- $z$ が正に大きくなると、確率は1に近づく。
- $z$ が負に大きくなると、確率は0に近づく。

例えば、仮に重み $w_1=1$、特徴量 $x_1=3$、切片 $b=-1.5$ とすると、次のようになります。

$$
z=-1.5+1\times3=1.5
$$

$$
p=\frac{1}{1+e^{-1.5}}\approx0.818
$$

不良品である確率の推定値は約81.8%です。正常品である確率の推定値は残りの約18.2%です。

### 触って覚える：予測確率と判定しきい値

この教材では、2つの値を別々に操作します。

- **線形予測値 z**：モデルが計算した値。シグモイド関数を通すと、不良品の予測確率 p になります。
- **判定しきい値**：不良品と判定するための基準。予測確率がしきい値以上なら不良品（1）、未満なら正常品（0）とします。例えば0.50は50%です。

青い点は予測確率、茶色の破線は判定基準です。予測確率はモデルの推定値であり、製品が実際に不良かどうかを直接示すものではありません。

**試してみよう：** まず線形予測値を1.5のまま、判定しきい値を0.50から0.90へ動かします。予測確率と分類結果のどちらが変わるでしょうか。次に「最初の設定に戻す」を押し、線形予測値を-1.5に変えてみましょう。

<div id="gk-logistic-demo">
  <label for="gk-logistic-z">線形予測値 z：<output id="gk-logistic-z-value" for="gk-logistic-z">1.5</output></label>
  <input id="gk-logistic-z" type="range" min="-6" max="6" step="0.1" value="1.5" disabled>
  <label for="gk-logistic-threshold">判定しきい値：<output id="gk-logistic-threshold-value" for="gk-logistic-threshold">0.50</output></label>
  <input id="gk-logistic-threshold" type="range" min="0.05" max="0.95" step="0.05" value="0.50" disabled>
  <div class="gk-logistic-results" role="status" aria-live="polite" aria-atomic="true">
    <div><strong>不良品の予測確率</strong><output id="gk-logistic-prob">81.76%</output></div>
    <div><strong>分類結果</strong><output id="gk-logistic-label">不良品（1）</output></div>
    <p id="gk-logistic-feedback">予測確率がしきい値以上なので不良品と判定します。</p>
  </div>
  <figure class="gk-logistic-figure">
    <svg viewBox="0 0 320 218" width="320" height="218" role="img" aria-labelledby="gk-logistic-title gk-logistic-desc">
      <title id="gk-logistic-title">シグモイド曲線と判定しきい値</title>
      <desc id="gk-logistic-desc">線形予測値1.5、予測確率81.76%、しきい値50%、不良品判定。</desc>
      <path d="M36 36 H300 M36 110 H300 M36 184 H300 M168 36 V184" stroke="#cbd5e1" fill="none"/>
      <path d="M36 36 V184 H300" stroke="#475569" stroke-width="1.5" fill="none"/>
      <path d="M36.00 183.63 L38.20 183.60 L40.40 183.55 L42.60 183.51 L44.80 183.45 L47.00 183.40 L49.20 183.33 L51.40 183.26 L53.60 183.19 L55.80 183.10 L58.00 183.01 L60.20 182.91 L62.40 182.79 L64.60 182.67 L66.80 182.53 L69.00 182.37 L71.20 182.20 L73.40 182.02 L75.60 181.81 L77.80 181.59 L80.00 181.34 L82.20 181.06 L84.40 180.76 L86.60 180.43 L88.80 180.06 L91.00 179.66 L93.20 179.22 L95.40 178.74 L97.60 178.20 L99.80 177.62 L102.00 176.98 L104.20 176.28 L106.40 175.52 L108.60 174.68 L110.80 173.77 L113.00 172.77 L115.20 171.69 L117.40 170.51 L119.60 169.24 L121.80 167.85 L124.00 166.36 L126.20 164.74 L128.40 163.01 L130.60 161.14 L132.80 159.14 L135.00 157.00 L137.20 154.72 L139.40 152.30 L141.60 149.74 L143.80 147.04 L146.00 144.20 L148.20 141.22 L150.40 138.12 L152.60 134.89 L154.80 131.56 L157.00 128.12 L159.20 124.61 L161.40 121.02 L163.60 117.38 L165.80 113.70 L168.00 110.00 L170.20 106.30 L172.40 102.62 L174.60 98.98 L176.80 95.39 L179.00 91.88 L181.20 88.44 L183.40 85.11 L185.60 81.88 L187.80 78.78 L190.00 75.80 L192.20 72.96 L194.40 70.26 L196.60 67.70 L198.80 65.28 L201.00 63.00 L203.20 60.86 L205.40 58.86 L207.60 56.99 L209.80 55.26 L212.00 53.64 L214.20 52.15 L216.40 50.76 L218.60 49.49 L220.80 48.31 L223.00 47.23 L225.20 46.23 L227.40 45.32 L229.60 44.48 L231.80 43.72 L234.00 43.02 L236.20 42.38 L238.40 41.80 L240.60 41.26 L242.80 40.78 L245.00 40.34 L247.20 39.94 L249.40 39.57 L251.60 39.24 L253.80 38.94 L256.00 38.66 L258.20 38.41 L260.40 38.19 L262.60 37.98 L264.80 37.80 L267.00 37.63 L269.20 37.47 L271.40 37.33 L273.60 37.21 L275.80 37.09 L278.00 36.99 L280.20 36.90 L282.40 36.81 L284.60 36.74 L286.80 36.67 L289.00 36.60 L291.20 36.55 L293.40 36.49 L295.60 36.45 L297.80 36.40 L300.00 36.37" stroke="#2563eb" stroke-width="2.8" fill="none" stroke-linejoin="round"/>
      <line id="gk-logistic-threshold-line" x1="36" x2="300" y1="110" y2="110" stroke="#b45309" stroke-width="2" stroke-dasharray="5 4"/>
      <line id="gk-logistic-guide" x1="201" x2="201" y1="62.999" y2="184" stroke="#2563eb" stroke-dasharray="3 3"/>
      <circle id="gk-logistic-point" cx="201" cy="62.999" r="5.5" fill="#2563eb" stroke="#fff" stroke-width="1.5"/>
      <g font-size="12" fill="#263746">
        <text x="36" y="20">予測確率 p</text>
        <g text-anchor="end"><text x="29" y="40">1</text><text x="29" y="114">0.5</text><text x="29" y="188">0</text></g>
        <g text-anchor="middle"><text x="36" y="202">−6</text><text x="102" y="202">−3</text><text x="168" y="202">0</text><text x="234" y="202">3</text><text x="300" y="202">6</text><text x="168" y="216">線形予測値 z</text></g>
      </g>
    </svg>
    <figcaption>青い実線：シグモイド曲線。青い点：現在の予測確率。茶色の破線：判定しきい値。</figcaption>
  </figure>
  <button type="button" id="gk-logistic-reset" disabled>最初の設定に戻す</button>
  <noscript><p>操作にはJavaScriptが必要ですが、初期状態のグラフと本文でも仕組みを確認できます。</p></noscript>
</div>
<style>
#gk-logistic-demo{box-sizing:border-box;min-width:0;border:1px solid #94a3b8;border-radius:9px;padding:.65rem;margin:1rem 0 1.5rem}
#gk-logistic-demo label{display:block;font-weight:700}
#gk-logistic-demo input[type=range]{display:block;box-sizing:border-box;width:100%;min-height:44px;margin:0 0 .3rem;accent-color:#2563eb}
#gk-logistic-demo input:focus-visible,#gk-logistic-demo button:focus-visible{outline:2px solid #2563eb;outline-offset:2px}
#gk-logistic-demo .gk-logistic-results{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.4rem;margin:.4rem 0}
#gk-logistic-demo .gk-logistic-results>div{min-width:0;border:1px solid #94a3b8;border-radius:6px;padding:.5rem;overflow-wrap:anywhere}
#gk-logistic-demo .gk-logistic-results output{display:block;font-size:1.25em;font-weight:700}
#gk-logistic-demo .gk-logistic-results p{grid-column:1/-1;margin:.2rem 0}
#gk-logistic-demo .gk-logistic-figure{margin:.7rem 0;padding:.25rem;border:1px solid #cbd5e1;border-radius:8px;background:#fff;color:#263746}
#gk-logistic-demo svg{display:block;width:100%;height:auto;max-width:440px;margin:auto}
#gk-logistic-demo figcaption{font-size:.9em;line-height:1.6;padding:.25rem}
#gk-logistic-reset{box-sizing:border-box;width:100%;min-height:44px;font:inherit}
</style>
<script>
(function(){
  const root=document.getElementById("gk-logistic-demo");
  if(!root)return;
  const get=name=>root.querySelector("#gk-logistic-"+name);
  const zSlider=get("z"), tSlider=get("threshold"), reset=get("reset");
  function render(){
    const z=Number(zSlider.value), threshold=Number(tSlider.value);
    const p=1/(1+Math.exp(-z)), positive=p>=threshold;
    const x=36+(z+6)*22, y=184-148*p, ty=184-148*threshold;
    const pct=(p*100).toFixed(2)+"%";
    const label=positive?"不良品（1）":"正常品（0）";
    get("z-value").textContent=z.toFixed(1);
    get("threshold-value").textContent=threshold.toFixed(2);
    get("prob").textContent=pct;
    get("label").textContent=label;
    get("feedback").textContent=positive?"予測確率がしきい値以上なので不良品と判定します。":"予測確率がしきい値未満なので正常品と判定します。";
    const line=get("threshold-line");
    line.setAttribute("y1",ty);line.setAttribute("y2",ty);
    const guide=get("guide");
    guide.setAttribute("x1",x);guide.setAttribute("x2",x);guide.setAttribute("y1",y);
    get("point").setAttribute("cx",x);get("point").setAttribute("cy",y);
    get("desc").textContent="線形予測値"+z.toFixed(1)+"、予測確率"+pct+"、しきい値"+(threshold*100).toFixed(0)+"%、"+label+"判定。";
  }
  zSlider.addEventListener("input",render);
  tSlider.addEventListener("input",render);
  reset.addEventListener("click",()=>{zSlider.value="1.5";tSlider.value="0.50";render();});
  render();
  zSlider.disabled=false;tSlider.disabled=false;reset.disabled=false;
})();
</script>

**操作結果の読み取り**

- z = 1.5 のまましきい値を0.50から0.90へ上げると、不良品の予測確率は81.76%のままですが、判定は不良品から正常品に変わります。茶色の破線だけが動き、青い点は移動しません。
- 初期設定に戻して z = -1.5 にすると、予測確率は約18.24%になります。青い点がS字曲線上を動き、しきい値50%を下回るので正常品と判定します。
- z = 0、しきい値0.50では予測確率50%となり、この教材の「以上」という判定ルールでは不良品（1）です。

ロジスティック回帰では、確率を求める処理と、その確率から分類先を決める処理を区別して考えることが大切です。

### ③ オッズとロジットの関係

オッズ（odds）は、事象が起こる確率を起こらない確率で割った比です。

$$
\mathrm{odds}=\frac{p}{1-p}
$$

例えば不良品である確率が0.8なら、オッズは $0.8/0.2=4$ です。不良品である確率と正常品である確率の比が4対1という意味です。

ロジット（logit）はオッズの自然対数です。

$$
\mathrm{logit}(p)=\ln\left(\frac{p}{1-p}\right)
$$

ロジスティック回帰では、この対数オッズを線形予測値と等しくなるようにモデル化します。

$$
\ln\left(\frac{p}{1-p}\right)=z
$$

- **Sigmoid（逆ロジット）**：線形予測値から確率へ変換する。
- **Logit**：確率から対数オッズへ変換する。

係数 $w_j$ は、他の特徴量を固定して特徴量 $x_j$ を1増やしたときの対数オッズの変化量です。オッズは $e^{w_j}$ 倍になります。確率が常に同じ量だけ増えるわけではありません。

### ④ 学習方法：最尤推定と交差エントロピー

訓練データには、特徴量と実際の正常・不良のラベルが含まれます。ロジスティック回帰は、正解ラベルが観測される尤もらしさ（尤度）が大きくなるように重みと切片を求めます。この考え方を**最尤推定**といいます。

正則化なしの基本形では、対数尤度を最大化することは、二値交差エントロピー（Binary Cross Entropy、対数損失）の合計を最小化することと同じです。1件のデータに対する損失は次の式です。

$$
\ell=-y\ln p-(1-y)\ln(1-p)
$$

$y$ は正解ラベル（0または1）、$p$ はクラス1の予測確率です。

例えば実際に不良品（$y=1$）だった場合、予測確率が0.9なら損失は約0.105、0.1なら約2.303です。正解クラスに低い確率を割り当てるほど、損失は大きくなります。

通常の線形回帰で代表的な最小二乗法とは、学習の目的が異なります。実装では過学習を抑えるためにL1・L2正則化を加えることもあります。詳しくは[交差エントロピー誤差](/gk/cross-entropy/)を確認してください。

### ⑤ S字形の確率と線形な決定境界

シグモイド関数のグラフはS字形ですが、基本的なロジスティック回帰の決定境界は線形です。

しきい値を $t$（$0<t<1$）とすると、判定が切り替わる境界は次の条件になります。

$$
z=\ln\left(\frac{t}{1-t}\right)
$$

特に $t=0.5$ では $z=0$ となり、特徴量が2個の場合は次の直線が境界です。

$$
b+w_1x_1+w_2x_2=0
$$

係数が少なくとも1つは0でない場合、元の特徴量をそのまま使った基本形では直線（高次元なら超平面）です。しきい値を変更しても線形性は変わりません。多項式特徴量などを追加すると、元の入力空間では曲線の境界を表現できる場合があります。

## いつ使う？（得意・不得意）

### 得意なこと

- 正常・異常、合格・不合格、購入・非購入などの二値分類。
- 予測確率や係数を比較的解釈しやすいモデルが必要な場面。
- 比較の出発点となるベースラインモデル。
- しきい値を変更して、見逃しと誤検知のバランスを調整する場面。

例えば検査で不良の見逃しを減らしたい場合、しきい値を下げる方法が考えられます。ただし、正常品を不良品と誤判定する可能性も増えるため、検証データで評価します。

### 苦手・注意点

- 元の特徴量と対数オッズの関係が複雑で非線形な場合は、単純なモデルでは表現しにくい。
- 特徴量同士の相関が強い場合、係数の解釈が不安定になりやすい。
- クラス不均衡が大きい場合、Accuracy（正解率）だけでは評価しにくい。
- 予測確率は推定値であり、実際の発生割合と常に一致するとは限らない。

基本形は二値分類ですが、多項ロジスティック回帰などに拡張すると多クラス分類も扱えます。

## G検定ひっかけポイント

### 線形回帰との違い

<table class="study-comparison study-comparison--pair" role="table" aria-label="線形回帰とロジスティック回帰の比較">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="gk-logcompare-c0">比較項目</th><th role="columnheader" scope="col" id="gk-logcompare-c1">線形回帰</th><th role="columnheader" scope="col" id="gk-logcompare-c2">ロジスティック回帰</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="gk-logcompare-r0" headers="gk-logcompare-c0">予測対象</th><td role="cell" headers="gk-logcompare-r0 gk-logcompare-c1"><span class="study-comparison__label" aria-hidden="true">線形回帰</span>連続値</td><td role="cell" headers="gk-logcompare-r0 gk-logcompare-c2"><span class="study-comparison__label" aria-hidden="true">ロジスティック回帰</span>クラスの確率</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="gk-logcompare-r1" headers="gk-logcompare-c0">出力の形</th><td role="cell" headers="gk-logcompare-r1 gk-logcompare-c1"><span class="study-comparison__label" aria-hidden="true">線形回帰</span>線形予測値をそのまま出す</td><td role="cell" headers="gk-logcompare-r1 gk-logcompare-c2"><span class="study-comparison__label" aria-hidden="true">ロジスティック回帰</span>シグモイド関数で確率へ変換</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="gk-logcompare-r2" headers="gk-logcompare-c0">代表的な学習</th><td role="cell" headers="gk-logcompare-r2 gk-logcompare-c1"><span class="study-comparison__label" aria-hidden="true">線形回帰</span>最小二乗法</td><td role="cell" headers="gk-logcompare-r2 gk-logcompare-c2"><span class="study-comparison__label" aria-hidden="true">ロジスティック回帰</span>最尤推定（基本形）</td></tr>
  </tbody>
</table>

### よくある誤解

- ❌「ロジット関数は値を0〜1の確率へ変換する」→ **逆ロジット（シグモイド関数）**の役割です。
- ❌「シグモイド関数がS字なので決定境界も曲線」→ 基本形では決定境界は線形です。
- ❌「しきい値は必ず0.5」→ 誤りのコストや目的に応じて選べます。
- ❌「ロジスティック回帰は二項分布そのもの」→ 二項分布は確率分布、ロジスティック回帰は説明変数から確率をモデル化する手法です。詳しくは[二項分布とロジスティック回帰](/gk/binomial-vs-logistic/)を確認してください。

### 確認問題

二値分類のロジスティック回帰について、適切な説明はどれか。

- ア：線形予測値をそのまま確率として扱う。
- イ：確率を対数オッズに変換すると、説明変数の線形結合で表せる。
- ウ：しきい値は必ず0.5にする必要がある。
- エ：シグモイド関数がS字形なので、基本形の決定境界は必ず曲線になる。

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- ア：線形予測値は実数です。シグモイド関数で確率に変換します。
- イ：対数オッズ（logit）を説明変数の線形結合と切片で表すのが基本形です。
- ウ：目的や誤判定のコストに応じてしきい値を変更できます。
- エ：S字形なのは線形予測値に対する確率のグラフです。基本形の決定境界は線形です。

</details>

## まとめ（試験直前用）

- ロジスティック回帰＝**確率をモデル化する代表的な分類手法**。
- Sigmoidは線形予測値を確率へ、Logitは確率を対数オッズへ変換する。
- 基本形では最尤推定で学習し、二値交差エントロピーの最小化と対応する。
- S字形の確率曲線と線形な決定境界を混同しない。
- しきい値0.5は固定ルールではない。

## 参考資料

- [Logistic Regression｜scikit-learn](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression)
  - 二値分類の確率式、対数損失、正則化、多クラスへの拡張を確認できます。
- [Tuning the decision threshold for class prediction｜scikit-learn](https://scikit-learn.org/stable/modules/classification_threshold.html)
  - 確率の推定とクラス判定を区別し、しきい値を用途に応じて調整する理由を確認できます。

{% include gk_article_footer.html %}
