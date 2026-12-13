---
layout: page
title: RPOとRTOの違いとは？データ損失と復旧時間で整理【DS検定】
description: "RPOは許容するデータ損失の時間的範囲、RTOは業務の復旧までの目標時間を示す指標です。ネット銀行と社内分析レポートの例から、バックアップやレプリケーションの設計を業務の重要度に合わせて考えます。BCPや可用性設計で過剰な構成を選ばないための判断基準も整理します。"
permalink: /ds/rpo-rto/
categories: [business]
tags: [ds, design]
ds_area: dataengineering
ds_section: environment-setup
prev: /ds/risk-management/
next: /ds/access-control-list/
last_modified_at: 2026-12-14
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

- **RPOとRTOは「どこまで失ってよいか」と「どれだけ止めてよいか」を決める指標。**
- RPOは**データ損失**、RTOは**復旧までの時間**を見る。
- DS検定では「最強構成を選ぶ問題」ではなく、「業務に照らして妥当な設計を判断させる問題」として問われることが多い。


## 直感的な説明

システム障害が起きたとき、考えることは2つだけです。

1. データはどこまで失ってもよいか？
2. どれくらいの時間で復旧しないと困るか？

例えば、

- ネット銀行 → 1分のデータ損失も困る
- 社内の分析レポート → 数時間遅れても業務は回る

この「許容できる範囲」を明確にするのがRPOとRTOです。

DS検定では、「この業務ならどの程度が妥当か？」と判断させる出題が多いです。


## 定義・仕組み

### ■ RPO（Recovery Point Objective）

**許容できるデータ損失時間。**

例：
RPOが1時間なら、障害発生時に「最大1時間分のデータ損失は許容する」という意味。

つまり、
「どこまで巻き戻ってもよいか」を決める指標です。


### ■ RTO（Recovery Time Objective）

**復旧までに許容される時間。**

例：
RTOが2時間なら、2時間以内にシステムを復旧させる必要がある。

つまり、
「どれだけ止めてよいか」を決める指標です。


DS検定では  
「RPO＝時間」「RTO＝時間」と覚えるのではなく、

- RPO → データの観点
- RTO → 業務停止時間の観点

と意味で区別できることが重要です。


## どんな場面で使う？

### ✔ 使うべき場面

- システム設計
- バックアップ戦略の検討
- クラウド移行時の可用性設計
- 業務継続計画（BCP）

### ✔ 誤解しやすい場面

- 「とりあえず最強構成にすればよい」と考えること
- コストを無視した設計

DS検定では、
「リアルタイムレプリケーションが最強だから正解」
のような選択肢が出ることがあります。

しかし、業務要件に対して過剰であれば不適切になります。


## よくある誤解・混同

❌ RPOとRTOの意味を逆にする  
→ DS検定ではこの入れ替え問題が頻出。

❌ レプリケーション＝常に最適解  
→ コスト・複雑性を無視している場合は誤り。

❌ 増分バックアップ＝常に復旧が遅い  
→ RPO・RTO次第では十分妥当な戦略。

DS検定では  
「最も強力な技術」ではなく  
「業務に照らして妥当な設計」を選ばせてくる点に注意。


## まとめ（試験直前用）

- RPO＝どこまでデータを失ってよいか
- RTO＝どれだけ業務を止めてよいか
- 設計は「最強」ではなく「妥当性」で判断
- 選択肢に“過剰構成”があれば疑う

判断基準は、
**業務への影響を軸に考えること。**


## 対応スキル項目（ver.6 データエンジニアリング）

- **位置づけ**：障害復旧目標の補助学習
- **★1直接対応**：なし
- 旧ver.5では対応項目がありましたが、ver.6の★1一覧には同一テーマの直接項目として掲載されていません。試験理解を補う関連テーマとして整理します。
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
