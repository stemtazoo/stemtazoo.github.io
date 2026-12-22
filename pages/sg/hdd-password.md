---
layout: page
title: HDDパスワードとは？BIOSパスワード・OSログインとの違い【SG試験】
description: "HDDパスワードは、内蔵ストレージ自体へのアクセスを制限する対策です。BIOSパスワード、OSログイン、フルディスク暗号化、TPM、回復キー管理との違いを整理し、SG試験でストレージ抜き取り攻撃の選択肢を切る判断軸を解説します。"
permalink: /sg/hdd-password/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/hdd-password.png
  width: 1200
  height: 630
  alt: "OSログインパスワードはPCのログインを制限し、HDDパスワードはストレージ自体へのアクセスを制限する違いを示す図。"
tags: [sg, sg-security-measures, access_control, asset_management, data_leakage]
date: 2026-06-13
last_modified_at: 2026-12-22
---

## まず結論

HDDパスワード（ハードディスクパスワード）とは、**PCの内蔵ストレージ自体へのアクセスにパスワードを要求する対策**です。

対応するHDDやSSDをロックし、正しいパスワードで解除されるまで読み書きを制限します。OSへのログインとは独立した仕組みなので、PCからストレージが取り外された場合の対策にもなります。

SG試験では、「どの層を守る対策か」で切り分けます。

<table class="study-comparison study-comparison--stack" role="table" aria-label="対策ごとの保護対象と抜き取りへの判断">
  <thead role="rowgroup">
    <tr role="row">
      <th id="hdd-protection-col-0" scope="col" role="columnheader">対策</th>
      <th id="hdd-protection-col-1" scope="col" role="columnheader">主に守るもの</th>
      <th id="hdd-protection-col-2" scope="col" role="columnheader">ストレージ抜き取りへの判断</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="hdd-protection-row-0" scope="row" role="rowheader" headers="hdd-protection-col-0">OSログインパスワード</th>
      <td role="cell" headers="hdd-protection-row-0 hdd-protection-col-1"><span class="study-comparison__label" aria-hidden="true">主に守るもの</span>OSへのログイン</td>
      <td role="cell" headers="hdd-protection-row-0 hdd-protection-col-2"><span class="study-comparison__label" aria-hidden="true">ストレージ抜き取りへの判断</span>OSを迂回される可能性がある</td>
    </tr>
    <tr role="row">
      <th id="hdd-protection-row-1" scope="row" role="rowheader" headers="hdd-protection-col-0">ファイル権限</th>
      <td role="cell" headers="hdd-protection-row-1 hdd-protection-col-1"><span class="study-comparison__label" aria-hidden="true">主に守るもの</span>OS上のファイルアクセス</td>
      <td role="cell" headers="hdd-protection-row-1 hdd-protection-col-2"><span class="study-comparison__label" aria-hidden="true">ストレージ抜き取りへの判断</span>OS上の制御なので主対策ではない</td>
    </tr>
    <tr role="row">
      <th id="hdd-protection-row-2" scope="row" role="rowheader" headers="hdd-protection-col-0">BIOSパスワード</th>
      <td role="cell" headers="hdd-protection-row-2 hdd-protection-col-1"><span class="study-comparison__label" aria-hidden="true">主に守るもの</span>PC本体の起動・設定変更</td>
      <td role="cell" headers="hdd-protection-row-2 hdd-protection-col-2"><span class="study-comparison__label" aria-hidden="true">ストレージ抜き取りへの判断</span>HDD単体の保護とは別</td>
    </tr>
    <tr role="row">
      <th id="hdd-protection-row-3" scope="row" role="rowheader" headers="hdd-protection-col-0">HDDパスワード</th>
      <td role="cell" headers="hdd-protection-row-3 hdd-protection-col-1"><span class="study-comparison__label" aria-hidden="true">主に守るもの</span>ストレージ自体へのアクセス</td>
      <td role="cell" headers="hdd-protection-row-3 hdd-protection-col-2"><span class="study-comparison__label" aria-hidden="true">ストレージ抜き取りへの判断</span>対応ドライブがロックされていれば読み書きを制限する</td>
    </tr>
    <tr role="row">
      <th id="hdd-protection-row-4" scope="row" role="rowheader" headers="hdd-protection-col-0">フルディスク暗号化</th>
      <td role="cell" headers="hdd-protection-row-4 hdd-protection-col-1"><span class="study-comparison__label" aria-hidden="true">主に守るもの</span>保存データの内容</td>
      <td role="cell" headers="hdd-protection-row-4 hdd-protection-col-2"><span class="study-comparison__label" aria-hidden="true">ストレージ抜き取りへの判断</span>読み取られても判読しにくくする</td>
    </tr>
  </tbody>
