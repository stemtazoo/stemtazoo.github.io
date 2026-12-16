---
layout: page
title: 隣接行列とは？行列からグラフの辺を読み取る方法【基本情報技術者試験】
description: 隣接行列を、行と列に対応する頂点同士の接続を0と1で表す行列として整理します。無向グラフで対称になる理由、自己ループ、辺の本数、有向グラフや隣接リストとの違いをFE科目A向けに解説します。
permalink: /fe/adjacency-matrix/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/adjacency-matrix.png
  width: 1200
  height: 630
  alt: "無向グラフの頂点間の接続と、対応する隣接行列の0と1を比較する図。"
tags: [fe, fe-technology, basic-theory, graph]
fe_section: テクノロジ系
fe_subsection: 基礎理論
fe_order: 120
date: 2026-08-05
last_modified_at: 2026-12-08
---

## まず結論

隣接行列とは、**頂点どうしを結ぶ辺があるかどうかを、0と1で表した行列**です。

<picture>
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/adjacency-matrix.png"
       width="1200" height="630"
       alt="無向グラフの頂点間の接続と、対応する隣接行列の0と1を比較する図。"
       loading="lazy"
       decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

第i行・第j列の値は、次のように読みます。

```text
1 → 頂点ViとVjを結ぶ辺がある
0 → 頂点ViとVjを結ぶ辺がない
```

基本情報技術者試験では、次の手順で読むと安定します。

```text
1の位置を確認する
↓
頂点の組として書き出す
↓
図の接続関係と照合する
```

一番大切なのは、**図の形ではなく、どの頂点同士が直接つながっているかを見ること**です。

## 直感的な説明

隣接行列は、グラフの「接続チェック表」です。

例えば、4つの頂点があるとします。

```text
V1、V2、V3、V4
```

V1とV2がつながっているなら、行列のV1行・V2列を1にします。

```text
A12 = 1
```

つながっていなければ0です。

```text
A12 = 0
```

無向グラフでは、V1とV2がつながることと、V2とV1がつながることは同じです。

```text
A12 = A21
```

そのため、行列は主対角線をはさんで左右対称になります。

<link rel="stylesheet" href="{{ '/assets/css/fe-visualizer.css' | relative_url }}">

<style>
/* Keep the matrix and graph side by side only when the demo itself has room.
   Preserve a single 5-column semantic table at every viewport width. */
[data-fe-adj-demo] .fe-adj-demo__stage {
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 19rem), 1fr));
}
[data-fe-adj-demo] .fe-adj-demo__stage > div { min-width: 0; }
.fe-learning-demo[data-fe-adj-demo] table.fe-adj-demo__matrix {
  display: table;
  table-layout: fixed;
  width: 100%;
  max-width: 100%;
  min-width: 0;
  white-space: normal;
  overflow-x: visible;
}
.fe-learning-demo[data-fe-adj-demo] .fe-adj-demo__matrix th,
.fe-learning-demo[data-fe-adj-demo] .fe-adj-demo__matrix td {
  box-sizing: border-box;
  padding: 2px;
  white-space: normal;
}
[data-fe-adj-demo] .fe-adj-demo__matrix button {
  box-sizing: border-box;
  width: 100%;
  min-width: 0;
  min-height: 44px;
  padding: 0;
}
[data-fe-adj-demo] .fe-adj-demo__matrix button:focus-visible {
  outline: 2px solid #0b6fae;
  outline-offset: -2px;
}
</style>

