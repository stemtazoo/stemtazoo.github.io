---
layout: page
title: FTP・SSH・SFTP・FTPSの違いとは？用途と暗号化を比較【DS検定】
description: "FTPは暗号化されない標準的なファイル転送、SSHは暗号化された遠隔操作、SFTPはSSH上のファイル転送、FTPSはFTPをTLSで保護する方式です。用途・暗号化・土台となるプロトコルを比較し、SFTPとFTPS、SSHとSCPを混同しない判断軸を整理します。"
permalink: /ds/ftp-ssh/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/ftp-ssh.png
  width: 1200
  height: 630
  alt: "標準FTPは暗号化なしのファイル転送、SSHは暗号化された遠隔操作。安全なファイル転送のFTPSはFTPとTLS、SFTPはSSHを利用する比較図。"
categories: [data-engineering]
tags: [ds, data-collection, data-processing]
ds_area: dataengineering
ds_section: data-collection
prev: /ds/docker/
last_modified_at: 2026-12-17
ds_breadcrumb: standard
---

## まず結論

FTP、SSH、SFTP、FTPSは、**用途と暗号化の仕組み**で切り分けます。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/ds/ftp-ssh.png" width="1200" height="630" alt="標準FTPは暗号化なしのファイル転送、SSHは暗号化された遠隔操作。安全なファイル転送のFTPSはFTPとTLS、SFTPはSSHを利用する比較図。" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

<table id="ds-ftp-ssh-protocols" class="study-comparison study-comparison--stack" role="table" aria-label="ファイル転送・遠隔操作プロトコルの比較">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="ds-ftp-ssh-protocols-c0">用語</th><th role="columnheader" scope="col" id="ds-ftp-ssh-protocols-c1">主な用途</th><th role="columnheader" scope="col" id="ds-ftp-ssh-protocols-c2">暗号化</th><th role="columnheader" scope="col" id="ds-ftp-ssh-protocols-c3">土台となる仕組み</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-protocols-r0" headers="ds-ftp-ssh-protocols-c0">FTP</th>
      <td role="cell" headers="ds-ftp-ssh-protocols-r0 ds-ftp-ssh-protocols-c1"><span class="study-comparison__label" aria-hidden="true">主な用途</span>ファイル転送</td>
      <td role="cell" headers="ds-ftp-ssh-protocols-r0 ds-ftp-ssh-protocols-c2"><span class="study-comparison__label" aria-hidden="true">暗号化</span>標準FTPはなし</td>
      <td role="cell" headers="ds-ftp-ssh-protocols-r0 ds-ftp-ssh-protocols-c3"><span class="study-comparison__label" aria-hidden="true">土台となる仕組み</span>FTP</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-protocols-r1" headers="ds-ftp-ssh-protocols-c0">SSH</th>
      <td role="cell" headers="ds-ftp-ssh-protocols-r1 ds-ftp-ssh-protocols-c1"><span class="study-comparison__label" aria-hidden="true">主な用途</span>安全なログイン・遠隔操作</td>
      <td role="cell" headers="ds-ftp-ssh-protocols-r1 ds-ftp-ssh-protocols-c2"><span class="study-comparison__label" aria-hidden="true">暗号化</span>あり</td>
      <td role="cell" headers="ds-ftp-ssh-protocols-r1 ds-ftp-ssh-protocols-c3"><span class="study-comparison__label" aria-hidden="true">土台となる仕組み</span>SSH</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-protocols-r2" headers="ds-ftp-ssh-protocols-c0">SFTP</th>
      <td role="cell" headers="ds-ftp-ssh-protocols-r2 ds-ftp-ssh-protocols-c1"><span class="study-comparison__label" aria-hidden="true">主な用途</span>安全なファイル転送</td>
      <td role="cell" headers="ds-ftp-ssh-protocols-r2 ds-ftp-ssh-protocols-c2"><span class="study-comparison__label" aria-hidden="true">暗号化</span>あり</td>
      <td role="cell" headers="ds-ftp-ssh-protocols-r2 ds-ftp-ssh-protocols-c3"><span class="study-comparison__label" aria-hidden="true">土台となる仕組み</span>SSH</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-protocols-r3" headers="ds-ftp-ssh-protocols-c0">FTPS</th>
      <td role="cell" headers="ds-ftp-ssh-protocols-r3 ds-ftp-ssh-protocols-c1"><span class="study-comparison__label" aria-hidden="true">主な用途</span>安全なファイル転送</td>
      <td role="cell" headers="ds-ftp-ssh-protocols-r3 ds-ftp-ssh-protocols-c2"><span class="study-comparison__label" aria-hidden="true">暗号化</span>あり</td>
      <td role="cell" headers="ds-ftp-ssh-protocols-r3 ds-ftp-ssh-protocols-c3"><span class="study-comparison__label" aria-hidden="true">土台となる仕組み</span>FTP + TLS</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-protocols-r4" headers="ds-ftp-ssh-protocols-c0">SCP</th>
      <td role="cell" headers="ds-ftp-ssh-protocols-r4 ds-ftp-ssh-protocols-c1"><span class="study-comparison__label" aria-hidden="true">主な用途</span>SSHを使ったファイルコピー</td>
      <td role="cell" headers="ds-ftp-ssh-protocols-r4 ds-ftp-ssh-protocols-c2"><span class="study-comparison__label" aria-hidden="true">暗号化</span>あり</td>
      <td role="cell" headers="ds-ftp-ssh-protocols-r4 ds-ftp-ssh-protocols-c3"><span class="study-comparison__label" aria-hidden="true">土台となる仕組み</span>SSH</td>
    </tr>
  </tbody>
