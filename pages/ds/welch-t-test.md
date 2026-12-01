---
layout: page
title: ウェルチのt検定とは？等分散でない場合の平均比較【DS検定】
description: "ウェルチのt検定とは、「分散が等しいと仮定できない2つの平均」を比較するための検定です。DS検定で問われる定義、具体例、似た概念との違い、選択肢の見分け方を整理します。主要な混同パターンや実務での読み取り方も確認します。初学者が迷いやすい判断ポイントも確認します。"
permalink: /ds/welch-t-test/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/welch-t-test.png
  width: 1200
  height: 630
  alt: "分散が小さいA社と分散が大きいB社の分布を並べ、独立した2群の平均の差を検定することを示す図"
categories: [data-science]
tags: [ds, statistics]
ds_area: datascience
ds_section: statistics
prev: /ds/variance-standard-deviation/
next: /ds/z-test/
last_modified_at: 2026-12-01
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

ウェルチのt検定とは、**「分散が等しいと仮定できない2つの平均」を比較するための検定**です。  

DS検定では「分散が等しいかどうか」で通常のt検定と切り分けられるかが問われます。


<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/welch-t-test.png" width="1200" height="630" alt="分散が小さいA社と分散が大きいB社の分布を並べ、独立した2群の平均の差を検定することを示す図" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

例えば、  
A社とB社の社員の残業時間の平均を比べたいとします。

しかし、

- A社はばらつきが小さい
- B社はばらつきがとても大きい

という場合、単純なt検定を使うと「ばらつきが同じ」という前提が崩れています。

ウェルチのt検定は、

> 「ばらつきが違っても大丈夫な平均比較」

と覚えておくとイメージしやすいです。

ビジネスでは、母集団の分散が同じとは限らないため、実務ではこちらが使われることも多いです。


## 定義・仕組み

通常のt検定（スチューデントのt検定）は、

- 2群の分散が等しい（等分散）
- 正規分布に従う

という前提があります。

一方、ウェルチのt検定は、

- **分散が等しいとは仮定しない**
- 標本ごとにばらつきを別々に扱う

という点が違います。

式自体は似ていますが、  
**自由度の計算方法が異なる**のがポイントです。

DS検定では、数式を覚えるよりも、

> 「等分散を仮定しない平均比較」

と判断できることが重要です。


## どんな場面で使う？

### 使うべき場面

- 2つのグループの平均を比較したい
- 分散が同じとは言えない
- 標本サイズも違う可能性がある

実務では、事前に等分散かどうかが分からないことも多いため、  
安全側でウェルチを使うケースもあります。

### 使うと誤解しやすい場面

- 3群以上の平均比較 → 分散分析（ANOVA）
- 対応のあるデータ → 対応のあるt検定

DS検定では、

「2群か？」「対応ありか？」「分散は等しい前提か？」

という整理が重要です。


## よくある誤解・混同

### ① 通常のt検定との混同

DS検定では、

- 「分散が等しいと仮定する」と書いてあれば → 通常のt検定
- 「分散が等しいとは限らない」と書いてあれば → ウェルチ

という切り分けになります。

選択肢で  
「等分散を前提とする」と書いてあれば、ウェルチではありません。


### ② 分散分析（ANOVA）との混同

ANOVAは「3群以上」の平均比較です。  

ウェルチのt検定は「2群のみ」です。

群の数でまず切り分けましょう。


### ③ 対応のあるt検定との混同

同じ人の前後比較などは「対応あり」です。  

ウェルチは**独立した2群**を前提とします。

DS検定ではここをよく混同させてきます。


## まとめ（試験直前用）

- ウェルチ＝等分散を仮定しない2群の平均比較  
- 通常のt検定は「等分散」が前提  
- 群が3つ以上ならANOVA  
- 同一対象の前後比較なら対応ありt検定  

DS検定では  
「分散を等しいと仮定するかどうか」が最大の判断ポイントです。


## 公式情報・参考リンク

- [NIST/SEMATECH e-Handbook｜Two-Sample t-Test for Equal Means](https://www.itl.nist.gov/div898/handbook/eda/section3/eda353.htm)
  - 2群の分散を等しいと仮定しない場合のt統計量と、Welch-Satterthwaite自由度近似を確認できます。

## 対応スキル項目（ver.6 データサイエンス）

- **分類**：基礎技術
- **スキルカテゴリ**：科学的解析の基礎
- **サブカテゴリ**：推定・検定
- **必須スキル**：—
- ★ 検定する対象となるデータの対応の有無を考慮した上で適切な検定手法（t検定, z検定など）を選択し、適用できる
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
