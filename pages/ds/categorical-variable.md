---
layout: page
title: カテゴリ変数とは？数値データとの違いを整理【DS検定】
description: "カテゴリ変数は種類や順序を示す変数です。設備番号や満足度を例に、名義尺度・順序尺度と量的変数の違い、適切な集計・グラフ、One-Hotなどのエンコーディングを整理します。数字で記録された値の意味を見極める練習問題にも取り組めます。"
permalink: /ds/categorical-variable/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/categorical-variable.png
  width: 1200
  height: 630
  alt: "カテゴリ変数は設備番号1・2のように分類を表し、数値変数は停止時間10分・20分のように量を表す比較図。"
categories: [business]
tags: [ds, data-preparation, design]
ds_area: datascience
ds_section: data-preparation
prev: /ds/cap-theorem/
next: /ds/cognitive-bias/
last_modified_at: 2026-12-31
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

**カテゴリ変数（カテゴリー変数、カテゴリカル変数、質的変数）**とは、量そのものではなく、種類や区分を表す変数です。

DS検定の学習では、**数字で記録されていても、分類を表すだけならカテゴリ変数**という判断が重要です。次に、カテゴリに順序があるか、数値の差や比に意味があるかを確認します。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/categorical-variable.png" width="1200" height="630" alt="カテゴリ変数は設備番号1・2のように分類を表し、数値変数は停止時間10分・20分のように量を表す比較図。" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

例えば、設備の稼働状況を次のように記録したとします。

| 設備番号 | 停止時間 |
|---|---:|
| 1 | 10分 |
| 2 | 20分 |
| 3 | 10分 |

設備番号の1・2・3は設備を識別するためのラベルです。2番は1番より優れているわけではありません。一方、停止時間20分は10分の2倍です。

このように、同じ数字でも**何を表しているか**によって変数の種類が変わります。性別、地域、商品カテゴリ、満足度もカテゴリ変数の例です。

## 定義・仕組み

### カテゴリ変数（質的変数）と数値変数（量的変数）の違い

質的変数は種類の区別や順位を表し、量的変数は量を表します。量的変数は、数えられる値を取る離散変数と、範囲内の連続的な値を取る連続変数に分けられます。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="ds-cat-type-c0">種類</th><th scope="col" role="columnheader" id="ds-cat-type-c1">判断基準</th><th scope="col" role="columnheader" id="ds-cat-type-c2">例</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="ds-cat-type-r0" headers="ds-cat-type-c0">質的・名義尺度</th><td role="cell" headers="ds-cat-type-r0 ds-cat-type-c1"><span class="study-comparison__label" aria-hidden="true">判断基準</span>種類の区別（順序なし）</td><td role="cell" headers="ds-cat-type-r0 ds-cat-type-c2"><span class="study-comparison__label" aria-hidden="true">例</span>設備番号、都道府県</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-cat-type-r1" headers="ds-cat-type-c0">質的・順序尺度</th><td role="cell" headers="ds-cat-type-r1 ds-cat-type-c1"><span class="study-comparison__label" aria-hidden="true">判断基準</span>分類に順序がある</td><td role="cell" headers="ds-cat-type-r1 ds-cat-type-c2"><span class="study-comparison__label" aria-hidden="true">例</span>満足度、劣化レベル</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-cat-type-r2" headers="ds-cat-type-c0">量的・離散変数</th><td role="cell" headers="ds-cat-type-r2 ds-cat-type-c1"><span class="study-comparison__label" aria-hidden="true">判断基準</span>数えられる値</td><td role="cell" headers="ds-cat-type-r2 ds-cat-type-c2"><span class="study-comparison__label" aria-hidden="true">例</span>故障件数</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-cat-type-r3" headers="ds-cat-type-c0">量的・連続変数</th><td role="cell" headers="ds-cat-type-r3 ds-cat-type-c1"><span class="study-comparison__label" aria-hidden="true">判断基準</span>範囲内で連続的に変化する量</td><td role="cell" headers="ds-cat-type-r3 ds-cat-type-c2"><span class="study-comparison__label" aria-hidden="true">例</span>振動速度、温度</td></tr>
  </tbody>
</table>