</table>

DS検定では、**「ファイルを送るのか」「サーバを操作するのか」「何で暗号化するのか」**を確認します。

## 直感的な説明

会社のサーバへCSVを送る場面と、サーバへログインして設定を変える場面を考えます。

- FTP：ファイルを運ぶ宅配便
- SSH：安全な鍵を使ってサーバへ入る通路
- SFTP：SSHの安全な通路を使うファイル便
- FTPS：FTPの荷物をTLSで保護する方法

名前が似ていますが、SFTPは「FTPを安全にしたもの」ではありません。SFTPはSSHを使う別のファイル転送プロトコルです。

```text
SFTP = SSHを使う
FTPS = FTPをTLSで保護する
```

この2行を基準にすると、選択肢を切りやすくなります。

## 定義・仕組み

### FTP

FTP（File Transfer Protocol）は、ネットワーク上でファイルを送受信するためのプロトコルです。

標準FTPでは、認証情報や通信内容が暗号化されません。そのため、機密データの転送では、そのまま使うのは安全ではありません。

### SSH

SSH（Secure Shell）は、サーバへ暗号化された接続を行い、ログインやコマンド操作を安全に実行するためのプロトコルです。

SSHの主目的は遠隔操作ですが、その安全な通信路を利用してファイル転送も行えます。

### SFTP

SFTP（SSH File Transfer Protocol）は、SSHの通信路を使ってファイルを転送します。

- SSHと同じ認証・暗号化基盤を利用する
- ファイル一覧、転送、削除などを扱える
- 標準FTPとは別の仕組み

### FTPS

FTPSは、FTPへTLSによる暗号化を追加した方式です。

HTTPをTLSで保護するとHTTPSになるのと同じように、既存のFTPをTLSで保護します。

### SCP

SCPは、SSHを使ってファイルをコピーする仕組みです。SFTPと同じくSSH系ですが、基本的にはファイルコピーを簡潔に行う用途で使われます。

