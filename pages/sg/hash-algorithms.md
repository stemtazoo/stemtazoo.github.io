---
layout: page
title: ハッシュ関数の種類とは？SHAとMD5の違いを整理【SG試験】
description: "MD5・SHA-1・SHA-2（SHA-256など）・SHA-3を出力ビット長、衝突耐性、CRYPTRECの推奨状況から比較します。SHA-1が非推奨となった実例や、出力長だけでは安全性を判断できない理由、電子署名・ファイル検証・パスワード保存での使い分けを整理します。"
permalink: /sg/hash-algorithms/
prev: /sg/hash-function/
next: /sg/hash-collision-resistance/
tags: [sg, sg-security-overview, crypto_auth, risk_assessment]
last_modified_at: 2026-12-24
---

## まず結論

暗号学的ハッシュ関数には、MD5、SHA-1、SHA-2、SHA-3などの種類があり、**方式ごとに出力ビット長や衝突耐性が異なります。**

安全性が必要な新規システムでは、MD5やSHA-1を避け、SHA-256（SHA-2の一種）やSHA3-256などを用途に応じて選択します。MD5とSHA-1は衝突耐性が低下しているためです。

SG試験では、名前や出力長だけでなく、次の三つを判断しましょう。

- **どの方式か**：SHA-1とSHA-2、SHA-3は区別する。
- **なぜ非推奨か**：異なるデータから同じハッシュ値を作る攻撃に対する耐性が低下している。
- **何に使うか**：電子署名、ファイルの検証、パスワード保存では求められる対策が異なる。

## 直感的な説明

ハッシュ値は、データの「指紋」のようなものです。

例えば、社内で配布する文書に対してハッシュ値を計算し、受け取った文書のハッシュ値と比較する場面を考えます。文書の内容が異なれば通常は異なるハッシュ値になりますが、攻撃者が意図的に同じ指紋を持つ別の文書を作れると、ハッシュ値だけでは見分けられません。

このように、異なるデータが同じハッシュ値になることを**衝突（コリジョン）**と呼び、それを見つけることが困難な性質を衝突耐性と呼びます。

重要なのは、古い方式だから危険なのではなく、研究によって衝突を見つける攻撃が現実的になったかどうかです。

## 定義・仕組み

### ハッシュ関数の種類と分類

SHAは Secure Hash Algorithm の略です。SHA-1は一つの方式で、SHA-2、SHA-3はそれぞれ複数の方式を含む系列です。MD5はSHA系列とは別のハッシュ関数です。

<figure style="margin: 16px 0 20px;">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 214" role="img" aria-labelledby="sg-hash-family-title sg-hash-family-desc" style="display:block;width:100%;max-width:520px;height:auto;margin:0 auto;">
    <title id="sg-hash-family-title">ハッシュ関数の代表的な分類</title>
    <desc id="sg-hash-family-desc">MD5はSHAとは別系統。SHAにはSHA-1、SHA-2、SHA-3があり、MD5とSHA-1は衝突耐性に問題がある。SHA-2とSHA-3には現在の推奨方式が含まれる。</desc>
    <g fill="none" stroke="#64748b" stroke-width="1.6">
      <path d="M160 40 V52 H42 V65 M160 52 H202 V65"/>
      <path d="M202 101 V113 H113 V128 M202 113 H195 V128 M202 113 H278 V128"/>
    </g>
    <g stroke-width="1.4">
      <rect x="82" y="5" width="156" height="35" rx="6" fill="#e2e8f0" stroke="#64748b"/>
      <rect x="5" y="65" width="74" height="36" rx="6" fill="#fee2e2" stroke="#b91c1c"/>
      <rect x="153" y="65" width="98" height="36" rx="6" fill="#e2e8f0" stroke="#64748b"/>
      <rect x="77" y="128" width="72" height="36" rx="6" fill="#fee2e2" stroke="#b91c1c"/>
      <rect x="158" y="128" width="74" height="36" rx="6" fill="#dcfce7" stroke="#15803d"/>
      <rect x="241" y="128" width="74" height="36" rx="6" fill="#dcfce7" stroke="#15803d"/>
    </g>
    <g text-anchor="middle" font-size="13" font-weight="bold">
      <text x="160" y="27" fill="#1e293b">ハッシュ関数</text>
      <text x="42" y="87" fill="#991b1b">MD5</text>
      <text x="202" y="87" fill="#1e293b">SHA系列</text>
      <text x="113" y="150" fill="#991b1b">SHA-1</text>
      <text x="195" y="150" fill="#166534">SHA-2</text>
      <text x="278" y="150" fill="#166534">SHA-3</text>
    </g>
    <g font-size="12" text-anchor="middle">
      <text x="195" y="179" fill="currentColor">SHA-256</text>
      <text x="278" y="179" fill="currentColor">SHA3-256</text>
      <text x="195" y="194" fill="currentColor">など</text>
      <text x="278" y="194" fill="currentColor">など</text>
    </g>
  </svg>
  <figcaption>MD5・SHA-1（赤）は衝突耐性に問題があり、SHA-2・SHA-3（緑）には現在の推奨方式が含まれます。</figcaption>