<div class="fe-learning-demo" data-fe-adj-demo>
  <p class="fe-learning-demo__title">触って確認：行列の0/1とグラフの辺を対応させる</p>
  <p class="fe-learning-demo__lead">行列の0/1を押すと、対応するグラフの辺が消えたり現れたりします。</p>

  <div class="fe-adj-demo__stage">
    <div>
      <table class="fe-adj-demo__matrix" aria-label="4頂点の隣接行列">
        <tr><th></th><th>V1</th><th>V2</th><th>V3</th><th>V4</th></tr>
        <tr><th>V1</th><td class="is-diagonal">0</td><td><button type="button" data-adj-edge="12">1</button></td><td><button type="button" data-adj-edge="13">1</button></td><td><button type="button" data-adj-edge="14">0</button></td></tr>
        <tr><th>V2</th><td><button type="button" data-adj-edge="12">1</button></td><td class="is-diagonal">0</td><td><button type="button" data-adj-edge="23">0</button></td><td><button type="button" data-adj-edge="24">1</button></td></tr>
        <tr><th>V3</th><td><button type="button" data-adj-edge="13">1</button></td><td><button type="button" data-adj-edge="23">0</button></td><td class="is-diagonal">0</td><td><button type="button" data-adj-edge="34">1</button></td></tr>
        <tr><th>V4</th><td><button type="button" data-adj-edge="14">0</button></td><td><button type="button" data-adj-edge="24">1</button></td><td><button type="button" data-adj-edge="34">1</button></td><td class="is-diagonal">0</td></tr>
      </table>
    </div>

    <div class="fe-adj-demo__graph" aria-label="隣接行列に対応する無向グラフ">
      <svg viewBox="0 0 100 100" aria-hidden="true">
        <line class="fe-adj-demo__edge" data-graph-edge="12" x1="18" y1="20" x2="82" y2="20"></line>
        <line class="fe-adj-demo__edge" data-graph-edge="13" x1="18" y1="20" x2="18" y2="80"></line>
        <line class="fe-adj-demo__edge is-off" data-graph-edge="14" x1="18" y1="20" x2="82" y2="80"></line>
        <line class="fe-adj-demo__edge is-off" data-graph-edge="23" x1="82" y1="20" x2="18" y2="80"></line>
        <line class="fe-adj-demo__edge" data-graph-edge="24" x1="82" y1="20" x2="82" y2="80"></line>
        <line class="fe-adj-demo__edge" data-graph-edge="34" x1="18" y1="80" x2="82" y2="80"></line>
      </svg>
      <span class="fe-adj-demo__node n1">V1</span>
      <span class="fe-adj-demo__node n2">V2</span>
      <span class="fe-adj-demo__node n3">V3</span>
      <span class="fe-adj-demo__node n4">V4</span>
    </div>
  </div>

  <p class="fe-adj-demo__status" data-adj-status><strong>現在の辺：</strong> V1―V2、V1―V3、V2―V4、V3―V4</p>
  <div class="fe-learning-demo__controls">
    <button type="button" class="fe-learning-demo__button" data-adj-reset>最初の状態に戻す</button>
  </div>
  <p class="fe-learning-demo__hint">見るポイント：無向グラフではA12とA21が同時に変わります。1本の辺を行列では対称な2か所で表します。</p>
</div>

<script src="{{ '/assets/js/fe-visualizer.js' | relative_url }}" defer></script>

## 定義・仕組み

頂点がn個あるグラフでは、隣接行列はn行n列になります。

<table class="study-comparison study-comparison--stack" role="table" aria-label="隣接行列の項目と意味">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="fe-adj-definition-c0">項目</th><th scope="col" role="columnheader" id="fe-adj-definition-c1">意味</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="fe-adj-definition-r0" headers="fe-adj-definition-c0">行</th><td role="cell" headers="fe-adj-definition-r0 fe-adj-definition-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>出発側または確認元の頂点</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="fe-adj-definition-r1" headers="fe-adj-definition-c0">列</th><td role="cell" headers="fe-adj-definition-r1 fe-adj-definition-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>到着側または確認先の頂点</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="fe-adj-definition-r2" headers="fe-adj-definition-c0">1</th><td role="cell" headers="fe-adj-definition-r2 fe-adj-definition-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>辺がある</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="fe-adj-definition-r3" headers="fe-adj-definition-c0">0</th><td role="cell" headers="fe-adj-definition-r3 fe-adj-definition-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>辺がない</td></tr>
  </tbody>
</table>

例えば、次の行列を考えます。

```text
    V1 V2 V3 V4
V1   0  1  1  0
V2   1  0  0  1
V3   1  0  0  1
V4   0  1  1  0
```

この行列から、次の辺が読み取れます。

```text
V1―V2
V1―V3
V2―V4
V3―V4
```

### 上三角部分だけを見る

無向グラフでは、同じ辺が行列内に2回現れます。

```text
A12 = 1
A21 = 1
```

これは2本の辺ではなく、V1とV2を結ぶ1本の辺です。

重複を避けるには、主対角線より上側だけを見ると分かりやすいです。

```text
V1-V2
V1-V3
V1-V4
V2-V3
V2-V4
V3-V4
```

この6か所だけを確認すれば、4頂点の無向グラフを読み取れます。

### 対角成分

主対角線は、同じ頂点どうしの接続を表します。

```text
A11、A22、A33、A44
```

対角成分が1なら、その頂点には自己ループがあります。

```text
対角成分が1 → 自己ループあり
対角成分が0 → 自己ループなし
```

このテーマは、基本情報技術者試験の「基礎理論」に関係します。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)から確認できます。

## 科目Aでどう出る？

科目Aでは、隣接行列から対応するグラフを選ぶ問題や、辺の本数を求める問題が出ます。

### 行列から図を選ぶ問題

次の順番で読みます。

```text
1. 行列が対称か確認する
2. 上三角部分だけを見る
3. 1の位置を頂点の組として書く
4. 選択肢の図と照合する
```

例えば、次のように短くメモします。

```text
12
13
24
34
```

これは次の意味です。

```text
12 → V1―V2
13 → V1―V3
24 → V2―V4
34 → V3―V4
```

### 辺の本数を求める問題

このページの0と1で表す無向グラフでは、頂点AとBの間の辺は「A行・B列」と「B行・A列」に1回ずつ現れます。一方、AからAへの自己ループは対角成分に1回だけ現れます。

