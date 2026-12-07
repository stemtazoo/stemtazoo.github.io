---
layout: page
title: ASCII・Shift_JIS・EUC・Unicodeの違い｜文字コードの見分け方【基本情報技術者試験】
description: ASCII、Shift_JIS、EUC、Unicodeの特徴を、英数字、日本語、UNIX、世界共通という判断軸で整理し、基本情報技術者試験の選択肢を切る方法を解説します。
permalink: /fe/character-encoding/
tags: [fe, fe-technology, computer-system, character-encoding]
fe_section: テクノロジ系
fe_subsection: コンピュータ構成要素
fe_order: 95
image:
  path: https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/character-encoding.png
  width: 1734
  height: 907
  alt: "文字コードの見分け方。ASCIIは英数字・記号、Shift_JISは日本語、EUCはUNIX系、Unicodeは世界中の文字を扱うための規格。"
date: 2026-08-24
last_modified_at: 2026-12-07
---

## まず結論

文字コードの問題では、細かい歴史を暗記するより、**どの文字を扱うための仕組みか**で切り分けると判断しやすくなります。

```text
英字・数字・記号・制御文字
→ ASCII

日本語とASCII系文字を扱う
→ Shift_JIS

UNIX系で使われた日本語文字コード
→ EUC

世界中の文字を統一的に扱う
→ Unicode
```

基本情報技術者試験では、まずこの4つの対応を押さえておけば、選択肢をかなり絞れます。

## 直感的な説明

コンピュータは、文字そのものを理解しているわけではありません。

文字に番号を割り当てて、その番号を使って処理しています。

例えば、アルファベットの `A` にある番号を割り当て、`B` には別の番号を割り当てる、という考え方です。

この「どの文字に、どの番号を割り当てるか」を決めた仕組みが文字コードです。

文字コードには目的や歴史の違いがあります。次の図で、4種類の見分け方を整理しましょう。

<figure style="margin:16px 0 20px;">
  <img src="https://filedn.com/lT3xytsFKGXmaz5GJGqwvRz/stemtazoo/eyecatch/fe/character-encoding.png" alt="文字コードの4種類の見分け方。ASCIIは英数字・記号、Shift_JISは日本語も扱う、EUCはUNIX系、Unicodeは世界中の文字に対応する。" width="1734" height="907" loading="lazy" decoding="async" style="display:block;width:100%;max-width:100%;height:auto;">
</figure>

## 定義・仕組み

### ASCII

ASCIIは、英字、数字、記号、制御文字などを表すための基本的な文字コードです。

標準ASCIIは7ビットで、128種類の値を表します。

```text
英字
数字
記号
改行やタブなどの制御文字
```

を扱います。

**漢字を表すための規定はありません。**

FE試験では、

```text
ASCII
→ 英数字・記号・制御文字
→ 漢字は扱わない
```

と判断できれば十分です。

### Shift_JIS

Shift_JISは、日本語を扱うために広く使われてきた文字コードです。

ASCII系の1バイト文字や半角カタカナと、漢字・ひらがななどの2バイト文字を組み合わせて扱えるのが特徴です。

```text
英数字
＋
ひらがな・カタカナ・漢字
```

を同じデータ中で扱えます。

古いWindows環境や日本語向けソフトウェアなどでよく使われてきました。

### EUC

EUCは、Extended UNIX Codeの略で、UNIX系システムで複数の文字集合を扱うために使われてきた符号化方式です。

日本ではEUC-JPが使われました。

FE試験では、

```text
UNIX系
→ EUC
```

という対応が重要です。

ただし、EUCそのものを「世界共通の文字コード」と考えるのは誤りです。

### Unicode

Unicodeは、世界中の文字を統一的に扱えるように、それぞれの文字へ共通の番号を割り当てるための規格です。

```text
日本語
英語
中国語
韓国語
その他、多くの言語の文字
```

を一つの文字体系で扱えるようにします。

ここで注意したいのは、**Unicodeを「16ビット固定の文字コード」と覚えないこと**です。

Unicodeは文字に番号を割り当てる仕組みで、その番号を実際のバイト列として表す方法には、UTF-8やUTF-16などがあります。

UTF-8で3バイトの文字を6ビットずつ取り出して符号化する手順は、[UTF-8の3バイト符号化](/fe/utf8-three-byte-encoding/)で具体例とともに確認できます。

```text
Unicode
→ 文字に共通の番号を割り当てる考え方・規格

UTF-8 / UTF-16
→ Unicodeの文字をバイト列として表現する方法
```

