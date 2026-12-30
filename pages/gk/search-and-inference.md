---
layout: page
title: 探索と推論（探索問題・推論問題）｜Mini-Max法とαβ法
description: "探索と推論を、探索は状態空間から解・経路を探す処理、推論は知識やルールから結論を導く処理として切り分けます。幅優先・深さ優先・A*に加え、対戦ゲームで使うMini-Max法とαβ法を、少ない手数の例で整理します。"
permalink: /gk/search-and-inference/
tags: [gk, search, classical_ai]
gk_section: 人工知能をめぐる動向/古典AI・探索と知識表現
gk_order: 2
last_modified_at: 2026-12-30
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/search-and-inference.png
  width: 1200
  height: 630
  alt: "探索は候補となる状態や経路をたどって解を探し、推論は既知の事実にルールを適用して新しい結論を導くことを示す図。"
---

## まず結論

**探索（Search）**と**推論（Inference）**は、どちらも古典AIで重要な考え方ですが、役割は異なります。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/gk/search-and-inference.png" alt="探索は候補となる状態や経路をたどって解を探し、推論は既知の事実にルールを適用して新しい結論を導くことを示す図。" width="1200" height="630" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

- **探索**：候補となる状態や経路をたどり、目的の解を見つける
- **推論**：与えられた知識・事実・ルールから、新しい結論を導く

G検定では、**「候補をたどる問題か」「知識から結論を導く問題か」**で切り分けると判断しやすくなります。

## 直感的な説明

迷路では、どの道を進めばゴールへ着くかを調べるのが探索です。一方、設備の診断で「異常条件が成立したら点検が必要」というルールを適用して結論を得るのが推論です。

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:12px;margin:16px 0;">
  <div style="border:1px solid #a5bde5;border-radius:8px;padding:12px;">
    <strong>探索：候補をたどる</strong>
    <svg viewBox="0 0 300 146" width="100%" style="display:block;height:auto;" role="img" aria-label="初期状態から分岐し、右側の経路をたどって目標に到達する探索木">
      <g fill="none" stroke="#94a3b8" stroke-width="2"><path d="M150 36 L70 73 M150 36 L230 73 M70 95 L38 125 M70 95 L102 125 M230 95 L198 125 M230 95 L262 125"/></g>
      <path d="M150 36 L230 73 M230 95 L198 125" fill="none" stroke="#2563eb" stroke-width="4"/>
      <rect x="93" y="4" width="114" height="34" rx="6" fill="#dbeafe" stroke="#2563eb"/>
      <text x="150" y="26" text-anchor="middle" font-size="16" fill="#1e3a8a">初期状態</text>
      <g fill="#f8fafc" stroke="#64748b"><circle cx="70" cy="84" r="12"/><circle cx="38" cy="130" r="8"/><circle cx="102" cy="130" r="8"/><circle cx="262" cy="130" r="8"/></g>
      <circle cx="230" cy="84" r="12" fill="#2563eb"/>
      <rect x="164" y="116" width="68" height="26" rx="5" fill="#2563eb"/>
      <text x="198" y="134" text-anchor="middle" font-size="15" fill="white">目標</text>
    </svg>
    初期状態・候補 → 経路や解
  </div>
  <div style="border:1px solid #97c9b9;border-radius:8px;padding:12px;">
    <strong>推論：知識から導く</strong>
    <svg viewBox="0 0 300 146" width="100%" style="display:block;height:auto;" role="img" aria-label="既知の事実にルールを適用して新しい結論を導く">
      <g stroke="#187d65" fill="none" stroke-width="2.5"><path d="M150 38 V54 M144 48 L150 54 L156 48 M150 92 V108 M144 102 L150 108 L156 102"/></g>
      <rect x="60" y="4" width="180" height="34" rx="6" fill="#e6f5ef" stroke="#187d65"/>
      <rect x="60" y="56" width="180" height="36" rx="6" fill="#e6f5ef" stroke="#187d65"/>
      <rect x="60" y="110" width="180" height="32" rx="6" fill="#187d65"/>
      <g text-anchor="middle" font-size="16"><text x="150" y="26" fill="#185e50">既知の事実</text><text x="150" y="79" fill="#185e50">ルールの適用</text><text x="150" y="131" fill="white">新しい結論</text></g>
    </svg>
    事実・ルール → 導かれる結論
  </div>
