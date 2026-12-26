---
layout: page
title: ROEとROAの違いとは？自己資本比率・回転率まで見分ける方法【基本情報技術者試験】
description: "ROEは自己資本に対する利益の割合、ROAは総資産に対する利益の割合です。利益100万円、自己資本1,000万円、総資産2,000万円の例でROE10％とROA5％を計算します。自己資本比率や総資本回転率も含め、分子・分母を選ぶインタラクティブ教材で財務指標を見分ける練習ができます。"
permalink: /fe/roe-roa-financial-ratios/
tags: [fe, fe-strategy, accounting, financial-ratios]
fe_section: ストラテジ系
fe_subsection: 企業活動
fe_order: 290
date: 2026-09-05
last_modified_at: 2026-12-26
---

## まず結論

ROEは**自己資本に対する利益の割合**、ROAは**総資産に対する利益の割合**を見る指標です。

基本情報技術者試験では、略語を丸暗記するより、**分母が何か**を見ると切り分けやすくなります。

```text
利益 ÷ 自己資本
→ ROE

利益 ÷ 総資産
→ ROA

自己資本 ÷ 総資本
→ 自己資本比率

売上高 ÷ 総資本
→ 総資本回転率
```

まずは、

```text
E = Equity
→ 自己資本

A = Assets
→ 総資産
```

と結び付けておくのがポイントです。

## 直感的な説明

会社の利益が同じでも、「何を元手としてその利益を生んだのか」によって見る指標が変わります。

例えば、ある会社の当期純利益が100万円だったとします。

株主の出資や蓄積した利益などからなる自己資本が1,000万円なら、

$$
\mathrm{ROE}=\frac{100}{1{,}000}\times100\%=10\%
$$

です。

一方、負債も含めた総資産が2,000万円なら、

$$
\mathrm{ROA}=\frac{100}{2{,}000}\times100\%=5\%
$$

です。

同じ100万円の利益でも、

```text
株主の資本に対して見る
→ ROE

会社全体の資産に対して見る
→ ROA
```

という違いがあります。

自己資本や総資産がどこに出てくるかを先に確認したい場合は、[貸借対照表とは？資産・負債・純資産の見分け方]({{ '/fe/balance-sheet/' | relative_url }}) を確認するとつながりやすいです。

## 定義・仕組み

### ROE

ROE（Return on Equity：自己資本利益率）は、**自己資本に対してどれだけ利益を生み出したか**を見る指標です。

代表的には次の形で表します。

$$
\mathrm{ROE}\,(\%)=\frac{\text{当期純利益}}{\text{自己資本}}\times100
$$

FEでは、細かな会計上の調整よりも、

```text
自己資本に対する収益性
→ ROE
```

と判断できることが重要です。

ROEの分子に出てくる当期純利益の位置づけは、[営業利益とは？売上総利益・経常利益・当期純利益の違い]({{ '/fe/income-statement-profit-levels/' | relative_url }}) で整理しています。

### ROA

ROA（Return on Assets：総資産利益率）は、**総資産に対してどれだけ利益を生み出したか**を見る指標です。

$$
\mathrm{ROA}\,(\%)=\frac{\text{利益}}{\text{総資産}}\times100
$$

ROEが株主の資本に注目するのに対し、ROAは負債も含めた会社全体の資産をどれだけ効率よく使ったかを見る点が違います。

### 自己資本比率

自己資本比率は、総資本のうち自己資本がどれだけあるかを見る指標です。次の式で百分率（%）を求めます。

$$
\frac{\text{自己資本}}{\text{総資本}}\times100
$$

これは「利益を生む効率」ではなく、**資本構成や財務の安定性**を見る指標です。

```text
利益が入っている
→ ROE・ROAを疑う

自己資本と総資本だけ
→ 自己資本比率を疑う
```

### 総資本回転率

総資本回転率は、総資本を使ってどれだけ売上高を生み出したかを見る指標です。

$$
\frac{\text{売上高}}{\text{総資本}}
$$

総資本回転率の単位は「回」です。利益ではなく**売上高**を見るのが特徴です。

```text
利益 ÷ 資本
→ 収益性

売上高 ÷ 資本
→ 回転率・効率性
```

財務諸表そのものの役割をまとめて確認したい場合は、[財務諸表の違いとは？貸借対照表・損益計算書・キャッシュフロー計算書の見分け方]({{ '/fe/financial-statements-comparison/' | relative_url }}) も確認してください。

また、「投資額に対してどれだけ利益を得たか」を見るROIは、ROEやROAとは分母の意味が異なります。[ROIとは？投資利益率の計算と案件比較の考え方]({{ '/fe/roi/' | relative_url }}) で切り分けを確認できます。

