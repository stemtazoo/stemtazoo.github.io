---
layout: page
title: KPIとKGIの違いとは？目標管理の基本を整理【DS検定】
description: "KGI（Key Goal Indicator）は最終的な目標を示す指標、KPI（Key Performance Indicator）はその目標達成に向けた途中の進捗を測る指標です。ECサイトの例を使い、DS検定で迷いやすい両者の役割を整理します。"
permalink: /ds/kpi-kgi/
categories: [business]
tags: [ds, design]
ds_area: foundation
ds_section: goal-setting
prev: /ds/five-forces-analysis/
next: /ds/pest-analysis/
last_modified_at: 2027-01-01
---
<div style="font-size: 14px; margin-bottom: 12px;">
  <a href="/ds/">DS検定トップ</a>
  ＞ {{ page.title }}
</div>

## まず結論

**KGI（Key Goal Indicator、重要目標達成指標）**は、最終的に達成したい成果を示す指標です。**KPI（Key Performance Indicator、重要業績評価指標）**は、KGIの達成に向けた途中の進捗を測る指標です。

ここで混同しやすいのが、**指標**と**目標値**の違いです。指標は「何を測るか」という項目、目標値は「その指標をどこまで到達させるか」という水準です。たとえば「月間売上」は指標、「300万円」はその指標に設定した目標値です。KGI・KPIという言葉自体は指標の役割を表し、数値は目標値として別に設定します。

<table class="study-comparison study-comparison--stack">
<thead>
<tr><th id="kpi-cmp-term" scope="col">用語</th><th id="kpi-cmp-role" scope="col">役割と判断ポイント</th></tr>
</thead>
<tbody>
<tr><th id="kpi-cmp-kgi" scope="row" headers="kpi-cmp-term">KGI</th><td headers="kpi-cmp-kgi kpi-cmp-role"><span class="study-comparison__label" aria-hidden="true">役割と判断ポイント</span><strong>最終成果</strong>を示す指標。例：指標は「月間売上」、目標値は「300万円」。</td></tr>
<tr><th id="kpi-cmp-kpi" scope="row" headers="kpi-cmp-term">KPI</th><td headers="kpi-cmp-kpi kpi-cmp-role"><span class="study-comparison__label" aria-hidden="true">役割と判断ポイント</span>KGIへ向かう<strong>途中の進捗</strong>を測る指標。例：指標は「購入率」、目標値は「2%」。</td></tr>
<tr><th id="kpi-cmp-target" scope="row" headers="kpi-cmp-term">目標値</th><td headers="kpi-cmp-target kpi-cmp-role"><span class="study-comparison__label" aria-hidden="true">役割と判断ポイント</span>指標ごとに設定する<strong>到達水準</strong>。KGIにもKPIにも、それぞれ目標値を設定します。</td></tr>
</tbody>
</table>

DS検定では、**最終成果か、途中の進捗か**、そして**指標そのものか、その目標値か**を切り分けて判断します。

## 直感的な説明

架空のECサイトで、月間売上300万円を目指すとします。この場合、KGIは「月間売上」という指標で、目標値は300万円です。

しかし、月末に売上だけを見ても、目標に届かなかった理由は分かりません。そこで売上を次の要素に分解します。

- 月間訪問者数（何人がサイトを訪れたか）
- 購入率（訪問者のうち何割が購入したか）
- 平均購入額（購入者1人当たりいくら購入したか）

この記事では、定義を次のように統一します。

- **購入率 ＝ 購入者数 ÷ 訪問者数**
- **平均購入額 ＝ 売上 ÷ 購入者数**

すると、売上は次の式で表せます。

> **売上 ＝ 訪問者数 × 購入率 × 平均購入額**

訪問者数30,000人、購入率2%、平均購入額5,000円なら、購入者数は600人、売上は30,000 × 2% × 5,000円 ＝ 300万円となり、KGIの目標値にちょうど届きます。この3要素がKPIの候補であり、それぞれに30,000人、2%、5,000円という目標値を設定できます。

