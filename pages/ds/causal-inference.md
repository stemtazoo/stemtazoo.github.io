---
layout: page
title: 因果推論とは？相関との違いを整理【DS検定リテラシー】
description: 因果推論を単なる相関ではなく、原因と結果の関係を見極める考え方として整理します。交絡、介入、観察データの限界を押さえ、DS検定の判断ポイントを確認できます。本文では、用語の定義、具体例、似た概念との違い、試験で迷いやすい選択肢の見分け方まで短時間で復習できます。
permalink: /ds/causal-inference/
categories: [data-science]
tags: [ds, statistics]
ds_area: datascience
ds_section: statistics
prev: /ds/z-test/
next: /ds/entropy/
last_modified_at: 2026-11-29

---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

因果推論とは、「ある要因が本当に結果を生み出しているのか」を見極めるための考え方です。

DS検定では、「相関がある＝因果がある」と短絡しない判断力が問われます。


## 直感的な説明

売上が上がったときに、

「広告を出したから売上が伸びた」と言えるでしょうか？

実はそのとき、
- 季節要因
- 景気
- 他部署のキャンペーン  
など、別の要因も影響しているかもしれません。

因果推論とは、
「本当に広告の効果だったのか？」を考えるための枠組みです。

ビジネスの意思決定では、
“理由を取り違える”ことが最大のリスクになります。


## 定義・仕組み

因果推論とは、

> ある原因（処置）が結果にどの程度影響を与えたかを推定すること

です。

ここで重要な考え方が次の3つです。

### ① 処置群と対照群

- **処置群**：施策を受けたグループ  
- **対照群**：施策を受けていないグループ  

この2つを比較することで、
「施策の有無による差」を測ります。

### ② 交絡（こうらく）因子

原因と結果の両方に影響する第三の要因です。

例えば、暑い日にはアイスもビールも売れやすくなると仮定します。

<figure style="box-sizing:border-box;margin:1rem 0;padding:.65rem;border:1px solid #cbd5e1;border-radius:10px;background:#fff;color:#263746;">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 206" width="300" height="206" style="display:block;width:100%;max-width:440px;height:auto;margin:0 auto;" role="img" aria-labelledby="ds-causal-title ds-causal-desc">
    <title id="ds-causal-title">交絡因子によって相関が生じる例</title>
    <desc id="ds-causal-desc">共通の原因である気温の上昇から、アイスの売上とビールの売上へ矢印が伸びる。二つの売上は一緒に増えることがあるが、一方が他方の原因であるとは判断できない。</desc>
    <rect x="77" y="8" width="146" height="52" rx="8" fill="#fff0ce" stroke="#ad8848" stroke-width="1.5"/>
    <g fill="#263746" text-anchor="middle">
      <text x="150" y="27" font-size="13">交絡因子</text>
      <text x="150" y="47" font-size="16" font-weight="700">気温の上昇</text>
    </g>
    <g fill="none" stroke="#475569" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">
      <path d="M105 60 L68 112 M67 103 L68 112 L76 109"/>
      <path d="M195 60 L232 112 M224 109 L232 112 L233 103"/>
    </g>
    <g fill="#263746" font-size="13" text-anchor="middle">
      <text x="46" y="83">売上増加</text>
      <text x="254" y="83">売上増加</text>
    </g>
    <rect x="5" y="112" width="126" height="44" rx="7" fill="#e2eefb" stroke="#527ba5"/>
    <rect x="169" y="112" width="126" height="44" rx="7" fill="#e2eefb" stroke="#527ba5"/>
    <g fill="#263746" font-size="14" text-anchor="middle">
      <text x="68" y="139">アイスの売上</text>
      <text x="232" y="139">ビールの売上</text>
    </g>
    <path d="M68 163 V174 H232 V163" fill="none" stroke="#64748b" stroke-width="1.4"/>
    <text x="150" y="194" text-anchor="middle" fill="#263746" font-size="14" font-weight="700">相関が生じることがある</text>
  </svg>
  <figcaption style="margin:.4rem 0 0;font-size:.9rem;line-height:1.6;">矢印は仮定した因果関係、下の括弧は2つの売上の相関を表します。</figcaption>
</figure>

**見るポイント：** 2本の矢印は、どちらも気温の上昇から出ています。アイスとビールの売上に相関があっても、一方が他方を増やしたとは限りません。相関だけでは直接の因果関係の有無を判断できないため、共通の原因（交絡因子）を考えることが大切です。

### ③ ランダム化比較試験（RCT）

処置群と対照群を**ランダムに割り当てる方法**です。

ランダムに割り当てることで、
交絡因子の影響が両群に平均的に分散されます。

これにより、
「処置の効果だけ」を比較しやすくなります。

DS検定では、このランダム化の意味を理解しているかが重要です。


## どんな場面で使う？

### 使う場面

- マーケティング施策の効果測定
- 医療や政策の効果検証
- A/Bテスト

### 注意が必要な場面

- 単純な前後比較（施策前 vs 施策後）
- 観測データのみでの判断

「売上が上がった＝施策が成功した」と結論づけるのは危険です。

DS検定では、
「外部環境の変化を排除できているか？」が判断基準になります。


## よくある誤解・混同

### ❌ 相関がある＝因果がある  
→ 必ずしも成り立たない

### ❌ 前後比較をすれば因果が分かる  
→ 他の要因を排除できない

### ❌ 対照群は不要  
→ 効果を正しく測れない

DS検定では、

「ランダム化」「対照群」「交絡因子」

この3つを理解していない選択肢が誤りになります。

特に、
「観測データから因果関係を直接証明できる」といった表現は要注意です。


## まとめ（試験直前用）

- 因果推論は「本当にそれが原因か」を考える枠組み  
- 相関と因果は別物  
- 処置群と対照群の比較が基本  
- ランダム化は交絡を平均化するための仕組み  
- 前後比較だけでは因果は確定できない  

DS検定では  
「外部要因を排除できているか？」を常に確認する。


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
