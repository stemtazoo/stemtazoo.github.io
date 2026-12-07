---
layout: page
title: 音声認識まとめ｜CTC・Encoder-Decoder・Transformer【G検定】
description: "音声認識を、音声から文字へ変換するASR、フレーム単位の正解位置を不要にするCTC、系列変換を行うEncoder-Decoder、RNN・Transformerなどのモデル構造、音声生成を行うWaveNetに分けて整理します。話者識別・話者照合と文字起こしの違いも、入力と出力から確認できます。"
permalink: /gk/speech-recognition-cheatsheet/
tags: [gk, speech, cheatsheet]
gk_section: ディープラーニングの応用例/音声処理/音声認識・系列モデル
gk_order: 3
last_modified_at: 2026-12-07
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/speech-recognition-cheatsheet.png"
  width: 1200
  height: 630
  alt: "音声認識のASR、系列対応を扱うCTC、系列モデルのRNN・Transformerと音声生成のWaveNetの役割を整理した図"
---

## まず結論

音声分野は、**「認識」「対応付け」「モデル構造」「生成」**を分けると整理できます。

- 音声 → 文字：**音声認識（ASR）**
- フレームと文字の位置合わせを学習：**CTC**
- 系列を別の系列へ変換：**Encoder-Decoder**
- 系列を処理するモデル構造：**RNN / LSTM / GRU / Transformer / Conformer など**
- 音声波形を生成：**WaveNet**

G検定では、**音声に使われる技術だからといって、すべてを音声認識モデルとみなさない**ことが重要です。

<figure class="gk-eyecatch" style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/speech-recognition-cheatsheet-mobile.png" width="1122" height="1402">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/speech-recognition-cheatsheet.png" width="1200" height="630" alt="ASRは音声を文字へ変換し、CTCは系列の対応付けを扱う。RNNやTransformerはモデル構造、WaveNetは音声生成の技術であることを示す図" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
  <figcaption style="margin-top:8px;font-size:0.88em;line-height:1.5;color:#526171;">CTCは対応付けの仕組み、RNNやTransformerはモデル構造です。G検定では役割の違いで整理しましょう。</figcaption>
</figure>

## 直感的な説明

音声認識には複数の役割があります。

1. 音声から特徴を取り出す
2. 時間方向の関係をモデル化する
3. 音声フレームと文字列の対応を扱う
4. 最終的な文字列を出力する

そのため、CTCとRNNは同じ種類の用語ではありません。

- **RNN / Transformer** → モデル構造
- **CTC** → 学習・出力系列の対応付けに使う目的関数・仕組み

と切り分けます。

## 定義・仕組み

### 音声認識（ASR）

Automatic Speech Recognition は、**音声を文字列へ変換するタスク**です。

### 話者識別・話者照合・文字起こしの違い

同じ「会議を始めます」という録音から何を知りたいかで、使う技術が変わります。

- **話者識別（Speaker Identification）**は「登録された候補のうち誰の声か」を調べます。録音を複数人の登録情報と比べ、「話者B」のように候補を出します。
- **話者照合（Speaker Verification）**は「申し出た本人の声か」を調べます。B本人と確認したい場合は、録音をBの登録情報と比べ、一致するかを判定します。[声紋による本人認証](/sg/biometric-authentication/)はこの用途の例です。
- **文字起こし（ASR）**は「何を話したか」を調べ、録音から「会議を始めます」という文字列を出します。

試験では、**候補から誰かを選ぶか、指定された1人と照合するか、発話内容を文字にするか**を見ます。

### RNN / LSTM / GRU

系列を順に処理し、過去の情報を内部状態へ反映するモデルです。音声認識で広く使われてきましたが、**音声認識がRNNに限定されるわけではありません**。

現在はTransformerやConformerなども利用されます。

### [CTC（Connectionist Temporal Classification）](/gk/ctc/)

CTCは、入力系列より短いラベル系列を学習するときに、**各音声フレームへ正解文字を割り当てた教師ラベルを用意しなくても学習できる**仕組みです。

blank記号や重複を含む複数の対応経路をまとめて扱います。

したがって、

- ❌「アラインメントを一切扱わない」
- ⭕「フレーム単位の正解アラインメントを事前に与えなくてよい」

