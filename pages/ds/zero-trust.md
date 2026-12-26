---
layout: page
title: ゼロトラストとは？考え方と従来型セキュリティとの違い【DS検定リテラシー】
description: "ゼロトラストは、社内ネットワークにいるという理由だけで利用者や端末を信頼せず、アクセス要求ごとに認証・認可を評価する考え方です。クラウドやリモートワークでの利用を例に、最小権限・端末状態の確認・継続的な監視の役割を整理し、境界防御や多要素認証単独との違いを解説します。"
permalink: /ds/zero-trust/
categories: [business]
tags: [ds, security, design]
ds_area: foundation
ds_section: security
prev: /ds/vpn-ssh/
next: /ds/activation-functions-hidden-layer/
last_modified_at: 2026-12-26
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

ゼロトラスト（Zero Trust）とは、  
**「社内だから安全」といったネットワーク位置だけの暗黙の信頼を置かず、アクセス要求ごとに認証・認可を評価するセキュリティの考え方**です。

DS検定では、従来型の「境界防御」との違いを理解しているかが問われます。


## 直感的な説明

従来のセキュリティは、

> 社内ネットワーク＝安全  
> 社外ネットワーク＝危険  

という考え方でした。

しかし、クラウド利用やリモートワークが増えた現在では、

- 社内からでも不正アクセスは起こる
- 端末がマルウェア感染している可能性もある

そこで登場したのがゼロトラストです。

> 「誰も信用しない」  
> 「毎回確認する」

という発想です。


## 定義・仕組み

ゼロトラストの基本原則は、

- アクセス要求ごとに認証・認可を評価する
- 最小限の権限のみ与える
- 継続的に監視する

重要なのは、

> ネットワークの内外で区別しない

という点です。

そのために、

- 多要素認証（MFA）
- デバイス状態チェック
- アクセスログ監視
- 最小権限設計（Least Privilege）

などを組み合わせます。


## どんな場面で使う？

### ビジネス環境

- クラウドサービス利用
- リモートワーク
- 社外からの社内システムアクセス
- API連携

データサイエンス業務では、

- 顧客データ
- 機密分析データ
- AIモデル資産

などを守る必要があります。

ゼロトラストは、クラウド利用やリモートアクセスの広がりとともに重要性が高まっているセキュリティの考え方です。


## よくある誤解・混同

### ① 「完全に信用しない」＝何も使えない？

違います。  
「毎回確認する」という意味です。


### ② ファイアウォールを強化すればゼロトラスト？

境界防御の強化は従来型です。

ゼロトラストは  
「境界に依存しない」考え方です。


### ③ MFA＝ゼロトラスト？

MFAは手段の一つです。  
ゼロトラストは「思想・設計原則」です。

DS検定では  
「ゼロトラストは特定の製品名である」といった選択肢があれば誤りです。


## まとめ（試験直前用）

- ゼロトラスト＝ネットワーク位置だけを理由に暗黙の信頼を置かない
- 社内外を区別しない
- 最小権限＋継続監視
- MFAは手段の一つ

迷ったら、

> 「これは境界を信用していないか？」

で判断してください。


## 公式情報・参考リンク

- [NIST SP 800-207 - Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)
  - NISTによるゼロトラストアーキテクチャの基礎文書です。ネットワーク上の場所だけを理由に暗黙の信頼を与えず、ユーザー・端末・資源ごとにアクセスを評価する考え方を整理しています。


## 対応スキル項目（ver.6 基盤）

- **位置づけ**：セキュリティ設計の補助学習
- **関連領域**：ITセキュリティ
- **★1直接対応**：なし
- ver.6 基盤の★1ではマルウェア等による深刻なリスク理解が直接項目ですが、この用語自体は★1の直接項目ではありません。セキュリティ判断を補う関連テーマとして整理します。
- [ver.6 ★1スキルチェックで確認する](/ds/foundation-skillcheck/)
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
