---
layout: page
title: 2の補数とは？負数と絶対値の求め方【基本情報技術者試験】
description: 2の補数による負数表現を、ビット反転＋1の手順、表現できる範囲、絶対値の求め方、1の補数との違いまで整理し、FE科目Aでの判断方法を解説します。
permalink: /fe/twos-complement/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/twos-complement.png
  width: 1200
  height: 630
  alt: "8ビットの+54（00110110）を全ビット反転して11001001とし、1を加えて-54（11001010）にする手順。"
tags: [fe, fe-technology, binary, computer-architecture]
fe_section: テクノロジ系
fe_subsection: 基礎理論
fe_order: 250
date: 2026-08-14
last_modified_at: 2026-12-07
---

## まず結論

2の補数は、**コンピュータで負の整数を表す代表的な方法**です。

<picture>
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/twos-complement.png"
       width="1200" height="630"
       alt="8ビットの+54（00110110）を全ビット反転して11001001とし、1を加えて-54（11001010）にする手順。"
       loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

正の数から負の数を作るときは、

```text
全ビットを反転
↓
1を加える
```

という手順を使います。

ビット数は固定し、指定されたビット数を超える桁上がりは捨てます。負数の絶対値は、反転＋1の結果を**符号なし整数として**読むと求められます。ただし、8ビットの最小値 -128 の絶対値128は、8ビットの符号付き整数では表せません。0は反転＋1しても0です。

