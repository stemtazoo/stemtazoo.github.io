---
layout: page
title: Elman Networkとは？隠れ状態をContextへ戻すRNN【G検定対策】
description: "Elman Networkの隠れ状態を、時刻1・2・3の入力とContextの対応表で追います。前時刻のhを使って現在のhを作り、次時刻へコピーする流れを確認し、Contextを出力や独立した特徴抽出層と取り違えないようにします。"
permalink: /gk/elman-network/
tags: [gk, rnn]
gk_section: ディープラーニングの要素技術/リカレントニューラルネットワーク (RNN)
gk_order: 11
last_modified_at: 2026-12-15
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/elman-network.png
  width: 1200
  height: 630
  alt: "Elman Networkでは入力とContextの前回の隠れ状態から隠れ層を計算し、その状態を次時刻のContextへコピーする。出力層からは帰還しない。"
---

## まず結論

**Elman Network**は、前時刻の隠れ層の活性をContext Unitへコピーし、現在の入力と一緒に次の隠れ状態を計算する初期RNNです。

ここでは、**隠れ状態が時刻ごとにどう引き継がれるか**を追います。出力側を戻すJordanとの見分け方は、[JordanとElmanの比較](/gk/jordan-vs-elman/)で横並びに確認できます。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/elman-network.png" width="1200" height="630" alt="Elman Networkでは入力とContextの前回の隠れ状態から隠れ層を計算し、その状態を次時刻のContextへコピーする。出力層からは帰還しない。" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

1語ずつ文章を読むとき、前の語までの理解を覚えながら次の語を読みます。ElmanのContextは、その「前回までの内部状態」を次へ渡すメモです。

メモに入れるのは予測結果そのものではなく、**隠れ層で作った内部表現**です。

## 定義・仕組み

入力を `x`、隠れ状態を `h` とすると、現在の入力と1つ前の隠れ状態から、新しい隠れ状態を作ります。

| 時刻 | 今回の入力 | Contextが保持する値 | 新しく作る状態 |
| --- | --- | --- | --- |
| 1 | x₁ | 初期状態h₀ | x₁とh₀からh₁を計算 |
| 2 | x₂ | 前回のh₁ | x₂とh₁からh₂を計算 |
| 3 | x₃ | 前回のh₂ | x₃とh₂からh₃を計算 |

処理のたびに、**新しい隠れ状態を次の時刻のContextへコピー**します。Contextは過去の状態をすべて別々に並べる場所ではありません。前回の内部表現を現在の計算へ使います。

コピーする結合と、Contextを使って次の隠れ状態を計算する学習可能な結合も区別します。Context自体を独立した特徴抽出層として覚えないようにします。

## いつ使う？（得意・不得意）

系列を順に処理し、前回の内部表現を利用するRNNの基本を学ぶ教材になります。現在の実務モデルを選ぶための性能比較ではなく、再帰構造を理解する入口です。

単純RNNでは勾配消失・爆発が問題になりやすく、長期依存を扱う工夫は[LSTM](/gk/lstm/)や[GRU](/gk/gru/)で確認できます。

## G検定ひっかけポイント

- 「出力側の情報を状態へ戻す」なら、[Jordan Network](/gk/jordan-network/)の説明です。
- Contextが持つのは前時刻の**隠れ層の活性**です。
- 時刻2の計算に使うContextはh₁であり、これから計算するh₂ではありません。
- Contextへのコピーがあることと、LSTMのようなゲート付き記憶を持つことは別です。

## まとめ（試験直前用）

- Elmanは前回の**隠れ状態**を使う
- 現在の入力とContextから新しい隠れ状態を計算する
- 新しい隠れ状態を次時刻へ引き継ぐ
- 判断語は**hidden → context**

## 参考資料

- Elman, J. L. (1990), [Finding Structure in Time](https://doi.org/10.1207/S15516709COG1402_1)

{% include gk_article_footer.html %}
