---
name: encoding-reference
description: 文字コード（ASCII、Shift_JIS、EUC-JP、UTF-8）の対応表と規則のリファレンス。バイト列と Unicode コードポイントの対応、JIS X 0208・JIS X 0212 の範囲、UTF-8 の範囲表と ABNF、表間で対応が食い違う箇所（波ダッシュや 0x5C・0x7E の扱いなど）を正本どおりに確認する。
---

# 文字コード リファレンス

出典: RFC 20 https://www.rfc-editor.org/rfc/rfc20.txt 、WHATWG Encoding Standard https://encoding.spec.whatwg.org/ 、RFC 3629 https://www.rfc-editor.org/rfc/rfc3629.txt 、Unicode Consortium の対応表 https://www.unicode.org/Public/MAPPINGS/ 。各方式の対応表の正本は方式ごとに明示します（ASCII は RFC 20、Shift_JIS と EUC-JP は WHATWG の索引と復号器、UTF-8 は RFC 3629）。

このスキルは一次情報から再構成した全 23601 項目（ASCII 132 項目（対応表 128、規則 2、表間の違い 2）、Shift_JIS 9834 項目（対応表 9796、規則 10、表間の違い 28）、EUC-JP 13618 項目（対応表 13594、規則 7、表間の違い 17）、UTF-8 17 項目（範囲表 4、規則 13））を同梱しています。表同士で対応が食い違う箇所は、どちらか一方に寄せず「表間の違い」として明記しています。意味は正本によります。正本に無い対応は補っていません。

## いつ使うか

- バイト列（例: `0x8160`）がどの Unicode コードポイントに対応するかを確認するとき
- Unicode コードポイント（例: `U+FF5E`）が Shift_JIS や EUC-JP で何バイトになるかを確認するとき
- JIS X 0208 の区点（例: 1区33点）や JIS X 0212 の範囲を確認するとき
- 半角カタカナ（JIS X 0201）のバイト列を確認するとき
- UTF-8 のバイト列の形式（何バイト文字か、どの範囲か、過長表現やサロゲートが不正か）を確認するとき
- 波ダッシュ（`0x8160`）や `0x5C`、`0x7E` の扱いが表によって違う理由を確認するとき
- RFC 20 の表の略号（例: `NUL`、`SP`、`DEL`）とコードを確認するとき

## 手順

1. まず `reference/INDEX.md` で項目名を検索する。ファイル名（スラッグ）ではなく、項目名そのもの（例: `0x8160 → U+FF5E`、`ABNF の生成 UTF8-3`）で検索すること。
2. 該当項目の分類（同梱ファイル名）を確認し、`reference/<分類>.md` を開く。分類ファイルは下記の同梱ファイル一覧のとおりです。
3. 分類ファイル内で項目名の見出し（`## 項目名`）を探し、その項目の「書式」「対応」（および、あれば「表間の違い」）「説明」を読む。項目の冒頭コメントに出典ファイルとスラッグがある。
4. 回答するときは、項目名と根拠（バイト列、コードポイント、出典の節）を正本の記述どおりに示す。項目名と出典を併記すると確認しやすい。

## ルール

- 同梱リファレンスに無い対応を補わない。推測でバイト列やコードポイントを足さない。
- 「対応」の表のうち文字の表示はコードポイントからの機械的な表示であり、意味は「説明」（正本の手順や表）に従う。制御文字と私用領域の文字は表示しません。
- 表間で対応が食い違う場合は、どちらか一方を正として断定せず、違いをそのまま示す（「表間の違い」節と分類ファイルの「表間の違い」の項目を参照）。本リファレンスの対応表が採る正本は方式ごとに明示しています。
- 誤りとなるバイト列の対応は同梱していません（規則の項目に誤りの条件を記しています）。その場合は、その旨を明示し、正本（WHATWG Encoding Standard または RFC）を参照するよう案内する。
- UTF-8 については Unicode の全文字表を同梱していません。範囲と規則だけを収めています。個々の文字の UTF-8 バイト列は、範囲表の項目のパターンと規則から決まります。
- クレジット: 出典は本文に示す各一次情報です。再配布の条件はこの一式の LICENSES.md を参照してください。

## 同梱ファイル

- `reference/INDEX.md` — 全項目の索引（項目名・出典ファイル・同梱ファイル）
- `reference/ascii-mapping.md` — ASCII: 対応表（128 項目）
- `reference/ascii-rules.md` — ASCII: 規則（2 項目）
- `reference/ascii-differences.md` — ASCII: 表間の違い（2 項目）
- `reference/shift-jis-mapping.md` — Shift_JIS: 対応表（9796 項目）
- `reference/shift-jis-rules.md` — Shift_JIS: 規則（10 項目）
- `reference/shift-jis-differences.md` — Shift_JIS: 表間の違い（28 項目）
- `reference/euc-jp-mapping.md` — EUC-JP: 対応表（13594 項目）
- `reference/euc-jp-rules.md` — EUC-JP: 規則（7 項目）
- `reference/euc-jp-differences.md` — EUC-JP: 表間の違い（17 項目）
- `reference/utf-8-ranges.md` — UTF-8: 範囲表（4 項目）
- `reference/utf-8-rules.md` — UTF-8: 規則（13 項目）
