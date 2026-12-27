---
layout: page
title: プライバシー・バイ・デザインとは？設計段階から守る考え方【G検定対策】
description: "プライバシー・バイ・デザインは、企画・設計の段階から運用まで一貫してプライバシー保護を組み込む考え方です。故障予知サービスを例に、必要な個人データだけを扱い、初期設定からアクセスを制限する設計を確認します。事後の対策や注意書きを加えるだけの方法との違いが分かります。"
permalink: /gk/privacy-by-design/
tags: [gk, ethics, privacy]
gk_section: AIの法律と倫理/プライバシー・個人情報保護/保護設計・技術
gk_order: 1
last_modified_at: 2026-12-27
---

## まず結論

**プライバシー・バイ・デザイン（Privacy by Design：PbD）**とは、製品やサービスの企画・設計段階からプライバシー保護を組み込み、開発・運用・廃止まで継続して保護する考え方です。

G検定では、**問題発生後の対処ではなく事前の予防、利用者任せにしない初期設定、データのライフサイクル全体での保護**という3点に注目しましょう。

## 直感的な説明

例えば、AIで設備の異常を検知するサービスを開発するとします。振動や温度を分析するために、作業者の氏名まで毎回記録する必要はあるでしょうか？

すべての情報を集めてから漏えい対策を考えるのではなく、**最初に「目的に必要なデータは何か」を考える**のがプライバシー・バイ・デザインの発想です。

必要な情報だけを収集する仕組みを設計すれば、もし後で問題が起きても、そもそも不要な個人情報が蓄積されていないため、リスクを抑えることにつながります。

## 定義・仕組み

### プライバシー・バイ・デザインの7原則