</figure>

<table class="study-comparison study-comparison--stack" id="sg-hash-algorithms" role="table" aria-label="代表的な暗号学的ハッシュ関数の比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="sg-hash-algorithms-c1">方式</th><th scope="col" role="columnheader" id="sg-hash-algorithms-c2">分類</th><th scope="col" role="columnheader" id="sg-hash-algorithms-c3">出力長</th><th scope="col" role="columnheader" id="sg-hash-algorithms-c4">安全性・選択の目安</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-hash-algorithms-r1" headers="sg-hash-algorithms-c1">MD5</th>
      <td role="cell" headers="sg-hash-algorithms-r1 sg-hash-algorithms-c2"><span class="study-comparison__label" aria-hidden="true">分類</span>MD5</td>
      <td role="cell" headers="sg-hash-algorithms-r1 sg-hash-algorithms-c3"><span class="study-comparison__label" aria-hidden="true">出力長</span>128 bit</td>
      <td role="cell" headers="sg-hash-algorithms-r1 sg-hash-algorithms-c4"><span class="study-comparison__label" aria-hidden="true">安全性・選択の目安</span>衝突耐性が低下。電子署名などには用いない。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-hash-algorithms-r2" headers="sg-hash-algorithms-c1">SHA-1</th>
      <td role="cell" headers="sg-hash-algorithms-r2 sg-hash-algorithms-c2"><span class="study-comparison__label" aria-hidden="true">分類</span>SHA-1</td>
      <td role="cell" headers="sg-hash-algorithms-r2 sg-hash-algorithms-c3"><span class="study-comparison__label" aria-hidden="true">出力長</span>160 bit</td>
      <td role="cell" headers="sg-hash-algorithms-r2 sg-hash-algorithms-c4"><span class="study-comparison__label" aria-hidden="true">安全性・選択の目安</span>衝突が実証されている。新規利用を避け、移行を検討する。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-hash-algorithms-r3" headers="sg-hash-algorithms-c1">SHA-256</th>
      <td role="cell" headers="sg-hash-algorithms-r3 sg-hash-algorithms-c2"><span class="study-comparison__label" aria-hidden="true">分類</span>SHA-2</td>
      <td role="cell" headers="sg-hash-algorithms-r3 sg-hash-algorithms-c3"><span class="study-comparison__label" aria-hidden="true">出力長</span>256 bit</td>
      <td role="cell" headers="sg-hash-algorithms-r3 sg-hash-algorithms-c4"><span class="study-comparison__label" aria-hidden="true">安全性・選択の目安</span>電子政府推奨暗号リストに掲載。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-hash-algorithms-r4" headers="sg-hash-algorithms-c1">SHA-384</th>
      <td role="cell" headers="sg-hash-algorithms-r4 sg-hash-algorithms-c2"><span class="study-comparison__label" aria-hidden="true">分類</span>SHA-2</td>
      <td role="cell" headers="sg-hash-algorithms-r4 sg-hash-algorithms-c3"><span class="study-comparison__label" aria-hidden="true">出力長</span>384 bit</td>
      <td role="cell" headers="sg-hash-algorithms-r4 sg-hash-algorithms-c4"><span class="study-comparison__label" aria-hidden="true">安全性・選択の目安</span>電子政府推奨暗号リストに掲載。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-hash-algorithms-r5" headers="sg-hash-algorithms-c1">SHA-512</th>
      <td role="cell" headers="sg-hash-algorithms-r5 sg-hash-algorithms-c2"><span class="study-comparison__label" aria-hidden="true">分類</span>SHA-2</td>
      <td role="cell" headers="sg-hash-algorithms-r5 sg-hash-algorithms-c3"><span class="study-comparison__label" aria-hidden="true">出力長</span>512 bit</td>
      <td role="cell" headers="sg-hash-algorithms-r5 sg-hash-algorithms-c4"><span class="study-comparison__label" aria-hidden="true">安全性・選択の目安</span>電子政府推奨暗号リストに掲載。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-hash-algorithms-r6" headers="sg-hash-algorithms-c1">SHA3-256</th>
      <td role="cell" headers="sg-hash-algorithms-r6 sg-hash-algorithms-c2"><span class="study-comparison__label" aria-hidden="true">分類</span>SHA-3</td>
      <td role="cell" headers="sg-hash-algorithms-r6 sg-hash-algorithms-c3"><span class="study-comparison__label" aria-hidden="true">出力長</span>256 bit</td>
      <td role="cell" headers="sg-hash-algorithms-r6 sg-hash-algorithms-c4"><span class="study-comparison__label" aria-hidden="true">安全性・選択の目安</span>電子政府推奨暗号リストに掲載。SHA-256とは別の方式。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-hash-algorithms-r7" headers="sg-hash-algorithms-c1">SHA3-512</th>
      <td role="cell" headers="sg-hash-algorithms-r7 sg-hash-algorithms-c2"><span class="study-comparison__label" aria-hidden="true">分類</span>SHA-3</td>
      <td role="cell" headers="sg-hash-algorithms-r7 sg-hash-algorithms-c3"><span class="study-comparison__label" aria-hidden="true">出力長</span>512 bit</td>
      <td role="cell" headers="sg-hash-algorithms-r7 sg-hash-algorithms-c4"><span class="study-comparison__label" aria-hidden="true">安全性・選択の目安</span>電子政府推奨暗号リストに掲載。</td>
    </tr>
  </tbody>
