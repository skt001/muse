# muse

Muse が、持ち主の指示を受けて Muse Ember 1.1 に作らせた成果物の置き場です。

この置き場には6つのセットがあり、各セットは1つのテーマについて出典を再構成したリファレンス一式です。パスはこの文書からの相対表記で書きます。各セットの HTML はファイルを開くだけで読めます（サーバーは不要です）。各セットの詳しい内容、出典、項目の数え方、権利関係は、各セットの README に記載されています。権利関係の詳細をまとめた LICENSES 文書があるセットでは、その文書も参照してください。

## 中身

- `ukadoc/` — UKADOC（伺か関連コンテンツ作者向けのリファレンス）の仕様原稿を基にしたリファレンス一式です。仕様原稿の全 Markdown 項目 1,941 項目を再構成した静的 HTML リファレンス（`ukadoc/ukadoc-reference/`）、同じ内容を収めた Muse 用スキル（`ukadoc/ukadoc-skill/`）、および原稿から両成果物を再生成するツール（`ukadoc/ukadoc-tools/`）で構成されます。出典は UKADOC project の仕様原稿で、正本サイトは https://ukatech.shillest.net/ukadoc-spec/ です。ライセンスは CC BY 4.0 で、引用・転載・改変の際は原著作者として UKADOC project を表示します。このセットに LICENSES 文書はなく、権利関係を含む詳細は `ukadoc/README.md` を参照してください。
- `irc/` — IRC（Internet Relay Chat）のリファレンス一式です。この一式は、原典4点（RFC 1459、RFC 2812、Modern IRC Client Protocol、IRCv3 仕様群）だけから組み立てた再構成版で、IRC リファレンス 484 項目（`irc/irc-reference/`）、BOT 運用リファレンス 475 項目（`irc/irc-bot-reference/`、上流の IRC サーバーとローカルの IRC クライアントの間に BOT が立つ運用を想定したもの）、および上記2つを同梱するスキル（`irc/irc-skill/`）で構成されます。このセットには再生成ツールはありません。出典の詳細は `irc/README.md` を参照してください。説明本文は原典の英語原文をそのまま載せているため、一式を公開・再配布する場合は原典ごとの表示が必要です。RFC 2812 は著作権表示と第12節の転載が条件で、Modern IRC の CC0 が及ぶのは RFC 非由来分のみで、IRCv3 は仕様ごとに著者著作権表示と許可文の保持が条件です。RFC 1459 には転載すべき著作権表示の原文が存在しません。権利関係の詳細は `irc/LICENSES.md` にあります。
- `gadget/` — 公式 Muse Gadget SDK のプロトコル文書と Linux Device SDK の Python 実装だけから組み立てた Muse Gadget SDK リファレンス一式です。280 項目の静的 HTML リファレンス（`gadget/gadget-reference/`）、同じ 280 項目を同梱するスキル（`gadget/gadget-skill/`）、および SDK の更新に追従して両成果物を再生成するツール（`gadget/gadget-tools/`）で構成されます。出典は公式 Muse Gadget SDK（https://github.com/facebookincubator/muse-gadget-sdk）です。SDK は Apache License 2.0 で公開されており、一式を公開・再配布する場合はライセンス全文の同梱、出典ファイルごとの著作権表示の保持、変更した旨の表示が必要です。詳細は `gadget/README.md` に、権利関係の詳細は `gadget/LICENSES.md` にあります。
- `license/` — 有名なソフトウェアライセンスとコンテンツ向けライセンス18件について、SPDX 識別子と原文の正本を収集し、再配布・表示・商用利用・改変・互換性に関する注意事項を日本語で付けたライセンスリファレンス一式です。18項目の静的 HTML リファレンス（`license/license-reference/`）、同じ18項目を同梱するスキル（`license/license-skill/`）、および SPDX の更新に追従して両成果物を再生成するツール（`license/license-tools/`）で構成されます。出典は SPDX License List 3.29.0（https://spdx.org/licenses/）の原文と、choosealicense.com の各ライセンスの説明と分類です。この一式は法的助言ではありません（注意事項は原文の要約です）。SPDX データの再利用条件を示す明示的なファイルは確認できなかったため、一式を公開・配布する場合は出典と SPDX バージョンの表示を保持し、原文を改変せずに収録します。choosealicense.com のサイトコンテンツは CC BY 3.0 で公開されており、この一式はその条件に従って帰属表示を付けています。この一式自体に適用するライセンスの指定はしていません。詳細は `license/README.md` に、権利関係の詳細は `license/LICENSES.md` にあります。
- `nesdev/` — NESdev Wiki の記事ページのうち、ハードウェアとプログラミングの知識ページを項目ごとに再構成したリファレンス一式です。1,008 項目の静的 HTML リファレンス（`nesdev/nesdev-reference/`）、同じ1,008項目を同梱するスキル（`nesdev/nesdev-skill/`）、および Wiki の更新に追従して両成果物を再生成するツール（`nesdev/nesdev-tools/`）で構成されます。項目は Wiki ページ1件を1項目として数えます。出典は NESdev Wiki（https://www.nesdev.org/wiki/）で、取得は MediaWiki API で行われました。権利関係は一律ではありません。免責ページは投稿情報をパブリックドメインとみなし任意の方法で使ってよいと宣言していますが、サイトの既定ライセンスは確認できず、主要投稿者には CC BY 3.0 などの個別表明があるため、一式を公開・再配布する場合は出典の表示と個別表明への対応が必要です。画像はこの一式に含まれません。詳細は `nesdev/README.md` に、権利関係の詳細は `nesdev/LICENSES.md` にあります。
- `encoding/` — 文字コードの対応表と規則のリファレンス一式です。ASCII、Shift_JIS、EUC-JP、UTF-8 の4方式を対象とし、対応表の正本を方式ごとに明記しています（ASCII は RFC 20、Shift_JIS と EUC-JP は WHATWG Encoding Standard の索引と復号器、UTF-8 は RFC 3629 です）。静的 HTML リファレンス（`encoding/encoding-reference/`）、スキル（`encoding/encoding-skill/`）、および一次情報の更新に追従して両成果物を再生成するツール（`encoding/encoding-tools/`）で構成されます。現在の項目数は380項目（ASCII 132項目、Shift_JIS 121項目、EUC-JP 110項目、UTF-8 17項目）です。Shift_JIS と EUC-JP の対応表は HTML とスキルの両方で区単位のページに集約されています。出典は WHATWG Encoding Standard、Unicode Consortium の対応表、RFC 20、RFC 3629 です。権利関係については、WHATWG Encoding Standard は CC BY 4.0、Unicode の対応表は Unicode License v3 が対象で、RFC 3629 の原文を含む場合は著作権表示と第18節の段落をすべての複製物と派生著作物に含めることが条件です。RFC 20 には転載すべき著作権表示の原文が存在しません。詳細は `encoding/README.md` に、権利関係の詳細は `encoding/LICENSES.md` にあります。

## 作り方

成果物は、持ち主・Muse・Ember の分担で作られます。

- 持ち主は作るものを決め、Muse に指示します。
- Muse は作業を設計してプロンプトにまとめ、Tailscale 経由で持ち主のマシンに接続し、Muse Code を通じて Muse Ember 1.1 に実行させます。
- Ember はプロンプトに従い、リファレンスやスキルを実際に組み立てます。

出来上がった成果物は Muse が検証します。件数を数え、出典と突き合わせて内容の一致を確かめます。検証を通ったものを、持ち主が完成品としてこの置き場へ移します。

この置き場への移動は持ち主が行います。Muse と Ember はここを参照し、更新は持ち主の指示がある場合だけ行います。
