---
layout: page
title: ASPとは？SaaSとの違いと提供サービスの切り分け【基本情報技術者試験】
description: ASPを「業務用アプリケーションをネットワーク経由で提供する事業者・サービス形態」として整理し、SaaS、ホスティング、ハウジング、アウトソーシングとの違いを、何を提供しているかという判断軸で解説します。
permalink: /fe/asp/
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/asp.png
  width: 1200
  height: 630
  alt: "利用者がネットワーク経由で提供者のサーバ上にある業務用アプリケーションの機能を利用するASPの仕組み。"
tags: [fe, fe-strategy, system-strategy, cloud]
fe_section: ストラテジ系
fe_subsection: システム戦略
fe_order: 50
date: 2026-07-28
last_modified_at: 2027-01-02
---

## まず結論

**ASP（Application Service Provider）は、業務用アプリケーションをネットワーク経由で利用者に提供する事業者、またはそのサービス形態です。**

<picture>
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/asp.png"
       width="1200" height="630"
       alt="利用者がネットワーク経由で提供者のサーバ上にある業務用アプリケーションの機能を利用するASPの仕組み。"
       loading="lazy" decoding="async"
       style="display:block;width:100%;max-width:100%;height:auto;">
</picture>

基本情報技術者試験では、次の判断軸を先に覚えると選択肢を切りやすくなります。

```text
施設を貸す
→ ハウジング

サーバを貸す
→ ホスティング

アプリケーションを使わせる
→ ASP・SaaS

業務そのものを任せる
→ アウトソーシング
```

ASPとSaaSは非常によく似ています。試験では、どちらも **「アプリケーションをネットワーク経由で提供する」** という共通点を押さえることが重要です。

## 直感的な説明

ASPは、ソフトウェアを利用者のパソコンへ個別にインストールして販売するのではなく、提供者側のサーバで動かし、利用者がネットワーク経由で使えるようにする仕組みです。

たとえば、会社が給与計算システムを利用する場合を考えます。

- 自社のパソコンへソフトを導入する → ソフトウェアを購入して使う形
- 提供者のサーバにある給与計算機能を使う → ASPやSaaSの形

大切なのは、利用者が借りているのがサーバそのものではなく、**サーバ上で動くアプリケーションの機能**だという点です。

### 何を提供するサービスか、図で見分ける

<div class="fe-asp-offer-grid" aria-label="ハウジングは場所、ホスティングはサーバ、ASPはアプリ、アウトソーシングは業務を提供する">
  <div><span>施設・場所</span><strong>ハウジング</strong></div>
  <div><span>サーバ</span><strong>ホスティング</strong></div>
  <div><span>アプリケーション</span><strong>ASP</strong></div>
  <div><span>業務そのもの</span><strong>アウトソーシング</strong></div>
</div>

特に混同しやすいのは、ハウジングとホスティングです。

<div class="fe-asp-owner-grid">
  <div><strong>ハウジング</strong><span>自社のサーバを<br>事業者の施設に置く</span></div>
  <div><strong>ホスティング</strong><span>事業者のサーバを<br>利用者が借りる</span></div>
</div>

**「場所を借りるか、サーバを借りるか」**まで確認すると選びやすくなります。

## 定義・仕組み

ASPは、Application Service Provider の略です。本記事で扱うASPはこの意味です。なお、ASPには、広告主とアフィリエイターを仲介する Affiliate Service Provider や、Webアプリケーション開発技術の Active Server Pages など、別の意味もあります。基本情報技術者試験で「業務用アプリケーションの提供」と結び付く場合は、Application Service Provider を指します。

一般には、提供者が用意した業務用アプリケーションを、インターネットなどのネットワークを通して複数の利用者に提供する事業者、またはその提供形態を指します。

利用者は、次のような機能をネットワーク経由で利用します。

- 会計
- 給与計算
- 販売管理
- 顧客管理
- グループウェア

提供者側では、アプリケーションを動かすためのサーバやソフトウェアを管理します。利用者側は、自社でサーバやアプリケーション環境を一から構築する負担を減らせます。

