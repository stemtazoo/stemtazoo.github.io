---
layout: page
title: チェックディジットとは？重み付き計算とmodによる検査文字の求め方【基本情報技術者試験】
description: チェックディジットを、各桁に係数を掛けて合計し、modで余りを求める検査文字として整理します。通常の計算に加え、検査文字から未知の桁を逆算する方法や、パリティビット・CRC・ハッシュ値との違いも解説します。
permalink: /fe/check-digit/
tags: [fe, fe-technology, basic-theory, error-detection]
fe_section: テクノロジ系
fe_subsection: 基礎理論
fe_order: 80
date: 2026-08-02
last_modified_at: 2027-01-02
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/check-digit.png
  width: 1734
  height: 907
  alt: "番号2131の重み付き合計18を11で割った余り7を、元の番号の末尾に検査文字として付加する例。"
---

## まず結論

チェックディジットとは、**元の番号から一定の規則で求めた検査用の数字や文字**です。

番号の末尾などへ付加し、入力ミスや転記ミスを検出するために使います。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/check-digit.png" width="1734" height="907" alt="番号2131の重み付き合計18を11で割った余り7を、元の番号の末尾に検査文字として付加する例。" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

基本情報技術者試験では、次の流れで計算します。

1. 各桁へ係数を割り当てる
2. 各桁と係数を掛ける
3. 積をすべて足す
4. 指定された数で割った余りを求める
5. 問題文の規則に従い、余りから検査文字を決める

覚える一文はこれです。

> **各桁と係数の積を合計し、指定された数で割る。余りから検査文字を求める方法は、問題文の規則を確認する。**

## 直感的な説明

チェックディジットは、番号に付ける「簡単な確認印」のようなものです。

例えば、元の番号が次の4桁だったとします。

```text
2 1 3 1
```

各桁に、先頭から次の係数を掛けます。

```text
4 3 2 1
```

表にすると、次のようになります。

| 桁 | 2 | 1 | 3 | 1 |
|---|---:|---:|---:|---:|
| 係数 | 4 | 3 | 2 | 1 |
| 積 | 8 | 3 | 6 | 1 |

積を合計すると、

$$
8 + 3 + 6 + 1 = 18
$$

これを11で割ると、

$$
18=11\times 1+7
$$

したがって、検査文字は `7` です。

計算自体は難しくありません。

大切なのは、**各桁と係数の対応をずらさないこと**です。

### なぜ桁ごとに違う重みを掛けるのか

単に桁を足すだけでは、数字の順番が変わっても合計が変わらない場合があります。

例えば、`2131` の先頭2桁を入れ替えた `1231` を比べます。重みはどちらも先頭から `4, 3, 2, 1` です。

| 番号 | 普通の合計 | 重み付き合計 | 11で割った余り |
|---|---:|---:|---:|
| `2131` | 2+1+3+1=7 | 2×4+1×3+3×2+1×1=18 | 7 |
| `1231` | 1+2+3+1=7 | 1×4+2×3+3×2+1×1=17 | 6 |

普通の合計はどちらも7なので、入れ替えに気付けません。一方、重み付き合計は18と17で異なり、余りも7と6に変わります。

つまり、桁ごとに違う重みを付けると、**数字の値だけでなく、どの位置にあるか**も計算結果へ反映されます。そのため、単純な合計では見逃す一部の入れ替えを検出できます。

ただし、すべての誤りを検出できるわけではありません。入れ替え方によっては、重み付き合計の余りが偶然同じになることもあります。また、不一致が分かっても、どの桁が誤っているかや正しい値までは一般に分かりません。チェックディジットの役割は**誤りの検出**であり、自動で直す**訂正**ではありません。

## 定義・仕組み

チェックディジットは、識別番号や管理番号に誤りがないかを確認するための仕組みです。

英語では、check digitと呼ばれます。JANコードの分野などでは「チェックデジット」と表記されることもあります。同じ検査用の数字を指します。