古い試験問題では「16ビット以上の符号体系」のような説明がUnicodeを指す場合がありますが、現在の理解としては、**世界中の文字を共通に扱う規格**と押さえる方が安全です。

### UCS-2とUTF-16の違い

**UCS-2は、1文字を固定2バイト（16ビット）で表す古い方式**です。ただし、扱えるのはUnicodeの**基本多言語面（BMP）**に含まれる文字に限られます。現在は古い用語として扱われ、すべてのUnicode文字を表せる方式ではありません。

一方、**UTF-16は2バイトまたは4バイト**を使います。BMPの多くの文字は2バイトで表し、BMPの外にある文字は**サロゲートペア**（16ビット単位を2個組み合わせる仕組み）によって4バイトで表します。

| 方式 | 1つのUnicode符号位置を表す長さ | 見分けるポイント |
|---|---|---|
| **UCS-2** | **固定2バイト** | BMP外の文字は表せない（現在は旧方式） |
| UTF-8 | 1～4バイト | 英数字は通常1バイト、日本語は多くが3バイト |
| **UTF-16** | **2または4バイト** | BMP外の文字にはサロゲートペアを使用 |
| UTF-32 | 固定4バイト | 符号位置を32ビットで表現する |

例えば「A」「漢」はUCS-2でも2バイトで表現できますが、絵文字「😀」（U+1F600）はBMPの外にあるためUCS-2では表現できません。UTF-16ならサロゲートペアで4バイトです。

ここでいうバイト数は、**1つのUnicode符号位置を表す場合**の話です。複数の符号位置を組み合わせて表示する文字列では、見た目の1文字とバイト数が単純には対応しないこともあります。

