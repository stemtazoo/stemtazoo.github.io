---
layout: page
title: 特性要因図とは？管理図・ヒストグラム・パレート図との違い【基本情報技術者試験】
description: 特性要因図を、結果と原因を魚の骨のように整理する図として解説します。管理図、ヒストグラム、パレート図との違いと、基本情報技術者試験での選択肢の切り方を整理します。
permalink: /fe/cause-and-effect-diagram/
tags: [fe, fe-management, quality-management, qc-tools]
fe_section: マネジメント系
fe_subsection: サービスマネジメント
fe_order: 30
date: 2026-07-17
last_modified_at: 2026-12-12
---

## まず結論

特性要因図とは、**問題となっている結果と、その結果に影響したと考えられる原因を、魚の骨のような形に整理する図**です。

基本情報技術者試験では、次の表現が出たら特性要因図と判断しやすいです。

- 原因と結果
- 魚の骨
- 原因を体系的に整理

中心となる判断軸は、次です。

> **原因を魚の骨で整理するなら特性要因図。**

## 直感的な説明

たとえば、製品の不良が増えたとします。

このとき、すぐに一つの原因へ決めつけるのではなく、原因の候補を大きな分類から細かな内容へ分けて整理します。

<figure style="margin:16px 0 20px;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 314" role="img" aria-label="人・設備・材料・方法の原因候補が不良増加という結果に向かう魚骨図" style="display:block;width:100%;max-width:480px;height:auto;margin:0 auto;" font-size="13" font-family="sans-serif" fill="#24364b">
<rect width="320" height="314" rx="8" fill="#f1f5f9"/>
<g fill="none" stroke="#475569" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
<path d="M10 157H249 M241 151L249 157L241 163 M81 37L123 157 M169 37L211 157 M81 277L123 157 M169 277L211 157"/>
<path d="M10 79H95.7 M10 119H109.7 M117 79H183.7 M117 119H197.7 M10 235H95.7 M10 195H109.7 M117 235H183.7 M117 195H197.7"/>
</g>
<g font-weight="bold" text-anchor="middle"><text x="81" y="25">人</text><text x="169" y="25">設備</text><text x="81" y="298">材料</text><text x="169" y="298">方法</text></g>
<g font-size="13"><text x="10" y="68">教育不足</text><text x="10" y="108">手順理解不足</text><text x="117" y="68">摩耗</text><text x="117" y="108">設定ずれ</text><text x="10" y="184">品質差</text><text x="10" y="224">保管状態</text><text x="117" y="184">作業条件</text><text x="117" y="224">検査方法</text></g>
<rect x="252" y="133" width="65" height="48" rx="5" fill="#ffedd5" stroke="#b45309"/><g text-anchor="middle" fill="#78350f"><text x="284" y="150">結果</text><text x="284" y="168" font-weight="bold">不良増加</text></g>
</svg>
</figure>

人（教育不足・作業手順の理解不足）、設備（摩耗・設定ずれ）、材料（品質差・保管状態）、方法（作業条件・検査方法）を原因候補として整理しています。

このように、**結果を一つ決め、その原因候補を枝分かれさせる**のが特性要因図です。

見た目が魚の骨に似ているため、**フィッシュボーン図**や**魚骨図**とも呼ばれます。

## 定義・仕組み

特性要因図は、品質管理で使われるQC七つ道具の一つです。

名前を分けると理解しやすくなります。

<table class="study-comparison study-comparison--stack" role="table">
<thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="qc-stack-0-key">用語</th><th scope="col" role="columnheader" id="qc-stack-0-value">意味</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th scope="row" role="rowheader" id="qc-stack-0-0">特性</th><td role="cell" headers="qc-stack-0-0 qc-stack-0-value"><span class="study-comparison__label" aria-hidden="true">意味</span>調べたい結果・問題</td></tr>
<tr role="row"><th scope="row" role="rowheader" id="qc-stack-0-1">要因</th><td role="cell" headers="qc-stack-0-1 qc-stack-0-value"><span class="study-comparison__label" aria-hidden="true">意味</span>その結果に影響した原因候補</td></tr>
</tbody></table>

図の右側に結果である「特性」を置き、そこへ向かって大きな原因分類を伸ばします。さらに、それぞれの大きな原因から細かな原因候補を枝分かれさせます。

重要なのは、特性要因図に書いた内容は、**確認済みの真因とは限らない**ことです。

特性要因図は、原因候補を漏れなく整理するための道具です。実際の原因かどうかは、現場確認やデータ分析で検証します。

このテーマは、基本情報技術者試験の品質管理やサービスマネジメントと関係します。公式の出題範囲は、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)から確認できます。

## 科目Aでどう出る？

