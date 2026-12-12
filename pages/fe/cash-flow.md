---
layout: page
title: キャッシュフローとは？現金の流れと資金繰りの改善【基本情報技術者試験】
description: 売掛金の回収を早めると、なぜ資金繰りが改善するのか。売掛金・買掛金・受取手形・支払手形を入金と支払いの方向で区別し、利益が同じでも現金不足が起こる理由を日付と残高のシミュレーションで確認します。科目Aの改善・悪化の判断にも対応します。
permalink: /fe/cash-flow/
tags: [fe, fe-strategy, accounting, financial-statements]
fe_section: ストラテジ系
fe_subsection: 企業活動
fe_order: 275
date: 2026-12-12
last_modified_at: 2026-12-12
related_articles:
  - /fe/financial-statements-comparison/
  - /fe/balance-sheet/
  - /fe/income-statement-profit-levels/
  - /fe/double-entry-bookkeeping-data-model/
  - /fe/net-present-value/
---

## まず結論

**キャッシュフロー（CF：Cash Flow）**とは、一定期間の現金及び現金同等物の流入・流出です。

ほかの条件が同じなら、代金を早く回収し、支払いを契約で認められた範囲で遅くすることで、手元の資金を確保しやすくなります。

科目Aでは、まず「入金か、支払いか」、次に「早くなるか、遅くなるか」を判断します。

## 直感的な説明

商品を100万円で販売し、販売した商品の原価が80万円だったとします。税金やその他の費用を考えなければ利益は20万円です。

しかし、販売代金を30日後に回収する一方で、仕入代金を15日後に支払う場合、入金より先に現金が出ていきます。

最初に50万円の現金しかなければ、15日後には30万円不足します。利益が出ていても、支払日に必要な現金があるとは限りません。

## 定義・仕組み

### 売掛金・買掛金・手形の違い

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="cf-table-1-c0">用語</th><th role="columnheader" scope="col" id="cf-table-1-c1">意味</th><th role="columnheader" scope="col" id="cf-table-1-c2">決済時の現金</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="cf-table-1-r0" headers="cf-table-1-c0">売掛金</th><td role="cell" headers="cf-table-1-r0 cf-table-1-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>販売代金を後で受け取る権利</td><td role="cell" headers="cf-table-1-r0 cf-table-1-c2"><span class="study-comparison__label" aria-hidden="true">決済時の現金</span>入金</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="cf-table-1-r1" headers="cf-table-1-c0">買掛金</th><td role="cell" headers="cf-table-1-r1 cf-table-1-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>仕入代金を後で支払う義務</td><td role="cell" headers="cf-table-1-r1 cf-table-1-c2"><span class="study-comparison__label" aria-hidden="true">決済時の現金</span>出金</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="cf-table-1-r2" headers="cf-table-1-c0">受取手形</th><td role="cell" headers="cf-table-1-r2 cf-table-1-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>手形で代金を受け取る権利</td><td role="cell" headers="cf-table-1-r2 cf-table-1-c2"><span class="study-comparison__label" aria-hidden="true">決済時の現金</span>入金</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="cf-table-1-r3" headers="cf-table-1-c0">支払手形</th><td role="cell" headers="cf-table-1-r3 cf-table-1-c1"><span class="study-comparison__label" aria-hidden="true">意味</span>手形で代金を支払う義務</td><td role="cell" headers="cf-table-1-r3 cf-table-1-c2"><span class="study-comparison__label" aria-hidden="true">決済時の現金</span>出金</td></tr>
  </tbody>
</table>

受取手形・支払手形は、期日に決済する単純な取引を想定しています。売掛金と受取手形は資産、買掛金と支払手形は負債です。分類の詳細は[貸借対照表](/fe/balance-sheet/)で確認できます。

### 触って覚える：入金日と支払日を変える

最初の現金は50万円、売上は100万円、売上原価は80万円です。売上と原価は取引開始日（0日後）に計上したものとします。

最低現金残高は期間中の最も少ない残高です。マイナスは実際に現金が負になるという意味ではなく、追加の資金調達が必要な金額を表します。

まず「売掛金の回収日」で「15日後」を選択すると、最低現金残高がどう変わるか確認しましょう。

<link rel="stylesheet" href="{{ '/assets/css/fe-cash-flow-visualizer.css' | relative_url }}">