名義・順序という区別は尺度の種類、離散・連続という区別は量的変数の取り得る値の性質です。いずれもデータの意味から判断します。整数で記録されているだけでは離散的な量とは限りません。

### 名義・順序・間隔・比例尺度を見分ける

尺度を見分けるときは、値を区別できるか、順番があるか、差や比に意味があるかを順に確認します。

- **名義尺度**は分類を区別します。設備Aを「1」、設備Bを「2」と番号で記録しても、番号の大小は設備の優劣を表しません。
- **順序尺度**は順番を表します。満足度の「低・中・高」には順番があり、「低→中」と「中→高」の差が同じとは限りません。
- **間隔尺度**は差を比較できます。摂氏温度では10℃から20℃への上昇も20℃から30℃への上昇も10℃です。摂氏の0℃は基準点なので、20℃を10℃の2倍の温度とは解釈できません。
- **比例尺度（比率尺度）**は比も比較できます。停止時間0分は停止時間がない状態を表し、停止時間20分は10分の2倍です。

数値で記録されたデータでは、元の意味を確認してから集計方法を選びます。設備番号で集計するなら番号ごとの件数、停止時間の長さを比較するなら差や比を使えます。

### 触って覚える：データの種類を判断する

事例を読んで「何を表す値か」を考え、4つの選択肢から1つを選びましょう。回答すると正誤と理由が表示されます。「次の問題」で進み、最後に4問中の正解数を確認できます。「最初からやり直す」でリセットできます。

{% include study_choice_quiz_assets.html %}

<div id="ds-categorical-variable-quiz" class="study-choice-quiz study-choice-quiz--scored study-choice-quiz--role-colors" data-study-choice-quiz data-choice-mode="fixed-disclosure" data-scored="true" data-focus-next="true" data-question-count="4">
  <div class="study-choice-quiz__interactive" hidden>
    <p class="study-choice-quiz__counter" data-counter>問題 1 / 4</p>
    <p class="study-choice-quiz__scenario" data-scenario tabindex="-1"></p>
    <div class="study-choice-quiz__choices" role="group" aria-label="変数の種類を選ぶ">
      <button type="button" data-answer="nominal" aria-pressed="false">名義尺度</button>
      <button type="button" data-answer="ordinal" aria-pressed="false">順序尺度</button>
      <button type="button" data-answer="discrete" aria-pressed="false">離散変数</button>
      <button type="button" data-answer="continuous" aria-pressed="false">連続変数</button>
    </div>
    <div class="study-choice-quiz__feedback" data-feedback role="status" aria-live="polite" aria-atomic="true" hidden></div>
    <div class="study-choice-quiz__nav">
      <button type="button" data-prev hidden>前の問題</button>
      <button type="button" data-next hidden>次の問題</button>
      <button type="button" data-reset>最初からやり直す</button>
    </div>
  </div>
  <div class="study-choice-quiz__fallback" markdown="1">

選択肢：名義尺度・順序尺度・離散変数・連続変数

**事例1：** 設備番号が1、2、3と記録されている。設備の種類を識別するための番号である。

<details markdown="1" data-quiz-answer="nominal">
<summary>変数の種類と理由を確認する（タップして開く）</summary>

名義尺度です。番号は設備を識別するラベルで、2番が1番の2倍という意味はありません。番号の平均より、設備別の件数を使います。

</details>

**事例2：** 設備の劣化レベルを「低・中・高」の3段階で記録する。

<details markdown="1" data-quiz-answer="ordinal">
<summary>変数の種類と理由を確認する（タップして開く）</summary>

順序尺度です。劣化の程度には順序がありますが、低と中、中と高の差が同じとは限りません。

</details>

**事例3：** 毎月の故障件数を0件、1件、2件のように記録する。

<details markdown="1" data-quiz-answer="discrete">
<summary>変数の種類と理由を確認する（タップして開く）</summary>

離散変数です。件数は数えられる量であり、1.5件という観測値にはなりません。

</details>

**事例4：** 振動速度を2.3、4.5、6.1 mm/sのように測定する。

<details markdown="1" data-quiz-answer="continuous">
<summary>変数の種類と理由を確認する（タップして開く）</summary>

連続変数です。測定器の表示桁数には限界がありますが、振動速度自体は範囲内で連続的に変化する量です。