</div>

<table class="study-comparison study-comparison--pair" role="table">
<thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="gk-search-inference-criterion">比較項目</th><th scope="col" role="columnheader" id="gk-search-inference-a">探索</th><th scope="col" role="columnheader" id="gk-search-inference-b">推論</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th scope="row" role="rowheader" id="gk-search-inference-r0">入力</th><td role="cell" headers="gk-search-inference-r0 gk-search-inference-a"><span class="study-comparison__label" aria-hidden="true">探索</span>初期状態・目標</td><td role="cell" headers="gk-search-inference-r0 gk-search-inference-b"><span class="study-comparison__label" aria-hidden="true">推論</span>事実・ルール</td></tr>
<tr role="row"><th scope="row" role="rowheader" id="gk-search-inference-r1">処理</th><td role="cell" headers="gk-search-inference-r1 gk-search-inference-a"><span class="study-comparison__label" aria-hidden="true">探索</span>候補を調べる</td><td role="cell" headers="gk-search-inference-r1 gk-search-inference-b"><span class="study-comparison__label" aria-hidden="true">推論</span>ルールを適用する</td></tr>
<tr role="row"><th scope="row" role="rowheader" id="gk-search-inference-r2">出力</th><td role="cell" headers="gk-search-inference-r2 gk-search-inference-a"><span class="study-comparison__label" aria-hidden="true">探索</span>経路・解</td><td role="cell" headers="gk-search-inference-r2 gk-search-inference-b"><span class="study-comparison__label" aria-hidden="true">推論</span>結論</td></tr>
<tr role="row"><th scope="row" role="rowheader" id="gk-search-inference-r3">代表例</th><td role="cell" headers="gk-search-inference-r3 gk-search-inference-a"><span class="study-comparison__label" aria-hidden="true">探索</span>迷路</td><td role="cell" headers="gk-search-inference-r3 gk-search-inference-b"><span class="study-comparison__label" aria-hidden="true">推論</span>ルールによる診断</td></tr>
</tbody>
</table>

探索と推論は排他的ではありません。推論で使うルールや証明の候補を探索することもあります。G検定では、問題の中心が候補の探索なのか、知識からの結論導出なのかを見ます。

## 定義・仕組み

### 探索（Search）

探索は、問題を**状態**と**状態間の遷移**として表し、初期状態から目標状態へ至る経路や解を探します。

代表的な探索方法は、どの候補を先に調べるかが異なります。

- **幅優先探索（BFS）**：浅い階層から順に調べる。辺のコストが等しいとき、最小ステップ数の解を見つけられる。
- **深さ優先探索（DFS）**：1つの経路を深くたどる。最短経路を保証しない。
- **A\***：ここまでの実コストと、ゴールまでの推定コストを使い、有望な候補を優先する。

G検定では細かい実装より、**状態空間の中から解・経路を探している**ことを押さえます。

3手法の探索順・最短経路・ヒューリスティックの違いは、[幅優先探索・深さ優先探索・A*の違い](/gk/bfs-vs-dfs-vs-astar/)で比較しています。

### ハノイの塔で探索木を読む

**探索木**は、初期状態を根とし、候補となる状態を節点、ある状態から次へ進む操作を枝として表します。**ハノイの塔**では、棒Aに重ねた円盤をすべて棒Cへ移します。棒はA・B・Cの3本です。1回で動かせるのは各棒の一番上の円盤1枚で、大きな円盤を小さな円盤の上に置くことはできません。

大小2枚の場合、状態を **（大きい円盤の棒、小さい円盤の棒）** で表します。根の状態は（A、A）です。最初は大きい円盤の上に小さい円盤があるので、小さい円盤をBへ移す枝と、Cへ移す枝があります。

