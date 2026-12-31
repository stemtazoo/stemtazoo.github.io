---
layout: page
title: スライスとダイスの違いとは？BIツールの基本操作を整理【DS検定】
description: "スライスは1つの次元の値を固定し、ダイスは複数の次元の値や範囲を指定して多次元データの一部を切り出す操作です。年・地域・商品の売上データを使い、対象データ数と合計の変化を体験し、ピボット、フィルター、ドリルダウンとの違いをDS検定向けに整理します。"
permalink: /ds/slice-dice/
categories: [data-science]
tags: [ds, visualization]
ds_area: datascience
ds_section: visualization
prev: /ds/pivot/
next: /ds/visualization-basic-perspectives/
last_modified_at: 2026-12-31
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

- **スライス（Slice）**：多次元データから、1つの次元の値を固定して断面を切り出す操作。
- **ダイス（Dice）**：複数の次元の値や範囲を指定し、部分的なデータのかたまり（部分キューブ）を切り出す操作。

DS検定の関連用語を区別するには、**対象データを絞るのか、集計粒度を変えるのか、表示する軸を変えるのか**を判断します。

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

BIツールでは、大量のデータから知りたい部分を取り出して分析します。例えば、年・地域・商品別の売上を比較する場面を考えます。

- 東京のデータだけを見る → スライス（地域という1つの次元）
- 東京かつ2024年のデータを見る → ダイス（地域と年の2つの次元）
- 地域を行、商品を列にした表を、商品を行、地域を列に変更する → ピボット（軸の入れ替え）

スライスとダイスは対象範囲を絞ります。ピボットは対象範囲を変えず、見方を変えます。

## 定義・仕組み

BIツールが扱う多次元データには、年・地域・商品などの**次元（分類の軸）**と、売上などの**測定値（集計する数値）**があります。OLAPでは、このような多次元データをキューブとして扱えます。

### スライス（Slice）

例えば地域を東京に固定すると、年と商品の組み合わせを残した断面が得られます。年を2024年に固定する切り出し方もスライスの例です。

### ダイス（Dice）

複数次元に選択条件を設定し、元のキューブの一部分を取り出します。例えば地域を東京、年を2023〜2024年、商品をAに絞ります。複数の値や範囲を指定することもできます。

条件式の個数だけでなく、**どの次元を指定しているか**に注目しましょう。同じ地域の条件に複数の候補があっても、それだけで複数次元を指定したことにはなりません。

### ピボット（Pivot）

同じ範囲のデータを、地域別から商品別など、行と列の軸を入れ替えて見直す操作です。ピボットだけではデータの対象範囲や合計は変わりません。

## どんな場面で使う？

- **スライス**：特定の地域だけ、または特定の年度だけを分析したい。
- **ダイス**：地域と年、商品と期間などを組み合わせ、分析対象を限定したい。
- **ピボット**：同じ売上を地域別・商品別の異なる向きから比較したい。

### 触って覚える：同じ売上データを切り替える

年・地域・商品の3次元からなる架空の売上データです。商品A・Bそれぞれのセルが1件の測定値（万円）を表します。「対象セル数」は選んだ測定値の個数、「売上合計」は選んだセルの金額を足した値です。

まず「スライス（東京）」を押し、元の全体と比べて何が減るか確認しましょう。次に「ダイス（東京・2024年）」と「ピボット（全体）」を押し、対象の絞り込みと軸の入れ替えを比較します。各操作は同じ全体データから開始します。

<style>
#ds-slice-dice-demo { box-sizing:border-box; max-width:100%; padding:12px; margin:16px 0 24px; border:1px solid #a7b4c7; border-radius:10px; }
#ds-slice-dice-demo .sd-controls { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:8px; margin:0 0 12px; }
#ds-slice-dice-demo button { min-width:0; min-height:44px; padding:8px; font:inherit; line-height:1.4; white-space:normal; overflow-wrap:anywhere; border:1px solid #52667a; border-radius:6px; background:#f4f7fa; color:#182b40; cursor:pointer; }
#ds-slice-dice-demo button[aria-pressed="true"] { background:#184c85; color:#fff; border-color:#184c85; font-weight:bold; }
#ds-slice-dice-demo button:focus-visible { outline:3px solid #db8a00; outline-offset:2px; }
#ds-slice-dice-demo button:disabled { cursor:default; opacity:.7; }
#ds-slice-dice-demo .sd-result { margin:0 0 10px; padding:10px; border-radius:6px; background:#eaf4ff; color:#173452; overflow-wrap:anywhere; }
#ds-slice-dice-demo table { display:table; width:100%; max-width:100%; table-layout:fixed; border-collapse:collapse; margin:0 0 8px; }
#ds-slice-dice-demo th, #ds-slice-dice-demo td { min-width:0; padding:6px 4px; text-align:center; font-size:inherit; white-space:normal; overflow-wrap:anywhere; }
#ds-slice-dice-demo caption { caption-side:top; text-align:left; margin-bottom:6px; font-weight:bold; }
#ds-slice-dice-demo .sd-note { margin:8px 0 0; }
</style>

