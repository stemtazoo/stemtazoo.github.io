---
layout: page
title: 逓減課金方式とは？使うほど単価が下がる料金体系【SG試験】
description: 逓減課金方式は、利用量や契約量が増えるほど単位当たりの料金が下がる料金体系です。固定料金、従量課金、段階課金との違いを押さえ、グラフや表から単価の変化を読み取り、SG試験で料金方式を判断するポイントを整理します。科目Aの用語理解と科目Bのケース判断で迷いやすい表現も確認します。
permalink: /sg/decreasing-rate-billing/
tags: [sg, sg-strategy, business_management, system_strategy]
last_modified_at: 2026-12-31
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/decreasing-rate-billing.png
  width: 1200
  height: 630
  alt: "逓減課金方式のグラフ。100回まで100円、100回超500回まで70円、500回超50円と追加分の単価が下がり、合計料金は増えるが傾きが小さくなる。"
---

## まず結論
- **逓減課金方式**とは、システムやサービスの**累積使用量が増えるほど、利用単位当たりの料金が安くなる課金方式**です。
- SG試験対策では、料金表や累計課金額のグラフから、**追加分の単価が下がり、合計料金の増え方がゆるやかになるか**を判断することが大切です。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/decreasing-rate-billing.png" width="1200" height="630" alt="逓減課金方式のグラフ。100回まで100円、100回超500回まで70円、500回超50円と追加分の単価が下がり、合計料金は増えるが傾きが小さくなる。" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 直感的な説明
逓減課金方式は、まとめ買いに近い考え方です。

たとえば、サービスを少しだけ使う場合は1回あたりの料金が高く、たくさん使うようになると1回あたりの料金が安くなります。

イメージとしては、次のような料金体系です。

| 累積使用量の範囲 | 追加分の単価 |
|---:|---:|
| 100回まで | 100円 |
| 100回を超えて500回まで | 70円 |
| 500回を超えた分 | 50円 |

ポイントは、**使えば使うほど合計料金が下がるわけではない**ことです。

合計料金は基本的に増えていきます。  
ただし、使用量が増えるほど、**追加で使った分の単価が安くなる**のが逓減課金方式です。

### 逓減課金方式の計算例

この料金表では区間ごとの追加分に単価を適用します。500回を超えても、それ以前の利用分まで50円で計算し直すわけではありません。基本料金はないものとします。

- **100回利用：10,000円**（100回 × 100円）
- **500回利用：38,000円**（10,000円 ＋ 400回 × 70円）
- **600回利用：43,000円**（38,000円 ＋ 100回 × 50円）
- **900回利用：58,000円**（38,000円 ＋ 400回 × 50円）

100回増やしたときの追加料金は、最初の区間では10,000円、次の区間では7,000円、500回を超えた区間では5,000円です。合計金額は増えますが、同じ100回を追加したときの増加額は小さくなります。

## 定義・仕組み
逓減課金方式では、利用量に応じて料金単価を段階的に下げます。

基本の見方は、次のとおりです。

- 使用量が少ない範囲では、単価が高い
- 使用量が増えると、単価が下がる
- 合計料金は増えるが、増え方はゆるやかになる

### 逓減課金方式のグラフの読み方

横軸は使用量（回）、縦軸は累計課金額（円）です。冒頭のグラフの**傾き＝その区間の追加分の単価（円／回）**を表します。

- 0～100回：傾きは100円／回。
- 100回超～500回：傾きは70円／回。
- 500回超：傾きは50円／回。

100回・500回の境界で傾きが変わりますが、累計課金額は連続して増加します。追加分の単価が正なら右下がりにも横ばいにもなりません。上限料金などで追加分が無料になる場合は、そこから横ばいになります。

