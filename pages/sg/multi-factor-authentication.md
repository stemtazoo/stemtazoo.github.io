---
layout: page
title: "多要素認証（MFA）とは？認証強化の仕組みと判断ポイント【SG試験】"
description: "多要素認証は、知識・所持・生体という異なる種類の認証要素を二つ以上組み合わせ、認証突破のリスクを下げる仕組みです。同じ要素を二回使う二段階認証との違いや、パスワードと秘密の質問がともに知識要素である点を押さえ、要素数を問う選択肢を判定できます。"
permalink: /sg/multi-factor-authentication/
prev: /sg/password-hash-authentication/
next: /sg/mfa-vs-step-auth/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/multi-factor-authentication.png
  width: 1200
  height: 630
  alt: "パスワード（知識）とICカード（所持）は多要素認証になるが、パスワードと秘密の質問は両方とも知識要素なので多要素認証にならない。"
tags: [sg, sg-security-measures, crypto_auth, access_control]
last_modified_at: 2026-12-07
---

## まず結論
多要素認証（MFA）とは、異なる種類の認証要素を組み合わせて本人確認を強化する仕組みであり、SG試験では「異なる要素を使っているか」を見抜くことが重要です。

<picture>
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/multi-factor-authentication.png"
       width="1200" height="630"
       alt="パスワード（知識）とICカード（所持）は多要素認証になるが、パスワードと秘密の質問は両方とも知識要素なので多要素認証にならない。"
       loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

---

## 直感的な説明
パスワードだけの認証は、知られてしまうと突破されます。

そこで👇

- パスワード（知っている）
- スマホ（持っている）

👉 2つを組み合わせると安全性が上がります。

---

つまり  
**1つではなく“別の種類”を組み合わせるのがポイント**

---

## 定義・仕組み
多要素認証は、異なる認証要素を複数組み合わせて本人確認を行う方式です。

---

### ■ 認証要素の3種類（最重要）
#### ① 知識要素（Something you know）
- パスワード
- 暗証番号

---

#### ② 所持要素（Something you have）
- スマートフォン
- ICカード
- ワンタイムパスワード

---

#### ③ 生体要素（Something you are）
- 指紋
- 顔認証

---

👉  
**異なる要素を組み合わせて初めてMFA**

---

### ■ 具体例
- パスワード＋ワンタイムパスワード → MFA（◎）
- パスワード＋秘密の質問 → 同じ知識要素（✕）

---

## どんな場面で使う？
### ■ 使う場面
- ログイン認証
- クラウドサービス
- 管理者アカウント

---

👉 SG試験では  
「これは多要素認証か？」と問われます。

IPAも、不正ログイン対策としてMFAの利用を推奨しており、**ID・パスワードが不正利用されても、それだけではログインできない**点を利点として説明しています。

- [IPA：不正ログイン対策特集ページ](https://www.ipa.go.jp/security/anshin/measures/account_security.html)
- [IPA：インターネットサービスへの不正ログインによる被害が増加中](https://www.ipa.go.jp/security/anshin/attention/2025/mgdayori20250828.html)
- [IPA：「情報セキュリティ10大脅威 2026」解説書［組織編］](https://www.ipa.go.jp/security/10threats/omgdg50000008fi8-att/kaisetsu_2026_soshiki.pdf)

---

### ■ 使うと誤解しやすい場面
- 2つ使っていればMFA  
  → 同じ要素ならNG

---

## よくある誤解・混同

### ❌ 「2つ認証すれば多要素認証」
→ ⭕ 異なる種類である必要がある

---

### ❌ 「パスワード＋秘密の質問＝MFA」
→ ⭕ 両方とも知識要素なので違う

---

### ❌ 「多段階認証＝多要素認証」
→ ⭕  
- 多段階 → 回数  
- 多要素 → 種類

---

### ■ SG試験でのひっかけ
- 「パスワード＋秘密の質問」  
→ MFAではない

- 「ICカード＋パスワード」  
→ MFA

👉  
**“種類が違うか”で判断する**

---

## まとめ（試験直前用）
- MFA＝異なる認証要素の組み合わせ
- 知識・所持・生体の3種類
- 同じ種類を2つ使ってもMFAではない
- SGでは「種類の違い」で判断する
- 迷ったら要素の分類を見る

## 公式情報・参考リンク
- [NIST SP 800-63B｜Digital Identity Guidelines](https://csrc.nist.gov/pubs/sp/800/63/b/upd2/final)

{% include sg_article_footer.html %}
