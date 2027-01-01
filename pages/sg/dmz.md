---
layout: page
title: "DMZとは？外部公開サーバを安全に配置する仕組み【SG試験】"
description: "DMZは、Web・メール・DNSなど外部公開サーバをインターネットと社内LANの間に分離配置する中間ネットワークです。公開サーバが侵害されても社内へ直接到達させない目的、外部・DMZ・内部間で必要な通信だけを許可するファイアウォール設定を整理します。機密データを置く場所ではない点から、SG試験の構成問題を判断します。"
permalink: /sg/dmz/
prev: /sg/packet-filtering-firewall/
next: /sg/vpn/
tags: [sg, sg-technology, network, system_architecture]
last_modified_at: 2027-01-01
---

## まず結論

DMZ（DeMilitarized Zone：非武装地帯）は、インターネットと社内ネットワーク（内部ネットワーク）の間に設ける中間ネットワークです。外部からアクセスを受ける公開サーバを内部ネットワークから切り離して置き、ファイアウォールで「必要な通信だけ」を許可することで、公開サーバが侵害されても被害が内部へ波及するリスクを下げます。SG試験では「公開サーバと機密データを置く場所を分けているか」「DMZから内部への通信を必要最小限に絞っているか」が判断の軸になります。

## 直感的な説明

会社の建物に例えると、内部ネットワークは社員だけが入れる執務室、DMZは来客を受ける受付スペースです。来客（インターネットからのアクセス）は受付までは入れますが、執務室へは直接入れません。受付に置くのは、来客対応に必要なものだけです。顧客名簿のような機密情報は受付に置かず、執務室の中に保管します。

DMZも同じ考え方です。誰でもアクセスできる公開Webサーバなどを内部ネットワークに置くと、そのサーバを足がかりに内部全体へ侵入されるおそれが高まります。公開サーバをDMZに分けて置けば、外部からのアクセスは受け付けつつ、内部ネットワークへの入口はファイアウォールで絞り込めます。ただし、受付に不審者が入ること自体を完全に防げるわけではないように、DMZは公開サーバへの攻撃や侵害そのものを防ぐ仕組みではありません。

## 定義・仕組み

DMZは、信頼できない外部ネットワークと、守るべき内部ネットワークの間に論理的に置かれる境界ネットワークです。NISTの用語集でも、DMZは内部と外部の間に位置し、外部からの限定的なアクセスを許しながら内部ネットワークを外部の攻撃から遮るためのセグメントとして説明されています。

### 構成図：インターネット・DMZ・内部ネットワーク

<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:stretch;margin:16px 0;" role="img" aria-label="構成図。インターネットからファイアウォールを通ってDMZの公開Webサーバ、メール中継サーバ、公開DNSサーバへアクセスできます。DMZと内部ネットワークの間にもファイアウォールの制御があり、内部の業務サーバや顧客データベースへは必要最小限の通信だけが許可されます。外部から内部ネットワークへの直接の通信は拒否されます。">
  <div style="flex:1 1 150px;background:#fdecea;color:#1a1a1a;border:2px solid #b3543f;border-radius:10px;padding:12px;">
    <strong>インターネット</strong><br>
    <span>信頼できない外部</span>
  </div>
  <div style="flex:0 1 auto;align-self:center;font-weight:bold;">⇔ FW ⇔</div>
  <div style="flex:1 1 170px;background:#fff4e0;color:#1a1a1a;border:2px solid #b07d2b;border-radius:10px;padding:12px;">
    <strong>DMZ</strong><br>
    公開Webサーバ<br>
    メール中継サーバ<br>
    公開DNSサーバ
  </div>
  <div style="flex:0 1 auto;align-self:center;font-weight:bold;">⇔ FW ⇔</div>
  <div style="flex:1 1 170px;background:#e8f3ec;color:#1a1a1a;border:2px solid #2e7d5b;border-radius:10px;padding:12px;">
    <strong>内部ネットワーク</strong><br>
    業務サーバ<br>
    顧客データベース<br>
    社員の端末
  </div>
</div>

図の「FW」はファイアウォールを表します。実現方法には主に2つあります。

