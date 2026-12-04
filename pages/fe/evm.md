---
layout: page
title: EVMとは？EV・PV・ACで進捗とコストを判断する方法【基本情報技術者試験】
description: EVMを「作業の進捗を金額価値に置き換えて、スケジュールとコストを定量的に管理する手法」として整理し、EV、PV、AC、SV、CV、SPI、CPIの違いと、品質・リスクとの切り分けをFE試験向けに解説します。
permalink: /fe/evm/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/evm.png
  width: 1734
  height: 907
  alt: "PV（計画）100万円、EV（成果）80万円、AC（実費）100万円を比較すると、SVとCVはともにマイナス20万円で、進捗遅れとコスト超過を示す。"
tags: [fe, fe-management, project-management]
fe_section: マネジメント系
fe_subsection: プロジェクトマネジメント
fe_order: 20
date: 2026-07-10
last_modified_at: 2026-12-04
---

## まず結論

EVMとは、**プロジェクトで完了した作業を価値として捉え、計画・実績・コストを比較して、進捗とコストを定量的に管理する手法**です。

<picture>
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/evm.png"
       width="1734" height="907"
       alt="PV（計画）100万円、EV（成果）80万円、AC（実費）100万円を比較すると、SVとCVはともにマイナス20万円で、進捗遅れとコスト超過を示す。"
       loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

PMIでは、EVMをプロジェクトのパフォーマンスを客観的に測定するための標準として体系化しています。また、米国エネルギー省（DOE）でも、作業スコープの実績と、それに対応するコスト・スケジュールを承認済みのベースラインと比較する管理手法としてEVMを扱っています。

FEでは、この考え方を **「スケジュールとコストを一緒に管理する」** と押さえると十分です。

基本情報技術者試験では、まず次の対応を押さえると選択肢を切りやすくなります。

**EVMの中心対象：スケジュールとコスト**

品質やリスクもプロジェクトマネジメントでは重要ですが、**EVMの中心的な管理対象ではありません**。

まずは次の2つを切り分けます。

- **EV − PV（進捗）：** 負なら遅れ
- **EV − AC（コスト）：** 負ならコスト超過

## 直感的な説明

EVMでは、次の3つを比べます。

- **PV（計画）：** どこまで進む予定だったか
- **EV（成果）：** 実際にどこまで終わったか（予算で評価した作業価値）
- **AC（実費）：** 実際にいくら使ったか

3つを同じ金額ベースで比較することで、**予定どおり進んでいるか**と**費用を使い過ぎていないか**を同時に確認できます。

例えば、計画では100万円分終わる予定だったのに、実際には80万円分しか終わっていなければ、進捗は遅れています。

$$
\mathrm{SV}=\mathrm{EV}-\mathrm{PV}=80-100=-20
$$

SVは −20万円なので、現時点で**進捗遅れ**です。

一方、80万円分の成果を得るために100万円使っていれば、コスト超過です。

$$
\mathrm{CV}=\mathrm{EV}-\mathrm{AC}=80-100=-20
$$

CVは −20万円なので、**コスト超過**です。

つまり、EVMは一つの仕組みで、**進み具合と使ったお金の両方**を確認できるのが特徴です。

## 定義・仕組み

| 指標 | 正式名称と意味 |
|---|---|
| PV | Planned Value<br>予定していた作業価値 |
| EV | Earned Value<br>実際に完了した作業価値（予算ベース） |
| AC | Actual Cost<br>実際にかかった費用 |

ここから、次の指標を求めます。

| 指標 | 式 | 意味 |
|---|---|---|
| SV | EV − PV | スケジュール差異 |
| CV | EV − AC | コスト差異 |
| SPI | EV ÷ PV | スケジュール効率 |
| CPI | EV ÷ AC | コスト効率 |

差異は0を基準に判断します。

- 正：良い方向
- 0：計画どおり（コスト差異なら成果と実費が一致）
- 負：悪い方向

効率指数は1を基準に判断します。

- 1より大きい：良い
- 1：基準どおり
- 1より小さい：悪い

たとえば、ある時点でPVが100万円、EVが80万円、ACが100万円なら、SPIとCPIは次のように求めます。

$$
\mathrm{SPI}=\frac{\mathrm{EV}}{\mathrm{PV}}=\frac{80}{100}=0.80
$$

SPIは1未満なので、計画より作業が遅れています。

$$
\mathrm{CPI}=\frac{\mathrm{EV}}{\mathrm{AC}}=\frac{80}{100}=0.80
$$

CPIも1未満なので、完了した作業を予算で評価した額より、実際に使った費用のほうが大きくなっています。

### 触って覚える：EVMの判断

