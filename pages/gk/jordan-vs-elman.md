---
layout: page
title: ジョルダンネットワークとElmanネットワークの違いとは？【RNN比較｜G検定対策】
description: "JordanとElmanを、構造図の帰還する矢印の出発点から判別する比較です。outputからStateへ戻るか、hiddenをContextへコピーするかを横並びにし、「過去を記憶する」「Contextがある」だけでは区別できない理由を確認します。"
permalink: /gk/jordan-vs-elman/
tags: [gk, neural_network, rnn]
gk_section: ディープラーニングの要素技術/リカレントニューラルネットワーク (RNN)
gk_order: 13
last_modified_at: 2026-12-23
---

## まず結論

**ジョルダンネットワーク（Jordan Network）は出力層の情報を、エルマンネットワーク（Elman Network）は隠れ層の情報を次時刻の計算に戻す**初期RNNです。2つを見分けるときは、**次時刻へ戻る矢印がどこから出ているか**を確認します。

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row">
      <th id="jve-summary-c1" scope="col" role="columnheader">帰還の出発点</th>
      <th id="jve-summary-c2" scope="col" role="columnheader">モデル</th>
      <th id="jve-summary-c3" scope="col" role="columnheader">次へ渡す場所</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="jve-summary-r1" scope="row" role="rowheader" headers="jve-summary-c1">出力側（output）</th>
      <td role="cell" headers="jve-summary-r1 jve-summary-c2"><span class="study-comparison__label" aria-hidden="true">モデル</span>Jordan</td>
      <td role="cell" headers="jve-summary-r1 jve-summary-c3"><span class="study-comparison__label" aria-hidden="true">次へ渡す場所</span>State Unit</td>
    </tr>
    <tr role="row">
      <th id="jve-summary-r2" scope="row" role="rowheader" headers="jve-summary-c1">隠れ層（hidden）</th>
      <td role="cell" headers="jve-summary-r2 jve-summary-c2"><span class="study-comparison__label" aria-hidden="true">モデル</span>Elman</td>
      <td role="cell" headers="jve-summary-r2 jve-summary-c3"><span class="study-comparison__label" aria-hidden="true">次へ渡す場所</span>Context Unit</td>
    </tr>
  </tbody>
</table>

このページは、構造図や説明文から2つを判別するための比較です。時刻ごとの処理は[Jordanの状態更新](/gk/jordan-network/)・[ElmanのContext更新](/gk/elman-network/)で追えます。

## 直感的な説明

「前回の出力を手掛かりにする」のがJordan、「前回の内部表現を手掛かりにする」のがElmanです。どちらにも記憶があるという共通点だけでは見分けられません。

## 定義・仕組み

JordanとElmanの構造を同じ配置で比べると、帰還の出発点の違いが分かります。

