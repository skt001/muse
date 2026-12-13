# Shift_JIS — 規則

出典: WHATWG Encoding Standard https://encoding.spec.whatwg.org/ の Shift_JIS 復号器（12.3.1 節）と索引 jis0208。対応表の正本は WHATWG の索引と復号器です。

出典ファイル: `WHATWG Encoding Standard の該当節`（10 項目）。項目は出典の出現順です。各項目の冒頭に出典ファイルと項目スラッグを示します。生成日: 2026-12-12。

## 1バイト: ASCII バイト範囲（0x00–0x7F）

<!-- source: encoding-spec.html -->
<!-- item: rule-ascii-byte -->

**分類:** 規則（Shift_JIS）

### 書式

`0x00–0x7F → U+0000–U+007F`

### 説明

WHATWG Shift_JIS 復号器（12.3.1 節）は、先行バイトを持たない状態で ASCII バイト（0x00–0x7F）を受け取ると、バイト値と等しいコードポイントを返します。

この範囲には `0x5C`（U+005C）と `0x7E`（U+007E）も含まれます。復号器の段階では円記号やオーバーラインへの対応は行われません。JIS X 0201 の表との違いは「表間の違い」の項目に記します。

<!-- /item: rule-ascii-byte -->

## 1バイト: 0x80 → U+0080

<!-- source: encoding-spec.html -->
<!-- item: rule-byte-80 -->

**分類:** 規則（Shift_JIS）

### 書式

`0x80 → U+0080`

### 説明

WHATWG Shift_JIS 復号器（12.3.1 節）は、ASCII バイトのほかに `0x80` を単独で受け取り、U+0080 を返します。

比較表 CP932.TXT では `0x80` は未定義とされています。SHIFTJIS.TXT にも対応はありません。

<!-- /item: rule-byte-80 -->

## 1バイト: 半角カタカナ（0xA1–0xDF）

<!-- source: encoding-spec.html -->
<!-- item: rule-halfwidth-katakana -->

**分類:** 規則（Shift_JIS）

### 書式

`0xA1–0xDF → U+FF61–U+FF9F`

### 説明

WHATWG Shift_JIS 復号器（12.3.1 節）は、先行バイトを持たない状態で `0xA1`–`0xDF` を受け取ると、U+FF61−0xA1+バイト値 を返します。対応するコードポイントの範囲は U+FF61–U+FF9F です。

これは JIS X 0201 の半角カタカナの範囲です。

<!-- /item: rule-halfwidth-katakana -->

## 2バイト文字の先行バイトの範囲

<!-- source: encoding-spec.html -->
<!-- item: rule-lead-byte -->

**分類:** 規則（Shift_JIS）

### 書式

`0x81–0x9F、0xE0–0xFC`

### 説明

WHATWG Shift_JIS 復号器（12.3.1 節）は、先行バイトを持たない状態で `0x81`–`0x9F` または `0xE0`–`0xFC` を受け取ると、そのバイトを先行バイトとして保持します。

先行バイトの次に来るバイトは後続バイトとして扱われ、2バイトで1文字を決めます。

<!-- /item: rule-lead-byte -->

## 後続バイトの範囲とポインタの計算

<!-- source: encoding-spec.html -->
<!-- item: rule-trail-and-pointer -->

**分類:** 規則（Shift_JIS）

### 書式

`ポインタ = (先行 − 先行オフセット) × 188 + 後続 − オフセット`

### 説明

WHATWG Shift_JIS 復号器（12.3.1 節）では、後続バイトは `0x40`–`0x7E` または `0x80`–`0xFC` の範囲にあるときに2バイト文字として扱われます。

ポインタは次のように求めます。先行オフセットは、先行バイトが `0x9F` 以下なら `0x81`、そうでなければ `0xC1` です。オフセットは、後続バイトが `0x7F` 未満なら `0x40`、そうでなければ `0x41` です。

後続バイトとして読み取られたバイトは、単独の文字としては扱われません。後続バイトの値には ASCII の記号と同じ値が含まれます。

<!-- /item: rule-trail-and-pointer -->

## EUDC 範囲（ポインタ 8836–10715）

<!-- source: encoding-spec.html -->
<!-- item: rule-eudc -->

**分類:** 規則（Shift_JIS）

