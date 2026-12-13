# ライセンスリファレンス一式 — 案内

この文書は、このフォルダ (`license/`) にあるライセンスリファレンス一式の案内です。一式そのものは `license/` 配下にあり、本書はその入り口と使い方を示します。パスは原則として `license/` からの相対表記です。

一式は、有名なソフトウェアライセンスとコンテンツ向けライセンス18件について、識別子と原文の正本である SPDX License List（https://spdx.org/licenses/）の原文を収集し、再配布・表示・商用利用・改変・互換性に関する注意事項を日本語で付けたものです。人間がブラウザで読む静的 HTML のリファレンス、AI エージェントが参照できるスキル、および SPDX の更新に追従して両成果物を再生成するツールの3つで構成されます。見出しと案内は日本語で、原文は英語のまま掲載しています。識別子と原文の意味は SPDX によります。材料に無い事実は書いておらず、互換性の判断は出典のある記述に寄せて、推測で補っていません。

この一式は、Muse Ember 1.1 の動作確認として、持ち主が指示を出して作成させたものです。原文と要約の収集、検証、リファレンスとスキルの生成までを AI エージェント（Muse Ember 1.1、Muse 経由で実行）が行いました。生成日は 2026-12-12 です。生成に使った SPDX License List の対象バージョンは 3.29.0（releaseDate は 2026-09-16）です。取得の経路と取得日は下記の「出典」に記します。

**この一式は法的助言ではありません。** 注意事項は原文の要約です。正確な条件は各項目の「原文」と SPDX の正本で確認してください。ライセンスの選択や組み合わせの可否について最終判断が必要な場合は、専門家に相談してください。

## 前提

- SPDX License List とは、SPDX（Software Package Data Exchange）が公開するライセンスの一覧で、各ライセンスの標準的な短い識別子（例: `MIT`、`Apache-2.0`）、正式名称、ライセンス本文、正本の URL を定めます。本一式の識別子と原文は SPDX を正本としています。
- 注意事項の説明の材料は choosealicense.com（GitHub が運営する、オープンソースライセンス選びの助けになるサイト）の各ライセンスの説明と分類です。原文の意味が注意事項と食い違う場合は原文によります。
- HTML はファイルを開くだけで読めます。サーバーは不要です。
- 分類は、読みやすさのための本一式の編集上の便宜であり、法的な分類の正本ではありません。分類の内訳は下記の構成を参照してください。

## 構成

| 成果物 | 置き場所 | 項目数 | 入り口 |
|---|---|---|---|
| ライセンスリファレンス（HTML） | `license-reference/` | 18 | `index.html` |
| Muse 用スキル | `license-skill/` | 上記と同じ 18 項目を同梱 | `SKILL.md` |
| 再生成ツール | `license-tools/` | — | `README.md` |

分類別の内訳は次のとおりです。

| 分類 | 件数 | 対象 |
|---|---|---|
| 許容的なライセンス | 8 | MIT、Apache-2.0、BSD-2-Clause、BSD-3-Clause、ISC、0BSD、Zlib、Unlicense |
| コピーレフト系ライセンス | 7 | GPL-2.0-only、GPL-3.0-only、LGPL-2.1-only、LGPL-3.0-only、AGPL-3.0-only、MPL-2.0、EPL-2.0 |
| コンテンツ向けライセンス（CC） | 3 | CC0-1.0、CC-BY-4.0、CC-BY-SA-4.0 |

## 対象ライセンスと除外範囲

対象は、候補として挙げられた有名どころ18件です。SPDX の現行識別子に合わせて、次のように確定しました。

| 候補の表記 | 本一式の SPDX 識別子 | 備考 |
|---|---|---|
| MIT | `MIT` | そのまま採用 |
| Apache-2.0 | `Apache-2.0` | そのまま採用 |
| GPL-2.0 | `GPL-2.0-only` | `GPL-2.0` は SPDX で deprecated とされた旧識別子のため、現行識別子の `-only` を採用し、旧識別子を別名として併記 |
| GPL-3.0 | `GPL-3.0-only` | 同上 |
| LGPL-2.1 | `LGPL-2.1-only` | 同上 |
| LGPL-3.0 | `LGPL-3.0-only` | 同上 |
| AGPL-3.0 | `AGPL-3.0-only` | 同上 |
| BSD-2-Clause | `BSD-2-Clause` | そのまま採用 |
| BSD-3-Clause | `BSD-3-Clause` | そのまま採用 |
| MPL-2.0 | `MPL-2.0` | そのまま採用 |
| EPL-2.0 | `EPL-2.0` | そのまま採用 |
| Unlicense | `Unlicense` | そのまま採用 |
| CC0-1.0 | `CC0-1.0` | そのまま採用 |
| CC-BY-4.0 | `CC-BY-4.0` | そのまま採用 |
| CC-BY-SA-4.0 | `CC-BY-SA-4.0` | そのまま採用 |
| zlib | `Zlib` | SPDX の識別子の綴りは `Zlib` です |
| ISC | `ISC` | そのまま採用 |
| 0BSD | `0BSD` | そのまま採用 |

取り込まなかった範囲は次のとおりです。

