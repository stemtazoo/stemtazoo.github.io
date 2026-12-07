---
layout: page
title: 再帰処理とは？呼び出しと戻りを追う方法【基本情報技術者試験】
description: 再帰処理を「関数の中から自分自身を呼び出す処理」として整理し、終了条件、再帰呼び出し前後の実行順序、コールスタックとの関係を、科目Bで状態をトレースする手順まで含めて解説します。
permalink: /fe/recursion/
tags: [fe, fe-technology, algorithm, data-structure]
fe_section: 科目B対策
fe_subsection: アルゴリズム
fe_order: 70
date: 2026-08-28
last_modified_at: 2026-12-07
---

## まず結論

再帰処理とは、**関数の中から自分自身を呼び出す処理**です。

科目Aでは、**関数が自分自身を呼び出すこと**を再帰呼出しの判断基準にします。科目Bでは、さらに**「再帰呼び出しの前」と「再帰呼び出しの後」で処理されるタイミングが違う**ことを理解しましょう。

- **再帰呼び出し前**：奥へ進むときに実行
- **再帰呼び出し**：自分自身を呼び出し、さらに奥へ進む
- **再帰呼び出し後**：戻ってくるときに実行

この「行き」と「戻り」を分けて考えるのが最大のポイントです。

このページでは**呼び出しの行き・戻りと処理順**を中心に扱います。終了条件から値を計算する考え方は[再帰関数の展開方法](/fe/recursive-function/)、実行位置と戻り値を操作しながら確認したい場合は[再帰トレースの操作教材（別ページ）](/fe/recursion-trace/#recursion-step-demo)へ進めます。

## 直感的な説明

例えば、次のような処理を考えます。

```text
function f(n) {
    if n == 0 {
        return
    }
    行きの処理
    f(n - 1)
    戻りの処理
}
```

ここでは n を0以上の整数とします。途中で再び `f(n - 1)` を呼ぶので、現在の処理はいったん止まり、さらに奥へ進みます。

```text
1回目 f(3)
  ↓
2回目 f(2)
  ↓
3回目 f(1)
  ↓
f(0)：終了条件
  ↑
3回目の残りを実行
  ↑
2回目の残りを実行
  ↑
1回目の残りを実行
```

つまり、再帰処理は**先に奥まで進み、あとから逆向きに戻る**と考えると分かりやすくなります。

## 定義・仕組み

### 再帰処理には終了条件が必要

正常に終了する再帰処理には、再帰呼び出しを止める条件と、その条件に到達するための仕組みが必要です。

```text
function f(n) {
    if n == 0 {
        return
    }

    f(n - 1)
}
```

`n == 0` が終了条件です。

これがないと自分自身を呼び続け、最終的にはコールスタックを使い切ってエラーになる可能性があります。

### 再帰呼び出しの前後で実行タイミングが違う

```text
function f(n) {
    if n == 0 {
        return
    }

    print(n)
    f(n - 1)
    print(n)
}
```

`f(3)` を実行すると、最初の `print(n)` は奥へ進むときに実行されます。

```text
3
2
1
```

再帰呼び出しの後ろにある `print(n)` は、戻ってくるときに実行されます。

```text
1
2
3
```

全体では次の順です。

```text
3
2
1
1
2
3
```

再帰呼び出しでは、呼び出し元へ戻るための情報がコールスタックに積まれます。スタックそのものは、[スタックとは？LIFO・計算途中の値・関数呼出しの仕組み](/fe/stack/)も合わせて確認すると理解しやすくなります。

公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)から確認できます。

## 科目Aでどう出る？

科目Aでは、再帰処理の定義や、終了条件・スタックとの関係を知識として問われることがあります。

次の対応を押さえます。

- 自分自身を呼び出す → **再帰**
- 処理を止める条件 → **終了条件**
- 呼び出し元へ戻る情報を保持する仕組み → **コールスタック**

特に、終了条件があっても、引数がその条件に到達しなければ再帰呼び出しは止まりません。

### 再帰呼出しと混同しやすい処理

<table class="study-comparison study-comparison--stack" role="table" aria-label="再帰呼出しと混同しやすい処理">
  <thead role="rowgroup">
    <tr role="row">
      <th id="recursion-comparison-term" scope="col" role="columnheader">処理</th>
      <th id="recursion-comparison-rule" scope="col" role="columnheader">判断のポイント</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="recursion-comparison-row-1" scope="row" role="rowheader" headers="recursion-comparison-term">再帰呼出し</th>
      <td role="cell" headers="recursion-comparison-row-1 recursion-comparison-rule"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>実行中の関数が自分自身を呼ぶ</td>
    </tr>
    <tr role="row">
      <th id="recursion-comparison-row-2" scope="row" role="rowheader" headers="recursion-comparison-term">反復処理</th>
      <td role="cell" headers="recursion-comparison-row-2 recursion-comparison-rule"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>ループなどで同じ処理を繰り返す</td>
    </tr>
    <tr role="row">
      <th id="recursion-comparison-row-3" scope="row" role="rowheader" headers="recursion-comparison-term">イベント駆動</th>
      <td role="cell" headers="recursion-comparison-row-3 recursion-comparison-rule"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>発生した事象に応じて処理する</td>
    </tr>
    <tr role="row">
      <th id="recursion-comparison-row-4" scope="row" role="rowheader" headers="recursion-comparison-term">再入可能</th>
      <td role="cell" headers="recursion-comparison-row-4 recursion-comparison-rule"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>実行中に別の処理から再度呼ばれても正しく動く</td>
    </tr>
    <tr role="row">
      <th id="recursion-comparison-row-5" scope="row" role="rowheader" headers="recursion-comparison-term">再使用可能</th>
      <td role="cell" headers="recursion-comparison-row-5 recursion-comparison-rule"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>実行後に再ロードなどの特別な準備なしで再び利用できる</td>
    </tr>
    <tr role="row">
      <th id="recursion-comparison-row-6" scope="row" role="rowheader" headers="recursion-comparison-term">ロールバック</th>
      <td role="cell" headers="recursion-comparison-row-6 recursion-comparison-rule"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>変更を取り消して以前の状態へ戻す</td>
    </tr>
  </tbody>
