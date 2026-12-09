---
layout: page
title: ひずみゲージとは？変形を電気抵抗の変化で測る仕組み【基本情報技術者試験】
description: ひずみゲージの仕組みと用途を、サーミスタ・ジャイロセンサー・ホール素子との違いから整理します。FE試験で「何を測るセンサーか」を見抜く判断基準も解説します。
permalink: /fe/strain-gauge/
tags: [fe, fe-technology, sensor, iot]
fe_section: テクノロジ系
fe_order: 95
fe_subsection: ハードウェア
last_modified_at: 2026-12-10
related_articles:
  - /fe/actuator/
  - /fe/iot/
  - /fe/ad-conversion/
---

<link rel="stylesheet" href="{{ '/assets/css/fe-strain-gauge-quiz.css' | relative_url }}">

## まず結論

**ひずみゲージは、物体のわずかな伸び・縮みや変形を測るセンサー**です。

物体が変形すると、ひずみゲージ内部の金属箔も伸び縮みし、電気抵抗が変化します。この変化を利用して、橋、高架道路、建物、機械部品などの状態を監視します。

FE試験では、次のように切り分けます。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="strain-table-1-term">測るもの</th><th role="columnheader" scope="col" id="strain-table-1-desc">センサー</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="strain-table-1-r0" headers="strain-table-1-term">温度</th><td role="cell" headers="strain-table-1-r0 strain-table-1-desc"><span class="study-comparison__label" aria-hidden="true">センサー</span>サーミスタ</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="strain-table-1-r1" headers="strain-table-1-term">回転・角速度</th><td role="cell" headers="strain-table-1-r1 strain-table-1-desc"><span class="study-comparison__label" aria-hidden="true">センサー</span>ジャイロセンサー</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="strain-table-1-r2" headers="strain-table-1-term">伸び・縮み・変形</th><td role="cell" headers="strain-table-1-r2 strain-table-1-desc"><span class="study-comparison__label" aria-hidden="true">センサー</span>ひずみゲージ</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="strain-table-1-r3" headers="strain-table-1-term">磁界</th><td role="cell" headers="strain-table-1-r3 strain-table-1-desc"><span class="study-comparison__label" aria-hidden="true">センサー</span>ホール素子</td></tr>
  </tbody>
</table>

> **変形なら、ひずみゲージ。**

---

## 直感的な説明

ひずみゲージは、構造物に貼り付けて使う「変形の見張り役」です。

```text
橋や高架道路に荷重がかかる
↓
部材がわずかに伸びる・縮む
↓
ひずみゲージの抵抗が変化する
↓
変形量を測定する
```

高架道路や橋は、車両の重さ、風、温度変化、地震などによって常に力を受けています。

見た目では分からないほど小さな変形でも、継続して測定することで、劣化や異常の兆候を早く見つけられます。

---

## 定義・仕組み

ひずみゲージは、薄い絶縁体の上に細い金属箔を折り返して配置したセンサーです。

物体に貼り付けると、物体の変形に合わせて金属箔も伸び縮みします。

```text
物体が引っ張られる
↓
金属箔が細く長くなる
↓
電気抵抗が増える
```

反対に、圧縮されると金属箔は短く太くなるため、抵抗は小さくなる方向へ変化します。

<figure class="strain-figure">
  <svg viewBox="0 0 320 288" role="img" aria-labelledby="strain-diagram-title strain-diagram-desc" xmlns="http://www.w3.org/2000/svg">
    <title id="strain-diagram-title">金属箔ひずみゲージの変形と抵抗の関係</title>
    <desc id="strain-diagram-desc">変形なしを基準とし、引張りでは金属箔が長くなり抵抗が増加し、圧縮では短くなり抵抗が減少する模式図。</desc>
    <g>
      <rect x="2" y="4" width="316" height="88" rx="9" fill="#f8fafc" stroke="#cbd5e1"/>
      <rect x="27" y="29" width="114" height="40" rx="4" fill="#e2e8f0" stroke="#64748b"/>
      <path d="M0 0 H90 Q100 0 100 5 T90 10 H10 Q0 10 0 15 T10 20 H90 Q100 20 100 25 T90 30 H0" transform="translate(32 34) scale(1.04 1)" fill="none" stroke="#475569" stroke-width="2.5" stroke-linecap="round"/>
      <text x="168" y="39" font-size="15" font-weight="bold" fill="#172b40">変形なし</text>
      <text x="168" y="62" font-size="14" fill="#475569">基準の抵抗</text>
    </g>
    <g>
      <rect x="2" y="100" width="316" height="88" rx="9" fill="#f8fafc" stroke="#cbd5e1"/>
      <rect x="9" y="125" width="150" height="40" rx="4" fill="#e2e8f0" stroke="#64748b"/>
      <path d="M0 0 H90 Q100 0 100 5 T90 10 H10 Q0 10 0 15 T10 20 H90 Q100 20 100 25 T90 30 H0" transform="translate(14 130) scale(1.4 1)" fill="none" stroke="#9a3412" stroke-width="2.5" stroke-linecap="round"/>
      <text x="168" y="135" font-size="15" font-weight="bold" fill="#172b40">引張り</text>
      <text x="168" y="158" font-size="14" fill="#9a3412">抵抗が増える ↑</text>
    </g>
    <g>
      <rect x="2" y="196" width="316" height="88" rx="9" fill="#f8fafc" stroke="#cbd5e1"/>
      <rect x="41" y="221" width="86" height="40" rx="4" fill="#e2e8f0" stroke="#64748b"/>
      <path d="M0 0 H90 Q100 0 100 5 T90 10 H10 Q0 10 0 15 T10 20 H90 Q100 20 100 25 T90 30 H0" transform="translate(46 226) scale(0.76 1)" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-linecap="round"/>
      <text x="168" y="231" font-size="15" font-weight="bold" fill="#172b40">圧縮</text>
      <text x="168" y="254" font-size="14" fill="#1d4ed8">抵抗が減る ↓</text>
    </g>
  </svg>
  <figcaption>金属箔の伸縮と抵抗変化（模式図。変形を強調して表示）</figcaption>