<link rel="stylesheet" href="{{ '/assets/css/ds-kpi-kgi-demo.css' | relative_url }}">

<div class="ds-kpi-tree" role="img" aria-label="KPIツリーの例。KGIは月間売上、目標値は300万円。その下にKPIとして月間訪問者数30,000人、購入率2パーセント、平均購入額5,000円が並び、3つを掛け合わせると300万円になります。">
  <div class="ds-kpi-tree__goal"><strong>KGI：月間売上</strong>目標値 300万円</div>
  <p class="ds-kpi-tree__arrow" aria-hidden="true">↑ 3つのKPIの掛け合わせで決まる ↑</p>
  <div class="ds-kpi-tree__branches">
    <div class="ds-kpi-tree__node"><strong>KPI：月間訪問者数</strong>目標値 30,000人</div>
    <div class="ds-kpi-tree__node"><strong>KPI：購入率</strong>目標値 2%<br>（購入者数 ÷ 訪問者数）</div>
    <div class="ds-kpi-tree__node"><strong>KPI：平均購入額</strong>目標値 5,000円<br>（売上 ÷ 購入者数）</div>
  </div>
  <p class="ds-kpi-tree__formula">30,000人 × 2% × 5,000円 ＝ 300万円</p>
</div>

このようにKGIを要素へ分解してKPIを並べた図を、一般にKPIツリーと呼びます。売上を要素に分解する考え方そのものは[収益方程式](/ds/revenue-equation/)の記事で詳しく扱っているので、ここでは「分解した要素をKPIとして管理する」という役割に絞ります。

なお、実務では訪問者数の代わりにセッション数（訪問回数）を使ったり、平均購入額の代わりに注文件数で割った客単価を使ったりすることもあります。その場合は購入率の分母もそろえる必要があります。**定義がそろっていない指標同士を掛け合わせても、売上にはなりません。** 選択肢で計算を求められたら、まず分母と分子の定義を確認しましょう。

また、訪問者数が0人のとき実績値としての購入率（購入者数 ÷ 訪問者数）は、分母が0になるため算出できません。同様に、購入者数が0人のとき平均購入額（売上 ÷ 購入者数）も算出できません。「算出できない」ことと「0%・0円である」ことは別です。

## 定義・仕組み

### KGI：最終的に達成したい結果

KGIは、企業や組織が最終的に達成したい成果を示す指標です。代表例は売上、利益、市場シェア、契約件数などです。「月間売上300万円」という表現は、指標「月間売上」に目標値「300万円」を組み合わせたものです。

### KPI：KGIへ向かう途中を測る

KPIは、KGI達成に向けた活動や進捗を測る指標です。代表例は新規顧客数、サイト訪問者数、購入率、問い合わせから契約への転換率などです。KPIにも目標値を設定し、定期的に実績と比べることで、最終目標に近づいているかを早めに判断できます。

関係は次のように考えます。

> **KPI（途中の進捗） → KGI（最終成果）**

### 触って覚える：KPIを変えると売上試算はどう変わる？

下の教材では、訪問者数・購入率・平均購入額のスライダーを動かすと、売上試算とKGI達成率（売上試算 ÷ 目標300万円）が連動して変わります。初期設定は訪問者数30,000人、購入率1.5%、平均購入額5,000円で、購入者数は450人、売上試算は2,250,000円（225万円）、達成率は75%です。購入率を2%まで上げると3,000,000円（300万円）・100%に届くことを確かめてみましょう。キーボードでは、スライダーを選んで矢印キーでも操作できます。

なお、この教材の購入率と平均購入額は、実績から算出した値ではなく、**仮定として入力する値**です。訪問者数や購入者数を0にしても、仮定した入力値を式に入れて試算しているだけであり、実績値としての購入率や平均購入額が算出できるという意味ではありません。