一次情報：[Unicode Consortium「UTF-8, UTF-16, UTF-32 & BOM FAQ」](https://www.unicode.org/faq/utf_bom.html)（UCS-2とUTF-16の違いを説明）、[Unicode用語集](https://www.unicode.org/glossary/)（UCS-2・UTF-16の定義）。

### 同じ文字でもバイト列が違う

文字に割り当てられた番号と、保存するときのバイト列は区別しましょう。例えば「あ」のUnicode符号位置は U+3042 ですが、UTF-8で保存すると E3 81 82 になります。

次の表は、各方式で保存したときのバイト列を16進数で示しています。16進数2桁が1バイト（8ビット）です。ASCII自体は7ビットの規格ですが、ここでは1バイトに格納した場合を示します。

<div style="overflow-x:auto;max-width:100%;" tabindex="0" role="region" aria-label="文字コードのバイト列比較" markdown="1">

| 文字 | ASCII | Shift_JIS | EUC-JP | UTF-8 |
|---|---|---|---|---|
| A | 41 | 41 | 41 | 41 |
| あ | 非対応 | 82 A0 | A4 A2 | E3 81 82 |
| 漢 | 非対応 | 8A BF | B4 C1 | E6 BC A2 |
| 😀 | 非対応 | 非対応 | 非対応 | F0 9F 98 80 |

</div>

※標準的な各符号化方式での例です。UnicodeそのものとUTF-8を混同しないようにしましょう。

### 触って覚える：文字コードごとのバイト列

「A」から「あ」に変えると、どの方式で表現できなくなるでしょうか。文字を選び、バイト列とバイト数を比べてみましょう。

<link rel="stylesheet" href="{{ '/assets/css/fe-visualizer.css' | relative_url }}?v=20261207-encoding">
<div class="fe-learning-demo" data-fe-encoding-demo hidden>
  <label for="fe-encoding-char"><strong>比較する文字</strong></label>
  <select id="fe-encoding-char" style="display:block;width:100%;max-width:18rem;min-height:44px;font:inherit;color:inherit;background:transparent;margin:.5rem 0 1rem;">
    <option value="A">A（英字）</option>
    <option value="あ">あ（ひらがな）</option>
    <option value="漢">漢（漢字）</option>
    <option value="😀">😀（絵文字）</option>
  </select>
  <div role="status" aria-live="polite" aria-atomic="true">
    <p>Unicode符号位置：<strong data-fe-encoding-point>U+0041</strong></p>
    <div data-fe-encoding-rows></div>
    <p data-fe-encoding-note>英字Aは4方式で同じバイト列になります。</p>
  </div>
</div>
<script src="{{ '/assets/js/fe-character-encoding.js' | relative_url }}?v=20261207" defer></script>

同じ「あ」でも、Shift_JISとEUC-JPでは2バイトの値が異なり、UTF-8では3バイトになります。受信側が別の方式として解釈すると、文字化けや復号エラーが起こることがあります。

バイト列を2進数と16進数で読み取る練習には、[文字コード表の読み方](/fe/character-code-table/)が役立ちます。

## 科目Aでどう出る？

科目Aでは、各文字コードの特徴を入れ替えた選択肢がよく出ます。

まず、次の判断表を使います。

| 問題文の表現 | 判断 |
|---|---|
| 英字・数字・記号・制御文字 | ASCII |
| 漢字に関する規定がない | ASCII |
| 日本語とASCII系文字を混在 | Shift_JIS |
| UNIX系で使われた | EUC |
| 世界中の文字を統一的に扱う | Unicode |
| UTF-8やUTF-16 | Unicodeの符号化方式 |
| **UCS-2・固定2バイト** | **古いUnicode系の表現方式** |
| **UTF-16・サロゲートペア** | **BMP外の文字を4バイトで表現** |

### まず「何を扱う仕組みか」を見る

```text
英数字だけ？
→ ASCII

日本語を扱う？
→ Shift_JIS / EUC を疑う

世界中の文字？
→ Unicode
```

そのあとで、

```text
UNIXという語がある
→ EUC

ASCII系と日本語を混在
→ Shift_JIS
```

と絞ると判断しやすくなります。ただし、日本語と英数字を混在できる方式はShift_JISだけではありません。UNIX系という由来や世界共通の文字体系という目的も合わせて判断しましょう。

## どんな場面で使う？

文字コードは、文字データを保存したり、別のシステムへ渡したりするときに関係します。

例えば、次のような場面です。

- CSVファイルを開いたら文字化けした
- 古いシステムのShift_JISデータをWebシステムへ移行する
- UNIX系システムからEUC-JPのファイルを受け取る
- WebページをUTF-8で表示する
- 異なる国の文字を一つのシステムで扱う

実務では、送る側と受け取る側で文字コードの認識が違うと、文字化けが起こります。

```text
送信側：Shift_JIS
受信側：UTF-8として解釈
↓
文字化け
```

文字コードの違いは、単なる試験用語ではなく、実際のデータ交換でも重要です。

## よくある誤解・混同

### ASCIIは日本語も扱える

誤りです。

ASCIIは英字、数字、記号、制御文字などを扱いますが、漢字を表す規定はありません。

```text
ASCII
→ 英数字中心
→ 漢字なし
```

### EUCは世界共通の文字コード

誤りです。

「世界中の文字を共通に扱う」という説明はUnicodeです。

EUCは、UNIX系で複数の文字集合を扱うために使われてきた方式です。

### Shift_JISはUNIXの標準文字コード

誤りです。

```text
UNIX系
→ EUC

日本語とASCII系文字の混在
→ Shift_JIS
```

と切り分けます。

### Unicodeは16ビット固定

この覚え方は避けた方が安全です。

UnicodeにはUTF-8、UTF-16、UTF-32など複数の符号化方式があります。

**UCS-2が固定2バイト**なのと、**Unicode全体が固定2バイト**なのは別です。また、UCS-2とUTF-16の2バイト表現は共通する部分がありますが、UCS-2はサロゲートペアによるBMP外の文字表現には対応しません。

試験では、Unicodeの本質を次のように押さえます。

> **世界中の文字を統一的に扱うための文字体系。**

### UnicodeとUTF-8は同じ

同じではありません。

```text
Unicode
→ 文字に番号を割り当てる規格

UTF-8
→ その番号をバイト列として表現する方式
```

この違いは、文字コード問題で一段深い選択肢が出たときに役立ちます。

## まとめ（試験直前用）

- ASCII：英字・数字・記号・制御文字。漢字は扱わない
- Shift_JIS：日本語とASCII系文字を扱う。日本語環境で広く利用された
- EUC：UNIX系で使われてきた。日本ではEUC-JPが代表的
- Unicode：世界中の文字を統一的に扱う規格
- UTF-8 / UTF-16：Unicodeを実際のバイト列にする符号化方式
- **UCS-2は固定2バイト（BMP内のみ）、UTF-16は2または4バイト**
- 「UNIX」ならEUC、「世界共通」ならUnicodeを疑う
- Unicodeを「16ビット固定」と暗記しない

試験直前には、次の4つで切り分けてください。

```text
英数字 → ASCII
日本語＋ASCII → Shift_JIS
UNIX → EUC
世界共通 → Unicode
```

{% include fe_article_footer.html %}
