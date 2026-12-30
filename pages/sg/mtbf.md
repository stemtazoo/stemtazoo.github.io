---
layout: page
title: "MTBFとは？平均故障間隔の意味と稼働率との関係【SG試験】"
description: MTBFは平均故障間隔を表し、システムが故障せずに動き続ける時間の長さを示す指標です。値が大きいほど信頼性が高い点、MTTRや稼働率との関係、可用性計算でどの値を見るかをSG試験向けに整理します。SG試験の出題文で迷いやすい判断ポイントも確認します。
permalink: /sg/mtbf/
tags: [sg, sg-management]
prev: /sg/man-in-the-middle-attack/
next: /sg/mttr/
last_modified_at: 2026-12-31
---

## まず結論

MTBF（Mean Time Between Failures：平均故障間隔）は、修理可能なシステムが故障してから次に故障するまでの平均稼働時間を表す指標です。

SG試験では、MTBFをMTTR（平均復旧時間）と取り違えず、障害記録からMTBF・MTTR・稼働率を求めて、故障を減らす対策と復旧を早める対策のどちらが必要か判断できることが重要です。

IPAの現行SGシラバス（Ver.1.4.1）では、システムの評価指標のうち「システムの信頼性特性と評価」に、信頼性指標と信頼性計算（MTBF、MTTR、稼働率）が挙げられています。

## このページで切り分けること（先にここだけ）

このページは、**MTBF（壊れにくさ）**を中心に整理します。

- MTBF：故障と故障の間の平均稼働時間。修理時間や修理待ち時間は含めない
- MTTR：故障してから復旧するまでの平均時間
- 稼働率：稼働時間が、稼働時間と停止時間の合計に占める割合

> 迷ったら、**「動いている時間か、止まっている時間か」**を見ます。

## SG試験で選択肢を切る判断軸（MTBF編）

- 「故障から次の故障までの平均稼働時間」→ MTBF
- 「復旧までに要する平均時間」→ MTTR
- 「MTBFが長いほど、他条件が同じなら稼働率は高い」→ 正しい
- 「MTBFが長いシステムは、必ず稼働率も高い」→ MTTRが長ければ稼働率が下がるため、必ずとはいえない

## 関連記事との役割分担（混同防止）

- MTTRを中心に確認したい → [MTTRとは？平均復旧時間の意味と短縮の考え方【SG試験】](/sg/mttr/)
- 可用性の概念やSLAでの読み取り方を確認したい → [稼働率とは？可用性の考え方とSLAでの判断基準【SG試験】](/sg/availability/)

---

## 直感的な説明

MTBFは、複数回の稼働時間を平均して求める「どれくらい壊れにくいか」の目安です。1回だけの稼働時間ではなく、故障と故障の間の稼働時間を平均した値です。

たとえば、あるサーバが120時間、180時間、300時間稼働して、そのたびに故障したとします。稼働時間はばらついていますが、平均すると200時間です。この200時間がMTBFです。

ただし、MTBFが200時間でも、次回必ず200時間故障しないわけではありません。120時間で故障することも、300時間動き続けることもあります。MTBFは平均であり、製品の寿命や無故障期間を保証するものではありません。

---

## 定義・仕組み

### MTBFの定義と対象範囲

MTBFはMean Time Between Failuresの略で、日本語では平均故障間隔といいます。修理して再び使えるシステムについて、故障と故障の間にある稼働時間の平均を表します。

NISTの用語集でも、MTBFはある故障から次の故障までの平均時間であり、修理待ち時間、修理時間、再確認などに要する時間を含めず、システムが利用可能で稼働している時間だけを測るものと説明されています。

次の図で、MTBFとMTTRがそれぞれどの時間を対象にするか確認してください。

