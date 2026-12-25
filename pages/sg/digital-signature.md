---
layout: page
title: 電子署名とは？本人証明と改ざん検知を整理【SG試験】
description: "電子署名は、署名者の秘密鍵で署名し、対応する公開鍵で検証することで、署名者の確認と改ざん検知を行う仕組みです。データの内容を秘密にする暗号化や、共有鍵を使うMACとは目的や鍵の使い方が異なります。否認防止と、公開鍵の持ち主を証明する電子証明書の役割を区別します。"
permalink: /sg/digital-signature/
prev: /sg/mac-message-authentication-code/
next: /sg/xml-signature/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/digital-signature.png
  width: 1200
  height: 630
  alt: "送信者が秘密鍵で署名し、文書と署名を送信し、受信者が送信者の公開鍵で署名を検証する流れ。"
tags: [sg, sg-security-overview, crypto_auth, it_security_operations]
last_modified_at: 2026-12-06
---

## まず結論
電子署名は、**送信者が本人であることの証明（認証）と、データの改ざん検知を同時に行う仕組み**です。  
SG試験では「なりすまし防止と改ざん検知の両方」を判断させる問題で問われます。

<picture>
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/digital-signature.png"
       width="1200" height="630"
       alt="送信者が秘密鍵で署名し、文書と署名を送信し、受信者が送信者の公開鍵で署名を検証する流れ。"
       loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

---

## このページで切り分けること（先にここだけ）

このページは、**電子署名の役割（本人証明・改ざん検知・否認防止）**を中心に整理します。

- 電子署名：署名者確認＋改ざん検知＋否認防止
- MAC：改ざん検知と送信者確認（否認防止は弱い）
- 電子証明書：公開鍵が誰のものかを証明

> 迷ったら、
> **「あとで“自分は関係ない”と言えないようにする話か」**を見ます。  
> 言い逃れを防ぐ話なら電子署名です。

## SG試験で選択肢を切る判断軸（電子署名編）

- 「署名者があとで否認しにくい」
  → 電子署名の論点


- 「秘密鍵で署名し、公開鍵で検証する」  
  → 電子署名
- 「公開鍵の持ち主の正当性を示す」  
  → 電子証明書
- 「共有鍵で改ざん検知する」  
  → MAC

- 「ソフトウェア配布元が正しいか」「配布物が書き換えられていないか」  
  → 電子署名（コード署名）の論点

## 関連記事との役割分担（混同防止）

- 証明書の役割を確認したい → [電子証明書とは？公開鍵の正当性を証明する仕組み【SG試験】](/sg/digital-certificate/)
- MACとの違いを比べたい → [MACとデジタル署名の違いとは？改ざん検知と否認防止で整理【SG試験】](/sg/mac-vs-digital-signature/)
- MAC単体を確認したい → [メッセージ認証符号（MAC）とは？共有鍵で改ざんを検知する仕組み【SG試験】](/sg/mac-message-authentication-code/)

---
## 直感的な説明
「実印＋改ざん防止の封印」をイメージすると分かりやすいです。

- 実印 → 本人が押した証明（本人性）
- 封印 → 開けられた形跡を確認（改ざん検知）

👉  
**誰が送ったか + 中身が変わっていないか**を同時に確認できる仕組みです。

---

## 定義・仕組み
電子署名は、主に

- ハッシュ関数
- 公開鍵暗号（例：RSA）

を組み合わせて実現します。

基本の流れを、署名と検証に分けて確認しましょう。

### ① 送信側

<figure style="box-sizing:border-box;margin:1rem 0;padding:.5rem;border:1px solid #cbd5e1;border-radius:9px;background:#fff;color:#263746;">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 255" width="300" height="255" style="display:block;width:100%;height:auto;max-width:420px;margin:auto;" role="img" aria-labelledby="sg-sign-title sg-sign-desc">
    <title id="sg-sign-title">秘密鍵で電子署名を生成する流れ</title>
    <desc id="sg-sign-desc">メッセージをハッシュ化し、署名生成処理に秘密鍵を使う。元のメッセージと生成した署名を送る。秘密鍵は送らない。</desc>
    <g fill="none" stroke="#475569" stroke-width="1.7" stroke-linejoin="round">
      <path d="M90 43 V65 m-4 -7 l4 7 l4 -7"/>
      <path d="M90 105 V135 m-4 -7 l4 7 l4 -7"/>
      <path d="M195 155 H160 m7 -4 l-7 4 l7 4"/>
      <path d="M90 175 V205 m-4 -7 l4 7 l4 -7"/>
      <path d="M20 24 H9 V225 H20 m-7 -4 l7 4 l-7 4"/>
    </g>
    <g stroke="#64748b" fill="#f1f5f9">
      <rect x="20" y="5" width="140" height="38" rx="6"/>
      <rect x="20" y="65" width="140" height="40" rx="6"/>
      <rect x="20" y="135" width="140" height="40" rx="6" fill="#e2eefb" stroke="#527ba5"/>
      <rect x="195" y="135" width="100" height="40" rx="6" fill="#fff0ce" stroke="#ad8848"/>
      <rect x="20" y="205" width="260" height="42" rx="6" fill="#e2f2e9" stroke="#4c806d"/>
    </g>
    <g text-anchor="middle" fill="#263746" font-size="14">
      <text x="90" y="29">メッセージ</text><text x="90" y="90">ハッシュ化</text>
      <text x="90" y="160" font-weight="700">署名を生成</text>
      <text x="245" y="160" font-weight="700">秘密鍵</text>
      <text x="150" y="231">送信：メッセージ ＋ 署名</text>
      <text x="90" y="121" font-size="12" text-anchor="start" dx="8">ハッシュ値</text>
    </g>
  </svg>
  <figcaption style="font-size:.9rem;line-height:1.6;">秘密鍵は送信者が安全に管理し、受信者には渡しません。メッセージ自体は署名によって暗号化されません。</figcaption>
