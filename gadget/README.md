# Muse Gadget SDK リファレンス一式 — 案内

この文書は、このフォルダ (`gadget/`) にある Muse Gadget SDK のリファレンス一式の案内です。一式そのものは `gadget/` 配下にあり、本書はその入り口と使い方を示します。パスは原則として `gadget/` からの相対表記です。

一式は、公式 Muse Gadget SDK（https://github.com/facebookincubator/muse-gadget-sdk）のうち、プロトコル文書 (`protocols/`) と Linux Device SDK の Python 実装 (`linux/`) だけから組み立てた再構成版です。人間がブラウザで読む静的 HTML のリファレンス、AI エージェントが参照できるスキル、および SDK の更新に追従して両成果物を再生成するツールの3つで構成されます。各項目の説明本文は SDK の記述そのもので、意味の補足や創作はしていません。仕様の正本は SDK リポジトリであり、本一式はその再構成版です。

この一式は、Muse Ember 1.1 の動作確認として、持ち主が指示を出して作成させたものです。SDK の収集、検証、リファレンスとスキルの生成までを AI エージェント（Muse Ember 1.1、Muse 経由で実行）が行いました。生成日は 2026-12-12 です。生成に使った SDK のコミットは `6a1630e38ee1444b648beea70b02a2ef10bc9ac1`（コミット日 2026-12-11）です。

## 前提

- Muse Gadget とは、SDK の README によれば、利用者が自分で用意した ESP32 ボードや Raspberry Pi などの機器に SDK を入れて作る、オープンソースのデバイスです。Muse Gadget SDK リポジトリには ESP32 版、Linux 版、Zephyr 版の各 SDK と、スマートフォン向けのテスト用アプリが含まれます。本一式の取り込み範囲は、そのうち `protocols/` と `linux/` の一部に限ります（下記の「取り込み範囲と除外範囲」を参照してください）。
- 仕様の意味は SDK によります。SDK に無い事実は本一式にも書いていません。項目の説明が出典ファイルの本文・コメント・docstring をそのまま載せているため、疑問が生じた場合は各項目に示す出典ファイルが置かれた SDK 本体を確認してください。
- HTML はファイルを開くだけで読めます。サーバーは不要です。

## 構成

| 成果物 | 置き場所 | 項目数 | 入り口 |
|---|---|---|---|
| Muse Gadget リファレンス（HTML） | `gadget-reference/` | 280 | `index.html` |
| Muse 用スキル | `gadget-skill/` | 上記と同じ 280 項目を同梱 | `SKILL.md` |
| 再生成ツール | `gadget-tools/` | — | `README.md` |

分類別の内訳は次のとおりです。

| 分類 | 件数 | 出典 |
|---|---|---|
| プロトコル概要 | 7 | `protocols/README.md` |
| デバイスの自己記述 | 5 | `protocols/DEVICE.md` |
| クラッシュ報告 | 5 | `protocols/ERROR_REPORT.md` |
| ケーブルミラー | 8 | `protocols/MIRROR.md` |
| ピクセルアバター | 4 | `protocols/PIXEL_AVATAR.md` |
| UI ストリーミング | 12 | `protocols/UI.md` |
| ビデオストリーミング | 17 | `protocols/VIDEO.md` |
| BLE コマンド (mgcommands.h) | 153 | `protocols/mgcommands.h` |
| Linux SDK ガイド | 21 | `linux/README.md` と `linux/src/musegadget/data/guide.md` |
| Linux SDK 実装モジュール | 48 | `linux/src/musegadget/` 配下の Python ファイル |

## 取り込み範囲と除外範囲

取り込んだ範囲は次のとおりです。

- `protocols/` の Markdown 文書 7 件（README、DEVICE、ERROR_REPORT、MIRROR、PIXEL_AVATAR、UI、VIDEO）と `protocols/mgcommands.h`
- `linux/README.md` と `linux/src/musegadget/data/guide.md`
- `linux/src/musegadget/` 配下の Python モジュール 48 ファイル

取り込んでいない範囲は次のとおりです。いずれも、本一式の指示で主な材料とされた `protocols/` のプロトコル文書と `linux/` の Python 実装の外にあるためです。