<div class="ds-kpi-demo" data-ds-kpi-demo>
  <p class="ds-kpi-demo__title">KPIを動かしてKGI達成率を見る</p>
  <p class="ds-kpi-demo__lead">初期設定は訪問者数30,000人、購入率1.5%、平均購入額5,000円です。売上試算は2,250,000円（225万円）で、目標300万円に対する達成率は75%です。購入率と平均購入額は実績値ではなく、仮定として入力する値です。</p>
  <div class="ds-kpi-demo__control">
    <label class="ds-kpi-demo__label" for="ds-kpi-visitors">月間訪問者数 <span class="ds-kpi-demo__value" data-kpi-visitors-value>30,000人</span></label>
    <input class="ds-kpi-demo__range" id="ds-kpi-visitors" type="range" min="0" max="60000" step="1000" value="30000" data-kpi-visitors disabled>
    <div class="ds-kpi-demo__scale" aria-hidden="true"><span>0人</span><span>60,000人</span></div>
  </div>
  <div class="ds-kpi-demo__control">
    <label class="ds-kpi-demo__label" for="ds-kpi-rate">購入率（購入者数 ÷ 訪問者数） <span class="ds-kpi-demo__value" data-kpi-rate-value>1.5%</span></label>
    <input class="ds-kpi-demo__range" id="ds-kpi-rate" type="range" min="0" max="5" step="0.1" value="1.5" data-kpi-rate disabled>
    <div class="ds-kpi-demo__scale" aria-hidden="true"><span>0%</span><span>5%</span></div>
  </div>
  <div class="ds-kpi-demo__control">
    <label class="ds-kpi-demo__label" for="ds-kpi-amount">平均購入額（売上 ÷ 購入者数） <span class="ds-kpi-demo__value" data-kpi-amount-value>5,000円</span></label>
    <input class="ds-kpi-demo__range" id="ds-kpi-amount" type="range" min="0" max="10000" step="100" value="5000" data-kpi-amount disabled>
    <div class="ds-kpi-demo__scale" aria-hidden="true"><span>0円</span><span>10,000円</span></div>
  </div>
  <p class="ds-kpi-demo__readout" data-kpi-readout role="status" aria-live="polite">訪問者数30,000人 × 購入率1.5%（購入者数 約450人）× 平均購入額5,000円 ＝ 売上試算 2,250,000円（225万円）／KGI達成率 75%（目標300万円：未達、あと750,000円不足）</p>
  <div class="ds-kpi-demo__bar" aria-hidden="true"><div class="ds-kpi-demo__bar-fill" data-kpi-bar-fill></div></div>
  <p class="ds-kpi-demo__note">この教材は架空のECサイトの試算です。3つのKPIが互いに影響しない前提で掛け合わせているため、実際の売上予測を保証するものではありません。たとえば値引きで購入率が上がれば平均購入額が下がるなど、実務では要素同士が連動することもあります。また、スライダーの購入率と平均購入額は実績から算出した値ではなく仮定値です。訪問者数が0人のとき実績の購入率は、購入者数が0人のとき実績の平均購入額は、分母が0になるため算出できません。</p>
  <button type="button" class="ds-kpi-demo__button" data-kpi-reset disabled>初期設定に戻す</button>
  <noscript><p class="ds-kpi-demo__note">JavaScriptが無効なためスライダーは操作できません。静的な計算例として、訪問者数30,000人・購入率1.5%・平均購入額5,000円では売上2,250,000円（225万円、達成率75%で未達）、購入率が2%になれば売上3,000,000円（300万円、達成率100%で達成）になります。購入率と平均購入額は仮定として入力する値であり、訪問者数や購入者数が0の場合、実績値としての購入率や平均購入額は分母が0になるため算出できません。</p></noscript>
</div>

<script src="{{ '/assets/js/ds-kpi-kgi-demo.js?v=20270101-2' | relative_url }}" defer></script>

