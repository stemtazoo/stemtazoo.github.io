---
layout: page
title: 共起頻度・支持度・信頼度・リフト値の違いとは？【DS検定】
description: "共起頻度・支持度（Support）・信頼度（Confidence）・リフト値（Lift）は、アソシエーション分析でXとYの関係を評価する指標です。回数・割合・条件付き確率・基準確率との比較という役割の違いを整理し、DS検定で選択肢を切る判断基準を確認します。"
permalink: /ds/association-metrics/
categories: [data-science]
tags: [ds, modeling]
ds_area: datascience
ds_section: modeling
prev: /ds/association-analysis/
next: /ds/market-basket-analysis/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/association-metrics.png
  width: 1200
  height: 630
  alt: "共起頻度は一緒に起きた回数、支持度は全体に占める割合、信頼度は条件付き確率、リフト値は基準と比べて何倍かを示す図"
last_modified_at: 2027-01-01
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

共起頻度・支持度・信頼度・リフト値は、**アソシエーション分析で「XとYがどのように一緒に起こるか」を評価する指標**です。

<table class="study-comparison study-comparison--stack" role="table" aria-label="4つの指標の違い">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="ds-association-metrics-definition-c0">指標</th><th role="columnheader" scope="col" id="ds-association-metrics-definition-c1">見ているもの</th><th role="columnheader" scope="col" id="ds-association-metrics-definition-c2">判断キーワード</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-association-metrics-definition-r0" headers="ds-association-metrics-definition-c0">共起頻度</th>
      <td role="cell" headers="ds-association-metrics-definition-r0 ds-association-metrics-definition-c1"><span class="study-comparison__label" aria-hidden="true">見ているもの</span>XとYが同時に起きた件数</td>
      <td role="cell" headers="ds-association-metrics-definition-r0 ds-association-metrics-definition-c2"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>回数</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-association-metrics-definition-r1" headers="ds-association-metrics-definition-c0">支持度</th>
      <td role="cell" headers="ds-association-metrics-definition-r1 ds-association-metrics-definition-c1"><span class="study-comparison__label" aria-hidden="true">見ているもの</span>全取引のうちXとYが同時に起きた割合</td>
      <td role="cell" headers="ds-association-metrics-definition-r1 ds-association-metrics-definition-c2"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>全体に占める割合</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-association-metrics-definition-r2" headers="ds-association-metrics-definition-c0">信頼度</th>
      <td role="cell" headers="ds-association-metrics-definition-r2 ds-association-metrics-definition-c1"><span class="study-comparison__label" aria-hidden="true">見ているもの</span>Xが起きた取引のうちYも起きた割合</td>
      <td role="cell" headers="ds-association-metrics-definition-r2 ds-association-metrics-definition-c2"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>条件付き確率</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-association-metrics-definition-r3" headers="ds-association-metrics-definition-c0">リフト値</th>
      <td role="cell" headers="ds-association-metrics-definition-r3 ds-association-metrics-definition-c1"><span class="study-comparison__label" aria-hidden="true">見ているもの</span>信頼度をYの通常の発生確率と比較した倍率</td>
      <td role="cell" headers="ds-association-metrics-definition-r3 ds-association-metrics-definition-c2"><span class="study-comparison__label" aria-hidden="true">判断キーワード</span>1との比較</td>
    </tr>
  </tbody>
</table>

DS検定では、**「回数・全体に占める割合・条件付き確率・基準との比較」のどれを聞いているか**で切り分けます。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/association-metrics.png" alt="共起頻度は一緒に起きた回数、支持度は全体に占める割合、信頼度は条件付き確率、リフト値は基準と比べて何倍かを示す図" width="1200" height="630" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

スーパーで「パンと牛乳は一緒に買われやすいか」を考えます。

1回の会計を1取引とした、架空の100取引のデータです。

- 全取引：100件
- パン（X）を買った取引：40件
- 牛乳（Y）を買った取引：60件
- パンと牛乳の両方を買った取引：30件

同じデータについて、次の4つの質問に答えるのがそれぞれの指標です。

- **共起頻度**：パンと牛乳を両方買った取引は何件か。
- **支持度**：100件の取引全体のうち、両方を買った取引はどれくらいか。
- **信頼度**：パンを買った40件のうち、牛乳も買った取引はどれくらいか。
- **リフト値**：パンを買った取引では、取引全体と比べて牛乳が何倍買われやすいか。