</table>

同じ関数を何度も使うだけでは再帰とは限りません。**関数の実行中に、その関数自身を呼ぶか**を確認しましょう。

再入可能・再帰的・再使用可能・再配置可能の違いは、[4語の比較表](/fe/reentrant-program/#program-properties-comparison)で整理できます。

### 確認問題

次のうち、直接の再帰呼出しに該当する処理はどれか。

- ア：関数 A が終了した後、呼び出し元が再び A を実行する。
- イ：関数 A の中でループを使い、同じ計算を繰り返す。
- ウ：関数 A が実行途中で関数 A を呼び出す。
- エ：関数 A が別の関数 B を呼び、B は A を呼ばずに終了する。

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

- ア：終了後の再使用であり、実行中の自己呼出しではありません。
- イ：ループによる反復処理です。
- ウ：実行中の関数が自分自身を呼び出しています。
- エ：別の関数への通常の呼び出しです。

</details>

## 科目Bでどう使う？

科目Bでは、再帰関数を読むときに**呼び出し回数ごとの状態をトレースする**ことが重要です。

### 手順1：終了条件を最初に探す

まず、どこで再帰が止まるかを確認します。

```text
if n == 0
    return
```

のような条件を先に見つけます。

### 手順2：再帰呼び出しの前後を分ける

```text
処理A
f(...)
処理B
```

なら、

- 処理A：行きで実行
- 処理B：戻りで実行

とメモします。

### 手順3：呼び出しごとの値を書き出す

例えば `f(3)`、`f(2)`、`f(1)` のように、引数や変数の値を1段ずつ書きます。

**操作で確認したい場合（別ページ）**

[再帰関数のトレース：1ステップずつ動かす再帰トレース](/fe/recursion-trace/#recursion-step-demo)を開くと、操作教材の説明へ直接移動します。`f(3)` を選び、「次のステップ →」で呼び出し元が待機する様子と戻る順番を確認しましょう。

### スタック操作と組み合わせる例

```text
function f() {
    if A is empty {
        return
    }

    Aからpopした値をCへpushする
    f()
    Cからpopした値をBへpushする
}
```

この場合、再帰呼び出しより前ではAからCへ値を移します。

```text
before recursion
A → C
```

Aが空になるまで奥へ進み、その後、戻るときにCからBへ値を移します。

```text
after recursion
C → B
```

初期状態を、末尾がスタックの先頭として次のようにします。

```text
A = [1, 2, 3]
B = [1, 2, 3]
C = [1, 2, 3]
```

奥へ進む間は、Aの末尾から `3 → 2 → 1` がCへ移動します。

```text
A = []
C = [1, 2, 3, 3, 2, 1]
```

その後、戻るときにCの末尾から `1 → 2 → 3` がBへ移ります。

```text
B = [1, 2, 3, 1, 2, 3]
```

ポイントは、**再帰呼び出しの後ろの処理を、すぐには実行しない**ことです。

[3つのスタックを再帰で移す操作教材（別ページ）](/fe/recursion-trace/#recursion-three-stacks-demo)では、A・B・Cの変化を1ステップずつ確認できます。

## よくある誤解・混同

### コードは上から下まで毎回そのまま実行される

再帰呼び出しに到達すると、その時点で現在の関数はいったん中断されます。

```text
処理A
f()
処理B
```

なら、`処理B` は呼び出した `f()` が終了して戻ってきてから実行されます。

### 再帰呼び出しの後ろの処理も「行き」で実行する

これは典型的なひっかけです。

- 再帰呼び出し前：行き
- 再帰呼び出し後：戻り

と分けてください。

### 再帰とスタックは関係ない

再帰呼び出しでは、呼び出し元へ戻るための情報がコールスタックに積まれます。

ただし試験問題では、内部実装を細かく考えるよりも、**どこまで進んで、どの順番で戻るか**を追うことが重要です。

## まとめ（試験直前用）

- 再帰 = **関数の中から自分自身を呼び出す**
- 必ず **終了条件** を確認する
- 再帰呼び出しより前 = **行きで実行**
- 再帰呼び出しより後 = **戻りで実行**
- 科目Bでは、呼び出し回数ごとに引数・変数・スタックの状態を書き出す

{% include fe_article_footer.html %}