- **ファイアウォール1台構成**：1台のファイアウォールに、インターネット側・DMZ側・内部側の3つの接続口（インターフェース）を用意し、ゾーン間の通信をその1台で制御します。NIST SP 800-41 Rev.1のFigure 3-2は、この形の例です。
- **ファイアウォール2台構成**：インターネットとDMZの間に1台、DMZと内部ネットワークの間にもう1台を置き、DMZを2台のファイアウォールで挟みます。

どちらでもDMZとして成立し、**ファイアウォールが2台なければDMZではない、ということはありません**。重要なのは台数ではなく、DMZと内部ネットワークの間の通信もファイアウォールを通り、ポリシーで制御されることです。2台構成は防御の層を増やせる一方、設定やログ確認の運用は複雑になります。

### どのサーバをどこに置くか

配置の原則は「外部から直接アクセスを受ける必要があるものだけをDMZに置き、機密データや社内専用のシステムは内部に置く」ことです。

<table class="study-comparison study-comparison--stack" id="sg-dmz-placement" role="table" aria-label="DMZと内部ネットワークへのサーバ配置の違い">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="sg-dmz-placement-col-1">サーバ</th><th scope="col" role="columnheader" id="sg-dmz-placement-col-2">配置と理由</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-placement-row-1">公開Webサーバ</th>
      <td role="cell" headers="sg-dmz-placement-row-1 sg-dmz-placement-col-2"><span class="study-comparison__label" aria-hidden="true">配置と理由</span><strong>DMZ。</strong>インターネットの利用者からHTTPSなどでアクセスを受けるため。公開用コンテンツだけを置き、顧客データベースそのものは置かない。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-placement-row-2">メール中継サーバ</th>
      <td role="cell" headers="sg-dmz-placement-row-2 sg-dmz-placement-col-2"><span class="study-comparison__label" aria-hidden="true">配置と理由</span><strong>DMZ。</strong>外部のメールサーバからSMTPでメールを受け取り、内部のメールサーバへ中継する。メールボックス本体は内部に置く。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-placement-row-3">公開DNSサーバ</th>
      <td role="cell" headers="sg-dmz-placement-row-3 sg-dmz-placement-col-2"><span class="study-comparison__label" aria-hidden="true">配置と理由</span><strong>DMZ。</strong>自社ドメインの公開情報（公開Webサーバのアドレスなど）を外部からの問い合わせに答える。社内専用の名前解決を行う内部DNSサーバとは分け、内部のホスト名やアドレスを外部に公開しない。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-placement-row-4">業務サーバ</th>
      <td role="cell" headers="sg-dmz-placement-row-4 sg-dmz-placement-col-2"><span class="study-comparison__label" aria-hidden="true">配置と理由</span><strong>内部ネットワーク。</strong>社員の業務処理や社内専用アプリケーションを担い、外部から直接アクセスさせる必要がないため。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-placement-row-5">顧客データベース</th>
      <td role="cell" headers="sg-dmz-placement-row-5 sg-dmz-placement-col-2"><span class="study-comparison__label" aria-hidden="true">配置と理由</span><strong>内部ネットワーク。</strong>機密データを保持するため、DMZには置かない。公開Webサーバから必要な場合は、業務サーバなどを介して必要最小限の通信だけを許可する。</td>
    </tr>
  </tbody>
</table>

### 通信制御：原則拒否と必要最小限の許可

DMZの効果は、ファイアウォールのルールで決まります。基本は**原則拒否（デフォルト拒否）**、つまり明示的に許可した通信以外はすべて拒否し、許可は宛先・送信元・ポートを絞った必要最小限にすることです。以下は「新規に開始される通信」についての具体例です。

