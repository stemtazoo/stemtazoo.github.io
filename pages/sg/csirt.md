---
layout: page  
title: "CSIRTとは？組織内インシデント対応の基本【SG試験】"
description: CSIRTは、組織内外のセキュリティ事故に対して連絡調整、分析、対応支援を行うチームです。SOCとの違い、JPCERT/CCなど外部窓口との関係、発生後の対応責任をSG試験向けに切り分けます。監視専門組織かインシデント対応組織かを見分けます。
permalink: /sg/csirt/  
tags: [sg, sg-security-management]  
next: /sg/nisc/  
last_modified_at: 2026-12-23
---

## まず結論  
- **CSIRTは、セキュリティインシデントに対応する専門チームの総称である。**  
- **組織内だけでなく、外部支援・調整など複数の種類がある。**  
- SG試験では「社内対応（CSIRT）か、外部支援（JPCERT/CCなど）か」で切る。  

---

## 直感的な説明  
会社でトラブルが起きたとき、  
現場で対応する専門チームが必要ですよね。  

CSIRTはまさにそれで、  
**セキュリティ事故に対応する“専門チームの総称”**です。  

ただしポイントはここ👇  

👉 **CSIRTは1種類じゃない**  

- 社内で対応するチーム  
- 国や業界をまたいで連携するチーム  
- 外部から支援するチーム  

など、役割ごとに分かれています。  

👉 イメージ：  
**CSIRT＝消防隊（ただし、現場隊・指令センター・支援隊などがある）**

---

## 定義・仕組み  
CSIRT（シーサート：Computer Security Incident Response Team）は、対象となる組織や利用者のセキュリティインシデントに備え、調査・対応・復旧を支援または調整するチームや機能の総称です。実際の作業範囲は組織や委任された役割によって異なります。

---

### 平時・有事・事後の役割

事故が起きてから動くだけでなく、普段から対応できる体制を整えます。

<table class="study-comparison study-comparison--stack" role="table" aria-label="組織内CSIRTの活動段階">
  <thead role="rowgroup">
    <tr role="row">
      <th id="csirt-phase-col-0" scope="col" role="columnheader">段階</th>
      <th id="csirt-phase-col-1" scope="col" role="columnheader">主な役割</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="csirt-phase-row-0" scope="row" role="rowheader" headers="csirt-phase-col-0">平時（備え）</th>
      <td role="cell" headers="csirt-phase-row-0 csirt-phase-col-1"><span class="study-comparison__label" aria-hidden="true">主な役割</span>脅威・脆弱性情報の収集、対応手順や連絡網の整備、訓練</td>
    </tr>
    <tr role="row">
      <th id="csirt-phase-row-1" scope="row" role="rowheader" headers="csirt-phase-col-0">有事（対応）</th>
      <td role="cell" headers="csirt-phase-row-1 csirt-phase-col-1"><span class="study-comparison__label" aria-hidden="true">主な役割</span>報告受付、影響範囲の調査、関係部署と封じ込めや復旧を調整</td>
    </tr>
    <tr role="row">
      <th id="csirt-phase-row-2" scope="row" role="rowheader" headers="csirt-phase-col-0">事後（改善）</th>
      <td role="cell" headers="csirt-phase-row-2 csirt-phase-col-1"><span class="study-comparison__label" aria-hidden="true">主な役割</span>原因の振り返り、再発防止策の検討、手順や訓練の見直し</td>
    </tr>
  </tbody>
</table>

たとえば社内PCに不審な動作が見つかった場合、組織内CSIRTは関係部署と影響を確認し、必要な隔離や復旧を調整します。実作業は担当部署と分担することがあります。

---

## CSIRTの分類（ここが試験ポイント）  

主な活動範囲によって、CSIRTは次のように分かれます。  

### ① 組織内CSIRT  
- 自社のシステム・従業員を対象  
- いわゆる「社内対応チーム」  

👉 **SG試験で基本的に問われるのはこれ**

---

### ② 国際連携CSIRT  
- 国や地域単位で活動  
- 複数組織の調整を行う  

---

### ③ コーディネーションセンター  
- 他のCSIRT同士の調整役  
- 情報共有・連携支援  

👉 例：**JPCERT/CC**  

---

### ④ 分析センター  
- インシデント情報の分析・研究  
- 脅威情報の提供  

---

