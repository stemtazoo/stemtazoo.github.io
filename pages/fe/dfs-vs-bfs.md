---
layout: page
title: 深さ優先探索と幅優先探索の違いとは？探索順序とスタック・キュー【基本情報技術者試験】
description: 深さ優先探索（DFS）と幅優先探索（BFS）を、同じ木の探索順序で比較します。深く進んで戻るDFSと、浅い層から調べるBFSをスタック・キューの取り出し順につなげて整理。最短経路を求められる条件、訪問済みの管理、隣接頂点の順序による違いを押さえ、科目Aの選択肢を判断します。
permalink: /fe/dfs-vs-bfs/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/dfs-vs-bfs.png
  width: 1200
  height: 630
  alt: "同じ木を左から探索したときの初回訪問順を比較する図。DFSはA、B、D、G、E、C、Fの順、BFSはA、B、C、D、E、F、Gの順。"
tags: [fe, fe-technology, algorithm, data-structure]
fe_section: テクノロジ系
fe_subsection: アルゴリズムとプログラミング
fe_order: 45
date: 2026-10-04
last_modified_at: 2026-12-03
---

## まず結論

**深さ優先探索（DFS）は、一つの経路を深く進み、先へ進めなくなったら戻って別の経路を調べます。幅優先探索（BFS）は、開始点から辺をたどる回数が少ない頂点から順に調べます。**

<picture>
  <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/dfs-vs-bfs-mobile.png" width="1024" height="1536">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/dfs-vs-bfs.png"
       width="1200" height="630"
       alt="同じ木を左から探索したときの初回訪問順を比較する図。DFSはA、B、D、G、E、C、Fの順、BFSはA、B、C、D、E、F、Gの順。"
       loading="lazy"
       decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

科目Aでは、次の対応が判断の手掛かりです。

> **深さ優先＝深く進んで戻る＝スタック・再帰。幅優先＝浅い層から順に＝キュー。**

このページでは、二つの探索の順序と性質を比較します。データの出し入れ自体は、[スタックとキューの違い](/fe/stack-vs-queue/)で確認できます。

## 直感的な説明

分かれ道のある迷路で、まず一つの道を進み続け、行き止まりなら直前の分かれ道へ戻るのが深さ優先探索のイメージです。

一方、入口から1歩で行ける場所を調べ、その次に2歩で行ける場所、3歩で行ける場所を調べるのが幅優先探索です。

ここでいう「近い」は、基本的には**辺をたどる回数が少ないこと**です。移動時間や料金が小さいことと同じとは限りません。

## 定義・仕組み

### 同じ木で探索順序を比べる

点を**頂点（ノード）**、点を結ぶ線を**辺**と呼びます。頂点と辺で関係を表すものがグラフで、木はその一種です。

**探索順序を比較するための条件**

- **開始点**：頂点A
- **移動先**：線で結ばれた頂点
- **分岐の優先順**：未訪問の子を**図の左から**調べる
- **順序の記録**：頂点を**初めて訪れた時点**で記録する

この共通条件でDFSとBFSの訪問順序を比べます。

```text
        A
       / \
      B   C
     / \   \
    D   E   F
   /
  G
```

Aの子はBとC、Bの子はDとE、Cの子はF、Dの子はGです。これ以外の辺はありません。

<table class="study-prose-table" id="dfs-bfs-visit-order" role="table" aria-label="DFSとBFSの初回訪問順序">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="dfs-bfs-visit-order-col-1">方法</th><th scope="col" role="columnheader" id="dfs-bfs-visit-order-col-2">初めて訪れる順序</th><th scope="col" role="columnheader" id="dfs-bfs-visit-order-col-3">読み方</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="dfs-bfs-visit-order-row-1">深さ優先探索</th>
      <td role="cell" headers="dfs-bfs-visit-order-row-1 dfs-bfs-visit-order-col-2">A → B → D → G → E → C → F</td>
      <td role="cell" headers="dfs-bfs-visit-order-row-1 dfs-bfs-visit-order-col-3">B側を深くたどり、戻って未訪問の枝へ進む</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dfs-bfs-visit-order-row-2">幅優先探索</th>
      <td role="cell" headers="dfs-bfs-visit-order-row-2 dfs-bfs-visit-order-col-2">A → B → C → D → E → F → G</td>
      <td role="cell" headers="dfs-bfs-visit-order-row-2 dfs-bfs-visit-order-col-3">Aからの辺の数が0、1、2、3の層の順に調べる</td>
    </tr>
  </tbody>
</table>

**見るポイント：DFSはCより先にGへ進みます。BFSはGより先に、浅い層のC・E・Fを調べます。**

DFSでGの次にEが記録されるとき、実際にはGからD、Bへ戻ってからEへ進みます。DやBは既に訪れているので、この記録には再び書きません。

### 深さ優先探索とスタック

深さ優先探索では、最近通った分かれ道へ戻るための情報を保持します。この動きには、最後に入れたものを先に取り出す**スタック（LIFO）**が適しています。

再帰で実装する場合も、途中の呼出し情報がスタックに保持されます。再帰は、処理の中から自分自身を呼び出す方法です。