### 何を提供するかで比較する

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row">
      <th id="fe-asp-service-c1" scope="col" role="columnheader">用語</th>
      <th id="fe-asp-service-c2" scope="col" role="columnheader">主に提供・委託するもの</th>
      <th id="fe-asp-service-c3" scope="col" role="columnheader">判断の目印</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="fe-asp-service-r1" scope="row" role="rowheader" headers="fe-asp-service-c1">ハウジング</th>
      <td headers="fe-asp-service-r1 fe-asp-service-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">主に提供・委託するもの</span>サーバを設置する施設</td>
      <td headers="fe-asp-service-r1 fe-asp-service-c3" role="cell"><span class="study-comparison__label" aria-hidden="true">判断の目印</span>高速回線、電源、空調、耐震設備</td>
    </tr>
    <tr role="row">
      <th id="fe-asp-service-r2" scope="row" role="rowheader" headers="fe-asp-service-c1">ホスティング</th>
      <td headers="fe-asp-service-r2 fe-asp-service-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">主に提供・委託するもの</span>サーバ資源</td>
      <td headers="fe-asp-service-r2 fe-asp-service-c3" role="cell"><span class="study-comparison__label" aria-hidden="true">判断の目印</span>サーバの一部や処理能力を借りる</td>
    </tr>
    <tr role="row">
      <th id="fe-asp-service-r3" scope="row" role="rowheader" headers="fe-asp-service-c1">ASP</th>
      <td headers="fe-asp-service-r3 fe-asp-service-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">主に提供・委託するもの</span>業務用アプリケーション</td>
      <td headers="fe-asp-service-r3 fe-asp-service-c3" role="cell"><span class="study-comparison__label" aria-hidden="true">判断の目印</span>アプリケーションをネット経由で提供</td>
    </tr>
    <tr role="row">
      <th id="fe-asp-service-r4" scope="row" role="rowheader" headers="fe-asp-service-c1">SaaS</th>
      <td headers="fe-asp-service-r4 fe-asp-service-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">主に提供・委託するもの</span>完成したソフトウェア機能</td>
      <td headers="fe-asp-service-r4 fe-asp-service-c3" role="cell"><span class="study-comparison__label" aria-hidden="true">判断の目印</span>クラウド上のアプリをサービスとして利用</td>
    </tr>
    <tr role="row">
      <th id="fe-asp-service-r5" scope="row" role="rowheader" headers="fe-asp-service-c1">アウトソーシング</th>
      <td headers="fe-asp-service-r5 fe-asp-service-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">主に提供・委託するもの</span>業務そのもの</td>
      <td headers="fe-asp-service-r5 fe-asp-service-c3" role="cell"><span class="study-comparison__label" aria-hidden="true">判断の目印</span>総務、人事、経理などを外部へ委託</td>
    </tr>
    <tr role="row">
      <th id="fe-asp-service-r6" scope="row" role="rowheader" headers="fe-asp-service-c1">ISP</th>
      <td headers="fe-asp-service-r6 fe-asp-service-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">主に提供・委託するもの</span>インターネットへの接続サービス</td>
      <td headers="fe-asp-service-r6 fe-asp-service-c3" role="cell"><span class="study-comparison__label" aria-hidden="true">判断の目印</span>主にインターネット接続のための回線や接続環境を提供</td>
    </tr>
  </tbody>
</table>

ISP（Internet Service Provider）はインターネットへ接続するためのサービスを提供します。これに対してASPは、接続そのものではなく、接続先で使える業務用アプリケーションの機能を提供します。

また、クラウドは、ネットワーク経由でサーバやソフトウェアなどのIT資源を利用する広い考え方です。ASPやSaaSはその利用形態の一つとして語られることがありますが、「クラウド」と「ASP」は同じ階層で並ぶサービス分類ではありません。試験では、提供されるものが接続か、サーバか、アプリケーションか、業務そのものかを確認します。

