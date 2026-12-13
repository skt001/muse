---
name: gadget-reference
description: Muse Gadget SDK（protocols/ プロトコル文書と linux/ Python 実装）のリファレンス。BLE コマンド (mgcommands.h)、デバイス自己記述、エラー報告、ビデオ・UI・ミラー、ピクセルアバター、Linux SDK のセットアップとモジュールを確認するときに使う。
---

# Muse Gadget リファレンス

出典: Muse Gadget SDK https://github.com/facebookincubator/muse-gadget-sdk (protocols/ のプロトコル文書と linux/ の Python 実装)。ライセンスは Apache-2.0 http://www.apache.org/licenses/LICENSE-2.0 です。著作権表示は各ファイル冒頭の Copyright (c) Meta Platforms, Inc. and affiliates. によります (protocols/PIXEL_AVATAR.md には冒頭表示がありません)。

このスキルは SDK の protocols/ と linux/ を再構成した全 280 項目（プロトコル概要 7、デバイスの自己記述 5、クラッシュ報告 5、ケーブルミラー 8、ピクセルアバター 4、UI ストリーミング 12、ビデオストリーミング 17、BLE コマンド (mgcommands.h) 153、Linux SDK ガイド 21、Linux SDK 実装モジュール 48）を同梱しています。仕様の意味は SDK によります。SDK に無い仕様は補っていません。

## いつ使うか

- Muse Gadget の BLE プロトコル (コマンド、データ種別、設定パラメータ、エラーコードなど) を確認するとき
- ガジェットが自分を Muse にどう伝えるか (link.register、device.guide) を確認するとき
- クラッシュ報告 (error report) の形式と送ってはいけない内容を確認するとき
- 画面ミラー、ピクセルアバター、UI ストリーミング、ビデオストリーミングのプロトコルを確認するとき
- Linux Device SDK のセットアップ手順や、musegadget パッケージのモジュール・公開シンボルを確認するとき

## 手順

1. まず `reference/INDEX.md` で項目名を検索する。ファイル名（スラッグ）ではなく、項目名そのもの（例: `mg_command_t`、`musegadget.link_client`）で検索すること。
2. 該当項目の分類（同梱ファイル名）を確認し、`reference/<分類>.md` を開く。分類ファイル: `overview.md` / `device.md` / `error-report.md` / `mirror.md` / `pixel-avatar.md` / `ui.md` / `video.md` / `ble-commands.md` / `linux-guide.md` / `linux-sdk.md`。
3. 分類ファイル内で項目名の見出し（`## 項目名`）を探し、その項目の「書式」「説明」（および、あれば「値の一覧」「公開シンボル」）を読む。項目の冒頭コメントに出典ファイルとスラッグがある。
4. 回答するときは、項目名と根拠（出典ファイルと本文の記述）を SDK の記述どおりに示す。項目名と出典ファイルを併記すると確認しやすい。

## ルール

- 同梱リファレンスに無い仕様を補わない。推測でコマンド値・列挙子・シグネチャを足さない。
- 「値の一覧」の出典コメントと「公開シンボル」の説明は出典からの機械的な抽出であり、意味は各項目の「説明」（出典本文・コメント・docstring）に従う。
- 出典に説明コメントや docstring が無い項目は、その旨が書かれている。その場合は例や意味を作らない。
- 同梱範囲は protocols/ の文書と mgcommands.h、linux/README.md、linux/src/musegadget/data/guide.md、linux/src/musegadget 配下の Python モジュールです。android/、esp32/、ios/、zephyr/、xplat/、web-flasher/、avatar_pixel/、skills/ のデバイススキル、protocols/test-vectors/、linux/tests/、linux/examples/、linux/docs/、linux/wakeword/ は同梱していません。その場合は、その旨を明示し、正本 https://github.com/facebookincubator/muse-gadget-sdk を参照するよう案内する。
- クレジット: 出典は Muse Gadget SDK、ライセンスは Apache-2.0 です。再配布の条件はこの一式の LICENSES.md を参照してください。

## 同梱ファイル

- `reference/INDEX.md` — 全項目の索引（項目名・出典ファイル・同梱ファイル）
- `reference/overview.md` — プロトコル概要（7 項目）
- `reference/device.md` — デバイスの自己記述（5 項目）
- `reference/error-report.md` — クラッシュ報告（5 項目）
- `reference/mirror.md` — ケーブルミラー（8 項目）
- `reference/pixel-avatar.md` — ピクセルアバター（4 項目）
- `reference/ui.md` — UI ストリーミング（12 項目）
- `reference/video.md` — ビデオストリーミング（17 項目）
- `reference/ble-commands.md` — BLE コマンド (mgcommands.h)（153 項目）
- `reference/linux-guide.md` — Linux SDK ガイド（21 項目）
- `reference/linux-sdk.md` — Linux SDK 実装モジュール（48 項目）