と整理します。

### Encoder-Decoder

入力系列をEncoderで表現し、Decoderが出力系列を生成する構造です。音声認識や翻訳などの系列変換に使われます。

### 音声合成（TTS）

**音声合成**の一つである**テキスト読み上げ（Text-to-Speech、TTS）**は、入力された文字列から読み上げ音声を作ります。例えば「次は松山です」という案内文から、読み方や区切りを決め、音声波形を生成します。読み上げでは、地名の読み方や数字の読み分けが聞き取りやすさに関わります。

### 音声の感情分析

**音声の感情分析**では、声の高さ・強さ・話す速さなどを手掛かりに、発話に表れた感情を推定します。同じ「大丈夫です」でも、話し方によってモデルが異なるラベルを出すことがあります。話者ごとの声の特徴や録音時の雑音でも推定は変わるため、結果は人が状況を確認するための参考にします。[テキストの感情分析](/gk/sentiment-analysis/)は、文字列に表れた評価や感情を手掛かりにします。

### WaveNet

音声波形を自己回帰的にモデル化する生成モデルとして提案された手法です。

**WaveNet＝音声認識そのもの**ではなく、代表的には音声生成側の用語として切り分けます。

## いつ使う？（得意・不得意）

| 用途 | 入力 → 出力 | 実際に使うときの注意点 |
|---|---|---|
| 会議の文字起こし（ASR） | 録音 → 発話内容の文字列 | 雑音や同時発話があると誤認識が起きるため、議事録を確認する |
| 駅の案内放送（TTS） | 案内文 → 読み上げ音声 | 地名や列車名の読み方を確認する |
| 電話窓口の本人確認（話者照合） | 通話音声と本人の登録情報 → 一致するかの判定 | 誤って別人を受け入れる場合もあるため、別の確認方法も用意する |

試験で方式を選ぶときは、入力と、最後に得たい出力に注目します。

| 問題文の中心 | 疑う用語 |
|---|---|
| 音声を文字へ変換 | ASR |
| フレーム単位の正解位置なしで系列ラベルを学習 | CTC |
| 入力系列から別の系列を生成 | Encoder-Decoder |
| 内部状態で系列を順に処理 | RNN系 |
| Attention中心で系列関係を扱う | Transformer系 |
| 波形を生成 | WaveNet |

CNNもスペクトログラムなどの音声表現へ使われることがあります。**「画像で有名なCNNだから音声には使わない」とは判断しません。**

## G検定ひっかけポイント

- ❌「音声認識の基本構造は必ずRNN」→ **Transformer系などもある**
- ❌「CTCはアラインメントを扱わない」→ **正解のフレーム位置を事前に与えず、可能な対応をまとめて扱う**
- ❌「CNNは画像専用なので音声には使えない」→ **音声表現にも利用できる**
- ❌「WaveNetが出たら音声認識」→ **代表的には音声生成**
- ❌「CTCとEncoder-Decoderは同じ構造」→ **役割・仕組みが異なる**

## まとめ（試験直前用）

- ASR → **音声から文字**、TTS → **文字から読み上げ音声**
- 音声の感情分析 → **声の特徴から感情を推定**
- 話者識別 → **誰の声か**、話者照合 → **指定された本人の声か**
- CTC → **フレーム単位の正解位置を不要にして系列対応を扱う**
- RNN / Transformer等 → **モデル構造**
- Encoder-Decoder → **系列変換の構造**
- WaveNet → **音声生成**
- **用途名ではなく、何を担当する技術かで切る**

## 参考資料

- [ANSI/NIST-ITL 1-2025（6.11 Voice Data Record）｜NIST](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.500-290e4.pdf#page=265)
  - 発話内容を解釈する音声認識と、誰が話しているかを調べる話者認識の違いを確認できます。

- [Speech Synthesis Markup Language (SSML) Version 1.1｜W3C](https://www.w3.org/TR/speech-synthesis/)
  - 文字入力を読み上げるときの発音や区切りの扱いを確認できます。
- [Emotional speech recognition: Resources, features, and methods](https://doi.org/10.1016/j.specom.2006.04.003)
  - 音声の感情推定に使われる声の高さ・強さ・話速などの特徴を整理したレビューです。

{% include gk_article_footer.html %}