このテーマは、基本情報技術者試験の企業活動・会計・財務に関係します。公式の出題範囲は、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。

### 触って覚える：財務指標の分子と分母

売上高3,000万円、当期純利益100万円、自己資本1,000万円、負債1,000万円の架空の企業を考えます。総資産（総資本）は自己資本と負債の合計2,000万円です。

見るポイント：「負債」を増やすと、ROEとROAのどちらが変わるでしょうか。ほかの条件を固定して比較します。

<div id="fe-ratio-lab" style="border:1px solid #94a3b8;border-radius:8px;padding:12px;margin:16px 0 24px;">
  <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px;">
    <div style="flex:1 1 120px;border:2px solid #2563eb;border-radius:5px;padding:8px;">自己資本<br><strong id="fr-equity">1,000</strong>万円</div>
    <div style="flex:1 1 120px;border:2px solid #b45309;border-radius:5px;padding:8px;">負債<br><strong id="fr-debt">1,000</strong>万円</div>
  </div>
  <div aria-hidden="true" style="display:flex;height:16px;border-radius:4px;overflow:hidden;margin-bottom:8px;">
    <div id="fr-equity-bar" style="width:50%;background:#2563eb;"></div><div style="flex:1;background:#b45309;"></div>
  </div>
  <p>総資産（総資本）：<strong id="fr-total">2,000</strong>万円</p>
  <div id="fr-controls" hidden>
    <label for="fr-e">自己資本（万円）</label><input id="fr-e" type="range" min="500" max="3000" step="100" value="1000" style="display:block;width:100%;margin:4px 0 12px;">
    <label for="fr-d">負債（万円）</label><input id="fr-d" type="range" min="0" max="3000" step="100" value="1000" style="display:block;width:100%;margin:4px 0 12px;">
    <label for="fr-p">当期純利益（万円）：<span id="fr-profit">100</span></label><input id="fr-p" type="range" min="0" max="500" step="10" value="100" style="display:block;width:100%;margin:4px 0 12px;">
    <label for="fr-s">売上高（万円）：<span id="fr-sales">3,000</span></label><input id="fr-s" type="range" min="500" max="10000" step="100" value="3000" style="display:block;width:100%;margin:4px 0 12px;">
    <button type="button" id="fr-reset" style="min-height:44px;">初期値に戻す</button>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,135px),1fr));gap:8px;margin-top:12px;">
    <div style="border:1px solid #94a3b8;border-radius:5px;padding:8px;">ROE・収益性<br><strong id="fr-roe">10.0%</strong><br><small id="fr-roe-formula">100 ÷ 1,000 × 100</small></div>
    <div style="border:1px solid #94a3b8;border-radius:5px;padding:8px;">ROA・収益性<br><strong id="fr-roa">5.0%</strong><br><small id="fr-roa-formula">100 ÷ 2,000 × 100</small></div>
    <div style="border:1px solid #94a3b8;border-radius:5px;padding:8px;">自己資本比率・安全性<br><strong id="fr-ratio">50.0%</strong><br><small id="fr-ratio-formula">1,000 ÷ 2,000 × 100</small></div>
    <div style="border:1px solid #94a3b8;border-radius:5px;padding:8px;">総資本回転率・効率性<br><strong id="fr-turn">1.50回</strong><br><small id="fr-turn-formula">3,000 ÷ 2,000</small></div>
  </div>
  <p id="fr-feedback" role="status" style="margin:12px 0 0;">初期値では、ROEは10%、ROAは5%です。</p>
</div>
<script>
(function () {
  const root = document.getElementById('fe-ratio-lab');
  if (!root) return;
  const get = id => root.querySelector('#fr-' + id);
  const fmt = n => n.toLocaleString('ja-JP');
  const defaults = [1000, 1000, 100, 3000];
  const keys = ['e', 'd', 'p', 's'];
  const reasons = {
    e: '自己資本が変わると、ROEの分母と総資本が変わります。',
    d: '負債が変わると総資本が変わります。自己資本と利益が同じならROEは変わりません。',
    p: '利益が変わるとROEとROAが変わります。自己資本比率と総資本回転率は変わりません。',
    s: '売上高が変わると総資本回転率が変わります。他の3指標は変わりません。'
  };
  function render(reason) {
    const [e,d,p,s] = keys.map(k => Number(get(k).value));
    const t = e+d;
    const values = {
      equity:fmt(e), debt:fmt(d), total:fmt(t), profit:fmt(p), sales:fmt(s),
      roe:(100*p/e).toFixed(1)+'%', roa:(100*p/t).toFixed(1)+'%',
      ratio:(100*e/t).toFixed(1)+'%', turn:(s/t).toFixed(2)+'回',
      'roe-formula':fmt(p)+' ÷ '+fmt(e)+' × 100',
      'roa-formula':fmt(p)+' ÷ '+fmt(t)+' × 100',
      'ratio-formula':fmt(e)+' ÷ '+fmt(t)+' × 100',
      'turn-formula':fmt(s)+' ÷ '+fmt(t)
    };
    Object.keys(values).forEach(k => { get(k).textContent = values[k]; });
    get('equity-bar').style.width = (100*e/t)+'%';
    get('feedback').textContent = reason;
  }
  keys.forEach(k => {
    get(k).addEventListener('input', () => render(reasons[k]));
  });
  get('reset').addEventListener('click', () => {
    keys.forEach((k,i) => { get(k).value = defaults[i]; });
    render('初期値に戻しました。ROEは10%、ROAは5%です。');
  });
  get('controls').hidden = false;
})();
</script>