<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:stretch;margin:16px 0;" role="img" aria-label="稼働、故障、復旧、稼働を繰り返す時間軸。稼働時間がMTBFの対象、復旧時間がMTTRの対象です。">
  <div style="flex:2 1 160px;background:#e8f3ec;border:2px solid #2e7d5b;border-radius:10px;padding:12px;text-align:center;"><strong>稼働</strong><br>MTBFの対象</div>
  <div style="flex:0 1 auto;align-self:center;font-weight:bold;">故障 →</div>
  <div style="flex:1 1 120px;background:#fdecea;border:2px solid #b3543f;border-radius:10px;padding:12px;text-align:center;"><strong>修理待ち・修理・確認</strong><br>MTTRの対象</div>
  <div style="flex:0 1 auto;align-self:center;font-weight:bold;">復旧 →</div>
  <div style="flex:2 1 160px;background:#e8f3ec;border:2px solid #2e7d5b;border-radius:10px;padding:12px;text-align:center;"><strong>稼働</strong><br>MTBFの対象</div>
</div>

つまり、故障してから復旧するまでの時間はMTBFに入れません。その停止時間はMTTR側で扱います。

### 障害記録からMTBF・MTTR・稼働率を求める

架空のサーバについて、次の障害記録があるとします。観測期間は、稼働時間と復旧時間だけで構成される単純化した例です。3回とも復旧が完了しており、故障回数と復旧完了回数が一致する前提です。計画停止や、観測開始前・終了後の時間は含めていません。

- 稼働時間：120時間、180時間、300時間
- 復旧時間：2時間、4時間、6時間
- 故障回数：3回

MTBFは、稼働時間の合計を故障回数で割って求めます。

$$
\mathrm{MTBF}=\frac{120+180+300}{3}=\frac{600}{3}=200\text{時間}
$$

MTTRは、復旧時間の合計を故障回数で割って求めます。

$$
\mathrm{MTTR}=\frac{2+4+6}{3}=\frac{12}{3}=4\text{時間}
$$

稼働率は、稼働時間が観測期間全体に占める割合です。この例では観測期間が600時間の稼働と12時間の復旧で構成されるため、次のようになります。

$$
\text{稼働率}=\frac{600}{600+12}\times100=\frac{600}{612}\times100\fallingdotseq98.04\%
$$

同じ関係は、MTBFとMTTRを使って次の式でも表せます。

$$
\text{稼働率}=\frac{\mathrm{MTBF}}{\mathrm{MTBF}+\mathrm{MTTR}}\times100
$$

実際に当てはめると、200÷（200＋4）×100≒98.04％となり、障害記録から直接求めた稼働率と一致します。

### MTBFだけでは稼働率を判断できない理由

別のシステムのMTBFが300時間、MTTRが10時間だとします。稼働率は次のとおりです。

$$
\frac{300}{300+10}\times100\fallingdotseq96.77\%
$$

このシステムは、先ほどのサーバ（MTBF 200時間）より故障しにくい一方、故障したときの復旧に時間がかかるため、稼働率は約98.04％から約96.77％へ下がります。

したがって、稼働率を判断するときは、MTBFの長さだけではなく、MTTRの短さも合わせて見る必要があります。

### 稼働率の式が成立する前提とSLAの測定条件

稼働率＝MTBF÷（MTBF＋MTTR）という式は、観測期間が稼働時間と故障による停止時間で構成され、MTBFとMTTRが同じ対象・同じ期間の記録から求められている場合に使えます。

一方、SLA上の稼働率は、契約で定めた測定条件によって決まります。たとえば、測定対象の時間帯、計画停止を除外するかどうか、部分的な機能低下を停止として数えるかどうかが、単純な計算例と異なる場合があります。

そのため、SLAの達成可否を判断するときは、MTBFとMTTRから求めた値だけでなく、契約上の測定対象と除外条件を確認してください。

### MTBFの推定値にはばらつきがある

NISTの信頼性モデルでは、一定の故障発生率を仮定したモデルについて、故障回数に応じてMTBF推定値の信頼区間を求める方法が示されています。これは一定の故障発生率という前提を置いたモデルであり、すべてのシステムに無条件に当てはまるものではありません。

