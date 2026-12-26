---
layout: page
title: 学習率スケジューリングとは？Decay・Warmup・Cosineを整理【G検定】
description: "学習率スケジューリングを、学習中に学習率を変化させる方法として整理します。Step Decay・Exponential Decay・Cosine Annealing・Warmupの役割を押さえ、固定学習率が必ず誤り、初期学習率は必ず大きい、といった断定を避けてG検定の選択肢を切ります。"
permalink: /gk/learning-rate-scheduling/
tags: [gk, neural_network, optimization]
gk_section: ディープラーニングの概要/最適化手法
gk_order: 12
last_modified_at: 2026-12-27
---

## まず結論

**学習率スケジューリング（Learning Rate Scheduling）**は、学習の進行に応じて学習率を変化させる方法です。

G検定では、学習率を下げるタイミング・下げ方と、学習初期に上げる方法の違いを押さえましょう。

- **Step Decay（ステップ減衰）**：一定間隔で階段状に下げる。
- **Exponential Decay（指数減衰）**：毎回、一定の倍率を掛けて下げる。
- **Cosine Annealing（コサインアニーリング）**：コサイン曲線に沿って滑らかに下げる。
- **Warmup（ウォームアップ）**：小さく始めて目標学習率まで上げる。後続の減衰方法とは別の段階。

固定学習率が必ず誤りというわけではなく、学習初期の学習率も必ず大きいとは限りません。

## 直感的な説明

山を下りて谷底を探す場面を考えてみましょう。学習率は、勾配に従ってパラメータを更新するときの歩幅を調節する係数です。

- 大きすぎる → 谷底を飛び越え、振動・発散することがある。
- 小さすぎる → 更新量が小さく、学習が進みにくいことがある。

学習の途中で歩幅を変えられるようにするのが学習率スケジューリングです。勾配がパラメータの更新方向に関係し、学習率は更新の大きさに関係します（[勾配降下法](/gk/gradient-descent/)）。

## 定義・仕組み

以下では、学習率を $\eta(t)$、経過エポック数を $t$ とします。1エポックは訓練データ全体を一巡する単位です。

比較条件は $t=0$ から100まで。3種類の減衰では初期学習率を0.1とし、他の操作による学習率の変更は行わないと仮定します。Warmupは別の例で、0.01から開始します。実際の学習では更新ステップごとにスケジュールすることもあります。

### 学習率の変化をグラフで比較

縦軸は学習率、横軸は経過エポック数です。学習率の曲線を比較する図であり、損失や精度のグラフではありません。

<figure style="margin:16px 0 20px;">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 174" role="img" aria-labelledby="gk-lrs-title gk-lrs-desc" style="display:block;width:100%;max-width:480px;height:auto;margin:0 auto;">
    <title id="gk-lrs-title">4種類の学習率スケジュールの比較</title>
    <desc id="gk-lrs-desc">ステップ減衰は30、60、90で半減。指数減衰は毎エポック0.98倍。コサインは100で0に到達。ウォームアップは0.01から20で0.1に上昇し終了。</desc>
    <rect width="320" height="174" rx="4" fill="#fff"/>
    <g stroke="#d4dbe2" stroke-width="1">
      <path d="M40 22H280 M40 82H280 M88 22V142 M160 22V142 M280 22V142"/>
    </g>
    <path d="M40 22V142H280" fill="none" stroke="#374151" stroke-width="1.5"/>
    <g fill="#263344" font-size="14" text-anchor="end">
      <text x="35" y="27">0.10</text>
      <text x="35" y="87">0.05</text>
      <text x="35" y="146">0</text>
    </g>
    <g fill="#263344" font-size="14" text-anchor="middle">
      <text x="40" y="161">0</text>
      <text x="88" y="161">20</text>
      <text x="160" y="161">50</text>
      <text x="280" y="161">100</text>
    </g>
    <g fill="none" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round">
      <path stroke="#1d4ed8" d="M40 22H112V82H184V112H256V127H280"/>
      <polyline stroke="#047857" stroke-dasharray="7 4" points="40,22 64,43.95 88,61.89 112,76.54 136,88.52 160,98.30 184,106.29 208,112.83 232,118.16 256,122.52 280,126.09"/>
      <polyline stroke="#b45309" stroke-dasharray="1 5" points="40,22 64,24.94 88,33.46 112,46.73 136,63.46 160,82 184,100.54 208,117.27 232,130.54 256,139.06 280,142"/>
      <path stroke="#9333a0" stroke-dasharray="9 3 2 3" d="M40 130L88 22"/>
    </g>
    <circle cx="88" cy="22" r="3.5" fill="#9333a0"/>
  </svg>
  <figcaption>青・実線：Step Decay ／ 緑・破線：Exponential Decay ／ 橙・点線：Cosine Annealing ／ 紫・一点鎖線：Warmup（20で終了）。指数・コサイン曲線は10エポックごとの値を結んだ近似表示。</figcaption>