数字だけでなく、規則によっては `X` などの文字を使うこともあります。

### 基本的な流れ

送信側や登録側では、元データから検査文字を求めます。

```text
元データ
↓
一定の規則で計算
↓
検査文字を付加
```

確認する側では、同じ規則で再計算します。

```text
受け取ったデータ
↓
同じ規則で計算
↓
付加された検査文字と照合
```

一致しなければ、入力ミスや転記ミスの可能性があります。

### 重み付き計算

各桁に掛ける係数は、重みとも呼ばれます。

```text
桁の値 × 重み
```

を各桁について求め、合計します。

例として、

```text
データ：2131
重み：4, 3, 2, 1
```

なら、

$$
\begin{aligned}
&2\times 4+1\times 3+3\times 2+1\times 1 \\
&=8+3+6+1=18
\end{aligned}
$$

です。

### modとは

`mod` は、割り算の余りを求める演算です。

```text
18 mod 11 = 7
```

は、

```text
18を11で割った余りは7
```

という意味です。

プログラミング言語では、`%` で表すことがあります。

```python
18 % 11  # 7
```

### 余りが10のとき

規則によっては、余りが10になった場合に、1文字で表すため `X` を使います。

```text
余り 0〜9
→ その数字を使う

余り 10
→ Xを使う
```

ただし、すべてのチェックディジットがこの規則を使うわけではありません。

問題文に書かれた規則を優先します。

このテーマは、基本情報技術者試験の基礎理論や誤り検出に関係する内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

## 科目Aでどう出る？

科目Aでは、与えられた番号と計算規則から、検査文字を求める問題として出題されます。

### 解く順番

次の順番を崩さないことが重要です。

```text
各桁に係数を対応させる
↓
一つずつ掛ける
↓
積を足す
↓
modで余りを求める
↓
必要なら数字を文字へ置き換える
```

### 表を使う

暗算だけで進めると、係数のずれや足し忘れが起こりやすくなります。

次のように表を作ると安全です。

| 項目 | 1桁目 | 2桁目 | 3桁目 | 4桁目 |
|---|---:|---:|---:|---:|
| データ | 2 | 1 | 3 | 1 |
| 係数 | 4 | 3 | 2 | 1 |
| 積 | 8 | 3 | 6 | 1 |

最後に、

```text
8 + 3 + 6 + 1 = 18
18 mod 11 = 7
```

と計算します。

### 問題文の規則をそのまま使う

チェックディジットの方式には複数あります。

次のような違いがあります。

- 係数の並び方
- 割る数
- 余りをそのまま使うか
- 割る数から余りを引くか
- 10や11を文字へ置き換えるか

そのため、知っている方式を当てはめるのではなく、**問題文に示された規則をそのまま使う**ことが大切です。

### 一部の桁を逆算する問題

チェックディジットと他の桁が分かっていて、元データの一部を求める問題もあります。

左から順に各桁を $N_1$〜$N_4$、重み付き合計を $S$、チェックディジットを $C$ とします。この例では $S$ を10で割った余りをそのまま使います。

$$
\begin{aligned}
S &= N_1+2N_2+3N_3+4N_4 \\
C &= S \bmod 10
\end{aligned}
$$

ここで、

```text
N₂ = 7
N₃ = 6
N₄ = 2
C = 4
```

とします。

分かっている値を代入すると、

$$
\begin{aligned}
S &= N_1+2\times 7 \\
  &\quad {}+3\times 6+4\times 2
\end{aligned}
$$

掛け算と足し算を先に行います。

$$
\begin{aligned}
S &= N_1+14+18+8 \\
  &= N_1+40 \\
4 &= (N_1+40)\bmod 10
\end{aligned}
$$

`40`は10の倍数なので、10で割った余りは`0`です。

したがって、$N_1+40$ を10で割った余りは、$N_1$ を10で割った余りと同じです。

よって、

$$
N_1\bmod 10=4
$$

