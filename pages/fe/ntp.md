---
layout: page
title: NTPとは？ネットワーク機器の時刻を同期するプロトコル【基本情報技術者試験】
description: NTPを「ネットワーク上の機器の時刻を同期するプロトコル」として整理し、NNTP、SMTP、SNMPとの違いとFE試験で選択肢を切る判断基準を解説します。
permalink: /fe/ntp/
tags: [fe, fe-technology, network]
fe_section: テクノロジ系
fe_subsection: ネットワーク
fe_order: 61
date: 2026-07-11
last_modified_at: 2027-01-02
---

## まず結論

NTPとは、**ネットワーク上の機器の時刻を同期するプロトコル**です。NTPは、Network Time Protocol の略です。

基本情報技術者試験では、略語そのものを先に覚えるより、**問題文で何をしたいのか**を確認すると判断しやすくなります。

- 時刻をそろえたい → **NTP**
- メールを送りたい → **SMTP**
- ネットワーク機器を監視・管理したい → **SNMP**
- ネットニュースの記事を扱いたい → **NNTP**

特にNTPは、**時刻同期**というキーワードで判断します。複数のノードにおける時刻の同期を図るプロトコルを聞かれたら、NTPを選びます。

この記事ではNTPの基礎と、似たプロトコルとの切り分けを扱います。4つの時刻から時計のずれと伝送遅延を求める計算は、[NTPとは？4つの時刻から時計のずれを求める方法【基本情報技術者試験】](/fe/ntp-time-synchronization/)で扱います。

## 直感的な説明

コンピュータやネットワーク機器は、それぞれ自分の時計を持っています。ところが、その時計は少しずつずれていきます。機器内部の発振器（時間を刻む部品）の進み方は完全には一定ではなく、温度などの環境や個体差によって、わずかに速くなったり遅くなったりするためです。1日では小さなずれでも、放置すると秒単位の差になることがあります。

例えば、サーバAのログには「10:00」、サーバBのログには「09:58」と記録されていても、時計がずれていると、どちらの処理が先に起きたのか分かりにくくなります。

NTPを使うと、各機器がNTPサーバと通信して自分の時計を補正し、機器同士の時刻をそろえやすくなります。つまり、NTPは**ログや処理の時刻をそろえるための土台**と考えると分かりやすいです。ただし、同期しても誤差が完全にゼロになるわけではありません。

## 定義・仕組み

NTPは、ネットワークに接続された機器の時刻を同期するためのプロトコルです。現在のNTPバージョン4は、RFC 5905で定められています。

用語を先に整理します。

- **NTPサーバ**：時刻情報を提供するサーバ
- **NTPクライアント**：NTPサーバと通信して、自分の時計を補正する機器
- **UTC（協定世界時）**：世界共通の時刻の基準。日本標準時はUTCより9時間進んでいます
- **基準時刻源**：原子時計やGPS受信機など、正確な時刻のもとになるもの

### クライアントとサーバのやり取り

代表的な流れは次のとおりです。

1. 機器（クライアント）がNTPサーバへ時刻を問い合わせる
2. NTPサーバが、問い合わせを受け取った時刻や応答を送る時刻などを含む情報を返す
3. クライアントが、通信にかかった時間も考えて、自分の時計のずれを推定する
4. 推定したずれをもとに時計を補正し、これを繰り返して時刻をそろえ続ける

NTPの通信には、通常**UDPの123番ポート**が使われます。

ここで大切なのは、**通信には時間がかかる**ことです。サーバが「今は10時ちょうどです」と返しても、その情報が届くまでには伝送遅延があります。届いた時刻をそのまま自分の時計に写すと、遅延の分だけ遅れた時刻になってしまいます。そのためNTPでは、問い合わせと応答の時刻を複数記録し、往復にかかった時間を差し引いて、同じ瞬間同士を比べられるようにします。具体的な計算方法は[関連記事](/fe/ntp-time-synchronization/)で説明しています。

### 階層構造とStratum（ストラタム）

正確な時刻は、基準時刻源から段階的に配られます。この階層の段数を表すのが**Stratum（ストラタム）**です。