次の図は、ゴールに到達する経路の一例です。青が大きい円盤、オレンジが小さい円盤です。

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,145px),1fr));gap:10px;margin:16px 0;">
<div style="border:1px solid #cbd5e1;border-radius:8px;padding:8px;text-align:center;">
  <strong>開始：初期状態</strong>
  <svg viewBox="0 0 180 94" width="100%" style="display:block;height:auto;" role="img" aria-label="初期状態。大きい円盤は棒A、小さい円盤は棒A">
    <path d="M30 10V70" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><path d="M5 70H55" stroke="#64748b" stroke-width="4"/><text x="30" y="89" font-size="15" text-anchor="middle" fill="#334155">A</text><path d="M90 10V70" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><path d="M65 70H115" stroke="#64748b" stroke-width="4"/><text x="90" y="89" font-size="15" text-anchor="middle" fill="#334155">B</text><path d="M150 10V70" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><path d="M125 70H175" stroke="#64748b" stroke-width="4"/><text x="150" y="89" font-size="15" text-anchor="middle" fill="#334155">C</text>
    <rect x="8" y="56" width="44" height="13" rx="3" fill="#2563eb"/><rect x="17" y="42" width="26" height="13" rx="3" fill="#d97706"/>
  </svg>
</div>
<div style="border:1px solid #cbd5e1;border-radius:8px;padding:8px;text-align:center;">
  <strong>1手目：小：AからB</strong>
  <svg viewBox="0 0 180 94" width="100%" style="display:block;height:auto;" role="img" aria-label="小：AからB。大きい円盤は棒A、小さい円盤は棒B">
    <path d="M30 10V70" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><path d="M5 70H55" stroke="#64748b" stroke-width="4"/><text x="30" y="89" font-size="15" text-anchor="middle" fill="#334155">A</text><path d="M90 10V70" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><path d="M65 70H115" stroke="#64748b" stroke-width="4"/><text x="90" y="89" font-size="15" text-anchor="middle" fill="#334155">B</text><path d="M150 10V70" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><path d="M125 70H175" stroke="#64748b" stroke-width="4"/><text x="150" y="89" font-size="15" text-anchor="middle" fill="#334155">C</text>
    <rect x="8" y="56" width="44" height="13" rx="3" fill="#2563eb"/><rect x="77" y="56" width="26" height="13" rx="3" fill="#d97706"/>
  </svg>
</div>
<div style="border:1px solid #cbd5e1;border-radius:8px;padding:8px;text-align:center;">
  <strong>2手目：大：AからC</strong>
  <svg viewBox="0 0 180 94" width="100%" style="display:block;height:auto;" role="img" aria-label="大：AからC。大きい円盤は棒C、小さい円盤は棒B">
    <path d="M30 10V70" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><path d="M5 70H55" stroke="#64748b" stroke-width="4"/><text x="30" y="89" font-size="15" text-anchor="middle" fill="#334155">A</text><path d="M90 10V70" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><path d="M65 70H115" stroke="#64748b" stroke-width="4"/><text x="90" y="89" font-size="15" text-anchor="middle" fill="#334155">B</text><path d="M150 10V70" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><path d="M125 70H175" stroke="#64748b" stroke-width="4"/><text x="150" y="89" font-size="15" text-anchor="middle" fill="#334155">C</text>
    <rect x="128" y="56" width="44" height="13" rx="3" fill="#2563eb"/><rect x="77" y="56" width="26" height="13" rx="3" fill="#d97706"/>
  </svg>
</div>
<div style="border:1px solid #cbd5e1;border-radius:8px;padding:8px;text-align:center;">
  <strong>3手目：小：BからC</strong>
  <svg viewBox="0 0 180 94" width="100%" style="display:block;height:auto;" role="img" aria-label="小：BからC。大きい円盤は棒C、小さい円盤は棒C">
    <path d="M30 10V70" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><path d="M5 70H55" stroke="#64748b" stroke-width="4"/><text x="30" y="89" font-size="15" text-anchor="middle" fill="#334155">A</text><path d="M90 10V70" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><path d="M65 70H115" stroke="#64748b" stroke-width="4"/><text x="90" y="89" font-size="15" text-anchor="middle" fill="#334155">B</text><path d="M150 10V70" stroke="#64748b" stroke-width="4" stroke-linecap="round"/><path d="M125 70H175" stroke="#64748b" stroke-width="4"/><text x="150" y="89" font-size="15" text-anchor="middle" fill="#334155">C</text>
    <rect x="128" y="56" width="44" height="13" rx="3" fill="#2563eb"/><rect x="137" y="42" width="26" height="13" rx="3" fill="#d97706"/>
  </svg>