### 書式

`U+E000 − 8836 + ポインタ`

### 説明

WHATWG Shift_JIS 復号器（12.3.1 節）は、ポインタが 8836–10715 の範囲にある場合、索引を引く前に U+E000−8836+ポインタ を返すと定めています。仕様はこの範囲を Windows の互換機能として EUDC と呼んでいます。

対応するコードポイントの範囲は U+E000–U+E757 です。比較表 SHIFTJIS.TXT と CP932.TXT のいずれにも、この範囲の対応はありません。

<!-- /item: rule-eudc -->

## 索引 jis0208 の参照

<!-- source: encoding-spec.html -->
<!-- item: rule-index-lookup -->

**分類:** 規則（Shift_JIS）

### 書式

`ポインタ → 索引 jis0208 のコードポイント`

### 説明

ポインタが EUDC 範囲（8836–10715）にない場合、WHATWG Shift_JIS 復号器（12.3.1 節）は、索引 jis0208 のそのポインタの項目を引き、項目が空でなければそのコードポイントを返します。

索引 jis0208 は `indexes.json` の配列で、ポインタ 0 が先頭です。ポインタが 8836 未満の範囲は、ポインタ = (区−1) × 94 + (点−1) の順序で JIS X 0208 の区と点に対応します。ポインタが 10715 を超える範囲にも索引の項目があり、2バイト文字として返されます。

<!-- /item: rule-index-lookup -->

## 誤りとなるバイト列の扱い

<!-- source: encoding-spec.html -->
<!-- item: rule-error-handling -->

**分類:** 規則（Shift_JIS）

### 書式

`0xFD–0xFF の単独バイト、後続バイトの範囲外、終端途切れ`

### 説明

WHATWG Shift_JIS 復号器（12.3.1 節）が誤り（error）を返すのは、主に次の場合です。先行バイトを持たない状態で `0xFD`–`0xFF` を受け取った場合。先行バイトの後に後続バイトの範囲（0x40–0x7E、0x80–0xFC）にないバイトが来た場合。先行バイトを保持したまま入力が終わった場合です。

後続バイトの範囲外のバイトが ASCII バイトである場合は、そのバイトをキューに戻して再処理します。このとき2バイト文字は成立せず、誤りが1回返されます。

誤りを返したときに上位の復号手順が置換文字 U+FFFD を出力するかどうかは、WHATWG Encoding Standard の第7章の復号手順（replacement モード）が定めます。本リファレンスの対応表には、誤りとなるバイト列の対応は収めていません。

<!-- /item: rule-error-handling -->

## 符号化器における非対称な対応

<!-- source: encoding-spec.html -->
<!-- item: rule-encoder-asymmetry -->

**分類:** 規則（Shift_JIS）

### 書式

`U+00A5 → 0x5C、U+203E → 0x7E、U+2212 → U+FF0D への変換`

### 説明

WHATWG Shift_JIS 符号器（12.3.2 節）は、復号器とは異なる対応を定めています。U+00A5（¥）を符号化すると `0x5C` になり、U+203E（‾）を符号化すると `0x7E` になります。

また U+2212（−）は符号化の前に U+FF0D（－）に置き換えられます。

このため、符号化してから復号すると元のコードポイントに戻らない場合があります。たとえば U+00A5 を符号化した `0x5C` を復号すると U+005C になります。本リファレンスの対応表は復号器の対応（バイト列 → コードポイント）で構成しています。

<!-- /item: rule-encoder-asymmetry -->

## WHATWG における Shift_JIS のラベル

<!-- source: encoding-spec.html -->
<!-- item: rule-labels -->

**分類:** 規則（Shift_JIS）

### 書式

`csshiftjis、ms932、ms_kanji、shift-jis、shift_jis、sjis、windows-31j、x-sjis`

### 説明

WHATWG Encoding Standard 第4.2節の名前とラベルの表では、`csshiftjis`、`ms932`、`ms_kanji`、`shift-jis`、`shift_jis`、`sjis`、`windows-31j`、`x-sjis` のラベルが Shift_JIS に対応します。

ラベルは前後の ASCII 空白を取り除き、ASCII の大文字小文字を区別せずに照合されます（同節）。

<!-- /item: rule-labels -->
