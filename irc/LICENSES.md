# ライセンスと権利関係

この文書は、`~/ukagaka/muse/irc/` の IRC リファレンス一式（IRC リファレンス 484 項目、BOT 運用リファレンス 475 項目、および同梱スキル）が原典4点から必要とするライセンスと権利関係を記録するものです。各項目の説明本文は原典の英語原文をそのまま載せていることを前提に、一式を公開・再配布する場合に必要になる表示（帰属表示、著作権表示の転載など）を原典ごとに整理します。

原典ごとに、2026-12-10 に一次情報で確認した根拠（どの文書のどの部分か）とともに記します。確認できなかった点は、確認できなかったと明記します。本書は権利関係の調査記録であり、法的な助言ではありません。再配布の可否の最終判断は、各原典の表示をすべて満たしたうえで行ってください。

確認先は次のとおりです。

- Modern IRC: https://github.com/ircdocs/modern-irc の `LICENSE` ファイル、および各文書の先頭（front-matter）の著作権者一覧
- RFC 1459: https://www.rfc-editor.org/rfc/rfc1459.txt の Status of This Memo、本文末尾の Authors' Addresses
- RFC 2812: https://www.rfc-editor.org/rfc/rfc2812.txt の Copyright Notice、末尾の第12節 Full Copyright Statement
- IETF Trust Legal Provisions（TLP）5.0: https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/ の第2節 Applicability
- IRCv3: https://github.com/ircv3/ircv3-specifications にライセンスファイルがあるかどうか、および各仕様の先頭の著作権者一覧と、公開サイト https://ircv3.net/ の仕様ページ冒頭の表示

## 1. Modern IRC Client Protocol（ircdocs/modern-irc）

### 確認した権利関係

根拠はリポジトリの `LICENSE` ファイル（https://github.com/ircdocs/modern-irc/blob/master/LICENSE）です。冒頭2文で範囲が限定されています。

> We are not able to (re)license specifications based on IETF RFCs, or those that include contributions from other authors. This is mostly due to the ill-defined copyright status the source documents hold – particularly with regards to creating derivative works that are intended to become IETF specs at some point in the future.
>
> The following license applies to all text that is not derived from prior RFCs.

続いて CC0 1.0 Universal の全文が置かれています。CC0 の要点は次のとおりです。第1項は権利の範囲（複製、改変、配布、翻訳などを含む Copyright and Related Rights）を定めます。第2項 Waiver は、法の許す最大限の範囲で、世界中・期間最大限・媒体を問わず・商業目的を含むすべての目的で、権利を放棄するものです。第3項 Public License Fallback は、放棄が無効と判断された場合の代替として、ロイヤリティフリー・非独占・取消不能の無条件ライセンスを与えるものです。第4項は、商標権と特許権は放棄・許諾の対象でないこと（4.a）、無保証であること（4.b）、他人の権利のクリアランスは自己責任であること（4.c）を定めます。CC0 に帰属表示を条件とする条項はありません。

各文書の著者は、文書先頭の front-matter の `copyrights` 一覧に示されます。例として本体（`index.md`）の著作権者は Jack Allnutt（Kiwi IRC）、Daniel Oaks（ircdocs）、Val Lorentz（Limnoria、Editor）です。公開サイトのレイアウト（`_layouts/default.html`）のフッターには正本 URL とリポジトリへのリンクがありますが、ライセンス文はありません。ライセンスの実体はリポジトリの `LICENSE` ファイルです。

### 再配布に必要な表示

CC0 が及ぶ範囲、すなわち RFC 非由来の Modern IRC の本文については、CC0 の条項上、著作権表示の転載も帰属表示も権利の条件ではありません。著者名を併記してもよいですが、権利条件として求められるものではありません。

