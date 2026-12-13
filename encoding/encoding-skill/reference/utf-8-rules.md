# UTF-8 — 規則

出典: RFC 3629 https://www.rfc-editor.org/rfc/rfc3629.txt （第3節の表と第4節の ABNF）。正本は RFC 3629 です。

出典ファイル: `RFC 3629 第4節ほか`（13 項目）。項目は出典の出現順です。各項目の冒頭に出典ファイルと項目スラッグを示します。生成日: 2026-12-12。

## ABNF の生成 UTF8-octets

<!-- source: rfc3629.txt -->
<!-- item: abnf-octets -->

**分類:** 規則（UTF-8）

### 書式

`UTF8-octets = *( UTF8-char )`

### 説明

RFC 3629 第4節の ABNF では、`UTF8-octets` は `*( UTF8-char )` と定義されます。

UTF-8 文字列は UTF8-char の繰り返しとして定義されます。

<!-- /item: abnf-octets -->

## ABNF の生成 UTF8-char

<!-- source: rfc3629.txt -->
<!-- item: abnf-char -->

**分類:** 規則（UTF-8）

### 書式

`UTF8-char = UTF8-1 / UTF8-2 / UTF8-3 / UTF8-4`

### 説明

RFC 3629 第4節の ABNF では、`UTF8-char` は `UTF8-1 / UTF8-2 / UTF8-3 / UTF8-4` と定義されます。

1文字は UTF8-1 から UTF8-4 のいずれか1つで表されます。

<!-- /item: abnf-char -->

## ABNF の生成 UTF8-1

<!-- source: rfc3629.txt -->
<!-- item: abnf-1 -->

**分類:** 規則（UTF-8）

### 書式

`UTF8-1 = %x00-7F`

### 説明

RFC 3629 第4節の ABNF では、`UTF8-1` は `%x00-7F` と定義されます。

0x00–0x7F は US-ASCII の範囲と一致します。プレーンな ASCII 文字列はそのまま有効な UTF-8 文字列です（第1節）。

<!-- /item: abnf-1 -->

## ABNF の生成 UTF8-2

<!-- source: rfc3629.txt -->
<!-- item: abnf-2 -->

**分類:** 規則（UTF-8）

### 書式

`UTF8-2 = %xC2-DF UTF8-tail Yergeau Standards Track [Page 5] RFC 3629 UTF-8 November 2003`

### 説明

RFC 3629 第4節の ABNF では、`UTF8-2` は `%xC2-DF UTF8-tail Yergeau Standards Track [Page 5] RFC 3629 UTF-8 November 2003` と定義されます。

先行バイトが `%xC2-DF` であるため、`%xC0` と `%xC1` を先頭とする列（過長表現）は文法で除かれます。

<!-- /item: abnf-2 -->

## ABNF の生成 UTF8-3

<!-- source: rfc3629.txt -->
<!-- item: abnf-3 -->

**分類:** 規則（UTF-8）

### 書式

`UTF8-3 = %xE0 %xA0-BF UTF8-tail / %xE1-EC 2( UTF8-tail ) / %xED %x80-9F UTF8-tail / %xEE-EF 2( UTF8-tail )`

### 説明

RFC 3629 第4節の ABNF では、`UTF8-3` は `%xE0 %xA0-BF UTF8-tail / %xE1-EC 2( UTF8-tail ) / %xED %x80-9F UTF8-tail / %xEE-EF 2( UTF8-tail )` と定義されます。

第2バイトの範囲が先行バイトごとに分かれています。`%xE0` の後に `%xA0-BF` が続くことで U+0800 未満の過長表現を除き、`%xED` の後に `%x80-9F` が続くことでサロゲート U+D800–U+DFFF を除きます。

<!-- /item: abnf-3 -->

## ABNF の生成 UTF8-4

<!-- source: rfc3629.txt -->
<!-- item: abnf-4 -->

**分類:** 規則（UTF-8）

### 書式

`UTF8-4 = %xF0 %x90-BF 2( UTF8-tail ) / %xF1-F3 3( UTF8-tail ) / %xF4 %x80-8F 2( UTF8-tail )`

### 説明

RFC 3629 第4節の ABNF では、`UTF8-4` は `%xF0 %x90-BF 2( UTF8-tail ) / %xF1-F3 3( UTF8-tail ) / %xF4 %x80-8F 2( UTF8-tail )` と定義されます。

`%xF0` の後に `%x90-BF` が続くことで U+10000 未満の過長表現を除き、`%xF4` の後に `%x80-8F` が続くことで U+10FFFF を超える列を除きます。

<!-- /item: abnf-4 -->

## ABNF の生成 UTF8-tail

<!-- source: rfc3629.txt -->
<!-- item: abnf-tail -->

**分類:** 規則（UTF-8）

### 書式

`UTF8-tail = %x80-BF`