[触って覚える教材](#fe-twos-demo)で、通常の負数・最小値・0の違いを確かめられます。

また、nビットの2の補数で表現できる整数 $x$ の範囲は、

$$
-2^{n-1}\leq x\leq 2^{n-1}-1
$$

です。

基本情報技術者試験では、

- 2の補数は反転＋1
- nビットの範囲は $-2^{n-1}\leq x\leq2^{n-1}-1$

を判断できることが重要です。

## 直感的な説明

8ビットで正の数を考えてみます。

例えば、

```text
00110110
```

を負の数にしたいとします。

まず全ビットを反転します。

```text
00110110
↓
11001001
```

次に1を加えます。

```text
11001001
+       1
--------
11001010
```

これが元の正数に対応する負数の2の補数表現です。

2の補数の便利な点は、**同じ操作をもう一度行うと元のビット列に戻る**ことです。

```text
11001010
↓ 反転
00110101
↓ +1
00110110
```

そのため、

```text
正数 → 対応する負数
負数 → 絶対値のビット列（符号なしとして読む）
```

のどちらでも同じ操作を使えます。ただし、最小値は同じビット幅で正の値に符号反転できません。

### 触って覚える：ビット反転から「＋1」まで試す

**8ビットの値を反転して1を加えると、どのビット列になるでしょうか？**

1. 「例を選ぶ」で8ビットの値を選びます。任意の値を試す場合は詳細設定を開きます。
2. 最後にできる8ビットの値を予想します（省略しても進められます）。
3. 「次へ」で**全ビット反転 → 1を加える**の順に進め、結果を確認します。
4. 元の値を変えて、0・負数・最小値 -128 でも試します。

**この教材の前提：** 8ビットの2の補数表現を扱い、9ビット目への桁上がりは捨てます。**-128は反転＋1しても同じビット列になり、符号付きでは-128のまま**です（+128は8ビットの符号付き整数では表せません）。0も同じビット列に戻ります。

<link rel="stylesheet" href="{{ '/assets/css/fe-twos-complement.css' | relative_url }}">

<div class="fe-twos-demo" id="fe-twos-demo" aria-label="2の補数をビット反転と1の加算で確認する">
  <p class="fe-twos-demo__step">① 8ビットの値を選ぶ</p>
  <div class="fe-twos-demo__controls">
    <label for="fe-twos-preset">例を選ぶ
      <select id="fe-twos-preset">
        <option value="00110110">00110110（54）</option>
        <option value="11001101">11001101（-51）</option>
        <option value="10000000">10000000（-128）</option>
        <option value="00000000">00000000（0）</option>
        <option value="11111111">11111111（-1）</option>
        <option value="01111111">01111111（127）</option>
        <option value="">任意の値（詳細設定）</option>
      </select>
    </label>
  </div>
  <details id="fe-twos-advanced" class="fe-twos-demo__advanced">
    <summary>詳細設定（任意の8ビットを入力）</summary>
    <label for="fe-twos-input">任意の8ビットの値
      <input id="fe-twos-input" type="text" inputmode="text" value="00110110" maxlength="8" pattern="[01]{8}" autocomplete="off" spellcheck="false">
    </label>
    <p class="fe-twos-demo__caption">0と1を8桁入力してください。値を変更すると最初の状態に戻ります。</p>
    <p class="fe-twos-demo__error" id="fe-twos-error" role="alert" hidden></p>
  </details>
  <p class="fe-twos-demo__step">② 変換後のビット列を予想する</p>
  <div class="fe-twos-demo__trace">
    <p class="fe-twos-demo__caption">元の8ビット（左端は符号ビット）</p>
    <div class="fe-twos-demo__bits" id="fe-twos-source" aria-hidden="true"><span class="fe-twos-demo__bit">0</span><span class="fe-twos-demo__bit">0</span><span class="fe-twos-demo__bit">1</span><span class="fe-twos-demo__bit">1</span><span class="fe-twos-demo__bit">0</span><span class="fe-twos-demo__bit">1</span><span class="fe-twos-demo__bit">1</span><span class="fe-twos-demo__bit">0</span></div>
    <p id="fe-twos-source-text" class="fe-twos-demo__sr">元のビット列：00110110</p>
  <div class="fe-twos-demo__controls">
    <label for="fe-twos-prediction">予想（8桁、入力しなくてもOK）
      <input id="fe-twos-prediction" type="text" inputmode="text" maxlength="8" autocomplete="off" spellcheck="false" placeholder="8桁の0と1">
    </label>
  </div>
    <p class="fe-twos-demo__step">③ 反転と加算を1ステップずつ確認する</p>
    <div id="fe-twos-inversion" hidden>
      <p class="fe-twos-demo__caption">↓ 全ビット反転</p>
      <div class="fe-twos-demo__bits" id="fe-twos-inverted" aria-hidden="true"></div>
      <p id="fe-twos-inverted-text" class="fe-twos-demo__sr"></p>
    </div>
    <div id="fe-twos-addition" hidden>
      <p class="fe-twos-demo__caption">↓ 1を加える（右端から桁上がり）</p>
      <div class="fe-twos-demo__bits fe-twos-demo__operand" aria-hidden="true"><span class="fe-twos-demo__bit">0</span><span class="fe-twos-demo__bit">0</span><span class="fe-twos-demo__bit">0</span><span class="fe-twos-demo__bit">0</span><span class="fe-twos-demo__bit">0</span><span class="fe-twos-demo__bit">0</span><span class="fe-twos-demo__bit">0</span><span class="fe-twos-demo__bit">1</span></div>
      <p id="fe-twos-carry" class="fe-twos-demo__caption"></p>
      <p id="fe-twos-stage" class="fe-twos-demo__caption">③ 1を加えた結果（2の補数）</p>
      <div class="fe-twos-demo__bits" id="fe-twos-bits" aria-hidden="true"></div>
    </div>
  </div>
  <div class="fe-twos-demo__actions">
    <button type="button" class="fe-twos-demo__primary" id="fe-twos-next">次へ：全ビット反転</button>
    <button type="button" id="fe-twos-back">1ステップ戻る</button>
    <button type="button" id="fe-twos-reset">最初から</button>
  </div>
  <div class="fe-twos-demo__result">
    <p class="fe-twos-demo__sr"><strong>現在のビット列：</strong><output id="fe-twos-output">00110110</output></p>
    <p id="fe-twos-feedback" class="fe-twos-demo__notice" role="status" aria-live="polite">次の結果を予想して進みましょう。</p>
    <p id="fe-twos-reason">まず各ビットの0と1を入れ替えます。</p>
    <p id="fe-twos-result">符号付き整数としての元の値：54</p>
  </div>
</div>
<noscript>
  <p>JavaScriptが無効でも、本文の例で手順を確認できます。00110110 → 全ビット反転 11001001 → 1を加えて 11001010（-54）。-128（10000000）は8ビットで反転＋1しても-128のままです。</p>
</noscript>
<script src="{{ '/assets/js/fe-twos-complement.js' | relative_url }}" defer></script>

## 定義・仕組み

### 2の補数とは？

nビットの2の補数表現では、負数を

```text
ビット反転
＋
1
```

で表します。指定されたビット幅を超える桁上がりは捨てます。

例えば、8ビットで `42` を表すと、

```text
00101010
```

です。

これを負の `-42` にするには、

```text
00101010
↓ 反転
11010101
↓ +1
11010110
```

となります。

### 先頭ビットで符号を見る

2の補数表現では、最上位ビットを見ると符号を判断できます。

```text
先頭が0
→ 0以上

先頭が1
→ 負数
```

例えば、

```text
01010110
→ 正の数

10101010
→ 負数
```

です。

### nビットで表現できる範囲

nビットの2の補数で表現できる整数の範囲は、

$$
\begin{aligned}
\text{最小値}&=-2^{n-1} \\
\text{最大値}&=2^{n-1}-1
\end{aligned}
$$

です。

例えば8ビットなら、

$$
-128\leq x\leq127
$$

16ビットなら、

$$
-32768\leq x\leq32767
$$

となります。

ここで大切なのは、**負の整数は正の整数より1個多い**ことです。

8ビットの場合は全部で256通りあり、

```text
0 ～ 127
→ 128通り

-128 ～ -1
→ 128通り
```

に分かれます。

そのため、最大値は $2^{n-1}$ ではなく、**$2^{n-1}-1$** になります。

FEでは、

$$
-2^{n-1}\leq x\leq2^{n-1}-1
$$

と判断できれば十分です。

なお、「小数点の位置が最下位ビットの右」と指定されている場合は、小数部がないため、通常の符号付き整数としてこの範囲を考えます。

### なぜ反転して1を足す？

nビットで表せる正の整数を $x$ とします。対応する $-x$ のビット列を**符号なし整数**として読むと、その値は $2^n-x$ です。これを $x$ と足すと、

$$
x+(2^n-x)=2^n
$$

となります。下位nビットはすべて0なので、nビットの加算では、桁あふれを捨てると0になります。

その結果、通常の2進数の加算回路をそのまま使って、正負の加減算を扱いやすくなります。

FEでは、仕組みを深く追うより、

```text
2の補数
→ 反転＋1
```

を使えることを優先して覚えるとよいです。

## 科目Aでどう出る？

科目Aでは、2の補数で表された負数から絶対値を求めたり、ある正数の負数表現を選んだりする問題が出ます。

また、nビットで表現できる値の範囲を問われることもあります。

例えば、

```text
11010100
```

が8ビットの2の補数で表された負数だとします。

### ① 全ビットを反転する

```text
11010100
↓
00101011
```

### ② 1を加える

```text
00101011
+       1
--------
00101100
```

したがって、絶対値は、

```text
00101100
```

です。

### 別解：最上位ビットを負の重みとして読む

2の補数で表された負数は、**左端のビットだけを負の重みとして扱う**と、反転せずに10進数の値を求められます。

8ビットの場合、各桁の重みは次のとおりです。

```text
ビット位置：  8    7   6   5   4   3   2   1
重み：     -128   64  32  16   8   4   2   1
入力：       1    0   1   0   1   1   1   0
```

**1がある桁の重みだけを足します。**

```text
10101110
= -128 + 32 + 8 + 4 + 2
= -82
```

元の値は `-82` なので、**絶対値は82** です。82を8ビットの2進数にすると `01010010` になります。

同じ値を「全ビット反転＋1」で確認してみましょう。

```text
元の負数   10101110
反転       01010001
+1         01010010  （82）
```

**どちらの方法でも結果は同じ**です。数値を直接読みたいときは重みの方法、2進数の絶対値を直接求めたいときは反転＋1が便利です。

この考え方は8ビットだけでなく、一般のnビットにも使えます。左端の重みだけ $-2^{n-1}$、残りは右から `1, 2, 4, 8, ...` です。

### 全ビットが1なら、なぜ-1になる？

たとえば8ビットの `11111111` を同じ重みで計算すると、

$$
\begin{aligned}
&-128+64+32+16 \\
&\quad+8+4+2+1 \\
&=-128+127 \\
&=-1
\end{aligned}
$$

となります。**nビットの2の補数で全ビットが1なら、値は常に-1**です。

一方、`01111111` は8ビットの最大の正数 `127` です。**全ビット1の `11111111` を最大の正数と混同しない**ようにしましょう。

### 試験中の判断手順

負数の値を求める問題なら、

```text
先頭ビットを見る
↓
1なら負数
↓
全ビット反転
↓
1を加える
↓
絶対値
```

とすると安定します。

表現範囲を問われた場合は、

$$
\begin{aligned}
\text{最小値}&=-2^{n-1} \\
\text{最大値}&=2^{n-1}-1
\end{aligned}
$$

と判断します。

反転＋1の結果を絶対値として読むときは符号なし整数として扱います。最小値の絶対値を同じビット幅の符号付き整数として表すことはできません。

## どんな場面で使う？

2の補数は、コンピュータ内部で符号付き整数を扱うときに使われます。

例えば、

- CPUの整数演算
- 符号付き整数型
- 加算・減算処理
- オーバーフロー判定

などです。

コンピュータでは、正数と負数で別々の加算回路を用意するより、同じ回路で処理できる方が都合がよいため、2の補数が広く使われています。

## よくある誤解・混同

### 1の補数と2の補数は同じ？

違います。

```text
1の補数
→ 全ビット反転

2の補数
→ 全ビット反転＋1
```

です。

この「＋1」を忘れるのが典型的なミスです。

### 先頭ビットを反転するだけでよい？

違います。

2の補数では、**すべてのビット**を反転してから1を加えます。

```text
10110010
↓
01001101
↓ +1
01001110
```

です。

### 負数の絶対値を求めるときも反転＋1？

はい。ただし、反転＋1の結果の読み方に注意します。

8ビットの最小値 -128 で確かめましょう。

```text
10000000  (-128)
↓ 全ビット反転
01111111
↓ +1
10000000
```

結果の `10000000` は、符号付き整数として読むと -128、符号なし整数として読むと128です。数学的な絶対値は128ですが、8ビットの符号付き整数の最大値は127なので表せません。符号付きの正の128として表すには、9ビット以上が必要です。

0の場合は `00000000` → `11111111` → `100000000` となり、9ビット目への桁上がりを捨てると `00000000` に戻ります。

### nビットなら最大値は $2^{n-1}$？

違います。

最大値は、

$$
2^{n-1}-1
$$

です。

一方、最小値は、

$$
-2^{n-1}
$$

です。

0以上の側には0も含まれるため、正の整数の個数は負の整数より1個少なくなります。

### 先頭が1なら、そのまま正の2進数として読めばよい？

違います。

2の補数表現で先頭が1なら負数です。

その値の大きさを知りたい場合は、

```text
反転＋1
```

の結果を符号なし整数として読んで絶対値を求めます。

### 反転＋1を2回するとどうなる？

元のビット列に戻ります。

これは2の補数の重要な性質です。

```text
元の値
↓ 反転＋1（固定ビット幅）
変換後のビット列

↓ もう一度反転＋1
元の値
```

## 確認問題（基本情報技術者試験対策）

8ビットの2の補数で表された負数

```text
11001101
```

の絶対値はどれか。

- ア. 00110001
- イ. 00110010
- ウ. 00110011
- エ. 00110100

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：ウ**

まず全ビットを反転します。

```text
11001101
↓
00110010
```

次に1を加えます。

```text
00110010
+       1
--------
00110011
```

したがって、絶対値は `00110011` です。

</details>

## まとめ（試験直前用）

- 2の補数は負数を表す代表的な方法
- **2の補数 → 全ビット反転＋1**
- 先頭ビットが0なら0以上、1なら負数
- 8ビットなら左端の重みは **-128**、残りは **64, 32, 16, 8, 4, 2, 1**。1のある桁だけ足して値を求められる
- 全ビットが1なら **-1**（最大の正数ではない）
- **nビットの範囲**：$-2^{n-1}\leq x\leq2^{n-1}-1$
- 8ビットなら $-128\leq x\leq127$
- 負数の絶対値は反転＋1の結果を符号なしとして読む。最小値の絶対値は同じビット幅の符号付き整数では表せない
- 1の補数は反転だけ
- 2の補数は反転＋1
- **固定ビット幅で反転＋1を2回行うと元のビット列に戻る**（0と最小値は1回でも同じビット列）
- 試験では「先頭1 → 反転 → +1」と「nビット → 最小値・最大値」を切り分ける

{% include fe_article_footer.html %}
