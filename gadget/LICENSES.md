# ライセンスと権利関係

この文書は、このフォルダ (`gadget/`) にある Muse Gadget リファレンス一式（HTML リファレンス 280 項目、スキル同梱版 280 項目、および再生成ツール）が、公式 Muse Gadget SDK から必要とするライセンスと権利関係を記録するものです。一式は SDK の `protocols/` と `linux/` の一部を項目ごとに再構成したもので、各項目の説明は SDK の記述そのままです。一式を公開・再配布する場合に必要になる表示（ライセンス全文の同梱、著作権表示の保持など）を整理します。

根拠は、2026-12-12 に一次情報で確認した次の資料です。生成に使った SDK のコミットは `6a1630e38ee1444b648beea70b02a2ef10bc9ac1`（コミット日 2026-12-11）です。

- SDK ルートの `LICENSE` ファイル（Apache License 2.0 の全文）
- SDK ルートの `README.md` の License 節（第三者ファイルの例外一覧を含む）
- 取り込み範囲のファイル冒頭の著作権・ライセンス表示（取り込み範囲 57 ファイルを機械的に走査して確認。対象は `protocols/` の Markdown 文書 7 件と `mgcommands.h`、`linux/README.md`、`linux/src/musegadget/` 配下の Python ファイル 48 件です）
- `linux/pyproject.toml` の `license` フィールドと依存関係の宣言

確認できなかった点は、確認できなかったと明記します。本書は権利関係の調査記録であり、法的な助言ではありません。再配布の可否の最終判断は、本書の条件をすべて満たしたうえで行ってください。

## 1. 確認した権利関係

### Muse Gadget SDK 全体 — Apache License 2.0

根拠は SDK ルートの `LICENSE` ファイルです。冒頭は Apache License Version 2.0, January 2004 であり、全文 11,326 bytes が置かれています。SDK の `README.md` の License 節も、次を明記します。

> Muse Gadgets is licensed under the Apache License, Version 2.0, found in `LICENSE`, except for these third-party files, which keep their upstream licenses:

例外一覧の内容は第3節にまとめます。

取り込み範囲のファイルのうち 56 件は、冒頭の表示で `Copyright (c) Meta Platforms, Inc. and affiliates.` と Apache License 2.0 の通知（ライセンス URL を含む）を持ちます。`linux/pyproject.toml` の `license = "Apache-2.0"` の宣言とも一致します。

例外として、`protocols/PIXEL_AVATAR.md` には冒頭に著作権表示も Apache License の通知もありません（ファイルは `# Pixel avatar asset contract (v1)` の見出しで始まります）。このファイルについても、リポジトリ全体を Apache-2.0 とする `LICENSE` ファイルと README の上記宣言が根拠になりますが、ファイル自体から著作権者名と年を確認することはできませんでした。この点は第5節の未確認事項に残します。

SDK ルートに `NOTICE` ファイルはありませんでした（`NOTICE` で始まるファイルは存在しません）。

### Apache License 2.0 の要点

`LICENSE` ファイルの条文に基づく要点は次のとおりです。本文の正確な文面は付録の全文を参照してください。

- 第2節（著作権の許諾）: 寄与者から、複製、派生著作物の作成、公開表示・上演、再許諾、配布を、永久・全世界・非独占・無償・取消不能で許諾します。本一式のような再構成は、この許諾の下で行う派生著作物に当たります。
- 第3節（特許の許諾）: 寄与が単独で、または寄与が提出された時点の Work と組み合わさって不可避に侵害することになる特許請求項に限り、特許の使用・製造・販売などを許諾します。寄与者に対して特許訴訟を起こした場合は、その寄与についての特許許諾が訴の提起日に終了します。
- 第4節（再配布の条件）: Work または派生著作物を、変更の有無を問わず、媒体と形式を問って複製・配布できます。ただし、次の条件を満たす必要があります。
  - (a) Work または派生著作物の受領者にこのライセンスの写しを渡すこと。
  - (b) 変更したファイルには、変更した旨を示す目立つ通知を付けること。
  - (c) 配布する派生著作物の Source 形式に残る、著作権・特許・商標・帰属の通知を保持すること（当該派生著作物の部分に関係しない通知は除きます）。
  - (d) Work に NOTICE ファイルが含まれる場合は、その帰属通知の読み取り可能な写しを、派生著作物に含めること。SDK には NOTICE ファイルが無いため、本一式についてはこの条件は発動しません。将来の SDK に NOTICE が追加された場合、再生成時に対象になります。
  - 変更部分に自身の著作権表示を加えたり、変更分の条件を定めたりすることはできますが、Work の配布がライセンスの条件を満たすことが前提です。