科目Aでは、管理図・ヒストグラム・パレート図などと比較し、説明に合う図を選ぶ問題があります。

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:16px;margin:16px 0 24px;">
<figure style="margin:0;min-width:0;"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 160" role="img" aria-label="特性要因図：原因候補の枝が結果に向かう" style="display:block;width:100%;max-width:420px;height:auto;margin:0 auto;" font-size="13" font-family="sans-serif" fill="#24364b"><rect width="100%" height="100%" rx="8" fill="#f1f5f9"/><g stroke="#475569" stroke-width="2.5" fill="none"><path d="M12 80H241 M233 74L241 80L233 86 M42 22L95 80 M130 22L183 80 M42 138L95 80 M130 138L183 80 M20 40H58 M108 40H146 M20 120H58 M108 120H146"/></g><rect x="245" y="59" width="68" height="42" rx="5" fill="#ffedd5" stroke="#b45309"/><text x="279" y="85" text-anchor="middle">結果</text></svg><figcaption style="margin-top:6px;text-align:center;"><strong>特性要因図</strong><br>原因候補を整理する</figcaption></figure>
<figure style="margin:0;min-width:0;"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 160" role="img" aria-label="管理図：時系列の測定値と上下の管理限界線" style="display:block;width:100%;max-width:420px;height:auto;margin:0 auto;" font-size="13" font-family="sans-serif" fill="#24364b"><rect width="100%" height="100%" rx="8" fill="#f1f5f9"/><path d="M39 15V122H298" fill="none" stroke="#475569" stroke-width="1.5"/><g stroke="#b45309" stroke-dasharray="5 4"><path d="M40 30H298 M40 107H298"/></g><path d="M40 69H298" stroke="#64748b" stroke-dasharray="3 3"/><polyline points="50,72 85,58 120,81 155,64 190,88 225,57 260,20" stroke="#2563eb" stroke-width="2.5" fill="none"/><circle cx="260" cy="20" r="4" fill="#b45309"/><text x="44" y="25" font-size="11">上方管理限界</text><text x="44" y="102" font-size="11">下方管理限界</text><text x="6" y="14" font-size="11">測定値</text><text x="248" y="144">時間 →</text></svg><figcaption style="margin-top:6px;text-align:center;"><strong>管理図</strong><br>工程の安定性を見る</figcaption></figure>
<figure style="margin:0;min-width:0;"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 160" role="img" aria-label="ヒストグラム：隣接する等幅区間ごとの度数" style="display:block;width:100%;max-width:420px;height:auto;margin:0 auto;" font-size="13" font-family="sans-serif" fill="#24364b"><rect width="100%" height="100%" rx="8" fill="#f1f5f9"/><path d="M39 15V122H298" fill="none" stroke="#475569" stroke-width="1.5"/><rect x="50" y="107" width="43" height="15" fill="#93c5fd" stroke="#1d4ed8"/><rect x="93" y="78" width="43" height="44" fill="#93c5fd" stroke="#1d4ed8"/><rect x="136" y="39" width="43" height="83" fill="#93c5fd" stroke="#1d4ed8"/><rect x="179" y="57" width="43" height="65" fill="#93c5fd" stroke="#1d4ed8"/><rect x="222" y="96" width="43" height="26" fill="#93c5fd" stroke="#1d4ed8"/><text x="8" y="14">度数</text><text x="160" y="145" text-anchor="middle">測定値の区間 →</text></svg><figcaption style="margin-top:6px;text-align:center;"><strong>ヒストグラム</strong><br>数値の分布を見る</figcaption></figure>
<figure style="margin:0;min-width:0;"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 160" role="img" aria-label="パレート図：件数の降順の棒と100%に達する累積割合の折れ線" style="display:block;width:100%;max-width:420px;height:auto;margin:0 auto;" font-size="13" font-family="sans-serif" fill="#24364b"><rect width="100%" height="100%" rx="8" fill="#f1f5f9"/><path d="M39 15V122H298" fill="none" stroke="#475569" stroke-width="1.5"/><path d="M298 15V122" stroke="#475569"/><g fill="#93c5fd" stroke="#1d4ed8"><rect x="52" y="42" width="32" height="80"/><rect x="99" y="72" width="32" height="50"/><rect x="146" y="92" width="32" height="30"/><rect x="193" y="102" width="32" height="20"/><rect x="240" y="102" width="32" height="20"/></g><polyline points="68,81.2 115,55.7 162,40.400000000000006 209,30.200000000000003 256,20" fill="none" stroke="#b45309" stroke-width="2.5"/><circle cx="68" cy="81.2" r="3" fill="#b45309"/><circle cx="115" cy="55.7" r="3" fill="#b45309"/><circle cx="162" cy="40.400000000000006" r="3" fill="#b45309"/><circle cx="209" cy="30.200000000000003" r="3" fill="#b45309"/><circle cx="256" cy="20" r="3" fill="#b45309"/><text x="4" y="14" font-size="11">件数</text><text x="215" y="13" font-size="11">累積割合100%</text><text x="160" y="145" text-anchor="middle">不良の種類 →</text></svg><figcaption style="margin-top:6px;text-align:center;"><strong>パレート図</strong><br>重点対策の項目を選ぶ</figcaption></figure>
</div>