<div id="ds-slice-dice-demo" role="region" aria-label="スライス・ダイス・ピボットの売上比較">
  <div class="sd-controls" role="group" aria-label="操作を選択">
    <button type="button" data-mode="all" aria-pressed="true" disabled>全体（リセット）</button>
    <button type="button" data-mode="slice" aria-pressed="false" disabled>スライス（東京）</button>
    <button type="button" data-mode="dice" aria-pressed="false" disabled>ダイス（東京・2024年）</button>
    <button type="button" data-mode="pivot" aria-pressed="false" disabled>ピボット（全体）</button>
  </div>
  <p class="sd-result" data-result role="status" aria-live="polite" aria-atomic="true">全体：対象セル数 8 / 8、売上合計 760万円。条件なし。</p>
  <table>
    <caption>売上データ（万円）：地域 × 商品</caption>
    <thead><tr><th scope="col">年</th><th scope="col">地域</th><th scope="col">商品A</th><th scope="col">商品B</th></tr></thead>
    <tbody>
      <tr><td>2023</td><td>東京</td><td>70</td><td>90</td></tr>
      <tr><td>2023</td><td>大阪</td><td>80</td><td>60</td></tr>
      <tr><td>2024</td><td>東京</td><td>100</td><td>110</td></tr>
      <tr><td>2024</td><td>大阪</td><td>130</td><td>120</td></tr>
    </tbody>
  </table>
  <p class="sd-note" data-note>スライスやダイスでは対象セルが減ります。ピボットでは行・列の見方だけを変えます。</p>
  <noscript><p>操作にはJavaScriptが必要です。次の結果例を確認してください。</p></noscript>
</div>
<script src="{{ '/assets/js/ds-slice-dice-visualizer.js' | relative_url }}" defer></script>

結果例：東京だけなら4セル・370万円、東京かつ2024年なら2セル・210万円です。全体をピボットしても8セル・760万円は変わりません。

## よくある誤解・混同

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="ds-slice-dice-operations-c0">操作</th><th scope="col" role="columnheader" id="ds-slice-dice-operations-c1">判断のポイント</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="ds-slice-dice-operations-r0" headers="ds-slice-dice-operations-c0">スライス</th><td role="cell" headers="ds-slice-dice-operations-r0 ds-slice-dice-operations-c1"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>1つの次元で断面を選ぶ</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-slice-dice-operations-r1" headers="ds-slice-dice-operations-c0">ダイス</th><td role="cell" headers="ds-slice-dice-operations-r1 ds-slice-dice-operations-c1"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>複数の次元で部分キューブを選ぶ</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-slice-dice-operations-r2" headers="ds-slice-dice-operations-c0">フィルター</th><td role="cell" headers="ds-slice-dice-operations-r2 ds-slice-dice-operations-c1"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>条件に合うデータに絞る</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-slice-dice-operations-r3" headers="ds-slice-dice-operations-c0">ピボット</th><td role="cell" headers="ds-slice-dice-operations-r3 ds-slice-dice-operations-c1"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>行・列などの表示軸を変える</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-slice-dice-operations-r4" headers="ds-slice-dice-operations-c0">ドリルダウン</th><td role="cell" headers="ds-slice-dice-operations-r4 ds-slice-dice-operations-c1"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>年別から月別など、より詳細な粒度に移る</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="ds-slice-dice-operations-r5" headers="ds-slice-dice-operations-c0">ドリルアップ</th><td role="cell" headers="ds-slice-dice-operations-r5 ds-slice-dice-operations-c1"><span class="study-comparison__label" aria-hidden="true">判断のポイント</span>詳細から上位の集計粒度に戻る</td></tr>
  </tbody>
</table>

### 「一定の条件で絞り込み表示する」はダイス？

条件に合うデータを絞る、という説明だけでは操作を一意に特定できません。一般にフィルターは条件による絞り込みであり、OLAPのダイスも複数次元の条件で絞り込む操作です。

例えばPower BIのスライサーはレポートを絞り込むための操作部品です。実際の製品名や画面上の機能名と、OLAPの概念としてのダイスを混同しないようにしましょう。試験では設問全体の文脈、指定された次元、他の選択肢を確認します。

### ピボットやドリルダウンとの違い

ピボットは表示する軸を変え、ドリルダウンは集計粒度を詳細にします。いずれも単に複数次元の範囲を絞るダイスとは目的が異なります。

他の操作をまとめて復習したいときは、[BIツール操作チートシート](/ds/bi-operations-cheatsheet/)で7種類の操作を見比べましょう。

## 確認問題

### 問題1

年・地域・商品を次元とする売上キューブで、地域を東京、商品をAに指定して取り出す操作として、最も適切なものはどれか。

- ア：スライス
- イ：ダイス
- ウ：ピボット
- エ：ドリルダウン

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- ア：1つの次元を固定する場合に該当します。
- イ：地域と商品という複数の次元を指定するため、ダイスです。
- ウ：行・列などの表示軸を変える操作です。
- エ：より詳細な集計粒度に移る操作です。

</details>

### 問題2

地域別・商品別の売上表で、対象範囲を変えずに行と列を入れ替える操作として、最も適切なものはどれか。

- ア：フィルター
- イ：ダイス
- ウ：ドリルアップ
- エ：ピボット

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：エ**

- ア：条件によって表示対象を絞る操作です。
- イ：複数の次元の値や範囲を指定する操作です。
- ウ：詳細から集計へ粒度を上げる操作です。
- エ：表示軸を入れ替えて同じデータを別の視点から見る操作です。

</details>

## まとめ（試験直前用）

- スライス：1つの次元を固定して断面を切り出す。
- ダイス：複数の次元を指定し、部分キューブを切り出す。
- ピボット：表示軸を変える。対象データや合計は変えない。
- ドリルダウン・ドリルアップ：集計粒度を変える。
- フィルター：条件で絞る一般的な操作。操作名は設問の文脈から判断する。

## 公式情報・参考リンク

- [IBM：What is OLAP?](https://www.ibm.com/think/topics/olap)
  - Slice and dice、Pivot、Drill-downなどの多次元分析操作の区別を確認できます。
- [Microsoft Learn：Power BIのスライサー](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-slicer-visual)
  - レポートの表示対象を絞り込むスライサーの役割を確認できます。OLAPの操作概念と製品の機能名は区別しましょう。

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
