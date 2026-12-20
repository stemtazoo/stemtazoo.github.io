---
layout: page
title: ユークリッドの互除法とは？フローチャートをトレースして最大公約数を求める【基本情報技術者試験】
description: ユークリッドの互除法を、2数の最大公約数を求めるアルゴリズムとして整理し、引き算型と余りを使う型の考え方、フローチャートのトレース方法、比較回数の数え方をFE試験向けに解説します。
permalink: /fe/euclidean-algorithm/
tags: [fe, fe-technology, algorithm, trace]
fe_section: 科目B対策
fe_subsection: アルゴリズム
fe_order: 140
date: 2026-08-27
last_modified_at: 2026-12-20
---

## まず結論

ユークリッドの互除法とは、**2つの正の整数の最大公約数を、値をだんだん小さくしながら求めるアルゴリズム**です。

基本情報技術者試験では、互除法そのものを覚えるだけでなく、フローチャートや疑似言語を読んで、**変数の値を1回ずつ追跡する力**が重要です。

特に比較回数を問われたら、次の3点を意識します。

- 比較する前の値を確認する
- 分岐後に更新された値で、次の比較へ進む
- **終了するときの等号判定も比較1回に含める**

## 直感的な説明

2つの長さから、どちらにもぴったり入る最大の共通単位を探すイメージです。

例えば、長い方から短い方を何度も引きます。

```text
L > S なら
L = L - S

L < S なら
S = S - L

L = S になったら終了
```

大きい方を小さくしていくと、やがて2つの値が同じになります。

その同じ値が最大公約数です。

```text
48 と 18

48 - 18 = 30
30 - 18 = 12
18 - 12 = 6
12 - 6  = 6

6 = 6
→ 最大公約数は6
```

ポイントは、**毎回「どちらが大きいか」を見て、大きい方だけを更新する**ことです。

## 定義・仕組み

最大公約数とは、2つ以上の整数をどちらも割り切れる整数のうち、最大のものです。

ユークリッドの互除法では、2つの整数の関係を保ったまま値を小さくしていきます。

### 引き算を使う形

フローチャートでは、次のような形で表されることがあります。

```text
L > S → L = L - S
L < S → S = S - L
L = S → 終了
```

この方法は、処理の流れを追いやすいため、フローチャート問題と相性がよい形です。

### 余りを使う形

余りを使う形では、割られる数を $A$、割る数を $B$、割り算の余りを $R$ とします。$B$ が0でない間、**更新前の $B$ を次の $A$ に、余り $R$ を次の $B$ に**移します。

```text
B が 0 でない間、繰り返す
  A ÷ B の余りを R とする
  A ← B
  B ← R
A を返す
```

48と18の例では、最初の余り12は、$48=18\times2+12$ から求まります。

| 今の $(A,B)$ | 余り $R$ | 次の $(A,B)$ |
|---|---:|---|
| $(48,18)$ | 12 | $(18,12)$ |
| $(18,12)$ | 6 | $(12,6)$ |
| $(12,6)$ | 0 | $(6,0)$ |

どの行でも、割る数と余りの組に置き換えても最大公約数は変わりません。最後は $B=0$ で止まり、そのときの **$A=6$ が最大公約数**です。

引き算型と余り型は書き方が違いますが、どちらも**大きな値を小さくしながら最大公約数へ近づく**という考え方は同じです。

公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、アルゴリズムの処理結果や比較回数を問う形で出ることがあります。

このとき、暗算だけで追うより、**比較ごとの値を表に書く**方が安全です。

例えば、次の初期値を考えます。

```text
L = 30
S = 18
```

| 比較回数 | 比較前のL | 比較前のS | 判定 | 更新後 |
|---:|---:|---:|---|---|
| 1 | 30 | 18 | L > S | L = 12 |
| 2 | 12 | 18 | L < S | S = 6 |
| 3 | 12 | 6 | L > S | L = 6 |
| 4 | 6 | 6 | L = S | 終了 |

この場合、大小または等号を一度に判定する形式なら、比較回数は4回です。

最後の `L = S` は値を更新しませんが、**比較そのものは行っている**ため1回に数えます。

## 科目Bでどう使う？

このテーマは、科目Bのトレース練習にも向いています。

科目Bでは、処理を頭の中だけで追うと、値の更新場所を見失いやすくなります。

次の順番で追うと安定します。

1. 初期値を書く
2. 条件を判定する
3. 実行された処理だけ反映する
4. 更新後の値を次の行へ写す
5. 終了条件を満たすまで繰り返す