ただし CC0 は RFC 由来分には及びません。`LICENSE` 冒頭が再許諾できないと明記する部分は、RFC 1459 と RFC 2812 の権利に従います。Modern IRC の項目のうち RFC の記述に由来するものは、第2節と第3節の表示を満たす必要があります。どの文が RFC 由来で、どの文が Modern IRC の新規記述かを項目単位で切り分ける基準は、`LICENSE` ファイルからは確認できませんでした。この点は本書の未確認事項として第7節に残します。安全側の扱いは、Modern IRC 由来の項目にも原典名（Modern IRC Client Protocol）と出典 URL を併記し、RFC 由来でありうる部分については RFC 側の表示をそのまま満たすことです。CC0 の範囲を超えて、CC0 文書であるかのように RFC 由来分までを CC0 として提示してはいけません。

## 2. RFC 1459（Internet Relay Chat Protocol、1993年5月）

### 確認した権利関係

根拠は https://www.rfc-editor.org/rfc/rfc1459.txt 本体です。冒頭の Status of This Memo には次の1文があります。

> Distribution of this memo is unlimited.

本文全体を検索しましたが、Copyright の語を含む著作権表示も、複製や派生を許す許諾条文もありません。末尾は第12節 Authors' Addresses（Jarkko Oikarinen、Darren Reed の連絡先）で終わり、Full Copyright Statement に相当する節はありません。確認できたのは、配布が無制限である旨の Status の記載と、著者2名の氏名だけです。

### 確認できなかった点

許諾の条件を定める条文が文書内に存在しないため、再配布の条件（表示の要否、改変の可否）を文書の文面からは確認できませんでした。特に、近年の RFC に付く TLP の条項やコード向け BSD ライセンスが RFC 1459 に及ぶかどうかは、文書の文面からは確認できませんでした。第5節のとおり、TLP 5.0 の適用範囲にも RFC 1459 は入りません。

### 再配布に必要な表示

転載すべき著作権表示の原文が存在しないため、転載する表示はありません。存在しない表示を捏造して付けないでください。一方で出典の帰属は保持してください。再配布物には少なくとも、出所が RFC 1459 であること、題名（Internet Relay Chat Protocol）、著者名（J. Oikarinen、D. Reed）、発行年月（May 1993）が分かる形で併記してください。Status の "Distribution of this memo is unlimited." は、配布を妨げる条件が文書内に記されていないことの根拠として、そのまま引用できますが、完全なライセンス条項の代わりにはなりません。

## 3. RFC 2812（Internet Relay Chat: Client Protocol、2000年4月）

### 確認した権利関係

根拠は https://www.rfc-editor.org/rfc/rfc2812.txt 本体です。冒頭の Status of This Memo は Distribution of this memo is unlimited と述べ、直後に Copyright Notice があります。

> Copyright (C) The Internet Society (2000). All Rights Reserved.

末尾の第12節 Full Copyright Statement が許諾条件を定めます。要点は次のとおりです。本書とその翻訳は、コピーして他の者に渡すことができ、説明・注釈したり実装を助けたりする派生著作物を、全部でも一部でも、種類を問わず制限なく作成・複製・公表・配布できます。ただし、その場合も上記の著作権表示と第12節のこの段落を、すべてのコピーと派生著作物に含めなければなりません。一方で本書そのものは、著作権表示や Internet Society 等への参照を取り除くような改変をしてはなりません。例外はインターネット標準の策定目的（その場合は標準化手続の手順に従う）と、英語以外の言語への翻訳に必要な場合だけです。許諾は永久で、The Internet Society やその承継者によって取り消されません。文書と情報は現状有姿で提供され、保証は一切ありません。

### 再配布に必要な表示

RFC 2812 の原文を含む項目を再配布する場合は、次をすべての複製物に含めてください。

- `Copyright (C) The Internet Society (2000). All Rights Reserved.`
- 第12節 Full Copyright Statement の許諾段落（上記要点の原文。省略や要約で置き換えず、原文を転載してください）