`N₁`が1桁の数字なら、

```text
N₁ = 4
```

です。

逆算問題は、次の順番で解きます。

```text
1. 分かっている値を代入する
2. 掛け算と足し算を行う
3. 割る数の倍数を取り除く
4. 必要な余りになる未知の桁を求める
```

特に`mod 10`では、10の倍数を取り除き、1の位に注目すると速く判断できます。

```text
43 mod 10 = 3
103 mod 10 = 3
1003 mod 10 = 3
```

> **modでは、割る数の倍数を取り除いても余りは変わらない。**

### 未知の桁に重みが付いている逆算

未知の桁の重みが1でない場合は、候補を0から9まで順に試す方法が確実です。

例として、重み付き合計を10で割った余りをそのままチェックディジットとし、次の条件が与えられたとします。

```text
データ：2 1 x 1
重み　：1 2 3 4
チェックディジット：0
```

分かっている部分を計算すると、

$$
2\times 1+1\times 2+3x+1\times 4=8+3x
$$

です。余りが0になる候補を試します。例えば、`x=0` なら合計8で余り8、`x=1` なら合計11で余り1、`x=2` なら合計14で余り4です。同じように続けると、`x=4` のとき合計は20、余りは0になります。0から9まで確認すると、条件を満たすのは `x=4` だけです。

このように、未知の桁へ重みが付いていても、**候補をすべて試して余りを確認する**方法で解けます。ただし、条件によっては答えが複数あったり、1つもなかったりします。例えば、重み2・mod 10で `2x` の余りを1にしたい場合、0から9のどれを入れても余りは偶数になるため、答えはありません。一方、余りを4にしたい場合は `x=2` と `x=7` の2つが条件を満たします。試験では、問題文の条件で答えが1つに決まるかも確認しましょう。

## 科目Bでどう使う？

科目Bでは、配列、繰返し処理、剰余演算を使う問題につながります。

例えば、各桁と係数の積を合計する処理は、次のように考えられます。

```text
合計を0にする

各桁について繰り返す
    合計に「桁 × 係数」を加える

合計 mod 11 を求める
```

Pythonで表すと、次のようになります。

```python
digits = [2, 1, 3, 1]
weights = [4, 3, 2, 1]

total = 0

for digit, weight in zip(digits, weights):
    total += digit * weight

check_digit = total % 11

print(check_digit)  # 7
```

処理を1回ずつ追うと、`total` は次のように変わります。

| 繰返し | digit | weight | 加える値 | total |
|---:|---:|---:|---:|---:|
| 1回目 | 2 | 4 | 8 | 8 |
| 2回目 | 1 | 3 | 3 | 11 |
| 3回目 | 3 | 2 | 6 | 17 |
| 4回目 | 1 | 1 | 1 | 18 |

最後に `18 % 11 = 7` を求めます。科目Bでは、最終結果だけでなく、繰返しの途中で合計がどう更新されるかを追うことが大切です。

科目Bでは、次の処理を読み取れると対応しやすくなります。

```text
配列から順番に値を取り出す
各要素へ係数を掛ける
合計を更新する
最後に余りを求める
```

## どんな場面で使う？

チェックディジットは、番号の入力ミスを見つけたい場面で使われます。

代表例は次のとおりです。

- 商品コード（JANコードなど）
- ISBN
- 会員番号
- 口座番号
- 管理番号
- 伝票番号

### 実例1：JANコード（GTIN-13）

JANコードは、国際的にはGTIN-13と呼ばれる13桁の商品コードです。最後の1桁がチェックデジットで、残りの12桁から計算します。

GS1 Japanの公式ガイドにある例 `456995111617` で計算します。チェックデジットを除いた12桁へ、右端から `3, 1, 3, 1, ...` と交互に重みを付けます。この12桁では、左端から書くと `1, 3, 1, 3, ...` になります。

