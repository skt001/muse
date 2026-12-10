---
name: ukadoc-reference
description: UKADOC仕様（ファイル構成、設定ファイル、さくらスクリプト、SHIORI Event / Resource、PLUGIN Event、プロパティシステム、規格、HowToを含む全範囲）のリファレンス。伺かの仕様を確認するときに使う。
---

# UKADOC リファレンス

出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ (各ページの Markdown 原稿)。ライセンスは CC BY 4.0 https://creativecommons.org/licenses/by/4.0/deed.ja です。原著作者は UKADOC project です。

このスキルは、UKADOC の Markdown 原稿の全 1941 項目（トップページ 1、ファイル構成 8、設定ファイル 568、さくらスクリプト 383、プロパティシステム 201、SHIORI Event 331、SHIORI Event（外部） 179、SHIORI Resource 162、PLUGIN Event 19、規格 80、HowTo 6、その他 2、移行メモ 1）を、項目ごとに「書式／引数・Reference／説明／使用例／関連項目」へ再構成して同梱したものです。仕様の意味は原稿によります。

## いつ使うか

- さくらスクリプトやイベント、設定ファイルなど、伺かの仕様を確認するとき
- さくらスクリプトのタグ（例: `\s[100]`、`\![open,browser,...]`）の引数や対応ベースウェアを確認するとき
- SHIORI Event / PLUGIN Event の発生条件や Reference（Reference0 など）の意味を確認するとき
- SHIORI Resource やプロパティの名前・意味を確認するとき
- 設定ファイル（descript.txt など）の項目名・既定値・対応ベースウェアを確認するとき
- ファイル構成（ゴーストやシェルのファイル配置）や配布・ネットワーク更新の手順を確認するとき
- 規格（SHIORI/3.0、SSTP、SAORI など）の通信形式やヘッダの意味を確認するとき

## 手順

1. まず `reference/INDEX.md` で項目名を検索する。ファイル名（スラッグ）ではなく、項目名そのもの（例: `OnBoot`、`\![execute,filewatch]`）で検索すること。さくらスクリプトのファイル名は機械的なスラッグで、タグは各項目の見出しに書かれている。
2. 該当項目の分類（同梱ファイル名）を確認し、`reference/<分類>.md` を開く。分類ファイル: `top.md` / `manual.md` / `descript.md` / `sakura-script.md` / `propertysystem.md` / `shiori-event.md` / `shiori-event-ex.md` / `shiori-resource.md` / `plugin-event.md` / `spec.md` / `dev.md` / `memo.md` / `migration.md`。
3. 分類ファイル内で項目名の見出し（`## 項目名`）を探し、その項目の「書式」「引数・Reference」「説明」「使用例」「関連項目」を読む。項目の末尾コメントに原稿パス（例: `list/shiori-event/boot-close-change/OnBoot.md`）がある。
4. 回答するときは、項目名と根拠（Reference の番号、既定値、対応ベースウェア、記述例など）を原稿の記述どおりに示す。項目名と原稿パスを併記すると確認しやすい。

## ルール

- 同梱リファレンスに無い仕様を補わない。推測で引数・Reference・対応ベースウェアを足さない。
- 「引数・Reference」のうち書式中の要素の一覧は、書式表記からの機械的な抽出であり、意味は各項目の「説明」（原稿本文）に従う。
- 原稿に記述例が無い項目は「原稿に記述例はありません」とある。その場合は例を作らない。
- 同梱範囲は原稿の全 Markdown ファイル（全項目）です。同梱リファレンスに無い仕様は、原稿からリンクされた外部サイトの本文のみです。その場合は、その旨を明示し、正本 https://ukatech.shillest.net/ukadoc-spec/ を参照するよう案内する。
- クレジット: 出典は UKADOC project「UKADOC」、ライセンスは CC BY 4.0 です。引用・転載・改変の際は原著作者として UKADOC project を表示してください。

## 同梱ファイル

- `reference/INDEX.md` — 全項目の索引（項目名・原稿パス・同梱ファイル）
- `reference/top.md` — トップページ（1 項目）
- `reference/manual.md` — ファイル構成（8 項目）
- `reference/descript.md` — 設定ファイル（568 項目）
- `reference/sakura-script.md` — さくらスクリプト（383 項目）
- `reference/propertysystem.md` — プロパティシステム（201 項目）
- `reference/shiori-event.md` — SHIORI Event（331 項目）
- `reference/shiori-event-ex.md` — SHIORI Event（外部）（179 項目）
- `reference/shiori-resource.md` — SHIORI Resource（162 項目）
- `reference/plugin-event.md` — PLUGIN Event（19 項目）
- `reference/spec.md` — 規格（80 項目）
- `reference/dev.md` — HowTo（6 項目）
- `reference/memo.md` — その他（2 項目）
- `reference/migration.md` — 移行メモ（1 項目）
