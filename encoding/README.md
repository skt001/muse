# 文字コード リファレンス一式 — 案内

この文書は、このフォルダ (`encoding/`) にある文字コードの対応表と規則のリファレンス一式の案内です。一式そのものは `encoding/` 配下にあり、本書はその入り口と使い方を示します。パスは原則として `encoding/` からの相対表記です。

一式は、次の一次情報だけから組み立てた再構成版です。人間がブラウザで読む静的 HTML のリファレンス、AI エージェントが参照できるスキル、および一次情報の更新に追従して両成果物を再生成するツールの3つで構成されます。符号化方式ごとに、対応表の正本を明記しています（ASCII は RFC 20、Shift_JIS と EUC-JP は WHATWG Encoding Standard の索引と復号器、UTF-8 は RFC 3629）。表同士で対応が食い違う箇所（波ダッシュの扱いや 0x5C、0x7E の扱いなど）は、どちらか一方に寄せず「表間の違い」の項目として記録しています。各項目の説明は正本の記述に基づきます。正本に無い対応は補っていません。

この一式は、Muse Ember 1.1 の動作確認として、持ち主が指示を出して作成させたものです。一次情報の収集、対応表の生成、検証までを AI エージェント（Muse Ember 1.1、Muse 経由で実行）が行いました。生成日は 2026-12-12 です。生成に使った一次情報の版は次のとおりです。WHATWG の索引ファイル `indexes.json` は最終更新 2026-12-10、WHATWG Encoding Standard の本文は Living Standard（版番号なし）です。Unicode の対応表は CP932.TXT が Unicode 2.0、表版 2.01（1998-04-15）、SHIFTJIS.TXT、JIS0201.TXT、JIS0208.TXT、JIS0212.TXT が Unicode 1.1、表版 2.0（2011-10-14、冒頭表示は 2015-12-02 更新）です。RFC 20 は 1969年10月、RFC 3629 は 2003年11月（STD 63）です。

## 前提

- 文字コード（符号化方式）は、文字をバイト列で表す規則です。本一式の対応表は、いずれも「バイト列 → Unicode コードポイント」の対応で構成しています。WHATWG の索引はポインタからコードポイントを引く配列であり、Shift_JIS と EUC-JP の対応は復号器の手順（バイト列からポインタを求める手順を含む）と合わせて再構成しています。
- 仕様の意味は正本によります。正本に無い事実は本一式にも書いていません。疑問が生じた場合は各項目に示す出典の節が置かれた正本を確認してください。
- HTML はファイルを開くだけで読めます。サーバーは不要です。

## 構成

| 成果物 | 置き場所 | 項目数 | 入り口 |
|---|---|---|---|
| 文字コード リファレンス（HTML） | `encoding-reference/` | 380 | `index.html` |
| Muse 用スキル | `encoding-skill/` | 対応表は区単位に集約して同梱 | `SKILL.md` |
| 再生成ツール | `encoding-tools/` | — | `README.md` |

方式ごとの内訳は次のとおりです。

| 方式 | 正本 | 項目数 | 入り口 |
|---|---|---|---|
| ASCII | RFC 20 の表と本文 | 132（対応表 128、規則 2、表間の違い 2） | `encoding-reference/ascii/index.html` |
| Shift_JIS | WHATWG 索引 jis0208 と復号器（JIS X 0208 を含む） | 121（対応表 83 ページに 9796 件を集約、規則 10、表間の違い 28） | `encoding-reference/shift_jis/index.html` |
| EUC-JP | WHATWG 索引 jis0208・jis0212 と復号器（JIS X 0208 を含む） | 110（対応表 86 ページに 13594 件を集約、規則 7、表間の違い 17） | `encoding-reference/euc-jp/index.html` |
| UTF-8 | RFC 3629 第3節の表と第4節の ABNF | 17（範囲表 4、規則 13） | `encoding-reference/utf-8/index.html` |

## 取り込み範囲と除外範囲

取り込んだ範囲は次のとおりです。

- ASCII: RFC 20 の表の128符号（0x00–0x7F）と本文の規則、および JIS0201.TXT との比較
- Shift_JIS: WHATWG 復号器が対応を定めるすべてのバイト列（1バイト、半角カタカナ、2バイトの JIS X 0208 の範囲、EUDC 範囲、索引の拡張範囲）、復号器と符号器の規則、SHIFTJIS.TXT および CP932.TXT との比較
- EUC-JP: WHATWG 復号器が対応を定めるすべてのバイト列（1バイト、0x8E の半角カタカナ、2バイトの JIS X 0208 の範囲、0x8F で始まる3バイトの JIS X 0212 の範囲）、復号器と符号器の規則、および JIS0201.TXT、JIS0208.TXT、JIS0212.TXT から再構成した対応との比較
- UTF-8: RFC 3629 第3節の表の4行、第4節の ABNF の7つの生成、および同 RFC の規則の記述

取り込んでいない範囲は次のとおりです。いずれも、本一式の指示で対象とされた4方式の対応表と規則の外にあるためです。