**EV（成果）を増やすと、進捗とコストの評価はどう変わるでしょうか？**

まず「EV（成果）」のスライダーを80万円から100万円へ動かしましょう。棒の長さ、SV・CVの差、SPI・CPIの比率が連動します。PVだけ、ACだけを変えると、どちらの評価に影響するかも確認できます。

この教材では、同じ評価時点のPV・EV・ACを個別に変更します。PVとACは10万円以上に限定し、0で割る場合は扱いません。EVは0万円から変更できます。

<link rel="stylesheet" href="{{ '/assets/css/fe-evm-visualizer.css' | relative_url }}">

<div id="fe-evm-demo" class="fe-evm-demo" hidden>
  <div class="fe-evm-controls">
    <label class="fe-evm-pv" for="fe-evm-pv">PV（計画）：<output id="fe-evm-pv-value" for="fe-evm-pv">100万円</output>
      <input type="range" id="fe-evm-pv" min="10" max="200" step="10" value="100">
      <span class="fe-evm-track" aria-hidden="true"><span id="fe-evm-pv-bar"></span></span>
    </label>
    <label class="fe-evm-ev" for="fe-evm-ev">EV（成果）：<output id="fe-evm-ev-value" for="fe-evm-ev">80万円</output>
      <input type="range" id="fe-evm-ev" min="0" max="200" step="10" value="80">
      <span class="fe-evm-track" aria-hidden="true"><span id="fe-evm-ev-bar"></span></span>
    </label>
    <label class="fe-evm-ac" for="fe-evm-ac">AC（実費）：<output id="fe-evm-ac-value" for="fe-evm-ac">100万円</output>
      <input type="range" id="fe-evm-ac" min="10" max="200" step="10" value="100">
      <span class="fe-evm-track" aria-hidden="true"><span id="fe-evm-ac-bar"></span></span>
    </label>
  </div>
  <div class="fe-evm-summary" id="fe-evm-summary" role="status" aria-live="polite" aria-atomic="true">
    <div class="fe-evm-summary-group">
      <strong>進捗</strong>
      <span class="fe-evm-summary-values"><span id="fe-evm-summary-sv"></span><span id="fe-evm-summary-spi"></span></span>
      <span id="fe-evm-summary-progress"></span>
    </div>
    <div class="fe-evm-summary-group">
      <strong>コスト</strong>
      <span class="fe-evm-summary-values"><span id="fe-evm-summary-cv"></span><span id="fe-evm-summary-cpi"></span></span>
      <span id="fe-evm-summary-cost"></span>
    </div>
  </div>
  <div class="fe-evm-results">
    <div class="fe-evm-result"><strong>SV：スケジュール差異</strong><output id="fe-evm-sv"></output><span id="fe-evm-sv-calc"></span><span id="fe-evm-sv-judge"></span></div>
    <div class="fe-evm-result"><strong>CV：コスト差異</strong><output id="fe-evm-cv"></output><span id="fe-evm-cv-calc"></span><span id="fe-evm-cv-judge"></span></div>
    <div class="fe-evm-result"><strong>SPI：スケジュール効率</strong><output id="fe-evm-spi"></output><span id="fe-evm-spi-calc"></span><span id="fe-evm-spi-judge"></span></div>
    <div class="fe-evm-result"><strong>CPI：コスト効率</strong><output id="fe-evm-cpi"></output><span id="fe-evm-cpi-calc"></span><span id="fe-evm-cpi-judge"></span></div>
  </div>
  <p>見るポイント：PVを変えると進捗の評価だけが変わり、ACを変えるとコストの評価だけが変わります。</p>
  <button type="button" id="fe-evm-reset">初期値に戻す</button>
</div>
<noscript><p>初期例ではPV=100万円、EV=80万円、AC=100万円です。SVとCVは−20万円、SPIとCPIは0.80です。EVを100万円にすると、差異は0万円、効率指数は1になります。</p></noscript>
<script src="{{ '/assets/js/fe-evm-visualizer.js' | relative_url }}" defer></script>

## 科目Aでどう出る？

### まず、何を管理する手法かを見る

用語問題では、EVMの管理対象そのものを問われることがあります。

**コストとスケジュール → EVM**

反対に、次のような組合せはEVMの中心的な管理対象ではありません。

- コストとリスク
- スケジュールと品質
- 品質とリスク

**品質やリスクという言葉が入っているだけで、EVMと判断しない**ことがポイントです。

### PV・EV・ACが出たら比較対象を見る

まず、何と何を比較しているかを見ます。

- EVとPVを比べる：進捗を見る
- EVとACを比べる：コストを見る

判断は次のとおりです。

