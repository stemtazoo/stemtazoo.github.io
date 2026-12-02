---
layout: page
title: ベイズの定理とは？条件付き確率の逆算と事後確率の求め方【基本情報技術者試験】
description: ベイズの定理を、新しい情報を条件に事前確率から事後確率を求め直す関係式として解説します。条件付き確率の向きと公式の意味を押さえ、製品検査の件数表から事後確率を計算します。科目Aで分母を取り違える誤りや、検出率と事後確率の混同を見抜く判断基準を整理します。
permalink: /fe/bayes-theorem/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/bayes-theorem.png
  width: 1200
  height: 630
  alt: "不良品への警報90個と良品への誤警報495個を合わせた585個が分母となり、警報後の不良品の確率は90÷585で約15.4%となる。"
tags: [fe, fe-technology, probability, statistics]
fe_section: テクノロジ系
fe_subsection: 基礎理論
fe_order: 125
date: 2026-10-04
last_modified_at: 2026-12-02
---

## まず結論

**ベイズの定理は、新しい情報を得たとき、その情報を条件として、ある事象が成り立つ確率を求め直すための関係式です。**

科目Aでは、条件付き確率の向きを入れ替えることと、観測した結果全体を分母にすることが重要です。

## 直感的な説明

何かを判断するとき、新しい情報が得られると、それまでの見積りが変わることがあります。ベイズの定理では、この変化を確率として計算します。

<div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px;margin:1rem 0;text-align:center;">
  <div style="flex:1 1 100px;padding:10px 6px;border:1px solid #3475b5;border-radius:8px;background:#e8f2fc;color:#164b80;"><strong>事前確率</strong><div>情報を得る前</div></div>
  <div aria-hidden="true" style="font-weight:bold;">→</div>
  <div style="flex:1 1 100px;padding:10px 6px;border:1px solid #818a96;border-radius:8px;background:#f0f1f4;color:#334155;"><strong>観測情報</strong><div>新しい証拠</div></div>
  <div aria-hidden="true" style="font-weight:bold;">→</div>
  <div style="flex:1 1 100px;padding:10px 6px;border:1px solid #188575;border-radius:8px;background:#e2f4ef;color:#11685c;"><strong>事後確率</strong><div>情報を得た後</div></div>
</div>

例えば、設備に異常がある可能性を考えているとき、警報が出たという情報が加わると、その可能性を見直せます。ただし、警報が別の理由でも出るなら、その可能性も考慮する必要があります。

**情報を得たからといって、確率が必ず上がるわけではありません。** 観測内容によって、上がることも下がることも、変わらないこともあります。

## 定義・仕組み

### 条件付き確率の向きを入れ替える公式

Aを知りたい事象（仮説）、Bを観測した事象（情報）とします。縦線の右側が条件です。

- $P(B\mid A)$：Aが成り立つときにBが成り立つ確率
- $P(A\mid B)$：Bが成り立つときにAが成り立つ確率

この二つは一般に異なります。ベイズの定理は、前者などから後者を求める関係式です。

$$
P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}
$$

ここでは $P(A)>0$、$P(B)>0$ とします。

| 記号 | 意味・役割 |
|---|---|
| $P(A)$ | 事前確率：情報を得る前の仮説の確率 |
| $P(B\mid A)$ | 尤度（ゆうど）：仮説Aの下で情報Bが得られる確率 |
| $P(B)$ | 観測した事象Bが成り立つ確率全体 |
| $P(A\mid B)$ | 事後確率：情報Bを条件とした仮説Aの確率 |

### なぜ条件の向きを変えられるのか

AとBが両方成り立つ確率（同時確率）は、どちらを条件として計算しても同じです。

$$
P(A\cap B)=P(A)P(B\mid A)
$$

$$
P(A\cap B)=P(B)P(A\mid B)
$$

右辺同士を等しいとおき、$P(B)$ で割るとベイズの定理になります。これは条件の向きを変える関係であり、AとBの時間順序や因果関係を表すものではありません。

計算では、**観測した事象Bが成り立つ全体を分母にし、その中でAも成り立つ割合を求める**と考えます。

基本的な記号の読み方は、[条件付き確率とは？](/fe/conditional-probability/)で確認できます。

### 具体例：製品検査の結果から確率を求める

ある工程の製品を検査するとします。製品は不良品か良品のいずれかで、確率は次のとおりです。

- 不良品である確率：1%
- 不良品に警報が出る確率：90%
- 良品に誤って警報が出る確率：5%

割合を理解しやすくするため、10,000個に換算して表を作ります。表の件数は確率から求めた説明用の値であり、実際に10,000個を調べたとき必ずこの件数になるという意味ではありません。

| 製品の状態 | 換算した総数 | 警報が出る | 警報が出ない |
|---|---:|---:|---:|
| 不良品 | 100個 | 90個 | 10個 |
| 良品 | 9,900個 | 495個 | 9,405個 |
| 合計 | 10,000個 | 585個 | 9,415個 |

不良品100個の90%が90個、良品9,900個の5%が495個です。