</table>

問題文に「HDDやSSDを抜き取り、別のPCへ接続する」とあれば、**OSではなくストレージ自体に効く対策か**を確認します。

<figure style="margin:16px 0 20px;">
  <picture>
    <source media="(max-width: 640px)"
            srcset="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/hdd-password-mobile.png"
            width="1122" height="1402">
    <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/hdd-password.png"
         width="1200" height="630"
         alt="OSログインはPC側のログインを守り、HDDパスワードはストレージ自体へのアクセスを制限する。抜き取ったストレージへの対策は異なる。"
         loading="lazy" decoding="async"
         style="display:block;width:100%;max-width:100%;height:auto;">
  </picture>
</figure>

## 直感的な説明

OSログインパスワードは、建物の正面玄関にある受付のようなものです。

正面から入る人には有効ですが、金庫だけを建物から持ち出された場合、受付だけでは守れません。

内蔵ストレージを抜き取る攻撃は、この「金庫だけを持ち出す」イメージです。

- OSログインパスワード：建物の入口を守る
- BIOSパスワード：建物を起動・設定変更させない
- HDDパスワード：金庫そのものを開けにくくする
- フルディスク暗号化：金庫の中身を読めなくする

HDDパスワードと暗号化は似ていますが、役割は同じではありません。

## 定義・仕組み

HDDパスワードは、対応するストレージのロック機能を利用します。多くの対応機種ではBIOS/UEFI（OSを起動する前に動作するファームウェア）の設定画面から、対象のドライブにパスワードを設定できます。

### HDDパスワードはいつ入力する？

OSが入ったドライブをHDDパスワードで保護している場合、起動時の流れは次のようになります（手動で解除する構成の例）。

<figure style="margin:16px 0 20px;max-width:100%;">
  <ol style="margin:0;padding-inline-start:2em;">
    <li style="padding:10px;border:1px solid #8b949e;border-radius:6px;">PCの電源を入れる → BIOS/UEFIが起動</li>
    <li style="padding:10px;border:2px solid #3273b5;border-radius:6px;margin-top:8px;"><strong>HDDパスワードを確認</strong><ul style="margin:4px 0 0;padding-inline-start:1.2em;"><li>正しい：ドライブのロックを解除し、次へ</li><li>不一致：ドライブはロックされたまま</li></ul></li>
    <li style="padding:10px;border:1px solid #8b949e;border-radius:6px;margin-top:8px;">OSが起動 → OSのログイン認証へ</li>
  </ol>
  <figcaption>起動用ドライブを手動で解除する場合の流れ。BIOSパスワードなどの有無や入力順序は機種・設定によって異なります。</figcaption>
</figure>

### BIOSパスワードとの違い

BIOS/UEFIの設定画面でHDDパスワードを設定するからといって、BIOSパスワードと同じ機能になるわけではありません。BIOSパスワードはPC本体の起動やファームウェア設定の変更を制限し、HDDパスワードは対象ドライブの読み書きを制限します。

SG試験では、細かい実装方式より、**どこでアクセスを止めるか**を押さえることが重要です。