</div>
</div>

1. （A、A）→（A、B）：小をAからBへ。
2. （A、B）→（C、B）：大をAからCへ。
3. （C、B）→（C、C）：小をBからCへ。ゴールに到達。

最初に小をAからCへ動かす枝もあります。また、（A、B）から小をAへ戻すと再び（A、A）になります。**探索木は経路ごとの候補を木として展開したもの**であり、状態空間グラフでは同じ配置を同一の状態として扱えます。訪問済み状態を記録すれば、同じ配置を何度も展開することを避けられます。

### 対戦ゲームの探索：Mini-Max法とαβ法

盤面と合法手が双方に見え、交互に手を選ぶ二人の対戦（自分の利益と相手の利益が対立するゲーム）を考えます。**Mini-Max法（ミニマックス法）**は、自分の手番では自分から見た点数を最大にし、相手の手番では相手がその点数を最小にする手を選ぶと考えます。**探索木**では、節点が盤面、枝が手です。

自分がAかBを選んだ後、相手が返し手を選ぶ2手先の例です。点数はすべて自分から見た値で、高いほど有利です。

- 手A：相手の返し手の評価値は3、5。相手は小さい方の3を選ぶ。
- 手B：相手の返し手の評価値は2、9。相手は小さい方の2を選ぶ。

相手は小さい方を選ぶため、自分が見込める点数はAが3、Bが2です。自分は大きい方の**A**を選びます。

**αβ法（アルファベータ法）**は、同じ判断を保ちながら、結果に影響しない枝を打ち切ります。Aを先に調べて3を確保し、Bの最初の返し手で2を見つけたとします。相手は小さい方を選ぶので、Bの残りをまだ知らなくても、Bで得られる点数は高くても2です。このときBのもう一方の返し手は調べずに済みます。

