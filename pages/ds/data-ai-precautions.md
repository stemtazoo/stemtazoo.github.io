---
layout: page
title: "データ・AI利活用における留意事項とは？【DS検定リテラシー】"
description: "データ・AIの利用で注意する倫理、個人情報保護、公平性、セキュリティをDS検定向けに整理します。生成AIの出力を原典と照合し、共有できるか判断する手順も確認できます。"
permalink: /ds/data-ai-precautions/
categories: [ai-utilization]
tags: [ds, ai-use, literacy, ethics, security, ai, gdpr, cheatsheet]
ds_area: foundation
ds_section: action-norms
prev: /ds/weak-strong-ai/
last_modified_at: 2026-12-08
---

<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

（数理・データサイエンス・AI リテラシーレベル モデルカリキュラム対応）


## まず結論

データ・AI利活用における留意事項とは、

**データやAIを使うときに守るべき倫理・法律・セキュリティの理解**です。

DS検定では、

- 個人情報保護
- AI倫理
- データバイアス
- セキュリティ

が重要テーマです。


## 直感的な説明

データやAIは便利ですが、

**使い方を間違えると社会的リスクになる**

ということを理解する分野です。

- 個人情報の流出
- 差別的AI
- 説明できないAI
- データ改ざん

これらを防ぐ視点が問われます。


## 定義・仕組み


### 学修目標

- 個人情報保護法やEU一般データ保護規則（GDPR）など、データを取り巻く国際的な動きを理解する  
- データ・AIを利活用する際に求められるモラルや倫理について理解する  
- データ駆動型社会における脅威（リスク）について理解する  
- 個人のデータを守るために留意すべき事項を理解する  


## 3-1. データ・AIを扱う上での留意事項


### ELSI

- Ethical, Legal and Social Issues  

倫理・法的・社会的課題を指します。


### 個人情報保護・GDPR

- 個人情報保護法  
- EU一般データ保護規則（GDPR）  
- 忘れられる権利  
- オプトアウト  


### データ管理

- データのねつ造  
- 改ざん  
- 盗用  
- プライバシー保護  


### AI社会原則

- 公平性  
- 説明責任  
- 透明性  
- 人間中心の判断  


### バイアス問題

- データバイアス  
- アルゴリズムバイアス  


### AIサービスの責任論

- AIの判断責任は誰が負うのか  


### 負の事例

- データ・AI利活用における失敗事例  


## 3-2. データを守る上での留意事項


### 情報セキュリティの三要素

- 機密性（Confidentiality）
- 完全性（Integrity）
- 可用性（Availability）


### セキュリティ対策

- 匿名加工情報  
- 暗号化  
- パスワード管理  
- 悪意ある情報搾取  


### 情報漏洩事例

- セキュリティ事故の実例理解  


## どんな場面で使う？

### 生成AIで作った案内文を共有する前に確認する

架空の公共施設で、貸出案内の草稿を生成AIで作ったとします。草稿に「受付は午後7時まで」とありました。この文を公開できるかは、事実の確認と、共有のルールの両方で判断します。

1. **原典を開く。** 施設の公式案内を開き、最新版か、対象施設・曜日・期間が合っているかを確認します。生成AIが示した引用元も、実在し、該当箇所があるか確かめます。
2. **確認できた情報を使う。** 公式案内で受付終了が午後6時と確認できたら草稿を修正します。時間を確認できない場合は掲載を保留し、施設の担当者に確認します。
3. **共有してよいか判断する。** 草稿に非公開情報や利用者を特定できる情報が入っていないか確認し、公開範囲や確認担当を定めた組織のルールに沿って公開します。

根拠がない内容をもっともらしく出す仕組みと対策は[ハルシネーション](/ds/hallucination/)で確認できます。利用目的や共有範囲の判断は[データガバナンス](/ds/data-governance/)を参照してください。


## よくある誤解

❌ データを匿名化すれば安全  
→ 再識別リスクがある

❌ AIは中立  
→ データ次第で偏る

❌ セキュリティはIT部門の仕事  
→ 利用者全員の責任

❌ 法律は海外の話  
→ GDPRは日本企業にも影響

AIの開発・提供・利用で求められる基本的な取組は、内閣府の[人工知能関連技術の研究開発及び活用の適正性確保に関する指針](https://www8.cao.go.jp/cstp/ai/ai_guideline/ai_guideline.html)で確認できます。


## まとめ（試験直前用）

データ・AI利活用の留意事項のポイントは：

- 倫理・法律（ELSI）
- 個人情報保護・GDPR
- AIバイアス
- 情報セキュリティ三要素
- 生成AIの出力は原典を確認し、共有範囲も確認する

DS検定では、

**「安全に使えるか？」**

という視点が問われます。

## 公式情報・参考リンク

- [2024年改訂モデルカリキュラム（PDF）](https://www.mi.u-tokyo.ac.jp/consortium/pdf/model_literacy_20240222.pdf)
  - 17〜18ページに、事実を確認してから利用する学修目標と、生成AIの留意事項が示されています。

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