<table id="ds-ftp-ssh-secure-transfer" class="study-comparison study-comparison--stack" role="table" aria-label="SFTP・FTPS・SCPの比較">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="ds-ftp-ssh-secure-transfer-c0">比較対象</th><th role="columnheader" scope="col" id="ds-ftp-ssh-secure-transfer-c1">SFTP</th><th role="columnheader" scope="col" id="ds-ftp-ssh-secure-transfer-c2">FTPS</th><th role="columnheader" scope="col" id="ds-ftp-ssh-secure-transfer-c3">SCP</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-secure-transfer-r0" headers="ds-ftp-ssh-secure-transfer-c0">基盤</th>
      <td role="cell" headers="ds-ftp-ssh-secure-transfer-r0 ds-ftp-ssh-secure-transfer-c1"><span class="study-comparison__label" aria-hidden="true">SFTP</span>SSH</td>
      <td role="cell" headers="ds-ftp-ssh-secure-transfer-r0 ds-ftp-ssh-secure-transfer-c2"><span class="study-comparison__label" aria-hidden="true">FTPS</span>FTP + TLS</td>
      <td role="cell" headers="ds-ftp-ssh-secure-transfer-r0 ds-ftp-ssh-secure-transfer-c3"><span class="study-comparison__label" aria-hidden="true">SCP</span>SSH</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-secure-transfer-r1" headers="ds-ftp-ssh-secure-transfer-c0">主な役割</th>
      <td role="cell" headers="ds-ftp-ssh-secure-transfer-r1 ds-ftp-ssh-secure-transfer-c1"><span class="study-comparison__label" aria-hidden="true">SFTP</span>ファイル転送・管理</td>
      <td role="cell" headers="ds-ftp-ssh-secure-transfer-r1 ds-ftp-ssh-secure-transfer-c2"><span class="study-comparison__label" aria-hidden="true">FTPS</span>FTP互換の安全な転送</td>
      <td role="cell" headers="ds-ftp-ssh-secure-transfer-r1 ds-ftp-ssh-secure-transfer-c3"><span class="study-comparison__label" aria-hidden="true">SCP</span>ファイルコピー</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-secure-transfer-r2" headers="ds-ftp-ssh-secure-transfer-c0">標準FTPと同じ仕組みか</th>
      <td role="cell" headers="ds-ftp-ssh-secure-transfer-r2 ds-ftp-ssh-secure-transfer-c1"><span class="study-comparison__label" aria-hidden="true">SFTP</span>いいえ</td>
      <td role="cell" headers="ds-ftp-ssh-secure-transfer-r2 ds-ftp-ssh-secure-transfer-c2"><span class="study-comparison__label" aria-hidden="true">FTPS</span>はい、TLSで拡張</td>
      <td role="cell" headers="ds-ftp-ssh-secure-transfer-r2 ds-ftp-ssh-secure-transfer-c3"><span class="study-comparison__label" aria-hidden="true">SCP</span>いいえ</td>
    </tr>
  </tbody>
</table>

## どんな場面で使う？

### サーバへ安全にログインして操作する

Linuxサーバ、クラウドVM、データ分析基盤へログインして、コマンド実行や設定変更を行うならSSHを使います。

### CSVやログを安全に転送する

分析用データ、個人情報を含むCSV、バックアップファイルなどを安全に転送するなら、SFTPやFTPSを検討します。

### 既存のFTP運用との互換性を保ちたい

既存のFTPサーバや運用をTLSで保護する要件なら、FTPSが候補になります。

### SSH環境で簡単にファイルをコピーする

SSH接続が利用でき、単純なコピーが中心ならSCPも候補です。

実務では、プロトコル名だけでなく、相手側システムが対応している方式、認証方法、鍵管理、ファイアウォール設定、監査ログも確認します。

## よくある誤解・混同

### FTPはパスワードも自動的に暗号化する

誤りです。標準FTPは暗号化されないため、認証情報やファイル内容を盗聴される可能性があります。

### SSHはファイル転送専用である

誤りです。SSHの中心は、安全なログインと遠隔操作です。SFTPやSCPはSSHを利用するファイル転送方式です。

### SFTPはFTPへTLSを追加したもの

誤りです。

- SFTP：SSHを使う
- FTPS：FTPをTLSで保護する

### FTPSとSFTPは名前の順序だけが違う

誤りです。どちらも安全なファイル転送に使えますが、基盤となるプロトコルが異なります。

### HTTPSとFTPは同じ用途である

誤りです。HTTPSでもファイルを送受信できますが、主にWebのリクエスト・レスポンスを安全に扱うプロトコルです。FTP系はファイル転送を中心に設計されています。

### 判断軸の再確認