<style>
#gk-minimax-demo button[aria-pressed="true"] { background: #1d4ed8; color: #fff; border: 2px solid #1d4ed8; }
#gk-minimax-demo button[aria-pressed="false"] { background: #fff; color: #1e293b; border: 2px solid #94a3b8; }
#gk-minimax-demo button { border-radius: 6px; font: inherit; cursor: pointer; }
#gk-minimax-demo button:focus-visible { outline: 3px solid #b45309; outline-offset: 2px; }
#gk-minimax-demo [hidden] { display: none !important; }
</style>
<div id="gk-minimax-demo" style="max-width:560px;margin:16px auto 24px;border:1px solid #cbd5e1;border-radius:8px;padding:12px;">
  <p><strong>見るポイント：</strong>手Aを先に評価し、手Bの左の返し手を調べます。手法を切り替え、結論と評価する末端数を比較しましょう。</p>
  <div id="gk-minimax-controls" hidden style="margin-bottom:12px;">
    <button type="button" aria-pressed="true" data-method="mini" style="min-height:44px;margin:4px;padding:8px 12px;">Mini-Max法</button>
    <button type="button" aria-pressed="false" data-method="alpha" style="min-height:44px;margin:4px;padding:8px 12px;">αβ法</button>
  </div>
  <svg viewBox="0 0 320 246" width="100%" style="display:block;height:auto;background:#f8fafc;border-radius:6px;" role="img" aria-labelledby="gk-minimax-title gk-minimax-desc">
    <title id="gk-minimax-title">Mini-Max法のゲーム木</title>
    <desc id="gk-minimax-desc">手Aの末端は3と5、手Bは2と9。相手は小さい値を選び、自分は手Aを選ぶ。</desc>
    <g fill="none" stroke="#94a3b8" stroke-width="2"><path d="M160 44L76 96 M160 44L244 96 M76 132L32 186 M76 132L120 186 M244 132L200 186"/><path id="gk-minimax-branch" d="M244 132L288 186"/></g>
    <path d="M160 44L76 96 M76 132L32 186" fill="none" stroke="#2563eb" stroke-width="3"/>
    <rect x="123" y="10" width="74" height="34" rx="6" fill="#2563eb"/>
    <text x="160" y="33" text-anchor="middle" font-size="17" font-weight="bold" fill="#fff">3</text>
    <text x="203" y="25" font-size="13" fill="#334155">MAX（自分）</text>
    <g fill="#334155" font-size="14" text-anchor="middle"><text x="76" y="80">手 A</text><text x="244" y="80">手 B</text><text x="160" y="115">MIN（相手）</text></g>
    <rect x="48" y="96" width="56" height="36" rx="6" fill="#dbeafe" stroke="#2563eb"/>
    <rect x="216" y="96" width="56" height="36" rx="6" fill="#e6f5ef" stroke="#187d65"/>
    <g font-size="18" font-weight="bold" text-anchor="middle" fill="#1e293b"><text x="76" y="120">3</text><text id="gk-minimax-b" x="244" y="120">2</text></g>
    <g font-size="16" text-anchor="middle" fill="#1e293b">
      <rect x="14" y="186" width="36" height="34" rx="5" fill="#dbeafe" stroke="#2563eb"/><text x="32" y="208">3</text>
      <rect x="102" y="186" width="36" height="34" rx="5" fill="white" stroke="#64748b"/><text x="120" y="208">5</text>
      <rect x="182" y="186" width="36" height="34" rx="5" fill="white" stroke="#64748b"/><text x="200" y="208">2</text>
      <g id="gk-minimax-unused"><rect x="270" y="186" width="36" height="34" rx="5" fill="white" stroke="#64748b"/><text id="gk-minimax-leaf" x="288" y="208">9</text></g>
    </g>
    <g id="gk-minimax-cut" visibility="hidden"><path d="M256 154L274 170 M274 154L256 170" fill="none" stroke="#b91c1c" stroke-width="3"/><text x="288" y="146" font-size="12" text-anchor="middle" fill="#b91c1c">枝刈り</text></g>
    <text x="160" y="238" text-anchor="middle" font-size="14" fill="#1e3a8a" font-weight="bold">選ぶ手：A（評価値 3）</text>
  </svg>
  <p id="gk-minimax-result" aria-live="polite" style="margin:12px 0 0;"><strong>評価：4 / 4</strong>。Aは3、Bは2。自分はAを選びます。</p>
  <noscript><p>αβ法ではAを先に評価して3を確保し、Bの最初の値2を見た時点で残りの9を調べずに済みます（評価3/4、選択はA）。</p></noscript>
</div>
<script>
(function () {
  const root = document.getElementById('gk-minimax-demo');
  if (!root) return;
  const el = id => root.querySelector('#gk-minimax-' + id);
  const buttons = root.querySelectorAll('button[data-method]');
  function render(alpha) {
    buttons.forEach(button => button.setAttribute('aria-pressed', String((button.dataset.method === 'alpha') === alpha)));
    el('b').textContent = alpha ? '≤2' : '2';
    el('leaf').textContent = alpha ? '?' : '9';
    el('branch').setAttribute('stroke-dasharray', alpha ? '5 5' : 'none');
    el('unused').setAttribute('opacity', alpha ? '0.55' : '1');
    el('cut').setAttribute('visibility', alpha ? 'visible' : 'hidden');
    el('title').textContent = alpha ? 'αβ法のゲーム木' : 'Mini-Max法のゲーム木';
    el('desc').textContent = alpha ? '手Aで3を確保。手Bの最初の値2から残りを枝刈りし、手Aを選ぶ。' : '手Aの末端は3と5、手Bは2と9。相手は小さい値を選び、自分は手Aを選ぶ。';
    el('result').textContent = alpha ? '評価：3 / 4。Bは高くても2なので、残りの枝を調べません。選択はAのままです。' : '評価：4 / 4。Aは3、Bは2。自分はAを選びます。';
  }
  buttons.forEach(button => button.addEventListener('click', () => render(button.dataset.method === 'alpha')));
  render(false);
  el('controls').hidden = false;
})();
</script>

