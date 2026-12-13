# ライセンスと権利関係

この文書は、このフォルダ (`encoding/`) にある文字コード リファレンス一式（HTML リファレンス 380 項目、スキル同梱版 380 項目、および再生成ツール）が、一次情報から必要とするライセンスと権利関係を記録するものです。一式は、WHATWG Encoding Standard の索引と復号器、Unicode Consortium の対応表、RFC 20、RFC 3629 を項目ごとに再構成したものです。一式を公開・再配布する場合に必要になる表示（帰属表示、著作権表示の転載、ライセンスへのリンクなど）を原典ごとに整理します。

根拠は、2026-12-12 に一次情報で確認した次の資料です。

- WHATWG Encoding Standard 本体（フッターの著作権とライセンス表示）: https://encoding.spec.whatwg.org/
- WHATWG の索引ファイル `indexes.json`（同仕様の配布物。ファイル冒頭に権利表示はありません）
- Creative Commons Attribution 4.0 International の deed: https://creativecommons.org/licenses/by/4.0/
- Unicode Consortium の利用条件（Terms of Use）: https://www.unicode.org/terms_of_use.html （転送先は https://www.unicode.org/copyright.html の同一文書。第3節 Permissions, Licenses, and Restrictions on Use）
- Unicode License v3 の全文: https://www.unicode.org/license.txt
- Unicode 対応表（CP932.TXT、SHIFTJIS.TXT、JIS0201.TXT、JIS0208.TXT、JIS0212.TXT）の冒頭表示、および Public/MAPPINGS の ReadMe.txt
- RFC 3629 本体（Copyright Notice と第18節 Full Copyright Statement）: https://www.rfc-editor.org/rfc/rfc3629.txt
- RFC 20 本体（全文）: https://www.rfc-editor.org/rfc/rfc20.txt
- IETF Trust Legal Provisions（TLP）5.0 第2節 Applicability: https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/

確認できなかった点は、確認できなかったと明記します。本書は権利関係の調査記録であり、法的な助言ではありません。再配布の可否の最終判断は、各原典の表示をすべて満たしたうえで行ってください。

## 1. WHATWG Encoding Standard（索引と復号器）— CC BY 4.0

### 確認した権利関係

根拠は仕様本体のフッター表示です。次がそのまま示されています。

> Copyright © WHATWG (Apple, Google, Mozilla, Microsoft). This work is licensed under a Creative Commons Attribution 4.0 International License. To the extent portions of it are incorporated into source code, such portions in the source code are licensed under the BSD 3-Clause License instead. This is the Living Standard.

CC BY 4.0 の deed（概要。法的には deed ではなく legal code が正本です）によれば、利用者は、媒体と形式を問わず、商業目的を含むあらゆる目的で共有（複製と再配布）し、改変して二次著作物を作る（Adapt）ことができます。許諾は、ライセンス条件に従う限り取り消されません。条件は次のとおりです。

- 帰属表示（Attribution）: 適切なクレジットを示し、ライセンスへのリンクを示し、変更した場合はその旨を示すこと。表示は合理的な方法で行い、出典者による推奨・保証を示唆する形にしてはなりません。
- 追加の制限の禁止（No additional restrictions）: ライセンスが許す行為を法的に制限する条項や技術的手段を付けないこと。
- 無保証: ライセンスは保証を与えません。

フッターの留保として、仕様の一部をソースコードに組み込む場合は、その部分は代わりに BSD 3-Clause License の下にあるとされています。本一式が収めるのは仕様の表と手順の再構成（文書としての再配布）であり、ソースコードへ組み込む部分ではありません。

索引ファイル `indexes.json` は仕様と同じ配布元（https://encoding.spec.whatwg.org/indexes.json）から得られるデータファイルで、ファイル自体に著作権表示やライセンス文はありません。仕様本文のライセンスが索引データに及ぶかどうかは、データファイルの文面からは確認できませんでした（第8節の未確認事項）。本一式では、索引データも仕様本体と同じ扱いで帰属表示を付けています。

### 再配布に必要な表示

WHATWG 由来の項目（Shift_JIS と EUC-JP の対応表と規則全般）を含む一式を再配布する場合は、次を示してください。