| 項目 | 値 |
|---|---|
| データ（12桁） | `456995111617` |
| 重み | 左から `1, 3` を交互に付ける |
| 積 | 4, 15, 6, 27, 9, 15, 1, 3, 1, 18, 1, 21 |
| 重み付き合計 | 121 |
| 余り | 121 mod 10 = 1 |
| チェックデジット | 10 − 1 = 9 |

したがって、完成した13桁は `4569951116179` です。

ここでは余りをそのまま使うのではなく、**10から余りを引く**方法を使います。ただし、余りが0のときは `10 − 0 = 10` とはせず、チェックデジットは **0** です。式で書くと `(10 − 余り) mod 10` となります。

### 実例2：ISBN-13

書籍のISBN-13も、先頭12桁へ `1, 3` を交互に掛け、合計を10で割った余りから同じ考え方で最後の1桁を求めます。

例えば、`978-0-11-000222` の重み付き合計は56、余りは6なので、チェックディジットは `10 − 6 = 4` です。完成形は `978-0-11-000222-4` となります。

GTIN-13とISBN-13は、どちらも重み `1, 3` とmod 10を使うため、計算の原理は共通しています。ただし、すべてのチェックディジット方式が同じ重み・割る数・余りの扱いを使うわけではありません。基本情報技術者試験の問題では、実在の方式を思い出すのではなく、**問題文で与えられた仮の規則**に従って計算します。

### 触って覚える：チェックディジットで誤りを検出できる？

**見るポイント：**ボタンを押して、再計算したチェックディジットと、元のチェックディジット `9` が一致するかを見てください。元の `9` は、データを間違えても書き換えません。

次の教材は、GTINのmod 10の考え方を4桁に縮めた学習用モデルです。**実在する4桁のJANコードではありません。**重みは左から `1, 3, 1, 3` です。

<link rel="stylesheet" href="{{ '/assets/css/fe-check-digit-demo.css' | relative_url }}">

<div class="fe-cd-demo" data-fe-check-digit-demo>
  <p class="fe-cd-demo__title">元の番号は 1617、元のチェックディジットは 9 です</p>
  <p class="fe-cd-demo__point">1桁を間違えた場合と、隣の数字を入れ替えた場合で、検査結果がどう変わるか比べましょう。</p>
  <div class="fe-cd-demo__controls">
    <button type="button" class="fe-cd-demo__button" data-cd-case="original" aria-pressed="true" disabled>元の番号</button>
    <button type="button" class="fe-cd-demo__button" data-cd-case="error" aria-pressed="false" disabled>1桁を間違える</button>
    <button type="button" class="fe-cd-demo__button" data-cd-case="transposed" aria-pressed="false" disabled>隣の数字を入れ替える</button>
    <button type="button" class="fe-cd-demo__button" data-cd-reset disabled>元に戻す</button>
  </div>
  <div class="fe-cd-demo__grid" aria-label="各桁と重みと積">
    <div class="fe-cd-demo__cell" data-cd-cell><span class="fe-cd-demo__digit" data-cd-digit>1</span><span class="fe-cd-demo__weight" data-cd-weight>重み ×1</span><span class="fe-cd-demo__product" data-cd-product>積 1</span></div>
    <div class="fe-cd-demo__cell" data-cd-cell><span class="fe-cd-demo__digit" data-cd-digit>6</span><span class="fe-cd-demo__weight" data-cd-weight>重み ×3</span><span class="fe-cd-demo__product" data-cd-product>積 18</span></div>
    <div class="fe-cd-demo__cell" data-cd-cell><span class="fe-cd-demo__digit" data-cd-digit>1</span><span class="fe-cd-demo__weight" data-cd-weight>重み ×1</span><span class="fe-cd-demo__product" data-cd-product>積 1</span></div>
    <div class="fe-cd-demo__cell" data-cd-cell><span class="fe-cd-demo__digit" data-cd-digit>7</span><span class="fe-cd-demo__weight" data-cd-weight>重み ×3</span><span class="fe-cd-demo__product" data-cd-product>積 21</span></div>
  </div>
  <p class="fe-cd-demo__summary" data-cd-summary>データ 1617：積の合計（重み付き合計）41、41 mod 10 = 1、再計算したチェックディジットは (10 − 1) mod 10 = 9 です。元のチェックディジットは 9 のまま変えません。</p>
  <p class="fe-cd-demo__result fe-cd-demo__result--match" data-cd-result role="status" aria-live="polite" aria-atomic="true">一致：検査を通過しました。再計算した 9 が、元の 9 と一致します。</p>
  <noscript>
    <div class="fe-cd-demo__fallback">
      <p>JavaScriptが無効なため、3つの場合を表で確認できます。元のチェックディジットは、どの場合も 9 です。</p>
      <ul>
        <li>元の番号：データ1617、重み付き合計41、再計算した値9、結果は一致（検査を通過）</li>
        <li>1桁を間違える：データ1618、重み付き合計44、再計算した値6、結果は不一致（誤りを検出）</li>
        <li>隣の数字を入れ替える：データ6117、重み付き合計31、再計算した値9、結果は一致したが誤りを検出できない</li>
      </ul>
    </div>
  </noscript>