枝刈りできる数は探索順序によって変わります。αβ法は同じ探索深さ・評価条件でMini-Max法と同じ評価結果を保ちますが、常に同じ数の枝を省けるわけではありません。

- **ブルートフォース（総当たり）**は、候補を片端から調べる方針です。この例では末端4つの点数をすべて評価できます。
- **モンテカルロ法**は、ランダムな試行を繰り返して結果を見積もる考え方です。**モンテカルロ木探索（MCTS）**は、その結果などを使いながら探索木を選択的に広げます。[AlphaGoとAlphaStarの比較](/gk/alphago-vs-alphastar/)では、ゲームAIが探索をどう使うかを確認できます。

### 推論（Inference）

推論は、知識ベースにある**事実やルール**を使って、新しい事実や結論を導く処理です。

たとえば、

- 人間なら哺乳類である
- Aさんは人間である

という知識から、

- Aさんは哺乳類である

と導くイメージです。

[知識表現](/gk/knowledge-representation/)が「知識をどう表すか」だとすると、推論は**その知識を使って何を導くか**です。

### 前向き推論と後ろ向き推論

ルールを適用する順序にも違いがあります。次は設備点検を題材にした架空のルールです。

- 事実：設備の温度が設定上限を超えた。
- ルール1：温度が設定上限を超えたなら、温度異常フラグを立てる。
- ルール2：温度異常フラグが立っていれば、点検対象とする。

<table class="study-comparison study-comparison--pair" role="table">
<thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader" id="gk-inference-direction-criterion">比較項目</th><th scope="col" role="columnheader" id="gk-inference-direction-a">前向き推論</th><th scope="col" role="columnheader" id="gk-inference-direction-b">後ろ向き推論</th></tr></thead>
<tbody role="rowgroup">
<tr role="row"><th scope="row" role="rowheader" id="gk-inference-direction-r0">出発点</th><td role="cell" headers="gk-inference-direction-r0 gk-inference-direction-a"><span class="study-comparison__label" aria-hidden="true">前向き推論</span>既知の事実</td><td role="cell" headers="gk-inference-direction-r0 gk-inference-direction-b"><span class="study-comparison__label" aria-hidden="true">後ろ向き推論</span>確認したい結論</td></tr>
<tr role="row"><th scope="row" role="rowheader" id="gk-inference-direction-r1">進め方</th><td role="cell" headers="gk-inference-direction-r1 gk-inference-direction-a"><span class="study-comparison__label" aria-hidden="true">前向き推論</span>事実からルールを順に適用</td><td role="cell" headers="gk-inference-direction-r1 gk-inference-direction-b"><span class="study-comparison__label" aria-hidden="true">後ろ向き推論</span>結論の成立条件をさかのぼり、事実で確認</td></tr>
<tr role="row"><th scope="row" role="rowheader" id="gk-inference-direction-r2">設備の例</th><td role="cell" headers="gk-inference-direction-r2 gk-inference-direction-a"><span class="study-comparison__label" aria-hidden="true">前向き推論</span>温度上限超過 → 温度異常 → 点検対象</td><td role="cell" headers="gk-inference-direction-r2 gk-inference-direction-b"><span class="study-comparison__label" aria-hidden="true">後ろ向き推論</span>点検対象か？ → 温度異常か？ → 上限超過を確認</td></tr>
</tbody>
</table>

前向き推論（Forward Chaining）はデータ駆動、後ろ向き推論（Backward Chaining）は目標駆動とも呼ばれます。後ろ向き推論は「点検対象だから温度が高い」と逆向きの因果関係を断定する手法ではありません。結論を証明するために必要な条件を探し、その条件が事実から導けるかを確認します。

この例はルールの適用を説明するためのもので、実際の設備点検要否は設備ごとの基準や安全手順に従います。ルール推論では、知識ベースが不十分なら結論を導けないこともあります。導けないことと、結論が偽であることは同じではありません。

### 「推論」という言葉の文脈に注意