<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:stretch;margin:16px 0;" role="img" aria-label="NTPの階層図。原子時計やGPS、日本標準時などの基準時刻源に直結したNTPサーバがStratum 1、そのサーバから時刻を受け取る社内NTPサーバなどがStratum 2以降、最後にPC、サーバ、ネットワーク機器が時刻を受け取ります。">
  <div style="flex:1 1 140px;background:#e8f0fe;color:#1a1a1a;border:2px solid #3b5bdb;border-radius:10px;padding:12px;">
    <strong>基準時刻源</strong><br>
    原子時計・GPS<br>
    日本標準時など
  </div>
  <div style="flex:0 1 auto;align-self:center;font-weight:bold;">→</div>
  <div style="flex:1 1 140px;background:#e6f4ea;color:#1a1a1a;border:2px solid #2e7d5b;border-radius:10px;padding:12px;">
    <strong>NTPサーバ</strong><br>
    Stratum 1<br>
    基準時刻源に直結
  </div>
  <div style="flex:0 1 auto;align-self:center;font-weight:bold;">→</div>
  <div style="flex:1 1 140px;background:#fff4e0;color:#1a1a1a;border:2px solid #b07d2b;border-radius:10px;padding:12px;">
    <strong>社内NTPサーバなど</strong><br>
    Stratum 2以降<br>
    上位サーバから受信
  </div>
  <div style="flex:0 1 auto;align-self:center;font-weight:bold;">→</div>
  <div style="flex:1 1 140px;background:#f3e8fd;color:#1a1a1a;border:2px solid #7048b6;border-radius:10px;padding:12px;">
    <strong>各機器</strong><br>
    PC・サーバ<br>
    ネットワーク機器
  </div>
</div>

- **Stratum 1**：基準時刻源に直結したNTPサーバ。例えば、NICT（情報通信研究機構）の公開NTPサーバ `ntp.nict.jp` は、日本標準時に直結したStratum 1サーバです
- **Stratum 2以降**：上位のNTPサーバから時刻を受け取るサーバや機器。段が下がるごとに数字が1増えます
- **Stratum 16**：未同期（時刻がそろっていない状態）を表します

注意したいのは、**Stratumの数字だけで同期の正確さが決まるわけではない**ことです。実際の誤差は、通信経路の遅延のばらつきや、機器自身の時計の安定性にも左右されます。Stratumは「基準時刻源から何段離れているか」を示す目安として理解しましょう。

