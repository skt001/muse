# EUC-JP — 規則

出典: WHATWG Encoding Standard https://encoding.spec.whatwg.org/ の EUC-JP 復号器（12.1.1 節）と索引 jis0208・jis0212。対応表の正本は WHATWG の索引と復号器です。

出典ファイル: `WHATWG Encoding Standard の該当節`（7 項目）。項目は出典の出現順です。各項目の冒頭に出典ファイルと項目スラッグを示します。生成日: 2026-12-12。

## 1バイト: ASCII バイト範囲（0x00–0x7F）

<!-- source: encoding-spec.html -->
<!-- item: rule-ascii-byte -->

**分類:** 規則（EUC-JP）

### 書式

`0x00–0x7F → U+0000–U+007F`

### 説明

WHATWG EUC-JP 復号器（12.1.1 節）は、先行バイトを持たない状態で ASCII バイト（0x00–0x7F）を受け取ると、バイト値と等しいコードポイントを返します。

この範囲には `0x5C`（U+005C）と `0x7E`（U+007E）も含まれます。復号器の段階では円記号やオーバーラインへの対応は行われません。JIS X 0201 の表との違いは「表間の違い」の項目に記します。

<!-- /item: rule-ascii-byte -->

## 2バイト: 0x8E に続く半角カタカナ

<!-- source: encoding-spec.html -->
<!-- item: rule-halfwidth-8e -->

**分類:** 規則（EUC-JP）

### 書式

`0x8E + 0xA1–0xDF → U+FF61–U+FF9F`

### 説明

WHATWG EUC-JP 復号器（12.1.1 節）は、先行バイト `0x8E` の後に `0xA1`–`0xDF` が続くと、U+FF61−0xA1+バイト値 を返します。

これは JIS X 0201 の半角カタカナを EUC-JP で表す形です。

<!-- /item: rule-halfwidth-8e -->

## 2バイト: JIS X 0208 の範囲

<!-- source: encoding-spec.html -->
<!-- item: rule-jis0208-two-byte -->

**分類:** 規則（EUC-JP）

### 書式

`0xA1–0xFE + 0xA1–0xFE → 索引 jis0208`

### 説明

WHATWG EUC-JP 復号器（12.1.1 節）は、両方のバイトが `0xA1`–`0xFE` の範囲にあるときに、ポインタ = (先行バイト − 0xA1) × 94 + 後続バイト − 0xA1 として索引 jis0208 を引きます。

先行バイトから `0xA0` を引いた値が区、後続バイトから `0xA0` を引いた値が点に対応します。

<!-- /item: rule-jis0208-two-byte -->

## 3バイト: JIS X 0212 の範囲（0x8F で始まる）

<!-- source: encoding-spec.html -->
<!-- item: rule-jis0212-three-byte -->

**分類:** 規則（EUC-JP）

### 書式

`0x8F + 0xA1–0xFE + 0xA1–0xFE → 索引 jis0212`

### 説明

WHATWG EUC-JP 復号器（12.1.1 節）は、先行バイト `0x8F` の後に `0xA1`–`0xFE` のバイトが2つ続く場合に、2バイト目と3バイト目からポインタ = (2バイト目 − 0xA1) × 94 + 3バイト目 − 0xA1 を求めて索引 jis0212 を引きます。

2バイト目から `0xA0` を引いた値が区、3バイト目から `0xA0` を引いた値が点に対応します（JIS X 0212）。

<!-- /item: rule-jis0212-three-byte -->

## 誤りとなるバイト列の扱い

<!-- source: encoding-spec.html -->
<!-- item: rule-error-handling -->

**分類:** 規則（EUC-JP）

### 書式

`0x80–0x8D、0x90–0xA0、0xFF の単独バイト、後続バイトの範囲外、終端途切れ`

### 説明

WHATWG EUC-JP 復号器（12.1.1 節）が誤りを返すのは、主に次の場合です。先行バイトを持たない状態で `0x80`–`0x8D`、`0x90`–`0xA0`、`0xFF` を受け取った場合。先行バイト `0x8E` の後に `0xA1`–`0xDF` の範囲外が来た場合。先行バイト `0x8F` の後に `0xA1`–`0xFE` の範囲外が来た場合。2バイト目と3バイト目の組が `0xA1`–`0xFE` の範囲にない場合。先行バイトを保持したまま入力が終わった場合です。

後続バイトが ASCII バイトである場合はキューに戻して再処理します。誤りを返したときの置換については、WHATWG の第7章の復号手順が定めます。本リファレンスの対応表には誤りのバイト列の対応は収めていません。

<!-- /item: rule-error-handling -->

## 符号化器における非対称な対応

<!-- source: encoding-spec.html -->
<!-- item: rule-encoder-asymmetry -->

**分類:** 規則（EUC-JP）

### 書式

`U+00A5 → 0x5C、U+203E → 0x7E、U+2212 → U+FF0D への変換`

### 説明

WHATWG EUC-JP 符号器（12.1.2 節）は、復号器とは異なる対応を定めています。U+00A5（¥）を符号化すると `0x5C` になり、U+203E（‾）を符号化すると `0x7E` になります。

U+FF61–U+FF9F の半角カタカナは `0x8E` + 1バイトで符号化されます。また U+2212（−）は符号化の前に U+FF0D（－）に置き換えられます。

このため、符号化してから復号すると元のコードポイントに戻らない場合があります。本リファレンスの対応表は復号器の対応（バイト列 → コードポイント）で構成しています。

<!-- /item: rule-encoder-asymmetry -->

## WHATWG における EUC-JP のラベル

<!-- source: encoding-spec.html -->
<!-- item: rule-labels -->

**分類:** 規則（EUC-JP）

### 書式

`cseucpkdfmtjapanese、euc-jp、x-euc-jp`

### 説明

WHATWG Encoding Standard 第4.2節の名前とラベルの表では、`cseucpkdfmtjapanese`、`euc-jp`、`x-euc-jp` のラベルが EUC-JP に対応します。

ラベルは前後の ASCII 空白を取り除き、ASCII の大文字小文字を区別せずに照合されます（同節）。

<!-- /item: rule-labels -->
