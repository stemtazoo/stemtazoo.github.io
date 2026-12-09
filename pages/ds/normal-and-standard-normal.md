---
layout: page
title: 標準正規分布と正規分布の違いとは？【DS検定リテラシー】
description: "正規分布を平均と標準偏差によって位置・広がりが変わる左右対称の分布、標準正規分布を平均0・標準偏差1の正規分布として比較します。観測値をZ＝（値－平均）÷標準偏差で標準化し、異なる尺度を共通基準で比べる意味を押さえ、すべての正規分布の平均が0、Z値そのものが確率という誤解を防ぎます。"
permalink: /ds/normal-and-standard-normal/
categories: [data-science]
tags: [ds, statistics]
ds_area: datascience
ds_section: statistics
prev: /ds/interpret-statistics/
next: /ds/pearson-correlation/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/normal-and-standard-normal.png
  width: 1200
  height: 630
  alt: "正規分布を平均と標準偏差で標準化し、平均0・標準偏差1の標準正規分布へ変換する図"
last_modified_at: 2026-12-10
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

- **正規分布**は「平均を中心に左右対称に広がる山型の分布」  
- **標準正規分布**は「平均0・分散1にそろえた特別な正規分布」  
- **Zは標準化された確率変数**であり、確率を求めるための共通スケール

DS検定では  
👉 正規分布の性質  
👉 標準化（Z変換）の意味  
👉 Zを使う理由  

を理解しているかが問われます。


<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/normal-and-standard-normal.png" width="1200" height="630"
       alt="正規分布を平均と標準偏差で標準化し、平均0・標準偏差1の標準正規分布へ変換する図"
       style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

### 正規分布とは？

身長やテストの点数のように、

- 真ん中が多い
- 両端が少ない

という山型の分布です。

中心が「平均」です。


### 標準正規分布とは？

たとえば、

- 平均170cmの身長
- 平均65点のテスト

単位が違うと比較できません。

そこで、

👉 「平均との差が何個分の標準偏差か？」

に変換します。

その結果できるのが  
**標準正規分布（Zの世界）**です。


## 定義・仕組み

### ① 正規分布の公式

正規分布は、次の式で表されます。

$$
f(x)=\frac{1}{\sqrt{2\pi\sigma^2}} 
\exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)
$$

意味だけ押さえましょう。

- μ（ミュー）＝平均
- σ（シグマ）＝標準偏差
- xが平均から離れるほど確率は小さくなる

式の形は覚えなくてよいですが、

👉 **平均と分散で形が決まる**

ことが重要です。


### ② 標準正規分布

標準正規分布は

- 平均 = 0
- 分散 = 1

の正規分布です。

式の形は同じですが、μ=0、σ=1になります。


### ③ 確率変数Zの公式（標準化）

標準化は次の式です。

$$
Z=\frac{X-\mu}{\sigma}
$$

意味は：

- X = 元の値
- μ = 平均
- σ = 標準偏差
- Z = 「平均から何σ離れているか」

つまり、

👉 単位を消して共通スケールに変換する操作

これがZです。


## どんな場面で使う？

### ① 確率を求めるとき

例：
「180cm以上の人はどれくらいか？」

1. Zに変換
2. 標準正規分布表を見る

この流れになります。

DS検定ではこの考え方が問われます。


### ② 異常値の判断

- $\lvert Z\rvert>2$：やや珍しい
- $\lvert Z\rvert>3$：かなり珍しい

品質管理や異常検知で使います。


### ③ 異なる指標の比較

テスト点数と売上のように  
単位が違うデータでも比較できます。


## よくある誤解・混同

### ❌ 正規分布は平均0である  
→ それは標準正規分布だけ。


### ❌ 標準正規分布は別物  
→ 正規分布の特殊ケース。


### ❌ Zは確率そのもの  
→ Zは位置（標準化された値）。  
確率はZから求める。


### DS検定の典型ひっかけ

選択肢で：

- 「正規分布は平均0である」→ ×  
- 「標準正規分布は任意の平均をとる」→ ×  
- 「Zは確率である」→ ×  

と切れるようにしておきましょう。


## まとめ（試験直前用）

- 正規分布は平均μ・標準偏差σで決まる  
- 標準正規分布は μ=0、σ=1  
- Z = (X−μ)/σ で標準化する  
- Zは確率ではなく「位置」  
- DS検定では「なぜ標準化するか」を問われる


## 対応スキル項目（ver.6 データサイエンス）

- **分類**：基礎技術
- **スキルカテゴリ**：科学的解析の基礎
- **サブカテゴリ**：統計数理基礎
- **必須スキル**：◯
- ★ 標準正規分布の平均と分散の値を知っている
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