警報が出る585個のうち、不良品は90個なので、求める確率は次のとおりです。

<picture>
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/bayes-theorem.png"
       width="1200" height="630"
       alt="不良品への警報90個と良品への誤警報495個を合わせた585個が分母となり、警報後の不良品の確率は90÷585で約15.4%となる。"
       loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

**90 ÷ (90 + 495) = 90 ÷ 585 ≒ 15.4%**

**表の読み方：「警報が出た」という条件なので、警報が出る列の585個を分母にします。** 不良品全体の100個や、製品全体の10,000個ではありません。

検査結果を見る前の不良品の確率は1%でした。警報を知った後は約15.4%に上がりますが、不良品を検出する確率90%と同じにはなりません。

### 確率のまま計算する

ここではAを「不良品である」、Bを「警報が出る」とします。

警報が出る経路は、「不良品に警報」と「良品に誤警報」の二つです。不良品と良品は同時には成り立たず、全体を尽くしているので、この二つの確率を足します。

$
P(B)=0.01\times0.90+0.99\times0.05
$

$
=0.0585
$

したがって、ベイズの定理から次が求まります。

$
P(A\mid B)=\frac{0.90\times0.01}{0.0585}
\approx 0.154
$

件数表でも確率の式でも、**分母に同じ結果へ至るすべての経路を含める**点は共通です。

### 触って覚える：観測情報で確率を更新する

検出率を90%にしたまま、まず「事前確率（不良率）」を1%から10%に変えてみましょう。警報後の不良品の確率（事後確率）はどう変わるでしょうか。

<link rel="stylesheet" href="{{ '/assets/css/first-step-demos.css' | relative_url }}">
<div class="first-step-demo" data-fe-bayes hidden>
  <p style="margin-top:0;">製品10,000個に換算して計算します。</p>
  <fieldset>
    <legend>確率の設定</legend>
    <label for="fe-bayes-prior" style="display:flex;justify-content:space-between;margin:0;">事前確率（不良率）<output data-prior-value for="fe-bayes-prior">1%</output></label>
    <input id="fe-bayes-prior" data-prior type="range" min="1" max="99" step="1" value="1" style="width:100%;max-width:100%;min-height:44px;box-sizing:border-box;">
    <label for="fe-bayes-detection" style="display:flex;justify-content:space-between;margin:0;">不良品の検出率<output data-detection-value for="fe-bayes-detection">90%</output></label>
    <input id="fe-bayes-detection" data-detection type="range" min="0" max="100" step="1" value="90" style="width:100%;max-width:100%;min-height:44px;box-sizing:border-box;">
    <label for="fe-bayes-false" style="display:flex;justify-content:space-between;margin:0;">良品への誤警報率<output data-false-value for="fe-bayes-false">5%</output></label>
    <input id="fe-bayes-false" data-false type="range" min="0" max="100" step="1" value="5" style="width:100%;max-width:100%;min-height:44px;box-sizing:border-box;">
  </fieldset>
  <div style="padding:.65rem;border-radius:.5rem;background:#e2f4ef;color:#11665c;text-align:center;" role="status" aria-live="polite">
    <div>事後確率（警報後の不良率）</div>
    <strong data-posterior style="font-size:1.65em;">約15.4%</strong>
    <div data-change>事前確率 1% → 事後確率 15.4%</div>
  </div>
  <p style="font-weight:700;margin:.8rem 0 .3rem;">警報が出る二つの経路</p>
  <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.5rem;">
    <div style="background:#e8f2fc;color:#164d80;border:1px solid #3475b5;border-radius:.5rem;padding:.5rem;overflow-wrap:anywhere;">
      <strong>不良品への警報</strong><div data-true-calc>100 × 90%</div><strong data-true-count>90個</strong>
    </div>
    <div style="background:#e2f4ef;color:#11665c;border:1px solid #188575;border-radius:.5rem;padding:.5rem;overflow-wrap:anywhere;">
      <strong>良品への誤警報</strong><div data-false-calc>9,900 × 5%</div><strong data-false-count>495個</strong>
    </div>
  </div>
  <p style="margin:.6rem 0 .25rem;">警報の内訳（分母）</p>
  <div data-bar aria-hidden="true" style="display:flex;height:20px;border-radius:5px;overflow:hidden;border:1px solid #64748b;">
    <div data-bar-true style="width:15.384615%;background:#164d80;"></div>
    <div data-bar-false style="width:84.615385%;background:#188575;"></div>
  </div>
  <p data-total style="margin:.5rem 0;">警報の合計：90 + 495 = 585個</p>
  <p data-calculation style="font-weight:700;margin:.5rem 0;">90 ÷ 585 ≒ 15.4%</p>
  <p data-explanation style="margin:.5rem 0;">検出率90%は不良品を分母とする確率です。事後確率は警報全体を分母とします。</p>
  <div class="first-step-demo__actions"><button type="button" data-reset>初期値に戻す</button></div>
</div>
<noscript><p>不良率1%、検出率90%、誤警報率5%なら90÷585≒15.4%。不良率だけ10%に変えると900÷1,350≒66.7%になります。</p></noscript>
<script defer src="{{ '/assets/js/fe-bayes-visualizer.js' | relative_url }}"></script>

