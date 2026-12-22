---
layout: page  
title: "SOC・CSIRT・JPCERT/CCの違いとは？役割と関係を図で整理【SG試験】"
description: "SOC・CSIRT・JPCERT/CCの違いと関係を整理。監視・対応・外部連携の役割分担を理解し、SG試験・情報セキュリティマネジメント試験でのひっかけポイントを解説します。 試験対策として重要語の定義・具体例・よくある誤解をまとめ、短時間で復習できるように整理しています。"
permalink: /sg/soc-csirt-jpcert/  
tags: [sg, sg-security-management]  
prev: /sg/security-org-practice/  
next: /sg/csrf/  
last_modified_at: 2026-12-23
---

## まず結論  
- **SOC＝監視・検知**  
- **CSIRT＝対応・復旧**  
- **JPCERT/CC＝外部連携・調整**  

👉 SG試験は  
**「誰が何をやるか」で切る問題が中心**

---

## このページで切り分けること（先にここだけ）

このページは、**SOC・CSIRT・JPCERT/CCの役割分担**を中心に整理します。

- SOC：監視・検知を行う
- 組織内CSIRT：事故対応・封じ込め・復旧を調整する
- JPCERT/CC：組織横断の外部連携・情報共有を行う

<table class="study-comparison study-comparison--stack" role="table" aria-label="SOC・組織内CSIRT・JPCERT/CCの主な役割">
  <thead role="rowgroup">
    <tr role="row">
      <th id="security-org-role-col-0" scope="col" role="columnheader">組織・機能</th>
      <th id="security-org-role-col-1" scope="col" role="columnheader">主な役割</th>
      <th id="security-org-role-col-2" scope="col" role="columnheader">試験での判断軸</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="security-org-role-row-0" scope="row" role="rowheader" headers="security-org-role-col-0">SOC</th>
      <td role="cell" headers="security-org-role-row-0 security-org-role-col-1"><span class="study-comparison__label" aria-hidden="true">主な役割</span>ログやアラートを監視・分析し、異常を検知</td>
      <td role="cell" headers="security-org-role-row-0 security-org-role-col-2"><span class="study-comparison__label" aria-hidden="true">試験での判断軸</span>監視・検知</td>
    </tr>
    <tr role="row">
      <th id="security-org-role-row-1" scope="row" role="rowheader" headers="security-org-role-col-0">組織内CSIRT</th>
      <td role="cell" headers="security-org-role-row-1 security-org-role-col-1"><span class="study-comparison__label" aria-hidden="true">主な役割</span>影響を調査し、封じ込め・復旧を関係部署と調整</td>
      <td role="cell" headers="security-org-role-row-1 security-org-role-col-2"><span class="study-comparison__label" aria-hidden="true">試験での判断軸</span>自組織の事故対応</td>
    </tr>
    <tr role="row">
      <th id="security-org-role-row-2" scope="row" role="rowheader" headers="security-org-role-col-0">JPCERT/CC</th>
      <td role="cell" headers="security-org-role-row-2 security-org-role-col-1"><span class="study-comparison__label" aria-hidden="true">主な役割</span>国内外の関係組織との情報共有・対応調整を支援</td>
      <td role="cell" headers="security-org-role-row-2 security-org-role-col-2"><span class="study-comparison__label" aria-hidden="true">試験での判断軸</span>組織横断の連携</td>
    </tr>
  </tbody>
</table>

> 迷ったら、**「監視の担当か、対応の担当か、外部連携の担当か」**を見ます。実際の業務には重なりがあり、CSIRTは組織横断型も含む総称です。このページでは組織内CSIRTを比較対象にします。

## SG試験で選択肢を切る判断軸（SOC/CSIRT/JPCERT編）

- 「ログ監視」「アラート監視」「24時間監視」
  → SOCの話

- 「インシデント対応」「封じ込め」「原因調査」
  → CSIRTの話

- 「外部機関と連携」「他組織への注意喚起」
  → JPCERT/CCの話

## 関連記事との役割分担（混同防止）