現行の[IPA基本情報技術者試験シラバス Ver.9.2](https://www.ipa.go.jp/shiken/syllabus/omgdg50000005kpe-att/syllabus_fe_ver9_2.pdf)では、ASPは大分類7「システム戦略」・中分類17「システム戦略」の「3. ソリューションビジネス」のうち「（2）ソリューションサービスの種類」の用語例に、クラウドサービス、アウトソーシングサービス、ホスティングサービス、ハウジングサービスなどと並んで挙げられています。つまり、ASP単独の定義だけでなく、代表的なサービスの種類と特徴を見分けることが求められます。

なお、2027年度以降を想定した[シラバス（案）Ver.2.0.2](https://www.ipa.go.jp/shiken/syllabus/dbu78f000000603k-att/syllabus_fe_ver2_0_2.pdf)では、ASP（Application Service Provider）は大分類4「デジタル技術」・中分類15「クラウド」の用語例に挙げられています。ただし、これは公表時点の検討状況に基づく案で、変更される可能性があります。現行試験の学習では、まず現行シラバスVer.9.2の位置づけを基準にしてください。公式の出題範囲は、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)からも確認できます。

## 科目Aでどう出る？

科目Aでは、説明文を読んで該当するサービスを選ぶ問題として出題されます。

### ASPを選ぶ目印

次のような表現があれば、ASPを疑います。

- 業務用アプリケーションを提供する
- ネットワーク経由で複数の顧客が利用する
- 利用者ごとにソフトウェアを導入しない
- 提供者のサーバ上でアプリケーションが動く

特に、次の判断が重要です。

```text
サーバを借りる
→ ホスティング

サーバ上のアプリを使う
→ ASP
```

サーバという言葉が含まれていても、問題文の中心が **サーバ資源の貸出し**なのか、**アプリケーション機能の提供**なのかを確認します。

### 選択肢を切る判断表

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row">
      <th id="fe-asp-judgment-c1" scope="col" role="columnheader">問題文の表現</th>
      <th id="fe-asp-judgment-c2" scope="col" role="columnheader">該当しやすい用語</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="fe-asp-judgment-r1" scope="row" role="rowheader" headers="fe-asp-judgment-c1">高速回線や耐震設備が整った施設を提供</th>
      <td headers="fe-asp-judgment-r1 fe-asp-judgment-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">該当しやすい用語</span>ハウジング</td>
    </tr>
    <tr role="row">
      <th id="fe-asp-judgment-r2" scope="row" role="rowheader" headers="fe-asp-judgment-c1">サーバの一部を顧客に貸し出す</th>
      <td headers="fe-asp-judgment-r2 fe-asp-judgment-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">該当しやすい用語</span>ホスティング</td>
    </tr>
    <tr role="row">
      <th id="fe-asp-judgment-r3" scope="row" role="rowheader" headers="fe-asp-judgment-c1">業務用アプリケーションをネット経由で提供</th>
      <td headers="fe-asp-judgment-r3 fe-asp-judgment-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">該当しやすい用語</span>ASP・SaaS</td>
    </tr>
    <tr role="row">
      <th id="fe-asp-judgment-r4" scope="row" role="rowheader" headers="fe-asp-judgment-c1">総務、人事、経理などを外部事業者へ委託</th>
      <td headers="fe-asp-judgment-r4 fe-asp-judgment-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">該当しやすい用語</span>アウトソーシング</td>
    </tr>
    <tr role="row">
      <th id="fe-asp-judgment-r5" scope="row" role="rowheader" headers="fe-asp-judgment-c1">インターネットへの接続サービスを提供</th>
      <td headers="fe-asp-judgment-r5 fe-asp-judgment-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">該当しやすい用語</span>ISP</td>
    </tr>
  </tbody>
</table>

## どんな場面で使う？

ASPは、自社で業務システムを一から構築・運用する負担を減らしたい場面で利用されます。

```text
自社でサーバを用意する
アプリケーションを導入する
保守や更新を行う
```

これらをすべて自社で行う代わりに、提供者が用意したアプリケーションを利用します。

利用者には、次のような利点があります。

- 初期導入の負担を抑えやすい
- サーバやアプリケーションの保守を減らせる
- ネットワークにつながる環境から利用しやすい
- 料金体系はサービスによって異なり、月額固定料金、利用者数に応じた料金、利用量に応じた従量課金などがある

一方で、次のような点も確認する必要があります。すべてのASPサービスに当てはまるわけではなく、契約条件や利用規模によって変わります。

- ネットワークや提供者側の障害が起きると、アプリケーションを利用できなくなる場合がある
- 標準機能が中心のサービスでは、自社の業務に合わせたカスタマイズが限られる場合がある
- 機能、料金、サービス終了など、提供者の方針に依存する
- 利用者数や利用量が多い場合など、条件によっては長期的には自社運用より高額になる可能性もある
- 可用性、セキュリティ、データの取扱い、サービス終了時の移行方法を確認する必要がある

## よくある誤解・混同

### ASPとSaaSの違い

ASPとSaaSは、どちらもアプリケーションをネットワーク経由で提供するため、試験でも混同しやすい用語です。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row">
      <th id="fe-asp-saas-c1" scope="col" role="columnheader">視点</th>
      <th id="fe-asp-saas-c2" scope="col" role="columnheader">ASP</th>
      <th id="fe-asp-saas-c3" scope="col" role="columnheader">SaaS</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="fe-asp-saas-r1" scope="row" role="rowheader" headers="fe-asp-saas-c1">主な意味</th>
      <td headers="fe-asp-saas-r1 fe-asp-saas-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">ASP</span>アプリケーションを提供する事業者・サービス形態</td>
      <td headers="fe-asp-saas-r1 fe-asp-saas-c3" role="cell"><span class="study-comparison__label" aria-hidden="true">SaaS</span>ソフトウェアをサービスとして利用するクラウドの提供形態</td>
    </tr>
    <tr role="row">
      <th id="fe-asp-saas-r2" scope="row" role="rowheader" headers="fe-asp-saas-c1">共通点</th>
      <td headers="fe-asp-saas-r2 fe-asp-saas-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">ASP</span>提供者側のアプリケーションをネットワーク経由で使う</td>
      <td headers="fe-asp-saas-r2 fe-asp-saas-c3" role="cell"><span class="study-comparison__label" aria-hidden="true">SaaS</span>提供者側のアプリケーションをネットワーク経由で使う</td>
    </tr>
    <tr role="row">
      <th id="fe-asp-saas-r3" scope="row" role="rowheader" headers="fe-asp-saas-c1">試験での見方</th>
      <td headers="fe-asp-saas-r3 fe-asp-saas-c2" role="cell"><span class="study-comparison__label" aria-hidden="true">ASP</span>従来から使われてきた呼び方として出ることがある</td>
      <td headers="fe-asp-saas-r3 fe-asp-saas-c3" role="cell"><span class="study-comparison__label" aria-hidden="true">SaaS</span>SaaS・PaaS・IaaSの分類として出ることが多い</td>
    </tr>
  </tbody>
</table>

狭い意味では、従来のASPは顧客ごとに専用環境を用意したり、個別にカスタマイズしたりする場合がありました。一方、SaaSは標準化した一つのサービスを多くの利用者が共有する形が中心です。

ただし、顧客ごとに環境を分けるシングルテナントか、複数の顧客で基盤を共有するマルチテナントかは、ASPとSaaSを分ける絶対的な基準ではありません。提供形態はサービスごとに異なります。

実際、総務省の[クラウドサービス提供における情報セキュリティ対策ガイドライン（第3版）](https://www.soumu.go.jp/main_content/000771515.pdf)（2021年9月）の用語集「ASP」の項では、「本ガイドラインでは、SaaSと同定義とする」と定め、ASPとSaaSを同じ意味として扱っています。これはそのガイドライン内での定義であり、あらゆる場面で両者が完全に同一だという絶対的な定義ではありませんが、共通点を優先して理解する根拠になります。

実際のサービスや試験問題では境界がはっきりしないこともあります。まずは次の共通点を優先して覚えます。

**ASP・SaaS** → アプリケーションの機能をネットワーク経由で利用する

SaaS・PaaS・IaaSの管理範囲を詳しく整理したい場合は、[SaaSとは？PaaS・IaaSとの違いとクラウドサービスの切り分け](/fe/saas-paas-iaas/)も確認してください。

### ASPとホスティングは同じではない

ホスティングでは、利用者が使うのはサーバ資源です。

ASPでは、利用者が使うのはサーバ上のアプリケーション機能です。

```text
箱を借りる
→ ホスティング

箱の中で動く機能を使う
→ ASP
```

### ASPとアウトソーシングは同じではない

ASPはアプリケーションの提供です。

アウトソーシングは、総務、人事、経理、給与計算などの業務そのものを外部へ任せることです。

似た外部サービスをまとめて比較したい場合は、[BPO・SaaS・ホスティングの違いとは？](/fe/bpo-saas-hosting-comparison/)も役立ちます。

## 確認問題

### 問1

ある会社は、自社で給与計算ソフトウェアを導入せず、事業者のサーバ上で動く給与計算アプリケーションの機能を、インターネット経由で月額料金を支払って利用することにした。この利用形態として、最も適切なものはどれか。

- ア：事業者の施設に自社のサーバを設置するハウジング
- イ：事業者のサーバ資源を借りて自社でアプリケーションを運用するホスティング
- ウ：事業者が提供する業務用アプリケーションの機能を利用するASP
- エ：インターネットへの接続サービスを利用するISP

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

- ア：ハウジングは、サーバを設置する施設や場所を借りる形態です。この会社は自社サーバを設置していないため、適切ではありません。
- イ：ホスティングは、サーバ資源を借りる形態です。この会社が利用しているのはサーバそのものではなく、給与計算アプリケーションの機能であるため、適切ではありません。
- ウ：ASPは、事業者が提供する業務用アプリケーションの機能をネットワーク経由で利用する形態です。給与計算機能を利用するこの状況に当てはまります。
- エ：ISPは、インターネットへの接続サービスを提供します。接続だけでなく給与計算アプリケーションの機能まで利用しているため、適切ではありません。

</details>

### 問2

ある会社は、従業員の給与計算について、計算処理や明細の作成といった業務そのものを外部事業者に委託し、自社の担当者は結果の確認だけを行うことにした。この形態として、最も適切なものはどれか。

- ア：外部事業者の給与計算アプリケーションを自社の担当者が操作して使うASP
- イ：給与計算業務そのものを外部事業者に任せるアウトソーシング
- ウ：外部事業者のサーバ資源を借りて給与計算システムを自社で運用するホスティング
- エ：外部事業者の施設に自社の給与計算サーバを設置するハウジング

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：イ**

- ア：この選択肢では、外部事業者のアプリケーションを自社の担当者が使います。給与計算業務そのものを委託する場合とは異なります。
- イ：アウトソーシングは、業務そのものを外部事業者に委託する形態です。給与計算の処理や明細作成まで任せているため、当てはまります。
- ウ：ホスティングは、サーバ資源を借りてシステムを自社で運用する形態です。業務そのものの委託ではありません。
- エ：ハウジングは、サーバを設置する施設を借りる形態です。給与計算業務の委託とは異なります。

</details>

## まとめ（試験直前用）

- ASPは、業務用アプリケーションをネットワーク経由で提供する事業者・サービス形態
- 施設を貸すならハウジング、サーバを貸すならホスティング
- アプリケーションを使わせるならASP・SaaS
- 業務そのものを任せるならアウトソーシング
- ASPとSaaSは、ネット経由でアプリを使う点が共通
- SaaSはクラウドの提供形態として、PaaS・IaaSとの比較で問われやすい
- ISPはインターネットへの接続、クラウドはネットワーク経由でIT資源を使う広い考え方

<style>
.fe-asp-offer-grid,.fe-asp-owner-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.7rem;max-width:640px;margin:1.1rem auto}
.fe-asp-offer-grid>div,.fe-asp-owner-grid>div{border:1px solid #b9c8ce;border-radius:10px;padding:.85rem 1rem;background:#f5f8f8;color:#1a1a1a;text-align:center}
.fe-asp-offer-grid span,.fe-asp-offer-grid strong,.fe-asp-owner-grid strong,.fe-asp-owner-grid span{display:block}
.fe-asp-offer-grid span{font-size:.9em;margin-bottom:.2rem}
.fe-asp-owner-grid span{margin-top:.45rem;font-size:.92em}
@media(max-width:520px){.fe-asp-offer-grid,.fe-asp-owner-grid{grid-template-columns:1fr}}
</style>

{% include fe_article_footer.html %}
