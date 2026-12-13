# ASCII — 表間の違い

出典: RFC 20 https://www.rfc-editor.org/rfc/rfc20.txt （ASCII format for Network Interchange）。対応表の正本は RFC 20 です。

出典ファイル: `RFC 20 と JIS0201.TXT の比較`（2 項目）。項目は出典の出現順です。各項目の冒頭に出典ファイルと項目スラッグを示します。生成日: 2026-12-12。

## 0x5C の対応の違い（YEN SIGN）

<!-- source: JIS0201.TXT -->
<!-- item: diff-5c -->

**分類:** 表間の違い（ASCII）

### 書式

`0x5C`

### 表間の違い

| 項目 | RFC 20（正本） | JIS0201.TXT |
|---|---|---|
| Unicode コードポイント | U+005C（\） | U+00A5（¥） |

### 説明

バイト列 `0x5C` について、正本の RFC 20 は U+005C（\） を示しますが、比較表 JIS0201.TXT は U+00A5（¥） を示します（YEN SIGN）。本リファレンスの対応表では正本の U+005C を採ります。

<!-- /item: diff-5c -->

## 0x7E の対応の違い（OVERLINE）

<!-- source: JIS0201.TXT -->
<!-- item: diff-7e -->

**分類:** 表間の違い（ASCII）

### 書式

`0x7E`

### 表間の違い

| 項目 | RFC 20（正本） | JIS0201.TXT |
|---|---|---|
| Unicode コードポイント | U+007E（~） | U+203E（‾） |

### 説明

バイト列 `0x7E` について、正本の RFC 20 は U+007E（~） を示しますが、比較表 JIS0201.TXT は U+203E（‾） を示します（OVERLINE）。本リファレンスの対応表では正本の U+007E を採ります。

<!-- /item: diff-7e -->
