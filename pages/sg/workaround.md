---
layout: page
title: ワークアラウンドとは？暫定対策・恒久対策との違いを整理【SG試験】
description: ワークアラウンドは、問題そのものを直さず、パッチ適用などの恒久対策までの間にリスクを下げる暫定的な回避策です。パッチ・恒久対策・リスク受容との違い、代表例、SG試験での判断基準を整理します。
permalink: /sg/workaround/
tags: [sg, sg-security-management, risk_assessment, incident_management, it_security_operations]
last_modified_at: 2026-12-20
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/workaround.png
  width: 1200
  height: 630
  alt: "雨漏りをバケツで受ける暫定対策は屋根の穴が残り、恒久対策は屋根の穴を修理する。情報セキュリティでは機能停止・通信制限とパッチ適用の違いに相当する。"
---

## まず結論

**ワークアラウンドとは、問題そのものを直さず、恒久対策までの間にリスクを下げる暫定的な回避策**です。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/sg/workaround.png" width="1200" height="630" alt="雨漏りをバケツで受ける暫定対策は屋根の穴が残り、恒久対策は屋根の穴を修理する。情報セキュリティでは機能停止・通信制限とパッチ適用の違いに相当する。" loading="lazy" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

SG試験では、次の3つを切り分けます。

<table class="study-comparison study-comparison--stack" id="sg-workaround-criteria" role="table" aria-label="ワークアラウンド・恒久対策・リスク受容の比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="sg-workaround-criteria-col-1">用語・対応</th><th scope="col" role="columnheader" id="sg-workaround-criteria-col-2">役割</th><th scope="col" role="columnheader" id="sg-workaround-criteria-col-3">判断ポイント</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-workaround-criteria-row-1">ワークアラウンド</th>
      <td role="cell" headers="sg-workaround-criteria-row-1 sg-workaround-criteria-col-2"><span class="study-comparison__label" aria-hidden="true">役割</span>暫定的にリスクを下げる</td>
      <td role="cell" headers="sg-workaround-criteria-row-1 sg-workaround-criteria-col-3"><span class="study-comparison__label" aria-hidden="true">判断ポイント</span>根本原因は残る</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-workaround-criteria-row-2">パッチ・恒久対策</th>
      <td role="cell" headers="sg-workaround-criteria-row-2 sg-workaround-criteria-col-2"><span class="study-comparison__label" aria-hidden="true">役割</span>問題や脆弱性そのものを修正する</td>
      <td role="cell" headers="sg-workaround-criteria-row-2 sg-workaround-criteria-col-3"><span class="study-comparison__label" aria-hidden="true">判断ポイント</span>根本対策</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-workaround-criteria-row-3">リスク受容</th>
      <td role="cell" headers="sg-workaround-criteria-row-3 sg-workaround-criteria-col-2"><span class="study-comparison__label" aria-hidden="true">役割</span>リスクを認識した上で受け入れる</td>
      <td role="cell" headers="sg-workaround-criteria-row-3 sg-workaround-criteria-col-3"><span class="study-comparison__label" aria-hidden="true">判断ポイント</span>対策を実施しない場合がある</td>
    </tr>
  </tbody>
</table>

迷ったら、**「根本原因を直したか」「一時的に回避しているか」「リスクを受け入れているか」**を確認します。

---

## 直感的な説明
ワークアラウンドは、雨漏りに対する「バケツを置く対応」に近いです。

屋根に穴が空いて雨漏りしているとき、本当の対策は屋根を修理することです。  
でも、すぐに修理業者を呼べない場合は、ひとまずバケツを置いたり、シートで覆ったりして被害を小さくします。

この「本格修理までの一時対応」がワークアラウンドです。

情報セキュリティでも同じです。

- パッチをすぐ適用できない
- 業務影響が大きく、すぐ再起動できない
- 検証が終わるまで本番環境に適用できない
- 影響範囲を確認している途中である

このような場合に、通信を制限する、機能を一時停止する、設定を変更するなどして、悪用される可能性を下げます。

ただし、屋根の穴が直っていないのと同じで、ワークアラウンドだけで安心してはいけません。  
最終的には、パッチ適用やバージョンアップなどの根本対策が必要です。