加えて、出所が RFC 2812 であることと著者名（C. Kalt、April 2000、Updates: 1459 の Informational 文書）を併記してください。一式は原文を項目ごとに再構成した派生形態です。第12節が認める「説明したり実装を助けたりする派生著作物」に当たることを前提とし、原文の文面自体は改変せず、著作権表示と第12節を同梱することで条件を満たす形にしてください。RFC 2812 本体の改変版であるかのように提示しないでください。

## 4. IRCv3 仕様群（ircv3/ircv3-specifications）

### 確認した権利関係

仕様リポジトリ（https://github.com/ircv3/ircv3-specifications）に独立したライセンスファイルはありません。確認方法は次のとおりです。`LICENSE`、`LICENSE.md`、`COPYING` の各パスの取得は 404 でした。GitHub のリポジトリライセンス取得 API も 404（Not Found）でした。リポジトリのファイル一覧は `.mailmap`、`CONTRIBUTING.md`、`README.md` と仕様ディレクトリだけで、`README.md` と `CONTRIBUTING.md` の本文に再配布や利用を許すライセンス文はありませんでした。

代わりに、各仕様ファイルの先頭（front-matter）の `copyrights` 一覧が著者ごとの著作権表示を示します。例として `echo-message` 拡張仕様は Attila Molnar（2014）と J-P Nurmi（2014）、`sasl-3.2` は Attila Molnar（2014）と William Pitcock（2015）、`message-tags` は Alexey Sokolov（2012-2014）ほか5名、`capability-negotiation` は Kevin L. Mitchell（2004-2012）ほか7名です。期間、氏名、メールアドレスが仕様ごとに示されます。

許諾文そのものは仕様ファイルには書かれていません。公開サイト側のレイアウト（https://github.com/ircv3/ircv3.github.io の `_layouts/spec.html`）が、各仕様の冒頭に著作権表示を描画する際に次の許可文を添えています。

> Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.

公開サイトの仕様ページ（`echo-message`、`message-tags`、`sasl-3.2` の3件で確認）でも、著者ごとの Copyright 行とこの許可文が冒頭に表示されていました。なおサイトリポジトリの `LICENSE` ファイルは添付図（`img/link-icon.svg`、CC-BY 4.0）の説明であり、仕様本文のライセンスではありません。混同しないでください。

### 再配布に必要な表示

IRCv3 の仕様由来の項目を再配布する場合は、仕様ごとに次を保持してください。

- その仕様の front-matter が示す著者ごとの著作権行をすべて（期間、氏名、メールアドレスを公開サイトの表示どおりに）
- 許可文 `Unlimited redistribution and modification of this document is allowed provided that the above copyright notice and this permission notice remains intact.`

一式には IRCv3 拡張仕様 48 項目が含まれます。IRCv3 全体を代表する単一の著作権者は存在せず、表示は仕様単位です。仕様ファイルだけを取得した場合は許可文がファイル内に無い点に注意してください。再配布物には、仕様ごとの著作権行と許可文を項目ごとに同梱する形が安全です。

## 5. IETF Trust Legal Provisions（TLP）5.0 の適用範囲

根拠は https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/ の第1節 Background と第2節 Applicability です。TLP 5.0 の Effective Date は March 25, 2015 です。第2節 b 項は、IETF Trust が与えるライセンスは、(i) Effective Date 以後に IETF へ提出された IETF Contributions と Internet-Drafts、および (ii) Effective Date 以後に公表された IETF RFCs とその他の IETF Documents にのみ適用されると定めます。第2節 c 項は、Effective Date より前に作成・公表されたもの（Pre-Existing IETF Documents）は、貢献・公表時点で効力のあったライセンス規定（RFC 1310、1602、2026、3978、4748 や従前の TLP）に従い続けると定めます。第2節 d 項は、それらの文書で明示的に与えられていない権利は、多くの場合、文書の著者に直接求めるしかなく、IETF Trust と Internet Society はその手続に関与しないと述べています。

