---
layout: page
title: ルータ・ブリッジ・リピータ・ゲートウェイの違い【基本情報技術者試験】
description: ルータ、ブリッジ、リピータ、ゲートウェイを、OSI参照モデルの層と、信号・MACアドレス・IPアドレス・プロトコル変換の役割で切り分けます。ネットワーク接続装置を問う科目Aの選択肢で、何を見て中継する装置か判断できるように整理します。
permalink: /fe/router-bridge-repeater-gateway/
tags: [fe, fe-technology, network, osi-reference-model]
fe_section: テクノロジ系
fe_subsection: ネットワーク
fe_order: 10
date: 2026-07-18
last_modified_at: 2026-12-12
---

## まず結論

LAN間接続装置（ネットワーク接続装置）は、**どの層で動作し、何を見て中継するか**で切り分けます。

```text
信号を再生する
→ リピータ

MACアドレスで中継する
→ ブリッジ

IPアドレスで経路を選ぶ
→ ルータ

異なる通信方式を変換する
→ ゲートウェイ
```

基本情報技術者試験では、次の一文を覚えておくと判断しやすくなります。

> **信号はリピータ、MACはブリッジ、IPはルータ、方式変換はゲートウェイ。**

このページでは、**リピータ・ブリッジ・ルータに加えて、プロトコル変換を担うゲートウェイまで含めて比較**します。スイッチングハブを含め、OSI層・MAC・IPで整理したい場合は、[ルータ・リピータ・ブリッジ・スイッチングハブの違い](/fe/network-devices-router-repeater-bridge-switch/) を参照してください。

## 直感的な説明

4つの装置は、すべて何らかの形でネットワークをつなぎます。

ただし、同じ情報を見ているわけではありません。

```text
リピータ
→ 宛先を判断せず信号を再生する

ブリッジ
→ MACアドレスを見る

ルータ
→ IPアドレスを見る

ゲートウェイ
→ 通信方式やデータ形式の違いを見る
```

この違いを理解すると、「LAN同士を接続する装置」という似た表現が並んでも、選択肢を切り分けられます。

### 図で比較：装置が扱う情報

<div role="img" aria-label="リピータは信号を再生、ブリッジはMACアドレスでフレーム転送、ルータはIPアドレスでパケット転送、ゲートウェイは通信方式を変換する比較図" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:10px;margin:1rem 0;">
  <div style="border:1px solid currentColor;border-radius:8px;padding:12px;text-align:center;min-width:0;overflow-wrap:anywhere;">
    <div style="font-size:.9rem;">第1層：物理層</div>
    <div style="margin:8px 0;">弱い信号</div>
    <div aria-hidden="true">↓</div>
    <div style="border:1px solid currentColor;border-radius:6px;padding:8px;margin:5px 0;"><strong>リピータ</strong><div>信号を再生・整形</div></div>
    <div aria-hidden="true">↓</div>
    <div style="margin-top:8px;">再生した信号</div>
  </div>
  <div style="border:1px solid currentColor;border-radius:8px;padding:12px;text-align:center;min-width:0;overflow-wrap:anywhere;">
    <div style="font-size:.9rem;">第2層：データリンク層</div>
    <div style="margin:8px 0;">フレーム</div>
    <div aria-hidden="true">↓</div>
    <div style="border:1px solid currentColor;border-radius:6px;padding:8px;margin:5px 0;"><strong>ブリッジ</strong><div>宛先MACで判断</div></div>
    <div aria-hidden="true">↓</div>
    <div style="margin-top:8px;">必要な側へ転送</div>
  </div>
  <div style="border:1px solid currentColor;border-radius:8px;padding:12px;text-align:center;min-width:0;overflow-wrap:anywhere;">
    <div style="font-size:.9rem;">第3層：ネットワーク層</div>
    <div style="margin:8px 0;">パケット</div>
    <div aria-hidden="true">↓</div>
    <div style="border:1px solid currentColor;border-radius:6px;padding:8px;margin:5px 0;"><strong>ルータ</strong><div>宛先IPで経路選択</div></div>
    <div aria-hidden="true">↓</div>
    <div style="margin-top:8px;">次の経路へ転送</div>
  </div>
  <div style="border:1px solid currentColor;border-radius:8px;padding:12px;text-align:center;min-width:0;overflow-wrap:anywhere;">
    <div style="font-size:.9rem;">上位層も含む</div>
    <div style="margin:8px 0;">通信方式A</div>
    <div aria-hidden="true">↓</div>
    <div style="border:1px solid currentColor;border-radius:6px;padding:8px;margin:5px 0;"><strong>ゲートウェイ</strong><div>プロトコル・形式を変換</div></div>
    <div aria-hidden="true">↓</div>
    <div style="margin-top:8px;">通信方式B</div>
  </div>