カナダ・オンタリオ州の情報プライバシー・コミッショナーを務めたアン・カブキアン（Ann Cavoukian）が提唱した考え方です。オンタリオ州の[公式解説資料（2018年）](https://www.ipc.on.ca/sites/default/files/legacy/2018/01/pbd.pdf)に示される7原則を、学習用に整理します。

1. **事前の予防**：プライバシー侵害が起きる前にリスクを見つけ、対策する。
2. **初期設定で保護**：利用者が設定を変更しなくても、プライバシーが守られるようにする。
3. **設計への組込み**：システムの構造や業務手順に保護策を組み込む。
4. **機能と保護の両立**：プライバシーのためにサービスの機能を必ず犠牲にするという発想ではなく、双方を成立させる方法を探す。
5. **ライフサイクル全体で保護**：データの収集、利用、保存、廃棄の各段階で保護する。
6. **透明性と検証可能性**：データの取扱いや保護策を説明でき、第三者などが検証できるようにする。
7. **利用者中心**：利用者の利益を尊重し、分かりやすい説明や使いやすい選択肢を用意する。

7原則は、単なる情報漏えい防止ではなく、**プライバシー保護を製品の機能や組織の運用に組み込む**ことを重視しています。

### 具体例：故障予知システムの設計

架空の製造設備向けAIサービスを例に、後付け中心の設計と、プライバシー保護を組み込む設計を比較します。

<table class="study-comparison study-comparison--pair" role="table" aria-label="故障予知システムにおける後付け中心と保護を組み込む設計の比較">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="gk-pbd-lifecycle-c0">工程</th><th role="columnheader" scope="col" id="gk-pbd-lifecycle-c1">後付け中心の設計</th><th role="columnheader" scope="col" id="gk-pbd-lifecycle-c2">プライバシーを組み込む設計</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-pbd-lifecycle-r0" headers="gk-pbd-lifecycle-c0">企画</th>
      <td role="cell" headers="gk-pbd-lifecycle-r0 gk-pbd-lifecycle-c1"><span class="study-comparison__label" aria-hidden="true">後付け中心の設計</span>先に全項目を集め、後から不要な情報を削る。</td>
      <td role="cell" headers="gk-pbd-lifecycle-r0 gk-pbd-lifecycle-c2"><span class="study-comparison__label" aria-hidden="true">プライバシーを組み込む設計</span>故障予知に必要なデータを決め、不要な担当者名は収集しない。</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-pbd-lifecycle-r1" headers="gk-pbd-lifecycle-c0">設計</th>
      <td role="cell" headers="gk-pbd-lifecycle-r1 gk-pbd-lifecycle-c1"><span class="study-comparison__label" aria-hidden="true">後付け中心の設計</span>誰でも担当者の情報を閲覧できる初期設定にする。</td>
      <td role="cell" headers="gk-pbd-lifecycle-r1 gk-pbd-lifecycle-c2"><span class="study-comparison__label" aria-hidden="true">プライバシーを組み込む設計</span>設備IDと担当者情報を分離し、閲覧権限を役割ごとに限定する。</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-pbd-lifecycle-r2" headers="gk-pbd-lifecycle-c0">開発・試験</th>
      <td role="cell" headers="gk-pbd-lifecycle-r2 gk-pbd-lifecycle-c1"><span class="study-comparison__label" aria-hidden="true">後付け中心の設計</span>本番の個人データを目的や権限を確認せず試験に使う。</td>
      <td role="cell" headers="gk-pbd-lifecycle-r2 gk-pbd-lifecycle-c2"><span class="study-comparison__label" aria-hidden="true">プライバシーを組み込む設計</span>架空の試験データを用意し、権限のない利用者に情報が表示されないか確認する。</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-pbd-lifecycle-r3" headers="gk-pbd-lifecycle-c0">運用・廃止</th>
      <td role="cell" headers="gk-pbd-lifecycle-r3 gk-pbd-lifecycle-c1"><span class="study-comparison__label" aria-hidden="true">後付け中心の設計</span>必要性を見直さず、情報を保管し続ける。</td>
      <td role="cell" headers="gk-pbd-lifecycle-r3 gk-pbd-lifecycle-c2"><span class="study-comparison__label" aria-hidden="true">プライバシーを組み込む設計</span>保存期間・アクセス記録・削除方法を定め、運用中も定期的に見直す。</td>
    </tr>
  </tbody>
</table>

故障予知に温度・振動・設備IDがあれば十分な場合、担当者名は分析用データに含めない設計が考えられます。一方、保守作業の記録に担当者情報が必要なら、用途や閲覧範囲を別に定めます。設備IDも他の情報との照合で個人を識別できる場合があるため、氏名を取り除くだけで匿名化が完了するとは限りません。

**個人情報を一切使わないことではなく、目的に必要な範囲と保護方法をあらかじめ決めること**がポイントです。

### Privacy by DesignとPrivacy by Defaultの違い

Privacy by Default（プライバシー・バイ・デフォルト）は、利用者が特別な操作をしなくても、初期状態で適切な保護が働くようにする考え方です。

<table class="study-comparison study-comparison--pair" role="table" aria-label="Privacy by DesignとPrivacy by Defaultの判断軸">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="gk-pbd-default-c0">判断軸</th><th role="columnheader" scope="col" id="gk-pbd-default-c1">Privacy by Design</th><th role="columnheader" scope="col" id="gk-pbd-default-c2">Privacy by Default</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-pbd-default-r0" headers="gk-pbd-default-c0">着目点</th>
      <td role="cell" headers="gk-pbd-default-r0 gk-pbd-default-c1"><span class="study-comparison__label" aria-hidden="true">Privacy by Design</span>企画から廃止までの設計・運用全体</td>
      <td role="cell" headers="gk-pbd-default-r0 gk-pbd-default-c2"><span class="study-comparison__label" aria-hidden="true">Privacy by Default</span>利用者が何もしない場合の初期設定</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-pbd-default-r1" headers="gk-pbd-default-c0">具体例</th>
      <td role="cell" headers="gk-pbd-default-r1 gk-pbd-default-c1"><span class="study-comparison__label" aria-hidden="true">Privacy by Design</span>データの収集目的、アクセス制御、保存期間を企画時から設計する。</td>
      <td role="cell" headers="gk-pbd-default-r1 gk-pbd-default-c2"><span class="study-comparison__label" aria-hidden="true">Privacy by Default</span>任意のデータ共有を初期状態でオフにする。</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="gk-pbd-default-r2" headers="gk-pbd-default-c0">試験のキーワード</th>
      <td role="cell" headers="gk-pbd-default-r2 gk-pbd-default-c1"><span class="study-comparison__label" aria-hidden="true">Privacy by Design</span>上流工程からの予防、継続的な組込み</td>
      <td role="cell" headers="gk-pbd-default-r2 gk-pbd-default-c2"><span class="study-comparison__label" aria-hidden="true">Privacy by Default</span>初期設定で保護、必要最小限</td>
    </tr>
  </tbody>
</table>

Privacy by Defaultはプライバシー・バイ・デザインの7原則の一つに対応する考え方で、互いに排他的ではありません。

### GDPR第25条との関係

EUの一般データ保護規則（GDPR）第25条は、適用対象となる管理者に対して、設計段階と処理時の適切な技術的・組織的対策、および初期設定で目的に必要な個人データだけを処理するための対策を求めています。

初期設定で必要最小限にする対象は、収集するデータ量だけでなく、処理の範囲、保存期間、アクセス可能性にも及びます。

プライバシー・バイ・デザインは広い設計思想であり、GDPR第25条は法的な要求を規定するものです。7原則を理解しただけでGDPRへの適合が保証されるわけではありません。

## いつ使う？（得意・不得意）

### 得意なこと

- AIの学習用データを選ぶ段階で、目的に不要な個人情報の収集を避ける。
- 推薦サービスなどで、任意のデータ利用を利用者に分かりやすく選択してもらう。
- 開発後も保存期間やアクセス権を見直し、不要になった情報の削除まで考慮する。

### 苦手・注意点

プライバシー・バイ・デザインは設計思想なので、導入を宣言するだけで安全になるものではありません。具体的な保護策の実装、検証、継続的な運用が必要です。

また、アクセス制御や暗号化でデータを守っていても、目的に不要な情報を大量に集めていれば、それだけで適切なプライバシー保護ができたとはいえません。

## G検定ひっかけポイント

### 類似用語を見分ける

- **プライバシー・バイ・デザイン**：いつ、どのように保護策をシステム全体に組み込むかという設計思想。
- **Privacy by Default**：利用者が何もしなくても適切な保護が働くようにする初期設定の考え方。
- **匿名化**：個人を識別できないようにデータを加工すること。単に氏名を削除するだけでは十分とは限らない。
- **[差分プライバシー](/gk/differential-privacy/)**：1人分のデータの有無が出力の確率分布に与える影響を制限する数学的な保証。

匿名化や差分プライバシーは、必要に応じてプライバシー・バイ・デザインを実現するために検討できる手段です。

### 選択肢の正誤を切る判断基準

- ❌「問題が発生した後に対策することが中心」→ 事前の予防を重視する。
- ❌「利用者が自分で設定を変更して初めて保護される」→ 初期設定で保護することも重視する。
- ❌「システムの設計が終了したら対策も終了する」→ 運用・廃棄まで継続する。
- ❌「プライバシー保護のためにはサービスの機能を必ず失う」→ 両立できる方法を検討する。
- ❌「匿名化や差分プライバシーという個別技術の別名である」→ 特定技術ではなく設計思想である。

## まとめ（試験直前用）

- Privacy by Design＝企画・設計段階から保護を組み込み、廃棄まで継続する。
- Privacy by Default＝利用者任せにせず、初期状態で保護する。
- GDPR第25条は設計段階と初期設定でのデータ保護を規定する。
- 匿名化や差分プライバシーは設計思想と区別する。

## 参考資料（一次情報・公式資料）

- [Privacy by Design｜Information and Privacy Commissioner of Ontario](https://www.ipc.on.ca/sites/default/files/legacy/2018/01/pbd.pdf)
  - 2018年の公式解説。7つの基本原則と設計思想を確認できます。
- [GDPR（Regulation (EU) 2016/679）第25条｜EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679)
  - 設計段階および初期設定でのデータ保護を規定した条文です。
- [Guidelines 4/2019 on Article 25｜European Data Protection Board（2020年最終版）](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_201904_dataprotection_by_design_and_by_default_v2.0_en.pdf)
  - データ量、処理範囲、保存期間、アクセス可能性など、初期設定の具体的な考え方を確認できます。

{% include gk_article_footer.html %}