障害記録が少ない場合、MTBFの計算値が実態を十分に表していない可能性もあります。数値を比較するときは、観測期間と故障回数も合わせて確認してください。

---

## どんな場面で使う？

### 故障を減らす対策と復旧を早める対策を分ける

MTBFとMTTRは、改善策の方向を分けるために使います。

<table class="study-comparison study-comparison--pair" id="sg-mtbf-pair" role="table" aria-label="MTBFとMTTRの改善策の違い">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader">観点</th><th scope="col" role="columnheader" id="sg-mtbf-pair-col-1">MTBFを延ばす</th><th scope="col" role="columnheader" id="sg-mtbf-pair-col-2">MTTRを短くする</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-mtbf-pair-row-1">目的</th>
      <td role="cell" headers="sg-mtbf-pair-row-1 sg-mtbf-pair-col-1"><span class="study-comparison__label" aria-hidden="true">MTBFを延ばす</span>故障そのものを減らす</td>
      <td role="cell" headers="sg-mtbf-pair-row-1 sg-mtbf-pair-col-2"><span class="study-comparison__label" aria-hidden="true">MTTRを短くする</span>故障しても早く復旧する</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-mtbf-pair-row-2">代表的な対策</th>
      <td role="cell" headers="sg-mtbf-pair-row-2 sg-mtbf-pair-col-1"><span class="study-comparison__label" aria-hidden="true">MTBFを延ばす</span>予防保守、故障原因の分析と再発防止、部品交換、負荷や環境条件の見直し</td>
      <td role="cell" headers="sg-mtbf-pair-row-2 sg-mtbf-pair-col-2"><span class="study-comparison__label" aria-hidden="true">MTTRを短くする</span>復旧手順の整備、監視と切り分けの迅速化、予備機や交換部品の準備</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-mtbf-pair-row-3">判断の手がかり</th>
      <td role="cell" headers="sg-mtbf-pair-row-3 sg-mtbf-pair-col-1"><span class="study-comparison__label" aria-hidden="true">MTBFを延ばす</span>故障回数が多く、MTBFが短い</td>
      <td role="cell" headers="sg-mtbf-pair-row-3 sg-mtbf-pair-col-2"><span class="study-comparison__label" aria-hidden="true">MTTRを短くする</span>故障回数は少なくても、1回当たりの停止が長い</td>
    </tr>
  </tbody>
</table>

予防保守や原因分析は、同じ故障の再発を防いでMTBFを延ばす方向の対策です。復旧手順や予備機は、故障の発生自体を防ぐものではありませんが、停止時間を短くしてMTTRを改善します。

### MTBFとMTTRの変化から改善策を判断する事例

ある業務システムでは、先月はMTBFが200時間、MTTRが4時間で、稼働率は約98.04％でした。今月はMTBFが150時間に短くなった一方、予備機への切り替え手順を整えたため、MTTRは2時間に短くなりました。今月の稼働率は、150÷（150＋2）×100≒98.68％です。

稼働率だけを見ると改善していますが、故障は以前より頻繁に起きています。復旧手順の改善は効果があったものの、次は故障原因を分析し、予防保守や部品交換によってMTBFの低下を止める必要があります。

このように、稼働率の変化だけでなく、MTBFとMTTRがそれぞれどう動いたかを見ることで、次に取るべき対策を判断できます。

### 注意が必要な場面

- MTBFとMTTRを入れ替えて読む
- 修理時間や修理待ち時間をMTBFに含める
- MTBFが長いことだけを根拠に、稼働率が高いと判断する
- SLAの測定条件を確認せず、単純な稼働率の計算結果で達成可否を決める

---

## よくある誤解・混同

### 誤解1：MTBFは復旧時間である

MTBFは稼働している時間の平均です。故障してから復旧するまでの平均時間はMTTRです。

### 誤解2：MTBFが200時間なら、200時間は故障しない