共起頻度・支持度・信頼度では、両方を買った30件が共通の出発点です。**何を分母にするか**で指標の意味が変わります。

## 定義・仕組み

パン（X）→ 牛乳（Y）の関連ルールを、上の100取引で計算します。$P(X)$ はパンを買った取引の割合、$P(Y)$ は牛乳を買った取引の割合、$P(X\cap Y)$ は両方を買った取引の割合です。

### 共起頻度

X と Y が**同じ取引で起きた回数**です。

この例ではパンと牛乳を両方買った取引が **30件**なので、共起頻度は30です。

絶対数なので、データ量が多いほど大きくなりやすい点に注意します。

### 支持度（Support）

X と Y が**全取引のうち同時に起きる割合**です。

$$
\mathrm{Support}=P(X\cap Y)
$$

$$
\frac{30}{100}=0.30=30\%
$$

分母は全取引100件です。支持度が30%なら、全体の30%でその組合せが出現しています。

### 信頼度（Confidence）

X が起きた取引のうち、Y も起きる割合です。

$$
\mathrm{Confidence}=P(Y\mid X)
$$

$$
\frac{30}{40}=0.75=75\%
$$

分母はパンを買った40件です。パンを買った取引の75%で牛乳も買われています。

信頼度には方向があります。逆方向（牛乳 → パン）では分母が60件になり、30 ÷ 60 = 50%です。

### リフト値（Lift）

信頼度を、**Yがもともと起きる確率**と比較した指標です。

まず牛乳の通常の購入割合は60 ÷ 100 = 60%です。

$$
\mathrm{Lift}=\frac{P(Y\mid X)}{P(Y)}
$$

$$
\frac{0.75}{0.60}=1.25
$$

パンを買った取引では、全取引における牛乳の購入割合の1.25倍になっています。リフト値には単位がなく、百分率ではなく倍率として読みます。

また、次の式で表せるため、XとYを入れ替えてもリフト値は同じです（どちらの発生割合も0でない場合）。

$$
\mathrm{Lift}=
\frac{P(X\cap Y)}{P(X)P(Y)}
$$

<table class="study-comparison study-comparison--stack" role="table" aria-label="リフト値の読み方">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="ds-association-metrics-lift-c0">リフト値</th><th role="columnheader" scope="col" id="ds-association-metrics-lift-c1">基本的な読み方</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-association-metrics-lift-r0" headers="ds-association-metrics-lift-c0">1</th>
      <td role="cell" headers="ds-association-metrics-lift-r0 ds-association-metrics-lift-c1"><span class="study-comparison__label" aria-hidden="true">基本的な読み方</span>独立の場合と同じ割合で共起している</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-association-metrics-lift-r1" headers="ds-association-metrics-lift-c0">1より大きい</th>
      <td role="cell" headers="ds-association-metrics-lift-r1 ds-association-metrics-lift-c1"><span class="study-comparison__label" aria-hidden="true">基本的な読み方</span>独立の場合より共起しやすい</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-association-metrics-lift-r2" headers="ds-association-metrics-lift-c0">1より小さい</th>
      <td role="cell" headers="ds-association-metrics-lift-r2 ds-association-metrics-lift-c1"><span class="study-comparison__label" aria-hidden="true">基本的な読み方</span>独立の場合より共起しにくい</td>
    </tr>
  </tbody>
</table>

リフト値が1より大きくても、**統計的に有意であることや、XがYを引き起こすことの証明ではありません**。

なお、Xの発生件数が0なら信頼度は定義できません。XまたはYの発生件数が0ならリフト値も定義できません。

### 信頼度が同じでもリフト値は変わる

全100取引、パン40件、両方30件を固定して、牛乳の購入件数だけが異なる3つのデータを比べます。どのケースでも信頼度は75%です。

- 牛乳50件：通常50% → リフト値 75 ÷ 50 = **1.5**
- 牛乳75件：通常75% → リフト値 75 ÷ 75 = **1**
- 牛乳90件：通常90% → リフト値 75 ÷ 90 ≒ **0.83**

