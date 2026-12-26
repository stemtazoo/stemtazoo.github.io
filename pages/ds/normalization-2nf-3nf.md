---
layout: page
title: 第2正規化と第3正規化の違いを整理（候補キーから考える）【DS検定】
description: "第2正規化（2NF）は候補キーの一部に依存する非キー属性を分離し、第3正規化（3NF）は候補キーから非キー属性への推移的な依存を解消します。学生・科目の表で候補キーを先に特定し、学生名が学生IDだけで決まるケースと、学部IDを経由する依存を見分ける順序を確認します。"
permalink: /ds/normalization-2nf-3nf/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/normalization-2nf-3nf.png
  width: 1200
  height: 630
  alt: "複合候補キーの学生IDと科目IDのうち学生IDだけで学生名が決まる部分関数従属と、学生IDから学部IDを経て学部名が決まる推移的関数従属の比較"
categories: [data-engineering]
tags: [ds, data-structure, database]
ds_area: dataengineering
ds_section: data-structure
prev: /ds/foreign-key/
next: /ds/nosql-datastore/
last_modified_at: 2026-12-26
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

第2正規化は「候補キーの一部にだけ依存する非キー属性がないか」を確認するもの、第3正規化は「候補キーから非キー属性への推移的な依存がないか」を確認するものです。
DS検定では「どの依存関係がどの正規形違反か」を判断できるかが問われます。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/normalization-2nf-3nf.png" width="1200" height="630" alt="複合候補キーの学生IDと科目IDのうち学生IDだけで学生名が決まる部分関数従属と、学生IDから学部IDを経て学部名が決まる推移的関数従属の比較" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

正規化は「データの重複や矛盾を防ぐ整理ルール」です。

イメージとしては、

- 第2正規化：  
  「セット販売なのに、片方だけで決まる情報が混ざっていないか？」

- 第3正規化：  
  「担当者を通して間接的に決まる情報が、同じ表に入っていないか？」

というチェックです。

たとえば、

| 学生ID | 科目ID | 学生名 | 点数 |

この表は「学生 × 科目」の成績を表しています。

しかし、

- 学生ID → 学生名

が成り立つなら、  
「学生名」は学生だけで決まる情報です。

このとき、  
キーの一部（学生ID）だけで決まる列があるため、第2正規化違反になります。


## 定義・仕組み

### まず候補キーを決める

正規化は、まず候補キーを決めないと始まりません。

候補キーとは：

> その表の1行を一意に決められる最小の属性（またはその組）

例：

| 学生ID | 科目ID | 点数 |

この表が「学生 × 科目」の成績なら、

- 学生IDだけでは1行は決まらない
- 科目IDだけでも決まらない
- 学生IDと科目IDの組なら決まる

よって候補キーは：

（学生ID, 科目ID）  
＝ 複合候補キー


### 第2正規化（2NF）

条件：

1. 第1正規形である
2. 非キー属性が、候補キーの一部にだけ依存していない

つまり、

> 複合候補キーの一部 → 非キー属性

があると2NF違反です。

例：

| 学生ID | 科目ID | 学生名 | 点数 |

- 候補キー： (学生ID, 科目ID)
- 学生ID → 学生名

これは「キーの一部依存」  
→ 2NF違反


### 第3正規化（3NF）

条件：

1. 第2正規形である
2. 候補キーから非キー属性への推移的関数従属がない

DS検定の基本的な表では、次の形を見つけると判断しやすくなります。

> 非キー → 非キー

があると3NF違反です。

例：

| 学生ID | 学部ID | 学部名 |

- 学生IDがキー
- 学部ID → 学部名

ここで、

- 学部IDは非キー
- 学部名も非キー

学生ID → 学部ID → 学部名
→ 候補キーから学部名が間接的に決まるため、3NF違反（推移的従属）

※ 厳密な第3正規形には候補キーや主属性を含む条件がありますが、DS検定の基本問題では、まず「キー → 非キー → 非キー」という推移的な依存を見抜けるようにします。


## どんな場面で使う？

- データベース設計
- マスターデータの整理
- BIやデータ分析基盤の構築
- 重複データによる更新ミスの防止

DS検定では、

- 「この表は第2正規形か？」
- 「どの依存関係が問題か？」

と問われることが多いです。

計算は出ません。

判断問題です。


## よくある誤解・混同

### ① 候補キーと複合キーの混同

- 候補キー ＝ 1行を決められるもの
- 複合キー ＝ 複数列で構成されたキー

「複合キー＝候補キー」ではありません。  
複合キーは候補キーの一種です。


### ② 2NFと3NFを同時に考えてしまう

正しい順番は：

1. 候補キーを決める
2. 部分関数従属（2NF）を見る
3. 推移的従属（3NF）を見る

DS検定では  
「いきなり3NFの話をしている選択肢」は要注意です。


### ③ 列が2つあるから複合キーだと思ってしまう

誤りです。

「1行を決めるのに2つ必要なとき」に複合キーになります。


## まとめ（試験直前用）

- 候補キー＝1行を一意に決める最小属性
- 2NF＝キーの一部依存を禁止
- 3NF＝候補キーから非キー属性への推移的従属をなくす
- 正規化は必ず「キー決定→2NF→3NF」の順
- DS検定では依存関係の種類を見抜けるかがポイント


## 対応スキル項目（ver.6 データエンジニアリング）

- **分類**：データエンジニアリング
- **スキルカテゴリ**：データ構造
- **サブカテゴリ**：テーブル定義
- **必須スキル**：—
- ★ 正規化手法（第一正規化～第三正規化）を用いてテーブルを正規化できる
- [ver.6 ★1スキルチェックで確認する](/ds/engineering-skillcheck/)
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
