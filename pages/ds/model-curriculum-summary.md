---
layout: page
title: "数理・データサイエンス・AIリテラシーモデルカリキュラム総まとめ【DS検定対応】"
description: "2024年改訂のモデルカリキュラムを、社会での利活用・データリテラシー・利活用の留意事項の3つのコアと、数理や技術のオプションに整理します。DS検定で参照する試験範囲と★1スキルチェックの関係も確認できます。"
permalink: /ds/model-curriculum-summary/
categories: [business]
tags: [ds, skillcheck]
prev: /ds/type1-type2-error/
next: /ds/ai-utilization-skillcheck/
last_modified_at: 2026-12-07
---

<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

このページでは、**数理・データサイエンス・AI リテラシーレベル モデルカリキュラムの全体像**を整理します。

## まず結論

2024年2月改訂のモデルカリキュラムには、**導入・基礎・心得の3つのコア学修項目**と、大学・高専が選択する**オプション**があります。DS検定の学習では、協会が示すモデルカリキュラムの掲載項目と、スキルチェックリストver.6の4領域・★1相当を確認します。

| モデルカリキュラムの構成 | 学ぶ内容 |
|---|---|
| 導入 | 社会でのデータ・AIの使われ方 |
| 基礎 | データの読み方、伝え方、扱い方 |
| 心得 | データ・AIを利用し、守るための注意点 |
| オプション | 数理、アルゴリズム、プログラミング、分析の実践など |

## 3つのコア学修項目

### 1. 社会におけるデータ・AI利活用（導入）

データ・AIが社会や業務をどう変えるかを学びます。一次・二次データ、構造化・非構造化データ、アノテーション、オープンデータは、どんなデータが集められ、どう使われるかを学ぶ「1-2. 社会で活用されているデータ」にあります。

製造・流通・医療などの例から学ぶなら、[社会におけるデータ・AI利活用](/ds/social-data-ai-utilization/)へ。調査データや利用ログが一次・二次のどちらに当たるかは、[一次データと二次データの比較](/ds/primary-secondary-data/)で確認できます。

### 2. データリテラシー（基礎）

数字の意味を読み、比較条件をそろえ、目的に合うグラフで説明する力を学びます。2024年版PDFの「2-3. データを扱う」では、機械判読可能なデータ、和や平均での集計、並べ替え、CSVなどを扱います。グラフの軸や集計条件をどう確認するかは、[データリテラシーの実践](/ds/data-literacy-practice/)で学べます。

### 3. データ・AI利活用における留意事項（心得）

データやAIを使うときの倫理、公平性、個人情報保護、データガバナンス、生成AIの出力の確認を学びます。データを守る観点では、機密性・完全性・可用性、暗号化や認証などを扱います。詳細は[データ・AI利活用における留意事項](/ds/data-ai-precautions/)を参照してください。

## オプションで学べること

大学・高専は、学びの目的に応じて統計・数理、アルゴリズム、時系列、自然言語処理、画像認識、SQL・Pythonでのデータ加工などを選びます。DS検定では、これらと重なる内容がver.6の4領域に含まれることがあります。数学・プログラミングなどの範囲を調べる場合は、協会の試験ページと[ver.6の★1スキルチェック](/ds/skillcheck/)も確認してください。

## DS検定の出題範囲を確認するとき

協会の試験ページが掲載するモデルカリキュラムの表と、2024年版PDFでは、一部の項目の配置や掲載内容が異なります。例えば、協会の表では倫理や個人情報に関する例が「2-3. データを扱う」にも並びます。**試験ページでは出題範囲の案内、PDFでは学修内容の構成**を確認すると、同じ用語が複数の箇所に出てきても整理しやすくなります。

## 公式情報・参考リンク

- [2024年2月改訂のモデルカリキュラム（クリーン版PDF）](https://www.mi.u-tokyo.ac.jp/consortium/pdf/model_literacy_20240222.pdf)
  - 13〜18ページにコアの学修内容とスキルセット、19〜21ページにオプションが掲載されています。
- [DS検定の試験範囲｜データサイエンティスト協会](https://www.datascientist.or.jp/dscertification/what/)
  - スキルチェックリストver.6の4領域と、協会が掲載するモデルカリキュラムの項目を確認できます。
- [数理・データサイエンス・AI教育プログラム認定制度｜文部科学省](https://www.mext.go.jp/a_menu/koutou/suuri_datascience_ai/00001.htm)
  - 大学・高専等の教育プログラムの認定制度を確認できます。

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