</div>

<script src="{{ '/assets/js/fe-check-digit-demo.js' | relative_url }}" defer></script>

1桁の間違いは検出できましたが、先頭の `16` を `61` へ入れ替えた場合は、再計算結果が偶然同じ9になり、検査を通過してしまいました。このように、検出できる誤りの種類は計算方式によって異なり、**一致したことは「誤りが絶対にない」証明にはなりません**。

## よくある誤解・混同

### チェックディジットは暗号化

違います。

チェックディジットは、番号の誤りを検出するためのものです。

内容を読めなくする暗号化とは目的が異なります。

```text
入力・転記ミスを検出
→ チェックディジット

内容を第三者に読まれにくくする
→ 暗号化
```

### チェックディジットで改ざんを完全に防げる

防止ではなく、主に誤りを検出する仕組みです。

計算規則が公開されていれば、改ざんした側もチェックディジットを再計算できます。そのため、チェックディジットやCRCだけでは意図的な改ざんを防げません。ハッシュ値も、データと一緒に書き換えられれば再計算できるため、ハッシュ値だけで真正性（本物であること）は保証されません。改ざんへの対応には、秘密鍵を使うMACや電子署名など、別の仕組みが必要です。

### 似た仕組みとの違いを表で整理する

<table class="study-comparison study-comparison--stack" id="fe-check-digit-compare" role="table" aria-label="チェックディジット、パリティビット、CRC、チェックサム、ハッシュ値、ハミング符号の比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="fe-check-digit-compare-col-1">仕組み</th><th scope="col" role="columnheader" id="fe-check-digit-compare-col-2">主な対象とできること</th><th scope="col" role="columnheader" id="fe-check-digit-compare-col-3">注意点</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="fe-check-digit-compare-row-1">チェックディジット</th><td role="cell" headers="fe-check-digit-compare-row-1 fe-check-digit-compare-col-2"><span class="study-comparison__label" aria-hidden="true">主な対象とできること</span>番号やコード：<strong>入力・転記ミスの検出</strong></td><td role="cell" headers="fe-check-digit-compare-row-1 fe-check-digit-compare-col-3"><span class="study-comparison__label" aria-hidden="true">注意点</span>誤りの位置や正しい値は分からず、訂正はできない</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="fe-check-digit-compare-row-2">パリティビット</th><td role="cell" headers="fe-check-digit-compare-row-2 fe-check-digit-compare-col-2"><span class="study-comparison__label" aria-hidden="true">主な対象とできること</span>ビット列：<strong>奇数個のビット反転の検出</strong></td><td role="cell" headers="fe-check-digit-compare-row-2 fe-check-digit-compare-col-3"><span class="study-comparison__label" aria-hidden="true">注意点</span>偶数個の反転は見逃す</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="fe-check-digit-compare-row-3">CRC</th><td role="cell" headers="fe-check-digit-compare-row-3 fe-check-digit-compare-col-2"><span class="study-comparison__label" aria-hidden="true">主な対象とできること</span>通信データなど：<strong>多項式計算による誤り検出</strong></td><td role="cell" headers="fe-check-digit-compare-row-3 fe-check-digit-compare-col-3"><span class="study-comparison__label" aria-hidden="true">注意点</span>改ざん防止にはならない</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="fe-check-digit-compare-row-4">チェックサム</th><td role="cell" headers="fe-check-digit-compare-row-4 fe-check-digit-compare-col-2"><span class="study-comparison__label" aria-hidden="true">主な対象とできること</span>データのまとまり：<strong>合計などによる簡易的な誤り検出</strong></td><td role="cell" headers="fe-check-digit-compare-row-4 fe-check-digit-compare-col-3"><span class="study-comparison__label" aria-hidden="true">注意点</span>方式により検出できる誤りが限られる</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="fe-check-digit-compare-row-5">ハッシュ値</th><td role="cell" headers="fe-check-digit-compare-row-5 fe-check-digit-compare-col-2"><span class="study-comparison__label" aria-hidden="true">主な対象とできること</span>ファイルやメッセージ全体：<strong>変化の確認に使う固定長の値の生成</strong></td><td role="cell" headers="fe-check-digit-compare-row-5 fe-check-digit-compare-col-3"><span class="study-comparison__label" aria-hidden="true">注意点</span>単独では真正性を保証しない</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="fe-check-digit-compare-row-6">ハミング符号</th><td role="cell" headers="fe-check-digit-compare-row-6 fe-check-digit-compare-col-2"><span class="study-comparison__label" aria-hidden="true">主な対象とできること</span>ビット列：<strong>誤りの検出に加え、条件を満たす範囲で訂正</strong></td><td role="cell" headers="fe-check-digit-compare-row-6 fe-check-digit-compare-col-3"><span class="study-comparison__label" aria-hidden="true">注意点</span>訂正できる誤りの数には限界がある</td></tr>
  </tbody>