</figure>

1. メッセージのハッシュ値を求める（方式によって署名処理内部で行う）。
2. 送信者の**秘密鍵で署名を生成**する。
3. メッセージと署名を送る。

---

### ② 受信側

<figure style="box-sizing:border-box;margin:1rem 0;padding:.5rem;border:1px solid #cbd5e1;border-radius:9px;background:#fff;color:#263746;">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 232" width="320" height="232" style="display:block;width:100%;height:auto;max-width:420px;margin:auto;" role="img" aria-labelledby="sg-verify-title sg-verify-desc">
    <title id="sg-verify-title">公開鍵による電子署名の検証</title>
    <desc id="sg-verify-desc">受信メッセージのハッシュ値、受信した署名、信頼できる公開鍵がそれぞれ独立した矢印で署名検証処理につながる。検証結果は成功または失敗。</desc>
    <g fill="none" stroke="#475569" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round">
      <path d="M57 48 V68 m-4 -7 l4 7 l4 -7"/>
      <path d="M57 104 V138 H87 m-7 -4 l7 4 l-7 4"/>
      <path d="M160 48 V118 m-4 -7 l4 7 l4 -7"/>
      <path d="M263 48 V138 H233 m7 -4 l-7 4 l7 4"/>
      <path d="M160 160 V177 H82 V190 m-4 -7 l4 7 l4 -7"/>
      <path d="M160 177 H238 V190 m-4 -7 l4 7 l4 -7"/>
    </g>
    <g stroke="#64748b" fill="#f1f5f9">
      <rect x="5" y="6" width="104" height="42" rx="5"/>
      <rect x="118" y="6" width="84" height="42" rx="5"/>
      <rect x="218" y="6" width="90" height="42" rx="5" fill="#fff0ce" stroke="#ad8848"/>
      <rect x="5" y="68" width="104" height="36" rx="5"/>
      <rect x="87" y="118" width="146" height="42" rx="6" fill="#e2eefb" stroke="#527ba5"/>
      <rect x="17" y="190" width="130" height="35" rx="6" fill="#e2f2e9" stroke="#4c806d"/>
      <rect x="173" y="190" width="130" height="35" rx="6" fill="#fbe5e2" stroke="#a43d36"/>
    </g>
    <g fill="#263746" text-anchor="middle" font-size="14">
      <text x="57" y="22">受信</text><text x="57" y="39">メッセージ</text>
      <text x="160" y="22">受信した</text><text x="160" y="39">署名</text>
      <text x="263" y="32" font-weight="700">公開鍵</text>
      <text x="57" y="91">ハッシュ化</text>
      <text x="160" y="144" font-weight="700">署名を検証</text>
      <text x="82" y="212" font-weight="700">検証成功</text>
      <text x="238" y="212" font-weight="700">検証失敗</text>
    </g>
  </svg>
  <figcaption style="font-size:.9rem;line-height:1.6;">受信したメッセージと署名を、送信者の信頼できる公開鍵で検証します。</figcaption>
</figure>

1. 受信したメッセージのハッシュ値を求める（方式によって検証処理内部で行う）。
2. メッセージ、署名、送信者の公開鍵を使って**署名を検証**する。
3. 検証が成功したか確認する。

RSA署名の説明では、秘密鍵による署名と公開鍵による確認を「暗号化・復号」にたとえることがあります。ただし実際には署名方式に応じた署名生成・検証処理を行います。すべての署名方式で署名からハッシュ値を復号するわけではありません。

### 改ざんがある場合とない場合

| 受信した内容 | 検証結果 |
|---|---|
| 元のメッセージと元の署名 | 成功 |
| メッセージだけ変更、署名は元のまま | 失敗 |