- 第6節（商標）: ライセンスは、許諾者の商号・商標・サービスマーク・製品名の使用権を与えません（Work の出所を記述する合理的かつ慣例的な使用と、NOTICE 内容の複製に必要な場合を除きます）。
- 第7節（無保証）: Work は現状有姿で提供され、権利・非侵害・商品性・特定目的適合性を含む一切の保証がありません。
- 第8節（責任制限）: 寄与者は、ライセンスの行使に起因する損害について、故意・重大な過失を除き、責任を負いません。
- 第9節（保証などの受諾）: 再配布者が保証や補償などを有償で引き受けることはできますが、これは再配布者自身の責任の下で行い、寄与者を免責する形にしなければなりません。

### 本一式への当てはめ

- 本一式は「generated documentation」を含む Object 形式（ライセンス第1節の定義）での再配布に当たります。再生成ツール (`gadget-tools/build_gadget.py`) が生成する HTML と Markdown も同じ扱いです。
- 第4節 (a) への対応として、本書の付録にライセンス全文を収録します。一式を再配布する場合は、本書を含めて配布してください。ライセンスの正本 URL は http://www.apache.org/licenses/LICENSE-2.0 です。
- 第4節 (b) への対応として、一式の README と生成物には、SDK を再構成したものである旨と生成方法が明記されています。変更した旨の表示としてそのまま使えます。
- 第4節 (c) への対応として、生成物の各ページとスキル同梱ファイルには出典と著作権表示 (`Copyright (c) Meta Platforms, Inc. and affiliates.`) を含むクレジットを保持しています。`protocols/PIXEL_AVATAR.md` 由来の項目については、出典ファイル自体に保持すべき表示が無いため、クレジットはリポジトリ全体の表示によります。

## 2. 再配布に必要な表示

一式を公開・再配布する場合は、次を同梱してください。

| 項目 | 内容 | 根拠 |
|---|---|---|
| ライセンス全文 | Apache License 2.0 の全文（本書付録に収録） | ライセンス第4節 (a) |
| 著作権表示 | `Copyright (c) Meta Platforms, Inc. and affiliates.`（生成物のクレジットに保持） | ライセンス第4節 (c)、各ファイル冒頭 |
| 変更の表示 | SDK を再構成した生成物である旨（README と各生成物の表記） | ライセンス第4節 (b) |
| NOTICE | SDK に存在しないため不要。将来追加された場合は第4節 (d) に従う | ライセンス第4節 (d) |

表示を削って再配布することは各条件に反します。商標については、Muse や Meta の名称は出所の記述に必要な範囲を超えて使用しないでください（第6節）。

## 3. SDK の README が列挙する第三者ファイルの例外

SDK の README の License 節は、Apache-2.0 の適用から外れる第三者ファイルを表形式で列挙しています。主な区分は次のとおりです。