## 定義・仕組み
ワークアラウンドは、脆弱性の根本原因を修正するのではなく、悪用されにくくしたり、悪用された場合の影響を小さくしたりするための回避策です。

Japan Vulnerability Notes（JVN）の説明では、対策情報には「解決策」と「回避策」があり、回避策は脆弱性自体を解決するものではないものの、悪用された場合の影響を緩和する手段として有効であり、ワークアラウンドとも呼ばれると説明されています。  
公式情報は、[JVN 脆弱性レポートの読み方](https://jvn.jp/nav/jvnhelp.html) で確認できます。

ワークアラウンドとパッチの違いは、次のように整理できます。

<table class="study-comparison study-comparison--pair" id="sg-workaround-patch" role="table" aria-label="ワークアラウンドとパッチの比較">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="sg-workaround-patch-col-1">観点</th><th scope="col" role="columnheader" id="sg-workaround-patch-col-2">ワークアラウンド</th><th scope="col" role="columnheader" id="sg-workaround-patch-col-3">パッチ</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-workaround-patch-row-1">位置づけ</th>
      <td role="cell" headers="sg-workaround-patch-row-1 sg-workaround-patch-col-2"><span class="study-comparison__label" aria-hidden="true">ワークアラウンド</span>暫定対策・回避策</td>
      <td role="cell" headers="sg-workaround-patch-row-1 sg-workaround-patch-col-3"><span class="study-comparison__label" aria-hidden="true">パッチ</span>根本対策・修正プログラム</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-workaround-patch-row-2">目的</th>
      <td role="cell" headers="sg-workaround-patch-row-2 sg-workaround-patch-col-2"><span class="study-comparison__label" aria-hidden="true">ワークアラウンド</span>悪用リスクや影響を下げる</td>
      <td role="cell" headers="sg-workaround-patch-row-2 sg-workaround-patch-col-3"><span class="study-comparison__label" aria-hidden="true">パッチ</span>脆弱性そのものを修正する</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-workaround-patch-row-3">実施例</th>
      <td role="cell" headers="sg-workaround-patch-row-3 sg-workaround-patch-col-2"><span class="study-comparison__label" aria-hidden="true">ワークアラウンド</span>機能停止、通信制限、設定変更</td>
      <td role="cell" headers="sg-workaround-patch-row-3 sg-workaround-patch-col-3"><span class="study-comparison__label" aria-hidden="true">パッチ</span>修正プログラム適用、アップデート</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-workaround-patch-row-4">注意点</th>
      <td role="cell" headers="sg-workaround-patch-row-4 sg-workaround-patch-col-2"><span class="study-comparison__label" aria-hidden="true">ワークアラウンド</span>リスクは残る</td>
      <td role="cell" headers="sg-workaround-patch-row-4 sg-workaround-patch-col-3"><span class="study-comparison__label" aria-hidden="true">パッチ</span>適用検証や業務影響確認が必要</td>
    </tr>
  </tbody>
</table>

ワークアラウンドの例としては、次のようなものがあります。

- 脆弱な機能を一時的に無効化する
- 外部からのアクセスをファイアウォールで制限する
- 特定の通信ポートを閉じる
- 管理画面へのアクセス元を限定する
- 設定を変更して危険な処理を避ける
- 監視を強化して悪用の兆候を早く見つける

ここで重要なのは、ワークアラウンドは「何もしない」ではないという点です。  
正式なパッチが出るまで、またはパッチ適用が完了するまでの間に、リスクを下げるための現実的な管理策です。

## どんな場面で使う？
ワークアラウンドは、すぐにパッチを適用できない場面で使います。

代表的な場面は、次のとおりです。

- パッチがまだ提供されていない
- パッチはあるが、業務システムへの影響確認が終わっていない
- すぐに再起動できない重要システムである
- パッチ適用により既存システムが動かなくなるおそれがある
- 脆弱性の悪用が確認されており、早急にリスクを下げたい

SG試験では、ワークアラウンドは「リスク低減」の一種として考えると分かりやすいです。

例えば、次のような判断です。

<table class="study-comparison study-comparison--stack" id="sg-workaround-situations" role="table" aria-label="状況別の適切な考え方">
  <thead role="rowgroup">
    <tr role="row"><th scope="col" role="columnheader" id="sg-workaround-situations-col-1">状況</th><th scope="col" role="columnheader" id="sg-workaround-situations-col-2">適切な考え方</th></tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-workaround-situations-row-1">パッチをすぐ適用できる</th>
      <td role="cell" headers="sg-workaround-situations-row-1 sg-workaround-situations-col-2"><span class="study-comparison__label" aria-hidden="true">適切な考え方</span>原則としてパッチ適用を検討する</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-workaround-situations-row-2">パッチ適用に時間がかかる</th>
      <td role="cell" headers="sg-workaround-situations-row-2 sg-workaround-situations-col-2"><span class="study-comparison__label" aria-hidden="true">適切な考え方</span>ワークアラウンドで暫定的にリスクを下げる</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-workaround-situations-row-3">パッチがまだない</th>
      <td role="cell" headers="sg-workaround-situations-row-3 sg-workaround-situations-col-2"><span class="study-comparison__label" aria-hidden="true">適切な考え方</span>回避策、アクセス制限、監視強化などを検討する</td>
    </tr>
    <tr role="row">
      <th scope="row" role="rowheader" id="sg-workaround-situations-row-4">業務停止が大きい</th>
      <td role="cell" headers="sg-workaround-situations-row-4 sg-workaround-situations-col-2"><span class="study-comparison__label" aria-hidden="true">適切な考え方</span>リスクと業務影響を比較して段階的に対応する</td>
    </tr>
  </tbody>
</table>

ただし、ワークアラウンドを実施したからといって、パッチ管理が不要になるわけではありません。  
ワークアラウンドは、正式な修正までのつなぎとして管理します。

## よくある誤解・混同
ワークアラウンドは、パッチ、設定変更、リスク受容と混同しやすい用語です。

### 誤解1：ワークアラウンドで脆弱性は完全に解消される
これは誤りです。  
ワークアラウンドは、脆弱性そのものを修正するとは限りません。

例えば、危険な機能を一時的に無効化しても、ソフトウェア内部の欠陥が修正されたわけではありません。  
根本的には、パッチ適用やアップデートが必要です。

### 誤解2：パッチがあるなら、検証せずすぐ適用すればよい
これも注意が必要です。  
重大な脆弱性では迅速な対応が必要ですが、本番環境では業務影響の確認も必要です。

SG試験では、単純に「すぐ全台へ適用する」よりも、次のような現実的な運用が問われます。

- 影響を受ける資産を確認する
- 重要度と緊急度を判断する
- 検証環境で確認する
- 適用計画を立てる
- すぐ適用できない場合はワークアラウンドを行う

### 誤解3：ワークアラウンドはリスク受容と同じ
ワークアラウンドは、何もしないリスク受容とは違います。

- ワークアラウンド：暫定的にリスクを下げる
- リスク受容：リスクを認識したうえで受け入れる

ワークアラウンドは、リスクを下げるために具体的な対策を行う点がポイントです。

### 誤解4：ワークアラウンドは必ず安全
ワークアラウンドにも限界があります。  
設定変更により業務機能が使えなくなったり、別の運用ミスが増えたりする可能性もあります。

そのため、実施するときは次の点を確認します。

- どのリスクを下げる対策なのか
- 業務への影響はどの程度か
- いつまで暫定対応を続けるのか
- パッチ適用の予定はあるか
- 実施後に監視や確認を行うか

SG試験では、「暫定対策をしたので完了」とする選択肢には注意します。  
ワークアラウンド後も、パッチ適用や恒久対策まで追跡する必要があります。

## まとめ（試験直前用）
- ワークアラウンドは、**パッチ適用までの暫定的な回避策**です。
- 脆弱性そのものを直すのは、原則としてパッチやアップデートです。
- パッチをすぐ適用できない場合に、通信制限、機能停止、設定変更などでリスクを下げます。
- ワークアラウンドはリスク受容ではなく、リスク低減のための具体的対策です。
- SG試験では、**根本対策か暫定対策か**を確認して選択肢を切り分けます。

{% include sg_article_footer.html %}