</table>

関連記事：[パリティチェック](/fe/parity-check/)、[CRC](/fe/crc/)、[チェックサム](/fe/checksum/)、[ハッシュ関数](/fe/hash-function/)、[ハミング符号](/fe/hamming-code/)、[入力データチェック](/fe/input-data-check/)もあわせて確認しましょう。

### パリティビットと同じ

似ていますが、対象と計算方法が異なります。

| 比較 | チェックディジット | パリティビット |
|---|---|---|
| 主な対象 | 番号やコード | ビット列 |
| 主な方法 | 各桁へ重みを掛けるなど | 1の個数を奇数・偶数へそろえる |
| 主な目的 | 入力・転記ミスの検出 | 通信や記憶での簡易的な誤り検出 |

### CRCと同じ

CRCは、通信データなどの誤り検出で使われます。

多項式を使った除算によって検査値を求めます。

```text
番号の末尾に検査用の数字
→ チェックディジット

通信データへ多項式計算
→ CRC
```

### ハッシュ値と同じ

ハッシュ値は、データ全体から固定長の値を生成します。

ファイルやメッセージの変化を確認する目的で使われます。

```text
短い番号の入力ミス
→ チェックディジット

データ全体の変化の確認
→ ハッシュ値（真正性の保証にはMACや電子署名などが別途必要）
```

### 余りではなく商を使う

問題文が余りを検査文字にすると指定している場合は、商ではなく余りを使います。

```text
18 ÷ 11 = 1 余り7

商：1
余り：7
→ 検査文字は7
```

### 係数を逆に掛ける

先頭から `4, 3, 2, 1` と書かれている場合、左端の桁から順に対応させます。

```text
データ：2 1 3 1
係数　：4 3 2 1
```

対応をずらさないように、表を使うのが安全です。

## 確認問題