</figure>

この抵抗変化は非常に小さいため、実際にはホイートストンブリッジ回路などを使って電圧の変化として取り出します。

```text
わずかな抵抗変化
↓
ブリッジ回路で検出
↓
増幅
↓
ひずみに換算
```

試験では、数式よりも次の関係を押さえれば十分です。

> **変形によって抵抗値が変わる。**

---

## 科目Aでどう出る？

FE試験では、ひずみゲージ単体の細かい構造よりも、**どの物理量を測るセンサーか**が問われます。

### 判断表

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="strain-table-2-term">問題文のキーワード</th><th role="columnheader" scope="col" id="strain-table-2-desc">選ぶセンサー</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="strain-table-2-r0" headers="strain-table-2-term">温度、過熱、発熱</th><td role="cell" headers="strain-table-2-r0 strain-table-2-desc"><span class="study-comparison__label" aria-hidden="true">選ぶセンサー</span>サーミスタ</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="strain-table-2-r1" headers="strain-table-2-term">回転する速さ、角速度</th><td role="cell" headers="strain-table-2-r1 strain-table-2-desc"><span class="study-comparison__label" aria-hidden="true">選ぶセンサー</span>ジャイロセンサー</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="strain-table-2-r2" headers="strain-table-2-term">伸び、縮み、変形、荷重</th><td role="cell" headers="strain-table-2-r2 strain-table-2-desc"><span class="study-comparison__label" aria-hidden="true">選ぶセンサー</span>ひずみゲージ</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="strain-table-2-r3" headers="strain-table-2-term">磁界、磁石</th><td role="cell" headers="strain-table-2-r3 strain-table-2-desc"><span class="study-comparison__label" aria-hidden="true">選ぶセンサー</span>ホール素子</td></tr>
  </tbody>
</table>

### 選択肢の切り方

```text
変形を感知
↓
伸び・縮みを測る
↓
ひずみゲージ
```

「橋」「高架道路」「建物」「機械部品」と書かれていても、最終的には何を測るかを確認します。

- 温度ならサーミスタ
- 回転ならジャイロ
- 磁界ならホール素子
- 変形ならひずみゲージ

---

### 触って覚える：測定対象からセンサーを選ぶ

各事例で何を測りたいのかを考えて、4種類から選びましょう。回答後に理由を確認できます。最後に4問中の正解数が表示されます。

<script defer src="{{ '/assets/js/fe-strain-gauge-quiz.js' | relative_url }}"></script>

<div class="fe-learning-demo strain-quiz" data-strain-quiz hidden>
  <p data-strain-progress>第1問 / 4問</p>
  <p class="strain-quiz__question" data-strain-question tabindex="-1"></p>
  <div class="strain-quiz__choices" role="group" aria-label="センサーの選択">
    <button type="button" class="strain-quiz__button" data-strain-choice="thermistor">サーミスタ</button>
    <button type="button" class="strain-quiz__button" data-strain-choice="gyro">ジャイロセンサー</button>
    <button type="button" class="strain-quiz__button" data-strain-choice="strain">ひずみゲージ</button>
    <button type="button" class="strain-quiz__button" data-strain-choice="hall">ホール素子</button>
  </div>
  <p class="strain-quiz__feedback" data-strain-feedback role="status" aria-atomic="true"></p>
  <div class="strain-quiz__actions">
    <button type="button" class="strain-quiz__button strain-quiz__next" data-strain-next disabled>次の問題</button>
    <button type="button" class="strain-quiz__button" data-strain-reset>最初から</button>
  </div>