</div>

**見るポイント：** 信号、フレーム、パケット、通信方式のどれを扱うかに注目します。

## 定義・仕組み

### リピータ

リピータは、OSI参照モデルの**物理層（第1層）**で動作します。

通信路を通るうちに弱くなった電気信号や光信号を再生・整形し、より遠くまで届けます。

```text
弱くなった信号
↓
再生・整形
↓
次の区間へ送る
```

リピータは、MACアドレスやIPアドレスを見て転送先を判断しません。

### ブリッジ

ブリッジは、OSI参照モデルの**データリンク層（第2層）**で動作します。

フレームに含まれるMACアドレスを確認し、どちら側のLANへ流すかを判断します。

```text
宛先MACアドレスを確認
↓
必要な側へフレームを転送
```

現在では、同じ考え方を多数のポートへ広げたL2スイッチが一般的です。

### ルータ

ルータは、OSI参照モデルの**ネットワーク層（第3層）**で動作します。

宛先IPアドレスとルーティングテーブルを確認し、パケットを次にどこへ送るか決めます。

```text
宛先IPアドレスを確認
↓
ルーティングテーブルを参照
↓
次の経路へ転送
```

ルータは、異なるネットワーク同士を接続します。

```text
192.168.1.0/24
        ↓
      ルータ
        ↓
192.168.2.0/24
```

IPアドレスの変換まで問われる場合は、[NATとは？プライベートIPアドレスをグローバルIPアドレスへ変換する仕組み](/fe/nat/)もあわせて確認すると理解しやすくなります。

### ゲートウェイ

ゲートウェイは、異なるプロトコルやデータ形式を変換し、通信できるようにする装置や機能です。

試験では、ネットワーク層より上位の層を含めたプロトコル変換を担う装置として整理されます。第1〜3層だけに限定されません。ただし、実際のゲートウェイが必ず7層すべてを変換するわけではなく、処理する層は機能によって異なります。

```text
異なる通信方式
↓
プロトコルやデータ形式を変換
↓
相互に通信できるようにする
```

ただし、実務では「デフォルトゲートウェイ」のように、外部ネットワークへの出口となるルータをゲートウェイと呼ぶこともあります。

## 科目Aでどう出る？

科目Aでは、装置とOSI参照モデルの層を対応させる問題が出ます。

### 4つの装置の比較

<table class="study-comparison study-comparison--stack" role="table" aria-label="4つのLAN間接続装置の比較">
  <thead role="rowgroup">
    <tr role="row">
      <th id="lan-device-compare-c0" scope="col" role="columnheader">装置</th>
      <th id="lan-device-compare-c1" scope="col" role="columnheader">主な層</th>
      <th id="lan-device-compare-c2" scope="col" role="columnheader">判断に使うもの・役割</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="lan-device-compare-r0" scope="row" role="rowheader" headers="lan-device-compare-c0">リピータ</th>
      <td role="cell" headers="lan-device-compare-r0 lan-device-compare-c1"><span class="study-comparison__label" aria-hidden="true">主な層</span>物理層</td>
      <td role="cell" headers="lan-device-compare-r0 lan-device-compare-c2"><span class="study-comparison__label" aria-hidden="true">判断に使うもの・役割</span>信号を再生する</td>
    </tr>
    <tr role="row">
      <th id="lan-device-compare-r1" scope="row" role="rowheader" headers="lan-device-compare-c0">ブリッジ</th>
      <td role="cell" headers="lan-device-compare-r1 lan-device-compare-c1"><span class="study-comparison__label" aria-hidden="true">主な層</span>データリンク層</td>
      <td role="cell" headers="lan-device-compare-r1 lan-device-compare-c2"><span class="study-comparison__label" aria-hidden="true">判断に使うもの・役割</span>MACアドレスで中継する</td>
    </tr>
    <tr role="row">
      <th id="lan-device-compare-r2" scope="row" role="rowheader" headers="lan-device-compare-c0">ルータ</th>
      <td role="cell" headers="lan-device-compare-r2 lan-device-compare-c1"><span class="study-comparison__label" aria-hidden="true">主な層</span>ネットワーク層</td>
      <td role="cell" headers="lan-device-compare-r2 lan-device-compare-c2"><span class="study-comparison__label" aria-hidden="true">判断に使うもの・役割</span>IPアドレスで経路を選ぶ</td>
    </tr>
    <tr role="row">
      <th id="lan-device-compare-r3" scope="row" role="rowheader" headers="lan-device-compare-c0">ゲートウェイ</th>
      <td role="cell" headers="lan-device-compare-r3 lan-device-compare-c1"><span class="study-comparison__label" aria-hidden="true">主な層</span>上位層を含む</td>
      <td role="cell" headers="lan-device-compare-r3 lan-device-compare-c2"><span class="study-comparison__label" aria-hidden="true">判断に使うもの・役割</span>プロトコルや形式を変換する</td>
    </tr>
  </tbody>