牛乳がもともと90%の取引で買われるなら、パンを買った場合の75%は通常より低い割合です。

**信頼度75%という数字だけでは、一緒に買われやすいかどうかを判断できません。** リフト値では、Yの通常の発生割合と比較します。

## どんな場面で使う？

代表例はマーケットバスケット分析やレコメンドです。

- ビール → おつまみ
- スマホ → ケース
- カレー → 福神漬

例えば、商品配置や推薦の候補を検討するときは、共起頻度や支持度でデータ量・出現頻度を確認し、信頼度で条件付きの割合、リフト値で通常の発生割合と比べた関連を確認します。少数の取引から得た高いリフト値だけで施策を決めないことも大切です。

分析手法全体は[アソシエーション分析](/ds/association-analysis/)、購買データへの応用は[マーケットバスケット分析](/ds/market-basket-analysis/)で学べます。本記事は4指標の計算と解釈に焦点を当てています。

## よくある誤解・混同

### ❌ 共起回数が多い = 強い関係

よく売れる商品は、多くの商品と共起しやすくなります。**回数だけでは関係の強さを判断できません。**

### ❌ 信頼度が高い = 必ず強いルール

Y自体が非常によく起こる場合、信頼度は高くなりやすいです。そこで、Yの通常確率と比べる**リフト値**を確認します。

### ❌ X → Y と Y → X の信頼度は必ず同じ

信頼度は条件付き確率なので、方向を逆にすると分母が変わり、一般に値も変わります。一方、共起頻度、支持度、リフト値（定義できる場合）は方向を入れ替えても同じです。

### ❌ リフト値が高い = 因果関係がある

リフト値は観測されたデータでの関連を示す指標です。商品の推薦によって売上がその倍率で増えることを保証するものではありません。

## まとめ（試験直前用）

- **共起頻度**：同時に起きた回数
- **支持度**：共起回数 ÷ 全取引数
- **信頼度**：共起回数 ÷ Xが起きた取引数
- **リフト値**：信頼度 ÷ Yの通常の発生割合
- **信頼度は方向によって一般に変わる。リフト値は1を基準に判断する。**

## 確認問題（DS検定対策）

全200取引のうちXを買った取引が80件、Yを買った取引が100件、両方を買った取引が40件だった。X → Yの支持度・信頼度・リフト値の組合せとして適切なものはどれか。

- ア：支持度20%、信頼度40%、リフト値0.8
- イ：支持度20%、信頼度50%、リフト値1
- ウ：支持度50%、信頼度20%、リフト値0.4
- エ：支持度50%、信頼度50%、リフト値2

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- 支持度：40 ÷ 200 = 20%
- 信頼度：40 ÷ 80 = 50%
- リフト値：50% ÷ (100 ÷ 200) = 1

アは信頼度の分母がYの件数になっています。ウ・エは支持度の分母が全取引数になっていません。

リフト値1なので、観測データでは独立とした場合と同じ割合で共起しています。

</details>

## 公式情報・参考リンク

- [Agrawal, Imieliński & Swami｜Mining Association Rules between Sets of Items in Large Databases](https://doi.org/10.1145/170036.170072)
  - アソシエーションルールの問題設定を示した代表的な原典です。支持度や信頼度を理解する背景資料として有用です。
- [Agrawal & Srikant｜Fast Algorithms for Mining Association Rules in Large Databases](https://www.vldb.org/conf/1994/P487.PDF)
  - 支持度と信頼度のしきい値を用いてルールを生成する枠組みを確認できます。リフト値は、ここで扱う支持度・信頼度とは別の評価軸として記事本文で切り分けます。

- [mlxtend公式：Association rules](https://rasbt.github.io/mlxtend/user_guide/frequent_patterns/association_rules/)
  - 支持度・信頼度・リフト値の計算式と、独立の場合を基準にするリフト値の解釈を確認できます。

## 対応スキル項目（ver.6 データサイエンス）

- **分類**：基礎技術
- **スキルカテゴリ**：科学的解析の基礎
- **サブカテゴリ**：性質・関係性
- **必須スキル**：—
- ★ 条件Xと事象Yの関係性を信頼度、支持度、リフト値を用いて評価できる
- [ver.6 ★1スキルチェックで確認する](/ds/datascience-skillcheck/)