結果の読み方も重要です。達成率が75%なら、不足分は750,000円（75万円）です。達成率が99.96%のように100%に近くても、売上試算が目標の3,000,000円に届いていなければ未達です。どのKPIをどれだけ動かせば届くのかを試算することで、施策の優先順位を検討できます。ただし、これはあくまで他の要素が変わらない前提の試算です。

## どんな場面で使う？

### 経営目標の管理と進捗確認

KGIは月次や四半期など比較的長い期間で結果を確認し、KPIは週次など短い間隔で進捗を確認する、という使い分けがよくあります。KPIが目標値を下回っていれば、KGIの結果が出る前に施策を見直せます。

### 製造業の例：不良率と設備稼働率

製造業では、KGIとして売上や営業利益を置き、KPIとして設備稼働率や不良率などを管理する例があります。ここで注意したいのは方向性です。設備稼働率は高いほど望ましい一方、**不良率は低いほど望ましい指標**です。そのため不良率の目標値は「2%以下」のように上限として設定し、実績が目標値を下回っていれば良い状態と判断します。指標ごとに「大きいほど良いのか、小さいほど良いのか」を確認することが、実務でも試験でも重要です。

### データ分析プロジェクトの課題定義

データ分析では、最初に「どのKGIを、どのKPIを通じて改善するのか」を整理します。分析対象の事業の収益モデルと主要な変数を理解していないと、測りやすいだけの数字を追ってしまい、成果につながりません。

## よくある誤解・混同

### ❌ KPIが最終目標

逆です。**KGIが最終成果、KPIが途中の進捗**です。ただし後述するように、どの階層で見るかによって役割は変わります。

### ❌ 「300万円」がKGIそのもの

「月間売上」が指標、「300万円」が目標値です。指標と目標値を区別すると、「KGIの目標値を達成したか」「KPIの目標値に対して実績はどうか」という表現が正確になります。

### ❌ KPIを達成すればKGIも必ず達成する

保証はされません。たとえば訪問者数と購入率が目標値に届いても、平均購入額が想定より低ければ売上は目標に届きません。また、KPIツリーに入れていない要因（返品の増加、価格改定、競合の参入など）がKGIを押し下げることもあります。KPIの選び方や目標値の設定自体がずれていれば、KPI達成とKGI達成は結びつきません。

### ❌ 指標の役割はどこでも同じ

役割は目標の階層によって変わります。全社では営業利益がKGIで、不良率はその達成に向けたKPIです。しかし製造部門の中では「不良率を2%以下にする」ことが部門の最終目標（KGIとして扱われるもの）になり、その進捗を測る工程別の不良率や検査実施率がKPIになります。選択肢では、**誰の、どの階層の目標か**を確認しましょう。

### ❌ KPIはKGIと無関係に設定してよい

KPIは、KGI達成につながる指標であることが重要です。計測できることだけでなく、目標達成につながる重要な指標であることが求められます。

## 確認問題

### 問題1

架空のECサイトで、KGIを「月間売上（目標値300万円）」と設定した。KPIとして最も適切なものはどれか。

- ア：月間売上300万円そのもの
- イ：来年度の経営理念
- ウ：購入率（購入者数 ÷ 訪問者数）
- エ：競合他社の月間売上

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

- ア：月間売上はKGIの指標であり、300万円はその目標値です。途中の進捗を測るKPIではありません。
- イ：経営理念は方向性を示すもので、定量的に進捗を測る指標ではありません。
- ウ：購入率は売上の構成要素であり、月末を待たずに進捗を確認できるKPIです。
- エ：競合の売上は自社の活動で直接コントロールできず、自社のKGI達成の進捗を測る指標としては適切ではありません。

</details>

### 問題2

訪問者数40,000人、購入率1.5%（購入者数 ÷ 訪問者数）、平均購入額5,000円（売上 ÷ 購入者数）のとき、売上試算と、目標300万円に対する達成率の組み合わせとして正しいものはどれか。