</figure>

**見るポイント：** Stepは階段、Exponentialは毎回同じ割合の減少、Cosineは前半と終盤が緩やかで中盤の傾きが大きい形です。Warmupだけは開始時に上昇し、20以降の減衰はこの線には含めていません。

### Step Decay（ステップ減衰）

一定エポックごとに学習率に倍率 $\gamma$ を掛けます。減衰間隔を $s$ とすると、次の式で表せます（$\lfloor\cdot\rfloor$ は小数部分を切り捨てる床関数）。

$$
\eta(t)=\eta_0\gamma^{\lfloor t/s\rfloor}
$$

例：$\eta_0=0.1$、$s=30$、$\gamma=0.5$。

- 0〜29：0.1
- 30〜59：0.05
- 60〜89：0.025
- 90〜100：0.0125

30エポックごとに、それまでの学習率を半分にします。減衰の間隔内では一定です。

### Exponential Decay（指数減衰）

毎エポック、直前の学習率に一定の倍率 $\gamma$（0より大きく1より小さい値）を掛けます。

$$
\eta(t)=\eta_0\gamma^t
$$

例：$\eta_0=0.1$、$\gamma=0.98$。

- 1：0.098
- 2：0.09604
- 30：約0.05455
- 100：約0.01326

毎回2%ずつ減るのであって、毎回0.02を引くわけではありません。一定の割合で減るため、学習率が小さくなるほど減少する絶対量も小さくなります。

### Cosine Annealing（コサインアニーリング）

最大値 $\eta_0$ から最小値 $\eta_{\min}$ に向けて、コサイン曲線の半周期で学習率を減衰させます。再スタートなしの区間 $0\leq t\leq T_{\max}$ を考えます。

$$
A=\frac{\eta_0-\eta_{\min}}{2}
$$

$$
\eta(t)=\eta_{\min}+A\left(1+\cos\frac{\pi t}{T_{\max}}\right)
$$

例：$\eta_0=0.1$、$\eta_{\min}=0$、$T_{\max}=100$。この条件では短い式にできます。

$$
\eta(t)=0.05\left(1+\cos\frac{\pi t}{100}\right)
$$

- 0：0.1
- 30：約0.07939
- 50：0.05
- 100：0

最初と最後は変化が緩やかで、50付近で変化が最も大きくなります。最小値の0は今回の例の設定であり、一般に必ず0にする必要はありません。

原論文のSGDRはコサイン減衰に加えて学習率を再び上げるWarm Restart（学習率の再始動）を提案しています。今回の図には再始動を含みません。

### Warmup（ウォームアップ）

学習初期の不安定さを抑えるため、小さい学習率から始めて目標値まで徐々に上げる方法です。ここでは0〜20エポックの線形Warmupを考えます。

$$
\eta(t)=0.01+\frac{0.1-0.01}{20}t
$$

- 0：0.01
- 10：0.055
- 20：0.1