- $EV < PV$：予定より成果が少ない → 進捗遅れ
- $EV > PV$：予定より成果が多い → 進捗前倒し
- $EV < AC$：成果より費用が多い → コスト超過
- $EV > AC$：成果より費用が少ない → コスト効率が良い

### 差と比率を混同しない

- **SV・CV：** 差を表す
- **SPI・CPI：** 効率を比率で表す

科目Aでは、英字だけで覚えず、日本語へ置き換えると判断しやすくなります。

- PV：予定
- EV：成果
- AC：実費

### 現時点と完了時点を分ける

$EV < PV$ から分かるのは、**現時点で予定より進捗が遅れていること**です。

その後に挽回できる可能性もあるため、追加条件なしに「必ず完了日も遅れる」とは断定できません。

## どんな場面で使う？

EVMは、プロジェクトの途中で、次の2点を同時に確認するときに使います。

- 計画に対して作業がどこまで進んでいるか
- 得られた成果に対して費用を使い過ぎていないか

- PVとEVを比較：スケジュール状況を確認
- EVとACを比較：コスト状況を確認

単に「予定日を過ぎたか」や「予算をいくら使ったか」だけでなく、完了した作業の価値を基準に比較できる点が特徴です。

## よくある誤解・混同

### EVMはコストだけを管理する

誤りです。

EVMは、**コストとスケジュールの両方**を管理します。

- EVとPV：スケジュール
- EVとAC：コスト

### EVMは品質やリスクを直接管理する

誤りです。

品質管理やリスク管理もプロジェクトマネジメントでは重要ですが、EVMで直接比較する中心対象は **スケジュールとコスト** です。

### EV − PVをコストの式だと思う

誤りです。EV − PVは進捗を見る式です。

### EV − ACを進捗の式だと思う

誤りです。EV − ACはコストを見る式です。

### SPIやCPIは0を基準に判断する

誤りです。比率なので1を基準に判断します。

- 差異（SV・CV）：0が基準
- 効率（SPI・CPI）：1が基準

### EV − PVが負なら、必ず完了も遅れる

分かるのは、その時点で進捗が遅れていることです。将来の完了時点までは、追加条件なしに断定できません。

## 確認問題（基本情報技術者試験対策）

プロジェクトの進捗をEVMで測定するとき、EVMが主に管理する二つの対象として適切な組合せはどれか。

- ア. コストとスケジュール
- イ. コストとリスク
- ウ. スケジュールと品質
- エ. 品質とリスク

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：ア**

EVMでは、PV・EV・ACを比較して、**スケジュールとコスト**を定量的に把握します。

- EVとPVの比較 → スケジュール状況
- EVとACの比較 → コスト状況

品質やリスクは別の管理活動で扱います。

</details>

## まとめ（試験直前用）

- EVMの中心対象は **コストとスケジュール**
- PVは計画、EVは成果、ACは実費
- EV − PVは進捗を見る
- EV − PVが負なら現時点で進捗遅れ
- EV − ACはコストを見る
- EV − ACが負ならコスト超過
- SPI、CPIは1未満なら効率が悪い
- 差異は0、効率指数は1を基準に判断する
- 品質・リスクはEVMの直接の管理対象ではない

## 一次情報で確認する

### IPAの基本情報技術者試験シラバス

IPAの現行「基本情報技術者試験（レベル2）シラバス Ver.9.2」は、FEで学ぶ知識・技能の範囲を確認する一次情報です。EVMはプロジェクトマネジメント分野の学習と結び付けて整理します。

- [IPA：試験要綱・シラバスについて](https://www.ipa.go.jp/shiken/syllabus/gaiyou.html)

### EVMの国際規格

EVMそのものについては、**ISO 21508:2026**「Project, programme and portfolio management — Earned value management」が現行の国際規格です。

ISOは、EVMをプロジェクト・プログラム・ポートフォリオの管理で用いる実務として位置付け、目的と利点、他のマネジメントとの関係、プロセス、EVMシステムの基本的な必要事項などについて指針を示しています。

- [ISO 21508:2026：Earned value management](https://www.iso.org/standard/87899.html)

なお、旧版の **ISO 21508:2018 は2026年版への改訂に伴って廃止**されています。参考資料を探すと2018年版が見つかる場合がありますが、現在の記事では2026年版を参照します。

EVMシステムの導入・運用については、**ISO 21512:2024** が実装ガイダンスを提供しています。

- [ISO 21512:2024：Earned value management implementation guidance](https://www.iso.org/standard/63584.html)

FE対策では規格の詳細を暗記する必要はありません。まず、**EVとPVなら進捗、EVとACならコスト**という判断を優先します。

{% include fe_article_footer.html %}