| 除外した範囲 | 理由 |
|---|---|
| `-or-later` の表明（GPL-2.0-or-later、GPL-3.0-or-later、LGPL-2.1-or-later、LGPL-3.0-or-later、AGPL-3.0-or-later） | ライセンス本文は `-only` と共通で、将来バージョンへの許諾の範囲が異なる表明です。本一式では `-only` を1項目として扱い、`-or-later` は別項目にしませんでした |
| 旧識別子（GPL-2.0 など）を独立した項目にすること | SPDX で deprecated とされた識別子のため、現行識別子の別名として併記する形にしました |
| 候補に挙がらなかったライセンス（BSD-1-Clause、LGPL-2.0 系、CC-BY-NC など） | 対象を有名どころに絞るという指示に従い、候補18件に限りました |
| SPDX License List の例外（License Exceptions） | 一式の対象はライセンス本文であり、例外は対象外です |
| ライセンス本文の和訳 | 原文は英語のまま掲載し、注意事項だけを日本語で書くことにしました |

## 使い方

### ライセンスリファレンス — `license-reference/`

ブラウザで読む静的 HTML です。各項目は「注意事項の要点／再配布の条件／表示の要否／商用利用の可否／改変時の条件／互換性の注意／許諾・条件・制限の一覧／原文／関連項目」の形で構成されます。

- 読み始め: `license-reference/index.html`（分類一覧と出典）
- 識別子から探す: `license-reference/all-items.html`（全項目索引・絞り込み検索）
- 分類から辿る: `license-reference/category/`（分類一覧）から `license-reference/item/`（項目ページ）へ

### Muse 用スキル — `license-skill/`

AI エージェント（Muse など）がライセンス確認のときに参照するためのスキルです。`SKILL.md` に手順とルール、`skill.yaml` に起動条件、`reference/` に分類別の同梱リファレンスと全項目の索引（`reference/INDEX.md`）が入っています。

使い方は `SKILL.md` の手順に従います。要点は、まず `reference/INDEX.md` で SPDX 識別子を検索し、該当する分類ファイル（`reference/<分類>.md`）で項目を確認することです。同梱リファレンスに無いライセンスを補わず、互換性を断定しないルールが `SKILL.md` に定められています。

### 再生成ツール — `license-tools/`

SPDX License List が更新されたときに、`license-reference/` と `license-skill/` を作り直すためのツールです。Python 3 の標準ライブラリのみで動き、SPDX のデータと choosealicense.com の複製から両成果物を1回の実行で再生成します。入力（SPDX データと要約フォルダの場所）と出力先は引数で指定します。

```sh
git clone https://github.com/spdx/license-list-data spdx-license-list-data
git clone https://github.com/github/choosealicense.com choosealicense.com
python3 license-tools/build_license.py \
  --source-dir ../spdx-license-list-data \
  --choosealicense-dir ../choosealicense.com
```

上の例は作業ディレクトリがこの一式の置き場 (`license/`) の場合です。詳しい使い方は `license-tools/README.md` を参照してください。再生成のたびに、ツールが件数とリンクの整合、原文の一致を機械的に確認し、結果を表示します。

## 注意事項の作り方

各項目の注意事項は、次の材料から作っています。材料に書かれていない事実は書きません。

- 再配布の条件、改変時の条件、互換性の注意の要点は、原文の該当箇所と choosealicense.com の説明（description）に基づきます。要点を書くときは、根拠となる節や出典を併記しています。
- 表示の要否と商用利用の可否は、choosealicense.com の分類（conditions の include-copyright 系、permissions の commercial-use など）と原文に基づきます。分類タグは各項目の「許諾・条件・制限の一覧」に、タグ名と日本語の説明とともに示します。
- 互換性の注意は、原文の節や choosealicense.com の説明に書かれた記述だけを示します。特定のライセンス同士の組み合わせの可否は断定しません。

## 出典

- SPDX License List: https://spdx.org/licenses/
  - 対象バージョン: 3.29.0（releaseDate は 2026-09-16）
  - 取得経路: 概要一覧は https://spdx.org/licenses/licenses.json 、各ライセンスの本文は https://spdx.org/licenses/<SPDX-ID>.json の `licenseText` から取得しました
  - 取得日: 2026-12-12
- choosealicense.com: https://choosealicense.com/
  - 取得経路: 公式リポジトリ https://github.com/github/choosealicense.com の `_licenses/<slug>.txt`（各ライセンスの説明と分類）と `_data/rules.yml`（分類タグの定義）
  - 取得日: 2026-12-12

この一式は、上記の材料だけから組み立てたものです。引用・転載の際は下記のライセンスと権利関係に従ってください。

## ライセンスと権利関係

権利関係の詳細は [LICENSES.md](LICENSES.md) を参照してください。要点だけを記します。本一式が収録する原文は各ライセンスの本文であり、識別子と本文の正本は SPDX License List です。注意事項の要約は choosealicense.com の説明と分類を材料にしています。SPDX License List のデータの再利用条件の明示的なファイルは確認できなかったため（詳細は LICENSES.md）、一式を公開・再配布する場合は、出典と SPDX バージョンの表示を保持し、原文を改変せずに収録してください。choosealicense.com のサイトコンテンツは CC BY 3.0 で公開されており、本一式はその条件に従って帰属表示を付けています。本一式自体に適用するライセンスの指定はしていません。
