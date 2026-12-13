# Muse Gadget リファレンス再生成ツール

このツールは、公式 Muse Gadget SDK（https://github.com/facebookincubator/muse-gadget-sdk）の `protocols/` と `linux/` から、人間用リファレンス（`../gadget-reference/`）と Muse 用スキル（`../gadget-skill/`）の両成果物を1回の実行で全部再生成する統合ツールです。SDK の意味は変えず、項目ごとに「書式／説明／関連項目」へ再構成するのみです。

出典: Muse Gadget SDK https://github.com/facebookincubator/muse-gadget-sdk (protocols/ のプロトコル文書と linux/ の Python 実装)。ライセンスは Apache-2.0 http://www.apache.org/licenses/LICENSE-2.0 です。著作権表示は各ファイル冒頭の Copyright (c) Meta Platforms, Inc. and affiliates. によります (protocols/PIXEL_AVATAR.md には冒頭表示がありません)。再配布の条件は `../LICENSES.md` を参照してください。

## 必要なもの

- Python 3.9 以上（シグネチャの抽出に `ast.unparse` を使います。標準ライブラリのみで、追加のインストールは不要です）

## 使い方

入力は次の2つのうち1つを選びます。出力先は `--out-html` と `--out-skill` で指定します（省略時はこのツールの親フォルダにある `gadget-reference/` と `gadget-skill/` です）。作業ディレクトリはこの一式の置き場 (`gadget/`) を前提にした例を示します。

### 例1: クローンした SDK から再生成する（推奨）

```sh
git clone https://github.com/facebookincubator/muse-gadget-sdk muse-gadget-sdk
python3 gadget-tools/build_gadget.py --source-dir ../muse-gadget-sdk
python3 gadget-tools/build_gadget.py --source-dir ../muse-gadget-sdk \
  --out-html ../gadget-reference --out-skill ../gadget-skill
```

### 例2: SDK の zip から再生成する

zip の中から `protocols/` と `linux/` を含むフォルダを探して一時フォルダへ展開し、実行後に片付けます。

```sh
python3 gadget-tools/build_gadget.py --source-zip /path/to/muse-gadget-sdk.zip
```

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

## 項目の数え方

項目化の規則は機械的なものです。入力ファイルが変われば、規則に従って項目数が変わります。

- Markdown 文書（`protocols/` の 7 件、`linux/README.md`）: レベル2とレベル3の見出しごとに項目とし、最初の見出しより前の部分を文書の概要項目とします。見出しの入れ子は親項目に含めず、子見出しは独立した項目にします。項目同士は「関連項目」と前後ナビゲーションで結びます。
- `linux/src/musegadget/data/guide.md`: ファイル全体で1項目です。
- `protocols/mgcommands.h`: 先頭のプロトコルコメントを節（バナー見出しと、その内側の小見出し）ごと、次に各 `MG_ENUM` 型ごと、各 `MG_*` の `#define` ごとに項目とします。`MG_ENUM` マクロ自体の定義は除きます。enum の項目には、列挙子と値、直前の出典コメントから作る「値の一覧」を付けます。
- `linux/src/musegadget/` 配下の Python ファイル: モジュールファイルごとに1項目です。各項目には公開トップレベルシンボル（クラス、関数、定数。名前が `_` で始まらないもの）の一覧を付けます。説明は docstring があればそれを、無ければ定義の直前のコメントを載せます。どちらも無い場合は、その旨を表示します。

取り込み範囲の詳細（どのフォルダを取り込み、どれを除外したか）は `../README.md` の「取り込み範囲と除外範囲」を参照してください。

## 成果物の構成

- 人間用リファレンス: `index.html`（入り口）、`all-items.html`（全項目索引）、`item/`（項目ページ）、`category/`（分類ページ）、`assets/`（スタイルと検索スクリプト）、`README.md`
- スキル: `SKILL.md`、`skill.yaml`、`reference/`（分類別 Markdown と `INDEX.md`）

## 入力の場所について

このスクリプト内に固定のパスは置いていません。SDK の場所（フォルダまたは zip）は上記の引数でその都度指定します。一時フォルダは Python の標準機能で作られ、zip 入力の場合は実行後に削除されます。

## 再生成後に確認すること

このツールが再生成するのは `gadget-reference/` と `gadget-skill/` の2成果物です。一式の `../README.md` と `../LICENSES.md` はツールでは再生成しません。SDK の更新後に再生成した場合は、`../README.md` の項目数・分類内訳と生成日・コミットが新しい生成結果と一致しているかを確認し、必要なら更新してください。あわせて、SDK の README の License 節に新しい例外ファイルが加わっていないかを確認してください（`../LICENSES.md` 第5節の未確認事項を参照）。
