# ASCII — 規則

出典: RFC 20 https://www.rfc-editor.org/rfc/rfc20.txt （ASCII format for Network Interchange）。対応表の正本は RFC 20 です。

出典ファイル: `RFC 20 本文ほか`（2 項目）。項目は出典の出現順です。各項目の冒頭に出典ファイルと項目スラッグを示します。生成日: 2026-12-12。

## 7ビット符号と8ビットバイトへの埋め込み

<!-- source: rfc20.txt -->
<!-- item: rule-7bit -->

**分類:** 規則（ASCII）

### 書式

`高位ビット b7 = 0（7ビットの符号を8ビットバイトに埋め込む）`

### 説明

RFC 20 の冒頭は、標準の7ビット ASCII を8ビットバイトに埋め込み、高位ビットを常に0にすることを提案しています。

第3節では、7ビットの文字表現（b7 が高位ビット、b1 が低位ビット）と、列（column）と行（row）による位置の表し方（例: 文字 K は4/11）を示しています。列はビット b7、b6、b5 を合わせた数、行はビット b4、b3、b2、b1 を合わせた数です。

本リファレンスの対応表は、この7ビットの符号（0x00–0x7F）と Unicode コードポイントの対応です。

<!-- /item: rule-7bit -->

## WHATWG における ASCII ラベルの扱い

<!-- source: encoding-spec.html -->
<!-- item: rule-whatwg-labels -->

**分類:** 規則（ASCII）

### 書式

`ascii、us-ascii 等のラベル → windows-1252`

### 説明

WHATWG Encoding Standard 第4.2節の名前とラベルの表では、`ascii`、`us-ascii`、`iso-8859-1`、`latin1` などのラベルは encoding 名 windows-1252 に対応します。

したがって WHATWG の名前解決で ASCII 系ラベルを使うと、0x00–0x7F の範囲だけでなく 0x80–0xFF を含む windows-1252 全体の復号器が選ばれます。本リファレンスの ASCII リファレンスの正本は RFC 20 であり、取り込み範囲は 0x00–0x7F のみに限ります。

<!-- /item: rule-whatwg-labels -->