RFC 1459 は May 1993、RFC 2812 は April 2000 の公表であり、どちらも Effective Date より前です。したがって両 RFC とも Pre-Existing IETF Documents であり、TLP 5.0 のライセンスは適用されません。具体的には、標準化手続の内外での利用を定める第3節（第3節 c 項の出典明示とレジェンド保持の条件を含む）も、コードコンポーネント向けの Revised BSD License を定める第4節も、著作権表示の書式を定める第6節 b 項（`Copyright (c) <insert year> IETF Trust and the persons identified as the document authors.` の形式）も、両 RFC には及びません。TLP 5.0 の第4節の BSD 許諾を根拠に RFC 1459 や RFC 2812 の原文を再配布することは、本書では確認できませんでした。RFC 2812 については TLP 第3節の条件ではなく、本書第3節で確認した RFC 2812 第12節 Full Copyright Statement が条件になります。RFC 1459 については本書第2節のとおり、文書内に条件条文が無いことが確認結果です。

## 6. 再配布時の表示一覧

一式を公開・再配布する場合は、原文を含むすべての項目について、次の表示を同梱してください。項目の出所が複数原典にまたがる場合は、該当する表示をすべて満たしてください。

| 原典 | 同梱する表示 | 根拠 |
|---|---|---|
| Modern IRC（RFC 非由来分） | 権利条件としての表示は不要。出所名と URL の併記は推奨 | `LICENSE` 冒頭と CC0 1.0 第2項・第3項 |
| Modern IRC（RFC 由来分） | RFC 1459 と RFC 2812 の表示（下記）を満たす | `LICENSE` 冒頭の再許諾不可の留保 |
| RFC 1459 | 転載する著作権表示は無い。出所（RFC 1459、Oikarinen & Reed、May 1993）を帰属表示する | Status の Distribution unlimited のみ。本文に著作権表示なし |
| RFC 2812 | `Copyright (C) The Internet Society (2000). All Rights Reserved.` と第12節 Full Copyright Statement の許諾段落の原文 | Copyright Notice と第12節 |
| IRCv3 仕様群 | 仕様ごとの著者著作権行（期間・氏名・メール）と許可文を保持する | 各仕様の front-matter `copyrights` とサイト `_layouts/spec.html` |

実務上の同梱先は、再配布物に含める `LICENSES.md` 本書と、各リファレンスの出典節を併用する形が考えられます。RFC 2812 の表示は要約で代替せず原文を転載してください。IRCv3 の表示は仕様単位に保持してください。いずれの原典についても、表示を削って再配布することは各条件に反します。

## 7. 確認できなかった点

- RFC 1459 の許諾条件。文書内に著作権表示も許諾条文も無く、"Distribution of this memo is unlimited." の1文だけが確認できました。表示の要否と改変の可否を定める明文は確認できませんでした。
- Modern IRC のうち RFC 由来分と非由来分の切り分け。`LICENSE` は「RFC 非由来分に CC0 を適用する」と定めますが、項目単位・文単位の判定基準は確認できませんでした。再配布時は RFC 由来でありうる部分に RFC 側の表示を満たす扱いが必要です。
- IRCv3 の許可文の所在。許可文は仕様リポジトリのファイルではなく公開サイトのレイアウトにあります。仕様リポジトリ単体では、著作権行は確認できても許可文は確認できませんでした。本書は公開サイトのレイアウトと描画ページを根拠としています。

## 出典リンク

- Modern IRC: https://modern.ircdocs.horse/ 、https://github.com/ircdocs/modern-irc/blob/master/LICENSE
- RFC 1459: https://www.rfc-editor.org/rfc/rfc1459.txt
- RFC 2812: https://www.rfc-editor.org/rfc/rfc2812.txt
- TLP 5.0: https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/
- IRCv3: https://ircv3.net/ 、https://github.com/ircv3/ircv3-specifications 、https://github.com/ircv3/ircv3.github.io/blob/master/_layouts/spec.html