このテーマは、基本情報技術者試験の「ネットワーク」や「通信プロトコル」と関係する内容です。現行のFEシラバス（Ver.1.9.2）では、NTPはネットワーク分野のアプリケーション層プロトコルの用語例として挙げられています。公式の出題範囲やシラバスは、[IPA：試験要綱・シラバスについて](https://www.ipa.go.jp/shiken/syllabus/gaiyou.html)から確認できます。

## 科目Aでどう出る？

科目Aでは、NTPはNNTP、SMTP、SNMPなどと並べて出題されやすいです。選択肢を見る前に、問題文が何をしたいのかを確認します。

- 時計を合わせる？ → **NTP**
- メールを送る？ → **SMTP**
- 機器を監視・管理する？ → **SNMP**
- ネットニュースの記事を扱う？ → **NNTP**

略語の見た目が似ていても、**役割が分かれば切り分けられます**。次の表で、正式名称と判断の合図をまとめて確認しましょう。

<table class="study-comparison study-comparison--stack" id="fe-ntp-compare" role="table" aria-label="NTP、SNTP、NNTP、SMTP、SNMPの役割と判断の合図の比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="fe-ntp-compare-col-1">用語</th><th scope="col" role="columnheader" id="fe-ntp-compare-col-2">役割と判断の合図</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-ntp-compare-row-1">NTP</th>
      <td role="cell" headers="fe-ntp-compare-row-1 fe-ntp-compare-col-2"><span class="study-comparison__label" aria-hidden="true">役割と判断の合図</span>Network <strong>Time</strong> Protocol。ネットワーク機器の<strong>時刻を同期</strong>する。合図は「時刻」「同期」「ログ時刻をそろえる」。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-ntp-compare-row-2">SNTP</th>
      <td role="cell" headers="fe-ntp-compare-row-2 fe-ntp-compare-col-2"><span class="study-comparison__label" aria-hidden="true">役割と判断の合図</span><strong>Simple</strong> Network Time Protocol。NTPの仕組みを簡略化した<strong>時刻同期</strong>の方式。メール送信のSMTPとは別物。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-ntp-compare-row-3">NNTP</th>
      <td role="cell" headers="fe-ntp-compare-row-3 fe-ntp-compare-col-2"><span class="study-comparison__label" aria-hidden="true">役割と判断の合図</span>Network <strong>News</strong> Transfer Protocol。<strong>ネットニュース</strong>の記事を配送・取得する。合図は「News」「記事の投稿・取得」。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-ntp-compare-row-4">SMTP</th>
      <td role="cell" headers="fe-ntp-compare-row-4 fe-ntp-compare-col-2"><span class="study-comparison__label" aria-hidden="true">役割と判断の合図</span>Simple <strong>Mail</strong> Transfer Protocol。電子メールを<strong>送信・転送</strong>する。合図は「Mail」「メールサーバ間転送」。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="fe-ntp-compare-row-5">SNMP</th>
      <td role="cell" headers="fe-ntp-compare-row-5 fe-ntp-compare-col-2"><span class="study-comparison__label" aria-hidden="true">役割と判断の合図</span>Simple Network <strong>Management</strong> Protocol。ネットワーク機器を<strong>監視・管理</strong>し、機器情報を収集する。合図は「Management」「監視」。</td>
    </tr>
  </tbody>
</table>

> **略語より先に役割を見る。時刻ならNTP。**

## どんな場面で使う？

ネットワーク運用の障害調査では、複数の機器の記録を時系列で並べて、原因を追います。ここで、NTP、SNMP、Syslogは役割を分担して補い合います。

- **NTP**：機器の時刻を同期する
- **SNMP**：機器の状態（稼働状況や通信量など）を監視・管理する
- **Syslog**：機器が出力するログを、ログ収集サーバへ転送する

例えば、ある夜にWebサーバへのアクセスが遅くなったとします（以下は説明のための架空の例です）。

1. SNMPの監視で、ネットワーク機器の通信量が急増した時刻が分かる
2. Syslogで集めた各機器のログから、エラーが出始めた順序を追う
3. NTPで全機器の時刻がそろっていれば、「ルータのエラー → スイッチの警告 → Webサーバの遅延」という順序を、異なる機器の記録同士で比べられる

もし機器ごとに時計が数分ずれていたら、記録の前後関係を取り違え、原因の切り分けを誤るおそれがあります。**時刻がそろっているからこそ、別々の機器の出来事を同じ時間軸で比較できます。**

時刻のずれは、認証や証明書の確認にも影響します。例えば、電子証明書には有効期間があり、機器の時計が大きくずれていると、有効な証明書を「期限切れ」と判定したり、その逆が起きたりします。時刻に依存する認証でも、正しい時刻が前提になります。

なお、NTPは通信内容を暗号化する仕組みではありません。また、メールを送る仕組みでも、ネットワーク機器を監視する仕組みでも、ログを保存・転送する仕組みそのものでもありません。

## よくある誤解・混同

### NTPとNNTPを見た目だけで判断する

NTPとNNTPは1文字違いですが、役割はまったく異なります。NTPはNetwork **Time** Protocolで時刻同期、NNTPはNetwork **News** Transfer Protocolでネットニュースです。「Timeか、Newsか」で切り分けます。

### SNTPとSMTPを見間違える

SNTPは**Simple** Network Time Protocolで、NTPの簡略版として時刻同期に使われます。SMTPはSimple **Mail** Transfer Protocolで、メール送信・転送です。どちらも「S」で始まりますが、2文字目以降の「NTP（時刻）」と「MTP（メール）」で区別します。

### SMTPとSNMPを見間違える

SMTPは**Mail**でメール送信、SNMPは**Management**でネットワーク管理です。試験では、略語を一文字ずつ見分けるより、**問題文の目的とプロトコルの役割を対応させる**方が安定します。

### その他のひっかけ表現

- 「ドメイン名をIPアドレスに変換する」→ DNSの説明です
- 「IPアドレスを自動で割り当てる」→ DHCPの説明です
- 「通信内容を暗号化する」→ NTPの中心機能ではありません
- 「Stratumの数字が小さいほど、必ず正確に同期できている」→ 誤りです。Stratumは階層の段数であり、実際の誤差は通信経路や時計の安定性にも左右されます

## 確認問題

### 問1

複数のサーバやネットワーク機器の時計を、基準となる時刻にそろえるために使われるプロトコルはどれか。

- ア. NNTP
- イ. SMTP
- ウ. NTP
- エ. SNMP

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：ウ**

### 解説

- ア：誤り。NNTPはネットニュースの記事を配送・取得するためのプロトコルです。
- イ：誤り。SMTPは電子メールを送信・転送するためのプロトコルです。
- ウ：正しい。NTPはNetwork Time Protocolの略で、機器の時刻を同期するために使われます。
- エ：誤り。SNMPはネットワーク機器を監視・管理し、機器情報を収集するためのプロトコルです。

👉 判断ポイント
「時刻をそろえる」という目的が書かれていたらNTP。略語の見た目ではなく役割で選びます。

</details>

### 問2

ネットワーク運用でNTPを使う主な理由として、最も適切なものはどれか。

- ア. 機器同士の時刻をそろえ、異なる機器のログや監視記録を同じ時間軸で比較しやすくするため
- イ. 機器の通信量や稼働状態を監視し、異常を検知するため
- ウ. 各機器のログをログ収集サーバへ転送して一元管理するため
- エ. 電子メールを送信先のメールサーバへ転送するため

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：ア**

### 解説

- ア：正しい。時刻がそろっていれば、別々の機器で記録された出来事の前後関係を正しく追えます。
- イ：誤り。これはSNMPによる機器の監視・管理の説明です。
- ウ：誤り。これはSyslogによるログ転送の説明です。
- エ：誤り。これはSMTPによるメール送信・転送の説明です。

👉 判断ポイント
NTPは「時刻をそろえる土台」、SNMPは「状態の監視」、Syslogは「ログの転送」と役割を分けて覚えます。

</details>

## まとめ（試験直前用）

- NTPは、ネットワーク機器の時刻を同期するプロトコル（Network Time Protocol、通常UDP 123番ポート）
- 機器の時計は少しずつずれるため、伝送遅延も考えながら繰り返し補正する
- Stratumは基準時刻源からの階層の段数。数字だけで正確さは決まらない
- NNTPはネットニュース、SMTPはメール送信・転送、SNMPは機器の監視・管理、SNTPはNTPの簡略版
- 略語の見た目より、**問題文が何をしたいか**で判断する

## 参考資料

- [RFC 5905: Network Time Protocol Version 4](https://www.rfc-editor.org/rfc/rfc5905)（NTPv4の仕様。StratumはSection 3・7.3、SNTPはSection 14、ポート番号はSection 16）
- [NICT 公開NTP](https://jjy.nict.go.jp/tsp/PubNtp/index.html)（日本標準時に直結したStratum 1サーバ `ntp.nict.jp` の説明。利用者側の精度はネットワーク環境により変わり、保証されないことも明記）
- [IPA：試験要綱・シラバスについて](https://www.ipa.go.jp/shiken/syllabus/gaiyou.html)（現行FEシラバスVer.1.9.2への入口）

## 関連記事

ネットワークプロトコルは、役割の違いで切り分けると覚えやすくなります。

- [NTPとは？4つの時刻から時計のずれを求める方法【基本情報技術者試験】](/fe/ntp-time-synchronization/)
- [DNSとは？ドメイン名とIPアドレスを対応付ける名前解決の仕組み](/fe/dns/)
- [DHCPとは？IPアドレスを自動で割り当てる仕組み](/fe/dhcp/)
- [NATとは？プライベートIPアドレスをグローバルIPアドレスへ変換する仕組み](/fe/nat/)

{% include fe_article_footer.html %}