SG試験の関連分野では、情報セキュリティだけでなく、経営管理・システム戦略・システム企画などの知識も出題範囲に含まれます。IPAの情報セキュリティマネジメント試験の出題内容でも、関連分野としてストラテジが示されています。詳しくは [IPA 情報セキュリティマネジメント試験 出題内容](https://www.ipa.go.jp/shiken/kubun/sg/outline.html) を確認できます。

[IPA 令和2年度秋期 応用情報技術者試験 午前 問55](https://www.ipa.go.jp/shiken/mondai-kaiotu/gmcbt8000000d05l-att/2020r02o_ap_am_qs.pdf#page=30) では、累計課金額と使用量のグラフから料金方式を判断する問題が出題されています。SGの学習でも、累計額と追加単価を区別する練習になります（応用情報技術者試験の過去問です）。

逓減課金方式は、セキュリティ技術そのものではありません。  
ただし、クラウドサービス、外部サービス、システム利用料などの費用を判断する場面で出てくる可能性があります。

## どんな場面で使う？
逓減課金方式は、利用量が多いほど単価を下げたいサービスで使われます。

たとえば、次のような場面です。

- クラウドサービスの利用料金
- APIの利用回数に応じた料金
- データ通信量に応じた料金
- 外部サービスの月間利用量に応じた料金
- 大量利用する企業向けの割引料金

利用者側から見ると、追加分の単価が下がるため、大量利用時の追加費用を抑えられます。ただし、必要のない利用を増やせば合計料金は増えるので、契約時には予想利用量で総額を比較します。

一方で、選択肢では次のような表現に注意します。

- 「使用量が増えるほど合計料金が下がる」
- 「一定額で使い放題になる」
- 「使用量に関係なく料金が固定される」

これらは逓減課金方式とは限りません。

逓減課金方式で下がるのは、主に**単位当たりの料金**です。  
合計料金が必ず下がるわけではありません。

## よくある誤解・混同
逓減課金方式でよく混同しやすいのは、次の料金体系です。

逓減課金方式は、使用量に応じて料金が決まる**従量課金方式の一種**です。従量課金方式が必ず単価一定というわけではありません。以下では、単価一定の場合を基準に四つの料金体系を比較します。

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:12px;margin:12px 0 20px;">
  <figure style="margin:0;min-width:0;padding:8px;border:1px solid currentColor;border-radius:6px;">
    <figcaption style="font-weight:bold;">逓減課金</figcaption>
    <svg viewBox="0 0 210 135" role="img" aria-label="逓減課金：右上がり・傾きが小さくなる" style="display:block;width:100%;height:auto;max-width:260px;margin:4px auto;" xmlns="http://www.w3.org/2000/svg">
      <path d="M30 8 V105 H198" fill="none" stroke="currentColor" stroke-width="1.3"/>
      <text x="3" y="9" font-size="12" fill="currentColor">料金</text>
      <text x="23" y="120" font-size="11" fill="currentColor">0</text>
      <text x="145" y="127" font-size="12" fill="currentColor">使用量</text>
      <path d="M30 105 L62 58 L110 32 L190 12" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
    </svg>
    <p style="margin:0;">右上がり・傾きが小さくなる</p>
  </figure>
  <figure style="margin:0;min-width:0;padding:8px;border:1px solid currentColor;border-radius:6px;">
    <figcaption style="font-weight:bold;">定額課金</figcaption>
    <svg viewBox="0 0 210 135" role="img" aria-label="定額課金：使用量に関係なく固定" style="display:block;width:100%;height:auto;max-width:260px;margin:4px auto;" xmlns="http://www.w3.org/2000/svg">
      <path d="M30 8 V105 H198" fill="none" stroke="currentColor" stroke-width="1.3"/>
      <text x="3" y="9" font-size="12" fill="currentColor">料金</text>
      <text x="23" y="120" font-size="11" fill="currentColor">0</text>
      <text x="145" y="127" font-size="12" fill="currentColor">使用量</text>
      <path d="M30 51 H190" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
    </svg>
    <p style="margin:0;">使用量に関係なく固定</p>
  </figure>
  <figure style="margin:0;min-width:0;padding:8px;border:1px solid currentColor;border-radius:6px;">
    <figcaption style="font-weight:bold;">単価一定の従量課金</figcaption>
    <svg viewBox="0 0 210 135" role="img" aria-label="単価一定の従量課金：右上がり・傾きが一定" style="display:block;width:100%;height:auto;max-width:260px;margin:4px auto;" xmlns="http://www.w3.org/2000/svg">
      <path d="M30 8 V105 H198" fill="none" stroke="currentColor" stroke-width="1.3"/>
      <text x="3" y="9" font-size="12" fill="currentColor">料金</text>
      <text x="23" y="120" font-size="11" fill="currentColor">0</text>
      <text x="145" y="127" font-size="12" fill="currentColor">使用量</text>
      <path d="M30 105 L190 12" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
    </svg>
    <p style="margin:0;">右上がり・傾きが一定</p>
  </figure>
  <figure style="margin:0;min-width:0;padding:8px;border:1px solid currentColor;border-radius:6px;">
    <figcaption style="font-weight:bold;">逓増課金</figcaption>
    <svg viewBox="0 0 210 135" role="img" aria-label="逓増課金：右上がり・傾きが大きくなる" style="display:block;width:100%;height:auto;max-width:260px;margin:4px auto;" xmlns="http://www.w3.org/2000/svg">
      <path d="M30 8 V105 H198" fill="none" stroke="currentColor" stroke-width="1.3"/>
      <text x="3" y="9" font-size="12" fill="currentColor">料金</text>
      <text x="23" y="120" font-size="11" fill="currentColor">0</text>
      <text x="145" y="127" font-size="12" fill="currentColor">使用量</text>
      <path d="M30 105 L90 86 L140 55 L190 12" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
    </svg>
    <p style="margin:0;">右上がり・傾きが大きくなる</p>
  </figure>
</div>

各グラフの縦軸は累計料金、横軸は使用量です。グラフは形状の比較用で、先ほどの料金表の金額を示したものではありません。定額課金と、一定額に達するまでは従量課金となる上限付き料金は区別しましょう。

SG試験では、**「逓減」＝合計金額が減る**と考えると引っかかりやすいです。

正しくは、**使用量が増えるほど、追加利用分の単価が下がる**という理解です。

選択肢では、次のように切り分けます。

- **単価が下がる** → 逓減課金方式
- **料金が固定** → 定額課金方式
- **追加分の単価が一定** → 単価一定の従量課金方式
- **単価が上がる** → 逓増課金方式

特に、グラフ問題では「合計料金の線が下がるか」ではなく、**傾きがだんだん小さくなるか**を見ると判断しやすくなります。

## 確認問題（SG試験対策）

ある外部サービスは、利用開始から100回ごとの追加料金が次のようになる。基本料金や上限料金はない。逓減課金方式に該当する料金設定はどれか。

- ア. 1～100回：5,000円、101～200回：5,000円、201～300回：5,000円
- イ. 1～100回：8,000円、101～200回：6,000円、201～300回：4,000円
- ウ. 1～100回：4,000円、101～200回：6,000円、201～300回：8,000円
- エ. 1～100回：8,000円、101～200回：0円、201～300回：8,000円

<details markdown="1">
<summary>▶ クリックして答えと解説を見る（ここを開く）</summary>

**正解：イ**

### 解説

- ア：不適切。追加100回ごとの料金が同じため、傾きは一定。
- イ：適切。追加100回ごとの料金が8,000円、6,000円、4,000円へ下がり、累計料金は8,000円、14,000円、18,000円へ増える。
- ウ：不適切。追加100回ごとの料金が上がる逓増課金方式。
- エ：不適切。途中で無料になる区間があるが、その後は追加分の単価が再び上がるため、段階的に単価が下がる方式ではない。

👉 判断ポイント  
同じ使用量を追加したときの増加額を比べる。増加額が小さくなるのが逓減課金方式。

</details>

## まとめ（試験直前用）
- 逓減課金方式は、**使うほど単位当たりの料金が下がる方式**。
- 合計料金が下がるのではなく、**料金の増え方がゆるやかになる**と考える。
- 定額課金方式は、使用量に関係なく料金が一定。
- 従量課金方式のうち単価一定ならグラフは直線、逓減課金なら傾きが小さくなる。
- 選択肢では、**単価・合計料金・料金固定**のどれを説明しているかで切り分ける。

{% include sg_article_footer.html %}
