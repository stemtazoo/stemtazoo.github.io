---
layout: page
title: シフト演算とは？論理シフトと算術シフトの違い【基本情報技術者試験】
description: 左シフトと右シフトの基本を8ビットの例で確認し、論理右シフトの0埋めと算術右シフトの符号拡張を比較します。負の数を右へずらすときの丸め方や、16進数を2進数に直してからシフトする手順を押さえ、FE科目Aで空いたビットを何で埋めるか判断できるようにします。
permalink: /fe/shift-operation/
tags: [fe, fe-technology, algorithm]
fe_section: テクノロジ系
fe_subsection: 基礎理論
fe_order: 35
date: 2026-07-02
last_modified_at: 2026-12-09
image:
  path: "/assets/images/fe/shift-operation.png"
  width: 1200
  height: 630
  alt: "8ビットの00110110を1ビット左シフトすると01101100、論理右シフトすると00011011になる比較図"
---

## まず結論

**シフト演算**は、ビット列を左や右にずらす操作です。まず**ビット幅・方向・何ビット動かすか**を確認し、右シフトでは空いた左端を何で埋めるかに注目します。

- **論理右シフト**：左端を0で埋める。
- **算術右シフト**：左端を元の符号ビットと同じ値で埋める。

[論理／算術の違いを「触って覚える」へ](#触って覚える論理算術でビット列と10進数はどう変わる) · [シフトと加算の応用編](/fe/shift-and-add/)

<figure class="fe-eyecatch" style="margin:16px 0 20px;">
  <img src="{{ '/assets/images/fe/shift-operation.png' | relative_url }}" alt="8ビットの00110110を1ビット左シフトすると01101100、論理右シフトすると00011011になる比較図" width="1200" height="630" style="display:block;width:100%;max-width:100%;height:auto;" decoding="async">
  <figcaption style="margin-top:8px;font-size:0.88em;line-height:1.5;color:#526171;">8ビットの例。左シフトでは右端に0、論理右シフトでは左端に0を補います。</figcaption>
</figure>

## 直感的な説明

8ビットの符号なし整数で、6を1ビット左へ動かすと12になります。12を1ビット論理右シフトすると6に戻ります。

```text
6   0000 0110
     ↓ 左に1ビット（右に0を補う）
12  0000 1100
     ↓ 右に1ビット（左に0を補う）
6   0000 0110
```

## 定義・仕組み

### 左シフト

空いた右端は0で埋めます。左へ1ビットずらすと2倍、2ビットなら4倍に相当します。ただし、出たビットは捨てるため、**固定ビット幅で表せる範囲を超えると元の値の正確な2倍・4倍にはなりません**。

### 右シフト

右端から押し出されたビットは捨てます。符号なし整数の論理右シフトでは、1ビットなら2で割って小数部を捨てるのと同じです。例えば7を1ビット右に動かすと3です。

<a id="論理右シフトは左から0を入れる"></a>

### 論理シフトと算術シフト

ここは科目Aでよく混同します。

| 種類 | 空いたビットの扱い | 主な考え方 |
|---|---|---|
| 論理シフト | 0を入れる | 符号なしのビット列 |
| 算術右シフト | 符号ビットを保つ | 符号付き整数 |

例えば8ビットで先頭が `1` の値を右へ1ビット動かすとします。

```text
論理右シフト
1001 0000
↓
0100 1000

算術右シフト
1001 0000
↓
1100 1000
```

論理右シフトでは左に `0` が入り、算術右シフトでは負数の符号を保つため左に `1` が入ります。

> **論理 = 0で埋める、算術右 = 符号を保つ**

と切り分けます。

### 算術右シフトでは、符号ビットも右へ動く？

**はい。先頭のビットも含め、元のビット列全体が右へ動きます。** ただし、空いた左端には「元の符号ビットと同じ値」を新しく補います。**元の先頭ビットをその場に固定するわけではありません。**

次の例は、8ビットの**2の補数表現**で `-48` を表したものです。

~~~text
元の値      11010000  = -48
右へ1ビット 11101000  = -24
右へ2ビット 11110100  = -12
             ^^
             左側には符号ビットの1を補う
~~~

例えば最初の1回では、もともと左端にあった `1` も1桁右へ動き、空いた左端を**新しい1**で埋めます。さらに右端の1ビットは捨てます。この動きを**符号拡張（sign extension）**と結び付けて理解するとよいでしょう。

算術右シフトで数値はどう変わるのでしょうか。**2の補数で表した符号付き整数を1ビット算術右シフトすると、数値を2で割って負の無限大方向に丸めた結果**になります。2ビットなら4で割ることに相当します。

~~~text
-48 ÷ 2 = -24
-48 ÷ 4 = -12
~~~

割り切れない負数には注意します。例えば `-5` は8ビットで `11111011` ですが、算術右シフト1ビットでは `11111101`、つまり `-3` です（`-5 ÷ 2 = -2.5` を負の無限大方向に丸める）。

また、**算術シフトは2の補数を作る操作ではありません**。2の補数は「負数の表現方法」、算術右シフトは「符号付きの値を右へずらす操作」です。ビット列を符号なしの値として扱う場合やビットを取り出したい場合は論理右シフトを使うことがあります。負数表現の基本は[2の補数](/fe/twos-complement/)で確認できます。

#### 触って覚える：論理／算術でビット列と10進数はどう変わる？

**見るポイント：** 同じ8ビットから出発しても、左端を0で補うか、符号ビットで補うかによって、ビット列と数値の両方が変わります。まず `11010000` の**1ビット右シフト**を予想してから、方式を切り替えて確認しましょう。

この教材では、**論理右シフトは8ビットの符号なし整数、算術右シフトは8ビットの2の補数整数として数値を解釈**します。方式を切り替えると、元のビット列は同じでも10進数としての読み方が変わります。シフト数は0〜3ビットです。

<link rel="stylesheet" href="{{ '/assets/css/fe-arithmetic-right-shift.css' | relative_url }}">

<div class="fe-signshift" data-fe-signshift>
  <p class="fe-signshift__intro">方式と元の値を選び、右に動かすビット数を変えてみましょう。色の付いた左端のビットは、シフトによって新しく補われた部分です。</p>
  <div class="fe-signshift__controls">
    <label>元の8ビット
      <select data-signshift-value>
        <option value="208">11010000（算術なら -48）</option>
        <option value="251">11111011（算術なら -5）</option>
        <option value="40">00101000（算術なら +40）</option>
      </select>
    </label>
    <label>右シフトの種類
      <select data-signshift-mode>
        <option value="arithmetic">算術右シフト（符号付き）</option>
        <option value="logical">論理右シフト（符号なし）</option>
      </select>
    </label>
    <label>右へ動かすビット数：<output data-signshift-amount-label>1</output>
      <input type="range" data-signshift-amount min="0" max="3" step="1" value="1" aria-label="右へ動かすビット数">
    </label>
  </div>
  <p data-signshift-before class="fe-signshift__meta">元の8ビット：11010000（符号付き -48）</p>
  <div class="fe-signshift__bits" data-signshift-original aria-label="11010000">
    <span class="fe-signshift__bit">1</span><span class="fe-signshift__bit">1</span><span class="fe-signshift__bit">0</span><span class="fe-signshift__bit">1</span><span class="fe-signshift__bit">0</span><span class="fe-signshift__bit">0</span><span class="fe-signshift__bit">0</span><span class="fe-signshift__bit">0</span>
  </div>
  <p class="fe-signshift__arrow">↓ 右にシフト</p>
  <div class="fe-signshift__bits" data-signshift-shifted aria-label="11101000">
    <span class="fe-signshift__bit fe-signshift__bit--filled">1</span><span class="fe-signshift__bit">1</span><span class="fe-signshift__bit">1</span><span class="fe-signshift__bit">0</span><span class="fe-signshift__bit">1</span><span class="fe-signshift__bit">0</span><span class="fe-signshift__bit">0</span><span class="fe-signshift__bit">0</span>
  </div>
  <p data-signshift-after class="fe-signshift__meta">結果の8ビット：11101000（符号付き -24）</p>
  <p class="fe-signshift__result" data-signshift-summary role="status" aria-live="polite">左端に補う値：1。-48 ÷ 2 = -24 → シフト後 -24。</p>
  <noscript><p>JavaScriptが無効な場合も、上の `-48 → -24 → -12` の例と、`-5 → -3` の丸め方を確認できます。</p></noscript>
</div>

<script src="{{ '/assets/js/fe-arithmetic-right-shift.js' | relative_url }}" defer></script>

## 科目Aでどう出る？

**ビット幅 → 方向と移動量 → 論理か算術か → 空いたビットに何を入れるか**の順で確認します。16進数のまま2ビットシフトするのではなく、いったん2進数に直し、移動後に4ビットずつ区切り直します。

<a id="16進数1桁は4ビット"></a>
<a id="16進数のシフト問題は2進数に直す"></a>
<a id="倍率を問う問題"></a>

### 16進数 `AB88` を右へ2ビットずらす

16進数 `AB88` を**16ビットの符号なし整数として論理右シフト**する例です。16進数の桁を直接動かすのではなく、4ビットずつ2進数に直します。

```text
16進数      A    B    8    8
2進数     1010 1011 1000 1000
                  ↓ 論理右シフト2ビット
          0010 1010 1110 0010
16進数      2    A    E    2
```

**答えは `2AE2₁₆` です。** 右端の2ビットを捨て、左端には0を二つ補います。途中で16進数の区切りをまたぐことに注意してください。

#### 動かして確認：0～4ビットの論理右シフト

下のスライダーを動かすと、`AB88` の16ビットが右へ移動し、結果の16進数も変わります。**見るポイント：4ビットの境界をまたいで、各桁がどう変化するか。**

<div class="fe-learning-demo fe-hex-shift-demo" data-fe-hex-shift-demo>
  <p><strong>元の値：</strong><code>AB88₁₆</code>（16ビット、論理右シフト）</p>
  <label for="fe-hex-shift-count">右へ動かすビット数：<output data-hex-shift-count>2</output></label>
  <input id="fe-hex-shift-count" type="range" min="0" max="4" step="1" value="2" data-hex-shift-input>
  <p><strong>元のビット列：</strong><code>1010 1011 1000 1000</code></p>
  <p><strong>移動後：</strong><code data-hex-shift-bits>0010 1010 1110 0010</code></p>
  <p><strong>16進数の結果：</strong><output data-hex-shift-result>2AE2</output></p>
  <p class="fe-learning-demo__hint">左側の空きは0で埋め、右端からはみ出すビットは捨てます。</p>
  <noscript><p>JavaScriptが無効でも、上の2ビットシフトの計算例を確認できます。</p></noscript>
</div>
<script>
(function () {
  var root = document.querySelector('[data-fe-hex-shift-demo]');
  if (!root) return;
  var slider = root.querySelector('[data-hex-shift-input]');
  var count = root.querySelector('[data-hex-shift-count]');
  var bits = root.querySelector('[data-hex-shift-bits]');
  var result = root.querySelector('[data-hex-shift-result]');
  function render() {
    var shift = Number(slider.value);
    var value = 0xAB88 >>> shift;
    var binary = value.toString(2).padStart(16, '0');
    count.textContent = String(shift);
    bits.textContent = binary.match(/.{4}/g).join(' ');
    result.textContent = value.toString(16).toUpperCase().padStart(4, '0');
  }
  slider.addEventListener('input', render);
  render();
})();
</script>

試験では、同じビット列でも符号付き整数を算術右シフトするのか、論理右シフトするのかを先に確認します。

## 科目Bでどう使う？

左シフトや右シフトを含む処理は、数値だけでなく、**次にどのビットが読み取られるか**を追うと理解しやすくなります。例えば、16進数の下位4ビットを [ANDで取り出す](/fe/bit-mask/) → 4ビット論理右シフトする、と繰り返すと、次の4ビットを右端へ持ってこられます。例えば `F0C3₁₆` では、まず右端の `3` を取り出し、4ビット右に動かした `0F0C₁₆` から次の `C` を取り出せます。

<a id="右シフトは次に見るビットを右端へ持ってくる操作でもある"></a>
<a id="ビット取り出し問題"></a>
<a id="-右に4ビットシフトするのは今の下位4ビットを保存するため"></a>

演算子の表記だけで論理・算術を決めず、問題文で符号付きかどうかとシフトの種類を確かめます。

## よくある誤解・混同

<a id="-右シフトなら必ず左を0で埋める"></a>
<a id="-論理シフトと算術シフトはどちらも同じ結果になる"></a>

- **右シフトはいつも0埋め**ではありません。算術右シフトは、元の符号ビットを補います。元の先頭が0なら補う値は両方式で同じですが、1なら結果が異なります。
<a id="-右シフトで押し出されたビットも残る"></a>
<a id="-2ビット左シフトは2倍"></a>
<a id="-16進数を2ビット動かすなら16進数の桁をそのままずらせばよい"></a>

- **2ビット左シフトは2倍**ではなく4倍方向です。あふれた場合は、あふれた部分を含む数学上の結果とは一致しません。
- **16進数1桁と2進数1ビット**は対応しません。16進数1桁は4ビットです。

## まとめ（試験直前用）

- 左は2倍方向、右は2で割る方向。押し出されたビットは捨てる。
- 論理右シフトは0埋め、算術右シフトは符号ビットを補う。
- 16進数は、2進数へ直してシフトし、4ビットずつ区切り直す。

## 応用編へ

<a id="交互に並ぶ-101010-を右シフトすると"></a>
<a id="交互ビット列を足す問題"></a>
<a id="-101010--010101-では桁上がりが起きる"></a>

- [交互ビット列を右シフトして足す](/fe/shift-and-add/#alternating-bits)：なぜ繰り上がらずに全部1になるか。
<a id="シフトと加算を組み合わせて10倍を作る"></a>
<a id="方法18倍と2倍を足す"></a>
<a id="方法24倍に元の値を足してから2倍する"></a>
<a id="迷ったらx1で確認する"></a>

- [シフトと加算で10倍を作る](/fe/shift-and-add/#multiply-by-ten)：加算とシフトの順番で倍率がどう変わるか。
<a id="シフトと加算で掛け算を行う"></a>
<a id="動かして確認シフトと加算による乗算"></a>

- [シフトと加算による乗算](/fe/shift-and-add/#binary-multiplication)：乗数のビットを1つずつ調べる。

[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)

{% include fe_article_footer.html %}