<table class="study-comparison study-comparison--stack" role="table" aria-label="用語ごとの保護対象と覚え方">
  <thead role="rowgroup">
    <tr role="row">
      <th id="hdd-layer-col-0" scope="col" role="columnheader">用語</th>
      <th id="hdd-layer-col-1" scope="col" role="columnheader">効く場所</th>
      <th id="hdd-layer-col-2" scope="col" role="columnheader">覚え方</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="hdd-layer-row-0" scope="row" role="rowheader" headers="hdd-layer-col-0">OSログインパスワード</th>
      <td role="cell" headers="hdd-layer-row-0 hdd-layer-col-1"><span class="study-comparison__label" aria-hidden="true">効く場所</span>OSへのログイン時</td>
      <td role="cell" headers="hdd-layer-row-0 hdd-layer-col-2"><span class="study-comparison__label" aria-hidden="true">覚え方</span>OSを使う人を確認する</td>
    </tr>
    <tr role="row">
      <th id="hdd-layer-row-1" scope="row" role="rowheader" headers="hdd-layer-col-0">ファイル権限</th>
      <td role="cell" headers="hdd-layer-row-1 hdd-layer-col-1"><span class="study-comparison__label" aria-hidden="true">効く場所</span>OS上でファイルを開く時</td>
      <td role="cell" headers="hdd-layer-row-1 hdd-layer-col-2"><span class="study-comparison__label" aria-hidden="true">覚え方</span>OSが許可・拒否する</td>
    </tr>
    <tr role="row">
      <th id="hdd-layer-row-2" scope="row" role="rowheader" headers="hdd-layer-col-0">BIOSパスワード</th>
      <td role="cell" headers="hdd-layer-row-2 hdd-layer-col-1"><span class="study-comparison__label" aria-hidden="true">効く場所</span>PC起動時・設定変更時</td>
      <td role="cell" headers="hdd-layer-row-2 hdd-layer-col-2"><span class="study-comparison__label" aria-hidden="true">覚え方</span>PC本体を守る</td>
    </tr>
    <tr role="row">
      <th id="hdd-layer-row-3" scope="row" role="rowheader" headers="hdd-layer-col-0">HDDパスワード</th>
      <td role="cell" headers="hdd-layer-row-3 hdd-layer-col-1"><span class="study-comparison__label" aria-hidden="true">効く場所</span>ストレージへアクセスする時</td>
      <td role="cell" headers="hdd-layer-row-3 hdd-layer-col-2"><span class="study-comparison__label" aria-hidden="true">覚え方</span>ストレージ自体を守る</td>
    </tr>
    <tr role="row">
      <th id="hdd-layer-row-4" scope="row" role="rowheader" headers="hdd-layer-col-0">フルディスク暗号化</th>
      <td role="cell" headers="hdd-layer-row-4 hdd-layer-col-1"><span class="study-comparison__label" aria-hidden="true">効く場所</span>保存データを読み取る時</td>
      <td role="cell" headers="hdd-layer-row-4 hdd-layer-col-2"><span class="study-comparison__label" aria-hidden="true">覚え方</span>データ内容を守る</td>
    </tr>
    <tr role="row">
      <th id="hdd-layer-row-5" scope="row" role="rowheader" headers="hdd-layer-col-0">セキュアブート</th>
      <td role="cell" headers="hdd-layer-row-5 hdd-layer-col-1"><span class="study-comparison__label" aria-hidden="true">効く場所</span>起動プログラムを読み込む時</td>
      <td role="cell" headers="hdd-layer-row-5 hdd-layer-col-2"><span class="study-comparison__label" aria-hidden="true">覚え方</span>不正な起動プログラムを防ぐ</td>
    </tr>
  </tbody>
</table>

### HDDパスワードを設定・管理するときの注意点

HDDパスワードに対応するかどうかは、PCやHDD・SSDの種類によって異なります。設定項目の名称や確認方法は、使用している機種のメーカー資料を確認します。

特に注意したいのは、**パスワードを忘れると、保存データを利用できなくなるおそれがある**ことです。機種によってはメーカーでも解除できず、ドライブの交換が必要になります。

- 設定前に必要なデータをバックアップする。
- 組織ではパスワードを安全に保管し、管理責任者と利用権限を決めておく。
- パスワードを忘れた場合は、組織の管理者やメーカーの正規窓口に相談する。

### フルディスク暗号化との違い

HDDパスワードは、ストレージへアクセスする段階でパスワードを要求します。パスワードの設定だけで保存データが暗号化されるとは限りません。

フルディスク暗号化は、ストレージ内のデータを暗号化し、媒体を直接読み取られても内容を判読しにくくします。

実務では、HDDパスワードだけに頼らず、フルディスク暗号化と組み合わせることがあります。

### TPMとの関係

TPMは、暗号鍵などを安全に扱うためのセキュリティ機能です。

BitLockerなどのフルディスク暗号化では、TPMを使って起動時の状態を確認し、条件を満たしたときに鍵を利用できるようにする構成があります。

HDDパスワードとTPMは同じものではありません。

- HDDパスワード：ストレージへのアクセス制御
- TPM：暗号鍵や端末状態の保護

## どんな場面で使う？

HDDパスワードは、PCの紛失・盗難や、内蔵ストレージの抜き取りによる情報漏えいを考える場面で重要です。

たとえば、次のような問題文では候補になります。

- 内蔵ストレージが暗号化されていない
- 攻撃者がストレージを抜き取る
- 別のPCへ接続してデータを読もうとする

