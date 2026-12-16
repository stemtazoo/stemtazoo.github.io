---
layout: page
title: 四分位とは？値が複数の取り方になる理由まで整理【DS検定】
description: "四分位とは、データを小さい順に並べたときに「下から25％・50％・75％の位置」を表す値です。DS検定で問われる定義、具体例、似た概念との違い、選択肢の見分け方を整理します。主要な混同パターンや実務での読み取り方も確認します。初学者が迷いやすい判断ポイントも確認します。"
permalink: /ds/quartile/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/quartile.png
  width: 1200
  height: 630
  alt: "データを小さい順に並べたとき、Q1・Q2・Q3が下から25％・50％・75％の位置に対応し、Q1とQ3の間が中央50％のデータとなることを示す図。横幅はデータの順位の割合を表す。"
categories: [data-science]
tags: [ds, statistics]
ds_area: datascience
ds_section: statistics
prev: /ds/population-sample-unbiased-variance/
next: /ds/random-sampling-methods/
last_modified_at: 2026-12-16
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

四分位とは、データを小さい順に並べたときに「下から25％・50％・75％の位置」を表す値です。  
DS検定では、「ばらつきをどう捉えるか」「中央値との違いを理解しているか」が問われます。


<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/quartile.png" width="1200" height="630" alt="データを小さい順に並べたとき、Q1・Q2・Q3が下から25％・50％・75％の位置に対応し、Q1とQ3の間が中央50％のデータとなることを示す図。横幅はデータの順位の割合を表す。" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
  <figcaption style="font-size:0.88em;line-height:1.5;">横幅はデータの順位の割合を示し、値の間隔を示すものではありません。</figcaption>
</figure>

## 直感的な説明

テストの点数が並んでいるとき、

- 真ん中の人が「中央値」
- 下位25％の境目が「第1四分位（Q1）」
- 上位25％の境目が「第3四分位（Q3）」

というイメージです。

平均のように“全部をならす”のではなく、  
「どこからが上位か」「どこまでが下位か」を区切る指標です。


## 定義・仕組み

四分位は次の3つです。

- 第1四分位（Q1）…下から25％の位置  
- 第2四分位（Q2）…中央値（50％）  
- 第3四分位（Q3）…下から75％の位置  

重要なのは、

> データは飛び飛びの値であり、25％ぴったりの位置が存在しないことがある

という点です。

そのため、計算方法が複数存在します。


### 四分位とパーセンタイルの関係

**パーセンタイル**は、データを小さい順に並べたとき、下から何％にあたるかで決まる境目の値です。第1・第2・第3四分位は、それぞれ25・50・75パーセンタイルに対応します。

例えば、10件の待ち時間が短い順に 2、3、4、5、6、7、8、10、12、20分だったとします。「小さい順に数えて、全体の90％に初めて達する値」を選ぶ方法では、10件中9件目の**12分が90パーセンタイル**です。この例では、10件のうち9件が12分以下でした。12分は時間で、90％は並べたときの位置を示します。

パーセンタイルは待ち時間の長めの傾向を知るときにも使えます。計算法によっては隣り合う値を補間して求めるため、部署間や月ごとに比較するときは同じ求め方を使います。

## 実際の例で理解する

### 例1：データが奇数個（9個）の場合

データ：
5, 7, 8, 12, 15, 18, 22, 25, 30

中央値（Q2）は真ん中の  
→ 15

ここから方法が分かれます。


### 方法A：中央値を除く

下半分：
5, 7, 8, 12  
→ Q1 = 7.5

上半分：
18, 22, 25, 30  
→ Q3 = 23.5

IQR = 23.5 − 7.5 = 16


### 方法B：中央値を含める

下半分：
5, 7, 8, 12, 15  
→ Q1 = 8

上半分：
15, 18, 22, 25, 30  
→ Q3 = 22

IQR = 22 − 8 = 14


同じデータでも結果が変わります。

つまり、

> 四分位は「考え方」は同じでも「計算方法」は一意ではない

ということです。

DS検定では、この違いを理解しているかが問われます。


## どんな場面で使う？

### ① ばらつきを見るとき

Q3 − Q1 を  
四分位範囲（IQR）といいます。

これは「真ん中50％の広がり」を表します。

外れ値の影響を受けにくいため、  
実務でもよく使われます。


### ② 箱ひげ図の読み取り

箱ひげ図では、

- 箱の下端＝Q1
- 箱の中央線＝中央値
- 箱の上端＝Q3

DS検定では、  
「箱の長さが長い＝ばらつきが大きい」  
と読み取れるかが問われます。


## よくある誤解・混同

### ① 四分位は必ず1つに決まる？

→ 誤りです。

「四分位は常に一意に決まる」とあれば不正解です。


### ② 四分位＝平均？

→ 違います。

平均は“全体の代表値”  
四分位は“位置の境界”

役割が異なります。


### ③ 奇数個のときの計算方法は固定？

→ これも誤りです。

中央値を含める方法と除く方法があります。

選択肢で  
「必ず◯◯である」と断定していたら注意です。


## まとめ（試験直前用）

- 四分位は「位置」を示す指標  
- Q1・中央値・Q3でデータを4つに分ける  
- 計算方法は複数ある（ここがひっかけ）  
- IQRは“真ん中50％の広がり”  

DS検定では、  
「平均との違い」と「定義が一意でない点」が判断基準になります。


## 公式情報・参考リンク

- [NIST/SEMATECH e-Handbook：Percentiles](https://www.itl.nist.gov/div898/handbook/prc/section2/prc262.htm)
  - パーセンタイルの意味と、求め方が複数あることを確認できます。

## 対応スキル項目（ver.6 データサイエンス）

- **分類**：基礎技術
- **スキルカテゴリ**：科学的解析の基礎
- **サブカテゴリ**：統計数理基礎
- **必須スキル**：◯
- ★ 分散、標準偏差、四分位、パーセンタイルを理解し、目的に応じて適切に使い分けることができる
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
