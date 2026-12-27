---
layout: page
title: メッセージダイジェストとは？ハッシュ値と改ざん検知【SG試験】
description: メッセージダイジェストは、ハッシュ関数で作る固定長の要約値です。SHA-256で1文字を変えたときの計算例から改ざん検知の仕組みを確認し、SHA-1の衝突リスク、HMAC・電子署名との違いを整理します。ハッシュ値だけで送信元を証明できるか、SG試験の判断基準も押さえます。
permalink: /sg/message-digest/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/message-digest.png
  width: 1200
  height: 630
  alt: "元データをSHA-256で処理すると固定長のメッセージダイジェストが得られ、元のデータには復元できないことを示す図"
tags: [sg, sg-security-overview, cryptography, hash_function, authentication]
last_modified_at: 2026-12-27
---

## まず結論

メッセージダイジェスト（message digest）とは、**ハッシュ関数によって作られる固定長の要約値（ハッシュ値）**です。

SG試験では、データを秘密にする暗号化ではなく、**改ざん検知や電子署名で使われる値**として押さえましょう。ただし、ダイジェスト単体では送信元を証明できません。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/message-digest.png"
       alt="元データをSHA-256ハッシュ関数に入力し、256ビットのメッセージダイジェストを得る流れ。元データへの復元はできない。"
       width="1200" height="630" loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明

メッセージダイジェストは、データの「指紋」のようなものです。文章やファイル全体を毎回比較する代わりに、短い要約値を比較します。

同じデータを同じハッシュ関数で処理すると、同じ値になります。入力が少し変わると、通常は出力が大きく変わります。

### SHA-256で1文字だけ変えてみる

次は、改行を含まないASCII文字列をSHA-256で計算した実例です。

- 元のデータ `abc`：`ba7816bf` …（先頭8桁）
- 変更後のデータ `abd`：`a52d159f` …（先頭8桁）

わずか1文字の変更でも結果が変わりました。実際の出力はどちらも256ビット（16進数で64桁）です。ここでは読みやすく先頭だけを表示していますが、実際の照合では**省略せず全体を比較**します。

## 定義・仕組み

メッセージダイジェストは、ハッシュ関数の処理結果です。関数そのものと出力値を区別しましょう。

<table class="study-comparison study-comparison--stack" id="sg-digest-roles" role="table" aria-label="用語と位置づけ">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="sg-digest-roles-c0">用語</th><th scope="col" role="columnheader" id="sg-digest-roles-c1">位置づけ</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="sg-digest-roles-r0" headers="sg-digest-roles-c0">メッセージ</th><td role="cell" headers="sg-digest-roles-r0 sg-digest-roles-c1"><span class="study-comparison__label" aria-hidden="true">位置づけ</span>入力データ（文書・ファイルなど）</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="sg-digest-roles-r1" headers="sg-digest-roles-c0">ハッシュ関数</th><td role="cell" headers="sg-digest-roles-r1 sg-digest-roles-c1"><span class="study-comparison__label" aria-hidden="true">位置づけ</span>入力データから要約値を計算する仕組み</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="sg-digest-roles-r2" headers="sg-digest-roles-c0">メッセージダイジェスト</th><td role="cell" headers="sg-digest-roles-r2 sg-digest-roles-c1"><span class="study-comparison__label" aria-hidden="true">位置づけ</span>処理結果の値。ハッシュ値・要約値とも呼ばれる</td></tr>
  </tbody>
</table>

暗号学的ハッシュ関数の主な特徴は次のとおりです。

- **固定長**：出力長は関数の種類で決まる。
- **再現性**：同じ入力を同じ関数で処理すると同じ値になる。
- **一方向性**：出力から対応する入力を見つけることは計算上困難。
- **衝突耐性**：異なる入力で同じ出力となる組合せを見つけることが難しい。

「フィンガープリント」はデータの識別に使う値を指すことがあり、ハッシュ値を用いる場合もあります。

### SHA-1とSHA-256の違い

<table class="study-comparison study-comparison--stack" id="sg-digest-algorithms" role="table" aria-label="ハッシュ関数と出力長・安全性">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="sg-digest-algorithms-c0">ハッシュ関数</th><th scope="col" role="columnheader" id="sg-digest-algorithms-c1">出力長・安全性</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="sg-digest-algorithms-r0" headers="sg-digest-algorithms-c0">SHA-256</th><td role="cell" headers="sg-digest-algorithms-r0 sg-digest-algorithms-c1"><span class="study-comparison__label" aria-hidden="true">出力長・安全性</span>256ビット（32バイト）。SHA-2の一種で、安全な方式を選ぶ際の代表例。</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="sg-digest-algorithms-r1" headers="sg-digest-algorithms-c0">SHA-1</th><td role="cell" headers="sg-digest-algorithms-r1 sg-digest-algorithms-c1"><span class="study-comparison__label" aria-hidden="true">出力長・安全性</span>160ビット（20バイト）。衝突耐性の問題があり、新規の暗号学的保護には使用を避ける。</td></tr>
  </tbody>
</table>

SHA-1は試験で出力長や仕組みを問われることがありますが、実務での推奨とは区別しましょう。詳しい弱点は[ハッシュ関数の衝突](/sg/hash-collision/)で確認できます。

## どんな場面で使う？

### ファイルの改ざん・破損を検知する流れ

たとえば、配布元のソフトウェアをダウンロードした担当者が、ファイルが途中で変わっていないかを確認する場合です。

1. 信頼できる配布元から正しいSHA-256の値を入手する。
2. ダウンロードしたファイルからSHA-256を計算する。
3. 2つの値を比較する。

