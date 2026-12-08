---
layout: page
title: 浮動小数点表示とは？仮数・指数・基数の見分け方【基本情報技術者試験】
description: 浮動小数点表示を、仮数・指数・基数の役割から整理し、a = f × r^e の式で f・e・r が何を表すかを基本情報技術者試験向けにやさしく解説します。
permalink: /fe/floating-point-representation/
tags: [fe, fe-technology, basic-theory]
fe_section: テクノロジ系
fe_subsection: 基礎理論
fe_order: 10
date: 2026-06-24
last_modified_at: 2026-12-08
---

## まず結論

浮動小数点表示とは、**とても大きい数や、とても小さい数を、仮数と指数に分けて表す方法**です。

基本情報技術者試験では、次の対応を覚えておくと選択肢を切りやすくなります。

$$
a=f\times r^e
$$

この式では、**$f$ が仮数、$r$ が基数、$e$ が指数**です。

このページでは、**仮数・指数・基数という基本概念**を中心に扱います。ビット列の符号部・指数部・仮数部を読む問題は[浮動小数点形式](/fe/floating-point-format/)、表し方を整える操作は[浮動小数点数の正規化](/fe/floating-point-normalization/)、計算誤差は[浮動小数点の誤差](/fe/floating-point-errors/)で整理しています。

## 直感的な説明

浮動小数点表示は、数を「数の中身 × 倍率」に分けて表す方法です。

例えば、10進数で考えると、

$$
123{,}000=1.23\times10^5
$$

のように表せます。

仮数 1.23 は数の中身、基数 10 は倍率の土台、指数 5 は10の何乗かを表します。

英語で言うと、仮数は **mantissa**、指数は **exponent**、基数は **base** と呼ばれます。

## 定義・仕組み

浮動小数点表示では、実数を次のような形で表します。

$$
a=f\times r^e
$$

- **仮数 $f$**：数の有効な数字部分。例：1.23。
- **基数 $r$**：何進数で表すかの土台。例：10。
- **指数 $e$**：基数を何乗するか。例：5。

コンピュータ内部では、基数を2とする浮動小数点表現がよく使われます。次の教材では、仮数の値を保ったまま基数を切り替え、倍率の違いを確認できます。正規化の規則やビット列は扱いません。

<link rel="stylesheet" href="{{ '/assets/css/fe-visualizer.css' | relative_url }}">
<link rel="stylesheet" href="{{ '/assets/css/fe-floating-point-visualizer.css' | relative_url }}">

### 触って覚える：仮数・基数・指数

<div class="fe-learning-demo fe-float-demo" data-fe-float-demo>
  <p class="fe-learning-demo__lead">まず「指数＋1」を押して、計算結果が<span data-float-guide-factor>10</span>倍になることを確かめましょう。</p>
  <div class="fe-float-demo__formula" aria-label="仮数、基数、指数の対応">
    <span class="fe-float-demo__mantissa"><strong data-float-mantissa>1.25</strong><small>仮数 f</small></span>
    <span aria-hidden="true">×</span>
    <span class="fe-float-demo__power"><span class="fe-float-demo__base"><strong data-float-base>10</strong><small>基数 r</small></span><span class="fe-float-demo__exponent"><strong data-float-exponent>2</strong><small>指数 e</small></span></span>
  </div>
  <p class="fe-float-demo__notation" data-float-notation>仮数は10進数で表示しています。</p>
  <div data-float-controls hidden>
    <label for="fe-float-mantissa">仮数 f（10進数で指定）</label>
    <select id="fe-float-mantissa" data-float-input><option value="1">1</option><option value="1.25" selected>1.25</option><option value="1.5">1.5</option><option value="1.75">1.75</option></select>
    <label for="fe-float-base">基数 r</label>
    <select id="fe-float-base" data-float-radix><option value="10" selected>10（10進数）</option><option value="2">2（2進数）</option></select>
    <div class="fe-learning-demo__controls">
      <button type="button" class="fe-learning-demo__button" data-float-down>指数−1</button>
      <button type="button" class="fe-learning-demo__button" data-float-up>指数＋1</button>
    </div>
    <button type="button" class="fe-learning-demo__button" data-float-reset>最初から</button>
  </div>
  <div class="fe-float-demo__shift" aria-hidden="true">
    <p class="fe-float-demo__shift-title">小数点の移動（<span data-float-shift-radix>10</span>進数）</p>
    <p class="fe-float-demo__row-label">移動前（指数 0）：<strong data-float-before-value>1.25</strong></p>
    <div class="fe-float-demo__digits" data-float-before><span>0</span><span>0</span><span>0</span><span>0</span><span>0</span><span class="fe-float-demo__significant fe-float-demo__point">1</span><span class="fe-float-demo__significant">2</span><span class="fe-float-demo__significant">5</span><span>0</span><span>0</span><span>0</span></div>
    <div class="fe-float-demo__arrow" data-float-arrow style="--shift-left:54.545%;--shift-width:18.182%">
      <span data-float-direction>右に2桁 →</span>
      <div class="fe-float-demo__arrow-track"><span data-float-arrow-line></span></div>
    </div>
    <p class="fe-float-demo__row-label">移動後（指数 <span data-float-after-exponent>2</span>）：<strong data-float-after-value>125</strong></p>
    <div class="fe-float-demo__digits" data-float-after><span>0</span><span>0</span><span>0</span><span>0</span><span>0</span><span class="fe-float-demo__significant">1</span><span class="fe-float-demo__significant">2</span><span class="fe-float-demo__significant fe-float-demo__point">5</span><span>0</span><span>0</span><span>0</span></div>
    <p class="fe-float-demo__legend">青：仮数の数字 ／ 丸：小数点</p>
  </div>
  <div class="fe-learning-demo__result" role="status" aria-atomic="true">
    <p>倍率：<span data-float-factor>100</span> ／ 計算結果（10進数）<strong data-float-result>125</strong></p>
    <p class="fe-float-demo__sr-only" data-float-shift-text>10進数の小数点を右に2桁移動：1.25 → 125</p>
    <p data-float-status>1.25 に100を掛けると125になります。</p>
  </div>
  <p class="fe-learning-demo__hint">見るポイント：仮数を固定して指数を1増やすと、結果は基数の値だけ倍になります。基数を2に切り替えると、2進数の小数点が移動します。計算結果は10進数で表示します。</p>
  <noscript><p>JavaScriptなしでも、1.25 × 10² = 125、指数を3にすると1,250になることを確認できます。</p></noscript>
