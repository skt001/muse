# ライセンスリファレンス再生成ツール

このツールは、SPDX License List のデータと choosealicense.com の要約から、人間用リファレンス（`../license-reference/`）と Muse 用スキル（`../license-skill/`）の両成果物を1回の実行で全部再生成する統合ツールです。識別子と原文の意味は変えず、ライセンスごとに項目化し、注意事項を日本語で付けます。

出典: SPDX License List https://spdx.org/licenses/ の識別子と原文。注意事項の材料は choosealicense.com https://choosealicense.com/ の説明と分類です。権利関係は `../LICENSES.md` を参照してください。このツールも成果物も法的助言ではありません。

## 必要なもの

- Python 3（標準ライブラリのみで、追加のインストールは不要です）

## 使い方

入力は SPDX のデータフォルダ（`--source-dir`）と choosealicense.com の複製フォルダ（`--choosealicense-dir`）の2つです。出力先は `--out-html` と `--out-skill` で指定します（省略時はこのツールの親フォルダにある `license-reference/` と `license-skill/` です）。作業ディレクトリはこの一式の置き場 (`license/`) を前提にした例を示します。

### 例1: 公式リポジトリの複製から再生成する（推奨）

```sh
git clone https://github.com/spdx/license-list-data spdx-license-list-data
git clone https://github.com/github/choosealicense.com choosealicense.com
python3 license-tools/build_license.py \
  --source-dir ../spdx-license-list-data \
  --choosealicense-dir ../choosealicense.com
```

SPDX 側は `json/licenses.json`（概要一覧）と `json/<SPDX-ID>.json` の `licenseText`、または `text/<SPDX-ID>.txt` の本文を使います。choosealicense.com 側は `_licenses/<slug>.txt` の各ライセンス要約を使います。

### 例2: spdx.org から取得したファイルで再生成する

spdx.org の概要一覧（https://spdx.org/licenses/licenses.json）と各ライセンスの JSON（例: https://spdx.org/licenses/MIT.json の `licenseText`）を用意し、概要一覧を `licenses.json`、各 JSON を `<SPDX-ID>.json` の名前で1つのフォルダに置いて指定します。

```sh
python3 license-tools/build_license.py \
  --source-dir /path/to/spdx-files \
  --choosealicense-dir ../choosealicense.com \
  --out-html ../license-reference --out-skill ../license-skill
```

SPDX 側のフォルダは、`json/licenses.json` または `licenses.json` のいずれかを含み、各ライセンスの本文を `json/<SPDX-ID>.json`、`<SPDX-ID>.json`、`text/<SPDX-ID>.txt`、`texts/<SPDX-ID>.txt`、`<SPDX-ID>.txt` のいずれかの形で含んでいれば構いません。

## オプション

- `--date YYYY-MM-DD`: 生成日（成果物に表示されます）。省略時は実行日です。
- `--stats-out PATH`: 統計（項目数、分類別件数、検証結果など）を JSON で書き出します。省略時は標準出力に表示するだけです。
- `--force`: 出力先フォルダに生成物以外のファイルがある場合でも、生成物の上書きを続けます。省略時は想定外のファイルがあると止まります（誤って別のフォルダを出力先に指定した事故を防ぐためです）。再生成時は、出力先に前回の生成物だけがある状態で実行してください。

## 検証

ツールは生成のたびに、できた成果物を機械的に確認し、結果を `PASS` / `FAIL` で表示します。1件でも `FAIL` があれば終了コード 1 で終わります（成果物自体は検査用に書き出されたままになります）。

- 項目ファイル数と項目総数、分類ごとの件数が、入り口ページ・分類ページ・スキル同梱ファイルと一致すること
- 全項目索引（`all-items.html`）が各項目をちょうど1回ずつ載せていること
- 生成された HTML 内の内部リンクがすべてリファレンス内の実在ファイルへ解決できること
- 生成物に、ホームフォルダ配下や一時フォルダ配下を示すローカル環境の絶対パス表記が含まれていないこと
- 全項目に必須の見出し（再配布の条件、表示の要否、商用利用の可否、改変時の条件、互換性の注意、原文など）があること
- 項目ページの原文が、入力した SPDX の本文と一致すること
- SPDX 概要一覧に各識別子があり deprecated でないこと、choosealicense.com の `spdx-id` が想定と一致すること、未知の分類タグが無いこと（違反した場合は `FAIL` になります）

## 項目の数え方と対象

項目化の規則は次のとおりです。対象18件はスクリプト内の `LICENSES` 一覧で固定されています。

- ライセンス1件につき1項目です。分類は読みやすさのための編集上の便宜で、許容的なライセンス 8件、コピーレフト系ライセンス 7件、コンテンツ向けライセンス（CC）3件です。
- SPDX の現行識別子を使います。GPL-2.0-only、GPL-3.0-only、LGPL-2.1-only、LGPL-3.0-only、AGPL-3.0-only は、旧識別子（GPL-2.0 など）の別名として項目内に併記します。zlib は SPDX の識別子 `Zlib` です。
- `-or-later` の表明（GPL-2.0-or-later など）は別項目にしません。

注意事項の日本語文は、スクリプト内の `CURATED`（各ライセンスの要約）と `RULES_JP`（choosealicense.com の分類タグの日本語訳）によります。SPDX の本文が更新されても、注意事項の文面は自動では変わりません。再生成後は、原文の変更箇所に合わせて `CURATED` の記述が合っているか確認してください。対象ライセンスの追加や識別子の変更は、`LICENSES` 一覧と `CURATED` への追記が必要です。

取り込み範囲の詳細（どのライセンスを取り込み、どれを除外したか）は `../README.md` の「対象ライセンスと除外範囲」を参照してください。

## 成果物の構成

- 人間用リファレンス: `index.html`（入り口）、`all-items.html`（全項目索引）、`item/`（項目ページ）、`category/`（分類ページ）、`assets/`（スタイルと検索スクリプト）、`README.md`
- スキル: `SKILL.md`、`skill.yaml`、`reference/`（分類別 Markdown と `INDEX.md`）

## 入力の場所について

このスクリプト内に固定のパスは置いていません。SPDX データと choosealicense.com の複製の場所は上記の引数でその都度指定します。成果物にはローカル環境の絶対パスは書きません。

## 再生成後に確認すること

このツールが再生成するのは `license-reference/` と `license-skill/` の2成果物です。一式の `../README.md` と `../LICENSES.md` はツールでは再生成しません。SPDX が更新された後に再生成した場合は、`../README.md` の項目数・分類内訳・SPDX バージョンが新しい生成結果と一致しているかを確認し、必要なら更新してください。あわせて、SPDX の概要一覧で対象識別子の deprecated 状態が変わっていないか、choosealicense.com の要約に新しい分類タグが加わっていないかを確認してください（検証で `FAIL` になります）。