対角以外の1の個数を $N$、対角成分の1の個数を $L$ とすると、辺の本数は次の式で求められます。

$$
\text{辺の本数}=\frac{N}{2}+L
$$

例えば、対角以外の1が6個、対角成分の1が1個なら、$6/2+1=4$ 本です。自己ループがなければ $L=0$ なので、行列全体の1の個数を2で割れます。

上三角の対角より上だけを数えると、異なる頂点を結ぶ辺を1回ずつ数えられます。自己ループがある場合は、対角成分の1をその数に足します。

### 図の形ではなく接続を見る

同じ接続関係でも、頂点の配置を変えると見た目は大きく変わります。

```text
線が斜め
線が縦
頂点の位置が違う
```

これらは判断材料ではありません。

見るべきなのは、次の一点です。

> どの頂点とどの頂点が直接つながっているか。

## どんな場面で使う？

隣接行列は、頂点間の接続関係を表す場面で使います。

代表例は次のとおりです。

- コンピュータネットワークの接続関係
- 駅や道路の接続関係
- 人間関係やSNSのつながり
- Webページ間のリンク
- 部品や工程の依存関係
- 配送経路や経路探索

接続の有無を行列で表せるため、コンピュータで処理しやすいのが特徴です。

### 有向グラフとの違い

辺に向きがある有向グラフでは、行列は必ずしも対称になりません。

```text
V1 → V2 がある
V2 → V1 はない
```

この場合、

```text
A12 = 1
A21 = 0
```

となります。

無向グラフか有向グラフかで、行列の読み方が変わる点に注意します。

### 隣接リストとの違い

隣接リストは、各頂点について、直接つながっている頂点だけを列挙する方法です。

```text
V1：V2、V3
V2：V1、V4
V3：V1、V4
V4：V2、V3
```

<table class="study-comparison study-comparison--stack" role="table" aria-label="隣接行列と隣接リストの特徴">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="fe-adj-representation-c0">表現</th><th scope="col" role="columnheader" id="fe-adj-representation-c1">特徴</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="fe-adj-representation-r0" headers="fe-adj-representation-c0">隣接行列</th><td role="cell" headers="fe-adj-representation-r0 fe-adj-representation-c1"><span class="study-comparison__label" aria-hidden="true">特徴</span>接続の有無をすぐ確認しやすい</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="fe-adj-representation-r1" headers="fe-adj-representation-c0">隣接リスト</th><td role="cell" headers="fe-adj-representation-r1 fe-adj-representation-c1"><span class="study-comparison__label" aria-hidden="true">特徴</span>辺が少ないグラフで記憶効率がよい</td></tr>
  </tbody>
</table>

FE試験では、まず両者の表現方法の違いを理解しておけば十分です。

## よくある誤解・混同

### 1を頂点番号として読む

行列中の1は頂点番号ではありません。

```text
1 → 辺がある
0 → 辺がない
```

という意味です。

### A12とA21を別の辺として数える

無向グラフでは、A12とA21は同じ1本の辺を表します。

```text
A12 = 1
A21 = 1
→ V1―V2という1本の辺
```

### 図の形が似ているものを選ぶ

頂点の位置や線の角度は重要ではありません。

```text
図の形
≠
接続関係
```

頂点番号どうしの接続だけを確認します。

### 対称なら必ず完全グラフである

対称であることは、無向グラフであることを表すだけです。

すべての頂点同士がつながっているとは限りません。

完全グラフでは、対角成分以外がすべて1になります。

### 対角成分を無視する

対角成分は自己ループの有無を表します。

問題によっては、対角成分が辺の本数に関係します。

## 確認問題（基本情報技術者試験対策）

次の無向グラフの隣接行列で、1になっている組が `12、13、24、34` である。存在する辺の組合せとして正しいものはどれか。

- ア. V1―V4、V2―V3
- イ. V1―V2、V1―V3、V2―V4、V3―V4
- ウ. V1―V2、V1―V4、V2―V3、V3―V4
- エ. V1―V3、V1―V4、V2―V3、V2―V4

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

`12、13、24、34` は、それぞれ次の辺を表します。

```text
12 → V1―V2
13 → V1―V3
24 → V2―V4
34 → V3―V4
```

したがって、正しい組合せはイです。

</details>

## まとめ（試験直前用）

- 隣接行列は、頂点どうしを結ぶ辺の有無を0と1で表す
- 第i行・第j列が1なら、ViとVjを結ぶ辺がある
- 無向グラフでは行列が対称になる
- 無向グラフは上三角部分だけを見ると重複を避けられる
- 対角成分が1なら自己ループがある
- 図の形ではなく、頂点番号どうしの接続を見る
- 有向グラフでは行列が対称とは限らない
- 辺の本数は、自己ループがなければ上三角部分の1を数える

{% include fe_article_footer.html %}