<table id="ds-ftp-ssh-judgment" class="study-comparison study-comparison--stack" role="table" aria-label="試験問題の表現と判断">
  <thead role="rowgroup">
    <tr role="row"><th role="columnheader" scope="col" id="ds-ftp-ssh-judgment-c0">問題文の表現</th><th role="columnheader" scope="col" id="ds-ftp-ssh-judgment-c1">判断</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-judgment-r0" headers="ds-ftp-ssh-judgment-c0">暗号化されない標準的なファイル転送</th>
      <td role="cell" headers="ds-ftp-ssh-judgment-r0 ds-ftp-ssh-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>FTP</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-judgment-r1" headers="ds-ftp-ssh-judgment-c0">安全なサーバログイン・遠隔操作</th>
      <td role="cell" headers="ds-ftp-ssh-judgment-r1 ds-ftp-ssh-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>SSH</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-judgment-r2" headers="ds-ftp-ssh-judgment-c0">SSHを使ったファイル転送</th>
      <td role="cell" headers="ds-ftp-ssh-judgment-r2 ds-ftp-ssh-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>SFTP</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-judgment-r3" headers="ds-ftp-ssh-judgment-c0">FTPをTLSで保護</th>
      <td role="cell" headers="ds-ftp-ssh-judgment-r3 ds-ftp-ssh-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>FTPS</td>
    </tr>
    <tr role="row">
      <th role="rowheader" scope="row" id="ds-ftp-ssh-judgment-r4" headers="ds-ftp-ssh-judgment-c0">SSHを使った単純なコピー</th>
      <td role="cell" headers="ds-ftp-ssh-judgment-r4 ds-ftp-ssh-judgment-c1"><span class="study-comparison__label" aria-hidden="true">判断</span>SCP</td>
    </tr>
  </tbody>
</table>

## まとめ（試験直前用）

- FTPはファイル転送だが、標準FTPは暗号化されない
- SSHは暗号化された遠隔ログイン・操作に使う
- SFTPはSSHを使う安全なファイル転送
- FTPSはFTPをTLSで保護する
- SCPもSSHを利用するが、主にファイルコピーを行う

**SFTPはSSH、FTPSはFTP + TLSです。**

## 確認問題（DS検定対策）

FTP、SSH、SFTP、FTPSの説明として、最も適切なものはどれか。

- ア. 標準FTPは、利用者ID・パスワード・ファイル内容を必ず暗号化する。
- イ. SSHは、安全な遠隔操作に使われ、SFTPはSSHを利用してファイルを転送する。
- ウ. SFTPはFTPへTLSを追加した方式である。
- エ. FTPSはSSH上で動作するファイル転送方式である。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

### 解説

- ア：標準FTPは暗号化されません。
- イ：適切です。SSHは安全な遠隔操作、SFTPはSSH系のファイル転送です。
- ウ：FTPへTLSを追加するのはFTPSです。
- エ：FTPSの基盤はFTP + TLSです。SSHを使うのはSFTPです。

判断ポイントは、**SFTPはSSH、FTPSはFTP + TLS**です。

</details>

## 公式情報・参考リンク

- [RFC 959 - File Transfer Protocol (FTP)](https://www.rfc-editor.org/rfc/rfc959.html)
  - FTPの基本仕様です。
- [RFC 4251 - The Secure Shell (SSH) Protocol Architecture](https://www.rfc-editor.org/rfc/rfc4251.html)
  - SSHを、安全でないネットワーク上で安全なリモートログインなどを行うためのプロトコルとして定義しています。
- [RFC 4217 - Securing FTP with TLS](https://www.rfc-editor.org/rfc/rfc4217.html)
  - FTPをTLSで保護するFTPSの仕組みを定義する仕様です。

## 対応スキル項目（ver.6 データエンジニアリング）

- **位置づけ**：ファイル転送・安全な通信の補助学習
- **★1直接対応**：なし
- 旧ver.5では対応項目がありましたが、ver.6の★1一覧には同一テーマの直接項目として掲載されていません。試験理解を補う関連テーマとして整理します。
- [ver.6 ★1スキルチェックで確認する](/ds/engineering-skillcheck/)