</details>

</div>
</div>

## どんな場面で使う？

### ① 集計とグラフを選ぶ

カテゴリ変数では、各カテゴリの度数（件数）、割合、最頻値（最も多いカテゴリ）を使ってデータの特徴を把握します。順序尺度なら中央値を使うこともできますが、番号の差が等しいとは限らないため、番号の単純な平均には注意が必要です。

例えば故障の種類が電気系3件、機械系5件、その他2件なら、機械系が最頻カテゴリで全体の50%です。棒グラフならカテゴリごとの件数を比較できます。振動速度のような連続的な量の分布を見たい場合は、ヒストグラムが適しています。

2つのカテゴリ変数の組合せはクロス集計表（分割表）に整理でき、独立性の検討にはカイ二乗検定が使われます。

### ② 機械学習でカテゴリを数値化する

商品カテゴリや設備種類を特徴量として使うとき、モデルによっては数値に変換するエンコーディングが必要になります。カテゴリ変数にはどのような順序があるか、モデルがカテゴリを直接扱えるかで方法を選びます。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="ds-cat-enc-c0">手法</th><th scope="col" role="columnheader" id="ds-cat-enc-c1">用途と注意点</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="ds-cat-enc-r0" headers="ds-cat-enc-c0">One-Hot Encoding</th><td role="cell" headers="ds-cat-enc-r0 ds-cat-enc-c1"><span class="study-comparison__label" aria-hidden="true">用途と注意点</span>順序のない特徴量を各カテゴリの0・1列で表現。カテゴリ数が増えると列も増える。</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-cat-enc-r1" headers="ds-cat-enc-c0">Ordinal Encoding</th><td role="cell" headers="ds-cat-enc-r1 ds-cat-enc-c1"><span class="study-comparison__label" aria-hidden="true">用途と注意点</span>低・中・高など順序のある特徴量を整数で表現。順序を明示し、等間隔を意味しないことに注意。</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-cat-enc-r2" headers="ds-cat-enc-c0">Label Encoding</th><td role="cell" headers="ds-cat-enc-r2 ds-cat-enc-c1"><span class="study-comparison__label" aria-hidden="true">用途と注意点</span>クラスのラベルに整数を割り当てる。scikit-learn の LabelEncoder は目的変数 y 用。</td></tr>
  </tbody>
</table>

例えば地域を「愛媛＝1、香川＝2、高知＝3」として量的変数のように扱うと、存在しない大小や距離がモデルに伝わるおそれがあります。One-Hot Encodingでは、地域ごとに別の0・1列を作るため、そのような順序を直接設定せずに表現できます。

| 地域 | 愛媛 | 香川 | 高知 |
|---|---:|---:|---:|
| 愛媛 | 1 | 0 | 0 |
| 高知 | 0 | 0 | 1 |

scikit-learnでは特徴量 X を変換する OneHotEncoder や OrdinalEncoder と、目的変数 y を変換する LabelEncoder を区別します。順序尺度を整数にする場合もカテゴリ順を明示し、間隔まで等しいと仮定しないようにします。カテゴリを直接扱えるモデルもあります。

### ③ 連続値をカテゴリ化する

例えば、振動速度の測定値を分析上の区分として「低・中・高」にまとめる方法があります。個々の値を区分ごとに比べやすくなる反面、同じ区分に入った測定値の差は失われます。

境界は分析目的に合わせて決め、元の測定値も残すとよいでしょう。区分けだけで安全性や設備の故障を判断できるわけではありません。

## よくある誤解・混同

### ① 数字なら量的変数？

満足度の「1＝低、2＝中、3＝高」は順序カテゴリです。3が1の3倍満足しているとはいえません。設備番号のように順序自体がない場合もあります。

### ② エンコーディングすれば量になる？

エンコーディングはカテゴリ変数そのものではなく、モデルなどが扱える表現に変換する方法です。数値化しても元の変数が持たない順序や距離に意味が生まれるわけではありません。

### ③ カテゴリ変数はすべて順序がない？

名義尺度には順序がなく、順序尺度には順序があります。順序尺度の値を整数として表現したときも、隣り合うカテゴリ間の距離が一定とは限りません。

## 確認問題

