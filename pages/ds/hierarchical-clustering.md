---
layout: page
title: 階層クラスター分析とは？手法の違いまで整理【DS検定】
description: "階層クラスター分析は、手法の違いまで整理を理解するための基本テーマです。DS検定で問われる定義、具体例、似た概念との違い、選択肢の見分け方を整理します。主要な混同パターンや実務での読み取り方も確認します。初学者が迷いやすい判断ポイントも確認します。"
permalink: /ds/hierarchical-clustering/
categories: [data-science]
tags: [ds, modeling]
ds_area: datascience
ds_section: modeling
prev: /ds/curse-of-dimensionality/
next: /ds/kernel/
last_modified_at: 2026-11-30
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

- 階層クラスター分析とは、データを段階的にまとめたり分割したりして「似ているグループ」を作る手法です。  
- DS検定では「どの基準でクラスタを結合するか」を判断できるかが問われます。


## 直感的な説明

たとえば、顧客を「なんとなく似ている人同士」でまとめたいとします。

最初は全員バラバラですが、

- まず一番似ている2人をまとめる  
- 次に、そのグループと別の人をまとめる  
- さらに大きなグループにしていく  

このように、**少しずつグループを作っていく**のが階層クラスター分析です。

ポイントは  
「どの2つをくっつけるか？」を決めるルールが複数あることです。

DS検定では、  
👉 手法の名前と“結合基準”を正しく対応させられるか  
がよく問われます。


## 定義・仕組み

階層クラスター分析には大きく2種類あります。

### ① 凝集型（ボトムアップ型）
- 小さなクラスタから始めて
- だんだん大きくしていく方法

DS検定では基本的にこちらが問われます。


### 結合基準（リンケージ）の違い

クラスタ同士を結合する基準には代表的に次があります。

- **最短距離法（単連結法）**  
  → 2つのクラスタの中で「最も近い2点」の距離で判断  

- **最長距離法（完全連結法）**  
  → 「最も遠い2点」の距離で判断  

- **重心法**  
  → クラスタの中心同士の距離で判断  

- **ウォード法**  
  → クラスタを結合したときに増えるクラスタ内の偏差平方和（SSE）を最小にする  


### ウォード法の本質

ウォード法は

> 「クラスタ内のばらつきの増加を最小にする」

方法です。

言い換えると、

- クラスタ内をできるだけ均質に保つ
- ばらつきが急に大きくならないようにする

という考え方です。

DS検定では  
「変動の増加を最小にする」  
という表現が出たらウォード法です。


### 触って覚える：結合基準の違い

同じ2つのクラスタA・B（各3点）を使って、結合基準を比較します。最短距離法・最長距離法・重心法はユークリッド距離を使います。ウォード法は、結合によるクラスタ内の偏差平方和（SSE）の増加量を使います。SSEとは、各点から所属クラスタの重心までの距離を二乗して足した値です。

まず「最長距離法」を選び、オレンジ色の線が結ぶ点と数値の変化を確認しましょう。