<figure style="margin:16px 0 20px;">
  <div style="display:flex;flex-wrap:wrap;gap:12px;align-items:flex-start;">
  <div style="flex:1 1 280px;min-width:0;max-width:360px;">
    <div style="font-weight:700;margin-bottom:6px;">Jordan：出力層から帰還</div>
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 232" width="300" height="232" role="img" aria-labelledby="jve-jordan-title jve-jordan-desc" style="display:block;width:100%;height:auto;max-width:100%;background:#fff;border:1px solid #dce5eb;border-radius:8px;box-sizing:border-box;font-family:system-ui,sans-serif;font-size:15px;fill:#172b3c;">
      <title id="jve-jordan-title">Jordanの帰還経路</title>
      <desc id="jve-jordan-desc">時刻tの入力とStateから隠れ層を計算して出力する。出力層の値を次時刻のStateに渡し、次時刻の隠れ層計算に利用する。</desc>
      <defs>
        <marker id="jve-jordan-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#526477"/></marker>
        <marker id="jve-jordan-feedback" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#185898"/></marker>
      </defs>
      <rect x="94" y="8" width="112" height="42" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="1.3"/>
      <text x="150" y="25" text-anchor="middle" font-weight="600">State</text>
      <text x="150" y="42" text-anchor="middle" font-size="14">時刻 t</text>
      <rect x="8" y="73" width="77" height="43" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="1.3"/>
      <text x="46.5" y="90" text-anchor="middle" font-weight="600">入力層</text>
      <text x="46.5" y="107" text-anchor="middle" font-size="14">時刻 t</text>
      <rect x="111" y="73" width="78" height="43" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="1.3"/>
      <text x="150" y="90" text-anchor="middle" font-weight="600">隠れ層</text>
      <text x="150" y="107" text-anchor="middle" font-size="14">時刻 t</text>
      <rect x="215" y="73" width="77" height="43" rx="7" fill="#eaf2fc" stroke="#185898" stroke-width="2"/>
      <text x="253.5" y="90" text-anchor="middle" font-weight="600">出力層</text>
      <text x="253.5" y="107" text-anchor="middle" font-size="14">時刻 t</text>
      <path d="M150 50 V71" stroke="#526477" stroke-width="2.4" fill="none" marker-end="url(#jve-jordan-arrow)"/>
      <path d="M85 94 H109" stroke="#526477" stroke-width="2.4" fill="none" marker-end="url(#jve-jordan-arrow)"/>
      <path d="M189 94 H213" stroke="#526477" stroke-width="2.4" fill="none" marker-end="url(#jve-jordan-arrow)"/>
      <rect x="94" y="155" width="112" height="42" rx="7" fill="#eaf2fc" stroke="#185898" stroke-width="2"/>
      <text x="150" y="172" text-anchor="middle" font-weight="600">State</text>
      <text x="150" y="189" text-anchor="middle" font-size="14">時刻 t+1</text>
      <path d="M253.5 116 V176 H208" stroke="#185898" stroke-width="2.4" fill="none" marker-end="url(#jve-jordan-feedback)"/>
      <text x="243" y="138" text-anchor="end" fill="#185898" font-size="14" font-weight="700">帰還</text>
      <path d="M150 197 V210" stroke="#185898" stroke-width="2.4" fill="none" marker-end="url(#jve-jordan-feedback)"/>
      <text x="150" y="225" text-anchor="middle" font-size="14">次時刻の隠れ層へ</text>
    </svg>
  </div>
  <div style="flex:1 1 280px;min-width:0;max-width:360px;">
    <div style="font-weight:700;margin-bottom:6px;">Elman：隠れ層から帰還</div>
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 232" width="300" height="232" role="img" aria-labelledby="jve-elman-title jve-elman-desc" style="display:block;width:100%;height:auto;max-width:100%;background:#fff;border:1px solid #dce5eb;border-radius:8px;box-sizing:border-box;font-family:system-ui,sans-serif;font-size:15px;fill:#172b3c;">
      <title id="jve-elman-title">Elmanの帰還経路</title>
      <desc id="jve-elman-desc">時刻tの入力とContextから隠れ層を計算して出力する。隠れ層の値を次時刻のContextに渡し、次時刻の隠れ層計算に利用する。</desc>
      <defs>
        <marker id="jve-elman-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#526477"/></marker>
        <marker id="jve-elman-feedback" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#08776e"/></marker>
      </defs>
      <rect x="94" y="8" width="112" height="42" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="1.3"/>
      <text x="150" y="25" text-anchor="middle" font-weight="600">Context</text>
      <text x="150" y="42" text-anchor="middle" font-size="14">時刻 t</text>
      <rect x="8" y="73" width="77" height="43" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="1.3"/>
      <text x="46.5" y="90" text-anchor="middle" font-weight="600">入力層</text>
      <text x="46.5" y="107" text-anchor="middle" font-size="14">時刻 t</text>
      <rect x="111" y="73" width="78" height="43" rx="7" fill="#e8f5f1" stroke="#08776e" stroke-width="2"/>
      <text x="150" y="90" text-anchor="middle" font-weight="600">隠れ層</text>
      <text x="150" y="107" text-anchor="middle" font-size="14">時刻 t</text>
      <rect x="215" y="73" width="77" height="43" rx="7" fill="#f8fafc" stroke="#64748b" stroke-width="1.3"/>
      <text x="253.5" y="90" text-anchor="middle" font-weight="600">出力層</text>
      <text x="253.5" y="107" text-anchor="middle" font-size="14">時刻 t</text>
      <path d="M150 50 V71" stroke="#526477" stroke-width="2.4" fill="none" marker-end="url(#jve-elman-arrow)"/>
      <path d="M85 94 H109" stroke="#526477" stroke-width="2.4" fill="none" marker-end="url(#jve-elman-arrow)"/>
      <path d="M189 94 H213" stroke="#526477" stroke-width="2.4" fill="none" marker-end="url(#jve-elman-arrow)"/>
      <rect x="94" y="155" width="112" height="42" rx="7" fill="#e8f5f1" stroke="#08776e" stroke-width="2"/>
      <text x="150" y="172" text-anchor="middle" font-weight="600">Context</text>
      <text x="150" y="189" text-anchor="middle" font-size="14">時刻 t+1</text>
      <path d="M150 116 V153" stroke="#08776e" stroke-width="2.4" fill="none" marker-end="url(#jve-elman-feedback)"/>
      <text x="161" y="138" text-anchor="start" fill="#08776e" font-size="14" font-weight="700">帰還</text>
      <path d="M150 197 V210" stroke="#08776e" stroke-width="2.4" fill="none" marker-end="url(#jve-elman-feedback)"/>
      <text x="150" y="225" text-anchor="middle" font-size="14">次時刻の隠れ層へ</text>
    </svg>
  </div>
  </div>
  <figcaption style="margin-top:8px;">時刻tのどの層から、次時刻（t+1）の状態へ情報を渡すかを示した概略図です。JordanのState自身の前状態が次のStateに影響する経路や、各ユニット間の細かな結合は省略しています。</figcaption>
</figure>

