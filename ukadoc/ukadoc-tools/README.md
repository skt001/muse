# UKADOC リファレンス更新ツール

UKADOC の Markdown 原稿から、人間用リファレンス（`ukadoc-reference/`）と Muse 用スキル（`ukadoc-skill/`）の両成果物を1回の実行で全部再生成する統合ツールです。以前使っていた2本の変換スクリプト（list/ 限定版と全範囲版）を統合し、全範囲版の生成ロジックを土台にしています。原稿の意味は変えず、項目ごとに「書式／引数・Reference／説明／使用例／関連項目」へ再構成するのみです。

出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ (各ページの Markdown 原稿)。ライセンスは CC BY 4.0 https://creativecommons.org/licenses/by/4.0/deed.ja です。原著作者は UKADOC project です。

## 必要なもの

- Python 3（標準ライブラリのみ。追加のインストールは不要です）

## 使い方

入力は次の3つのうち1つを選びます。出力先は `--out-html` と `--out-skill` で指定します（省略時はこのツールの親フォルダにある `ukadoc-reference/` と `ukadoc-skill/` です）。

### 例1: オフライン zip から再生成する（推奨）

正本サイト https://ukatech.shillest.net/ukadoc-spec/ から入手できる公式オフライン zip（Markdown 原稿一式と画像を含む）を使います。zip 内の原稿は一時フォルダへ展開され、実行後に片付けられます。画像も同じ zip から同梱されます。

```sh
python3 build_ukadoc.py --source-zip /path/to/ukadoc-spec-offline.zip
python3 build_ukadoc.py --source-zip /path/to/ukadoc-spec-offline.zip \
  --out-html /path/to/ukadoc-reference --out-skill /path/to/ukadoc-skill
```

### 例2: 展開済みの原稿ツリーから再生成する

Markdown 一式を展開したフォルダ（`INDEX.md`、`manual/`、`descript/`、`list/`、`spec/`、`dev/`、`memo/`、`migration/` があるフォルダ）を指定します。画像を取り出す zip がある場合は `--images-zip` で併せて指定してください（省略時は原稿ツリー内またはその親にある `image/` フォルダを探します）。

```sh
python3 build_ukadoc.py --source-dir /path/to/manuscripts --images-zip /path/to/ukadoc-spec-offline.zip
```

### 例3: サイトから原稿を取得して再生成する

サイトの Markdown 原稿（各ページの URL に `.md` を付けたもの）を `INDEX.md` からリンクを辿って巡回取得します。約2000ファイルの取得になるため、zip を使う例1を推奨します。また、目次から辿れない原稿（孤児として分類末尾に収めたもの）は取得できない場合があります。

```sh
python3 build_ukadoc.py --site-url https://ukatech.shillest.net/ukadoc-spec/
```

## オプション

- `--date YYYY-MM-DD`: 生成日（成果物に表示されます）。省略時は実行日です。
- `--stats-out PATH`: 統計（項目数、分類別件数など）を JSON で書き出します。省略時は標準出力に表示するだけです。
- `--force`: 出力先フォルダに生成物以外のファイルがある場合でも、生成物の上書きを続けます。省略時は想定外のファイルがあると止まります（誤って別のフォルダを出力先に指定した事故を防ぐためです）。再生成時は、出力先に前回の生成物だけがある状態で実行してください。

## 成果物の構成

- 人間用リファレンス: `index.html`（入り口）、`all-items.html`（全項目索引）、`item/`（項目ページ）、`category/`（分類ページ）、`assets/`（スタイル、検索スクリプト、画像）
- スキル: `SKILL.md`、`skill.yaml`、`reference/`（分類別 Markdown と `INDEX.md`）

## 入力の場所について

このスクリプト内に固定のパス（`/tmp` やホームフォルダなど）は置いていません。原稿 zip の場所、原稿ツリーの場所、サイト URL はすべて上記の引数でその都度指定します。一時フォルダは Python の標準機能で作られ、実行後に削除されます。