</table>

### 選択肢の読み方

```text
物理層で接続
→ リピータ

データリンク層で接続
→ ブリッジ

ネットワーク層で接続
→ ルータ

ネットワーク層より上位で接続
→ ゲートウェイ
```

層の名前を忘れた場合は、何を見ているかを考えます。

```text
信号
→ 第1層

MACアドレス
→ 第2層

IPアドレス
→ 第3層
```

### LAN同士を接続するルータ

問題文に「LAN同士を接続する装置」と書かれていても、すぐにルータとは決めません。

次のように、**異なるネットワーク間をIPアドレスで中継する**という説明があればルータです。

```text
異なるネットワーク
＋
IPアドレス
＋
経路選択
→ ルータ
```

ルータはネットワーク層でIPアドレスを使って中継するため、**下位層の伝送媒体やアクセス制御方式が異なるネットワーク同士でも接続できます**。

試験では、次のような表現が組み合わされていれば、ルータを考えます。

- 伝送媒体が異なる
- アクセス制御方式が異なる
- IPアドレスを識別する
- 転送経路を決定する

```text
下位層の方式が異なる
＋
IPアドレスで判断する
＋
経路を選ぶ
→ ルータ
```

「伝送媒体やアクセス制御方式が異なる」という言葉だけでゲートウェイと判断しないことがポイントです。**IPアドレスで経路を選ぶならルータ**、プロトコルやデータ形式そのものを変換するならゲートウェイです。

試験では、判断材料の**優先順位**まで決めておくと、ひっかけに強くなります。

```text
「異なる方式を接続する」
だけで決めない

IPアドレス
＋
転送経路を決める
→ ルータ

プロトコルやデータ形式そのものを変換する
→ ゲートウェイ
```

つまり、選択肢に「伝送媒体が異なる」「アクセス制御方式が異なる」と書かれていても、後半に**IPアドレス**や**経路選択**があれば、そちらをより強い判断材料として見ます。

### 触って覚える：LAN間接続装置の判断

説明に合う装置を選び、判断の理由を確認しましょう。

<div id="fe-lan-device-quiz" style="border:1px solid currentColor;border-radius:8px;padding:12px;margin:1rem 0;">
  <div data-quiz-ui hidden>
    <p data-progress></p>
    <p data-question tabindex="-1" style="font-weight:bold;"></p>
    <div data-options style="display:grid;gap:8px;"></div>
    <p data-feedback role="status" aria-live="polite" style="margin:12px 0;overflow-wrap:anywhere;"></p>
    <button type="button" data-next hidden style="min-height:44px;max-width:100%;white-space:normal;">次の問題</button>
    <button type="button" data-reset style="min-height:44px;max-width:100%;white-space:normal;">最初からやり直す</button>
  </div>
  <div data-fallback>
    <p>信号の減衰による伝送距離の制約を緩和する装置はどれでしょうか？</p>
    <details><summary>判断の理由を見る</summary><p>リピータです。物理層で信号を再生・整形し、次の区間へ伝えます。</p></details>
  </div>
