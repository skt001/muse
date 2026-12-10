---
name: irc-reference
description: IRCプロトコル（RFC1459、RFC2812、modern.ircdocs.horse、IRCv3仕様群）のリファレンス。コマンド、numeric、ISUPPORT、CAP能力、メッセージタグ、接続登録、モード、IRCv3拡張の書式と説明を原典どおりに確認する。BOT運用（上流サーバーとローカルクライアントの間にBOTが立つ形）での中継可否の判断も含む。
---

# IRC リファレンス

出典: RFC 1459 https://www.rfc-editor.org/rfc/rfc1459.txt 、RFC 2812 https://www.rfc-editor.org/rfc/rfc2812.txt 、Modern IRC Client Protocol https://modern.ircdocs.horse/ 、IRCv3 仕様群 https://ircv3.net/ 。このスキルは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。

このスキルは IRC リファレンス 484 項目と BOT 運用リファレンス 475 項目を同梱しています。原典間で記述が食い違う場合は、どちらか一方に寄せず「原典間の違い」として明記しています。

## いつ使うか

- IRC のコマンド（例: `PRIVMSG`、`MODE`、`CAP`）の書式と引数を確認するとき
- numeric（例: `005`、`433`）の番号・名前・reply 形式を確認するとき
- ISUPPORT トークン（例: `CHANTYPES`、`CASEMAPPING`）の形式と既定値を確認するとき
- CAP 能力（例: `sasl`、`echo-message`）やメッセージタグ（例: `@time`、`@msgid`）を確認するとき
- 接続登録の手順や登録完了時の numeric の順序を確認するとき
- IRCv3 拡張（SASL、batch、chathistory 等）の定義を確認するとき
- BOT がクライアントと上流サーバーの間で、ある要素を中継すべきか・終端すべきか・変換すべきかを判断するとき

## 手順

1. まず `reference/INDEX.md` で項目名を検索する。ファイル名（スラッグ）ではなく、項目名そのもの（例: `PRIVMSG`、`RPL_ISUPPORT (005)`、`sasl`）で検索すること。
2. 該当項目の分類（同梱ファイル名）を確認し、`reference/<分類>.md` を開く。IRC リファレンスの分類ファイル: `reference/core.md` / `reference/commands.md` / `reference/modes.md` / `reference/numerics.md` / `reference/isupport.md` / `reference/capabilities.md` / `reference/tags.md` / `reference/extensions.md` / `reference/formatting.md` / `reference/ctcp.md` / `reference/dcc.md` / `reference/differences.md`。BOT 運用の分類ファイルは `reference/bot-<分類>.md`（differences を除く11分類）です。
3. 分類ファイル内で項目名の見出し（`## 項目名`）を探し、その項目の「書式」「引数」「説明」「使用例」「関連項目」（および、あれば「原典間の違い」）を読む。BOT 項目では「判断」「根拠・理由」「変換の内容」「区別」を読む。
4. 回答するときは、項目名と根拠（書式、引数表記、出典の原典名など）を原典の記述どおりに示す。項目名と出典を併記すると確認しやすい。

## ルール

- 同梱リファレンスに無い仕様を補わない。推測で引数・numeric・能力名・タグ名を足さない。
- 「引数」のうち書式中の要素の一覧は、書式表記からの機械的な抽出であり、意味は各項目の「説明」（原典本文）に従う。
- 原典に例が無い項目は「原典に記述例はありません」とある。その場合は例を作らない。
- 原典間で記述が食い違う場合は、どちらか一方を正として断定せず、違いをそのまま示す（「原典間の違い」節と `reference/differences.md` を参照）。
- BOT 運用の判断で「運用判断が要る」「混合」と区別された項目は、原典だけからは一通りに決まらないことを明示し、運用設計の前提を添えて答える。
- BOT の接続形態の前提（終端型・1対1・nick 原則引き継ぎ）は `reference/bot-index.md` にあります。前提が異なる場合はその旨を明示してください。

## 同梱ファイル

- `reference/INDEX.md` — 全項目の索引（項目名・分類・同梱ファイル）
- `reference/bot-index.md` — BOT 運用の前提と判断の読み方、区別の内訳
- `reference/core.md` — 基盤・書式・接続登録（27 項目）
- `reference/commands.md` — コマンド（68 項目）
- `reference/modes.md` — モード・プレフィックス（20 項目）
- `reference/numerics.md` — numeric 応答（200 項目）
- `reference/isupport.md` — ISUPPORT パラメータ（35 項目）
- `reference/capabilities.md` — CAP 能力（32 項目）
- `reference/tags.md` — メッセージタグ（13 項目）
- `reference/extensions.md` — IRCv3 拡張仕様（48 項目）
- `reference/formatting.md` — 表示書式（11 項目）
- `reference/ctcp.md` — CTCP（13 項目）
- `reference/dcc.md` — DCC（8 項目）
- `reference/differences.md` — 原典間の違い（9 項目）
- `reference/bot-core.md` — BOT 運用: 基盤・書式・接続登録（27 項目）
- `reference/bot-commands.md` — BOT 運用: コマンド（68 項目）
- `reference/bot-modes.md` — BOT 運用: モード・プレフィックス（20 項目）
- `reference/bot-numerics.md` — BOT 運用: numeric 応答（200 項目）
- `reference/bot-isupport.md` — BOT 運用: ISUPPORT パラメータ（35 項目）
- `reference/bot-capabilities.md` — BOT 運用: CAP 能力（32 項目）
- `reference/bot-tags.md` — BOT 運用: メッセージタグ（13 項目）
- `reference/bot-extensions.md` — BOT 運用: IRCv3 拡張仕様（48 項目）
- `reference/bot-formatting.md` — BOT 運用: 表示書式（11 項目）
- `reference/bot-ctcp.md` — BOT 運用: CTCP（13 項目）
- `reference/bot-dcc.md` — BOT 運用: DCC（8 項目）

区別の内訳（BOT 項目 475 件）: 仕様から決まる 69 件、運用判断が要る 41 件、混合 365 件。
