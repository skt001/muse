---
name: license-reference
description: SPDX License List の有名ライセンス18件（MIT、Apache-2.0、GPL、LGPL、AGPL、BSD、MPL、EPL、CC0、CC-BY、CC-BY-SA、Zlib、ISC、0BSD、Unlicense）のリファレンス。原文と、再配布・表示・商用利用・改変・互換性に関する注意事項を確認するときに使う。
---

# ライセンスリファレンス

出典: SPDX License List https://spdx.org/licenses/ version 3.29.0（releaseDate 2026-09-16T00:00:00Z） の識別子と原文。注意事項の要約: choosealicense.com https://choosealicense.com/ の説明と分類を材料に日本語で要約。本スキルは法的助言ではありません。正確な条件は各項目の「原文」と正本で確認してください。

このスキルは SPDX License List version 3.29.0 から再構成した全 18 項目（許容的なライセンス 8、コピーレフト系ライセンス 7、コンテンツ向けライセンス（CC） 3）を同梱しています。識別子と原文の意味は SPDX によります。同梱リファレンスに無いライセンスや、出典のない互換性の判断は補っていません。

## いつ使うか

- 特定のライセンスの SPDX 識別子、正式名称、原文を確認するとき
- 再配布の条件、表示（著作権表示・ライセンス表示）の要否を確認するとき
- 商用利用や改変が認められるか、改変時に同じライセンスが求められるかを確認するとき
- ライセンス同士の組み合わせについて、出典のある記述を確認するとき（断定はしないこと）

## 手順

1. まず `reference/INDEX.md` で SPDX 識別子を検索する。ファイル名ではなく、見出しの識別子そのもの（例: `MIT`、`GPL-3.0-only`、`lgpl-2.1` の旧識別子で探す場合は `LGPL-2.1-only`）で検索すること。
2. 該当項目の分類（同梱ファイル名）を確認し、`reference/<分類>.md` を開く。分類ファイル: `permissive.md` / `copyleft.md` / `contents.md`。
3. 分類ファイル内で識別子の見出し（`## <SPDX-ID>`）を探し、その項目の「注意事項の要点」「再配布の条件」「表示の要否」「商用利用の可否」「改変時の条件」「互換性の注意」「原文」を読む。
4. 回答するときは、SPDX 識別子と根拠（原文の該当箇所、または choosealicense.com の説明・分類タグ）を併記する。正確な条件が要る場合は、正本 https://spdx.org/licenses/ で原文を確認するよう案内する。

## ルール

- 同梱リファレンスに無いライセンスの原文や条件を補わない。推測で条項を足さない。
- 互換性については、同梱リファレンスの「互換性の注意」に書かれた出典の記述だけを示す。特定の組み合わせの可否を断定しない。
- 注意事項の要約は原文の代わりではありません。法的助言として扱わず、正確な判断が必要な場合は原文と正本を確認するよう案内する。
- 同梱範囲は上記 18 件です。-or-later の表明（GPL-2.0-or-later など）は別項目として同梱していません。その場合は、その旨を明示し、正本 https://spdx.org/licenses/ を参照するよう案内する。
- クレジット: 出典は SPDX License List と choosealicense.com です。再配布の条件はこの一式の LICENSES.md を参照してください。

## 同梱ファイル

- `reference/INDEX.md` — 全項目の索引（SPDX 識別子・正式名称・同梱ファイル）
- `reference/permissive.md` — 許容的なライセンス（8 項目）
- `reference/copyleft.md` — コピーレフト系ライセンス（7 項目）
- `reference/contents.md` — コンテンツ向けライセンス（CC）（3 項目）