- ア：225万円、75%
- イ：300万円、100%
- ウ：450万円、150%
- エ：30万円、10%

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

購入者数は40,000 × 1.5% ＝ 600人、売上は600 × 5,000円 ＝ 300万円です。達成率は300万円 ÷ 300万円 ＝ 100%です。

- ア：訪問者数30,000人の場合の値です。
- イ：上記の計算のとおり正しい組み合わせです。
- ウ：購入率を2.25%などと誤って計算した場合の値で、この条件では得られません。
- エ：桁を誤った場合の値です。

</details>

### 問題3

KPIとKGIの関係について、適切な説明はどれか。

- ア：すべてのKPIが目標値に到達すれば、KGIの達成は常に保証される
- イ：KPIの目標値は設定せず、実績だけを見ればよい
- ウ：不良率のような指標は、値が大きいほど望ましい
- エ：ある指標がKPIかKGIかは、目標の階層によって変わることがある

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：エ**

- ア：KPIツリー外の要因や前提のずれにより、KPIを達成してもKGIに届かないことがあります。
- イ：目標値がなければ、進捗が十分かどうかを判断できません。
- ウ：不良率は低いほど望ましい指標で、目標値は上限として設定します。
- エ：全社ではKPIである不良率が、製造部門では最終目標として扱われるなど、階層によって役割は変わります。

</details>

## まとめ（試験直前用）

- **KGI（重要目標達成指標）＝最終成果**、**KPI（重要業績評価指標）＝途中の進捗**
- 指標は「何を測るか」、目標値は「どこまで到達させるか」。「月間売上300万円」は指標＋目標値
- ECの例：売上 ＝ 訪問者数 × 購入率（購入者数 ÷ 訪問者数）× 平均購入額（売上 ÷ 購入者数）
- KPI達成はKGI達成を保証しない。役割は目標の階層で変わる
- 不良率のように小さいほど良い指標もある。方向性と定義を確認する

## 公式情報・参考リンク

- [2025年度版「データサイエンティスト スキルチェックリストver.6」を発表（データサイエンティスト協会）](https://www.datascientist.or.jp/news/n-pressrelease/post-4959/)
  - スキルチェックリストver.6の公表と、来年度のデータサイエンティスト検定が更新版に基づき検定範囲を更新する予定であることが示されています。
- [スキルチェックリスト ver.6.00（Excel）](https://www.datascientist.or.jp/common/docs/skillcheck_ver6.00.xlsx)
  - 「基盤」シートの「課題の定義／KPI」に、担当する分析プロジェクトにおいて事業の収益モデルと主要な変数を理解していることが★項目として挙げられています。下記の対応スキル項目はこの記載と照合しています。
- [中小PMIガイドライン 第2章 中小PMI各論（中小企業庁）](https://www.chusho.meti.go.jp/zaimu/shoukei/download/pmi_guideline_04.pdf)
  - KPIを重要業績評価指標と定義し、製造部門の稼働率・不良率、営業部門の顧客訪問件数・新規引合件数などを例示しています。製造業の例はこの記述に対応します。
- [地域における産業の業種別評価支援ツールに関する調査 報告書（経済産業省、2015年12月）](https://www.meti.go.jp/policy/economy/keiei_innovation/sangyokinyu/itakuhoukoku/000922.pdf)
  - KPIを「重要業績評価指標」、KGIを「重要目標達成指標」とし、KPIは計測可能であるだけでなく目標達成につながる重要な指標であることが重要だと説明しています。日本語名称と定義の裏付けとして参照しています。

## 対応スキル項目（ver.6 基盤）

- **スキルカテゴリ**：課題の定義
- **サブカテゴリ**：KPI
- **必須スキル**：—
- ★ 担当する分析プロジェクトにおいて、当該事業の収益モデルと主要な変数を理解している
- [ver.6 ★1スキルチェックで確認する](/ds/foundation-skillcheck/)

{% include ds_article_footer.html %}
