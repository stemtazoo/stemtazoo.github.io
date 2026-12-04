---
layout: page
title: 標準偏差の読み方とは？±1σ・±2σ・±3σと正規分布【DS検定】
description: "標準偏差と正規分布から確率を読む際は、平均からの距離だけでなく確率を求める範囲の指定が重要です。中央の±1σ・±2σ・±3σ、平均から片側まで、片側の外側を図で比較し、範囲の取り違えを防ぎます。"
permalink: /ds/variance-standard-deviation/
categories: [data-science]
tags: [ds, statistics]
ds_area: datascience
ds_section: statistics
prev: /ds/variance-and-standard-deviation/
next: /ds/welch-t-test/
last_modified_at: 2026-12-04
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/variance-standard-deviation.png"
  width: 1200
  height: 630
  alt: "正規分布の2σについて、中央±2σの約95.45%、平均から+2σの約47.725%、右側外側の約2.275%を比較した図"
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

標準偏差は、**データが平均からどのくらい散らばっているか**を表す指標です。

さらにデータがおおむね正規分布に従うときは、標準偏差を使って「平均のまわりにどのくらいの割合が入るか」を読むことができます。

| 範囲 | 中央の確率 | 平均〜片側まで | 片側の外側 |
|---|---:|---:|---:|
| ±1σ | 約68.27% | 約34.135% | 約15.865% |
| ±2σ | **約95.45%** | **約47.725%** | **約2.275%** |
| ±3σ | 約99.73% | 約49.865% | 約0.135% |