<link rel="stylesheet" href="{{ '/assets/css/ds-linkage-demo.css' | relative_url }}">
<div id="ds-linkage-demo">
  <label for="ds-linkage-method"><strong>結合基準</strong></label>
  <select id="ds-linkage-method">
    <option value="single">最短距離法</option>
    <option value="complete">最長距離法</option>
    <option value="centroid">重心法</option>
    <option value="ward">ウォード法</option>
  </select>
  <div class="linkage-result" aria-live="polite">
    <span data-linkage-label>最も近い2点の距離</span>
    <strong data-linkage-number>3.00</strong>
    <p data-linkage-reason>A3とB1の距離を使います。</p>
  </div>
  <figure>
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 228" width="320" height="228" role="img" aria-labelledby="ds-linkage-title ds-linkage-desc">
      <title id="ds-linkage-title">クラスタAとBの結合基準</title>
      <desc id="ds-linkage-desc">各3点を同じ尺度で配置し、選択した基準に応じて点同士、重心同士、または結合後の重心への線を表示します。数値と意味は図の前後にも表示します。</desc>
      <g data-linkage-separate>
        <ellipse cx="80" cy="134" rx="54" ry="56" fill="#e2eefb" stroke="#527ba5"/>
        <ellipse cx="240" cy="134" rx="54" ry="56" fill="#e2f2e9" stroke="#4c806d"/>
      </g>
      <rect data-linkage-merged x="22" y="74" width="276" height="120" rx="25" fill="#fff0ce" stroke="#ad8848" stroke-dasharray="5 3" visibility="hidden"/>
      <g fill="#263746" font-size="14" font-weight="700" text-anchor="middle"><text x="80" y="32">クラスタA</text><text x="240" y="32">クラスタB</text></g>
      <g data-linkage-ward-lines visibility="hidden" stroke="#94601e" stroke-width="1.5" stroke-dasharray="4 3">
        <path d="M48 166 L160 134"/><path d="M80 102 L160 134"/><path d="M112 134 L160 134"/><path d="M208 134 L160 134"/><path d="M240 102 L160 134"/><path d="M272 166 L160 134"/>
      </g>
      <line data-linkage-line x1="112" y1="134" x2="208" y2="134" stroke="#94601e" stroke-width="3"/>
      <g data-linkage-centers visibility="hidden" stroke="#263746" stroke-width="2.5"><path d="M73 134 H87 M80 127 V141 M233 134 H247 M240 127 V141"/></g>
      <g data-linkage-merged-center visibility="hidden" stroke="#94601e" stroke-width="3"><path d="M153 134 H167 M160 127 V141"/></g>
      <circle cx="48" cy="166" r="5.5" fill="#527ba5"/><text x="48" y="186" fill="#263746" font-size="12" text-anchor="middle">A1</text>
      <circle cx="80" cy="102" r="5.5" fill="#527ba5"/><text x="80" y="90" fill="#263746" font-size="12" text-anchor="middle">A2</text>
      <circle cx="112" cy="134" r="5.5" fill="#527ba5"/><text x="112" y="122" fill="#263746" font-size="12" text-anchor="middle">A3</text>
      <circle cx="208" cy="134" r="5.5" fill="#4c806d"/><text x="208" y="122" fill="#263746" font-size="12" text-anchor="middle">B1</text>
      <circle cx="240" cy="102" r="5.5" fill="#4c806d"/><text x="240" y="90" fill="#263746" font-size="12" text-anchor="middle">B2</text>
      <circle cx="272" cy="166" r="5.5" fill="#4c806d"/><text x="272" y="186" fill="#263746" font-size="12" text-anchor="middle">B3</text>
      <text data-linkage-caption x="160" y="214" fill="#263746" font-size="13" text-anchor="middle">最も近い2点を結ぶ</text>
    </svg>
    <figcaption>青：A、緑：B、オレンジ：選択した基準。十字は重心を表します。</figcaption>
  </figure>
  <div class="linkage-calc">
    <strong>計算の内訳</strong>
    <p data-linkage-detail>A3とB1：横の差3、縦の差0。</p>
    <p data-linkage-formula>√(3² + 0²) = 3.00</p>
  </div>
  <button type="button" data-linkage-reset>最初から</button>
</div>
<script defer src="{{ '/assets/js/ds-linkage-demo.js' | relative_url }}"></script>

<noscript><p>この例では最短距離3、最長距離7、重心間距離5、ウォード法の偏差平方和増加量37.5です。ウォード法の値は距離とは単位が異なります。</p></noscript>

**見るポイント：** 同じ点の配置でも、基準によって比較する値が変わります。ウォード法は偏差平方和の増加量が最小になる組を選びます。この教材は2クラスタ間の基準値の比較であり、複数の結合候補から次の組を選ぶ処理やデンドログラムの生成は省略しています。