</div>

<script src="{{ '/assets/js/fe-floating-point-visualizer.js' | relative_url }}" defer></script>

公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aで記号の役割を問われたら、式の位置に注目します。

<svg viewBox="0 0 300 145" role="img" aria-label="指数 e は右上、基数 r は指数の土台、仮数 f は前に掛ける数" style="display:block;width:100%;max-width:420px;height:auto;margin:1rem auto;">
  <g font-size="15" text-anchor="middle" font-weight="bold">
    <text x="49" y="25" fill="#215e96">③ 仮数</text>
    <text x="150" y="25" fill="#176548">② 基数</text>
    <text x="251" y="25" fill="#92520c">① 指数</text>
  </g>
  <g stroke-width="2" fill="none">
    <path d="M49 34 L90 83" stroke="#215e96"/>
    <path d="M150 34 L171 83" stroke="#176548"/>
    <path d="M251 34 L208 58" stroke="#92520c"/>
  </g>
  <g font-family="serif" font-style="italic" text-anchor="middle">
    <text x="90" y="117" font-size="39" fill="#215e96">f</text>
    <text x="132" y="115" font-size="28" fill="currentColor">×</text>
    <text x="171" y="117" font-size="39" fill="#176548">r</text>
    <text x="208" y="79" font-size="27" fill="#92520c">e</text>
  </g>
</svg>

1. 右上の $e$ → 指数（何乗か）
2. 指数の土台 $r$ → 基数
3. 前に掛ける $f$ → 仮数

この順番で確認すると、選択肢を切り分けやすくなります。

## どんな場面で使う？

計算問題で数値を扱うときは、浮動小数点表示について次の点を確認します。

- 小数をコンピュータで正確に表せない場合がある
- とても大きい数や小さい数は、指数を使うと扱いやすい
- 計算結果には丸め誤差が出ることがある

特にプログラムでは、10進数では簡単に見える小数でも、2進数では正確に表せないことがあります。

そのため、実数計算では、見た目の値と内部表現が完全には一致しないことがあります。

FEでは深い実装まで追いすぎる必要はありません。  
まずは、浮動小数点表示が **実数をコンピュータで扱うための表現方法** だと押さえます。

## よくある誤解・混同

**基数と指数を入れ替えないこと**が重要です。例えば、$2^3$ は2を3回掛けるので、基数は2、指数は3です。$3^2$ とは値も異なります。

また、仮数は「仮の数」と書きますが、いい加減な数という意味ではありません。数値の有効な数字部分です。

## まとめ（試験直前用）

- 浮動小数点表示は、実数を **仮数 × 基数の指数乗** で表す方法
- $a = f\times r^e$ では、$f$ が仮数、$r$ が基数、$e$ が指数
- $r^e$ の上にある $e$ は指数
- $r$ は何進数で考えるかの土台なので基数
- 判断に迷ったら「指数は上にある」と思い出す

{% include fe_article_footer.html %}