<table class="study-comparison study-comparison--stack" id="sg-digest-verification" role="table" aria-label="比較結果と判断・対応">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="sg-digest-verification-c0">比較結果</th><th scope="col" role="columnheader" id="sg-digest-verification-c1">判断・対応</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="sg-digest-verification-r0" headers="sg-digest-verification-c0">一致</th><td role="cell" headers="sg-digest-verification-r0 sg-digest-verification-c1"><span class="study-comparison__label" aria-hidden="true">判断・対応</span>信頼できる参照値と一致し、内容が同じと判断する有力な根拠になる。</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="sg-digest-verification-r1" headers="sg-digest-verification-c0">不一致</th><td role="cell" headers="sg-digest-verification-r1 sg-digest-verification-c1"><span class="study-comparison__label" aria-hidden="true">判断・対応</span>破損・変更・ファイル違いなどを疑い、利用を中止して確認する。</td></tr>
  </tbody>
</table>

ファイルも参照用のハッシュ値も第三者に差し替えられると、単純な比較だけでは不正を発見できません。**参照値を信頼できる経路で取得すること**が重要です。

### ほかの利用場面

- 電子署名：多くの署名方式では内部でデータのハッシュ値を利用し、署名を生成・検証する。
- パスワード保存：平文の保存を避けるため、ソルトと専用のパスワード用鍵導出関数（KDF）などを使う。SHA-256単体での保存は適切ではない。

## よくある誤解・混同

### 誤解1：メッセージダイジェストは暗号文である

暗号化は内容を秘密にするための仕組みで、対応する鍵で復号することを前提にします。メッセージダイジェストは復号して元に戻すための値ではありません。

### 誤解2：ハッシュ値だけで本人確認や否認防止ができる

メッセージダイジェスト、HMAC、電子署名は、いずれもデータの完全性に関係しますが、使用する鍵と確認できる範囲が異なります。

<table class="study-comparison study-comparison--stack" id="sg-digest-comparison" role="table" aria-label="方式と鍵と確認できること">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="sg-digest-comparison-c0">方式</th><th scope="col" role="columnheader" id="sg-digest-comparison-c1">鍵と確認できること</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader" id="sg-digest-comparison-r0" headers="sg-digest-comparison-c0">メッセージダイジェスト</th><td role="cell" headers="sg-digest-comparison-r0 sg-digest-comparison-c1"><span class="study-comparison__label" aria-hidden="true">鍵と確認できること</span>鍵なしのハッシュ値。信頼できる参照値との比較で内容の変更を検知。送信元は証明できない。</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="sg-digest-comparison-r1" headers="sg-digest-comparison-c0">HMAC</th><td role="cell" headers="sg-digest-comparison-r1 sg-digest-comparison-c1"><span class="study-comparison__label" aria-hidden="true">鍵と確認できること</span>共有鍵を使用。データの完全性と、鍵を持つ相手からの認証。共有鍵を持つ誰が生成したかは区別できない。</td></tr>
    <tr role="row"><th scope="row" role="rowheader" id="sg-digest-comparison-r2" headers="sg-digest-comparison-c0">電子署名</th><td role="cell" headers="sg-digest-comparison-r2 sg-digest-comparison-c1"><span class="study-comparison__label" aria-hidden="true">鍵と確認できること</span>秘密鍵で署名し、信頼できる対応公開鍵で検証。署名者の確認と完全性の検証、否認防止に役立つ。</td></tr>
  </tbody>
</table>

送信元の認証まで必要なら[HMAC](/sg/hmac/)や[電子署名](/sg/digital-signature/)の役割を確認しましょう。

### 誤解3：異なるデータからは必ず異なるハッシュ値が得られる

出力は固定長なので、異なるデータでも同じハッシュ値になる可能性があります。これを**衝突**と呼びます。

安全なハッシュ関数では衝突を見つけることが計算上困難ですが、SHA-1では実際に衝突が発見されています。一致は内容確認の有力な根拠であって、数学的に完全な同一性の証明ではありません。

## 試験での切り分けポイント

- 「固定長の要約値」→ メッセージダイジェスト。
- 「共有鍵を使って認証」→ MAC、HMAC。
- 「秘密鍵で署名し、公開鍵で検証」→ 電子署名。
- 「読めないようにして、復号する」→ 暗号化。

## 確認問題（SG試験対策）

担当者が公開ファイルのメッセージダイジェストを照合するとき、最も適切な説明はどれか。

- ア. 信頼できる参照値と比較し、ファイルの変更の有無を確認する。
- イ. ダイジェストが一致すれば、それだけで配布元の本人性を証明できる。
- ウ. ダイジェストを復号して、元のファイルを取り出す。
- エ. 入力の長さが異なると、同じSHA-256でも出力長は変わる。

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ア**

- ア：信頼できる参照値との照合で、完全性を確認するために使う。
- イ：鍵を使わないダイジェスト単体では送信元を証明できない。
- ウ：暗号文の復号とは異なり、元データを復元する処理ではない。
- エ：SHA-256の出力長は入力長に関係なく256ビットで固定される。

</details>

## まとめ（試験直前用）

- メッセージダイジェストは、ハッシュ関数の出力として得られる固定長の値。
- 信頼できる値との比較で変更を検知する。ダイジェスト自体は暗号文でも本人確認の証明でもない。
- SHA-1の衝突耐性には問題があり、実務ではSHA-256など適切な方式を選ぶ。

## 公式情報・参考リンク

- [NIST（米国国立標準技術研究所）— Hash Functions](https://csrc.nist.gov/projects/hash-functions)：ハッシュの出力長、安全性の性質、SHA-1からの移行を確認できます。
- [CRYPTREC — SHA-1の安全性低下について](https://www.cryptrec.go.jp/topics/cryptrec-er-0001-2016.html)：SHA-1で衝突が発見された際の公式な注意喚起です。

{% include sg_article_footer.html %}