次の問題は理解確認のためのオリジナル問題です。

### 問題1：分類と量を見分ける

設備の識別番号を101、102、103と記録する場合、適切な説明はどれか。

- ア：数値で記録されているため比例尺度である。
- イ：番号によって設備を識別する名義尺度である。
- ウ：番号の平均値が設備の代表的な種類を示す。
- エ：103は101より設備の性能が高いことを意味する。

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- ア：誤り。番号に量や比の意味はありません。
- イ：正しい。番号は設備を区別するためのラベルです。
- ウ：誤り。番号の平均から設備の種類は判断できません。
- エ：誤り。番号の大小と性能は関係ありません。

</details>

### 問題2：変数とエンコーディングを判断する

順序のない3種類の商品カテゴリを、入力特徴量として数値を扱う一般的な線形モデルに与える場合、適切な方法はどれか。

- ア：1、2、3を割り当て、そのまま量として扱う。
- イ：カテゴリ名の長さを商品の順位として使用する。
- ウ：各カテゴリに対応する0・1の列で表現する。
- エ：カテゴリを数値に変換すると必ず比例尺度になる。

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

- ア：誤り。カテゴリに存在しない大小や距離をモデルに与えるおそれがあります。
- イ：誤り。名前の長さは商品の順序を表す根拠になりません。
- ウ：正しい。One-Hot Encodingで順序のない特徴量を表せます。
- エ：誤り。変換しても元の尺度の意味は変わりません。

</details>

## まとめ（試験直前用）

- カテゴリ変数は分類を表し、名義尺度と順序尺度に分かれます。
- 数字で記録されていても、分類コードなら量ではありません。
- 量的変数は離散・連続を区別し、種類に合う集計・グラフを選びます。
- エンコーディングは表現の変換であり、元の値の意味を変えるものではありません。

## 公式情報・参考リンク

- [Statistics Canada：Types of Data](https://www.statcan.gc.ca/en/wtc/data-literacy/catalogue/892000062020004)
  - 名義・順序・離散・連続の区別や、適した集計とグラフを確認できます。
- [Stanford Encyclopedia of Philosophy：Measurement in Science](https://plato.stanford.edu/entries/measurement-science/)
  - 4種類の尺度と、摂氏温度で差と比の解釈が異なる理由を確認できます。
- [scikit-learn：OneHotEncoder](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OneHotEncoder.html)、[OrdinalEncoder](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OrdinalEncoder.html)、[LabelEncoder](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.LabelEncoder.html)
  - カテゴリ特徴量と目的変数を変換する手法の違いを公式APIで確認できます。

## 対応スキル項目（ver.6 データサイエンス）

- **位置づけ**：カテゴリ変数理解の補助学習
- **★1直接対応**：なし
- 旧ver.5では対応項目がありましたが、ver.6の★1一覧には同一テーマの直接項目として掲載されていません。試験理解を補う関連テーマとして整理します。
- [ver.6 ★1スキルチェックで確認する](/ds/datascience-skillcheck/)
## 🔗 関連記事

<ul style="padding-left: 20px;">
{% assign current_tags = page.tags %}
{% assign count = 0 %}

{% for p in site.pages %}
  {% if p.url != page.url and p.tags %}
    {% assign matched = false %}

    {% for tag in current_tags %}
      {% if p.tags contains tag and tag != "ds" %}
        {% assign matched = true %}
      {% endif %}
    {% endfor %}

    {% if matched %}
      <li style="margin-bottom: 6px;">
        <a href="{{ p.url }}">{{ p.title }}</a>
      </li>
      {% assign count = count | plus: 1 %}
    {% endif %}

    {% if count >= 5 %}
      {% break %}
    {% endif %}
  {% endif %}
{% endfor %}
</ul>

<hr>

<div style="margin-top: 16px;">
  🏠 <a href="/ds/">DS検定トップに戻る</a>
</div>

<div style="display:flex;justify-content:space-between;margin-top:12px;">

  {% if page.previous.url %}
    <a href="{{ page.previous.url }}">← {{ page.previous.title }}</a>
  {% endif %}

  {% if page.next.url %}
    <a href="{{ page.next.url }}">{{ page.next.title }} →</a>
  {% endif %}

</div>
