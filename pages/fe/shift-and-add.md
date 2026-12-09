---
layout: page
title: シフトと加算の応用｜10倍・2進数の乗算・交互ビット列【基本情報技術者試験】
description: シフトと加算を組み合わせて整数の10倍を作る方法、乗数の下位ビットを追って2進数の掛け算を行う手順、交互ビット列を右シフトして足すと全桁が1になる理由を整理します。式とビット列を行き来しながら、FE試験で操作順序と桁あふれを確かめます。
permalink: /fe/shift-and-add/
tags: [fe, fe-technology, algorithm]
fe_section: テクノロジ系
fe_subsection: 基礎理論
fe_order: 36
date: 2026-12-09
last_modified_at: 2026-12-09
related_articles:
  - /fe/shift-operation/
  - /fe/bit-mask/
  - /fe/bit-pattern-count/
---

## まず結論

**シフトと加算を組み合わせると、2のべき乗倍を足して掛け算ができます。** 科目Aではシフトを倍率に直して操作順を確認し、科目Bではどのビットを見て何を加えるかを追います。

左・右シフトや符号ビットの扱いから確認する場合は、[シフト演算の基本編](/fe/shift-operation/)へ。

## 直感的な説明

10倍は8倍と2倍を足して作れます。2進数では8倍は3ビット左、2倍は1ビット左です。シフトを加算の**前**にするか**後**にするかで、何が何倍されるかが変わります。この説明では、範囲を超えない場合に左シフトを2のべき乗倍として扱います。

## 定義・仕組み

左シフトで値の位置をそろえ、必要な値だけを加えるのが基本です。例えば10倍なら、10を2のべき乗の和 $8+2$ に分けると、どのシフトが必要か決まります。

## 科目Aでどう出る？

<a id="multiply-by-ten"></a>

### シフトと加算を組み合わせて10倍を作る

正の整数 `X` を10倍にする操作を選ぶ問題では、**シフトをすべて倍率に置き換えて、最後まで式を追う**と判断できます（桁あふれは起こらないものとします）。

```text
1ビット左シフト → ×2
2ビット左シフト → ×4
3ビット左シフト → ×8
```

10倍は $8X+2X$ で作れます。$(4X+X)\times2$ と考える方法もあります。

#### 方法1：8倍と2倍を足す

元の値を `X` とすると、**左に3ビットシフトした値（8X）**と、**左に1ビットシフトした値（2X）**を足せば10倍です。

```text
10X = 8X + 2X
    = (X << 3) + (X << 1)
```

例えば `X = 5` の場合、8ビットで桁あふれせずに計算できます。

```text
X                 0000 0101 =  5
X << 3            0010 1000 = 40
X << 1            0000 1010 = 10
                  ---------
加算              0011 0010 = 50
```

**間違えやすい方向に注意：** 8倍と2倍を作るのは**左シフト**です。右に3ビット・右に1ビットずらすと、整数の論理右シフトではそれぞれ8で割る方向・2で割る方向になり、10倍にはなりません。

#### 方法2：4倍に元の値を足してから2倍する

こちらは途中の加算結果全体をさらに左シフトする方法です。

```text
X
↓ 2ビット左シフト
4X
↓ 元のXを加える
4X + X = 5X
↓ さらに1ビット左シフト
(5X) × 2 = 10X
```

大切なのは、**最後の左シフトは「加算後の値全体」に掛かる**ことです。途中の $4X+X$ で計算を止めないようにします。

操作の順番を式に直すと、似た手順も区別できます。

- 3ビット左と2ビット左の結果を足す：`8X + 4X` → 12倍
- 2ビット左の結果にXを足し、全体を1ビット左へ：`(4X + X) × 2` → 10倍
- 3ビット左の結果にXを足し、全体を1ビット左へ：`(8X + X) × 2` → 18倍
- 2ビット左の結果にXを足し、全体を2ビット左へ：`(4X + X) × 4` → 20倍

### 迷ったらX＝1で確認する

選択肢を式にしたあと、`X = 1` を代入すると確認しやすくなります。

$$
\begin{aligned}
(4\times1+1)\times2 \\
&=5\times2 \\
&=10
\end{aligned}
$$

ただし、**最初からX＝1だけで考えるのではなく、操作がどの値に掛かるかを式で確認する**のが基本です。「さらにシフトする」とあれば、その直前の計算結果全体を動かします。

<a id="alternating-bits"></a>