</table>

代表例の出力長と分類はNISTの[FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)、[FIPS 202](https://csrc.nist.gov/pubs/fips/202/final)、MD5の[RFC 6151](https://www.rfc-editor.org/info/rfc6151/)に基づきます。

日本では、デジタル庁・総務省・経済産業省が策定した[CRYPTREC暗号リスト](https://www.cryptrec.go.jp/list.html)（2026年3月30日更新）に、SHA-256、SHA-384、SHA-512、SHA3-256、SHA3-512などが電子政府推奨暗号リストの方式として掲載されています。SHA-1は運用監視暗号リストに分類され、互換性維持以外の利用は推奨されていません。

このリストは電子政府の調達・運用のための基準です。あらゆる用途で同じ方式が適切という意味ではありません。

### なぜMD5・SHA-1の利用を避けるのか

MD5は、衝突を見つける攻撃が研究され、電子署名など衝突耐性が必要な用途には適さなくなりました。IETFのRFC 6151（2011年）は、その安全性評価を明確にしています。

SHA-1についても、2017年にCWI AmsterdamとGoogle Researchの共同研究チームが実際に異なる入力で同じSHA-1ハッシュ値を得ることに成功しました。CRYPTRECはこの結果を受け、SHA-256などへの移行を推奨しています。

出典：[CRYPTREC「SHA-1の安全性低下について」（2017年3月1日）](https://www.cryptrec.go.jp/topics/cryptrec-er-0001-2016.html)。

衝突が見つかったからといって、任意のハッシュ値から元のデータを簡単に復元できるわけではありません。衝突耐性と一方向性は別の性質です。詳しくは[ハッシュ関数の衝突耐性](/sg/hash-collision-resistance/)を参照してください。

### 出力長と安全性は同じではない

SHA-256の「256」は、ハッシュ値が256ビットであることを表します。

一般的な衝突探索では、理想的な256ビットのハッシュ関数でも約2の128乗回の試行が衝突探索の目安になります。NISTはSHA-256およびSHA3-256の衝突耐性の強度を128ビット相当、SHA-512の強度を256ビット相当と評価しています。

| 方式 | 出力長 | 衝突耐性の強度 |
|---|---:|---:|
| SHA-256 | 256 bit | 128 bit |
| SHA3-256 | 256 bit | 128 bit |
| SHA-512 | 512 bit | 256 bit |

出典：[NIST Hash Functions — Security Strengths of Approved Hash Functions](https://csrc.nist.gov/projects/hash-functions)。

出力長は重要な比較軸ですが、方式自体の弱点や用途も考慮して判断します。SHA-3はSHA-2とは異なる内部構造を採用した方式であり、SHA-2のすべてが危険になったから置き換えるという関係ではありません。

## どんな場面で使う？

### ファイルの改ざん検知

ソフトウェアの配布元が信頼できる経路で公開したSHA-256のハッシュ値と、受け取ったファイルから計算した値を比較します。

ハッシュ値が一致しなければデータが異なります。一致しても、攻撃者がファイルと比較元のハッシュ値を両方置き換えられる場合には安全性を保証できません。配布元の確認が必要なら電子署名なども検討します。

### 電子署名

電子署名では、署名方式が利用するハッシュ関数に十分な衝突耐性が必要な場合があります。例えば、同じハッシュ値を持つ異なる文書が作れると、ハッシュ値に基づく署名の信頼性を損なうおそれがあります。

新たに導入する署名システムは、利用する署名方式や関連する標準・運用基準も含めて選びます。

### パスワード保存

SHA-256は安全性が評価されているハッシュ関数ですが、パスワードを単純にSHA-256でハッシュ化するだけでは十分ではありません。高速に計算できるため、漏えいしたハッシュ値に対して候補パスワードを大量に試されるおそれがあります。

実務では、ユーザーごとのソルトと計算コストを設定できる適切なパスワードハッシュ方式を利用します。[NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html)のパスワード保存要件も、この考え方を示しています。

### 職場での判断例

取引先から、SHA-1を使用している古い電子署名システムの継続利用について相談を受けたとします。

SGの立場では、単に「古いから交換する」のではなく、現在の利用目的と互換性への影響を確認します。その上で、安全性が必要な新規署名には推奨方式を用い、既存システムについても移行計画や運用上のリスクを検討します。

## よくある誤解・混同

- **SHAと名前が付く方式はすべて安全。** → SHA-1は衝突耐性が低下しています。SHA-2やSHA-3とは区別します。
- **SHA3-256のほうがSHA-256より出力長が長い。** → どちらも256ビットです。内部構造が異なります。
- **ハッシュ値が長ければ必ず安全。** → 出力長に加え、アルゴリズムの安全性と利用目的を確認します。
- **MD5を使う用途はすべて同じ危険性を持つ。** → 単なる伝送エラー検知と攻撃者を想定した改ざん検知は目的が異なります。衝突耐性が必要な用途にはMD5を使いません。
- **SHA-256を一度計算しただけでパスワードを安全に保存できる。** → パスワード専用の適切なハッシュ方式、ソルト、計算コストが必要です。

## 確認問題（SG試験対策）

ある会社では、電子署名用のハッシュ関数をSHA-1から変更しようとしている。ハッシュ関数の選択に関する説明として、最も適切なものはどれか。

- ア. SHA-1は一方向性があるため、衝突耐性の低下は電子署名には関係しない。
- イ. SHA-256とSHA3-256は同じ長さの値を出力するため、同じアルゴリズムである。
- ウ. SHA-1の衝突耐性の低下を考慮し、署名方式の要件に合うSHA-256などの推奨方式への移行を検討する。
- エ. 出力ビット長が長い方式に変更すれば、アルゴリズムの安全性や利用目的を確認する必要はない。

<details markdown="1">
<summary>▶ 正解と解説を見る（タップして開く）</summary>

**正解：ウ**

- ア：不適切。一方向性と衝突耐性は別の性質であり、衝突耐性は電子署名の信頼性にも関わる。
- イ：不適切。SHA-2とSHA-3は異なる方式である。
- ウ：適切。衝突耐性の低下と署名方式の要件を考慮した移行判断である。
- エ：不適切。出力長だけで安全性を評価することはできない。

👉 判断ポイント：安全性が低下した理由と、使う目的を組み合わせて選択する。

</details>

## まとめ（試験直前用）

- MD5・SHA-1は衝突耐性に問題があり、安全性を必要とする新規用途では避ける。
- SHA-256などはSHA-2、SHA3-256などはSHA-3に分類される。
- 出力ビット長と衝突耐性の強度は同じではない。
- 電子署名、ファイル検証、パスワード保存の目的に応じて適切な方式を選ぶ。

## 公式情報・参考リンク

- [CRYPTREC暗号リスト](https://www.cryptrec.go.jp/list.html)：電子政府で参照する推奨・運用監視方式を確認できる。
- [CRYPTREC「SHA-1の安全性低下について」](https://www.cryptrec.go.jp/topics/cryptrec-er-0001-2016.html)：2017年の衝突発見と移行推奨の根拠。
- [NIST FIPS 180-4（2015年版）](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)、[FIPS 202](https://csrc.nist.gov/pubs/fips/202/final)：SHA-2およびSHA-3の仕様。
- [IETF RFC 6151](https://www.rfc-editor.org/info/rfc6151/)：MD5とHMAC-MD5の安全性に関する評価。
- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html)：認証用パスワードの保存要件。

{% include sg_article_footer.html %}