### 問1（基本計算）

データ `314` の各桁へ重み `2, 3, 1` を掛け、合計を10で割った余りをチェックディジットとする。チェックディジットはどれか。

- ア：13
- イ：3
- ウ：7
- エ：1

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

重み付き合計は `3×2 + 1×3 + 4×1 = 13` です。`13 mod 10 = 3` なので、チェックディジットは3です。

- ア：13は重み付き合計であり、余りを求めていません。
- イ：正しい計算です。
- ウ：重みを使わずに `3+1+4=8` としても7にはならず、規則に合っていません。
- エ：13を10で割った商1であり、余りではありません。

</details>

### 問2（逆算）

データ `21x1` の各桁へ重み `1, 2, 3, 4` を掛け、合計を10で割った余りをチェックディジットとする。チェックディジットが0のとき、1桁の数字 `x` はどれか。

- ア：2
- イ：6
- ウ：4
- エ：8

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

合計は `2×1 + 1×2 + 3x + 1×4 = 8 + 3x` です。`x=4` のとき合計は20、余りは0になります。

- ア：`x=2` では合計14、余り4です。
- イ：`x=6` では合計26、余り6です。
- ウ：正しい値です。
- エ：`x=8` では合計32、余り2です。

</details>

### 問3（検出の限界）

チェックディジットについて、適切な説明はどれか。

- ア：すべての入力誤りを必ず検出できる。
- イ：不一致の場合、どの桁が誤っているかまで分かる。
- ウ：一致した場合、誤りが全くないことが保証される。
- エ：数字の入れ替え方によっては、検査を通過してしまう場合がある。

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：エ**

重み付き計算でも、余りが偶然同じになる入れ替えは検出できません。

- ア：検出できる誤りは方式によって限られます。
- イ：一般に分かるのは誤りがある可能性であり、位置や正しい値ではありません。
- ウ：一致は検査を通過したことを示しますが、誤りがない証明にはなりません。
- エ：正しい説明です。

</details>

## 参考資料

- [GS1 Japan：GS1標準バーコードベーシックガイド](https://www.gs1jp.org/standard/barcode/basicguide.pdf)（p.17「チェックデジットとは／チェックデジットの計算方法」、図11。GTIN-13の例 `456995111617` からチェックデジット9を求める計算）
- [GS1：How to calculate a check digit manually](https://www.gs1.org/services/how-calculate-check-digit-manually)（チェックデジットの直前から重み3、1を交互に掛ける手順）
- [International ISBN Agency](https://www.isbn-international.org/)（ISBN-13のチェックディジットは、重み1と3を交互に使うmod 10方式）
- [IPA：試験要綱・シラバスについて](https://www.ipa.go.jp/shiken/syllabus/gaiyou.html)（現行の基本情報技術者試験シラバスVer.1.9.2への入口。シラバスでは誤り検出・訂正や入力チェックが扱われますが、「チェックディジット」という用語自体は用語例として明示されていません。過去問題では、問題文で計算規則が与えられる形で出題されています）

## まとめ（試験直前用）

- チェックディジットは、番号の誤りを検出する検査用の数字・文字
- 各桁へ係数を割り当て、積を合計する
- `mod`は割り算の余り
- 問題文の規則をそのまま使う
- 未知の桁は、既知の値を代入して逆算する
- modでは、割る数の倍数を取り除いても余りは変わらない
- 重みを変えることで、一部の入れ替えを検出できるが、すべての誤りは検出できない
- JANコード（GTIN-13）とISBN-13は、重み1、3とmod 10を使う実例
- 余り0のとき、補数型のチェックディジットは0
- チェックディジットは暗号化ではない
- パリティビットはビット列、CRCは通信データ、ハッシュ値はデータ全体の確認に使う
- 計算は表にするとミスを防ぎやすい

> **各桁×係数を足し、最後にmodで余りを求める。逆算では割る数の倍数を取り除く。**

{% include fe_article_footer.html %}