| 除外した範囲 | 内容 | 備考 |
|---|---|---|
| `android/` | Android 向けテストアプリと Kotlin の LC3 実装 | 取り込みませんでした |
| `esp32/` | ESP32 向け SDK、ファームウェア、ボード定義など | プロトコル文書の本文中に ESP32 への言及がある場合は、その文面のまま項目に残ります |
| `ios/` | iPhone 向けテストアプリ | 取り込みませんでした |
| `zephyr/` | Zephyr 向け SDK | 取り込みませんでした |
| `xplat/` | SDK 間で共有する C ライブラリなど | 取り込みませんでした |
| `web-flasher/` | Web Flasher（ブラウザからファームウェアを書き込む道具） | 取り込みませんでした |
| `avatar_pixel/` | ピクセルアバターのアセットを生成する道具の実装 | プロトコル文書 `protocols/PIXEL_AVATAR.md` は取り込んでいますが、道具の実装は取り込みませんでした |
| `skills/` | 個別機器向けのデバイススキル群 | プロトコル文書の Skills 節（スキルの呼び出し規約）は取り込んでいますが、デバイススキル本体は取り込みませんでした |
| `protocols/test-vectors/` | プロトコルのテストベクトルと参照実装 | テスト用素材のため取り込みませんでした |
| `linux/tests/`、`linux/examples/`、`linux/docs/`、`linux/wakeword/` | テスト、例示、補助文書、ウェイクワードのネイティブ部品 | `linux/src/musegadget/` と `linux/README.md`、`data/guide.md` のみ取り込みました |
| SDK ルートの文書 | `README.md`、`CONTRIBUTING.md`、`CODE_OF_CONDUCT.md` など | ライセンス関係の事実は `LICENSES.md` に記録しましたが、項目としては取り込みませんでした |

項目の数え方は、再生成ツールの規則によります。

- Markdown 文書は、レベル2とレベル3の見出しごとに見出し単位の項目とし、最初の見出しより前の部分を文書ごとの概要項目とします。合計 79 項目です（プロトコル文書 58 項目と Linux SDK ガイド 21 項目）。
- `protocols/mgcommands.h` は、先頭のプロトコルコメントの節ごとに 26 項目、各 `MG_ENUM` 型ごとに 59 項目、各 `MG_*` の `#define` ごとに 68 項目とし、合計 153 項目です。`MG_ENUM` マクロ自体の定義は項目から除きます。
- Linux の Python 実装はモジュールファイルごとに 1 項目とし、合計 48 項目です。各項目には公開トップレベルシンボルと、その docstring または直前のコメントを載せます。

## 使い方

### Muse Gadget リファレンス — `gadget-reference/`

ブラウザで読む静的 HTML です。各項目は「書式／説明／関連項目」の形で構成され、enum の項目には「値の一覧」、Python モジュールの項目には「公開シンボル」が付きます。

- 読み始め: `gadget-reference/index.html`（分類一覧と出典）
- 項目名から探す: `gadget-reference/all-items.html`（全項目索引・絞り込み検索）
- 分類から辿る: `gadget-reference/category/`（分類一覧）から `gadget-reference/item/`（項目ページ）へ

### Muse 用スキル — `gadget-skill/`

AI エージェント（Muse など）が仕様確認のときに参照するためのスキルです。`SKILL.md` に手順とルール、`skill.yaml` に起動条件、`reference/` に分類別の同梱リファレンスと全項目の索引（`reference/INDEX.md`）が入っています。

使い方は `SKILL.md` の手順に従います。要点は、まず `reference/INDEX.md` で項目名を検索し、該当する分類ファイル（`reference/<分類>.md`）で項目を確認することです。同梱リファレンスに無い仕様を補わないルールが `SKILL.md` に定められています。

### 再生成ツール — `gadget-tools/`

SDK が更新されたときに、`gadget-reference/` と `gadget-skill/` を作り直すためのツールです。Python 3 の標準ライブラリのみで動き、SDK のクローン1つから両成果物を1回の実行で再生成します。入力（SDK の場所）と出力先は引数で指定します。

```sh
git clone https://github.com/facebookincubator/muse-gadget-sdk muse-gadget-sdk
python3 gadget-tools/build_gadget.py --source-dir ../muse-gadget-sdk
```

上の例は作業ディレクトリがこの一式の置き場 (`gadget/`) の場合です。詳しい使い方は `gadget-tools/README.md` を参照してください。再生成のたびに、ツールが件数とリンクの整合を機械的に確認し、結果を表示します。

## 出典

- Muse Gadget SDK: https://github.com/facebookincubator/muse-gadget-sdk
  - プロトコル文書: `protocols/`（README、DEVICE、ERROR_REPORT、MIRROR、PIXEL_AVATAR、UI、VIDEO、`mgcommands.h`）
  - Linux Device SDK: `linux/README.md`、`linux/src/musegadget/`

この一式は、上記の SDK 内の材料だけから組み立てたものです。引用・転載の際は下記のライセンスに従ってください。

## ライセンスと権利関係

権利関係の詳細は [LICENSES.md](LICENSES.md) を参照してください。要点だけを記します。Muse Gadget SDK は Apache License 2.0 で公開されています（SDK ルートの `LICENSE` ファイル）。各項目の説明は SDK の記述を再構成したもので、一式を公開・再配布する場合は、LICENSES.md にまとめたとおり、ライセンス全文の同梱、出典ファイルごとの著作権表示の保持、変更した旨の表示が必要になります。SDK の README は、リポジトリ内の特定の第三者ファイルにはそれぞれの上流ライセンスが残る旨を例外として列挙しています。これらの例外ファイルは大半が本一式の取り込み範囲の外にありますが、詳細と確認できなかった点は LICENSES.md に記録しています。
