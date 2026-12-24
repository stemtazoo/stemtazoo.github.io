---
layout: page
title: "自己署名証明書（オレオレ証明書）とは？危険性と信頼の仕組みを図解【SG試験】"
description: "自己署名証明書は、証明書に含まれる公開鍵に対応する秘密鍵で署名した証明書です。CA署名証明書との違い、ルート証明書が信頼される理由、HTTPSでも中間者攻撃を防げない場合を図解します。社内CAの利用やブラウザ警告への対応を通して、暗号化とサーバ認証を区別して判断できるようにします。"
permalink: /sg/self-signed-certificate/
prev: /sg/root-intermediate-certificate/
next: /sg/certificate-revocation-crl-ocsp/
tags: [sg, crypto_auth, sg-security-overview, network]
last_modified_at: 2026-12-24
---

## まず結論

**自己署名証明書（Self-signed Certificate）とは、証明書に含まれる公開鍵に対応する秘密鍵で、その証明書自身に電子署名した証明書**です。

Webサーバが自分で発行し、利用者の端末で信頼されていないものは、俗に「オレオレ証明書」とも呼ばれます。

SG試験では、次の2点を区別して判断します。

- **暗号化**：通信内容を盗み見られないようにする。
- **サーバ認証**：通信相手が意図したサーバであることを確認する。

自己署名証明書でもTLSによる暗号化は可能ですが、相手の証明書を信頼できる根拠がなければ、なりすましを見抜けません。一方、事前に信頼されたルートCAの自己署名証明書は、証明書検証の起点として利用されます。

---

## 直感的な説明

会社の社員証を例に考えてみましょう。

- 初対面の人が自分で作った社員証を提示する。
- その会社が本人を確認して発行した社員証を提示する。

どちらも氏名と写真が載っていますが、前者は誰の確認も受けていないため、初めて会った人には信用する根拠がありません。

ただし、会社から正式な手続で社員証の照合用情報を事前に受け取っていれば、判断は変わります。

証明書も同様です。**証明書があるかどうかだけではなく、何を根拠にその証明書を信頼するか**が重要です。

---

## 定義・仕組み

### 自己署名証明書とCA署名証明書の違い

電子証明書には、公開鍵、発行者（Issuer）、主体（Subject）、有効期限などの情報が含まれます。

- 自己署名証明書：主体自身の秘密鍵で署名し、証明書に含まれる公開鍵でその署名を検証できる。
- CA署名証明書：認証局（CA）の秘密鍵で署名し、発行元CAの公開鍵で署名を検証する。

自己署名証明書は通常、発行者と主体が一致します。ただし、名前が一致することだけでは自己署名であることを判定できず、署名を確認する必要があります。