[グラフで中央・平均から片側・片側の外側を切り替える](#sigma-viz)と、表の各列がどの面積を表すか確認できます。

<figure class="ds-eyecatch">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/variance-standard-deviation-mobile.png" width="1122" height="1402">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/variance-standard-deviation.png" alt="正規分布で中央±2σは約95.45%、平均から+2σまでは約47.725%、+2σより右側の外側は約2.275%になることを示す3つの比較図" width="1200" height="630" style="display:block;width:100%;max-width:100%;height:auto;" decoding="async">
  </picture>
  <figcaption>同じ2σでも、見る面積によって確率が変わります（正規分布を仮定）。</figcaption>
</figure>

<style>
/* Keep the PC eyecatch layout unchanged; give the mobile diagram more room. */
@media (max-width: 640px) {
  .ds-eyecatch {
    margin: 16px 12px 12px;
  }
  .ds-eyecatch figcaption {
    margin-top: 8px;
    line-height: 1.6;
  }
}
</style>

**特に注意したいのは、確率を求める範囲の指定です。**

上の図では、平均からの距離を2σにそろえても、「中央の範囲」「平均から右側まで」「右側の外側」で面積が異なります。これは1σや3σでも同じ考え方です。

**最初に区間の両端と、片側・両側のどちらを求めるかを確認しましょう。**

分散と標準偏差そのものの定義や単位の違いは、[分散と標準偏差の違いとは？ばらつきをどう読むか](/ds/variance-and-standard-deviation/)で整理しています。

一次情報として、NISTの Engineering Statistics Handbook でも、正規分布では μ±1σ に68.27%、μ±2σ に95.45%、μ±3σ に99.73%が入ることが示されています。

- [NIST: What do we mean by “Normal” data?](https://www.itl.nist.gov/div898/handbook/pmc/section5/pmc51.htm)
- [NIST: Standard Normal Distribution Table](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3671.htm)

---

## 直感的な説明

正規分布を山の形として考えると、標準偏差 σ は「山の中心からどれだけ離れた位置か」を測る物差しです。

中央の平均を 0 とすると、

- ±1σ：中心のかなり広い部分
- ±2σ：ほとんどの部分
- ±3σ：ほぼ全体

が含まれます。

ただし「+2σ」という位置を示されても、問題が聞いているのが **中央なのか、平均から右半分なのか、そのさらに外側なのか**で答えは変わります。

### 触って覚える：どの面積を見ている？

まず距離を2σのまま、「見る範囲」を切り替えてください。山の形は同じでも、求める確率（色のついた面積）が変わります。距離は標準偏差そのものの値ではなく、平均から何σ離れているかを表します。

<div id="sigma-viz" class="sigma-viz">
  <div class="sigma-viz__controls" role="group" aria-label="シグマ範囲を選択">
    <span class="sigma-viz__label">距離</span>
    <button type="button" class="sigma-viz__btn" data-sigma="1" aria-pressed="false" disabled>1σ</button>
    <button type="button" class="sigma-viz__btn is-active" data-sigma="2" aria-pressed="true" disabled>2σ</button>
    <button type="button" class="sigma-viz__btn" data-sigma="3" aria-pressed="false" disabled>3σ</button>
  </div>

  <div class="sigma-viz__controls" role="group" aria-label="確率の範囲を選択">
    <span class="sigma-viz__label">見る範囲</span>
    <button type="button" class="sigma-viz__btn is-active" data-mode="center" aria-pressed="true" disabled>中央 ±kσ</button>
    <button type="button" class="sigma-viz__btn" data-mode="half" aria-pressed="false" disabled>平均 → +kσ</button>
    <button type="button" class="sigma-viz__btn" data-mode="tail" aria-pressed="false" disabled>+kσ より外側</button>
  </div>

  <div class="sigma-viz__result" aria-live="polite">
    <strong id="sigma-viz-title">±2σ に入る確率</strong>
    <span id="sigma-viz-value">約95.45%</span>
    <small id="sigma-viz-note">平均を中心に左右2σまでの範囲です。</small>
  </div>

  <svg id="sigma-viz-svg" viewBox="0 0 360 176" width="360" height="176" role="img" aria-labelledby="sigma-viz-svg-title sigma-viz-svg-desc">
    <title id="sigma-viz-svg-title">正規分布の確率範囲</title>
    <desc id="sigma-viz-svg-desc">中央±2σの面積は約95.45%。表示範囲は−4σから＋4σです。</desc>
    <line x1="20" y1="142" x2="340" y2="142" class="sigma-viz__axis"></line>
    <polygon id="sigma-viz-fill" class="sigma-viz__fill" points="100,142 100.0,127.8 100.8,127.2 101.6,126.6 102.4,126.0 103.2,125.4 104.0,124.7 104.8,124.1 105.6,123.4 106.4,122.7 107.2,122.0 108.0,121.2 108.8,120.5 109.6,119.7 110.4,118.9 111.2,118.1 112.0,117.2 112.8,116.4 113.6,115.5 114.4,114.6 115.2,113.7 116.0,112.8 116.8,111.9 117.6,110.9 118.4,109.9 119.2,108.9 120.0,107.9 120.8,106.9 121.6,105.8 122.4,104.8 123.2,103.7 124.0,102.6 124.8,101.5 125.6,100.4 126.4,99.2 127.2,98.1 128.0,96.9 128.8,95.7 129.6,94.5 130.4,93.3 131.2,92.1 132.0,90.9 132.8,89.7 133.6,88.4 134.4,87.2 135.2,85.9 136.0,84.7 136.8,83.4 137.6,82.1 138.4,80.9 139.2,79.6 140.0,78.3 140.8,77.0 141.6,75.8 142.4,74.5 143.2,73.2 144.0,72.0 144.8,70.7 145.6,69.5 146.4,68.2 147.2,67.0 148.0,65.8 148.8,64.5 149.6,63.3 150.4,62.1 151.2,61.0 152.0,59.8 152.8,58.7 153.6,57.5 154.4,56.4 155.2,55.4 156.0,54.3 156.8,53.3 157.6,52.2 158.4,51.2 159.2,50.3 160.0,49.3 160.8,48.4 161.6,47.5 162.4,46.7 163.2,45.9 164.0,45.1 164.8,44.3 165.6,43.6 166.4,42.9 167.2,42.2 168.0,41.6 168.8,41.0 169.6,40.5 170.4,40.0 171.2,39.5 172.0,39.1 172.8,38.7 173.6,38.3 174.4,38.0 175.2,37.8 176.0,37.5 176.8,37.3 177.6,37.2 178.4,37.1 179.2,37.0 180.0,37.0 180.8,37.0 181.6,37.1 182.4,37.2 183.2,37.3 184.0,37.5 184.8,37.8 185.6,38.0 186.4,38.3 187.2,38.7 188.0,39.1 188.8,39.5 189.6,40.0 190.4,40.5 191.2,41.0 192.0,41.6 192.8,42.2 193.6,42.9 194.4,43.6 195.2,44.3 196.0,45.1 196.8,45.9 197.6,46.7 198.4,47.5 199.2,48.4 200.0,49.3 200.8,50.3 201.6,51.2 202.4,52.2 203.2,53.3 204.0,54.3 204.8,55.4 205.6,56.4 206.4,57.5 207.2,58.7 208.0,59.8 208.8,61.0 209.6,62.1 210.4,63.3 211.2,64.5 212.0,65.8 212.8,67.0 213.6,68.2 214.4,69.5 215.2,70.7 216.0,72.0 216.8,73.2 217.6,74.5 218.4,75.8 219.2,77.0 220.0,78.3 220.8,79.6 221.6,80.9 222.4,82.1 223.2,83.4 224.0,84.7 224.8,85.9 225.6,87.2 226.4,88.4 227.2,89.7 228.0,90.9 228.8,92.1 229.6,93.3 230.4,94.5 231.2,95.7 232.0,96.9 232.8,98.1 233.6,99.2 234.4,100.4 235.2,101.5 236.0,102.6 236.8,103.7 237.6,104.8 238.4,105.8 239.2,106.9 240.0,107.9 240.8,108.9 241.6,109.9 242.4,110.9 243.2,111.9 244.0,112.8 244.8,113.7 245.6,114.6 246.4,115.5 247.2,116.4 248.0,117.2 248.8,118.1 249.6,118.9 250.4,119.7 251.2,120.5 252.0,121.2 252.8,122.0 253.6,122.7 254.4,123.4 255.2,124.1 256.0,124.7 256.8,125.4 257.6,126.0 258.4,126.6 259.2,127.2 260.0,127.8 260,142"></polygon>
    <polyline id="sigma-viz-curve" class="sigma-viz__curve" points="20.0,142.0 20.8,142.0 21.6,142.0 22.4,142.0 23.2,142.0 24.0,141.9 24.8,141.9 25.6,141.9 26.4,141.9 27.2,141.9 28.0,141.9 28.8,141.9 29.6,141.9 30.4,141.9 31.2,141.9 32.0,141.9 32.8,141.9 33.6,141.9 34.4,141.9 35.2,141.9 36.0,141.8 36.8,141.8 37.6,141.8 38.4,141.8 39.2,141.8 40.0,141.8 40.8,141.8 41.6,141.7 42.4,141.7 43.2,141.7 44.0,141.7 44.8,141.7 45.6,141.6 46.4,141.6 47.2,141.6 48.0,141.5 48.8,141.5 49.6,141.5 50.4,141.4 51.2,141.4 52.0,141.4 52.8,141.3 53.6,141.3 54.4,141.2 55.2,141.2 56.0,141.1 56.8,141.1 57.6,141.0 58.4,141.0 59.2,140.9 60.0,140.8 60.8,140.8 61.6,140.7 62.4,140.6 63.2,140.5 64.0,140.4 64.8,140.3 65.6,140.2 66.4,140.1 67.2,140.0 68.0,139.9 68.8,139.8 69.6,139.7 70.4,139.5 71.2,139.4 72.0,139.3 72.8,139.1 73.6,138.9 74.4,138.8 75.2,138.6 76.0,138.4 76.8,138.2 77.6,138.0 78.4,137.8 79.2,137.6 80.0,137.4 80.8,137.2 81.6,136.9 82.4,136.6 83.2,136.4 84.0,136.1 84.8,135.8 85.6,135.5 86.4,135.2 87.2,134.9 88.0,134.5 88.8,134.2 89.6,133.8 90.4,133.5 91.2,133.1 92.0,132.7 92.8,132.2 93.6,131.8 94.4,131.4 95.2,130.9 96.0,130.4 96.8,129.9 97.6,129.4 98.4,128.9 99.2,128.3 100.0,127.8 100.8,127.2 101.6,126.6 102.4,126.0 103.2,125.4 104.0,124.7 104.8,124.1 105.6,123.4 106.4,122.7 107.2,122.0 108.0,121.2 108.8,120.5 109.6,119.7 110.4,118.9 111.2,118.1 112.0,117.2 112.8,116.4 113.6,115.5 114.4,114.6 115.2,113.7 116.0,112.8 116.8,111.9 117.6,110.9 118.4,109.9 119.2,108.9 120.0,107.9 120.8,106.9 121.6,105.8 122.4,104.8 123.2,103.7 124.0,102.6 124.8,101.5 125.6,100.4 126.4,99.2 127.2,98.1 128.0,96.9 128.8,95.7 129.6,94.5 130.4,93.3 131.2,92.1 132.0,90.9 132.8,89.7 133.6,88.4 134.4,87.2 135.2,85.9 136.0,84.7 136.8,83.4 137.6,82.1 138.4,80.9 139.2,79.6 140.0,78.3 140.8,77.0 141.6,75.8 142.4,74.5 143.2,73.2 144.0,72.0 144.8,70.7 145.6,69.5 146.4,68.2 147.2,67.0 148.0,65.8 148.8,64.5 149.6,63.3 150.4,62.1 151.2,61.0 152.0,59.8 152.8,58.7 153.6,57.5 154.4,56.4 155.2,55.4 156.0,54.3 156.8,53.3 157.6,52.2 158.4,51.2 159.2,50.3 160.0,49.3 160.8,48.4 161.6,47.5 162.4,46.7 163.2,45.9 164.0,45.1 164.8,44.3 165.6,43.6 166.4,42.9 167.2,42.2 168.0,41.6 168.8,41.0 169.6,40.5 170.4,40.0 171.2,39.5 172.0,39.1 172.8,38.7 173.6,38.3 174.4,38.0 175.2,37.8 176.0,37.5 176.8,37.3 177.6,37.2 178.4,37.1 179.2,37.0 180.0,37.0 180.8,37.0 181.6,37.1 182.4,37.2 183.2,37.3 184.0,37.5 184.8,37.8 185.6,38.0 186.4,38.3 187.2,38.7 188.0,39.1 188.8,39.5 189.6,40.0 190.4,40.5 191.2,41.0 192.0,41.6 192.8,42.2 193.6,42.9 194.4,43.6 195.2,44.3 196.0,45.1 196.8,45.9 197.6,46.7 198.4,47.5 199.2,48.4 200.0,49.3 200.8,50.3 201.6,51.2 202.4,52.2 203.2,53.3 204.0,54.3 204.8,55.4 205.6,56.4 206.4,57.5 207.2,58.7 208.0,59.8 208.8,61.0 209.6,62.1 210.4,63.3 211.2,64.5 212.0,65.8 212.8,67.0 213.6,68.2 214.4,69.5 215.2,70.7 216.0,72.0 216.8,73.2 217.6,74.5 218.4,75.8 219.2,77.0 220.0,78.3 220.8,79.6 221.6,80.9 222.4,82.1 223.2,83.4 224.0,84.7 224.8,85.9 225.6,87.2 226.4,88.4 227.2,89.7 228.0,90.9 228.8,92.1 229.6,93.3 230.4,94.5 231.2,95.7 232.0,96.9 232.8,98.1 233.6,99.2 234.4,100.4 235.2,101.5 236.0,102.6 236.8,103.7 237.6,104.8 238.4,105.8 239.2,106.9 240.0,107.9 240.8,108.9 241.6,109.9 242.4,110.9 243.2,111.9 244.0,112.8 244.8,113.7 245.6,114.6 246.4,115.5 247.2,116.4 248.0,117.2 248.8,118.1 249.6,118.9 250.4,119.7 251.2,120.5 252.0,121.2 252.8,122.0 253.6,122.7 254.4,123.4 255.2,124.1 256.0,124.7 256.8,125.4 257.6,126.0 258.4,126.6 259.2,127.2 260.0,127.8 260.8,128.3 261.6,128.9 262.4,129.4 263.2,129.9 264.0,130.4 264.8,130.9 265.6,131.4 266.4,131.8 267.2,132.2 268.0,132.7 268.8,133.1 269.6,133.5 270.4,133.8 271.2,134.2 272.0,134.5 272.8,134.9 273.6,135.2 274.4,135.5 275.2,135.8 276.0,136.1 276.8,136.4 277.6,136.6 278.4,136.9 279.2,137.2 280.0,137.4 280.8,137.6 281.6,137.8 282.4,138.0 283.2,138.2 284.0,138.4 284.8,138.6 285.6,138.8 286.4,138.9 287.2,139.1 288.0,139.3 288.8,139.4 289.6,139.5 290.4,139.7 291.2,139.8 292.0,139.9 292.8,140.0 293.6,140.1 294.4,140.2 295.2,140.3 296.0,140.4 296.8,140.5 297.6,140.6 298.4,140.7 299.2,140.8 300.0,140.8 300.8,140.9 301.6,141.0 302.4,141.0 303.2,141.1 304.0,141.1 304.8,141.2 305.6,141.2 306.4,141.3 307.2,141.3 308.0,141.4 308.8,141.4 309.6,141.4 310.4,141.5 311.2,141.5 312.0,141.5 312.8,141.6 313.6,141.6 314.4,141.6 315.2,141.7 316.0,141.7 316.8,141.7 317.6,141.7 318.4,141.7 319.2,141.8 320.0,141.8 320.8,141.8 321.6,141.8 322.4,141.8 323.2,141.8 324.0,141.8 324.8,141.9 325.6,141.9 326.4,141.9 327.2,141.9 328.0,141.9 328.8,141.9 329.6,141.9 330.4,141.9 331.2,141.9 332.0,141.9 332.8,141.9 333.6,141.9 334.4,141.9 335.2,141.9 336.0,141.9 336.8,142.0 337.6,142.0 338.4,142.0 339.2,142.0 340.0,142.0"></polyline>
    <g id="sigma-viz-guides"><line x1="60" x2="60" y1="140.8" y2="142" class="sigma-viz__guide"></line><text x="60" y="162" class="sigma-viz__text">-3σ</text><line x1="100" x2="100" y1="127.8" y2="142" class="sigma-viz__guide sigma-viz__guide--active"></line><text x="100" y="162" class="sigma-viz__text sigma-viz__text--active">-2σ</text><line x1="140" x2="140" y1="78.3" y2="142" class="sigma-viz__guide"></line><text x="140" y="162" class="sigma-viz__text">-1σ</text><line x1="180" x2="180" y1="37.0" y2="142" class="sigma-viz__guide"></line><text x="180" y="162" class="sigma-viz__text">平均</text><line x1="220" x2="220" y1="78.3" y2="142" class="sigma-viz__guide"></line><text x="220" y="162" class="sigma-viz__text">+1σ</text><line x1="260" x2="260" y1="127.8" y2="142" class="sigma-viz__guide sigma-viz__guide--active"></line><text x="260" y="162" class="sigma-viz__text sigma-viz__text--active">+2σ</text><line x1="300" x2="300" y1="140.8" y2="142" class="sigma-viz__guide"></line><text x="300" y="162" class="sigma-viz__text">+3σ</text></g>
  </svg>
  <p class="sigma-viz__legend">青色：求める確率の範囲。横軸は平均からの距離（σ単位）です。図は±4σまで表示し、外側の確率は無限遠まで含めます。</p>

  <button type="button" id="sigma-viz-reset" class="sigma-viz__btn" disabled>最初の設定に戻す</button>
</div>

<style>
.sigma-viz{
  margin:20px 0 26px;
  padding:12px;
  min-width:0;
  box-sizing:border-box;
  border:1px solid #dbe4ee;
  border-radius:14px;
  background:#f8fafc;
}
.sigma-viz__controls{
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  gap:8px;
  margin-bottom:10px;
}
.sigma-viz__label{
  min-width:64px;
  font-weight:700;
}
.sigma-viz__btn{
  border:1px solid #94a3b8;
  border-radius:999px;
  padding:7px 12px;
  min-height:44px;
  max-width:100%;
  white-space:normal;
  background:#fff;
  color:#334155;
  font-size:.92rem;
  cursor:pointer;
}
.sigma-viz__btn:hover,
.sigma-viz__btn:focus-visible{
  border-color:#2563eb;
  outline:2px solid #1764a0;
  outline-offset:2px;
}
.sigma-viz__btn.is-active{
  background:#2563eb;
  border-color:#2563eb;
  color:#fff;
  font-weight:700;
}
.sigma-viz__result{
  display:grid;
  grid-template-columns:1fr auto;
  gap:4px 14px;
  align-items:center;
  margin:14px 0 4px;
  padding:14px 16px;
  background:#fff;
  border-radius:12px;
  border-left:5px solid #2563eb;
}
.sigma-viz__result strong{
  font-size:1rem;
}
.sigma-viz__result span{
  font-size:1.35rem;
  font-weight:800;
  color:#1d4ed8;
}
.sigma-viz__result small{
  grid-column:1 / -1;
  color:#475569;
}
.sigma-viz__axis{
  stroke:#64748b;
  stroke-width:1.5;
}
.sigma-viz__curve{
  fill:none;
  stroke:#0f172a;
  stroke-width:1.8;
  stroke-linejoin:round;
  stroke-linecap:round;
}
.sigma-viz__fill{
  fill:#93c5fd;
  opacity:.72;
}
.sigma-viz__guide{
  stroke:#64748b;
  stroke-width:1;
  stroke-dasharray:5 5;
}
.sigma-viz__guide--active{
  stroke:#2563eb;
  stroke-width:2;
}
.sigma-viz__text{
  fill:#334155;
  font-size:16px;
  text-anchor:middle;
}
.sigma-viz__text--active{
  fill:#1d4ed8;
  font-weight:700;
}
#sigma-viz-svg{display:block;width:100%;height:auto;max-width:600px;margin:.6rem auto;background:#fff;border-radius:6px}
.sigma-viz__legend{font-size:.9rem;line-height:1.6;margin:.5rem 0}
#sigma-viz-reset{width:100%;border-radius:6px}
.sigma-viz__btn:disabled{cursor:default}
.sigma-viz__btn.is-active:disabled{opacity:1}
@media (max-width: 640px){
  .sigma-viz{padding:10px 8px;}
  .sigma-viz__label{width:100%;min-width:0;}
  .sigma-viz__btn{padding:7px 10px;font-size:.92rem;}
  .sigma-viz__controls[aria-label="確率の範囲を選択"] .sigma-viz__btn{flex:1 1 100%;border-radius:6px;}
  .sigma-viz__result{grid-template-columns:1fr;}
  .sigma-viz__result span{font-size:1.25rem;}
  #sigma-viz-svg{width:100%;height:auto;}
}
</style>

<script>
(function(){
  const root = document.getElementById('sigma-viz');
  if (!root) return;

  const svg = document.getElementById('sigma-viz-svg');
  const curve = document.getElementById('sigma-viz-curve');
  const fill = document.getElementById('sigma-viz-fill');
  const guides = document.getElementById('sigma-viz-guides');
  const title = document.getElementById('sigma-viz-title');
  const value = document.getElementById('sigma-viz-value');
  const note = document.getElementById('sigma-viz-note');

  let sigma = 2;
  let mode = 'center';

  const values = {
    1: {center:'68.27', half:'34.135', tail:'15.865'},
    2: {center:'95.45', half:'47.725', tail:'2.275'},
    3: {center:'99.73', half:'49.865', tail:'0.135'}
  };

  const xMin = -4;
  const xMax = 4;
  const left = 20;
  const right = 340;
  const baseY = 142;
  const peakHeight = 105;

  function sx(x){
    return left + (x - xMin) / (xMax - xMin) * (right - left);
  }

  function sy(x){
    const y = Math.exp(-0.5 * x * x);
    return baseY - y * peakHeight;
  }

  function range(){
    if (mode === 'center') return [-sigma, sigma];
    if (mode === 'half') return [0, sigma];
    return [sigma, xMax];
  }

  function makeCurve(){
    const pts = [];
    for(let x = xMin; x <= xMax + 0.001; x += 0.04){
      pts.push(sx(x).toFixed(1) + ',' + sy(x).toFixed(1));
    }
    curve.setAttribute('points', pts.join(' '));
  }

  function makeFill(){
    const r = range();
    const pts = [sx(r[0]).toFixed(1) + ',' + baseY];
    const steps = Math.ceil((r[1] - r[0]) * 50);
    for(let i = 0; i <= steps; i++){
      const x = r[0] + (r[1] - r[0]) * i / steps;
      pts.push(sx(x).toFixed(1) + ',' + sy(x).toFixed(1));
    }
    pts.push(sx(r[1]).toFixed(1) + ',' + baseY);
    fill.setAttribute('points', pts.join(' '));
  }

  function isGuideActive(k){
    if(mode === 'center') return Math.abs(k) === sigma;
    return mode === 'half' ? k === 0 || k === sigma : k === sigma;
  }

  function makeGuides(){
    guides.innerHTML = '';
    [-3,-2,-1,0,1,2,3].forEach(function(k){
      const x = sx(k);
      const line = document.createElementNS('http://www.w3.org/2000/svg','line');
      line.setAttribute('x1',x);
      line.setAttribute('x2',x);
      line.setAttribute('y1',sy(k));
      line.setAttribute('y2',baseY);
      line.setAttribute('class','sigma-viz__guide' + (isGuideActive(k) ? ' sigma-viz__guide--active' : ''));
      guides.appendChild(line);

      const text = document.createElementNS('http://www.w3.org/2000/svg','text');
      text.setAttribute('x',x);
      text.setAttribute('y',162);
      text.setAttribute('class','sigma-viz__text' + (isGuideActive(k) || k === 0 ? ' sigma-viz__text--active' : ''));
      text.textContent = k === 0 ? '平均' : (k > 0 ? '+' + k + 'σ' : k + 'σ');
      guides.appendChild(text);
    });
  }

  function updateText(){
    if(mode === 'center'){
      title.textContent = '±' + sigma + 'σ に入る確率';
      value.textContent = '約' + values[sigma].center + '%';
      note.textContent = '平均を中心に左右' + sigma + 'σまでの範囲です。';
    } else if(mode === 'half'){
      title.textContent = '平均から +' + sigma + 'σ まで';
      value.textContent = '約' + values[sigma].half + '%';
      note.textContent = '左右対称なので、±' + sigma + 'σの中央確率のちょうど半分です。';
    } else {
      title.textContent = '+' + sigma + 'σ より外側';
      value.textContent = '約' + values[sigma].tail + '%';
      note.textContent = '右側だけの上側確率です。左側も同じ確率になります。';
    }
  }

  function updateButtons(){
    root.querySelectorAll('[data-sigma]').forEach(function(btn){
      const active = Number(btn.dataset.sigma) === sigma;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-pressed', active ? 'true' : 'false');
    });
    root.querySelectorAll('[data-mode]').forEach(function(btn){
      const active = btn.dataset.mode === mode;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-pressed', active ? 'true' : 'false');
    });
  }

  function render(){
    makeFill();
    makeGuides();
    updateText();
    updateButtons();
    document.getElementById('sigma-viz-svg-desc').textContent = title.textContent + '：' + value.textContent + '。表示範囲は−4σから＋4σです。';
  }

  root.addEventListener('click', function(e){
    const btn = e.target.closest('button');
    if(!btn) return;
    if(btn.id === 'sigma-viz-reset'){ sigma = 2; mode = 'center'; }
    if(btn.dataset.sigma) sigma = Number(btn.dataset.sigma);
    if(btn.dataset.mode) mode = btn.dataset.mode;
    render();
  });

  makeCurve();
  render();
  root.querySelectorAll('button').forEach(btn => { btn.disabled = false; });
})();
</script>

<noscript>
JavaScriptを無効にしている場合は、上の表で確率を確認してください。
</noscript>

---

## 定義・仕組み

### 標準偏差そのものは「確率」ではない

標準偏差は、データのばらつきの大きさを表す量です。

標準偏差が 2 だから「確率が95%」という意味ではありません。

**正規分布という分布の形を仮定したときに、平均から標準偏差何個分までの面積を確率として読める**ようになります。

この区別は重要です。

### ±1σ・±2σ・±3σ

正規分布では、平均を中心とした範囲におおよそ次の割合が入ります。

- ±1σ：約68.27%
- ±2σ：約95.45%
- ±3σ：約99.73%

これは「68-95-99.7ルール」と呼ばれることがあります。

### 片側だけを読むとき

正規分布は平均を中心に左右対称です。

そのため、たとえば ±2σ の中央確率が約95.45%なら、

- 平均から +2σ まで：約95.45% ÷ 2 = 約47.725%
- ±2σ の外側全体：約4.55%
- +2σ より外側だけ：約4.55% ÷ 2 = 約2.275%

となります。

「両側を半分にする」のか、「中央以外を求めてから半分にする」のかを整理すると、片側問題でも迷いにくくなります。

### zスコアとの関係

zスコアは、観測値が平均から標準偏差何個分離れているかを表します。

たとえば z = 2 は「平均より +2σ の位置」です。

ただし **z = 2 は位置を表す値**であり、95.45%や2.275%という確率そのものではありません。

詳しくは [zスコアとは？標準化・偏差値・外れ値判定を整理](/ds/z-score-method/) も参考になります。

---

## どんな場面で使う？

標準偏差と正規分布の関係は、次のような場面で使われます。

- センサー値が通常範囲からどれくらい外れているかを見る
- 製品寸法のばらつきを確認する
- 得点や測定値の相対的な位置を考える
- zスコアを使った外れ値候補の確認
- 信頼区間や仮説検定を学ぶ前の基礎として確率の位置関係を理解する

たとえば製品寸法が正規分布に近く、平均100 mm、標準偏差2 mmなら、

- ±1σ：98〜102 mm
- ±2σ：96〜104 mm
- ±3σ：94〜106 mm

という範囲になります。

ただし、**この範囲に68%・95%・99.7%程度が入るという解釈は、分布が正規分布に近いことが前提**です。

---

## よくある誤解・混同

### ① 距離だけで確率が決まると思う

平均から何σ離れたかは位置を表し、それだけでは求める確率は決まりません。

例えば正規分布で**平均を中心とした±2σの範囲**は約95.45%ですが、**+2σより右側の外側**だけなら約2.275%です。どの範囲を求めるかを先に確認します。

### ② 0〜+2σ も95.45%だと思う

平均から+2σまでは、中央の±2σの半分なので約47.725%です。

正規分布は左右対称なので、中央確率を半分にできます。

### ③ ±2σの外側片側を4.55%だと思う

4.55%は、±2σの**左右両方の外側を合計した確率**です。

片側だけならその半分の約2.275%です。

### ④ どんな分布でも68-95-99.7が使えると思う

使えません。

68-95-99.7という割合は、正規分布に対する性質です。

分布が大きく歪んでいる場合や外れ値が多い場合は、標準偏差だけで範囲を判断しないようにします。

### ⑤ 標準偏差とzスコアを同じものだと思う

標準偏差は「ばらつきの大きさ」、zスコアは「平均から標準偏差何個分離れているか」です。

- 標準偏差 σ：物差しの1目盛り
- zスコア：その物差しで測った位置

と考えると整理しやすくなります。

---

## まとめ（試験直前用）

- 標準偏差はデータのばらつきを表す
- 正規分布なら ±1σ ≈ 68.27%、±2σ ≈ 95.45%、±3σ ≈ 99.73%
- 平均〜+2σは約47.725%
- +2σより外側は約2.275%
- 確率を求めるときは、**区間の両端と片側・両側の指定**を先に確認する
- 68-95-99.7ルールは正規分布を前提とする
- zスコアは確率ではなく、平均から標準偏差何個分離れた位置かを表す

迷ったら、**「位置を聞いているのか、どの範囲の面積＝確率を聞いているのか」**で切り分けます。

## 対応スキル項目（ver.6 データサイエンス）

- **分類**：基礎技術
- **スキルカテゴリ**：科学的解析の基礎
- **サブカテゴリ**：統計数理基礎
- **必須スキル**：◯
- ★ 分散、標準偏差、四分位、パーセンタイルを理解し、目的に応じて適切に使い分けることができる
- [ver.6 ★1スキルチェックで確認する](/ds/datascience-skillcheck/)