- 出典の表示: Encoding Standard、出典 URL（https://encoding.spec.whatwg.org/）、および次の引用文
  `Copyright © WHATWG (Apple, Google, Mozilla, Microsoft).`
- ライセンスへのリンク: https://creativecommons.org/licenses/by/4.0/
- 変更した旨の表示: 本一式は仕様を項目ごとに再構成したものである旨（本一式の README.md と各ページの出典ボックスに明記しています）

## 2. Unicode Consortium の対応表 — Unicode License v3

### 確認した権利関係

根拠は Unicode の利用条件です。第2節の定義では、`https://www.unicode.org/Public/` の配下のコンピュータデータファイルが「Unicode Data Files」に含まれます。第3節は、Unicode Products の利用は利用条件に従うこと、一部の素材に対する別途の許諾を除き、公開配布のための複製や改変、製品や刊行物への取り込みを書面の許可なく行わないこと（第3.2項）を定めます。そのうえで第3.3項は、すべての Unicode Data Files と Unicode Software は、資料の時点で示される別途の制限・許諾・ライセンスがない限り、Unicode License v3 の条項に従うと定めています。

本一式が比較に使った対応表（CP932.TXT、SHIFTJIS.TXT、JIS0201.TXT、JIS0208.TXT、JIS0212.TXT）は、いずれも `Public/MAPPINGS/` 配下のデータファイルです。Unicode License v3 の全文によれば、次が許諾されます。データファイルと関連文書の写しを得た者は、誰でも、制限なく（複製、改変、マージ、出版、配布、販売を含む）利用でき、譲渡を受けた者にも同じことを許すことができます。ただし条件として、(a) この著作権と許可の表示がすべての複製物に現れること、または (b) この表示が関連文書（Documentation）に現れることのいずれかが必要です。データファイルとソフトウェアは現状有姿で提供され、一切の保証はありません。権利者の名称は、事前の書面の許可なしに、販売や利用促進の広告に使ってはなりません。

各ファイルの冒頭表示は次のとおりです。

- SHIFTJIS.TXT、JIS0201.TXT、JIS0208.TXT、JIS0212.TXT: 冒頭に `# © 2015 Unicode®, Inc.` と `# For terms of use, see http://www.unicode.org/terms_of_use.html` の2行があります。これらの表の版は Unicode 1.1、表版 2.0 です。SHIFTJIS.TXT と JIS0201.TXT の冒頭には、収める対応は「possible mappings」であり、実際の製品の対応と一致しない場合がある旨の注記もあります。
- CP932.TXT: 冒頭には Name、Unicode version（2.0）、Table version（2.01）、Date（04/15/98）、Contact（Microsoft の担当者名）の表示がありますが、著作権表示（© の行）と利用条件へのリンクはありませんでした。第3.3項の適用（`Public/` 配下の Data Files を一律に v3 とする定め）を根拠に、本一式では v3 の扱いに寄せていますが、個別ファイルの表示からは確認できませんでした（第8節の未確認事項）。

Public/MAPPINGS の ReadMe.txt（2025-10-23 更新）は、これらの対応表を歴史的・資料目的でのみ提供し、多くは機能的に旧式で、今後も更新・訂正しない旨を述べ、現在の変換表については ICU や WHATWG などの資料を参照するよう案内しています。本一式の「表間の違い」の項目は、この位置付けの表との比較です。

### 再配布に必要な表示

Unicode の対応表由来の項目（比較表の数値と「表間の違い」の項目）を含む一式を再配布する場合は、次を同梱してください。

- 著作権表示: `Copyright © 2015 Unicode®, Inc.`（冒頭表示のある4ファイル由来分。付録に全文を載せる Unicode License v3 の表示がこれに当たります）
- Unicode License v3 の著作権と許可の表示（付録 A の原文）。条件 (b) の「関連文書」として、本書（LICENSES.md）を含めて配布してください。
- Unicode や Unicode Consortium の名称は、出典の記述に必要な範囲を超えて、販売や利用促進のために使わないでください（v3 末尾の禁止）。

## 3. RFC 3629（UTF-8）— 第18節の条件

### 確認した権利関係