<table class="study-comparison study-comparison--stack" id="sg-dmz-traffic" role="table" aria-label="外部、DMZ、内部ネットワーク間の新規通信の許可と拒否の例">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="sg-dmz-traffic-col-1">新規通信の向き</th><th scope="col" role="columnheader" id="sg-dmz-traffic-col-2">許可・拒否の例</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-traffic-row-1">外部 → DMZ</th>
      <td role="cell" headers="sg-dmz-traffic-row-1 sg-dmz-traffic-col-2"><span class="study-comparison__label" aria-hidden="true">許可・拒否の例</span><strong>公開サービスだけ許可。</strong>例：公開WebサーバへのHTTPS（TCP 443）、メール中継サーバへのSMTP（TCP 25）、公開DNSサーバへのDNS問い合わせ（UDP/TCP 53）。それ以外は拒否する。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-traffic-row-2">外部 → 内部</th>
      <td role="cell" headers="sg-dmz-traffic-row-2 sg-dmz-traffic-col-2"><span class="study-comparison__label" aria-hidden="true">許可・拒否の例</span><strong>拒否。</strong>インターネットから内部ネットワークへ直接開始される通信は許可しない。これがDMZを設ける中心的な目的である。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-traffic-row-3">DMZ → 内部</th>
      <td role="cell" headers="sg-dmz-traffic-row-3 sg-dmz-traffic-col-2"><span class="study-comparison__label" aria-hidden="true">許可・拒否の例</span><strong>必要最小限だけ許可。</strong>例：メール中継サーバから内部メールサーバへのSMTPのみ。DMZから内部への通信を無制限に許可すると、公開サーバ侵害時の足がかりになるため避ける。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-traffic-row-4">内部 → DMZ</th>
      <td role="cell" headers="sg-dmz-traffic-row-4 sg-dmz-traffic-col-2"><span class="study-comparison__label" aria-hidden="true">許可・拒否の例</span><strong>管理・更新用に限定して許可。</strong>例：管理端末から公開Webサーバへのコンテンツ更新や管理接続。送信元を管理用端末などに絞る。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-traffic-row-5">内部 → 外部</th>
      <td role="cell" headers="sg-dmz-traffic-row-5 sg-dmz-traffic-col-2"><span class="study-comparison__label" aria-hidden="true">許可・拒否の例</span><strong>業務上必要なものだけ許可。</strong>例：社員端末のWeb閲覧。不要な宛先やポートへの通信は拒否し、マルウェアの外部通信などに使われにくくする。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-traffic-row-6">DMZ → 外部</th>
      <td role="cell" headers="sg-dmz-traffic-row-6 sg-dmz-traffic-col-2"><span class="study-comparison__label" aria-hidden="true">許可・拒否の例</span><strong>原則拒否し、必要なものだけ許可。</strong>例：メール中継サーバから外部へのメール送信、更新プログラムの取得先への接続。侵害された公開サーバが自由に外部と通信できないようにする。</td>
    </tr>
  </tbody>
</table>

ここで注意したいのが、**新規通信と応答通信の違い**です。たとえば外部の利用者が公開WebサーバへHTTPSで接続した場合、Webサーバから利用者へ返る応答は、新規に開始された通信ではありません。ステートフルインスペクション型のファイアウォールは、許可済みの通信の状態を覚えていて、その応答（戻り通信）だけを通します。「外部から許可した通信への応答が返ること」と「DMZや内部から外部へ自由に新規通信を開始できること」は別であり、後者は原則拒否の対象です。

## どんな場面で使う？

DMZは、公開Webサイト、メール受信、公開DNSのように「外部からアクセスを受ける必要があるサービス」を自社ネットワークで運用する場面で使います。逆に、外部公開するサーバがなければ、DMZを設ける必要性は下がります。

### 公開サーバが侵害された場合

DMZの役割は、侵害が起きたときの被害の広がり方で分かります。たとえば、DMZの公開Webサーバの脆弱性を突かれて攻撃者に乗っ取られたとします。

- 顧客データベースが内部ネットワークにあり、DMZから内部への新規通信が原則拒否されていれば、攻撃者は乗っ取ったWebサーバからデータベースへ直接到達できません。被害はまず公開Webサーバと公開コンテンツの範囲に限定されやすくなります。
- 一方、DMZから内部への通信が広く許可されていたり、顧客データベース自体をDMZに置いていたりすれば、攻撃者はその経路を使って内部や機密データへ到達できるおそれがあります。

つまりDMZは、**侵害を完全に防止する仕組みではなく、侵害された場合に被害が内部へ波及するリスクを低減する構成**です。公開サーバ自体の脆弱性対策、WAFやIPSなどの防御、監視と対応は別途必要です。

### 科目Bを意識した構成判断の進め方

事例問題では、次の順で構成を点検すると判断しやすくなります。

