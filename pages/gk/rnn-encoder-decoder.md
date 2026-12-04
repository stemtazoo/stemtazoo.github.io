---
layout: page
title: RNN Encoder-Decoder（Seq2Seq）とは？固定長ベクトルとAttention【G検定】
description: "RNN Encoder-Decoder（Seq2Seq）を、Encoderが入力系列を表現へ変換し、Decoderが出力系列を生成する系列変換モデルとして整理します。初期モデルの固定長ベクトルがボトルネックになり、Attentionで入力各位置を参照するようになった流れを確認します。"
permalink: /gk/rnn-encoder-decoder/
tags: [gk, rnn, nlp]
gk_section: ディープラーニングの要素技術/リカレントニューラルネットワーク (RNN)
gk_order: 7
last_modified_at: 2026-12-04
---

## まず結論

**RNN Encoder-Decoder（Seq2Seq）**は、

- Encoder：入力系列を読み取る
- Decoder：条件付けられた出力系列を生成する

という2つの系列モデルを組み合わせる構造です。

初期のSeq2Seqでは、入力系列を**固定次元のベクトル**へまとめてDecoderへ渡しました。

Encoder-Decoderは、入力を表現へ変換する側と、その表現から出力を作る側を組み合わせる構造の総称です。この記事では、そのうち**RNNで系列を別の系列へ変換する構造**を扱います。Encoder-Decoder一般がRNNやSeq2Seqだけを意味するわけではありません。

## 直感的な説明

機械翻訳なら、

> 日本語を最後まで読んで表現へまとめる → その表現から英語を1語ずつ生成する

イメージです。

入力と出力の長さが同じである必要はありません。

### 機械翻訳の3方式は何を使う？

「駅まで歩きます」を英語に訳す場面で、訳を決める手掛かりを比べます。

| 方式 | この文を訳すときに使う手掛かり |
| --- | --- |
| ルールベース機械翻訳 | 辞書で「駅」「歩く」などの訳語を引き、日本語から英語へ語順を組み替える規則を適用する |
| 統計的機械翻訳 | 対訳コーパスから「駅まで」に対応する表現などの確率を推定し、典型的な方式では訳文の自然さも使って候補を採点する |
| ニューラル機械翻訳 | 代表的な教師あり方式では対訳文でニューラルネットワークを学習し、入力文の表現と生成済みの語を使って、次の語を予測する |

たとえば日本語で省略された主語を英訳で補うとき、ルールベース方式ではそれを扱う規則、統計的方式では対訳や英語の文から推定した候補のスコアが手掛かりになります。ニューラル方式のRNN Encoder-Decoderでは、入力文をEncoderが表現にし、その表現を条件にDecoderが文を生成します。

**辞書と規則、対訳から推定した翻訳スコア、ニューラルネットワークによる系列生成**のどれが訳を決める中心かを見ると区別できます。

## 定義・仕組み

### Encoder

入力系列を順番に処理し、文脈を表す内部表現へ変換します。

### Decoder

Encoderの表現を条件として、出力系列を1ステップずつ生成します。

初期のRNN Encoder-Decoderでは、入力を**1つの固定長ベクトルへ圧縮**することがボトルネックになりました。

EncoderやDecoderのRNNには、[LSTM](/gk/lstm/)や[GRU](/gk/gru/)が使われます。入力系列と出力系列は、同じ長さである必要はありません。

### Attentionへの発展

Attention付きEncoder-Decoderでは、Decoderが出力の各時刻で**Encoder側の複数の状態を重み付きで参照**できます。

そのため、すべてを1つの固定長ベクトルへ押し込む必要がなくなります。

## いつ使う？（得意・不得意）

代表例は、

- 機械翻訳
- 要約
- 音声認識
- 系列→系列変換

です。

初期RNN Seq2Seqでは長い系列や逐次計算が課題になり、AttentionやTransformerへ発展しました。

## G検定ひっかけポイント

### Seq2Seq＝Attention？

❌ Seq2Seqは必ずAttentionを使う  
⭕ **初期Seq2Seqは固定長表現で、Attentionは後から導入された拡張**

### Seq2Seq＝Transformer？

❌ RNN Encoder-Decoderの別名  
⭕ **Transformerも系列変換に使えるが、再帰を使わない別アーキテクチャ**

### Encoder-Decoderは画像には使わない？

誤りです。たとえば[U-Net](/gk/u-net/)にもEncoderとDecoderがあります。画像の構造と、この記事で扱うRNNの系列変換を分けて考えます。

時系列データを使うだけでSeq2Seqと決まるわけでもありません。過去のデータから1つの値を予測する場合と、出力系列を生成する場合では目的が異なります。翻訳という用途名だけで、必ずRNNを使うとも判断しません。

### Teacher Forcing

学習時に正解トークンを次のDecoder入力へ使う[Teacher Forcing](/gk/teacher-forcing/)は、Seq2Seqの構造そのものとは別概念です。

## まとめ（試験直前用）

- Seq2Seq＝**系列→系列**
- EncoderとDecoder
- 初期型は固定長ベクトル
- Attentionで入力各位置を参照可能
- TransformerはRNNなしの別構造
- 機械翻訳の方式は、**訳語と語順を決める仕組み**で区別する
- Teacher Forcingは学習時の工夫

## 参考資料

- [The Mathematics of Statistical Machine Translation: Parameter Estimation｜ACL Anthology](https://aclanthology.org/J93-2003/)
  - 対訳から翻訳の確率モデルを推定する統計的機械翻訳の代表的な論文です。
- [Learning Phrase Representations using RNN Encoder-Decoder｜arXiv](https://arxiv.org/abs/1406.1078)
- [Sequence to Sequence Learning with Neural Networks｜arXiv](https://arxiv.org/abs/1409.3215)

{% include gk_article_footer.html %}