- SOCを単体で確認したい → [SOCとは？SIEMを使って監視する組織【SG試験】](/sg/soc/)
- CSIRTを単体で確認したい → [CSIRTとは？組織内インシデント対応の基本【SG試験】](/sg/csirt/)
- JPCERT/CCを単体で確認したい → [JPCERT/CCとは？国内外のインシデント対応を調整する組織【SG試験】](/sg/jpcert-cc/)

---

## 直感的な説明  

セキュリティ対応は、1つの組織で全部やるわけではありません。  

役割ごとに分かれています👇  

- SOC：異常を見つける  
- 組織内CSIRT：関係部署と事故対応を進める  
- JPCERT/CC：外部とつなぐ  

👉 イメージ  

- SOC＝監視カメラ  
- CSIRT＝現場の対応班  
- JPCERT/CC＝組織を越えた連絡・調整役  

---

## 定義・仕組み  

### 全体の流れ（超重要）  

架空の企業で不審なログインが検知されたときの連携例です。

<figure style="margin:16px 0 20px;max-width:100%;">
  <ol style="margin:0;padding-inline-start:2em;">
    <li style="padding:10px;border:1px solid #8b949e;border-radius:6px;"><strong>SOC：監視・検知</strong><br>不審なログインのアラートを分析し、必要な初動対応を行い、CSIRTに報告する。</li>
    <li style="padding:10px;border:2px solid #3273b5;border-radius:6px;margin-top:8px;"><strong>組織内CSIRT：対応・復旧の調整</strong><br>影響を調べ、担当部署とアカウント停止などの封じ込め、復旧、再発防止を進める。</li>
    <li style="padding:10px;border:1px solid #8b949e;border-radius:6px;margin-top:8px;"><strong>JPCERT/CC：必要に応じた外部連携</strong><br>他組織への影響などがある場合、情報共有や対応調整の支援を受ける。</li>
  </ol>
  <figcaption>役割分担の一例。外部連携は必要に応じて対応の途中から並行して行われ、すべての事故でこの順番になるわけではありません。</figcaption>
</figure>

実際の担当範囲や決裁権限は組織の体制・手順によって異なります。

---

## どんな場面で使う？  

### 正しい流れ  
- SOCがアラートを検知  
- CSIRTが原因調査・封じ込め  
- 外部影響があればJPCERT/CCと連携  

---

### 間違いやすい流れ  
- ❌ SOCは一切対応を行わないと決めつける（定められた初動対応を担う場合がある）
- ❌ JPCERT/CCが被害組織に代わって復旧の責任を負うと考える
- ❌ 組織内CSIRTを監視だけの専門部署と捉える

---

## よくある誤解・混同  

### ① SOCとCSIRTの違い  
- SOC：監視・検知  
- 組織内CSIRT：**対応・復旧の調整**

👉 判断基準  
**「監視・検知が中心か、事故対応全体の調整が中心か？」**

---

### ② CSIRTとJPCERT/CCの違い  
- CSIRT：自社対応  
- JPCERT/CC：**外部調整・支援**  

👉 判断基準  
**「自組織内の対応か、複数組織間の調整か？」**

---

### ③ JPCERT/CCの役割の誤解  
- ❌ 被害組織に代わり自動的に復旧や意思決定を担う
- ⭕ 情報共有・調整・技術的支援

👉 **被害組織と外部の調整・支援役を区別するのがポイント**

---

## まとめ（試験直前用）  

- SOC＝監視・検知  
- CSIRT＝対応・復旧  
- JPCERT/CC＝外部連携  

---

### 切り分けルール（これだけ覚える）  

- 「異常を見つける」→SOC  
- 「対応・復旧する」→CSIRT  
- 「外部と連携する」→JPCERT/CC  

👉 **「誰が動くか」で判断する**

## 公式情報・参考リンク
- [JPCERT/CC｜CSIRTガイド](https://www.jpcert.or.jp/csirt_material/files/guide_ver1.0_20211130.pdf)
- [JPCERT/CC｜JPCERT/CCとは](https://www.jpcert.or.jp/about/)
- [FIRST｜Team Types Within the Context of Services Frameworks v1.2（CSIRT・SOCなど）](https://www.first.org/standards/frameworks/csirts/team-type_1-2)

{% include sg_article_footer.html %}