</div>

<div data-strain-fallback markdown="1">

選択肢（全事例共通）：サーミスタ／ジャイロセンサー／ひずみゲージ／ホール素子

**事例1：** 橋の鋼材が荷重によってわずかに伸び縮みする量を測りたい。

<details markdown="1" data-strain-case="strain">
<summary>センサーと理由を確認する（タップして開く）</summary>

ひずみゲージ。物体の伸縮による電気抵抗の変化を利用します。

</details>

**事例2：** ロボットの関節が回転する速さ（角速度）を検出したい。

<details markdown="1" data-strain-case="gyro">
<summary>センサーと理由を確認する（タップして開く）</summary>

ジャイロセンサー。角速度を測ります。

</details>

**事例3：** モータの温度上昇を電気抵抗の変化から測りたい。

<details markdown="1" data-strain-case="thermistor">
<summary>センサーと理由を確認する（タップして開く）</summary>

サーミスタ。温度による抵抗変化を利用します。

</details>

**事例4：** 回転軸に付けた磁石が通過したときの磁界を検出したい。

<details markdown="1" data-strain-case="hall">
<summary>センサーと理由を確認する（タップして開く）</summary>

ホール素子。磁界を検出します。

</details>

</div>

## どんな場面で使う？

ひずみゲージは、構造物や機械部品の状態監視に使われます。

### 橋・高架道路

車両の通過や地震による変形を測り、異常なひずみが生じていないかを監視します。

### 建物

柱や梁の変形を測り、荷重の偏りや劣化の兆候を確認します。

### 機械部品

軸、フレーム、ボルトなどに貼り付けて、設計どおりの強度があるかを確認します。

### ロードセル

荷重を加えると金属部品がわずかに変形します。その変形をひずみゲージで測り、力や重さへ換算します。

```text
力が加わる
↓
金属部品が変形する
↓
ひずみゲージが検出する
↓
荷重に換算する
```

---

## よくある誤解・混同

### サーミスタとの違い

サーミスタも抵抗値の変化を利用しますが、原因が違います。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col" id="strain-table-3-term">センサー</th><th role="columnheader" scope="col" id="strain-table-3-desc">抵抗が変わる原因</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th role="rowheader" scope="row" id="strain-table-3-r0" headers="strain-table-3-term">サーミスタ</th><td role="cell" headers="strain-table-3-r0 strain-table-3-desc"><span class="study-comparison__label" aria-hidden="true">抵抗が変わる原因</span>温度</td></tr>
    <tr role="row"><th role="rowheader" scope="row" id="strain-table-3-r1" headers="strain-table-3-term">ひずみゲージ</th><td role="cell" headers="strain-table-3-r1 strain-table-3-desc"><span class="study-comparison__label" aria-hidden="true">抵抗が変わる原因</span>変形</td></tr>
  </tbody>
</table>

> **温度で変わるならサーミスタ、変形で変わるならひずみゲージ。**

### ジャイロセンサーとの違い

ジャイロセンサーは、主に角速度や回転運動を検出します。

- スマートフォンの回転運動の検出
- ドローンの姿勢制御
- ロボットの姿勢推定（角速度の積分などを利用）

構造物の伸び縮みを測るセンサーではありません。

### ホール素子との違い

ホール素子は磁界を検出します。

- 磁石の接近
- モーターの回転位置
- ドアの開閉
- 電流の検出

変形ではなく、磁界が判断ワードです。

### ロードセルとの違い

ひずみゲージはセンサー素子です。

ロードセルは、ひずみゲージなどを利用して荷重や力を測る装置です。

```text
ひずみゲージ
→ 変形を検出する部品

ロードセル
→ 変形から荷重を求める装置
```

### ひずみゲージは亀裂を直接検出する？

ひずみゲージは、亀裂を画像として直接検出するものではありません。

通常とは異なるひずみを測定し、異常の可能性を判断する材料にします。ひずみは元の長さに対する長さの変化の割合であり、荷重や亀裂そのものを直接測るわけではありません。

センサーと制御装置の役割は[アクチュエータ](/fe/actuator/)、遠隔監視の流れは[IoT](/fe/iot/)、アナログ電圧をデジタル値にする処理は[A/D変換](/fe/ad-conversion/)で確認できます。

---

## まとめ（試験直前用）

- ひずみゲージは物体の伸び・縮み・変形を測る
- 変形による電気抵抗の変化を利用する
- 橋、高架道路、建物、機械部品の監視に使う
- ロードセルは、ひずみゲージを利用して荷重を測る装置
- サーミスタは温度を測る
- ジャイロセンサーは回転・角速度を測る
- ホール素子は磁界を測る

> **温度はサーミスタ、回転はジャイロ、変形はひずみゲージ、磁界はホール素子。**

{% include fe_article_footer.html %}