特に大切なのは、**分岐の両方を実行しない**ことです。

```text
L > S なら L だけ更新
L < S なら S だけ更新
```

フローチャートや疑似言語のトレースでは、この「どの処理を通ったか」を1行ずつ記録する習慣が役立ちます。

探索アルゴリズムでも同じように変数を追うので、[二分探索の記事](/fe/binary-search/)も合わせて読むと、トレースの練習を広げられます。

### 実行順序から初期値を逆算する

初期値が分からず、**どちらの分岐を何回通るか**が指定されている問題では、更新後の値から更新前の値へ戻す方法が有効です。

例えば、正の整数 $a,b$ を最初にそれぞれ $m,n$ に代入し、次の順で進むとします。

1. $m$ が小さいので、$n$ から $m$ を引く。
2. 今度は $m$ が大きいので、$m$ から $n$ を引く。
3. 2つの値が等しくなり、終了する。

終了時の2つの値を $k$（正の整数）とします。引き算を元に戻すには、引いた値を足します。更新されなかった変数はそのままです。

| 戻る段階 | $(m,n)$ |
|---|---|
| 終了時 | $(k,k)$ |
| 2回目の更新前（$m$ に $n$ を足す） | $(2k,k)$ |
| 1回目の更新前（$n$ に $m$ を足す） | $(2k,3k)$ |
{: .study-trace-table}

したがって初期値の比は $a:b=2:3$ です。

$$
3a=2b
$$

**逆算した後は、条件分岐も確かめます。** 例えば $k=4$ なら、$(8,12)$ → $(8,4)$ → $(4,4)$ となり、指定どおりに2回更新して終了します。最大公約数は4です。

文字のまま順方向に追っても求められます。1回目の更新後は $(a,b-a)$、2回目の更新後は $(2a-b,b-a)$ です。最後の等号から次の式が得られます。

$$
2a-b=b-a
$$

$$
3a=2b
$$

大小関係の判定だけでは値は変わりません。実際に実行された代入文だけを反映して追跡することがポイントです。

