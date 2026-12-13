---
name: nesdev-reference
description: NESdev Wiki の知識リファレンス（CPU、PPU、APU、マッパー、コントローラ、ファイル形式、ハードウェア・ピンナウト、プログラミング）。NES/Famicom の仕様・レジスタ・バンク切り替え・ファイル形式を確認するときに使う。
---

# NESdev リファレンス

出典: NESdev Wiki https://www.nesdev.org/wiki/ (MediaWiki API 経由で取得し項目ごとに再構成)。Wiki の免責ページは投稿情報はパブリックドメインとみなす旨を宣言していますが、既定ライセンスの設定はなく、投稿者によっては個別のライセンス表明があります。権利関係はこの一式の LICENSES.md を参照してください。

このスキルは、NESdev Wiki の記事ページ（名前空間 0）のうち 1008 項目（マッパー 564、CPU 50、PPU 22、APU・音源 35、コントローラ 40、ファイル形式 18、ハードウェア・ピンナウト 112、プログラミング 30、歴史・用語 7、その他 130）を、項目ごとに「書式／説明」へ再構成して同梱しています。仕様の意味は Wiki 本体によります。Wiki に無い仕様は補っていません。画像は同梱しておらず、画像の場所には元のファイルページへのリンク注記が入っています。

## いつ使うか

- NES の CPU（6502 系、レジスタ、アドレッシング、割り込み、DMA）を確認するとき
- PPU のレジスタ、メモリマップ、スクロール、スプライト、パレットを確認するとき
- APU の各チャンネル、フレームカウンタ、ミキサーを確認するとき
- マッパー（iNES/NES 2.0 番号、バンク切り替え、ミラーリング、IRQ）を確認するとき
- コントローラの読み出し方法や入力デバイスを確認するとき
- iNES、NES 2.0、NSF、UNIF、FDS などのファイル形式を確認するとき
- ピンナウト、カートリッジ仕様、ハードウェアの制約を確認するとき

## 手順

1. まず `reference/INDEX.md` で項目名を検索する。ファイル名（スラッグ）ではなく、項目名そのもの（例: `PPU registers`、`MMC3`、`iNES`）で検索すること。
2. 該当項目の分類（同梱ファイル名）を確認し、`reference/<分類>.md` を開く。分類ファイル: `reference/mapper.md` / `reference/cpu.md` / `reference/ppu.md` / `reference/apu.md` / `reference/controller.md` / `reference/fileformat.md` / `reference/hardware.md` / `reference/programming.md` / `reference/history.md` / `reference/misc.md`。
3. 分類ファイル内で項目名の見出し（`## 項目名`）を探し、その項目の「書式」「説明」を読む。項目の冒頭コメントに出典ページと最終編集リビジョンがある。
4. 回答するときは、項目名と根拠（出典ページと本文の記述）を Wiki の記述どおりに示す。項目名と出典ページを併記すると確認しやすい。

## ルール

- 同梱リファレンスに無い仕様を補わない。推測でレジスタ値・チャンネル値・マッパー番号を足さない。
- 本文中の Wiki 内リンクは元の Wiki ページを指します。画像は同梱していないため、図やピンナウト図が必要な場合は、本文中のファイルページへのリンクから Wiki 本体の画像を確認してください。
- 同梱範囲は名前空間 0 の通常記事の一部です（リダイレクト、画像のみのページ、ポータルや外部ツールの一覧、ゲーム一覧は同梱していません）。ユーザーページ、トークページ、フォーラム、外部ツールの配布物も同梱していません。その場合は、その旨を明示し、正本 https://www.nesdev.org/wiki/ を参照するよう案内する。
- クレジット: 出典は NESdev Wiki です。権利関係（免責ページの宣言、既定ライセンスの有無、投稿者個別の表明）はこの一式の LICENSES.md を参照してください。

## 同梱ファイル

- `reference/INDEX.md` — 全項目の索引（項目名・出典ページ・同梱ファイル）
- `reference/mapper.md` — マッパー（564 項目）
- `reference/cpu.md` — CPU（50 項目）
- `reference/ppu.md` — PPU（22 項目）
- `reference/apu.md` — APU・音源（35 項目）
- `reference/controller.md` — コントローラ（40 項目）
- `reference/fileformat.md` — ファイル形式（18 項目）
- `reference/hardware.md` — ハードウェア・ピンナウト（112 項目）
- `reference/programming.md` — プログラミング（30 項目）
- `reference/history.md` — 歴史・用語（7 項目）
- `reference/misc.md` — その他（130 項目）