1エポックごとの増加量は0.0045です。20エポックでWarmupが終わった後、学習率を一定に保つか、StepやCosineなど別の減衰方法へ切り替えるかは学習設計によります。Warmupの式を20より後へそのまま延長しません。

Transformerの原論文では、最初の4,000更新ステップで学習率を線形に増加させ、その後は更新ステップ数の平方根の逆数に比例して減少させています。今回の20エポックの例とは条件が異なります。

### 同じエポックで3種類の減衰を比較

小数第5位までの近似値です（Stepの値はこの桁数で正確）。Exp.はExponential Decayを表します。

| 経過 | Step | Exp. | Cosine |
| --- | --- | --- | --- |
| 30 | 0.05000 | 0.05455 | 0.07939 |
| 60 | 0.02500 | 0.02976 | 0.03455 |
| 100 | 0.01250 | 0.01326 | 0.00000 |

各方式の大小関係はパラメータ設定によって変わり、学習率の値だけで性能の優劣は判断できません。

## いつ使う？（得意・不得意）

- Step Decay：減衰する時期をあらかじめ明確に決めたい場合。間隔と倍率の調整が必要です。
- Exponential Decay：学習の進行に合わせ、一定の割合で細かく減らしたい場合。倍率が小さすぎると学習率が早く小さくなります。
- Cosine Annealing：終了まで滑らかに減らしたい場合。減衰期間と最小値を決める必要があります。
- Warmup：学習開始時の大きな更新を避けたい場合。長さや目標学習率の設計と、後続スケジュールの選択が必要です。

固定学習率でも適切に学習できる問題はあります。スケジューラの使用は収束や性能の改善を保証するものではありません。

## G検定ひっかけポイント

- ❌「一定のエポックごとに突然下げるのがCosine」 → ⭕ Step Decay。
- ❌「一定量を毎回引くのがExponential」 → ⭕ 一定倍率を掛ける。
- ❌「Cosineは終盤だけ急激に下がる」 → ⭕ 今回の半周期では中盤の傾きが最大。
- ❌「Warmupは最初から大きな学習率で始める」 → ⭕ 小さく始めて上げる。
- ❌「初期にWarmupを使えば後続の減衰は不要」「固定学習率は必ず不適切」 → ⭕ 学習設計に依存する。

## まとめ（試験直前用）

- Scheduling：学習の進行に応じて学習率を変更する。
- Step：一定間隔で段階的に減少。
- Exponential：毎回一定の倍率で減少。
- Cosine：コサイン曲線で滑らかに減少。
- Warmup：初期に小さく始めて上げる。後続の減衰とは区別する。

## 参考資料（公式ドキュメント・原論文）

- [PyTorch 2.16：StepLR](https://docs.pytorch.org/docs/2.16/generated/torch.optim.lr_scheduler.StepLR.html) — 一定エポック間隔で倍率を掛ける例。
- [PyTorch 2.16：ExponentialLR](https://docs.pytorch.org/docs/2.16/generated/torch.optim.lr_scheduler.ExponentialLR.html) — 毎エポック一定倍率を掛ける仕組み。
- [PyTorch 2.16：CosineAnnealingLR](https://docs.pytorch.org/docs/2.16/generated/torch.optim.lr_scheduler.CosineAnnealingLR.html) — コサイン減衰の式と再始動なしの実装。
- [PyTorch 2.16：LinearLR](https://docs.pytorch.org/docs/2.16/generated/torch.optim.lr_scheduler.LinearLR.html) — 目標学習率0.1に対して開始倍率0.1、終了倍率1.0、期間20とする線形Warmupの根拠。
- [SGDR: Stochastic Gradient Descent with Warm Restarts（ICLR 2017）](https://arxiv.org/abs/1608.03983) — 第3節・式(5)でコサイン減衰を示し、再始動で学習率を上げる方法を提案。
- [Attention Is All You Need（2017）](https://arxiv.org/abs/1706.03762) — 第5.3節・式(3)でWarmupとその後の減衰を示す。

{% include gk_article_footer.html %}