- ESP32 のコンポーネントとボード初期化シーケンス（CC0-1.0、MIT、BSD 系、SIL Open Font License 1.1、CC BY 4.0 など、上流ごとに異なるライセンス。`esp32/` 配下）
- `web-flasher/vendor/esp-web-tools/`（Apache-2.0 だが同梱のスタブは GPL-2.0-or-later。`web-flasher/` 配下）
- `xplat/` のコーデック類と機械学習・リンク設定の部品（Apache-2.0、BSD-3-Clause など。上流の著作権表示を持つものを含みます）
- `zephyr/src/zephyr/smp.c`（Apache-2.0、Runtime.io と Nordic Semiconductor の著作権表示）
- `android/lc3-kotlin/` とその Gradle ラッパー（Apache-2.0、Google および Gradle 著者の著作権表示）
- ビルド時に取得される依存（ESP-IDF コンポーネント、LVGL と SDL、libwebp、libopus など。README はそれぞれ独自ライセンスの下にある旨を述べています）

これらの例外ファイルの大半は本一式の取り込み範囲の外にあります。取り込み範囲 57 ファイルの冒頭表示を走査した範囲では、上記のような第三者ライセンスのファイルは含まれていませんでした（第5節の走査範囲の注記を参照してください）。

README には、このほか次の特記があります。

- Apache License は Jollybot アバター (`esp32/avatar`) を対象に含みません。本一式は `esp32/` を取り込まないため、この特記は本一式の項目には影響しません。
- Muse Gadgets Test のサンプル映像はリポジトリに含まれず、アプリが Blender Foundation の CC BY 3.0 の映像を取得します。また同アプリが x264 (GPL-2.0) を使える場合、そのコードはリポジトリに含まれません。本一式は `android/` と `ios/` を取り込まないため影響しません。

また、`linux/pyproject.toml` は実行時依存として `cryptography>=3.3.2` と `websockets>=15` を、テスト用依存として `pytest` を、任意依存として `sounddevice` を宣言します。これらはリポジトリ内に同梱されたコードではなく、本一式にも含まれません。本一式の項目は `musegadget` パッケージ自体のモジュールと docstring のみを対象とするため、依存ライブラリのライセンスは本一式の再配布条件には入りません。

## 4. 確認方法の要約

- ライセンス条文は SDK ルートの `LICENSE` ファイルの全文を読み、第2、3、4、6、7、8、9節で確認しました。
- 例外一覧は SDK ルートの `README.md` の License 節を読みました。
- ファイル冒頭の表示は、取り込み範囲 57 ファイルについて冒頭 2,000 文字を機械的に走査し、`Copyright` の行と Apache License への言及の有無を確認しました。56 件に表示があり、`protocols/PIXEL_AVATAR.md` のみ表示がありませんでした。
- NOTICE ファイルの有無は SDK ルートの一覧で確認しました（存在しません）。
- 依存関係は `linux/pyproject.toml` で確認しました。

## 5. 確認できなかった点

- `protocols/PIXEL_AVATAR.md` の著作権者と年。ファイル冒頭に表示が無いため、リポジトリ全体の `LICENSE` と README の宣言を根拠にするほかない点を確認しました。個別の表示が将来追加される可能性があります。
- 取り込み範囲ファイルの本文中深くに置かれた第三者通知の有無。確認は冒頭表示の走査と README の例外一覧によります。全文の行単位の権利監査は行っていません。SDK の更新で `protocols/` や `linux/src/` の範囲に第三者ファイルが入る場合は、再生成時に README の例外一覧を再確認する必要があります。
- 外部サービスの条件。SDK の README は、ガジェットのペアリングに SDK トークンが必要であり、Gadget SDK Terms を確認するよう案内しています（対象は `gadgets.muse.ai` のページです）。この条件はリポジトリの `LICENSE` ファイルの対象ではなく、本書では確認していません。本一式は文書と実装の再構成物であり、トークンの発行やペアリング自体は行いません。
- 商標権と特許権の個別の存否。ライセンス第3節と第6節の文面以上の調査は行っていません。

## 付録: Apache License 2.0 全文

以下は、生成に使ったコミットの SDK ルートの `LICENSE` ファイルの全文です。再配布時の条件 (第4節 (a)) を満たすために収録します。

Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.