### 交互に並ぶ `1010...10` を右シフトすると？

FEでは、シフト演算と **$2^m-1$** を組み合わせて考える問題もあります。

例えば、1と0が交互に並ぶ6ビットの値を考えます。

```text
x     = 101010₂
x / 2 = 010101₂
        --------
合計  = 111111₂
```

この `x` は末尾が0なので偶数です。したがって `x / 2` は、2進数では **右に1ビットずらした値**として読めます。

すると、`x` の1がある位置と `x / 2` の1がある位置がちょうど交互に埋まり、足した結果は **すべてのビットが1** になります。

$$
\begin{aligned}
111111_2&=2^5+2^4+2^3 \\
&\quad+2^2+2^1+2^0 \\
&=2^6-1
\end{aligned}
$$

一般に、`2n` ビットすべてが1なら、

```text
111...111₂
  ↑ 2nビット

= 2^(2n) - 1
```

です。

<link rel="stylesheet" href="{{ '/assets/css/fe-visualizer.css' | relative_url }}">

<div class="fe-learning-demo fe-alt-bits-demo" data-fe-alternating-bits-demo>
  <p class="fe-learning-demo__title">動かして確認：nを変えると、なぜ全部1になる？</p>
  <p class="fe-learning-demo__lead">nを動かすと、xの桁数が2nビットに変わります。x/2との1の位置がどう埋まるかを見てください。</p>

  <label class="fe-alt-bits-demo__slider-row">
    <span>n = <strong data-alt-n-label>3</strong></span>
    <input type="range" min="1" max="5" value="3" step="1" data-alt-n aria-label="nの値">
  </label>

  <div class="fe-alt-bits-demo__scroll" aria-label="交互ビット列と右シフトの比較">
    <div class="fe-alt-bits-demo__row">
      <span class="fe-alt-bits-demo__label">x</span>
      <div class="fe-alt-bits-demo__bits" data-alt-x><code>101010</code></div>
    </div>
    <div class="fe-alt-bits-demo__row">
      <span class="fe-alt-bits-demo__label">x / 2</span>
      <div class="fe-alt-bits-demo__bits" data-alt-half><code>010101</code></div>
    </div>
    <div class="fe-alt-bits-demo__row is-result">
      <span class="fe-alt-bits-demo__label">合計</span>
      <div class="fe-alt-bits-demo__bits" data-alt-sum><code>111111</code></div>
    </div>
  </div>

  <p class="fe-learning-demo__result" data-alt-result role="status" aria-live="polite">
    6ビットすべてが1なので、合計は 2^6 - 1 = 63 です。
  </p>
  <p class="fe-learning-demo__hint">見るポイント：xの1とx/2の1が重ならず、0だった位置をちょうど埋めます。だから桁上がりなしで全部1になります。</p>
  <noscript><p>操作にはJavaScriptが必要です。上の n=3 の例だけでも同じ仕組みを確認できます。</p></noscript>
</div>

<script src="{{ '/assets/js/fe-visualizer.js' | relative_url }}" defer></script>

この形を見抜ければ、試験では長い式変形をしなくても、

```text
1010...10
↓ 2で割る（右へ1ビット）
0101...01
↓ 足す
1111...11
↓
2^(2n) - 1
```

と判断できます。

「nビットすべてが1なら最大値は $2^n-1$」という考え方は、[nビットで表せるパターン数](/fe/bit-pattern-count/)でも整理しています。

選択肢を絞るときは、まず $n=1$ や $n=2$ を代入して確かめる方法もあります。

## 科目Bでどう使う？

<a id="binary-multiplication"></a>

### シフトと加算で掛け算を行う

2進数の乗算では、乗数のビットを下位から順に調べる方法があります。

```text
乗数の最下位ビットを見る
↓
1なら現在の被乗数を結果へ加える
↓
被乗数を左シフト
乗数を右シフト
```

例えば `3 × 3` なら、

```text
X = 3 = 0011   ← 被乗数
Y = 3 = 0011   ← 乗数
Z = 0          ← 結果
```

1回目はYの最下位ビットが `1` なので、

```text
Z = Z + X = 3
Xを左シフト → 6
Yを右シフト → 1
```

2回目も最下位ビットが `1` なので、

```text
Z = Z + X = 9
Xを左シフト → 12
Yを右シフト → 0
```

となり、結果は `9` です。

#### 動かして確認：シフトと加算による乗算

