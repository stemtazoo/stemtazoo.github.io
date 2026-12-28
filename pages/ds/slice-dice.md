---
layout: page
title: スライスとダイスの違いとは？BIツールの基本操作を整理【DS検定】
description: "スライスは1つの条件で多次元データの一部を切り出し、ダイスは複数の条件や範囲でデータを絞り込むBI操作です。売上データから東京だけ、東京かつ2024年という例で比較し、ドリルダウン・ドリルアップ・フィルターとの違いやOLAPの集計粒度の見方をDS検定向けに整理します。"
permalink: /ds/slice-dice/
categories: [data-science]
tags: [ds, visualization]
ds_area: datascience
ds_section: visualization
prev: /ds/pivot/
next: /ds/visualization-basic-perspectives/
last_modified_at: 2026-12-28
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/slice-dice.png
  width: 1200
  height: 630
  alt: "売上データから東京だけを切り出すスライスと、東京かつ2024年に絞り込むダイスの比較図"
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

- **スライス（Slice）**：データを「1つの条件」で切り出す操作  
- **ダイス（Dice）**：複数の条件や範囲でデータを切り出す操作  

DS検定では、BIツールの操作として  
**「スライス・ダイス・ドリルダウン・フィルター」の違いを判断させる問題**がよく出題されます。

<figure style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)" srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/slice-dice-mobile.png" width="1122" height="1402">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/slice-dice.png" width="1200" height="630"
       alt="売上データから東京だけを切り出すスライスと、東京かつ2024年に絞り込むダイスの比較図"
       loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
  <figcaption style="margin-top:8px;font-size:0.88em;line-height:1.5;color:#555;">
    DS検定では、1つの次元で切り出すスライスと、複数の次元で絞り込むダイスを区別しましょう。
  </figcaption>
</figure>


## 直感的な説明

BIツールでは、大量のデータの中から  
**「見たい部分だけを取り出して分析する」**ことが重要です。

例えば売上データがあるとします。

| 年 | 地域 | 商品 | 売上 |
|---|---|---|---|
| 2024 | 東京 | A | 100 |
| 2024 | 大阪 | B | 120 |
| 2023 | 東京 | B | 90 |

このとき、

- **東京のデータだけ見る**  
→ スライス

- **東京かつ2024年のデータを見る**  
→ ダイス

このように、  
**条件の数で切り方が変わる**と考えると理解しやすくなります。


## 定義・仕組み

BIツールでは、データを「多次元データ」として扱います。  

例えば売上データなら

- 年
- 地域
- 商品
- 売上

など複数の軸（次元）があります。

### スライス（Slice）

**1つの次元でデータを切り出す操作**

例

- 地域 = 東京
- 年 = 2024

つまり

> 「1つの条件で断面を切る」

というイメージです。


### ダイス（Dice）

**複数の次元で範囲を指定してデータを取り出す操作**

例

- 地域 = 東京 or 大阪
- 年 = 2023〜2024
- 商品 = A

つまり

> 「複数条件でデータの一部分を切り出す」

操作です。


## どんな場面で使う？

### スライスを使う場面

- 特定の地域だけ分析したい  
- 特定の年度だけ分析したい  
- 特定カテゴリの売上を見る  

つまり  

**1つの条件でデータを絞る場合**


### ダイスを使う場面

- 特定の地域 × 特定の年  
- 特定の商品 × 特定の期間  

など

**複数条件でデータ範囲を限定する場合**


## よくある誤解・混同

DS検定では次の操作を混同させてきます。

### スライス vs ダイス

| 操作 | 意味 |
|---|---|
| スライス | 1つの条件で切る |
| ダイス | 複数条件で切る |


### フィルターとの違い

フィルターも「条件で絞る」操作なので混同されやすいですが

- **フィルター**  
  → 表示するデータを条件で絞る

- **スライス / ダイス**  
  → **多次元データの一部を切り出す操作**

DS検定では

> 「データの断面を切り出す」

と書かれていたら  
**スライス・ダイス**を疑うのがポイントです。


### ドリルダウンとの違い

| 操作 | 意味 |
|---|---|
| ドリルダウン | 詳細レベルへ掘り下げる |
| スライス | 条件で切る |
| ダイス | 複数条件で切る |

つまり

- **粒度を変える → ドリルダウン**
- **条件で切る → スライス / ダイス**

です。


## まとめ（試験直前用）

- **スライス**：1つの条件でデータを切り出す  
- **ダイス**：複数条件でデータを切り出す  
- **ドリルダウン**：集計 → 詳細へ掘り下げる  
- **フィルター**：表示データを条件で絞る  

DS検定では  
**「粒度を変えるのか」「条件で切るのか」**を判断すると正解しやすくなります。


## 対応スキル項目（ver.6 データサイエンス）

- **位置づけ**：BI・OLAP操作の補助学習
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