根拠は https://www.rfc-editor.org/rfc/rfc3629.txt 本体です。冒頭の Status of this Memo は “Distribution of this memo is unlimited.” と述べ、直後に Copyright Notice があります。

> Copyright (C) The Internet Society (2003). All Rights Reserved.

末尾の第18節 Full Copyright Statement が許諾条件を定めます。要点は次のとおりです。本書とその翻訳はコピーして他の者に渡すことができ、説明・注釈したり実装を助けたりする派生著作物を全部でも一部でも種類を問わず制限なく作成・複製・公表・配布できます。ただし、その場合も上記の著作権表示と第18節のこの段落を、すべてのコピーと派生著作物に含めなければなりません。一方で本書そのものは、著作権表示を取り除くような改変をしてはなりません。例外はインターネット標準の策定目的（その場合は標準化手続の手順に従う）と、英語以外の言語への翻訳に必要な場合だけです。許諾は永久で取り消されません。文書と情報は現状有姿で提供され、保証は一切ありません。

### 再配布に必要な表示

RFC 3629 の原文（第3節の表の行、第4節の ABNF の生成）を含む項目を再配布する場合は、次をすべての複製物に含めてください。

- `Copyright (C) The Internet Society (2003). All Rights Reserved.`
- 第18節 Full Copyright Statement の許諾段落（付録 B に原文を転載。省略や要約で置き換えず、原文を転載してください）

加えて、出所が RFC 3629 であること（UTF-8, a transformation format of ISO 10646、F. Yergeau、November 2003、STD 63、Obsoletes: 2279）を併記してください。本一式は原文を項目ごとに再構成した派生形態です。第18節が認める「説明したり実装を助けたりする派生著作物」に当たることを前提とし、RFC 3629 本体の改変版であるかのように提示しないでください。

## 4. RFC 20（ASCII）— 転載すべき表示の原文なし

### 確認した権利関係

根拠は https://www.rfc-editor.org/rfc/rfc20.txt 本体（全文）です。本文全体を検索しましたが、Copyright の語を含む著作権表示も、複製や派生を許す許諾条文も、Status of This Memo に相当する節もありません。冒頭の表記は Network Working Group、Vint Cerf（UCLA）、October 16, 1969 で、本文は USAS X3.4-1968 の表を添付した ASCII の提案で始まり、末尾は第4節 Legend で終わります。確認できたのは、著者名と所属、発行年月の表示だけです。

### 確認できなかった点

許諾の条件を定める条文が文書内に存在しないため、再配布の条件（表示の要否、改変の可否）を文書の文面からは確認できませんでした。第6節のとおり、TLP 5.0 の適用範囲にも RFC 20 は入りません。

### 再配布に必要な表示

転載すべき著作権表示の原文が存在しないため、転載する表示はありません。存在しない表示を捏造して付けないでください。一方で出典の帰属は保持してください。再配布物には少なくとも、出所が RFC 20 であること、題名（ASCII format for Network Interchange）、著者名（V. Cerf, UCLA）、発行年月（October 1969）が分かる形で併記してください。

## 5. IETF Trust Legal Provisions（TLP）5.0 の適用範囲

根拠は https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/ の第2節 Applicability です。TLP 5.0 の Effective Date は March 25, 2015 です。第2節 b 項は、IETF Trust が与えるライセンスは、(i) Effective Date 以後に IETF へ提出された IETF Contributions と Internet-Drafts、および (ii) Effective Date 以後に公表された IETF RFCs とその他の IETF Documents にのみ適用されると定めます。第2節 c 項は、Effective Date より前に作成・公表されたもの（Pre-Existing IETF Documents）は、貢献・公表時点で効力のあったライセンス規定に従い続けると定めます。第2節 d 項は、それらの文書で明示的に与えられていない権利は、多くの場合、文書の著者に直接求めるしかないと述べています。

RFC 20 は October 1969、RFC 3629 は November 2003 の公表であり、どちらも Effective Date より前です。したがって両 RFC とも Pre-Existing IETF Documents であり、TLP 5.0 のライセンスは適用されません。具体的には、コードコンポーネント向けの Revised BSD License を定める TLP の条項を根拠に両 RFC の原文を再配布することは、本書では確認できませんでした。RFC 3629 については第3節で確認した第18節が条件になり、RFC 20 については第4節のとおり、文書内に条件条文が無いことが確認結果です。