自己署名の検証が成功しても、記載された名前と公開鍵が本当に意図した相手のものかを、署名だけで判断することはできません。この区別と証明書チェーンの検証は、[RFC 5280 §3.2・§6.1.1](https://www.rfc-editor.org/rfc/rfc5280.html)に基づきます。

### ブラウザが証明書を信頼する仕組み

<figure style="margin:16px 0 20px;" aria-label="CA署名証明書と未信頼の自己署名サーバ証明書の信頼の比較">
  <div style="display:flex;flex-wrap:wrap;gap:12px;align-items:stretch;">
    <div style="flex:1 1 240px;min-width:0;box-sizing:border-box;border:1px solid #8abcae;border-radius:8px;background:#f0faf6;color:#16463b;padding:12px;text-align:center;overflow-wrap:anywhere;">
      <strong>CA署名のサーバ証明書</strong>
      <div style="margin:10px 0 0;padding:8px;background:#fff;border:1px solid #8abcae;border-radius:5px;">ルートCA証明書<br>信頼ストアに事前登録済み<br>（一般に自己署名）</div>
      <div style="padding:4px;">↓ 署名</div>
      <div style="padding:8px;background:#fff;border:1px solid #8abcae;border-radius:5px;">中間CA証明書</div>
      <div style="padding:4px;">↓ 署名</div>
      <div style="padding:8px;background:#fff;border:1px solid #8abcae;border-radius:5px;">サーバ証明書</div>
      <div style="padding:6px;">↑ ブラウザが上位へ検証</div>
      <div style="padding:8px;border-radius:5px;background:#d7f0e5;"><strong>信頼の起点に到達</strong><br>ほかの検証条件も満たせば接続</div>
    </div>
    <div style="flex:1 1 240px;min-width:0;box-sizing:border-box;border:1px solid #deb3a9;border-radius:8px;background:#fff5f2;color:#652b24;padding:12px;text-align:center;overflow-wrap:anywhere;">
      <strong>未信頼の自己署名サーバ証明書</strong>
      <div style="margin:10px 0 0;padding:8px;background:#fff;border:1px dashed #bb7666;border-radius:5px;">信頼済みの起点<br>に結び付かない</div>
      <div style="padding:8px;font-weight:bold;">× 信頼の連鎖なし</div>
      <div style="padding:8px;background:#fff;border:1px solid #deb3a9;border-radius:5px;">サーバ証明書<br>自分自身で署名</div>
      <div style="padding:6px;">↑ ブラウザが検証</div>
      <div style="padding:8px;border-radius:5px;background:#f9ddd6;"><strong>信頼を確立できない</strong><br>通常は警告・接続を中止</div>
    </div>
  </div>
  <figcaption style="margin-top:8px;">署名そのものが検証できることと、証明書が信頼できることは別です。中間CAを使う一般的な構成を例にしています。</figcaption>
</figure>

通常、ブラウザはサーバ証明書の署名を検証し、信頼済みのルートCAまで証明書チェーンをたどります。さらに、接続先のホスト名、有効期限などを確認します。失効確認については、証明書やクライアントの検証方針によって確認方法が異なります。サービス名の照合は[RFC 9525 §6](https://www.rfc-editor.org/rfc/rfc9525.html#section-6)が定めています。

認証局が発行した証明書でも、すべてのサイトが安全だと保証するわけではありません。例えばDV証明書（ドメイン認証型）はドメインの管理権限を確認するもので、組織の実在性やサイトの内容の安全性まで保証するものではありません。

### なぜルート証明書は自己署名でも信頼できるのか

ルートCA証明書は一般に自己署名ですが、自分の署名が正しいから信頼されるのではありません。OSやブラウザの信頼ストアへの収録や、組織の管理者による安全な配布など、証明書の外部に信頼の根拠があります。

詳しくは[ルート証明書の役割](/sg/root-certificate/)と[ルート証明書と中間証明書の関係](/sg/root-intermediate-certificate/)を参照してください。

### 暗号化されていても危険な理由：中間者攻撃（MITM）

例えば、社員が社内サービスに接続しようとしたとき、通信経路上の攻撃者が偽の証明書を提示したとします。

<figure style="margin:16px 0 20px;" aria-label="証明書の警告を無視した場合の中間者攻撃の概念図">
  <div style="max-width:440px;margin:0 auto;border:1px solid #c5cdd4;border-radius:8px;padding:12px;box-sizing:border-box;text-align:center;overflow-wrap:anywhere;background:#f7f9fb;color:#243646;">
    <div style="border:1px solid #9aaab8;border-radius:5px;background:#fff;padding:8px;"><strong>利用者</strong><br>偽の証明書の警告を無視</div>
    <div style="padding:6px;">↕ 暗号化された通信（TLS）</div>
    <div style="border:1px solid #bb7666;border-radius:5px;background:#f9ddd6;color:#652b24;padding:8px;"><strong>攻撃者</strong><br>通信を終端し、内容を読み取る・改ざんする可能性</div>
    <div style="padding:6px;">↕ 別の暗号化された通信（TLS）</div>
    <div style="border:1px solid #8abcae;border-radius:5px;background:#d7f0e5;color:#16463b;padding:8px;"><strong>正規サーバ</strong><br>正規の証明書を提示</div>
  </div>
  <figcaption style="margin-top:8px;">利用者と正規サーバの間に攻撃者が入り、別々のTLS接続が確立された場合の例です。自己署名証明書を使うだけで自動的に攻撃が成立するわけではありません。</figcaption>
</figure>

両方の区間で暗号化が行われていても、攻撃者が通信の相手になっているため、利用者の情報が守られるとは限りません。

TLSは通信相手の認証と通信データの保護を組み合わせる仕組みです（[RFC 8446 §1](https://www.rfc-editor.org/rfc/rfc8446.html#section-1)）。証明書の警告を無視したり、証明書検証を無効にしたりすると、相手の確認を省いてしまう危険があります。

---

## どんな場面で使う？

### 利用環境に応じた選択

- **一般公開のWebサービス**：通常のブラウザが信頼する公開CAからサーバ証明書を取得する。利用者に警告の無視や独自証明書の登録を求めない。
- **開発・検証環境**：限定された環境で自己署名証明書を利用する場合がある。ただし、対象の証明書を管理者が別の信頼できる経路で確認し、必要な範囲で信頼設定を行う。
- **社内の本番システム**：管理された社内CAを使う方法がある。端末へ社内のルートCA証明書を安全に配布し、そのCAが発行したサーバ証明書を検証する。この場合、サーバ証明書自体が自己署名とは限らない。

自己署名サーバ証明書を個別に信頼する方法と、社内CAを起点に複数のサーバ証明書を検証する方法は異なります。いずれも秘密鍵の保護、期限管理、更新・信頼解除の手順が必要です。

### 職場でブラウザの警告が表示されたら

例えば、普段利用している社内の勤怠管理システムで突然証明書の警告が表示された場合を考えます。

1. 警告画面から先へ進まず、IDやパスワードを入力しない。
2. 正しいURLを利用しているか確認し、表示されたエラーを管理部門へ伝える。
3. 管理部門が証明書の発行元、対象ホスト名、有効期限、信頼設定などを確認する。
4. 原因に応じて正規の証明書への交換や承認済みの信頼設定を行い、検証が正常になったことを確認する。

Firefoxでは、自己署名証明書に起因するエラーとして `ERROR_SELF_SIGNED_CERT` が紹介されています。発行元不明や期限切れ、ホスト名の不一致など、自己署名以外にも警告の原因があります。

IPAの[サイバーリスク事例集](https://www.ipa.go.jp/security/reports/sme/rcu1hd0000009k82-att/sme-jirei.pdf#page=21)でも、電子証明書の不備による警告や、正規Webサーバの確認が難しくなるリスクが紹介されています。

SG試験の事例問題でも、警告の回避ではなく、原因の確認と適切な証明書管理を優先することが判断のポイントです。

---

## よくある誤解・混同

### ❌ 自己署名証明書では暗号化できない

→ TLSの暗号化は可能です。問題は相手の正当性を検証できる信頼の根拠があるかどうかです。

### ❌ 自己署名証明書はすべて危険である

→ 信頼済みのルートCA証明書は一般に自己署名です。未確認の自己署名サーバ証明書とは役割も信頼の根拠も異なります。

### ❌ CA署名証明書であれば、どのサイトでも安全である

→ 信頼済みのCAにつながること、接続先の名前や期限などが適切であることの確認が必要です。正しく検証できたとしても、サイトの提供する情報やサービスの安全性まで保証されるわけではありません。

### ❌ 社内サイトなので、証明書の警告は無視してよい

→ 社内であっても、なりすましや証明書設定の不備が起こり得ます。管理者が確認し、適切な信頼設定や証明書の更新を行います。

---

## 確認問題（SG試験対策）

ある企業の社員が、社内の業務用WebサーバにHTTPSで接続したところ、ブラウザに証明書を信頼できないという警告が表示された。管理者は、サーバが未登録の自己署名証明書を使用していることを確認した。適切な対応はどれか。

- ア. TLSで暗号化できるため、社員には警告を無視して利用するよう周知する。
- イ. 管理者がサーバの証明書と信頼設定を確認し、承認済みの信頼基盤に基づく証明書検証ができるようにする。
- ウ. 有効期限を延長すれば信頼できる証明書になるため、期限だけを修正する。
- エ. 自己署名証明書は信頼できないため、端末から信頼済みのルートCA証明書もすべて削除する。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

### 解説

- ア：不適切。暗号化されていても、相手の認証を確認できなければなりすましのリスクが残ります。
- イ：適切。信頼の根拠を確立し、証明書の検証が正常に機能する運用に改善します。
- ウ：不適切。有効期限だけを変更しても発行元や信頼の問題は解消しません。
- エ：不適切。事前に信頼されたルートCA証明書は信頼の起点として必要です。

👉 判断ポイント：暗号化の可否だけでなく、正しい通信相手を確認できるかを考える。

</details>

---

## まとめ（試験直前用）

- 自己署名証明書は、自身の公開鍵に対応する秘密鍵で署名した証明書。
- 暗号化とサーバ認証は別の機能。未信頼の証明書では相手の正当性を確認できない。
- ルートCA証明書は一般に自己署名だが、安全な事前配布などによって信頼の起点になる。
- 一般公開サイトでは公開CAの証明書を使い、社内では管理された信頼基盤を利用する。
- 警告は無視せず、証明書の検証が正常になるように原因を解消する。

---

## 公式情報・参考リンク

- [RFC 5280 — Internet X.509 Public Key Infrastructure Certificate and CRL Profile](https://www.rfc-editor.org/rfc/rfc5280.html)
  - §3.2、§6.1.1に自己署名証明書と信頼の起点、証明書チェーン検証の根拠が示されています。
- [RFC 9525 — Service Identity in TLS](https://www.rfc-editor.org/rfc/rfc9525.html)
  - §6でTLSの通信相手の識別情報を検証する手順を定めています。旧RFC 6125を置き換えた仕様です。
- [RFC 8446 — The Transport Layer Security (TLS) Protocol Version 1.3](https://www.rfc-editor.org/rfc/rfc8446.html)
  - §1でTLSの認証と通信データ保護の基本を説明しています。
- [Let's Encrypt — FAQ](https://letsencrypt.org/docs/faq/)
  - DV証明書とドメインの管理権限確認について、認証局自身が説明しています。
- [IPA — 実例で知る 中小企業のサイバーリスク事例集](https://www.ipa.go.jp/security/reports/sme/rcu1hd0000009k82-att/sme-jirei.pdf#page=21)
  - 電子証明書の不備によるブラウザ警告や、管理上のリスクを国内の事例から学べます。
- [Mozilla — Troubleshoot security error codes on secure websites](https://support.mozilla.org/en-US/kb/error-codes-secure-websites)
  - Firefoxの自己署名証明書などに関する警告の意味と確認方法を説明しています。

{% include sg_article_footer.html %}