### 触って覚える：引き算型の互除法をトレース
{: #euclidean-trace}

初期値を8と12にして、どちらの値が変わるか予想し、「次の更新」を押してみましょう。次に初期値を入れ替え、分岐の順番が変わるか試してください。

<link rel="stylesheet" href="{{ '/assets/css/fe-visualizer.css' | relative_url }}">
<div class="fe-learning-demo fe-euclidean-demo" data-fe-euclidean-demo hidden>
  <div class="fe-euclidean-demo__inputs">
    <label>初期値 a<input type="number" min="1" max="100" step="1" value="8" inputmode="numeric" data-euclid-a></label>
    <label>初期値 b<input type="number" min="1" max="100" step="1" value="12" inputmode="numeric" data-euclid-b></label>
  </div>
  <p class="fe-learning-demo__hint">1〜100の整数。入力を変えると、その条件の最初の状態に戻ります。</p>
  <div class="fe-euclidean-demo__values">
    <div><span>m = <strong data-euclid-m>8</strong></span><meter data-euclid-m-bar min="0" max="12" value="8" aria-label="m の大きさ"></meter></div>
    <div><span>n = <strong data-euclid-n>12</strong></span><meter data-euclid-n-bar min="0" max="12" value="12" aria-label="n の大きさ"></meter></div>
  </div>
  <p data-euclid-count>更新回数：0回</p>
  <p data-euclid-status role="status" aria-live="polite" aria-atomic="true">初期状態です。</p>
  <div class="fe-learning-demo__controls">
    <button class="fe-learning-demo__button" type="button" data-euclid-next>次の更新 →</button>
    <button class="fe-learning-demo__button" type="button" data-euclid-back disabled>1回戻る</button>
    <button class="fe-learning-demo__button" type="button" data-euclid-reset>同じ条件で最初から</button>
    <button class="fe-learning-demo__button" type="button" data-euclid-default>初期例に戻す</button>
  </div>
</div>
<style>
.fe-euclidean-demo[hidden]{display:none}
.fe-euclidean-demo__inputs,.fe-euclidean-demo__values{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.6rem;margin:.75rem 0}
.fe-euclidean-demo__inputs label{display:block;min-width:0}
.fe-euclidean-demo__inputs input{display:block;width:100%;box-sizing:border-box;min-height:44px;font:inherit;padding:.35rem;margin-top:.25rem}
.fe-euclidean-demo__values>div{min-width:0;border:1px solid #66849a;border-radius:8px;padding:.5rem;text-align:center}
.fe-euclidean-demo__values strong{font-size:1.3em}
.fe-euclidean-demo__values meter{display:block;width:100%;height:1rem;margin:.25rem 0}
.fe-euclidean-demo__values .is-updated{border:2px solid #0b6fae}
.fe-euclidean-demo .fe-learning-demo__button{min-height:44px;max-width:100%;white-space:normal;overflow-wrap:anywhere}
.fe-euclidean-demo [data-euclid-next]:not(:disabled){background:#0b6fae;color:#fff}
.fe-euclidean-demo .fe-learning-demo__button:disabled{opacity:.55;cursor:default}
.fe-euclidean-demo button:focus-visible,.fe-euclidean-demo input:focus-visible{outline:3px solid #0b6fae;outline-offset:2px}
.fe-euclidean-demo [data-euclid-status]{overflow-wrap:anywhere}
</style>
<script src="{{ '/assets/js/fe-euclidean-trace.js' | relative_url }}" defer></script>

教材が操作できない場合も、直前の例で値の変化を確認できます。ここで数えるのは**変数の更新回数**であり、条件を判定した回数ではありません。判定が複数のひし形に分かれているフローチャートでは、通過した判定をそれぞれ数えます。

## どんな場面で使う？

ユークリッドの互除法は、最大公約数を求めたいときに使います。

最大公約数は、例えば次のような場面で関係します。

- 分数を約分する
- 複数の長さを同じ大きさで区切る
- 周期や繰返しの単位を整理する
- 整数を扱うアルゴリズムの基礎を学ぶ

FE対策では、実務利用を細かく覚えるより、**繰返し処理と条件分岐を正確に追えること**を優先します。

## よくある誤解・混同

### 最後の等号判定を数えない

比較回数を問われたときに最も注意したい点です。

```text
L = S
→ 処理終了
```

ここでも条件判定を1回行っています。

したがって、終了時の比較も回数に含めます。ただし、大小と等号を別々に判定する図では、それぞれの判定を通った回数を数えます。

### 更新後の値を使わずに次へ進む

例えば、

```text
L = 30
S = 18

30 > 18
→ L = 12
```

となったら、次の比較は `30` と `18` ではなく、**12と18**です。

トレース表には、更新後の値を必ず次の行へ移します。

### 大きい方と小さい方を固定だと思う

最初に大きかった変数が、ずっと大きいとは限りません。

```text
30 > 18
→ L = 12

次は
12 < 18
```

このように大小関係は途中で入れ替わります。

変数名ではなく、**その時点の値を比較する**ことが重要です。

### 引き算型と余り型は別のアルゴリズムだと思う

処理の書き方は違いますが、どちらもユークリッドの互除法の考え方です。

FEでは、問題文やフローチャートに書かれた処理をそのまま追い、勝手に別の方法へ置き換えないようにします。

## 確認問題

正の整数 $a,b$ を $m,n$ に代入し、引き算型のユークリッドの互除法を実行する。最初に $m$ を1回更新し、次に $n$ を1回更新した直後に $m=n$ となった。初期値の関係はどれか。

- ア：$a=b$
- イ：$a=2b$
- ウ：$2a=3b$
- エ：$3a=2b$

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

終了時を $(k,k)$ とすると、2回目の更新前は $(k,2k)$、1回目の更新前は $(3k,2k)$ です。したがって $a:b=3:2$、つまり $2a=3b$ となります。

例えば初期値を9と6にすると、$(9,6)$ → $(3,6)$ → $(3,3)$ となり、条件と一致します。

- ア：最初から等しいため更新なしで終了します。
- イ：1回目の更新直後に等しくなります。
- エ：最初に $n$ が更新されるため、指定の順序と異なります。

</details>

## まとめ（試験直前用）

- ユークリッドの互除法は、2数の最大公約数を求めるアルゴリズム
- 引き算型では、大きい方から小さい方を引く
- 余り型では、除算の余りを使って値を小さくする
- フローチャートでは、比較ごとに変数の値を記録する
- **更新後の値で次の比較を行う**
- **終了時の等号判定も比較1回に含める**
- 科目Bでは、条件分岐と変数更新を1行ずつ追う
- 実行経路が指定されたら、終了時の値から逆算し、元の分岐条件を確認する

{% include fe_article_footer.html %}