MTBFは平均値です。200時間より早く故障することも、長く稼働することもあります。製品の寿命や無故障期間の保証ではありません。

### 誤解3：MTBFが長ければ復旧も早い

MTBFは故障しにくさ、MTTRは復旧の速さを表します。故障しにくいシステムでも、復旧手順や予備部品がなければ、故障時の停止が長くなることがあります。

### 誤解4：MTBFが長いシステムは、必ず稼働率が高い

稼働率はMTBFとMTTRの組み合わせで決まります。MTBF 300時間・MTTR 10時間の稼働率は約96.77％で、MTBF 200時間・MTTR 4時間の約98.04％より低くなります。

### SG試験のひっかけ

- MTBFとMTTRの説明を入れ替える
- 修理待ち時間をMTBFに含める
- MTBFだけを示して稼働率の高低を断定させる
- 平均値であるMTBFを、故障しない期間の保証のように書く

選択肢では、まず「稼働時間か、停止時間か」を確認し、稼働率の判断ではMTBFとMTTRの両方を見てください。

---

## 確認問題（SG試験対策）

あるサーバの障害記録では、稼働時間の合計が600時間、復旧時間の合計が12時間、故障回数が3回でした。観測期間は稼働時間と復旧時間で構成されるものとします。このサーバに関する判断として、最も適切なものはどれか。

- ア. MTBFは204時間であり、修理時間も含めて計算する。
- イ. MTBFは200時間、MTTRは4時間、稼働率は約98.04％である。
- ウ. MTBFが200時間なので、次回は少なくとも200時間故障しないことが保証される。
- エ. MTBF 300時間、MTTR 10時間のシステムよりMTBFが短いため、このサーバの稼働率は必ず低い。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

### 解説

- ア：不適切。MTBFは稼働時間の合計600時間を故障回数3回で割るため200時間であり、修理時間は含めません。
- イ：適切。MTBFは600÷3＝200時間、MTTRは12÷3＝4時間、稼働率は600÷612×100≒98.04％です。
- ウ：不適切。MTBFは平均稼働時間であり、無故障期間を保証するものではありません。
- エ：不適切。比較対象の稼働率は300÷310×100≒96.77％であり、MTBFが長くてもMTTRが長ければ稼働率は低くなります。

👉 判断ポイント  
MTBFは稼働時間、MTTRは停止時間を対象とし、稼働率は両方を合わせて判断します。

</details>

## まとめ（試験直前用）

- MTBFは、修理可能なシステムの故障と故障の間の平均稼働時間である。
- 修理時間や修理待ち時間はMTBFに含めず、MTTR側で扱う。
- MTBFは平均値であり、寿命や無故障期間を保証しない。
- 稼働率はMTBFとMTTRの両方で決まるため、MTBFだけで判断しない。
- 故障が多い場合は予防保守や原因分析、停止が長い場合は復旧手順や予備機の整備を検討する。

## 公式情報・参考リンク

- [NIST Engineering Statistics Handbook: Glossary](https://itl.nist.gov/div898/handbook/glossary.htm)
  - MTBFが修理待ち時間や修理時間を含めず、稼働している時間だけを測る指標であることの根拠です。
- [NIST Engineering Statistics Handbook: Constant repair rate (HPP/exponential) model](https://itl.nist.gov/div898/handbook/apr/section4/apr451.htm)
  - 一定の故障発生率を仮定したモデルで、MTBF推定値の信頼区間を扱う資料です。前提を置いたモデルであり、すべてのシステムへの一般化には注意が必要です。
- [IPA 情報セキュリティマネジメント試験（レベル2）シラバス Ver.1.4.1](https://www.ipa.go.jp/shiken/syllabus/dbu78f0000005vcr-att/syllabus_sg_ver1_4_1.pdf)
  - 現行シラバスのシステムの評価指標に、信頼性指標と信頼性計算（MTBF、MTTR、稼働率）が挙げられています。

{% include sg_article_footer.html %}