<div id="fe-cash-flow-demo" class="cf-demo">
  <div class="cf-controls" hidden>
    <label>売掛金の回収日
      <select data-receive><option value="15">15日後</option><option value="30" selected>30日後</option><option value="45">45日後</option></select>
    </label>
    <label>買掛金の支払日
      <select data-pay><option value="15" selected>15日後</option><option value="30">30日後</option><option value="45">45日後</option></select>
    </label>
    <button type="button" data-reset>初期条件に戻す</button>
  </div>
  <div aria-live="polite">
    <div class="cf-metrics"><p><strong>最低現金残高：<span class="cf-amount"><span data-min>−30</span>万円</span></strong></p><p>利益：<span class="cf-amount">20万円</span></p></div>
    <p data-status>支払いが先なので、30万円の資金不足が発生します。</p>
  </div>
  <svg viewBox="0 0 340 218" role="img" aria-labelledby="cf-chart-title cf-chart-desc">
    <title id="cf-chart-title">現金残高の推移（万円）</title>
    <desc id="cf-chart-desc">0日後50万円、15日後マイナス30万円、30日後70万円、60日後70万円。</desc>
    <rect x="42" y="140" width="270" height="40" fill="#dc2626" opacity=".09"/>
    <g stroke="currentColor" opacity=".2"><path d="M42 20H312 M42 60H312 M42 100H312 M42 140H312 M42 180H312"/></g>
    <path d="M42 140H312" stroke="currentColor" stroke-dasharray="4 3"/>
    <g fill="currentColor" font-size="11" text-anchor="end"><text x="36" y="24">150</text><text x="36" y="64">100</text><text x="36" y="104">50</text><text x="36" y="144">0</text><text x="36" y="184">−50</text></g>
    <g fill="currentColor" font-size="11" text-anchor="middle"><text x="42" y="198">0日後</text><text x="109.5" y="198">15日後</text><text x="177" y="198">30日後</text><text x="244.5" y="198">45日後</text><text x="312" y="198">60日後</text></g>
    <path data-line d="M42 100 H109.5 V164 H177 V84 H312" stroke="#0d9488" stroke-width="3" fill="none" stroke-linejoin="round"/>
    <g fill="currentColor" font-size="11"><text x="45" y="12">現金残高（万円）</text><text x="48" y="175">資金不足</text></g>
  </svg>
  <p data-events>15日後：支払い80万円 → 残高 −30万円。30日後：入金100万円 → 残高70万円。</p>
  <p>60日後の残高：70万円（期間全体の純キャッシュフローは20万円）</p>
</div>
<script defer src="{{ '/assets/js/fe-cash-flow-visualizer.js' | relative_url }}"></script>

同じ日に入金と支払いがある場合は相殺し、日末残高を計算します。税金、利息、その他の取引は省略しています。

入金日と支払日を変えても、利益と60日後の残高は変わりません。しかし、途中で必要となる資金は変わります。

### キャッシュフロー計算書の3区分

- 営業活動：商品の販売代金の回収や仕入代金の支払いなど
- 投資活動：設備の購入や売却など
- 財務活動：借入金の受取りや返済など

書類の役割を比較したい場合は[財務諸表の違い](/fe/financial-statements-comparison/)を参照してください。

## 科目Aでどう出る？

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="cf-table-2-c0">行為</th><th role="columnheader" scope="col" id="cf-table-2-c1">資金繰りへの影響</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="cf-table-2-r0" headers="cf-table-2-c0">売掛金の回収を早める</th><td role="cell" headers="cf-table-2-r0 cf-table-2-c1"><span class="study-comparison__label" aria-hidden="true">資金繰りへの影響</span>改善：入金が早い</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="cf-table-2-r1" headers="cf-table-2-c0">受取手形の期日を長くする</th><td role="cell" headers="cf-table-2-r1 cf-table-2-c1"><span class="study-comparison__label" aria-hidden="true">資金繰りへの影響</span>悪化：入金が遅い</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="cf-table-2-r2" headers="cf-table-2-c0">買掛金の支払いを早める</th><td role="cell" headers="cf-table-2-r2 cf-table-2-c1"><span class="study-comparison__label" aria-hidden="true">資金繰りへの影響</span>悪化：出金が早い</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="cf-table-2-r3" headers="cf-table-2-c0">支払手形の期日を長くする</th><td role="cell" headers="cf-table-2-r3 cf-table-2-c1"><span class="study-comparison__label" aria-hidden="true">資金繰りへの影響</span>改善：出金が遅い</td></tr>
  </tbody>
</table>

いずれも他の条件が同じ場合の短期的な判断です。支払期日を一方的に変更してよいという意味ではありません。

## どんな場面で使う？

企業が仕入れや給与の支払いに必要な資金を確保できるかを判断するときに使います。将来の入金時期を考慮した投資評価については[正味現在価値法（NPV）](/fe/net-present-value/)が別の学習テーマになります。

## よくある誤解・混同

- 利益がプラスでも、入金前の支払いによって資金不足が起こることがあります。
- 売掛金の回収は、すでに計上した売上を再計上することではありません。売掛金が現金に変わります。
- 借入れでも現金は増えますが、売上や利益が増えたことにはなりません。
- 入金の前倒しは短期の資金繰りを改善しますが、取引総額が同じなら全期間の純キャッシュフローは変わりません。

## 確認問題

売上と仕入の金額を変えずに、短期の資金繰りを改善する方法はどれか。

- ア：売掛金の回収を20日後から40日後に変更する。
- イ：買掛金の支払いを契約の範囲内で20日後から40日後に変更する。
- ウ：受取手形の期日を延長する。
- エ：支払手形の期日を短縮する。

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- ア：入金が遅くなるため不適切。
- イ：出金が遅くなり手元の現金を確保しやすくなる。
- ウ：入金が遅くなるため不適切。
- エ：出金が早くなるため不適切。

</details>

## まとめ（試験直前用）

- キャッシュフローは一定期間の現金及び現金同等物の流れ。
- 売掛金・受取手形は入金、買掛金・支払手形は出金に関係する。
- 入金は早く、支払いは契約の範囲内で遅くすると短期の資金繰りが改善する。
- 利益と現金残高は別の指標。

{% include fe_article_footer.html %}