## どんな場面で使う？

### 使う場面

- 顧客セグメントの可視化
- 商品分類
- アンケートの傾向分析
- 遺伝子データの分類

特に  
「何個に分けるか決めていない」場合に有効です。

デンドログラム（樹形図）で
どこで切るかを後から決められるのが特徴です。


### 注意すべき場面

- データ数が非常に多い場合（計算コストが高い）
- 事前にクラスタ数を決めたい場合（→ k-meansの方が適切）


## よくある誤解・混同

### ① k-meansとの違い

DS検定ではよく混同させてきます。

<table class="study-comparison study-comparison--pair" role="table">
  <thead role="rowgroup">
    <tr role="row">
      <th id="ds-hclust-kmeans-c0" scope="col" role="columnheader">比較項目</th>
      <th id="ds-hclust-kmeans-c1" scope="col" role="columnheader">階層クラスター分析</th>
      <th id="ds-hclust-kmeans-c2" scope="col" role="columnheader">k-means</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="ds-hclust-kmeans-r0" scope="row" role="rowheader" headers="ds-hclust-kmeans-c0">クラスタの作り方</th>
      <td role="cell" headers="ds-hclust-kmeans-r0 ds-hclust-kmeans-c1"><span class="study-comparison__label" aria-hidden="true">階層クラスター分析</span>段階的に結合</td>
      <td role="cell" headers="ds-hclust-kmeans-r0 ds-hclust-kmeans-c2"><span class="study-comparison__label" aria-hidden="true">k-means</span>最初にクラスタ数を決める</td>
    </tr>
    <tr role="row">
      <th id="ds-hclust-kmeans-r1" scope="row" role="rowheader" headers="ds-hclust-kmeans-c0">デンドログラム</th>
      <td role="cell" headers="ds-hclust-kmeans-r1 ds-hclust-kmeans-c1"><span class="study-comparison__label" aria-hidden="true">階層クラスター分析</span>デンドログラムあり</td>
      <td role="cell" headers="ds-hclust-kmeans-r1 ds-hclust-kmeans-c2"><span class="study-comparison__label" aria-hidden="true">k-means</span>なし</td>
    </tr>
    <tr role="row">
      <th id="ds-hclust-kmeans-r2" scope="row" role="rowheader" headers="ds-hclust-kmeans-c0">結合・分類の基準</th>
      <td role="cell" headers="ds-hclust-kmeans-r2 ds-hclust-kmeans-c1"><span class="study-comparison__label" aria-hidden="true">階層クラスター分析</span>結合基準が複数</td>
      <td role="cell" headers="ds-hclust-kmeans-r2 ds-hclust-kmeans-c2"><span class="study-comparison__label" aria-hidden="true">k-means</span>平均距離ベース</td>
    </tr>
  </tbody>
</table>

👉 「クラスタ数を事前に決める」と書いてあったら  
階層クラスターではありません。


### ② 各リンケージの混同

DS検定での典型的なひっかけ：

- 「最も近い距離で結合」→ 最短距離法  
- 「最も遠い距離で結合」→ 最長距離法  
- 「重心間距離」→ 重心法  
- 「変動（分散）の増加を最小」→ ウォード法  

この対応を正確に切り分けられることが重要です。


## まとめ（試験直前用）

- 階層クラスター分析は段階的にグループを作る手法  
- 凝集型が基本（小→大）  
- ウォード法＝ばらつきの増加を最小  
- クラスタ数を最初に決めるのは k-means  
- 「結合基準」と「手法名」を対応させて覚える


## 対応スキル項目（ver.6 データサイエンス）

- **位置づけ**：階層クラスタリング手法の補助学習
- **★1直接対応**：なし
- ver.6の★1一覧にはこのテーマと同一の直接項目がないため、試験理解を補う関連テーマとして整理します。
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
