---
layout: page
title: Q学習（オフポリシー強化学習）とは？G検定対策
description: "Q学習（Q-learning）は、次状態で取り得る行動の最大Q値を使って行動価値を更新するオフポリシー型のTD学習です。次に実際に選んだ行動のQ値を使うSARSAと更新目標を比較します。学習率・割引率やε-greedy探索の役割を理解し、操作教材でQ値の更新の違いを確かめます。"
permalink: /gk/q-learning/
tags: [gk, reinforcement_learning]
gk_section: 機械学習の概要/代表的な手法/強化学習/価値ベース・TD学習
gk_order: 2
last_modified_at: 2026-12-26
---

## まず結論

* **Q学習（Q-learning）**は、**次状態で取りうる行動のうち最大のQ値を使って、現在のQ値を更新するオフポリシー型のTD学習手法**です。
* G検定では、SARSAとの違いを**「次に実際に選んだ行動を使うか、最大Q値を使うか」**で切り分けます。

## 直感的な説明

Q学習は、実際には探索のために別の行動を選ぶことがあっても、更新するときは

> 次の状態で最も価値が高い行動を取ったらどうなるか

を基準に学びます。

つまり、**行動を集める方策と、更新の基準にする方策が異なってよい**ため、オフポリシーと呼ばれます。

## 定義・仕組み

Q学習では、状態と行動の組み合わせの価値であるQ値を学びます。

概念的には、

`現在のQ値 ← 現在のQ値 + 学習率 × [報酬 + 割引率 × 次状態の最大Q値 − 現在のQ値]`

という形で更新します。

ポイントは、次状態で**実際にどの行動を選ぶかとは別に、最大のQ値を更新目標に使う**ことです。

探索にはε-greedyなどを使えます。探索中にランダム行動を取っても、更新目標は最大Q値を使えます。

### 操作して確認：Q学習とSARSAの違い

現在のQ値を2、学習率を0.5、割引率を0.9として比較します。Q学習は次状態の**最大Q値**、SARSAは**実際に選んだ次行動のQ値**を使います。

<link rel="stylesheet" href="{{ '/assets/css/gk-interactive-pilot.css' | relative_url }}">
<div class="gk-pilot" data-gk-qlearning>
<div class="gk-pilot-controls"><label>報酬 r <input class="gk-demo-number" type="number" data-reward value="1" step="1"></label><label>次行動AのQ値 <input class="gk-demo-number" type="number" data-nextA value="8" step="1"></label><label>次行動BのQ値 <input class="gk-demo-number" type="number" data-nextB value="3" step="1"></label><label>実際に選んだ次行動 <select data-chosen><option value="0">A</option><option value="1" selected>B</option></select></label><label>学習率 α <input class="gk-demo-number" type="number" data-alpha value="0.5" min="0" max="1" step="0.1"></label><label>割引率 γ <input class="gk-demo-number" type="number" data-gamma value="0.9" min="0" max="1" step="0.1"></label></div>
<p class="gk-demo-output" data-result aria-live="polite">Q学習とSARSAの更新後のQ値を比較します。</p>
<p class="gk-pilot-note">両者の更新式は「現在のQ値 + α ×（目標値 − 現在のQ値）」。次状態の値をどう選ぶかが違います。</p>
</div>
<script defer src="{{ '/assets/js/gk-qlearning-demo.js' | relative_url }}"></script>

## いつ使う？（得意・不得意）

### 向いている場面

- 行動価値Qを学びたい
- 環境モデルを使わずに学習したい
- オフポリシー学習の基本を理解したい

### 注意点

- 大きな状態空間では表形式Qテーブルが扱いにくい
- その場合はDQNなど、関数近似を使う方法につながる
- 探索方法や学習率などで学習の挙動が変わる

## G検定ひっかけポイント

### Q学習とSARSA

- **Q学習**：次状態の最大Q値を使う → オフポリシー
- **SARSA**：次に実際に選んだ行動のQ値を使う → オンポリシー

### Q学習とDQN

- Q学習：Q値を学ぶ考え方・アルゴリズム
- DQN：Q値をニューラルネットワークで近似する深層強化学習手法

### 判断基準

- 「max Q(s', a)」→ Q学習
- 「次に実際に選んだ行動」→ SARSA
- 「ニューラルネットでQ値を近似」→ DQN

## まとめ（試験直前用）

- Q学習はオフポリシー型TD学習
- 行動価値Qを学ぶ
- 次状態の最大Q値で更新する
- 探索方策と更新目標は分けて考えられる
- SARSAとの違いは「最大Qか、実際の次行動か」

## 参考資料（原論文）

- [Q-learning｜Machine Learning](https://doi.org/10.1007/BF00992698)
  - Watkins・Dayan（1992）によるQ-learningの代表的な原論文です。行動価値Q(s,a)を反復更新し、最適行動価値へ収束する条件を示しています。

{% include gk_article_footer.html %}