現在の機械学習では、学習済みモデルに入力を与えて予測を得る処理も「推論（inference）」と呼びます。

一方、G検定の「人工知能をめぐる動向」に出てくる**探索・推論**は、古典AIの文脈で、知識やルールを使って結論を導く意味を中心に捉えます。

## いつ使う？（得意・不得意）

### 探索が使われる代表例

- 迷路や経路探索
- ゲームの手順探索
- パズル
- ロボットの経路計画

### 推論が使われる代表例

- エキスパートシステム
- ルールベースの診断
- 知識ベースからの結論導出

画像分類や音声認識のようなパターン認識は、古典的な探索・ルール推論そのものより、機械学習・ディープラーニングが代表的です。

ただし、実際のAIシステムでは探索と機械学習を組み合わせることもあるため、**「探索と機械学習は絶対に同時に使われない」わけではありません。**

## G検定ひっかけポイント

### 探索と推論を同じものにしない

❌ 探索も推論も、状態空間の中から経路を探す処理である  
⭕ **状態空間をたどるのが探索、知識・ルールから結論を導くのが推論**

### A*を機械学習と混同しない

❌ A*はニューラルネットワークの学習手法  
⭕ **A*はヒューリスティックを利用する代表的な探索アルゴリズム**

### ロボットという単語だけで判断しない

- ロボットの**経路を探す** → 探索
- カメラ画像から物体を**認識する** → 機械学習・画像認識

何をしているかを見ることが重要です。

### 「推論」の意味は文脈を見る

- 古典AIの知識・ルールから結論を導く → **推論**
- 学習済みモデルで予測を実行する → 機械学習でも「推論」と呼ぶ

G検定では、**どの分野の文脈で使われているか**を確認します。

### αβ法はMini-Max法の結果を変える？

❌ 枝刈りで相手の最善手を無視し、異なる評価結果を得る  
⭕ **結果に影響しない枝を省き、同じ評価条件でMini-Max法の結果を保つ**

### 確認問題

古典AIの探索・推論について、適切な説明はどれか。

- ア：深さ優先探索は常に最短経路を保証する。
- イ：αβ法はすべての枝を評価することでMini-Max法より高速になる。
- ウ：前向き推論では既知の事実からルールを適用して結論を導く。
- エ：後ろ向き推論は目標の結論を無条件で真とみなす。

<details markdown="1">
<summary>正解と解説を見る（タップして開く）</summary>

**正解：ウ**

- ア：誤り。DFSは最短経路を保証しない。
- イ：誤り。αβ法は結果に影響しない枝を省く。
- ウ：正しい。事実からルールを適用して結論を導く。
- エ：誤り。後ろ向き推論は必要な条件をさかのぼって確かめる。

</details>

## まとめ（試験直前用）

- 探索＝**状態・経路の候補をたどって解を探す**
- 推論＝**知識・事実・ルールから結論を導く**
- BFS・DFS・A* → 探索
- 対戦探索では**自分が最大、相手が最小** → Mini-Max法。結論に影響しない枝を省く → αβ法
- エキスパートシステムのルール適用 → 推論。前向きは事実から、後ろ向きは目標から必要条件を確認する
- 機械学習の「推論」は別の文脈でも使われるので注意

## 参考資料

- [G検定の試験範囲（シラバス）｜JDLA](https://www.jdla.org/certificate/general/)
  - 公式ページの試験範囲で「探索・推論」の位置づけを確認できます。

- [Inference in Datalog｜New York University](https://cs.nyu.edu/~davise/ai/datalog.html)
  - ルールと既知の事実を使う前向き推論・後ろ向き推論の仕組みを説明しています。

- [An analysis of alpha-beta pruning｜Artificial Intelligence](<https://doi.org/10.1016/0004-3702(75)90019-3>)
  - ゲーム木を対象に、αβ法が枝を省いても結果を保つ仕組みを分析しています。

- [Recurrences: Towers of Hanoi｜University of Wisconsin–Madison](https://pages.cs.wisc.edu/~cs240-1/readings/09_Recurrences.pdf)

{% include gk_article_footer.html %}
