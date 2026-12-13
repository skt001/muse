# ライセンスと権利関係

この文書は、このフォルダ (`license/`) にあるライセンスリファレンス一式（HTML リファレンス 18 項目、スキル同梱版 18 項目、および再生成ツール）が、SPDX License List と choosealicense.com から必要とするライセンスと権利関係を記録するものです。一式は、SPDX License List の各ライセンス本文を英語のまま収録し、choosealicense.com の説明と分類を材料にした日本語の注意事項を付けています。一式を公開・再配布する場合に必要になる表示を整理します。

根拠は、2026-12-12 に一次情報で確認した次の資料です。生成に使った SPDX License List の対象バージョンは 3.29.0（releaseDate は 2026-09-16）です。

- SPDX License List の公式サイト https://spdx.org/licenses/ （表示されているバージョンと、各ライセンスのページ）
- SPDX License List の概要データ https://spdx.org/licenses/licenses.json と各ライセンスの JSON（例: https://spdx.org/licenses/MIT.json）
- SPDX のデータ公開リポジトリ https://github.com/spdx/license-list-data の README とルートのファイル一覧
- SPDX governance のライセンスに関する文書 https://github.com/spdx/governance/blob/main/4._License.md
- choosealicense.com の各ライセンスのページ、About ページ、Terms of Service、および公式リポジトリ https://github.com/github/choosealicense.com の `LICENSE.md`、`_data/rules.yml`、`_licenses/*.txt`

確認できなかった点は、確認できなかったと明記します。本書は権利関係の調査記録であり、法的な助言ではありません。再配布の可否の最終判断は、本書の条件をすべて満たしたうえで行ってください。

## 1. SPDX License List

### 確認したこと

SPDX License List の公式サイトは、版として `3.29.0 2026-09-16` を表示しています。トップページの説明によれば、SPDX License List は自由・オープン・協働的なソフトウェア、データ、ハードウェア、文書で一般に使われるライセンスの標準的な短い識別子、正式名称、ライセンス本文、正本の URL を含む一覧であり、SPDX 文書やソースファイルなどでライセンスを効率的かつ確実に識別するためのものです。

本一式は、概要一覧（licenses.json: licenseListVersion は `3.29.0`、releaseDate は `2026-09-16T00:00:00Z`）で識別子と正式名称を確認し、各ライセンスの JSON の `licenseText` を原文として収録しました。対象18件すべてについて、GitHub の `license-list-data` リポジトリの `main` ブランチの `text/<SPDX-ID>.txt` と、3.29.0 の JSON の `licenseText` が一致すること（前後の空白を除いて一致）も確認しました。取得に使ったのは公式サイト側の 3.29.0 であり、`main` ブランチの先行する版は採用していません。

SPDX governance のライセンス文書（4._License.md）は、次の3区分を定めています。

- SPDX 仕様（バージョン 2.2.1 より後）は Community Specification License 1.0 で提供される
- 仕様の既存部分のうち、その後 Community Specification License 1.0 のもとで寄与しなかった部分は CC BY 3.0 で提供される
- SPDX のソースコードとソフトウェアは、特に指定がない限り Apache License 2.0 で提供される

SPDX の各ライセンスのページのフッターには `© 2018 SPDX Workgroup a Linux Foundation Project. All Rights Reserved.` と表示されます。

### 確認できなかった点（SPDX 側）

データの再利用条件を定める独立したライセンスファイルは確認できませんでした。根拠は次のとおりです。

- `license-list-data` リポジトリのルート一覧（2026-12-12 に GitHub API で確認）には、`LICENSE`、`LICENSE.md`、`COPYING` に当たるファイルがありません。ルートには `.gitattributes`、`.github`、`CONTRIBUTING.md`、`README.md`、`accessingLicenses.md` と、データ形式ごとのフォルダ（`html`、`json`、`text` など）があります。
- 同リポジトリの README はデータ形式と生成の仕組み、版タグの付け方を説明していますが、データ自体の再利用を許すライセンスの記載は確認できませんでした。
- SPDX governance の上記3区分は、仕様文書とソースコード・ソフトウェアを対象としており、License List のデータ（ライセンス本文の集合）を直接の対象とする記載は確認できませんでした。

このため、本書では SPDX License List のデータや本文集合に対して特定の再利用ライセンスがあるとは主張しません。安全側の扱いとして、本一式は次の形にしています。

- 原文は改変せず、ライセンス本文としてそのまま収録する
- 出典として SPDX License List の名称、正本 URL、対象バージョン（3.29.0 と releaseDate）を各項目と一式全体に明示する
- 識別子と正式名称は SPDX 概要一覧の記載どおりに表示する

なお、収録する個々の本文自体は、それぞれのライセンスの文書です（例: GPL-2.0 の本文は「Everyone is permitted to copy and distribute verbatim copies of this license document, but changing it is not allowed.」と定めています）。本文の複製と再配布は、各本文に定められた条件に従います。

## 2. choosealicense.com

### 確認したこと

choosealicense.com の各ページと About ページのフッターには、次が表示されます。