例えば、負債だけを2,000万円に増やすと、総資本は3,000万円になり、ROAは約3.3%、自己資本比率は約33.3%、総資本回転率は1回になります。一方、ROEは10%のままです。

この教材では各入力を独立に変え、期中平均を用いない簡易計算で比較しています。実際の企業活動で借入を増やした場合には、利息や利益なども変化する可能性があります。

## 科目Aでどう出る？

科目Aでは、財務指標の説明として正しいものを選ぶ形が中心です。

次の表で切り分けます。

<table class="study-trace-table">
  <thead>
    <tr><th scope="col">問題文の表現</th><th scope="col">指標</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">自己資本に対する収益性</th><td><strong>ROE</strong></td></tr>
    <tr><th scope="row">総資産に対する収益性</th><td><strong>ROA</strong></td></tr>
    <tr><th scope="row">自己資本と総資本の比率</th><td><strong>自己資本比率</strong></td></tr>
    <tr><th scope="row">総資本を使ってどれだけ売上を生んだか</th><td><strong>総資本回転率</strong></td></tr>
    <tr><th scope="row">投資額に対してどれだけ利益を得たか</th><td><strong>ROI</strong></td></tr>
  </tbody>
</table>

### 試験中は分母を見る

似た説明が並んだら、次の順番で読みます。

1. 利益を見る指標か？
2. 分母は自己資本か、総資産か？
3. 利益ではなく売上高なら回転率か？
4. 投資案件の効率ならROIか？

特に、

```text
自己資本
→ ROE

総資産
→ ROA
```

の対応が最優先です。

## どんな場面で使う？

ROEやROAは、会社が保有する資本や資産を使って、どれだけ効率よく利益を生み出しているかを見るときに使います。

例えば、

```text
株主の立場から資本効率を見る
→ ROE

会社全体の資産効率を見る
→ ROA

借入に頼りすぎていないかを見る
→ 自己資本比率

資本を使って売上をどれだけ生んだかを見る
→ 総資本回転率
```

という使い分けです。

FEでは、企業分析を深く行うというよりも、**指標が何を分子・分母にしているかを読み取ること**が重要です。

## よくある誤解・混同

### ROEとROAを逆に覚える

ここが最も典型的な混同です。

```text
ROE
E = Equity
→ 自己資本

ROA
A = Assets
→ 総資産
```

英単語と結び付けると逆になりにくくなります。

### ROEは総資産に対する利益率？

違います。

総資産に対する収益性はROAです。

```text
自己資本 → ROE
総資産 → ROA
```

### 自己資本比率も収益性を表す？

違います。

自己資本比率には利益が入っていません。

$$
\frac{\text{自己資本}}{\text{総資本}}\times100
$$

したがって、主に財務の安定性を見る指標です。

### 総資本回転率は利益率？

違います。

分子は利益ではなく売上高です。

```text
売上高 ÷ 総資本
→ 総資本回転率
```

「回転率」という言葉が出たら、**一定期間に資本が何回売上に結び付いたか**という効率性を考えます。

### ROIとROEは同じ？

違います。

どちらも「Return」が付くため似ていますが、分母が違います。

```text
ROE
→ 自己資本

ROI
→ 投資額
```

FEでは、略語よりも「何に対する利益か」で判断すると安定します。

## まとめ（試験直前用）

- ROEは `利益 ÷ 自己資本`。E = Equity と覚える
- ROAは `利益 ÷ 総資産`。A = Assets と覚える
- 自己資本比率は `自己資本 ÷ 総資本`。利益は使わない
- 総資本回転率は `売上高 ÷ 総資本`。利益率ではない
- ROIは投資額に対する利益。ROEとは分母が違う
- 迷ったら、まず分子と分母が何かを確認する

{% include fe_article_footer.html %}