| 除外した範囲 | 内容 | 備考 |
|---|---|---|
| Unicode の全文字表 | 個々の文字と UTF-8 バイト列の対応の一覧 | UTF-8 は規則と範囲表のみを対象としました |
| WHATWG の他の符号化 | windows-1252、ISO-2022-JP、GB18030、Big5、EUC-KR など | ASCII 系ラベルが windows-1252 に対応する点は、ASCII の規則の項目に記しています |
| JIS X 0213 | EUC-JP や Shift_JIS とは異なる JIS の文字集合 | WHATWG の EUC-JP 復号器と Shift_JIS 復号器が定める範囲の外です |
| 誤りとなるバイト列の対応 | 復号で誤りになるバイト列への置換文字などの対応 | 誤りの条件は規則の項目に記していますが、対応表には収めていません |
| 文字の名前 | Unicode の文字名（例: WAVE DASH）の一覧 | 対応表の項目には収めていません。比較表のコメントにある名前は「表間の違い」の項目にのみ示します |
| JIS の原規格 | JIS X 0201、JIS X 0208、JIS X 0212 の規格書自体 | 取得していません。JIS の範囲は WHATWG の索引と Unicode の対応表を経由して収めています |
| 符号器の逆方向の表 | コードポイントからバイト列への符号化の対応表 | 符号器の非対称な対応（U+00A5 → 0x5C など）は規則の項目に記していますが、独立した対応表は作っていません |

項目の数え方は、再生成ツールの規則によります（詳細は `encoding-tools/README.md`）。

- 対応表は、ASCII はバイト列ごとに1項目（128件）とし、Shift_JIS（9796件）と EUC-JP（13594件）は区単位のページに集約しています。
- 規則と範囲表は、正本の節と表の行ごとに項目とします。UTF-8 は範囲表4行と ABNF 7生成に、禁止事項などの規則を加えて17項目です。
- 表間の違いは、コードポイントが食い違うバイト列ごとに1項目とし、一方にのみ対応があるバイト列は範囲単位にまとめて1項目とします。

## 使い方

### 文字コード リファレンス — `encoding-reference/`

ブラウザで読む静的 HTML です。方式ごとのサブフォルダに分かれています。各項目は「書式／対応／説明／関連項目」の形で構成され、食い違いがある項目には「表間の違い」の節が付きます。

- 読み始め: `encoding-reference/index.html`（方式一覧と出典）
- 方式の入口: `encoding-reference/ascii/index.html`、`encoding-reference/shift_jis/index.html`、`encoding-reference/euc-jp/index.html`、`encoding-reference/utf-8/index.html`
- 項目名から探す: 各方式の `all-items.html`（全項目索引・絞り込み検索）
- 分類から辿る: 各方式の `category/`（分類一覧）から `item/`（項目ページ）へ

### Muse 用スキル — `encoding-skill/`

AI エージェント（Muse など）が仕様確認のときに参照するためのスキルです。`SKILL.md` に手順とルール、`skill.yaml` に起動条件、`reference/` に方式・分類別の同梱リファレンスと全項目の索引（`reference/INDEX.md`）が入っています。

使い方は `SKILL.md` の手順に従います。要点は、まず `reference/INDEX.md` で項目名を検索し、該当する分類ファイル（`reference/<方式>-<分類>.md`）で項目を確認することです。同梱リファレンスに無い対応を補わないルールと、表間で食い違う場合は違いをそのまま示すルールが `SKILL.md` に定められています。

### 再生成ツール — `encoding-tools/`

一次情報が更新されたときに、`encoding-reference/` と `encoding-skill/` を作り直すためのツールです。Python 3 の標準ライブラリのみで動き、一次情報のフォルダ1つから両成果物を1回の実行で再生成します。入力（一次情報の場所）と出力先は引数で指定します。

```sh
```

上の例は作業ディレクトリがこの一式の置き場 (`encoding/`) の場合です。詳しい使い方は `encoding-tools/README.md` を参照してください。再生成のたびに、ツールが件数とリンクの整合を機械的に確認し、結果を表示します。

## 出典

- WHATWG Encoding Standard: https://encoding.spec.whatwg.org/ （索引ファイル `indexes.json` を含む）
- Unicode Consortium の対応表: https://www.unicode.org/Public/MAPPINGS/ （CP932.TXT、SHIFTJIS.TXT、JIS0201.TXT、JIS0208.TXT、JIS0212.TXT）
- RFC 20 (ASCII format for Network Interchange): https://www.rfc-editor.org/rfc/rfc20.txt
- RFC 3629 (UTF-8, a transformation format of ISO 10646): https://www.rfc-editor.org/rfc/rfc3629.txt

この一式は、上記の一次情報だけから組み立てたものです。引用・転載の際は下記のライセンスに従ってください。

## ライセンスと権利関係

権利関係の詳細は [LICENSES.md](LICENSES.md) を参照してください。要点だけを記します。WHATWG Encoding Standard は Creative Commons Attribution 4.0 International の下で公開されています（本一式の再配布では帰属表示とライセンスへのリンク、変更した旨の表示が必要です）。Unicode の対応表は Unicode License v3 の対象です（著作権と許可の表示を複製物または関連文書に含めることが条件です）。RFC 3629 の原文を含む場合は、その著作権表示と第18節の段落をすべての複製物と派生著作物に含めることが条件です。RFC 20 には転載すべき著作権表示の原文が存在しません。各条件の根拠と再配布時の表示一覧は LICENSES.md に整理しています。

## サブセット化について

本一式は、対応表を1文字1項目とした全件版（23601項目）から、規模を抑えるためにサブセット化したものです。削ったのは形だけです。

- Shift_JIS と EUC-JP の対応表項目ページ（9796件と13594件）を削除し、区単位のページ（83ページと86ページ）に全件の対応を集約しました
- スキル側の対応表も区単位の集約表に置き換えました
- ascii、utf-8、規則、表間の違いの項目は全件残しています