> The content of this site is licensed under the [Creative Commons Attribution 3.0 Unported License](https://creativecommons.org/licenses/by/3.0/).

サイトの Terms of Service は、第3節で法的助言ではないこと（弁護士ではなく、助言を提供しないこと、判断が必要な場合は自分の弁護士に相談すること）を定め、第4節で保証を否認し、第5節で責任を制限しています。本一式の注意事項も法的助言ではない旨を明記し、Terms of Service のこの姿勢に合わせています。

公式リポジトリ（https://github.com/github/choosealicense.com）の `LICENSE.md` には、`Copyright (c) GitHub, Inc. and contributors` の MIT ライセンス全文が置かれています。

本一式が材料にしたのは、リポジトリの `_licenses/<slug>.txt` にある各ライセンスの front-matter（title、spdx-id、description、permissions、conditions、limitations）と、`_data/rules.yml` にある分類タグの定義です。各項目には、choosealicense.com の説明文（英語）を出典として転載し、分類タグを日本語訳とともに示しています。

### 本一式での扱い

サイトコンテンツの CC BY 3.0 によれば、帰属表示（作成者の表示、資料の出典 URI、ライセンスの URI）を行い、改変した場合はその旨を示すことが求められます。本一式は次を満たす形にしています。

- 帰属表示: 各項目と一式全体に「出典: choosealicense.com」と出典 URL を表示し、最終的なクレジットは GitHub, Inc.（choosealicense.com の運営者）に帰属します
- ライセンス表示: https://creativecommons.org/licenses/by/3.0/ へのリンクを示します
- 変更の表示: 注意事項は choosealicense.com の説明と分類を材料に日本語で要約したものである旨を明記しています

### 確認できなかった点（choosealicense.com 側）

`_licenses/*.txt` と `_data/rules.yml` の個々のファイルについて、CC BY 3.0（サイトコンテンツ）とリポジトリの MIT ライセンス（`LICENSE.md`）のどちらが適用されるかは、各ファイルの front-matter からは確認できませんでした。front-matter にライセンスの指定はありません。したがって本一式は、より条件の厳しいサイトコンテンツ側の CC BY 3.0 に従って帰属表示を付ける形を採用しました。リポジトリの MIT ライセンスは、サイトのソフトウェアとしてのリポジトリに適用されるものとして確認しましたが、要約ファイルへの適用範囲は断定しません。

## 3. 再配布に必要な表示

一式を公開・再配布する場合は、次を含めてください。

| 項目 | 内容 | 根拠 |
|---|---|---|
| SPDX の出典表示 | SPDX License List の名称、正本 URL（https://spdx.org/licenses/）、対象バージョン（3.29.0、releaseDate 2026-09-16） | SPDX 各ページと概要データ（第1節。明示的な再利用ライセンスファイルは確認できなかったため、安全側の扱いとして保持します） |
| 原文の保持 | 各ライセンス本文を改変せず収録すること | 各ライセンス本文の複製条件（第1節） |
| choosealicense.com の帰属表示 | GitHub, Inc.（choosealicense.com）への帰属、出典 URL、CC BY 3.0 へのリンク、日本語要約である旨の表示 | サイトフッターの CC BY 3.0 表示（第2節） |
| 法的助言でない旨 | 注意事項は要約であり、正確な条件は原文による旨の表示 | 本一式の各ページと README の表記。choosealicense.com の Terms of Service 第3節の姿勢 |

本一式自体（構成、日本語の要約文、再生成ツール）に適用するライセンスの指定はしていません。再配布する場合は、上記の表示を保持した一式として配布してください。表示を削って再配布することは上記の条件に反します。

## 4. 確認方法の要約

- SPDX の版と対象範囲は、公式サイト https://spdx.org/licenses/ の表示（3.29.0、2026-09-16）と概要データ licenses.json で確認しました。
- SPDX の本文は、各ライセンスの JSON（spdx.org/licenses/<SPDX-ID>.json）の `licenseText` を取得し、対象18件すべてが `license-list-data` の `main` ブランチの `text/<SPDX-ID>.txt` と一致することを確認しました。
- SPDX データの再利用条件は、`license-list-data` のルート一覧（GitHub API）と README、および SPDX governance の 4._License.md で確認しました。ライセンスファイルは見つからず、governance の3区分は仕様とソースコードを対象とするものでした。
- choosealicense.com は、サイトの各ライセンスページ（説明と permissions / conditions / limitations の表）、About ページ（フッターの CC BY 3.0 表示）、Terms of Service（第3〜5節）、および公式リポジトリの `LICENSE.md`（MIT 全文）、`_licenses/*.txt`、`_data/rules.yml` で確認しました。

## 5. 確認できなかった点

- SPDX License List のデータと本文集合の再利用条件を定める明示的なライセンスファイル。`license-list-data` のルートに `LICENSE` 系のファイルはなく、SPDX governance のライセンス区分は仕様とソースコードを対象とします。ライセンス本文の集合をどの条件で再利用できるかは、確認できませんでした。
- choosealicense.com の `_licenses/*.txt` と `_data/rules.yml` への CC BY 3.0 と MIT の適用範囲。ファイルごとのライセンス指定は front-matter にありませんでした。本一式は CC BY 3.0 に従う形を採用しています。
- 各ライセンスについて、特許権と商標権の個別の存否。原文の規定と choosealicense.com の分類（patent-use、trademark-use）の文面以上の調査は行っていません。
- ライセンス同士の互換性の個別判定。本一式は原文の節と choosealicense.com の説明に書かれた記述だけを示し、組み合わせの可否を断定していません。個別の組み合わせの判断には両ライセンスの原文確認が必要です。
- 日本語の注意事項は本一式の編集による要約であり、公的な翻訳ではありません。原文と食い違う場合は原文によります。