乗数Yの**第0ビットが1ならXをZに加算**し、その後でXを左、Yを右に1ビットずつシフトします。次の例は16ビット符号なし整数の `3 × 3` です。

**16ビットからあふれた上位ビットは捨てます。** Xは14回目に `49,152`、15回目に `32,768`、16回目に `0` になります。Yは2回目で0になるため、その後の加算はなく、Zは `9` のままです。

<div class="fe-learning-demo" data-fe-shift-multiply>
  <p class="fe-learning-demo__title">1ステップずつ確認：3 × 3</p>
  <p data-mul-step aria-live="polite">開始前（0 / 16回）</p>
  <p><strong>X（被乗数）：</strong><output data-mul-x>3</output>　<strong>Y（乗数）：</strong><output data-mul-y>3</output>　<strong>Z（結果）：</strong><output data-mul-z>0</output></p>
  <p><strong>Yの下位8ビット：</strong><code data-mul-bits>00000011</code>（右端が第0ビット）</p>
  <p data-mul-explain>「次へ」で第0ビットの判定から始めます。</p>
  <div style="display:flex;gap:.6rem;flex-wrap:wrap">
    <button type="button" data-mul-prev disabled>戻る</button>
    <button type="button" data-mul-next>次へ</button>
    <button type="button" data-mul-reset>最初から</button>
  </div>
  <p class="fe-learning-demo__hint">確認ポイント：Xは左へ、Yは右へ1ビットシフトします。Xが2倍になるのは桁あふれがない間だけです。Yが0になった後も、16ビット分の処理として16回まで確認できます。</p>
  <noscript><p>JavaScriptが無効な場合は、上の計算例を確認してください。</p></noscript>
</div>
<script>
(function () {
  var root = document.querySelector('[data-fe-shift-multiply]');
  if (!root) return;
  var states = [{x:3,y:3,z:0,explain:'「次へ」で第0ビットの判定から始めます。'}];
  for (var i=0;i<16;i++) {
    var prev=states[states.length-1];
    var add=(prev.y & 1)===1;
    states.push({
      x:(prev.x << 1) & 0xffff,
      y:prev.y >>> 1,
      z:(prev.z + (add ? prev.x : 0)) & 0xffff,
      explain:(i+1)+'回目：Yの第0ビットは'+(add?'1なのでXを加算。':'0なので加算なし。')+'その後、Xを左・Yを右に1ビットシフト。'
    });
  }
  var index=0;
  var prevButton=root.querySelector('[data-mul-prev]');
  var nextButton=root.querySelector('[data-mul-next]');
  function render() {
    var s=states[index];
    root.querySelector('[data-mul-step]').textContent=index===0?'開始前（0 / 16回）':'処理 '+index+' / 16回';
    root.querySelector('[data-mul-x]').textContent=s.x;
    root.querySelector('[data-mul-y]').textContent=s.y;
    root.querySelector('[data-mul-z]').textContent=s.z;
    var bits=(s.y & 255).toString(2).padStart(8,'0');
    root.querySelector('[data-mul-bits]').textContent=bits.slice(0,7)+'【'+bits.slice(7)+'】';
    root.querySelector('[data-mul-explain]').textContent=s.explain;
    prevButton.disabled=index===0;
    nextButton.disabled=index===16;
  }
  prevButton.addEventListener('click',function(){if(index>0){index--;render();}});
  nextButton.addEventListener('click',function(){if(index<16){index++;render();}});
  root.querySelector('[data-mul-reset]').addEventListener('click',function(){index=0;render();});
  render();
})();
</script>

## よくある誤解・混同

- **10倍を作る最後のシフトがXだけに掛かる**とは限りません。「さらにシフト」とあれば、その直前の結果全体に適用します。
- **交互ビット列の加算には桁上がりがある**とは限りません。この例では両方の列で1が立つ場所が重ならないので、桁上がりはありません。
- **被乗数と乗数を同じ方向に動かす**わけではありません。この乗算手順では、被乗数は左へ、乗数は右へ動かします。固定ビット幅を超えた桁は捨てます。

## まとめ（試験直前用）

- 倍率を問われたら、左シフトを2のべき乗倍に直し、どの値を動かすか式で確かめる。
- 交互ビット列を1ビット右へずらして足す例では、1の場所が重ならない。
- 乗算では乗数の最下位ビットを見て加算を判断し、被乗数を左へ、乗数を右へ動かす。

[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)

{% include fe_article_footer.html %}