なお、未処理の子をまとめてスタックに積む実装で左側から取り出したい場合は、右側から積む必要があります。**積む順序と取り出す順序は逆**になるためです。

### 幅優先探索とキュー

幅優先探索では、先に見つけた頂点から順に処理します。そのため、先に入れたものを先に取り出す**キュー（FIFO）**を使います。

上の木で、キューの左端を取り出し側として、先頭の頂点を取り出した後、その未訪問の子を左から末尾に追加すると、次のようになります。

<table class="study-trace-table" id="bfs-queue-trace" aria-label="幅優先探索のキュー操作">
  <thead>
    <tr><th scope="col" id="bfs-queue-trace-operation">操作</th><th scope="col" id="bfs-queue-trace-state">操作後のキュー（左が先頭）</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row" id="bfs-queue-trace-row-1">最初にAを入れる</th><td headers="bfs-queue-trace-row-1 bfs-queue-trace-state">A</td></tr>
    <tr><th scope="row" id="bfs-queue-trace-row-2">Aを取り出し、B・Cを追加</th><td headers="bfs-queue-trace-row-2 bfs-queue-trace-state">B、C</td></tr>
    <tr><th scope="row" id="bfs-queue-trace-row-3">Bを取り出し、D・Eを追加</th><td headers="bfs-queue-trace-row-3 bfs-queue-trace-state">C、D、E</td></tr>
    <tr><th scope="row" id="bfs-queue-trace-row-4">Cを取り出し、Fを追加</th><td headers="bfs-queue-trace-row-4 bfs-queue-trace-state">D、E、F</td></tr>
    <tr><th scope="row" id="bfs-queue-trace-row-5">Dを取り出し、Gを追加</th><td headers="bfs-queue-trace-row-5 bfs-queue-trace-state">E、F、G</td></tr>
    <tr><th scope="row" id="bfs-queue-trace-row-6">Eを取り出す</th><td headers="bfs-queue-trace-row-6 bfs-queue-trace-state">F、G</td></tr>
    <tr><th scope="row" id="bfs-queue-trace-row-7">Fを取り出す</th><td headers="bfs-queue-trace-row-7 bfs-queue-trace-state">G</td></tr>
    <tr><th scope="row" id="bfs-queue-trace-row-8">Gを取り出す</th><td headers="bfs-queue-trace-row-8 bfs-queue-trace-state">空</td></tr>
  </tbody>
</table>

Gが追加されても、既に待っているE・Fが先に処理されます。この順番待ちによって、浅い層を先に調べられます。

### グラフでは訪問済みを管理する

一般のグラフには、同じ頂点へ戻る経路や、複数の道から同じ頂点に到達する経路があります。訪問済みを管理せずに進むと、同じ頂点を何度も調べたり、循環し続けたりするおそれがあります。

幅優先探索では、通常、**キューへ追加する時点で発見済みとして記録**し、同じ頂点を重複して追加しないようにします。深さ優先探索でも、既に訪れた頂点への再訪を避けます。

## 科目Aでどう出る？

### 探索方法と性質を対応付ける

<table class="study-comparison study-comparison--pair" id="dfs-bfs-pair" role="table" aria-label="深さ優先探索と幅優先探索の比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader">観点</th><th scope="col" role="columnheader" id="dfs-bfs-pair-col-1">深さ優先探索（DFS）</th><th scope="col" role="columnheader" id="dfs-bfs-pair-col-2">幅優先探索（BFS）</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="dfs-bfs-pair-row-1">進み方</th>
      <td role="cell" headers="dfs-bfs-pair-row-1 dfs-bfs-pair-col-1"><span class="study-comparison__label" aria-hidden="true">深さ優先探索（DFS）</span>一つの経路を深く進み、戻る</td>
      <td role="cell" headers="dfs-bfs-pair-row-1 dfs-bfs-pair-col-2"><span class="study-comparison__label" aria-hidden="true">幅優先探索（BFS）</span>開始点から浅い層の順に進む</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dfs-bfs-pair-row-2">主なデータ構造</th>
      <td role="cell" headers="dfs-bfs-pair-row-2 dfs-bfs-pair-col-1"><span class="study-comparison__label" aria-hidden="true">深さ優先探索（DFS）</span>スタック、または再帰の呼出しスタック</td>
      <td role="cell" headers="dfs-bfs-pair-row-2 dfs-bfs-pair-col-2"><span class="study-comparison__label" aria-hidden="true">幅優先探索（BFS）</span>キュー</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dfs-bfs-pair-row-3">最初に見つけた経路</th>
      <td role="cell" headers="dfs-bfs-pair-row-3 dfs-bfs-pair-col-1"><span class="study-comparison__label" aria-hidden="true">深さ優先探索（DFS）</span>最短とは限らない</td>
      <td role="cell" headers="dfs-bfs-pair-row-3 dfs-bfs-pair-col-2"><span class="study-comparison__label" aria-hidden="true">幅優先探索（BFS）</span>重みなしのグラフでは辺の数が最小の経路になる</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="dfs-bfs-pair-row-4">保持する情報の特徴</th>
      <td role="cell" headers="dfs-bfs-pair-row-4 dfs-bfs-pair-col-1"><span class="study-comparison__label" aria-hidden="true">深さ優先探索（DFS）</span>戻るための情報などを保持する</td>
      <td role="cell" headers="dfs-bfs-pair-row-4 dfs-bfs-pair-col-2"><span class="study-comparison__label" aria-hidden="true">幅優先探索（BFS）</span>未処理の同じ層や次の層の候補を保持する</td>
    </tr>
  </tbody>