1. 外部から直接アクセスを受けるサーバは、内部ではなくDMZに置かれているか。
2. 機密データベースや業務サーバがDMZに置かれていないか。
3. 外部から内部への新規通信が拒否され、DMZから内部への許可が必要最小限か。
4. 「DMZに置いたので安全」といった断定ではなく、脆弱性対策や監視などの多層防御になっているか。

## よくある誤解・混同

### DMZ・ファイアウォール・WAF・IDS・IPSの役割比較

<table class="study-comparison study-comparison--stack" id="sg-dmz-compare" role="table" aria-label="DMZ、ファイアウォール、WAF、IDS、IPSの役割比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="sg-dmz-compare-col-1">用語</th><th scope="col" role="columnheader" id="sg-dmz-compare-col-2">役割</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-compare-row-1">DMZ</th>
      <td role="cell" headers="sg-dmz-compare-row-1 sg-dmz-compare-col-2"><span class="study-comparison__label" aria-hidden="true">役割</span>公開サーバを内部から分離して置く<strong>ネットワーク構成（配置場所）</strong>。それ自体は装置や防御機能ではない。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-compare-row-2">ファイアウォール</th>
      <td role="cell" headers="sg-dmz-compare-row-2 sg-dmz-compare-col-2"><span class="study-comparison__label" aria-hidden="true">役割</span>送信元・宛先・ポートなどの条件で通信を許可・拒否する<strong>通信制御機能</strong>。DMZの境界でゾーン間の通信を絞る。詳しくは[ファイアーウォールとは？通信を制御する基本対策【SG試験】](/sg/firewall/)を参照。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-compare-row-3">WAF</th>
      <td role="cell" headers="sg-dmz-compare-row-3 sg-dmz-compare-col-2"><span class="study-comparison__label" aria-hidden="true">役割</span>WebアプリケーションへのHTTP/HTTPS通信の内容を検査し、SQLインジェクションなどの攻撃を遮断する。公開Webサーバの前段に置かれることが多い。詳しくは[WAFとは？Webアプリを守る仕組みを理解する【SG試験】](/sg/waf/)を参照。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-compare-row-4">IDS</th>
      <td role="cell" headers="sg-dmz-compare-row-4 sg-dmz-compare-col-2"><span class="study-comparison__label" aria-hidden="true">役割</span>不正な通信や侵入の兆候を<strong>検知して通知</strong>する。原則として通信自体は遮断しない。詳しくは[IDSとは？侵入を検知して通知する仕組み【SG試験】](/sg/ids/)を参照。</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-dmz-compare-row-5">IPS</th>
      <td role="cell" headers="sg-dmz-compare-row-5 sg-dmz-compare-col-2"><span class="study-comparison__label" aria-hidden="true">役割</span>不正な通信を検知し、<strong>遮断まで行う</strong>。IDSとの違いは「通知だけか、止めるか」。詳しくは[IPSとは？不正侵入を検知して遮断する仕組み【SG試験】](/sg/ips/)を参照。</td>
    </tr>
  </tbody>
</table>

切り分け軸は「どこに置く話か（構成：DMZ）」と「通信をどう制御・検知・遮断するか（機能：ファイアウォール、WAF、IDS、IPS）」です。これらは置き換え関係ではなく、組み合わせて使う多層防御の要素です。

### SG試験でのひっかけポイント

- 「DMZに置けば侵入されない」→ 誤り。公開サーバは攻撃を受け得る前提で置き、被害の波及リスクを下げるのが目的です。
- 「ファイアウォールが2台なければDMZではない」→ 誤り。1台のファイアウォールの複数インターフェースで構成することもできます。
- 「顧客データベースを公開Webサーバと同じDMZに置く」→ 不適切。機密データは内部ネットワークに置きます。
- 「DMZから内部への通信は、業務に便利なので広く許可する」→ 不適切。必要最小限に絞ることが、侵害時の足がかりを減らします。
- 家庭用ルータの「DMZホスト」機能（特定の1台へ外部からの通信をほぼ無制限に転送する機能）は、ここで説明するDMZとは別物です。名前が同じでも、内部から分離して守る構成とは逆に近いので混同しないでください。