<table class="study-comparison study-comparison--stack" role="table">
<thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="qc-stack-1-key">判断の合図</th><th scope="col" role="columnheader" id="qc-stack-1-value">図</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th scope="row" role="rowheader" id="qc-stack-1-0">原因と結果、魚の骨</th><td role="cell" headers="qc-stack-1-0 qc-stack-1-value"><span class="study-comparison__label" aria-hidden="true">図</span>特性要因図</td></tr>
<tr role="row"><th scope="row" role="rowheader" id="qc-stack-1-1">時系列、管理限界線</th><td role="cell" headers="qc-stack-1-1 qc-stack-1-value"><span class="study-comparison__label" aria-hidden="true">図</span>管理図</td></tr>
<tr role="row"><th scope="row" role="rowheader" id="qc-stack-1-2">区間、度数、分布</th><td role="cell" headers="qc-stack-1-2 qc-stack-1-value"><span class="study-comparison__label" aria-hidden="true">図</span>ヒストグラム</td></tr>
<tr role="row"><th scope="row" role="rowheader" id="qc-stack-1-3">大きい順、累積割合</th><td role="cell" headers="qc-stack-1-3 qc-stack-1-value"><span class="study-comparison__label" aria-hidden="true">図</span>パレート図</td></tr>
</tbody></table>

たとえば、次の説明は特性要因図です。

> 問題となっている結果と、その原因候補を魚の骨のように整理する。

一方で、次の説明は管理図です。

> 時系列のデータを折れ線で表し、管理限界線を使って工程を監視する。

試験では、図の見た目だけでなく、**何を確認するための図か**を見ると判断しやすくなります。

### 触って覚える：目的に合うQC手法を選ぼう

状況を読み、適切な図を選んでから解説を確認しましょう。図の名前ではなく、何を知りたいかが判断のポイントです。

<div id="fe-qc-choice" hidden style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:12px 0 20px;box-sizing:border-box;">
<p data-progress></p>
<p data-question style="font-weight:bold;"></p>
<div data-options style="display:grid;gap:8px;"><button type="button" data-choice="0" style="min-height:44px;white-space:normal;overflow-wrap:anywhere;text-align:left;padding:8px;">特性要因図</button><button type="button" data-choice="1" style="min-height:44px;white-space:normal;overflow-wrap:anywhere;text-align:left;padding:8px;">管理図</button><button type="button" data-choice="2" style="min-height:44px;white-space:normal;overflow-wrap:anywhere;text-align:left;padding:8px;">ヒストグラム</button><button type="button" data-choice="3" style="min-height:44px;white-space:normal;overflow-wrap:anywhere;text-align:left;padding:8px;">パレート図</button></div>
<p data-feedback role="status" aria-live="polite" style="margin:12px 0;overflow-wrap:anywhere;"></p>
<button type="button" data-next hidden style="min-height:44px;padding:8px 16px;">次の問題</button>
</div>

<div id="fe-qc-fallback" markdown="1">

**問1：製品の不良が増えた理由を、人・設備・材料・方法に分けて考えたい。**

選択肢：特性要因図、管理図、ヒストグラム、パレート図

<details markdown="1">
<summary>正解と解説を見る</summary>

**正解：特性要因図**

原因候補を体系的に整理するため、特性要因図を使います。

</details>

**問2：日ごとの測定値から工程の異常の兆候を調べたい。**

選択肢：特性要因図、管理図、ヒストグラム、パレート図

<details markdown="1">
<summary>正解と解説を見る</summary>

**正解：管理図**

時系列と管理限界線を使って工程を監視する管理図が適切です。

</details>

**問3：部品の寸法がどの範囲に多く集まるかを知りたい。**

選択肢：特性要因図、管理図、ヒストグラム、パレート図

<details markdown="1">
<summary>正解と解説を見る</summary>

**正解：ヒストグラム**

数値を区間に分けて度数を確認するヒストグラムが適切です。

</details>

**問4：不良の種類別の件数から優先的に対策する項目を選びたい。**

選択肢：特性要因図、管理図、ヒストグラム、パレート図

<details markdown="1">
<summary>正解と解説を見る</summary>

**正解：パレート図**

件数の降順と累積割合で重点項目を見つけるパレート図が適切です。

</details>

</div>

