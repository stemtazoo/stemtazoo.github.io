---
layout: page
title: カテゴリ変数とは？数値データとの違いを整理【DS検定】
description: "カテゴリ変数とは、数値ではなく「分類（カテゴリー）」を表すデータです。DS検定で問われる定義、具体例、似た概念との違い、選択肢の見分け方を整理します。主要な混同パターンや実務での読み取り方も確認します。初学者が迷いやすい判断ポイントも確認します。"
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
last_modified_at: 2026-12-18
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

カテゴリ変数とは、数値ではなく「分類（カテゴリー）」を表すデータです。

DS検定では、**見た目が数字でもカテゴリを表している場合がある**ことと、機械学習で使うときにはエンコーディングが必要になる点を切り分けて理解することが重要です。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/categorical-variable.png" width="1200" height="630" alt="カテゴリ変数は設備番号1・2のように分類を表し、数値変数は停止時間10分・20分のように量を表す比較図。" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

例えば次のようなデータがあります。

| 顧客 | 性別 |
|---|---|
| A | 男性 |
| B | 女性 |
| C | 男性 |

この「男性」「女性」は数値ではなく、**グループ（分類）**を表しています。

カテゴリ変数の例には次のようなものがあります。

- 性別
- 商品カテゴリ
- 都道府県
- 職業

このような分類を表すデータを **カテゴリ変数（categorical variable）** と呼びます。

## 定義・仕組み

カテゴリ変数とは、値がカテゴリ（分類）として意味を持つ変数です。

データは大きく次のように整理できます。

| データの種類 | 例 |
|---|---|
| 数値変数 | 年齢、売上、温度 |
| カテゴリ変数 | 性別、地域、商品カテゴリ |

### 数値変数

数値そのものに量としての意味があり、例えば次のような計算ができます。

- 差を求める
- 平均を求める

### カテゴリ変数

分類を表すことが目的で、単純な数値計算には向きません。

- グループを区別する
- カテゴリごとに集計する
- 機械学習では必要に応じてエンコーディングする

### 名義・順序・間隔・比例尺度を見分ける

尺度を見分けるときは、値を区別できるか、順番があるか、差や比に意味があるかを順に確認します。

- **名義尺度**は分類を区別します。設備Aを「1」、設備Bを「2」と番号で記録しても、番号の大小は設備の優劣を表しません。
- **順序尺度**は順番を表します。満足度の「低・中・高」には順番があり、「低→中」と「中→高」の差が同じとは限りません。
- **間隔尺度**は差を比較できます。摂氏温度では10℃から20℃への上昇も20℃から30℃への上昇も10℃です。摂氏の0℃は基準点なので、20℃を10℃の2倍の温度とは解釈できません。
- **比例尺度（比率尺度）**は比も比較できます。停止時間0分は停止時間がない状態を表し、停止時間20分は10分の2倍です。

数値で記録されたデータでは、元の意味を確認してから集計方法を選びます。設備番号で集計するなら番号ごとの件数、停止時間の長さを比較するなら差や比を使えます。

## どんな場面で使う？

### ① データ分析

カテゴリ変数は、グループごとに比較したいときによく使われます。

例えば、

- 性別ごとの売上
- 地域ごとの利用率
- 商品カテゴリ別の人気

などです。

### ② 機械学習

機械学習では、次のようなカテゴリ変数を特徴量として使うことがあります。

- 商品カテゴリ
- ユーザータイプ
- 地域

モデルで扱える形にするため、必要に応じてエンコーディングで数値化します。

## よくある誤解・混同

### ① 数値データとの混同

例えば次のような満足度データがあるとします。

| 満足度コード | 意味 |
|---:|---|
| 1 | 低 |
| 2 | 中 |
| 3 | 高 |

数字で表されていますが、ここでの `1・2・3` は単なる量ではなく、カテゴリを表すコードです。

つまり、**数値に見えても、その数値が何を表しているかで判断する**必要があります。

DS検定ではこの切り分けが重要です。

### ② ラベルエンコーディングとの混同

ラベルエンコーディングは、カテゴリ変数そのものではなく、**カテゴリ変数を数値に変換する方法**です。

> カテゴリ変数 → エンコーディング → 数値で表現されたデータ

という関係で整理すると混同しにくくなります。

### ③ 順序カテゴリとの違い

カテゴリ変数には、順序を持たないものと順序を持つものがあります。

| 種類 | 例 | 順序 |
|---|---|---|
| 名義尺度 | 性別、血液型 | なし |
| 順序尺度 | 満足度、高・中・低 | あり |

DS検定では、**順番の意味があるかどうか**を確認して選択肢を切ります。

## まとめ（試験直前用）

- カテゴリ変数 = 分類を表すデータ
- 性別、地域、商品カテゴリなどが代表例
- 数字で表されていても、カテゴリを示すコードならカテゴリ変数の場合がある
- 機械学習では必要に応じてエンコーディングする
- 順序の有無にも注意する

DS検定では、**「分類を表しているのか、量そのものを表しているのか」**を見ると判断しやすくなります。

## 公式情報・参考リンク

- [Stanford Encyclopedia of Philosophy：Measurement in Science](https://plato.stanford.edu/entries/measurement-science/)
  - 4種類の尺度と、摂氏温度で差と比の解釈が異なる理由を確認できます。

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