</table>

幅優先探索で最短経路そのものを取り出すには、各頂点をどの頂点から発見したかも記録しておきます。探索順序を並べただけでは、目的地への経路にはなりません。

### 「最短」の条件を確認する

幅優先探索は、重みなしのグラフで**辺の数が最小の経路**を求められます。すべての辺のコストが同じ正の値なら、辺の数が最小であることは合計コストが最小であることにも対応します。

しかし、Aから目的地Tへ直接進む辺が10分、AからXを経由してTへ進む二つの辺がそれぞれ1分なら、1本の経路より2本の経路の方が短時間です。

**辺の数が少ない経路と、重みの合計が小さい経路を混同しない**ようにします。

## どんな場面で使う？

深さ優先探索は、経路や組合せを一つずつ試し、途中で戻って別の候補を調べる処理の基礎になります。

幅優先探索は、すべての移動を1手として扱う問題で、目的の状態までの最小手数を調べる場合などに使えます。どちらも、ある頂点から到達できる範囲を調べる方法として利用できます。

## よくある誤解・混同

### DFSやBFSなら、探索順序は一つに決まる？

開始点と、隣接する頂点を調べる順序によって変わります。このページは左から調べると指定しています。設問で文字順や番号順などが指定されていたら、その順序に従います。

### 深さ優先探索は、必ず親を先に出力する？

深さ優先でたどることと、頂点をいつ出力するかは別です。このページは初めて訪れたときに記録していますが、子を調べ終わってから記録する方法もあります。設問では、探索の進み方と記録のタイミングを確認します。

根を記録する時点による先行順・中間順・後行順の違いは、[二分木の走査](/fe/binary-tree-traversal/)で、同じ木を使って比較しています。

### 幅優先探索は、常に深さ優先探索より多くのメモリを使う？

枝分かれが多い木では、幅優先探索の待ち候補が多くなる傾向があります。ただし、必要なメモリはグラフの形や実装、訪問済みの管理方法にも依存するため、「常に」とは断定できません。

### 二分探索は幅優先探索の別名？

[二分探索](/fe/binary-search/)は、整列済みのデータから候補範囲を半分ずつ絞る方法です。木やグラフを浅い層から調べる幅優先探索とは異なります。

## 確認問題（科目A・オリジナル）

次の木をAから探索する。複数の未訪問の子があれば左から調べ、各頂点を初めて訪れた順に記録する。深さ優先探索と幅優先探索の組合せとして、適切なものはどれか。

```text
      A
     / \
    B   C
   /     \
  D       E
```

- ア：深さ優先はA・B・C・D・E、幅優先はA・B・D・C・E
- イ：深さ優先はA・B・D・C・E、幅優先はA・B・C・D・E
- ウ：深さ優先も幅優先もA・B・D・C・E
- エ：深さ優先はD・B・E・C・A、幅優先はA・B・C・D・E

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- ア：二つの探索順序が逆です。
- イ：深さ優先はBからDへ進んでからC側へ移ります。幅優先はAの子B・Cを調べてからD・Eへ進みます。
- ウ：幅優先では、Dより浅い層にあるCを先に訪れます。
- エ：D・B・E・C・Aは、子を調べ終わってから親を記録する場合の並びです。「初めて訪れた順」という条件に合いません。

</details>

## 公式情報・参考リンク

- [IPA：基本情報技術者試験シラバス Ver.9.2](https://www.ipa.go.jp/shiken/syllabus/omgdg50000005kpe-att/syllabus_fe_ver9_2.pdf)
  - アルゴリズムとプログラミングの、探索やデータ構造に関する学習範囲を確認できます。
- [NIST：depth-first search](https://xlinux.nist.gov/dads/HTML/depthfirst.html)
  - 深さ優先探索の進み方と、頂点を記録するタイミングとの違いを確認できます。
- [NIST：breadth-first search](https://xlinux.nist.gov/dads/HTML/breadthfirst.html)
  - 幅優先探索とキュー、木の層ごとの探索との関係を確認できます。

## まとめ（試験直前用）

- **DFSは深く進んで戻る。BFSは開始点から浅い層の順に調べる。**
- DFSはスタック・再帰、BFSはキューと対応する。
- BFSが求める最短は、重みなしなら辺の数の最小。異なる重みの合計最小とは限らない。
- 探索順序は、開始点・隣接頂点の順序・記録のタイミングを確認する。
- 循環のあるグラフでは、訪問済みを管理して重複した探索を防ぐ。

{% include fe_article_footer.html %}
