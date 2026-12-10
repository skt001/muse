# IRC リファレンス一式 — 案内

この文書は、`~/ukagaka/muse/irc/` に置く IRC（Internet Relay Chat）リファレンス一式の案内です。一式そのものは `muse/irc/` 配下にあり、本書はその入り口と使い方を示します。

一式は、原典4点（RFC 1459、RFC 2812、Modern IRC Client Protocol、IRCv3 仕様群）だけから組み立てた再構成版です。人間がブラウザで読む静的 HTML のリファレンス、BOT 運用（上流サーバーとローカルの IRC クライアントの間に BOT が立つ形）での中継判断をまとめた HTML、そして AI エージェントが参照できるスキルの3つで構成されます。各項目の説明本文は原典の英語原文をそのまま載せています。仕様の意味は原典によります。原典に無いプロトコルの細部は補っていません。原典間で記述が食い違う場合は、どちらか一方に寄せず「原典間の違い」として明記しています。

この一式は、Muse Ember 1.1 の動作確認として、持ち主が指示を出して作成させたものです。原典の収集、検証、リファレンスとスキルの生成までを AI エージェント（Muse Ember 1.1、Muse 経由で実行）が行いました。生成日は 2026-12-10 です。仕様の正本は下記の原典であり、本一式はその再構成版です。

## 構成

| 成果物 | 置き場所 | 項目数 | 入り口 |
|---|---|---|---|
| IRC リファレンス（HTML） | `muse/irc/irc-reference/` | 484 | `index.html` |
| BOT 運用リファレンス（HTML） | `muse/irc/irc-bot-reference/` | 475 | `index.html` |
| Muse 用スキル | `muse/irc/irc-skill/` | 上記2つを同梱 | `SKILL.md` |

取り込み範囲は原典の全範囲です（基盤・書式・接続登録 27、コマンド 68、モード・プレフィックス 20、numeric 応答 200、ISUPPORT パラメータ 35、CAP 能力 32、メッセージタグ 13、IRCv3 拡張仕様 48、表示書式 11、CTCP 13、DCC 8、原典間の違い 9）。BOT 運用リファレンスは「原典間の違い」分類を除く 475 項目です。一式全体の解説は `muse/irc/README.md` にあります。

## 使い方

パスは `~/ukagaka/` からの相対表記です。HTML はファイルを開くだけで読めます（サーバーは不要です）。

### IRC リファレンス — `muse/irc/irc-reference/`

ブラウザで読む静的 HTML です。各項目は「書式／引数／説明／使用例／関連項目」の形で構成され、食い違いがある項目には「原典間の違い」の節が付きます。

- 読み始め: `muse/irc/irc-reference/index.html`（分類一覧と出典）
- 項目名から探す: `muse/irc/irc-reference/all-items.html`（全項目索引・絞り込み検索）
- 分類から辿る: `muse/irc/irc-reference/category/`（目次順の一覧）から `muse/irc/irc-reference/item/`（項目ページ）へ

### BOT 運用リファレンス — `muse/irc/irc-bot-reference/`

上流の IRC サーバーとローカルの IRC クライアントの間に BOT が立つ運用を想定し、プロトコルの要素ごとに「中継するか、中継しないか、変換するか（変換する場合はどう変えるか）」をまとめた HTML です。各項目は「書式／判断／根拠・理由／変換の内容／関連項目」の形で構成されます。各項目には「仕様から決まる」「運用判断が要る」「混合（方向は仕様・具体は運用）」の区別が付きます（内訳は 仕様から決まる 69 件、運用判断が要る 41 件、混合 365 件）。判断の根拠は原典の仕様に求めています。

- 読み始め: `muse/irc/irc-bot-reference/index.html`（想定する接続形態と判断の読み方）
- 項目名から探す: `muse/irc/irc-bot-reference/all-items.html`（全項目索引・絞り込み検索）
- 分類から辿る: `muse/irc/irc-bot-reference/category/` から `muse/irc/irc-bot-reference/item/` へ

### Muse 用スキル — `muse/irc/irc-skill/`

AI エージェント（Muse など）が仕様確認のときに参照するためのスキルです。`SKILL.md` に手順とルール、`skill.yaml` に起動条件、`reference/` に分類別の同梱リファレンス（上記2つの HTML リファレンスと同じ内容）と全項目の索引（`reference/INDEX.md`）が入っています。

使い方は `SKILL.md` の手順に従います。要点は、まず `reference/INDEX.md` で項目名を検索し、該当する分類ファイル（`reference/<分類>.md`、BOT 運用は `reference/bot-<分類>.md`）で項目を確認することです。同梱リファレンスに無い仕様を補わず、原典間で食い違う場合は違いをそのまま示すルールが `SKILL.md` に定められています。

## 出典

- RFC 1459（Internet Relay Chat Protocol）: https://www.rfc-editor.org/rfc/rfc1459.txt
- RFC 2812（Internet Relay Chat: Client Protocol）: https://www.rfc-editor.org/rfc/rfc2812.txt
- Modern IRC Client Protocol: https://modern.ircdocs.horse/ （ソース: https://github.com/ircdocs/modern-irc）
- IRCv3 仕様群: https://ircv3.net/ （ソース: https://github.com/ircv3/ircv3-specifications）

この一式は、完成した IRC リファレンス類を手本にせず、上記の原典だけから組み立てたものです。引用・転載の際は原典の表記に従ってください。

## ライセンスと権利関係

権利関係の詳細は [LICENSES.md](LICENSES.md)（`~/ukagaka/LICENSES.md`）を参照してください。要点だけを記します。説明本文が原典の原文をそのまま載せているため、一式を公開・再配布する場合は原典ごとの表示が必要になります。RFC 2812 は著作権表示と第12節の転載が条件です。Modern IRC の CC0 が及ぶのは RFC 非由来分のみです。IRCv3 は仕様ごとに著者著作権表示と許可文の保持が条件です。RFC 1459 には転載すべき著作権表示の原文が存在しません。根拠と再配布時の表示一覧は LICENSES.md に原典ごとに整理しています。
