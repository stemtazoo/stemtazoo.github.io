---
layout: page
title: Q学習と方策勾配法の違いとは？【G検定超重要対比】
description: "Q学習と方策勾配法の違いを、何を直接学ぶかという観点から整理します。Q値を学ぶ価値ベースと、方策を直接最適化する方策勾配法を比較し、Actor-CriticやPPOとの関係も確認できます。"
permalink: /gk/q-learning-vs-policy-gradient/
tags: [gk, reinforcement_learning, neural_network]
gk_section: 機械学習の概要/代表的な手法/強化学習
gk_order: 11
last_modified_at: 2026-12-16
image:
  path: "https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/q-learning-vs-policy-gradient.png"
  width: 1200
  height: 630
  alt: "同じ行動A・B・Cについて、Q学習は行動価値Qを学び、方策勾配法は行動を選ぶ確率を直接学ぶことを棒グラフで比較した図"
---

## まず結論
**Q学習は「行動価値関数Q」を学ぶ手法**、  
**方策勾配法は「方策」を直接最適化する手法**です。  
G検定では、**何を直接更新しているか**を見ると切り分けやすくなります。

<figure class="gk-eyecatch" style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/q-learning-vs-policy-gradient.png" width="1200" height="630" alt="同じ行動A・B・Cについて、Q学習は行動価値Qを学び、方策勾配法は行動を選ぶ確率を直接学ぶことを棒グラフで比較した図" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明
- **Q学習** →「この行動はどれくらい得か？」を数値で学ぶ
- **方策勾配法** →「この状況で、どの行動をどれくらい選ぶか」を直接学ぶ

つまり、

- Q学習＝**価値を学んで行動を決める**
- 方策勾配＝**行動の選び方そのものを学ぶ**

## 定義・仕組み
### Q学習
- 行動価値関数 **Q(s, a)** を学習
- 次状態の最大Q値を更新目標に使う
- 価値ベース手法

### 方策勾配法
- 方策 $\pi(a\mid s)$ を直接最適化
- 期待収益が大きくなる方向へ方策パラメータを更新
- 確率的方策や連続行動も扱いやすい

代表的なREINFORCEは基本的な方策勾配法です。PPOも方策最適化を行う手法で、Actor-Critic系の考え方を組み合わせる実装が一般的です。

## いつ使う？（得意・不得意）
### Q学習
- 表形式では離散的で比較的小さな状態・行動空間に向く
- 大規模状態空間ではDQNなど関数近似へ拡張される

### 方策勾配法
- 方策を直接表現したい
- 連続行動を扱いたい
- 確率的な行動選択を学びたい

注意点として、基本的な方策勾配法は推定分散が大きくなりやすく、Actor-CriticやPPOなどでは安定化の工夫を入れます。

## G検定ひっかけポイント
- ❌ PPOはQ学習の改良版
- ❌ Q学習は方策を直接更新する
- ❌ 方策勾配法では価値関数を一切使えない

最後の選択肢は誤りです。Actor-Criticでは、**方策を直接更新しつつCriticの価値推定を利用**します。

### 判断基準
- 「Q値を更新」→ Q学習
- 「方策を直接最適化」→ 方策勾配法
- 「Actor＋Critic」→ Actor-Critic
- 「clipで方策更新を制限」→ PPO

## まとめ（試験直前用）
- Q学習＝行動価値Qを学ぶ
- 方策勾配法＝方策を直接学ぶ
- REINFORCEは基本的な方策勾配法
- Actor-Criticは方策＋価値
- PPOは方策更新を安定化する代表手法

{% include gk_article_footer.html %}