### ⑤ ベンダーチーム  
- 自社製品の利用者を支援  
- 脆弱性対応など  

---

### ⑥ インシデントレスポンスプロバイダー  
- 契約した顧客に対して対応支援  
- 外部委託型の対応チーム  

---

### 重要ポイント  
- **CSIRT＝組織内だけではない（総称）**  
- ただし試験では  
  👉 **「組織内CSIRT」が基本**  

---

## どんな場面で使う？  

### 使う場面（正しい理解）  
- 自社でインシデントが発生したとき  
- 被害拡大を防ぐための初動対応  
- 原因調査・再発防止  

---

### 使うと誤解しやすい場面  
- ❌ 外部の相談窓口だけ（それはコーディネーション系CSIRT）  
- ❌ 経営方針の決定そのものを担う組織（CSIRTは経営層の判断を支援することがある）  

---

## よくある誤解・混同  

### ① JPCERT/CCとの違い  
- CSIRT（組織内）：**自社の対応を行う**  
- JPCERT/CC：**外部から支援・調整するCSIRT**  

👉 JPCERT/CCは  
**「コーディネーションセンター型CSIRT」**  

👉 SG試験ではここが超重要  

---

### ② SOCとの違い  
- SOC：監視・検知が中心  
- 組織内CSIRT：**インシデント対応・復旧の調整が中心**

SOCも定められた手順で初動対応を担う場合があります。試験では「監視・検知」と「事故対応全体の調整」のどちらが主役かを見ます。

SOC・CSIRT・JPCERT/CCの関係や連携の流れは、[3組織の役割比較](/sg/soc-csirt-jpcert/)で図と表を使って整理しています。

---

### ③ ISMSとの違い  
- ISMS：管理の仕組み  
- CSIRT：**実働部隊**  

👉 「ルール」か「現場」か  

### ④ PSIRTとの違い
- PSIRT（Product Security Incident Response Team）：提供する製品・サービスの脆弱性報告の受付、分析、修正・情報公開などが中心
- 組織内CSIRT：自組織のIT環境で発生したインシデントへの対応が中心

両者は連携することもあります。試験では対象が「自社のIT環境」か「提供する製品・サービス」かを見ます。

---

## 確認問題（SG試験対策）

次のうち、組織内CSIRTの役割として最も適切なものはどれか。

- ア. 自社で発生したセキュリティインシデントについて、検知後の調査・対応・復旧を行う。
- イ. 暗号アルゴリズムの安全性を評価し、電子政府向けの推奨暗号リストを作成する。
- ウ. 事業継続のための経営方針を定め、情報セキュリティ基本方針として社外に宣言する。
- エ. Web通信を常時暗号化し、利用者とサーバ間の通信内容を保護する。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：ア**

### 解説
- ア：正解です。組織内CSIRTは自社のインシデント対応を担う実働チームです。
- イ：CRYPTRECの役割です。暗号の評価であり、事故対応ではありません。
- ウ：情報セキュリティ基本方針や経営層の役割に近い説明です。
- エ：HTTPSやTLSによる通信保護の説明です。

👉 判断ポイント  
CSIRTは「インシデント発生後に、調査・対応・復旧まで動くチーム」と押さえます。

</details>

## まとめ（試験直前用）  

- CSIRT＝**インシデント対応チームの総称**  
- 基本は「組織内CSIRT＝社内対応チーム」  
- 種類あり  
  - 組織内  
  - 調整（JPCERT/CC）  
  - 分析・ベンダなど  
- 選択肢の切り方  
  - 「外部支援」→JPCERT/CC  
  - 「監視だけ」→SOC  
  - 「対応・復旧」→CSIRT  

👉 **「誰のために動くか（自社か外部か）」で切る**

## 公式情報・参考リンク
- [JPCERT/CC｜CSIRTガイド（平時・有事・事後の活動）](https://www.jpcert.or.jp/csirt_material/files/guide_ver1.0_20211130.pdf)
- [FIRST｜Team Types Within the Context of Services Frameworks v1.2（CSIRT・PSIRT・SOC）](https://www.first.org/standards/frameworks/csirts/team-type_1-2)
- [JPCERT/CC｜脆弱性情報ハンドリング](https://www.jpcert.or.jp/vh/)
- [IPA｜セキュリティインシデント対応机上演習教材](https://www.ipa.go.jp/security/anshin/mgdayori20210720.html)

{% include sg_article_footer.html %}
