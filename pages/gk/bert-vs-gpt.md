---
layout: page
title: BERTとGPTの違い【比較チートシート｜G検定対策】
description: "BERTとGPTはどちらもTransformer系ですが、BERTはEncoder型で前後の文脈を使いMLMで学習し、GPTはDecoder型で過去側の文脈から次トークンを予測します。「理解専用」「生成専用」と絶対視せず、構造と事前学習の目的からG検定の選択肢を切る判断基準を整理します。"
permalink: /gk/bert-vs-gpt/
tags: [gk, nlp, transformer, cheatsheet]
gk_section: ディープラーニングの応用例/自然言語処理/Transformer・言語モデル
gk_order: 5
last_modified_at: 2026-12-28
---

## まず結論

BERTとGPTは、どちらもTransformer系ですが、**構造と代表的な事前学習の方法が違います。**

<table class="study-comparison study-comparison--pair" id="bert-gpt-pair" role="table" aria-label="BERTとGPTの比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader">観点</th><th scope="col" role="columnheader" id="bert-gpt-pair-col-1">BERT</th><th scope="col" role="columnheader" id="bert-gpt-pair-col-2">GPT</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="bert-gpt-pair-row-1">基本構造</th>
      <td role="cell" headers="bert-gpt-pair-row-1 bert-gpt-pair-col-1"><span class="study-comparison__label" aria-hidden="true">BERT</span>Encoder型</td>
      <td role="cell" headers="bert-gpt-pair-row-1 bert-gpt-pair-col-2"><span class="study-comparison__label" aria-hidden="true">GPT</span>Decoder型</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="bert-gpt-pair-row-2">文脈</th>
      <td role="cell" headers="bert-gpt-pair-row-2 bert-gpt-pair-col-1"><span class="study-comparison__label" aria-hidden="true">BERT</span>前後を利用</td>
      <td role="cell" headers="bert-gpt-pair-row-2 bert-gpt-pair-col-2"><span class="study-comparison__label" aria-hidden="true">GPT</span>過去側を利用</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="bert-gpt-pair-row-3">代表的な学習</th>
      <td role="cell" headers="bert-gpt-pair-row-3 bert-gpt-pair-col-1"><span class="study-comparison__label" aria-hidden="true">BERT</span>MLM</td>
      <td role="cell" headers="bert-gpt-pair-row-3 bert-gpt-pair-col-2"><span class="study-comparison__label" aria-hidden="true">GPT</span>次トークン予測</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="bert-gpt-pair-row-4">代表的な用途</th>
      <td role="cell" headers="bert-gpt-pair-row-4 bert-gpt-pair-col-1"><span class="study-comparison__label" aria-hidden="true">BERT</span>分類・抽出など</td>
      <td role="cell" headers="bert-gpt-pair-row-4 bert-gpt-pair-col-2"><span class="study-comparison__label" aria-hidden="true">GPT</span>生成・補完など</td>
    </tr>
  </tbody>
</table>

G検定では、**理解か生成かという用途だけでなく、構造・学習目的を見る**のが安全です。

## 直感的な説明

BERTは、文中のある位置を理解するときに**前後の文脈をまとめて参照する**モデルです。

GPTは、**それまでの文脈から次のトークンを順に予測する**モデルです。

この違いが、MLMと自己回帰型の次トークン予測の違いにつながります。

## 定義・仕組み

### BERT

- Transformer Encoder型
- 文中の前後の文脈を利用
- 代表的な事前学習目的はMLM
- 原版BERTではNSPも使用

### GPT

- Transformer Decoder型
- 未来側を見ない因果的なAttentionを使用
- 次トークン予測で事前学習
- 自己回帰的に文章を生成できる

## いつ使う？（得意・不得意）

試験対策では次の代表的な役割で整理できます。

- 文書分類・固有表現抽出など → BERT系が代表例
- 文章生成・補完・対話など → GPT系が代表例

ただし、**BERT＝理解しかできない、GPT＝生成しかできない**と断定するのは避けます。現代のモデルでは用途が広がっているため、構造と学習方式を優先して判断します。

## G検定ひっかけポイント

- 「前後の文脈・MLM・Encoder」→ BERT
- 「自己回帰・次トークン予測・Decoder」→ GPT
- 「GPTはMLMが中心」→ 誤り
- 「BERTは左から右へ次の語を順に生成するモデル」→ 基本説明として誤り
- 「理解＝BERT、生成＝GPT」は代表用途の覚え方であり絶対ルールではない

## まとめ（試験直前用）

- BERT：Encoder型・前後の文脈・MLM
- GPT：Decoder型・因果的文脈・次トークン予測
- 用途だけでなく**構造と学習目的**を見る
- 「双方向 vs 自己回帰」で切り分ける

## 参考資料（原論文）

- [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding｜ACL Anthology](https://aclanthology.org/N19-1423/)
  - DevlinらによるBERTの原論文です。Transformer Encoderを使った双方向の文脈表現を学習します。
- [Improving Language Understanding by Generative Pre-Training｜OpenAI](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)
  - Radfordらによる初期GPTの原論文です。Transformer Decoder型の自己回帰言語モデルを事前学習し、下流タスクへ転移します。

{% include gk_article_footer.html %}