## 6. 再配布時の表示一覧

一式を公開・再配布する場合は、原文やデータを含むすべての項目について、次の表示を同梱してください。項目の出所が複数の原典にまたがる場合は、該当する表示をすべて満たしてください。

| 原典 | 同梱する表示 | 根拠 |
|---|---|---|
| WHATWG Encoding Standard（本文と索引） | `Copyright © WHATWG (Apple, Google, Mozilla, Microsoft).`、出典 URL（https://encoding.spec.whatwg.org/）、CC BY 4.0 へのリンク（https://creativecommons.org/licenses/by/4.0/）、変更した旨の表示 | 仕様フッターの表示と CC BY 4.0 の帰属条件 |
| Unicode 対応表（SHIFTJIS.TXT、JIS0201.TXT、JIS0208.TXT、JIS0212.TXT） | `Copyright © 2015 Unicode®, Inc.` と Unicode License v3 の著作権と許可の表示（付録 A） | 利用条件第3.3項（Data Files は v3）と v3 の条件 (a) または (b) |
| Unicode 対応表（CP932.TXT） | 同上（v3 の表示で扱う。個別ファイルに表示がない点は第8節） | 利用条件第3.3項のディレクトリ範囲 |
| RFC 3629 | `Copyright (C) The Internet Society (2003). All Rights Reserved.` と第18節の許諾段落の原文（付録 B） | Copyright Notice と第18節 |
| RFC 20 | 転載する著作権表示は無い。出所（RFC 20、V. Cerf、UCLA、October 1969）を帰属表示する | 本文に著作権表示なし |

実務上の同梱先は、再配布物に含める `LICENSES.md` 本書と、各リファレンスの出典節を併用する形が考えられます。RFC 3629 の表示は要約で代替せず原文を転載してください。表示を削って再配布することは各条件に反します。

## 7. 確認方法の要約

- WHATWG の権利文は仕様本体のフッターから確認し、許諾条件の要点はフッターが示す CC BY 4.0 の deed（https://creativecommons.org/licenses/by/4.0/）で確認しました。
- Unicode の条件は利用条件の第2節（Data Files の定義）と第3節（許諾と制限）で確認し、Unicode License v3 の本文（許可の条件、無保証、名称の使用制限）を通読しました。
- 対応表ファイルの表示は、配布された5ファイル（CP932.TXT、SHIFTJIS.TXT、JIS0201.TXT、JIS0208.TXT、JIS0212.TXT）の冒頭を確認しました。4ファイルに `© 2015 Unicode®, Inc.` と利用条件へのリンクがあり、CP932.TXT にはありませんでした。
- RFC 3629 の条件は冒頭の Copyright Notice と末尾の第18節で確認しました。RFC 20 は本文全体を検索し、Copyright の語と許諾条文が無いことを確認しました。
- TLP 5.0 の適用範囲は第2節 a 項から d 項で確認しました（Effective Date は March 25, 2015）。

## 8. 確認できなかった点

- WHATWG の索引データファイル（`indexes.json`）のライセンス範囲。ファイル自体に権利表示が無く、仕様本文の CC BY 4.0 表示がデータに及ぶかはファイルの文面からは確認できませんでした。本一式では仕様本体と同じ帰属表示を付けています。
- CP932.TXT の個別の権利表示。ファイル冒頭に著作権表示と利用条件へのリンクが無いため、v3 の適用は利用条件第3.3項のディレクトリ範囲（`Public/` 配下の Data Files）によります。個別ファイルの表示を根拠にすることはできませんでした。
- RFC 20 の許諾条件。文書内に著作権表示も許諾条文も無く、表示の要否と改変の可否を定める明文は確認できませんでした。
- JIS の原規格（JIS X 0201、JIS X 0208、JIS X 0212）自体。本一式は原規格を取得しておらず、JIS の範囲は WHATWG の索引と Unicode の対応表を経由して収めています。原規格の原文との一致は、本書では確認していません。
- 商標権と特許権の個別の存否。CC BY 4.0 の deed は保証を与えず、必要な許諾は他にもあり得ると注意しています。各ライセンスの文面以上の調査は行っていません。