## 科目Aでどう出る？

### 計算を三つに分ける

1. 求める確率を言葉で書く。「警報が出た製品のうち、不良品である確率」など、条件を確定する。
2. 条件に当てはまる結果全体を求める。不良品への警報と、良品への誤警報を足す。
3. 求めたい側の件数・確率を、結果全体で割る。

件数表を作るときは、文章中の割合が**何に対する割合か**を先に対応させます。

| 問題文の情報 | 掛ける相手 | 求まる件数 |
|---|---|---:|
| 不良率1% | 全体10,000個 | 不良品100個 |
| 不良品の検出率90% | 不良品100個 | 不良品への警報90個 |
| 良品への誤警報率5% | 良品9,900個 | 良品への警報495個 |

90%と5%は分母となる集団が異なるので、そのまま足して警報率にはできません。各集団の件数に直してから、警報90個と495個を足します。

割合が複数出てきて混乱するときは、100個、1,000個、10,000個など、計算しやすい全体数に換算します。**全体数を何倍にしても、分子と分母が同じ倍率で増えるので、求める割合は変わりません。**

### 誤答は「どの分母を使ったか」で見分ける

| 計算 | 求めているもの |
|---|---|
| 90 ÷ 100 = 90% | 不良品という条件で警報が出る確率。条件が逆 |
| 90 ÷ 10,000 = 0.9% | 全体で、不良品かつ警報が出る確率 |
| 585 ÷ 10,000 = 5.85% | 全体で警報が出る確率 |
| 90 ÷ 585 ≒ 15.4% | 警報が出たという条件で不良品である確率 |

## どんな場面で使う？

製品の検査結果から不良品の可能性を見積もる場合や、障害の通知から故障箇所の可能性を調べる場合などに使います。

特定の故障で通知が出やすいとしても、ほかの原因でも同じ通知が出るなら、その可能性を含めて考えます。結果が一つ観測されたことと、原因が一つに確定したことを区別します。

## よくある誤解・混同

### 不良品を90%検出できるなら、警報後の不良率も90%？

条件の向きが異なるため、同じとは限りません。元の不良率と、良品に警報が出る確率も必要です。

### 不良品の検出率だけで計算できる？

通常はできません。結果全体の確率を求めるために、各状態の割合や、その状態で結果が出る確率などの情報が必要です。

### ベイズの定理では二つの事象を独立と仮定する？

独立は必須条件ではありません。この例では、不良品か良品かによって警報の確率が異なります。条件付き確率を使って計算するので、勝手に独立とみなしてはいけません。

### 事後確率を求めれば、原因や因果関係が確定する？

得られるのは、与えられた確率や仮定の下での条件付き確率です。原因を断定するものではなく、ベイズの定理そのものが因果関係を証明するわけでもありません。

なお、[仮説検定](/fe/hypothesis-testing/)で使うp値は、仮説の事後確率とは異なります。p値を「仮説が正しい確率」と読み替えないように注意します。

## 確認問題（科目A・オリジナル）

ある工程では、製品が不良品である確率は10%である。検査装置は、不良品の80%に警報を出し、良品の10%にも誤って警報を出す。警報が出た製品が不良品である確率に最も近いものはどれか。

- ア：8%
- イ：17%
- ウ：47%
- エ：80%

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

1,000個に換算すると、不良品100個のうち80個、良品900個のうち90個に警報が出ます。警報が出る全体は170個なので、80 ÷ 170 ≒ **47.1%**です。

- ア：0.10 × 0.80 = 8%は、不良品かつ警報が出る確率です。
- イ：8% + 9% = 17%は、警報が出る確率全体です。
- ウ：警報が出る全体に占める不良品の割合を求めているため適切です。
- エ：80%は、不良品という条件で警報が出る確率です。条件が逆です。

</details>

## 公式情報・参考リンク

- [IPA：基本情報技術者試験シラバス Ver.9.2](https://www.ipa.go.jp/shiken/syllabus/omgdg50000005kpe-att/syllabus_fe_ver9_2.pdf)
  - 基礎理論の確率・統計に関する学習範囲を確認できます。
- [東京都立大学・倉田和浩：確率統計 講義ノート「条件付き確率、事象の独立、ベイズの定理」](https://tmu-kurata.fpark.tmu.ac.jp/lectures/probability18/note2018-2.pdf)
  - 条件付き確率からベイズの定理を導く関係と、結果が生じる各経路の確率を足す考え方を確認できます。

## まとめ（試験直前用）

- **ベイズの定理は、新しい情報を条件に、事前確率から事後確率を求め直す関係式。**
- 事後確率 = 尤度 × 事前確率 ÷ 結果全体の確率。
- 「不良品なら警報」と「警報が出たら不良品」は条件が逆。
- 分母には、不良品への警報だけでなく、良品への誤警報も含める。
- 迷ったら全体を件数に換算し、結果に当てはまる列に絞って割合を求める。

{% include fe_article_footer.html %}