<table class="study-comparison study-comparison--pair" role="table">
  <thead role="rowgroup">
    <tr role="row">
      <th id="jve-mechanism-c1" scope="col" role="columnheader">比較する点</th>
      <th id="jve-mechanism-c2" scope="col" role="columnheader">Jordan</th>
      <th id="jve-mechanism-c3" scope="col" role="columnheader">Elman</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="jve-mechanism-r1" scope="row" role="rowheader" headers="jve-mechanism-c1">主に戻す情報</th>
      <td role="cell" headers="jve-mechanism-r1 jve-mechanism-c2"><span class="study-comparison__label" aria-hidden="true">Jordan</span>出力側の情報</td>
      <td role="cell" headers="jve-mechanism-r1 jve-mechanism-c3"><span class="study-comparison__label" aria-hidden="true">Elman</span>隠れ層の活性</td>
    </tr>
    <tr role="row">
      <th id="jve-mechanism-r2" scope="row" role="rowheader" headers="jve-mechanism-c1">状態の作り方</th>
      <td role="cell" headers="jve-mechanism-r2 jve-mechanism-c2"><span class="study-comparison__label" aria-hidden="true">Jordan</span>前出力と前状態の影響を受ける</td>
      <td role="cell" headers="jve-mechanism-r2 jve-mechanism-c3"><span class="study-comparison__label" aria-hidden="true">Elman</span>前隠れ層をContextへコピー</td>
    </tr>
    <tr role="row">
      <th id="jve-mechanism-r3" scope="row" role="rowheader" headers="jve-mechanism-c1">外部入力との関係</th>
      <td role="cell" headers="jve-mechanism-r3 jve-mechanism-c2"><span class="study-comparison__label" aria-hidden="true">Jordan</span>Stateを次の処理に使う</td>
      <td role="cell" headers="jve-mechanism-r3 jve-mechanism-c3"><span class="study-comparison__label" aria-hidden="true">Elman</span>Contextを次の隠れ層計算に使う</td>
    </tr>
    <tr role="row">
      <th id="jve-mechanism-r4" scope="row" role="rowheader" headers="jve-mechanism-c1">図で探す箇所</th>
      <td role="cell" headers="jve-mechanism-r4 jve-mechanism-c2"><span class="study-comparison__label" aria-hidden="true">Jordan</span>出力からStateへの帰還</td>
      <td role="cell" headers="jve-mechanism-r4 jve-mechanism-c3"><span class="study-comparison__label" aria-hidden="true">Elman</span>隠れ層からContextへのコピー</td>
    </tr>
  </tbody>
</table>

StateやContextという名前だけを探すのではなく、**何がそこへ入ってくるか**を追います。Jordanを「出力をそのまま外部入力へ戻すだけ」と省略すると、状態ユニットを介する点が抜け落ちます。

## いつ使う？（得意・不得意）

この比較は、初期RNNの構造を説明文や矢印から判別するときに使います。用途名だけでどちらのモデルかを決めたり、性能の優劣を付けたりするための表ではありません。

どちらも単純な再帰構造では勾配消失などにより、長い系列の依存関係を学習しにくい場合があります。長期依存への工夫まで確認したい場合は、[LSTM](/gk/lstm/)へ進めます。Jordan・ElmanをそのままLSTMやGRUの別名とは考えません。

## G検定ひっかけポイント

<table class="study-comparison study-comparison--stack" role="table">
  <thead role="rowgroup">
    <tr role="row">
      <th id="jve-exam-c1" scope="col" role="columnheader">説明</th>
      <th id="jve-exam-c2" scope="col" role="columnheader">判断</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th id="jve-exam-r1" scope="row" role="rowheader" headers="jve-exam-c1">隠れ層をContextへ1対1にコピーする</th>
      <td role="cell" headers="jve-exam-r1 jve-exam-c2"><span class="study-comparison__label" aria-hidden="true">判断</span>Elman</td>
    </tr>
    <tr role="row">
      <th id="jve-exam-r2" scope="row" role="rowheader" headers="jve-exam-c1">出力側をStateへ戻す</th>
      <td role="cell" headers="jve-exam-r2 jve-exam-c2"><span class="study-comparison__label" aria-hidden="true">判断</span>Jordan</td>
    </tr>
    <tr role="row">
      <th id="jve-exam-r3" scope="row" role="rowheader" headers="jve-exam-c1">過去の情報を次時刻に使う</th>
      <td role="cell" headers="jve-exam-r3 jve-exam-c2"><span class="study-comparison__label" aria-hidden="true">判断</span>両者に共通。これだけでは判別できない</td>
    </tr>
    <tr role="row">
      <th id="jve-exam-r4" scope="row" role="rowheader" headers="jve-exam-c1">Contextという名前がある</th>
      <td role="cell" headers="jve-exam-r4 jve-exam-c2"><span class="study-comparison__label" aria-hidden="true">判断</span>名称だけでなく、帰還元がhiddenかを確認する</td>
    </tr>
  </tbody>
</table>

## まとめ（試験直前用）

- **output → State：Jordan**
- **hidden → Context：Elman**
- 記憶の有無ではなく、記憶へ戻す情報で判別する
- 更新の時間順序は各モデルの個別解説で確認する

### 参考資料（原典）

- Jordan, M. I. (1986), *Serial Order: A Parallel Distributed Processing Approach*
- Elman, J. L. (1990), [Finding Structure in Time](https://doi.org/10.1207/S15516709COG1402_1)

{% include gk_article_footer.html %}