この場面では、OSログインパスワードやファイル権限は、元のOS上では有効でも、ストレージ単体への主対策にはなりにくいです。

一方、実務では次も合わせて管理します。

- フルディスク暗号化
- MDMによる端末管理
- 回復キーの保管
- 紛失時の連絡・停止手順
- 貸与物と記録媒体の台帳管理
- 廃棄・返却時のデータ消去

## よくある誤解・混同

### OSログインパスワードがあれば、HDDを抜き取られても安全

誤りです。

OSログインパスワードは、元のPCでOSへログインするときの対策です。ストレージを抜き取って別のPCへ接続された場合、OS上の制御を回避される可能性があります。

### BIOSパスワードならHDD単体も守れる

誤りです。

BIOSパスワードは、PC本体の起動やBIOS設定の変更を守る対策です。抜き取られたストレージ単体へのアクセス制御とは切り分けます。

### HDDパスワードとフルディスク暗号化は同じ

同じではありません。

- HDDパスワード：アクセスさせる前に止める
- フルディスク暗号化：読み取られても内容を守る

SG試験では、問題文が「パスワード要求」なのか「データを暗号化」なのかを見ます。

### HDDパスワードを設定すれば、廃棄時の消去は不要

誤りです。

廃棄・返却時は、HDDパスワードの有無だけでなく、組織のルールに従ってデータ消去や物理破壊などを行います。

### 回復キーは利用者PC内だけに保存すればよい

適切ではありません。

フルディスク暗号化の回復キーを暗号化対象のPC内だけに保存すると、故障や紛失時に回復できないおそれがあります。

組織で安全に保管し、利用権限と利用記録を管理します。

### SG試験での判断軸

- 「OSへのログインを止める」→ OSログインパスワード
- 「PC本体の起動や設定変更を止める」→ BIOSパスワード
- 「ストレージ自体へのアクセスを止める」→ HDDパスワード
- 「保存データを読めなくする」→ フルディスク暗号化
- 「廃棄時にデータを残さない」→ 消去・破壊などの廃棄管理

## まとめ（試験直前用）

- HDDパスワードは、内蔵ストレージ自体へのアクセスを制限する
- OSログインやファイル権限は、主にOS上で効く
- BIOSパスワードは、PC本体の起動・設定変更を守る
- フルディスク暗号化は、保存データの内容を守る
- TPMは暗号鍵や端末状態の保護に関係する
- 抜き取り問題では、**どの層に効く対策か**で切る
- 廃棄時は、パスワードではなく消去・破壊を含む管理が必要

## 公式情報・参考リンク

- [Dell：BIOSのシステムパスワード、管理者パスワード、HDDパスワードについて](https://www.dell.com/support/kbdoc/ja-jp/000132226/bios%E3%81%AE%E3%82%B7%E3%82%B9%E3%83%86%E3%83%A0-%E3%83%91%E3%82%B9%E3%83%AF%E3%83%BC%E3%83%89-%E7%AE%A1%E7%90%86%E8%80%85%E3%83%91%E3%82%B9%E3%83%AF%E3%83%BC%E3%83%89-hdd%E3%83%91%E3%82%B9%E3%83%AF%E3%83%BC%E3%83%89%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6)
  - PC本体とドライブの保護対象の違いを確認できます。
- [Dell：HDD/SSDパスワードを設定してドライブをロックする方法](https://www.dell.com/support/kbdoc/ja-jp/000144307/%E3%83%8F%E3%83%BC%E3%83%89%E3%83%89%E3%83%A9%E3%82%A4%E3%83%96%E3%81%BE%E3%81%9F%E3%81%AFhdd-ssd-bios%E3%83%91%E3%82%B9%E3%83%AF%E3%83%BC%E3%83%89%E3%82%92%E8%A8%AD%E5%AE%9A%E3%81%97%E3%81%A6%E3%83%89%E3%83%A9%E3%82%A4%E3%83%96%E3%82%92%E3%83%AD%E3%83%83%E3%82%AF%E3%81%99%E3%82%8B%E6%96%B9%E6%B3%95)
  - 対応機種や起動時の認証についての製品資料です。
- [Dynabook：ご使用にあたってのお願いとご注意](https://dynabook.com/assistpc/info/onegai/index_j.htm)
  - HDDパスワードを忘れた場合の注意事項を確認できます。

{% include sg_article_footer.html %}