### 説明

RFC 3629 第4節の ABNF では、`UTF8-tail` は `%x80-BF` と定義されます。

継続バイトは第2バイト以降のすべての位置で `%x80-BF` です。

<!-- /item: abnf-tail -->

## サロゲートの禁止（U+D800–U+DFFF）

<!-- source: rfc3629.txt -->
<!-- item: rule-surrogates -->

**分類:** 規則（UTF-8）

### 書式

`U+D800–U+DFFF は UTF-8 では符号化しません`

### 説明

RFC 3629 第3節は、U+D800–U+DFFF の文字番号を UTF-8 で符号化することを禁止しています。これらは UTF-16 のサロゲート対のために予約された値であり、文字を直接表すものではありません。

UTF-16 のデータから UTF-8 へ符号化する場合は、先に文字番号へ復号してから符号化する必要があります（同節）。

<!-- /item: rule-surrogates -->

## 過長表現と不正な先行バイトの禁止

<!-- source: rfc3629.txt -->
<!-- item: rule-overlong -->

**分類:** 規則（UTF-8）

### 書式

`C0、C1、F5–FF は現れません。過長表現は不正です`

### 説明

RFC 3629 第1節は、オクテット値 C0、C1、F5–FF が UTF-8 の流れに現れることは決してないと述べています。

第3節は、復号の実装が不正な列の復号から保護されなければならないと要求しています。単純な実装が過長表現 C0 80 を U+0000 と読んだり、サロゲート対の列を1つの文字番号と読んだりする例が同節に示されています。不正な列の復号はセキュリティ上の問題になり得ます（同節は第10節を参照するよう案内しています）。

<!-- /item: rule-overlong -->

## CESU-8 との違い

<!-- source: rfc3629.txt -->
<!-- item: rule-cesu8 -->

**分類:** 規則（UTF-8）

### 書式

`CESU-8 は有効な UTF-8 ではありません`

### 説明

RFC 3629 第3節は、CESU-8 を UTF-8 に似た符号化でありインターネットでの使用を意図しないものだと説明しています。CESU-8 は文字番号ではなく UTF-16 のコード値（16ビット量）を符号化するため、U+FFFF を超える文字では結果が UTF-8 と異なります。CESU-8 の符号化は有効な UTF-8 ではありません（同節）。

<!-- /item: rule-cesu8 -->

## ASCII との互換性

<!-- source: rfc3629.txt -->
<!-- item: rule-ascii-compat -->

**分類:** 規則（UTF-8）

### 書式

`U+0000–U+007F はオクテット 00–7F に対応します`

### 説明

RFC 3629 第1節によれば、U+0000–U+007F（US-ASCII の範囲）はオクテット 00–7F に対応します。その帰結として、プレーンな ASCII 文字列はそのまま有効な UTF-8 文字列です。

また US-ASCII のオクテット値は、UTF-8 で符号化された文字の流れの中で他の場所に現れることはありません。これにより、US-ASCII 値で解析するファイルシステムやソフトウェアとの互換性が保たれます（同節）。

<!-- /item: rule-ascii-compat -->

## WHATWG UTF-8 復号器との関係

<!-- source: encoding-spec.html -->
<!-- item: rule-whatwg-decoder -->

**分類:** 規則（UTF-8）

### 書式

`error に対する U+FFFD への置き換え（WHATWG の復号手順）`

### 説明

WHATWG Encoding Standard の UTF-8 復号器（8.1.1 節）は、境界の制約について、Unicode の U+FFFD に関する推奨（Best Practices for Using U+FFFD）に一致すると述べています。

復号器が誤り（error）を返した場合、WHATWG の第7章の復号手順は replacement モードで置換文字 U+FFFD を出力します。一方 RFC 3629 は不正な列の復号からの保護を要求しますが、置換文字を指定していません。

本リファレンスの範囲表と ABNF は RFC 3629 を正本として収めています。有効か不正かの範囲は両仕様で一致しますが、不正な列を文字列へ変換する際の置き換え方は仕様ごとに異なります。

<!-- /item: rule-whatwg-decoder -->

## WHATWG における UTF-8 のラベル

<!-- source: encoding-spec.html -->
<!-- item: rule-whatwg-labels -->

**分類:** 規則（UTF-8）

### 書式

`unicode-1-1-utf-8、unicode11utf8、unicode20utf8、utf-8、utf8、x-unicode20utf8`

### 説明

WHATWG Encoding Standard 第4.2節の名前とラベルの表では、`unicode-1-1-utf-8`、`unicode11utf8`、`unicode20utf8`、`utf-8`、`utf8`、`x-unicode20utf8` のラベルが UTF-8 に対応します。

ラベルは前後の ASCII 空白を取り除き、ASCII の大文字小文字を区別せずに照合されます（同節）。

<!-- /item: rule-whatwg-labels -->