正しい公開鍵を使い、署名生成・検証が正常に行われる例です。検証成功は、対応する秘密鍵で署名されたことと、署名対象の完全性を確認する根拠になります。本人性の判断には公開鍵の信頼性と秘密鍵の適切な管理も必要です。検証失敗時は改ざんだけでなく、鍵や署名の誤りなども考えられるため、内容を信頼せず原因を確認します。

---

SG試験では  
**「秘密鍵で署名 → 公開鍵で検証」**  
が超重要ポイントです。

---

## どんな場面で使う？
### 使う場面
- 電子契約
- メール署名
- ソフトウェア配布（正当性確認）

👉 現場では  
**署名者の確認と改ざん検知を同時に行う必要があるとき**

---

### 使うと誤解しやすい場面
- 内容を隠したい  
→ 電子署名は暗号化ではない（機密性は別）

---

## よくある誤解・混同
SG試験の超重要ポイントです。

### ❌ 電子署名＝暗号化
→ ⭕  
- 暗号化：機密性  
- 電子署名：**認証＋改ざん検知**

---

### ❌ 公開鍵で署名する
→ ⭕  
- 署名：秘密鍵  
- 検証：公開鍵  

---

### ❌ MACと同じ
→ ⭕  
- MAC：鍵共有（対称鍵）  
- 電子署名：**公開鍵暗号（非対称鍵）**

---

### ❌ ハッシュだけで十分
→ ⭕  
- ハッシュ：信頼できる比較用ハッシュ値があれば改ざん検知  
- 電子署名：**本人証明もできる**

---

### ❌ 電子署名でソフトウェアの利用制限ができる
→ ⭕  
電子署名の主目的は、**配布元の正当性確認と改ざん検知**です。  
ライセンス制御（特定利用者だけ使えるようにする）は、別の仕組み（ライセンス認証・アカウント制御など）です。

---

### ❌ 電子署名で著作権そのものを証明できる
→ ⭕  
電子署名は「誰が署名したか」と「改ざんされていないか」を確認する技術です。  
著作権の帰属そのものを法的に確定する機能とは切り分けて考えます。

---

### ❌ 電子署名を付けると改変が不可能になる
→ ⭕  
改変そのものは可能です。  
ただし、改変されると署名検証が失敗し、**改ざんを検知できる**のがポイントです。

---

## 例題で確認：配布ファイルの正当性確認が問われたとき

「公開されたインストーラが正規の配布元によるもので、途中で書き換えられていないことを利用者が確認できるようにする対策はどれか」という問題では、  
**電子署名（コード署名）**を選ぶのが基本です。

### この設問の切り分け

- 配布元が正しいか、改ざんされていないかを検証したい  
  → 電子署名（秘密鍵で署名、公開鍵で検証）
- ソフトの実行可能ユーザを制限したい  
  → ライセンス認証・アクセス制御
- ソフトを暗号化して中身を読めなくしたい  
  → 暗号化（機密性）
- 改変自体を技術的に不可能にしたい  
  → 電子署名の役割ではない（検知はできる）

> SG試験では、**「正当性確認・改ざん検知」**なら電子署名、  
> **「利用制限」**ならアクセス制御、**「秘匿」**なら暗号化、と役割で切り分けると正答しやすくなります。

---

👉 SG試験では  
**「本人証明が必要 → 電子署名」**  
で切り分けます。

---

## 確認問題（SG試験対策）

電子署名で主に確認できる性質として、最も適切なものはどれか。

- ア. 通信の可用性だけを保証する。
- イ. 送信者のなりすまし防止と改ざん検知に役立つ。
- ウ. 盗聴防止のみを実現し、改ざん検知はできない。
- エ. 署名があれば鍵管理は不要になる。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

### 解説
- ア：可用性そのものを直接保証する仕組みではありません。  
- イ：真正性・完全性・否認防止の確保に関係します。  
- ウ：盗聴防止は主に暗号化の役割です。  
- エ：秘密鍵管理はむしろ重要です。  

👉 判断ポイント  
電子署名は「誰が作ったか」「改ざんされていないか」を見る技術。

</details>

## まとめ（試験直前用）
- 電子署名は**本人証明＋改ざん検知**
- 秘密鍵で署名／公開鍵で検証
- ハッシュ＋公開鍵暗号で構成される
- 機密性は別（暗号化）

👉 判断基準  
**本人証明＋改ざん検知 → 電子署名  
共有鍵での改ざん検知・送信者確認 → MAC  
機密性 → 暗号化**

## 公式情報・参考リンク
- [e-Gov法令検索｜電子署名及び認証業務に関する法律](https://laws.e-gov.go.jp/law/412AC0000000102)
- [総務省｜国民のためのサイバーセキュリティサイト（電子署名）](https://www.soumu.go.jp/main_sosiki/joho_tsusin/security/basic/tool/09.html)

{% include sg_article_footer.html %}