</div>
<script>
(function () {
  const root = document.getElementById('fe-lan-device-quiz');
  if (!root) return;
  const get = name => root.querySelector('[data-' + name + ']');
  const names = ['リピータ', 'ブリッジ', 'ルータ', 'ゲートウェイ'];
  const questions = [
    ['同種の伝送区間をつなぎ、信号を再生して伝送距離を延ばす装置は？', 0, '物理層で信号を再生・整形します。宛先アドレスで判断しません。'],
    ['宛先MACアドレスを基に、LANセグメント間でフレームを転送する装置は？', 1, 'データリンク層でMACアドレスを使います。IPアドレスではありません。'],
    ['宛先IPアドレスを基に、異なるIPネットワークへの経路を選ぶ装置は？', 2, 'ネットワーク層でIPアドレスと経路表を使います。'],
    ['異なるプロトコルやデータ形式を変換し、相互通信を可能にする機能は？', 3, 'プロトコル変換を担うゲートウェイは第1〜3層だけに限定されません。'],
    ['OSIの第1層だけで動作し、MACアドレスもIPアドレスも参照しない代表的な装置は？', 0, 'リピータの判断材料は宛先ではなく、扱う対象が信号そのものであることです。']
  ];
  let index = 0, score = 0, answered = false;
  function render(focus) {
    answered = false;
    get('progress').textContent = (index + 1) + ' / ' + questions.length + '問　正解数：' + score;
    get('question').textContent = questions[index][0];
    get('feedback').textContent = '';
    get('options').textContent = '';
    get('next').hidden = true;
    names.forEach((name, i) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = name;
      button.style.cssText = 'min-height:44px;width:100%;white-space:normal;padding:8px;overflow-wrap:anywhere;text-align:left;';
      button.addEventListener('click', () => {
        if (answered) return;
        answered = true;
        const q = questions[index];
        const correct = i === q[1];
        if (correct) score++;
        Array.from(get('options').children).forEach((b, j) => {
          b.setAttribute('aria-disabled', 'true');
          if (j === q[1]) b.textContent += '（正解）';
          else if (j === i) b.textContent += '（選択・不正解）';
        });
        get('progress').textContent = (index + 1) + ' / ' + questions.length + '問　正解数：' + score;
        get('feedback').textContent = (correct ? '正解！ ' : '不正解。正解は' + names[q[1]] + 'です。 ') + q[2] + (index === questions.length - 1 ? ' 結果：' + score + ' / ' + questions.length + '問正解。' : '');
        get('next').hidden = index === questions.length - 1;
      });
      get('options').appendChild(button);
    });
    if (focus) get('question').focus();
  }
  get('next').addEventListener('click', () => { if (answered && index + 1 < questions.length) { index++; render(true); } });
  get('reset').addEventListener('click', () => { index = 0; score = 0; render(true); });
  render(false);
  get('quiz-ui').hidden = false;
  get('fallback').hidden = true;
})();
</script>

OSIの層そのものは[OSI基本参照モデル](/fe/osi-reference-model/)、アドレスの使い分けは[IPアドレスとMACアドレスの違い](/fe/ip-mac-address-routing/)で確認できます。

## どんな場面で使う？

### リピータを使う場面

通信距離が長く、信号が弱くなる場合に使います。

```text
遠距離伝送
→ 信号を再生して延長
```

### ブリッジを使う場面

LANを分割し、必要なフレームだけを反対側へ流したい場合に使います。

```text
MACアドレスで転送を制御
→ 不要なフレームの流入を減らす
```

### ルータを使う場面

社内LANとインターネット、または異なるIPネットワーク同士を接続する場合に使います。

```text
異なるIPネットワーク
→ 経路を選んで中継
```

### ゲートウェイを使う場面

通信方式やデータ形式が異なるシステム同士を連携させる場合に使います。

```text
方式A
↓ 変換
方式B
```

## よくある誤解・混同

### ブリッジとルータは同じ

誤りです。

どちらも中継しますが、使うアドレスと対象範囲が異なります。

```text
ブリッジ
→ MACアドレス
→ 第2層

ルータ
→ IPアドレス
→ 第3層
```

### ルータとゲートウェイは必ず別の装置

実務では、ルータをデフォルトゲートウェイと呼ぶことがあります。

ただし、試験で装置の機能を比較する場合は、次のように切り分けます。

```text
経路を選択する
→ ルータ

異なる方式を変換する
→ ゲートウェイ
```

### ブリッジとL2スイッチは全く別物

L2スイッチは、多数のポートを持つブリッジに近い装置です。

どちらもMACアドレスを学習し、必要なポートへフレームを転送します。

```text
ブリッジ
→ 少数のLANを中継

L2スイッチ
→ 多数の端末やLANを効率よく中継
```

### リピータは通信相手を選ぶ

誤りです。

リピータは信号を再生する装置であり、MACアドレスやIPアドレスを見て転送先を選びません。

### L3スイッチはブリッジと同じ

L3スイッチは、ネットワーク層の機能を持ち、IPアドレスを使って経路を選べます。

```text
L2スイッチ
→ MACアドレス

L3スイッチ
→ IPアドレス
```

名前に「スイッチ」とあっても、L2かL3かを確認します。

## まとめ（試験直前用）

- リピータは物理層で信号を再生する
- ブリッジはデータリンク層でMACアドレスを使う
- ルータはネットワーク層でIPアドレスを使う
- ルータは下位層の伝送媒体やアクセス制御方式が異なるネットワークも接続できる
- ゲートウェイは異なるプロトコルや形式を変換する
- MACならブリッジ、IPならルータ
- L2スイッチはブリッジに近い
- L3スイッチはルータに近い
- 実務のデフォルトゲートウェイはルータを指すことがある

> **信号はリピータ、MACはブリッジ、IPはルータ、方式変換はゲートウェイ。**

{% include fe_article_footer.html %}
