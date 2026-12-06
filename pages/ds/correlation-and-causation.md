---
layout: page
title: 相関があっても因果とは限らない理由を例で理解する【DS検定】
description: "アイスの売上と気温、広告費と売上の具体例から、相関があっても一方が他方の原因とは限らない理由を初学者向けに復習します。第三の要因である交絡、逆の因果、偶然の一致を疑う手順と、観察データ・ランダム化比較・分析条件から主張できる範囲を判断するポイントを確認し、身近な数値の誤読を防いで因果推論の基礎も学べます。"
permalink: /ds/correlation-and-causation/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/correlation-and-causation.png
  width: 1200
  height: 630
  alt: "広告費と売上が一緒に増える相関と、原因が結果を生む因果を比較し、相関だけでは原因を特定できないことを示す図"
categories: [data-science]
tags: [ds, statistics]
ds_area: datascience
ds_section: statistics
prev: /ds/chi-square-distribution/
next: /ds/correlation-coefficient-determination/
last_modified_at: 2026-12-06
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

**相関とは「一緒に変化する関係」、因果とは「原因と結果の関係」です。**

このページでは、相関と因果の網羅的な整理ではなく、アイス売上や広告費のような具体例から「相関があっても因果とは限らない」理由を理解します。

DS検定では、「相関がある＝原因である」と早合点していないかを問われることが多いです。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/correlation-and-causation.png" width="1200" height="630" alt="広告費と売上が一緒に増える相関と、原因が結果を生む因果を比較し、相関だけでは原因を特定できないことを示す図" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

例えば、

- 気温が上がるとアイスクリームの売上が増える

これはよくある例です。

確かにデータを見ると、両者は一緒に増えています。  
これが「相関」です。

しかし、

- 気温が上がることが直接の原因なのか？
- それとも「夏休み」「人出の増加」など別の要因があるのか？

ここまではデータだけでは分かりません。

ビジネスの現場でも、  
「売上と広告費に相関がある」からといって、  
必ずしも広告が原因とは限らないのです。

<link rel="stylesheet" href="{{ '/assets/css/ds-visualizer.css' | relative_url }}">

<div class="ds-learning-demo" data-ds-causal-demo>
  <p class="ds-learning-demo__title">触って確認：同じ「一緒に増える」でも、意味は違う</p>
  <p class="ds-learning-demo__lead">観察データ・交絡・ランダム化比較を切り替えて、どこまで言えるかを比べます。</p>

  <div class="ds-learning-demo__controls">
    <button type="button" class="ds-learning-demo__button" data-causal-mode="correlation" aria-pressed="true" disabled>相関だけ</button>
    <button type="button" class="ds-learning-demo__button" data-causal-mode="confounder" aria-pressed="false" disabled>交絡あり</button>
    <button type="button" class="ds-learning-demo__button" data-causal-mode="randomized" aria-pressed="false" disabled>ランダム化比較</button>
  </div>

  <div class="ds-causal-demo__diagram">
    <div class="ds-causal-demo__node" data-causal-left>広告費が多い</div>
    <div class="ds-causal-demo__arrow" data-causal-arrow aria-hidden="true">↔</div>
    <div class="ds-causal-demo__node" data-causal-right>売上が高い</div>
    <div class="ds-causal-demo__node ds-causal-demo__third is-source" data-causal-third>観察データでは、一緒に増えていることまでは分かる</div>
  </div>

  <div class="ds-causal-demo__result" role="status" aria-live="polite" aria-atomic="true">
    <span class="ds-causal-demo__verdict" data-causal-verdict>相関あり / 因果は未確定</span>
    <span data-causal-note>売上が高い会社ほど広告費を増やしている可能性もあり、向きまでは決められません。</span>
  </div>

  <p class="ds-learning-demo__hint">見るポイント：「一緒に動く」ことと「AがBを起こす」ことを分けて考えます。</p>
</div>

<noscript><p>操作にはJavaScriptが必要です。本文の説明でも、相関・交絡・因果の違いを確認できます。</p></noscript>

<script src="{{ '/assets/js/ds-visualizer.js?v=20261101-startup' | relative_url }}" defer></script>

## 定義・仕組み

### 相関（correlation）

2つの変数がどれくらい「一緒に変化しているか」を表す関係です。

- 正の相関：一方が増えると、もう一方も増える
- 負の相関：一方が増えると、もう一方は減る

重要なのは、

> 相関は「同時変化」を示すだけで、原因までは示さない

という点です。

### 因果（causation）

ある出来事が「原因」となり、  
別の出来事が「結果」として起こる関係です。

因果を主張するには、

- 他の要因（交絡因子）を排除する
- 実験やランダム化で検証する

といった設計が必要になります。

DS検定では、  
「観察データから相関が確認された」と書かれているだけなら、  
因果を断定するのは危険です。

## どんな場面で使う？

### 使うべき場面

- データ分析結果を解釈するとき
- ビジネス施策の効果を議論するとき
- AIやモデルの説明を行うとき

特にビジネス文脈では、

> 「相関を因果と誤解していないか」

が非常に重要です。

### 誤解しやすい場面

- 回帰分析を行った
- 交絡因子を調整した

と書いてあると、因果と勘違いしやすいです。

しかし、

- 観察データのみ
- ランダム化なし

であれば、基本は「因果の可能性」にとどまります。

## よくある誤解・混同

### ① 相関が高い＝原因である

→ これは誤りです。

DS検定では、

> 「強い相関があるため、AはBの原因である」

と書かれていたら要注意です。

### ② 交絡因子を入れた＝因果と断定できる

→ これも基本は誤りです。

交絡を調整しても、

- 未知の交絡が残っている可能性
- サンプル数が十分でない可能性

があります。

### ③ ランダム化すれば何でも断定できる

→ これも言い過ぎです。

ランダム化は因果を議論する「設計」ですが、

- サンプル数
- 統計的有意性

によって結論の強さは変わります。

## まとめ（試験直前用）

- 相関＝一緒に変化する関係  
- 因果＝原因と結果の関係  
- 観察データのみなら因果断定は危険  
- 「強い相関があるから原因」と書かれていたら切る  

DS検定では、  
「言い過ぎている選択肢」を見抜けるかが勝負です。

## 対応スキル項目（ver.6 データサイエンス）

- **分類**：基礎技術
- **スキルカテゴリ**：科学的解析の基礎
- **サブカテゴリ**：統計数理基礎
- **必須スキル**：◯
- ★ 相関関係と因果関係の違いを説明できる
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