## 付録 A: Unicode License v3 の表示

以下は、再配布時の条件 (a) または (b) を満たすために同梱する、Unicode License v3 の著作権と許可の表示です（https://www.unicode.org/license.txt の全文から許可部分を転載）。

> UNICODE LICENSE V3
>
> COPYRIGHT AND PERMISSION NOTICE
>
> Copyright © 1991-2026 Unicode, Inc.
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of data files and any associated documentation (the "Data Files") or software and any associated documentation (the "Software") to deal in the Data Files or Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, and/or sell copies of the Data Files or Software, and to permit persons to whom the Data Files or Software are furnished to do so, provided that either (a) this copyright and permission notice appear with all copies of the Data Files or Software, or (b) this copyright and permission notice appear in associated Documentation.
>
> THE DATA FILES AND SOFTWARE ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT OF THIRD PARTY RIGHTS.
>
> IN NO EVENT SHALL THE COPYRIGHT HOLDER OR HOLDERS INCLUDED IN THIS NOTICE BE LIABLE FOR ANY CLAIM, OR ANY SPECIAL INDIRECT OR CONSEQUENTIAL DAMAGES, OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THE DATA FILES OR SOFTWARE.
>
> Except as contained in this notice, the name of a copyright holder shall not be used in advertising or otherwise to promote the sale, use or other dealings in these Data Files or Software without prior written authorization of the copyright holder.

## 付録 B: RFC 3629 第18節 Full Copyright Statement

以下は、RFC 3629 の第18節の原文です。再配布時の条件を満たすために転載します。

> Copyright (C) The Internet Society (2003). All Rights Reserved.
>
> This document and translations of it may be copied and furnished to others, and derivative works that comment on or otherwise explain it or assist in its implementation may be prepared, copied, published and distributed, in whole or in part, without restriction of any kind, provided that the above copyright notice and this paragraph are included on all such copies and derivative works. However, this document itself may not be modified in any way, such as by removing the copyright notice or references to the Internet Society or other Internet organizations, except as needed for the purpose of developing Internet standards in which case the procedures for copyrights defined in the Internet Standards process must be followed, or as required to translate it into languages other than English.
>
> The limited permissions granted above are perpetual and will not be revoked by the Internet Society or its successors or assignees.
>
> This document and the information contained herein is provided on an "AS IS" basis and THE INTERNET SOCIETY AND THE INTERNET ENGINEERING TASK FORCE DISCLAIMS ALL WARRANTIES, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTY THAT THE USE OF THE INFORMATION HEREIN WILL NOT INFRINGE ANY RIGHTS OR ANY IMPLIED WARRANTIES OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE.

## 付録 C: WHATWG の帰属表示

以下は、WHATWG Encoding Standard のフッターが示す帰属表示です。再配布時の表示としてそのまま使えます（ライセンスへのリンクは https://creativecommons.org/licenses/by/4.0/ を併記してください）。

> Copyright © WHATWG (Apple, Google, Mozilla, Microsoft). This work is licensed under a Creative Commons Attribution 4.0 International License.

## 出典リンク

- WHATWG Encoding Standard: https://encoding.spec.whatwg.org/ 、索引ファイル https://encoding.spec.whatwg.org/indexes.json
- CC BY 4.0 deed: https://creativecommons.org/licenses/by/4.0/
- Unicode 利用条件: https://www.unicode.org/terms_of_use.html 、Unicode License v3: https://www.unicode.org/license.txt
- Unicode 対応表: https://www.unicode.org/Public/MAPPINGS/ （CP932.TXT は VENDORS/MICSFT/WINDOWS/、SHIFTJIS.TXT と JIS0201.TXT・JIS0208.TXT・JIS0212.TXT は OBSOLETE/EASTASIA/JIS/）
- RFC 20: https://www.rfc-editor.org/rfc/rfc20.txt
- RFC 3629: https://www.rfc-editor.org/rfc/rfc3629.txt
- TLP 5.0: https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/