## 確認問題（SG試験対策）

### 問1

DMZについての説明として、次のうち、最も適切なものはどれか。

- ア. DMZは、社内の機密データベースを外部公開するために内部ネットワーク内へ直接配置する構成である。
- イ. DMZは、公開サーバを内部ネットワークから分離して配置し、侵入時の影響を内部に広げにくくするための中間領域である。
- ウ. DMZを設置すれば、ファイアウォールによる通信制御は不要になる。
- エ. DMZは、マルウェアを安全に実行して挙動分析するための隔離環境を指す。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

### 解説

- ア：不適切。機密データベースは内部ネットワークに置くもので、DMZは公開サーバを内部から分離するための構成です。
- イ：適切。公開サーバを中間領域に置き、内部への波及リスクを下げるのがDMZの役割です。
- ウ：不適切。DMZの効果は、ゾーン間の通信をファイアウォールで必要最小限に絞ることで得られます。
- エ：不適切。これはサンドボックスの説明で、DMZとは用途が異なります。

👉 判断ポイント
「公開が必要なサーバを内部から分離する構成か」でDMZを判断する。

</details>

### 問2（科目B形式）

ある企業は、公開Webサーバとメール中継サーバをDMZに、業務サーバと顧客データベースを内部ネットワークに配置している。ファイアウォールの設定を見直すに当たり、最も適切な対応はどれか。

- ア. 公開Webサーバから顧客データベースへの通信を、利便性のためにすべてのポートで許可する。
- イ. 外部から内部ネットワークへの新規通信は拒否したまま、DMZから内部への通信はメール中継など必要な宛先とポートだけに限定する。
- ウ. DMZに置いた公開Webサーバは侵害されないため、脆弱性対策や監視は省略する。
- エ. 顧客データベースをDMZへ移し、公開Webサーバと同じセグメントに置いて通信を単純化する。

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

### 解説

- ア：不適切。DMZから内部への広い許可は、公開Webサーバが侵害されたときに顧客データベースへの足がかりになります。
- イ：適切。原則拒否を維持し、DMZから内部への許可を必要最小限に絞ることが、被害の波及リスクを下げます。
- ウ：不適切。DMZは侵害を完全に防止する仕組みではないため、公開サーバの脆弱性対策や監視は必要です。
- エ：不適切。機密データである顧客データベースは内部ネットワークに置き、DMZには置きません。

👉 判断ポイント
配置（公開系はDMZ、機密データは内部）と通信（原則拒否、DMZから内部は必要最小限）の両方を見る。

</details>

## まとめ（試験直前用）

- DMZは、インターネットと内部ネットワークの間の中間領域で、公開サーバを内部から分離して置く構成
- 公開Web・メール中継・公開DNSはDMZ、業務サーバ・顧客データベース・内部DNSは内部ネットワーク
- ファイアウォール1台構成でも2台構成でもよく、2台は必須ではない
- 通信は原則拒否で必要最小限だけ許可。外部→内部は拒否、DMZ→内部は特に絞る。許可済み通信への応答と新規通信は区別する
- DMZは侵害を完全に防ぐのではなく、被害が内部へ波及するリスクを低減する。WAF・IDS・IPSなどと組み合わせる

## 公式情報・参考リンク

- [NIST SP 800-41 Rev.1, Guidelines on Firewalls and Firewall Policy](https://csrc.nist.gov/pubs/sp/800/41/r1/final)
  - Section 3.1とFigure 3-2で、ファイアウォールのDMZインターフェースに公開Webサーバやメールサーバを置く構成と、DMZと内部の間の通信もファイアウォールを通ってポリシーを適用できることを確認し、本文の構成図・1台構成と2台構成・配置の説明に反映しました。2009年9月発行のRev.1が、CSRCの掲載上は現行の最終版です（2002年の初版はRev.1に置き換え済み）。
- [NIST Glossary: demilitarized zone (DMZ)](https://csrc.nist.gov/glossary/term/demilitarized_zone)
  - DMZを内部と外部の間の境界セグメントとし、外部からの限定的なアクセスを許しながら内部ネットワークを遮るという定義を確認し、本文の定義・仕組みに反映しました。

{% include sg_article_footer.html %}