<script src="{{ '/assets/js/fe-qc-choice-visualizer.js' | relative_url }}" defer></script>

## どんな場面で使う？

特性要因図は、次のような場面で使います。

- 製品不良の原因候補を洗い出す
- システム障害の要因を整理する
- 作業遅延の原因を分類する
- 顧客クレームの背景を整理する
- 品質低下の原因をチームで検討する

製造現場では、原因分類として次の4Mを使うことがあります。

<table class="study-comparison study-comparison--stack" role="table">
<thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="qc-stack-2-key">分類</th><th scope="col" role="columnheader" id="qc-stack-2-value">内容</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th scope="row" role="rowheader" id="qc-stack-2-0">Man</th><td role="cell" headers="qc-stack-2-0 qc-stack-2-value"><span class="study-comparison__label" aria-hidden="true">内容</span>人</td></tr>
<tr role="row"><th scope="row" role="rowheader" id="qc-stack-2-1">Machine</th><td role="cell" headers="qc-stack-2-1 qc-stack-2-value"><span class="study-comparison__label" aria-hidden="true">内容</span>設備・機械</td></tr>
<tr role="row"><th scope="row" role="rowheader" id="qc-stack-2-2">Material</th><td role="cell" headers="qc-stack-2-2 qc-stack-2-value"><span class="study-comparison__label" aria-hidden="true">内容</span>材料</td></tr>
<tr role="row"><th scope="row" role="rowheader" id="qc-stack-2-3">Method</th><td role="cell" headers="qc-stack-2-3 qc-stack-2-value"><span class="study-comparison__label" aria-hidden="true">内容</span>方法</td></tr>
</tbody></table>

必要に応じて、測定や環境を加えた6Mで整理することもあります。

ただし、分類名の暗記よりも、**原因候補を漏れなく分けるための枠組み**と理解する方が実用的です。

## よくある誤解・混同

### 特性要因図と管理図

<table class="study-comparison study-comparison--pair" role="table">
<thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader">比較</th><th id="qc-fish-col" scope="col" role="columnheader">特性要因図</th><th id="qc-control-col" scope="col" role="columnheader">管理図</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th id="qc-purpose" scope="row" role="rowheader">主な目的</th><td role="cell" headers="qc-purpose qc-fish-col"><span class="study-comparison__label" aria-hidden="true">特性要因図</span>原因候補を整理する</td><td role="cell" headers="qc-purpose qc-control-col"><span class="study-comparison__label" aria-hidden="true">管理図</span>工程の安定性を監視する</td></tr>
<tr role="row"><th id="qc-clue" scope="row" role="rowheader">判断の合図</th><td role="cell" headers="qc-clue qc-fish-col"><span class="study-comparison__label" aria-hidden="true">特性要因図</span>原因と結果、魚の骨</td><td role="cell" headers="qc-clue qc-control-col"><span class="study-comparison__label" aria-hidden="true">管理図</span>時系列、管理限界線</td></tr>
</tbody></table>

管理図は、時間の経過に沿って測定値を並べ、工程が通常のばらつきの範囲内かを確認します。

- 原因を考える → 特性要因図

- 工程を監視する → 管理図

### 特性要因図とヒストグラム

[ヒストグラム](/fe/histogram/)は、データを区間に分けて件数を棒グラフで表し、分布やばらつきを確認する図です。

- 原因を整理する → 特性要因図

- 分布やばらつきを見る → ヒストグラム

「ばらつき」という言葉が出たら、ヒストグラムや管理図を疑います。

### 特性要因図とパレート図

[パレート図](/fe/pareto-chart/)は、問題の件数を多い順に並べ、累積割合を折れ線で示す図です。

- なぜ起きたかを考える → 特性要因図

- どの問題から対策するか決める → パレート図

たとえば、不良の種類が複数ある場合は、まずパレート図で件数の多い不良を絞り込み、その後に特性要因図で原因候補を掘り下げる使い方ができます。

### 特性要因図に書けば原因が確定する？

いいえ。特性要因図に書かれるのは、基本的に**原因候補**です。

- 特性要因図 → 原因候補を整理

- データ分析・現場確認 → 真因かどうかを検証

この違いを押さえておくと、実務でも使いやすくなります。

## まとめ（試験直前用）

- 特性要因図は、結果と原因候補を魚の骨の形に整理する図
- 原因を体系的に洗い出すときに使う
- 時系列と管理限界線なら管理図
- 区間ごとの度数ならヒストグラム
- 大きい順と累積割合ならパレート図
- 特性要因図に書いた内容は、確定した原因ではなく原因候補

> **原因を魚の骨で整理するなら特性要因図。工程監視なら管理図、分布ならヒストグラム、優先順位ならパレート図。**

{% include fe_article_footer.html %}
