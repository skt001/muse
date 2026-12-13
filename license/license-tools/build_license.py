#!/usr/bin/env python3
"""SPDX License List と choosealicense.com の要約から、ライセンスリファレンス
（HTML）と Muse 用スキルを1回の実行で再生成するツール。

入力は次の2フォルダです（いずれも引数で指定します）。

- SPDX のデータ（--source-dir）: SPDX License List のデータフォルダ。
  `json/licenses.json`（概要一覧）と、各ライセンスの本文を次のいずれかの形で含みます。
  - `json/<SPDX-ID>.json` の `licenseText` フィールド（license-list-data の複製）
  - `<SPDX-ID>.json` の `licenseText` フィールド（spdx.org の各ライセンス JSON）
  - `text/<SPDX-ID>.txt` / `texts/<SPDX-ID>.txt` / `<SPDX-ID>.txt`（本文テキスト）
- choosealicense.com の複製（--choosealicense-dir）:
  `_licenses/<slug>.txt`（または `<slug>.txt`）の各ライセンス要約。

出力先は --out-html / --out-skill で指定します（省略時はこのツールの親フォルダにある
`license-reference/` と `license-skill/` です）。

注意事項の日本語文は、このファイル内の CURATED / RULES_JP によります。根拠は
各ライセンス原文（SPDX）と choosealicense.com の要約（description と
permissions / conditions / limitations の分類）です。SPDX の本文が更新された場合は、
生成時に本文の一致を機械的に確認します。注意事項の文面自体は SPDX の更新では
自動では変わりません。新しい SPDX 識別子や choosealicense の分類タグが現れた場合は、
このファイルの対象一覧と RULES_JP の更新が必要です（検証で FAIL になります）。
"""

import argparse
import datetime
import html
import json
import os
import re
import shutil
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# 対象ライセンスと分類（編集上の便宜による分類。法的な分類の正本ではありません）
# (SPDX 識別子, choosealicense スラッグ, 分類スラッグ, 旧識別子（別名）)
# ---------------------------------------------------------------------------

CATEGORIES = [
    ("permissive", "許容的なライセンス", "MIT、Apache-2.0、BSD 系、ISC、0BSD、Zlib、Unlicense など。条件は表示保持などに限られるものが中心です。"),
    ("copyleft", "コピーレフト系ライセンス", "GPL 系、LGPL 系、AGPL、MPL、EPL。派生物や改変への同一ライセンス条件など、コピーレフトの条件を含みます。強弱は各項目で確認してください。"),
    ("contents", "コンテンツ向けライセンス（CC）", "Creative Commons のライセンス。ソフトウェアではなく、文書・画像などのコンテンツ向けの分類です。"),
]

LICENSES = [
    ("MIT", "mit", "permissive", None),
    ("Apache-2.0", "apache-2.0", "permissive", None),
    ("BSD-2-Clause", "bsd-2-clause", "permissive", None),
    ("BSD-3-Clause", "bsd-3-clause", "permissive", None),
    ("ISC", "isc", "permissive", None),
    ("0BSD", "0bsd", "permissive", None),
    ("Zlib", "zlib", "permissive", None),
    ("Unlicense", "unlicense", "permissive", None),
    ("GPL-2.0-only", "gpl-2.0", "copyleft", "GPL-2.0"),
    ("GPL-3.0-only", "gpl-3.0", "copyleft", "GPL-3.0"),
    ("LGPL-2.1-only", "lgpl-2.1", "copyleft", "LGPL-2.1"),
    ("LGPL-3.0-only", "lgpl-3.0", "copyleft", "LGPL-3.0"),
    ("AGPL-3.0-only", "agpl-3.0", "copyleft", "AGPL-3.0"),
    ("MPL-2.0", "mpl-2.0", "copyleft", None),
    ("EPL-2.0", "epl-2.0", "copyleft", None),
    ("CC0-1.0", "cc0-1.0", "contents", None),
    ("CC-BY-4.0", "cc-by-4.0", "contents", None),
    ("CC-BY-SA-4.0", "cc-by-sa-4.0", "contents", None),
]

CAT_LABEL = {slug: label for slug, label, _ in CATEGORIES}
CAT_DESC = {slug: desc for slug, _, desc in CATEGORIES}

# choosealicense.com の _data/rules.yml の定義に対応する日本語訳。
# 英語の定義は rules.yml が正本で、ここはその日本語の言い換えです。
RULES_JP = {
    "commercial-use": ("商用利用", "ライセンス対象とその派生物を商用目的で使えます。"),
    "modifications": ("改変", "ライセンス対象を改変できます。"),
    "distribution": ("配布", "ライセンス対象を配布できます。"),
    "private-use": ("私的使用", "私的に利用し、改変できます。"),
    "patent-use": ("特許利用（許諾）", "寄与者から特許権の明示的な許諾があります。"),
    "include-copyright": ("ライセンスと著作権表示", "ライセンスと著作権表示の写しを同梱する必要があります。"),
    "include-copyright--source": ("ライセンスと著作権表示（ソース形式）", "ソース形式ではライセンスと著作権表示の同梱が必要で、バイナリでは不要と分類されています。"),
    "document-changes": ("変更の明示", "加えた変更を示す必要があります。"),
    "disclose-source": ("ソースコードの開示", "配布時にソースコードを提供する必要があります。"),
    "network-use-disclose": ("ネットワーク利用は配布とみなす", "ネットワークを通じた利用者にソースコードの受け取り機会を与える必要があります。"),
    "same-license": ("同じライセンス", "配布する改変物は同じライセンスで提供する必要があります。"),
    "same-license--file": ("同じライセンス（ファイル単位）", "既存ファイルの改変は同じライセンスで提供する必要があります。"),
    "same-license--library": ("同じライセンス（ライブラリの例外あり）", "改変物は原則同じライセンスですが、ライセンス対象をライブラリとして使う作品には適用されない場合があります。"),
    "trademark-use": ("商標利用（認められていない）", "このライセンスは商標権を与えないことを明示しています。"),
    "liability": ("責任制限", "このライセンスには責任制限の規定があります。"),
    "patent-use--none": ("特許利用（認められていない）", "寄与者の特許権を与えないことを明示しています。"),
    "warranty": ("無保証", "このライセンスは保証を与えません。"),
}


def rule_tag(tag, limitations=False):
    """limitations の patent-use は『認められていない』側として区別する。"""
    if limitations and tag == "patent-use":
        return "patent-use--none"
    return tag


# ---------------------------------------------------------------------------
# 注意事項の要約（日本語）。根拠は各ライセンス原文と choosealicense.com の
# description / 分類です。出典のない互換性の断定は書きません。
# ---------------------------------------------------------------------------

COMPAT_TAII = "本項目は出典の記述を示すもので、特定のライセンス同士の組み合わせの可否を断定するものではありません。組み合わせる場合は、両ライセンスの原文を確認してください。"

CURATED = {
    "MIT": {
        "summary": "短く単純な許容的ライセンスです。著作権表示と許可通知の保持だけが条件で、ライセンス対象も改変物も、より大きな著作物も、別の条件で、ソースコードなしに配布できます（choosealicense.com の説明）。",
        "redistribution": "コピーと配布が認められます。すべてのコピー、または実質的な部分に、著作権表示と許可通知を含めなければなりません（原文）。",
        "modification": "改変が認められます。原文は再許諾（sublicense）を含む権利を与えているため、改変物に別の条件を付けることができます。",
        "compatibility": "choosealicense.com は「derived works and larger works may be distributed under different terms and without source code」と説明しています。" + COMPAT_TAII,
    },
    "Apache-2.0": {
        "summary": "表示の保持が主な条件の許容的ライセンスで、寄与者は特許権を明示的に許諾します。ライセンス対象、改変物、より大きな著作物は、別の条件で、ソースコードなしに配布できます（choosealicense.com の説明）。",
        "redistribution": "原文第4節の条件に従って複製と配布ができます。受領者へライセンスの写しを渡すこと、変更ファイルに変更した旨の目立つ通知を付けること、著作権・特許・商標・帰属の通知を保持すること、NOTICE ファイルが含まれる場合はその帰属通知を含めることが条件です（原文第4節）。",
        "modification": "改変が認められます。変更したファイルには変更した旨を示す目立つ通知が必要です（原文第4節 (b)）。変更部分には自身の著作権表示や別の条件を加えられますが、ライセンス第4節の条件を満たすことが前提です（原文第4節末段）。",
        "compatibility": "特許の許諾は第3節の範囲に限られ、寄与者らに対して特許訴訟を起こすと、その寄与についての特許許諾が訴えの提起日に終了します（原文第3節）。商標の使用権は与えられません（原文第6節）。" + COMPAT_TAII,
    },
    "BSD-2-Clause": {
        "summary": "簡略型の BSD ライセンスです。ソース再配布とバイナリ再配布で、表示の保持の仕方が定められています。",
        "redistribution": "ソースコードの再配布では、著作権表示、条件の一覧、免責の文面を保持しなければなりません。バイナリ形式の再配布では、著作権表示、条件の一覧、免責の文面を、配布に付属する文書や資料に複製しなければなりません（原文の条件1・2）。",
        "modification": "改変の有無を問わず、ソース形式でもバイナリ形式でも再配布できます（原文）。",
        "compatibility": "choosealicense.com は BSD 2-Clause と BSD 3-Clause について「MIT ライセンスとの差はごくわずか」と説明しています。" + COMPAT_TAII,
    },
    "BSD-3-Clause": {
        "summary": "BSD 2-Clause に、権利者と寄与者の氏名を派生製品の推奨などに使えないという第3条を加えたライセンスです（原文の条件3、choosealicense.com の説明）。",
        "redistribution": "ソースコードの再配布では表示を保持し、バイナリ形式の再配布では文書や資料に表示を複製することが条件です（原文の条件1・2）。BSD 2-Clause と同じ表示の仕方です。",
        "modification": "改変の有無を問わず再配布できます。ただし、著作権保持者や寄与者の氏名を、具体的な書面による事前の許可なしに、派生ソフトウェアから作られる製品の推奨や宣伝に使うことはできません（原文の条件3）。",
        "compatibility": "choosealicense.com はこのライセンスを BSD 2-Clause と似た許容的ライセンスと説明しています。" + COMPAT_TAII,
    },
    "ISC": {
        "summary": "短い許容的ライセンスです。目的を問わず、有料でも無料でも、使用、複製、改変、配布が認められます（原文）。",
        "redistribution": "すべてのコピーに、著作権表示と許可通知が表示されていることが条件です（原文）。",
        "modification": "改変が認められます。改変物のライセンス条件を同一に保つ条項は原文にありません。",
        "compatibility": "choosealicense.com は ISC ライセンスを BSD 2-Clause と MIT ライセンスに機能的に等価と説明しています。" + COMPAT_TAII,
    },
    "0BSD": {
        "summary": "条項が最も少ない BSD 系ライセンスです。目的を問わず、有料でも無料でも、使用、複製、改変、配布が認められます（原文）。",
        "redistribution": "原文に再配布の条件は書かれていません。choosealicense.com の分類でも条件（conditions）はありません。",
        "modification": "改変が認められ、改変時の条件は原文に書かれていません。",
        "compatibility": "原文にも choosealicense.com の分類にも、他ライセンスとの関係を制限する条項はありません。" + COMPAT_TAII,
    },
    "Zlib": {
        "summary": "短い許容的ライセンスです。出典の誤表示を禁じ、改変したソース版の明示と、ソース配布における通知の保持を求めます（原文の制限1〜3）。",
        "redistribution": "ソース配布では、この通知を除去したり変更したりできません（原文の制限3）。製品文書での謝辞（acknowledgment）は感謝されるものの必須ではありません（原文の制限1）。",
        "modification": "改変したソース版は、その旨を明確に示しなければならず、原版のソフトウェアと誤認させてはなりません（原文の制限2）。",
        "compatibility": "choosealicense.com はこのライセンスを「compatible with GPL」と説明し、変更したソース版の明示を求めると記しています。本リファレンスではこの記述をそのまま示します。" + COMPAT_TAII,
    },
    "Unlicense": {
        "summary": "著作権法のある法域では、著作権上の利益をパブリックドメインに献げるライセンスです。商用・非商用を問わず、複製、改変、公開、使用、コンパイル、販売、配布が認められます（原文）。",
        "redistribution": "原文に再配布の条件は書かれていません。choosealicense.com の分類でも条件はありません。",
        "modification": "改変が認められ、改変時の条件は原文に書かれていません。",
        "compatibility": "原文にも choosealicense.com の分類にも、他ライセンスとの関係を制限する条項はありません。" + COMPAT_TAII,
    },
    "GPL-2.0-only": {
        "summary": "強いコピーレフトのライセンスです。派生著作物を配布するときは、ソースコードを同じライセンスで提供しなければなりません（choosealicense.com の説明、原文第2・3節）。",
        "redistribution": "ソースコードのコピーを配布するときは、各コピーに著作権表示と無保証の表示を公表し、ライセンスと無保証に関する通知を保持し、受け取る人にライセンスの写しを渡すことが条件です（原文第1節）。オブジェクトコードや実行形式で配布する場合は、対応する機械可読なソースコードを同梱するか、少なくとも3年間有効な書面による提供オファーを付けるなど、第3節の方法のいずれかが必要です。",
        "modification": "改変が認められます。変更したファイルには、変更したことと変更日の目立つ通知が必要です（原文第2節 (a)）。配布する派生物は全体として本ライセンスで供与しなければなりません（原文第2節 (b)）。",
        "compatibility": "原文第6節は、受け取る人へのライセンスの自動付与と、追加の制限の禁止を定めています。原文第10節は、条件の異なる他の自由なプログラムへ組み込む場合に著者へ許可を求めるよう案内しています。" + COMPAT_TAII,
    },
    "GPL-3.0-only": {
        "summary": "強いコピーレフトのライセンスです。ライセンス対象とその改変物の完全なソースコードを、同じライセンスで提供することが条件で、より大きな著作物も含まれます。寄与者は特許権を明示的に許諾します（choosealicense.com の説明）。",
        "redistribution": "第4節により、ライセンス表示と著作権表示を保持し、ライセンスの写しを渡すことが必要です。オブジェクトコード形式で譲渡する場合は、第6節の方法で対応ソース（Corresponding Source）を伝える必要があります。",
        "modification": "改変が認められます。作品には改変した旨と関係する日付の目立つ通知が必要で（第5節 (a)）、本ライセンスで供与している旨の通知が必要です（第5節 (b)）。作品全体を本ライセンスで供与しなければなりません（第5節 (c)）。",
        "compatibility": "原文第13節により、このライセンスの対象作品を GNU AGPL version 3 の作品とリンク・結合して一つの複合著作物にし、譲渡することが認められています。第7節は追加条件（Additional Terms）の範囲を定めています。" + COMPAT_TAII,
    },
    "LGPL-2.1-only": {
        "summary": "主にライブラリ向けのコピーレフト・ライセンスです。choosealicense.com の説明によれば、派生物は同じライセンスでなければなりませんが、対象にリンクするだけの作品はこの制限を受けません。",
        "redistribution": "配布時はライセンスと著作権表示の保持、変更の明示、ソースコードの提供が求められます（choosealicense.com の分類）。ライブラリ自体の改変物の配布には、同じライセンスの条件（same-license--library）が分類されています。",
        "modification": "改変が認められます。ライブラリの改変物には同じライセンスの条件が付きますが、ライブラリにリンクして使うだけの作品（work that uses the library）は、派生物とは区別されます（原文の定義、choosealicense.com の説明）。",
        "compatibility": "対象へのリンクのみで使う作品には制限が及ばない場合があることを、choosealicense.com の説明と分類（same-license--library）が示しています。" + COMPAT_TAII,
    },
    "LGPL-3.0-only": {
        "summary": "コピーレフトのライセンスです。原文は GNU GPL version 3 を「this License」の一部として参照する構成で、choosealicense.com の説明によれば、改変物のソースコードは同じライセンスか GNU GPLv3 で提供します。",
        "redistribution": "配布時はライセンスと著作権表示の保持、変更の明示、ソースコードの提供が求められます（choosealicense.com の分類）。",
        "modification": "改変が認められます。第4節（Combined Works）では、ライブラリと組み合わせた作品を選択した条件で譲渡できますが、ライブラリ部分の改変を妨げないこと、ライブラリの使用と本ライセンスの被覆を示す目立つ通知、GNU GPL と本ライセンス文書の写しの同梱などの条件を満たす必要があります（原文第4節）。",
        "compatibility": "choosealicense.com の説明は、対象の提供するインターフェースを通して使うより大きな著作物は、別の条件で、さらに大きな著作物のソースなしに配布できると記しています。" + COMPAT_TAII,
    },
    "AGPL-3.0-only": {
        "summary": "最も強いコピーレフトのライセンスです。ライセンス対象と改変物の完全なソースコードを、同じライセンスで提供することが条件で、より大きな著作物も含まれます。ネットワーク経由の利用についても条件があります（choosealicense.com の説明）。",
        "redistribution": "配布時はライセンスと著作権表示の保持、変更の明示、ソースコードの提供、同じライセンスでの提供が必要です（choosealicense.com の分類）。",
        "modification": "改変が認められます。改変版をネットワーク経由で利用させる場合、その改変版の対応ソースを受け取る機会を目立って提供しなければなりません（原文第13節、Remote Network Interaction）。",
        "compatibility": "原文第13節は GNU GPL version 3 の作品との利用にも触れています。GNU GPLv3 の原文第13節も、AGPLv3 の作品とのリンク・結合を許可しています。" + COMPAT_TAII,
    },
    "MPL-2.0": {
        "summary": "弱いコピーレフトのライセンスです。ライセンス対象ファイルとその改変のソースコードを同じライセンス（場合により GNU 系ライセンス）で提供することが条件です。寄与者は特許権を明示的に許諾します（choosealicense.com の説明）。",
        "redistribution": "ソース形式の配布はすべて本ライセンスの条件に従います（原文第3.1節）。実行形式で配布する場合は、ソース形式も配布し、受け取る人がソース形式を入手できる方法を知らせる必要があります（原文第3.2節）。",
        "modification": "改変が認められます。Covered Software の改変は本ライセンスで提供します。対象と別ファイルで組み合わせた Larger Work は、choosealicense.com の説明によれば別の条件で配布でき、追加ファイルのソースは不要です。",
        "compatibility": "原文は「Secondary Licenses」との関係を定めています。対象が Secondary License と非両立である旨の Exhibit B 表示がある場合は、その表示が扱いを左右します（原文の定義と Exhibit B）。" + COMPAT_TAII,
    },
    "EPL-2.0": {
        "summary": "商用利用に配慮したコピーレフトのライセンスです。バイナリの商用利用、ロイヤリティフリーの特許許諾、リンクした作品への他ライセンス（商用ライセンスを含む）の使用が可能だと、choosealicense.com の説明は記しています。",
        "redistribution": "配布時はソースコードの開示、ライセンスと著作権表示の保持、同じライセンスでの提供が分類されています（choosealicense.com の分類）。",
        "modification": "改変が認められます。改変物の扱いは配布条件に従います。特許訴訟を起こした受け取り人の権利は、第7節により終了する場合があります（原文第7節）。",
        "compatibility": "choosealicense.com の説明は、リンクした作品に他のライセンスを使えると記しています。" + COMPAT_TAII,
    },
    "CC0-1.0": {
        "summary": "著作権と関連する権利を放棄するツールで、放棄が効かない場合の代替ライセンスも含まれます（原文第2・3項）。ソフトウェアライセンスではありません。",
        "redistribution": "原文に帰属表示やライセンス表示を条件とする条項はありません。choosealicense.com の分類でも条件はありません。",
        "modification": "改変が認められ、改変時の条件は原文に書かれていません。",
        "compatibility": "原文第4項は、商標権と特許権は放棄と許諾の対象でないこと、無保証であることを定めています。" + COMPAT_TAII,
    },
    "CC-BY-4.0": {
        "summary": "クレジットとライセンス表示が主な条件のライセンスで、メディア素材や教育資料、オープンアクセスの科学出版物によく使われます。ソフトウェアには推奨されません（choosealicense.com の説明）。",
        "redistribution": "ライセンス対象を共有する場合は、帰属表示、ライセンス表示、変更した旨の明示など、原文 Section 3(a) の Attribution 条件を満たす必要があります。",
        "modification": "改変が認められます。改変して共有する場合も Section 3(a) の条件が適用され、変更したことが示されている必要があります。",
        "compatibility": "原文 Section 2(b) により、特許権と商標権はこのライセンスで許諾されません。" + COMPAT_TAII,
    },
    "CC-BY-SA-4.0": {
        "summary": "CC-BY-4.0 と同じ帰属条件に加え、派生物を同じライセンスまたは互換ライセンスで共有することを求めるライセンスです。ソフトウェアには推奨されません（choosealicense.com の説明）。",
        "redistribution": "共有時は原文 Section 3(a) の Attribution 条件を満たす必要があります。",
        "modification": "改変が認められます。改変物（Adapted Material）を共有する場合は、Section 3(b) の ShareAlike 条件により、同じライセンスか互換ライセンスで提供しなければなりません。choosealicense.com は Creative Commons の互換ライセンス一覧へリンクしています。",
        "compatibility": "原文 Section 2(b) により、特許権と商標権はこのライセンスで許諾されません。互換ライセンスの判断は Creative Commons 側の情報によります。" + COMPAT_TAII,
    },
}

# 補足の注意（表示の要否・商用利用の節に追加する個別の一文）
EXTRA_NOTE = {
    "Zlib": ("製品文書での謝辞は必須ではありませんが、ソース配布では通知を保持しなければなりません（原文の制限1・3）。", None),
    "BSD-3-Clause": ("権利者と寄与者の氏名は、書面による事前の許可なしに製品の推奨や宣伝に使えません（原文の条件3）。", None),
    "CC0-1.0": (None, "商標権と特許権は放棄と許諾の対象でないため、商用利用の可否とは別に、それらの権利は別途確認が必要です（原文第4項）。"),
    "CC-BY-4.0": (None, "特許権と商標権は許諾されません（原文 Section 2(b)）。"),
    "CC-BY-SA-4.0": (None, "特許権と商標権は許諾されません（原文 Section 2(b)）。"),
    "Apache-2.0": (None, "商標の使用権は与えられません（原文第6節）。"),
    "MPL-2.0": (None, "商標の使用権は与えられません（choosealicense.com の分類で trademark-use）。"),
    "Unlicense": (None, "献身の対象は著作権上の利益であり、特許権の明示的な許諾は choosealicense.com の分類にはありません。"),
}

STYLE_CSS = ':root{--sans-font:-apple-system, BlinkMacSystemFont, "Avenir Next", Avenir, "Nimbus Sans L", Roboto, "Noto Sans", "Segoe UI", Arial, Helvetica, "Helvetica Neue", sans-serif;--serif-font:ui-serif, Georgia, Cambria, "Times New Roman", Times, serif;--mono-font:Consolas, Menlo, Monaco, "Andale Mono", "Ubuntu Mono", monospace;--standard-border-radius:5px;--border-width:1px;--bg:#fff;--accent-bg:#f5f7ff;--text:#212121;--text-light:#585858;--border:#898ea4;--accent:#0d47a1;--accent-hover:#1266e2;--accent-text:var(--bg);--code:#d81b60;--preformatted:#444;--marked:#fd3;--disabled:#efefef}@media (prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#212121;--accent-bg:#2b2b2b;--text:#dcdcdc;--text-light:#ababab;--accent:#ffb300;--accent-hover:#ffe099;--accent-text:var(--bg);--code:#f06292;--preformatted:#ccc;--disabled:#111}img,video{opacity:.8}}*,:before,:after{box-sizing:border-box}textarea,select,input,progress{-webkit-appearance:none;-moz-appearance:none;appearance:none}html{font-family:var(--sans-font);scroll-behavior:smooth}body{color:var(--text);background-color:var(--bg);grid-template-columns:1fr min(45rem,90%) 1fr;margin:0;font-size:1.15rem;line-height:1.5;display:grid}body>*{grid-column:2}body>header{background-color:var(--accent-bg);border-bottom:var(--border-width) solid var(--border);text-align:center;grid-column:1/-1;padding:0 .5rem 2rem}body>header>:only-child{margin-block-start:2rem}body>header h1{max-width:1200px;margin:1rem auto}body>header p{max-width:40rem;margin:1rem auto}main{padding-top:1.5rem}body>footer{color:var(--text-light);text-align:center;border-top:var(--border-width) solid var(--border);margin-top:4rem;padding:2rem 1rem 1.5rem;font-size:.9rem}h1{font-size:3rem}h2{margin-top:3rem;font-size:2.6rem}h3{margin-top:3rem;font-size:2rem}h4{font-size:1.44rem}h5{font-size:1.15rem}h6{font-size:.96rem}p{margin:1.5rem 0}p,h1,h2,h3,h4,h5,h6{overflow-wrap:break-word}h1,h2,h3{line-height:1.1}@media only screen and (width<=720px){h1{font-size:2.5rem}h2{font-size:2.1rem}h3{font-size:1.75rem}h4{font-size:1.25rem}}a,a:visited{color:var(--accent)}a:hover{text-decoration:none}button,.button,a.button,input[type=submit],input[type=reset],input[type=button]{border:var(--border-width) solid var(--accent);background-color:var(--accent);color:var(--accent-text);padding:.5em;line-height:normal;text-decoration:none}.button[aria-disabled=true],input:disabled,textarea:disabled,select:disabled,button[disabled]{cursor:not-allowed;background-color:var(--disabled);border-color:var(--disabled);color:var(--text-light)}input[type=range]{padding:0}abbr[title]{cursor:help;text-decoration-line:underline;text-decoration-style:dotted}button:enabled:hover,.button:not([aria-disabled=true]):hover,input[type=submit]:enabled:hover,input[type=reset]:enabled:hover,input[type=button]:enabled:hover{background-color:var(--accent-hover);border-color:var(--accent-hover);cursor:pointer}.button:focus-visible,button:focus-visible:where(:enabled),input:enabled:focus-visible:where([type=submit],[type=reset],[type=button]){outline:2px solid var(--accent);outline-offset:1px}header nav{padding:1rem 0 0;font-size:1rem;line-height:2}header nav ul,header nav ol{flex-flow:wrap;place-content:space-around center;align-items:center;margin:0;padding:0;list-style-type:none;display:flex}header nav ul li,header nav ol li{display:inline-block}header nav a,header nav a:visited{border:var(--border-width) solid var(--border);border-radius:var(--standard-border-radius);color:var(--text);margin:0 .5rem 1rem;padding:.1rem 1rem;text-decoration:none;display:inline-block}header nav a:hover,header nav a.current,header nav a[aria-current=page],header nav a[aria-current=true]{background:var(--bg);border-color:var(--accent);color:var(--accent);cursor:pointer}@media only screen and (width<=720px){header nav a{border:none;padding:0;line-height:1;text-decoration:underline}header nav a.current{background:0 0}}aside,details,pre,progress{background-color:var(--accent-bg);border:var(--border-width) solid var(--border);border-radius:var(--standard-border-radius);margin-bottom:1rem}aside{float:right;width:30%;margin-inline-start:15px;padding:0 15px;font-size:1rem}[dir=rtl] aside{float:left}@media only screen and (width<=720px){aside{float:none;width:100%;margin-inline-start:0}}article,fieldset,dialog{border:var(--border-width) solid var(--border);border-radius:var(--standard-border-radius);margin-bottom:1rem;padding:1rem}article h2:first-child,section h2:first-child,article h3:first-child,section h3:first-child{margin-top:1rem}section{border-top:var(--border-width) solid var(--border);border-bottom:var(--border-width) solid var(--border);margin:3rem 0;padding:2rem 1rem}section+section,section:first-child{border-top:0;padding-top:0}section+section{margin-top:0}section:last-child{border-bottom:0;padding-bottom:0}details{padding:.7rem 1rem}summary{cursor:pointer;word-break:break-word;margin:-.7rem -1rem;padding:.7rem 1rem;font-weight:700}details[open]>summary+*{margin-top:0}details[open]>summary{margin-bottom:.5rem}details[open]>:last-child{margin-bottom:0}details h2:first-of-type{margin-top:0}table{border-collapse:collapse;margin:1.5rem 0}figure>table{width:max-content;margin:0}td,th{border:var(--border-width) solid var(--border);text-align:start;padding:.5rem}th{background-color:var(--accent-bg);font-weight:700}tr:nth-child(2n){background-color:var(--accent-bg)}table caption{margin-bottom:.5rem;font-weight:700}textarea,select,input,button,.button{font-size:inherit;border-radius:var(--standard-border-radius);box-shadow:none;max-width:100%;margin-bottom:.5rem;padding:.5em;font-family:inherit;display:inline-block}textarea,select,input{color:var(--text);background-color:var(--bg);border:var(--border-width) solid var(--border)}label{display:block}textarea:not([cols]){width:100%}select:not([multiple]){background-image:linear-gradient(45deg, transparent 49%, var(--text) 51%), linear-gradient(135deg, var(--text) 51%, transparent 49%);background-position:calc(100% - 15px),calc(100% - 10px);background-repeat:no-repeat;background-size:5px 5px,5px 5px;padding-inline-end:25px}[dir=rtl] select:not([multiple]){background-position:10px,15px}input[type=checkbox],input[type=radio]{vertical-align:middle;width:min-content;position:relative}input[type=checkbox]+label,input[type=radio]+label{display:inline-block}input[type=radio]{border-radius:100%}input[type=checkbox]:checked,input[type=radio]:checked{background-color:var(--accent)}input[type=checkbox]:checked:after{content:" ";border-right:solid var(--bg) .08em;border-bottom:solid var(--bg) .08em;background-color:#0000;border-radius:0;width:.2em;height:.4em;font-size:1.8em;position:absolute;top:.04em;left:.18em;transform:rotate(45deg)}input[type=radio]:checked:after{content:" ";background-color:var(--bg);border-radius:100%;width:.3em;height:.3em;font-size:1.8em;position:absolute;top:.125em;left:.125em}@media only screen and (width<=720px){textarea,select,input{width:100%}}input[type=color]{height:2.5rem;padding:.2rem}input[type=file]{border:0}hr{height:var(--border-width);background:var(--border);border:none;margin:1rem auto}mark{border-radius:var(--standard-border-radius);background-color:var(--marked);color:#000;padding:2px 5px}mark a{color:var(--accent)}img,video{border-radius:var(--standard-border-radius);max-width:100%;height:auto}figure{margin:0;display:block;overflow-x:auto}figure>img,figure>picture>img{margin-inline:auto;display:block}figcaption{text-align:center;color:var(--text-light);margin-block:1rem;font-size:.9rem;position:sticky;left:0}blockquote{border-inline-start:.35rem solid var(--accent);color:var(--text-light);margin-block:2rem;margin-inline:2rem 0;padding:.4rem .8rem;font-style:italic}cite{color:var(--text-light);font-size:.9rem;font-style:normal}dt{color:var(--text-light)}code,pre,pre span,kbd,samp{font-family:var(--mono-font);color:var(--code)}kbd{color:var(--preformatted);border:var(--border-width) solid var(--preformatted);border-bottom:3px solid var(--preformatted);border-radius:var(--standard-border-radius);padding:.1rem .4rem}pre{max-width:100%;color:var(--preformatted);padding:1rem 1.4rem;overflow:auto}pre code{color:var(--preformatted);background:0 0;margin:0;padding:0}progress{width:100%}progress:indeterminate{background-color:var(--accent-bg)}progress::-webkit-progress-bar{border-radius:var(--standard-border-radius);background-color:var(--accent-bg)}progress::-webkit-progress-value{border-radius:var(--standard-border-radius);background-color:var(--accent)}progress::-moz-progress-bar{border-radius:var(--standard-border-radius);background-color:var(--accent);transition-property:width;transition-duration:.3s}progress:indeterminate::-moz-progress-bar{background-color:var(--accent-bg)}dialog{background-color:var(--bg);max-width:40rem;margin:auto}dialog::backdrop{background-color:var(--bg);opacity:.8}dialog h2:first-of-type{margin-top:0}@media only screen and (width<=720px){dialog{max-width:calc(100vw - 2rem)}}sup,sub{vertical-align:baseline;position:relative}sup{top:-.4em}sub{top:.3em}.notice{background:var(--accent-bg);border:var(--border-width) solid var(--border);border-radius:var(--standard-border-radius);margin:2rem 0;padding:1.5rem}div.notice p:first-of-type{margin-top:0}div.notice p:last-of-type{margin-bottom:0}@media print{@page{margin:1cm}body{display:block}body>header{background-color:unset}body>header nav,body>footer{display:none}article{border:none;padding:0}a[href^=http]:after{content:" <" attr(href) ">"}abbr[title]:after{content:" (" attr(title) ")"}a{text-decoration:none}p{widows:3;orphans:3}hr{border-top:var(--border-width) solid var(--border)}mark{border:var(--border-width) solid var(--border)}figure{break-inside:avoid}pre code{white-space:pre-wrap}}'

SEARCH_JS = """document.addEventListener('DOMContentLoaded', function () {
  var input = document.getElementById('filter');
  if (!input) return;
  var items = Array.prototype.slice.call(document.querySelectorAll('[data-search]'));
  var heads = Array.prototype.slice.call(document.querySelectorAll('[data-bucket]'));
  input.addEventListener('input', function () {
    var q = input.value.toLowerCase();
    items.forEach(function (el) {
      el.style.display = (!q || el.getAttribute('data-search').toLowerCase().indexOf(q) !== -1) ? '' : 'none';
    });
    heads.forEach(function (el) {
      var bucket = el.getAttribute('data-bucket');
      var any = items.some(function (el2) { return el2.getAttribute('data-bucket') === bucket && el2.style.display !== 'none'; });
      el.style.display = any ? '' : 'none';
    });
  });
});
"""

ITEM_HEADINGS = ["注意事項の要点", "再配布の条件", "表示の要否", "商用利用の可否", "改変時の条件", "互換性の注意", "許諾・条件・制限の一覧", "原文", "関連項目"]


class BuildError(Exception):
    pass


def esc(s):
    return html.escape(s, quote=True)


def load_spdx_summary(spdx_dir):
    for cand in (spdx_dir / "json" / "licenses.json", spdx_dir / "licenses.json"):
        if cand.is_file():
            data = json.loads(cand.read_text(encoding="utf-8"))
            return data
    raise BuildError("SPDX 概要一覧 licenses.json が見つかりません（json/licenses.json または licenses.json を含むフォルダを指定してください）")


def load_spdx_text(spdx_dir, spdx_id):
    """返り値: (本文, 経路の種別)。種別は成果物には出しません。"""
    errors = []
    for cand in (spdx_dir / "json" / f"{spdx_id}.json", spdx_dir / f"{spdx_id}.json"):
        if cand.is_file():
            try:
                data = json.loads(cand.read_text(encoding="utf-8"))
            except Exception as e:  # noqa: BLE001
                errors.append(f"{cand.name}: JSON 読み込み失敗 {e}")
                continue
            text = data.get("licenseText") or ""
            if text.strip():
                return text.strip(), "json"
            errors.append(f"{cand.name}: licenseText が空です")
    for cand in (spdx_dir / "text" / f"{spdx_id}.txt", spdx_dir / "texts" / f"{spdx_id}.txt", spdx_dir / f"{spdx_id}.txt"):
        if cand.is_file():
            text = cand.read_text(encoding="utf-8", errors="strict")
            stripped = text.strip()
            if stripped.startswith("<") and ("404" in stripped[:200] or "html" in stripped[:200].lower()):
                errors.append(f"{cand.name}: HTML のエラーページのようです")
                continue
            if stripped:
                return stripped, "text"
            errors.append(f"{cand.name}: 本文が空です")
    raise BuildError(f"{spdx_id}: SPDX 本文が見つかりませんでした。{'; '.join(errors)}")


def strip_html_tags(s):
    s = re.sub(r"</a>", "", s)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s).strip()


def parse_choosealicense(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise BuildError(f"{path.name}: front-matter がありません")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise BuildError(f"{path.name}: front-matter の区切りがありません")
    fm = parts[1]

    def scalar(key):
        m = re.search(rf"^{re.escape(key)}:\s*(.*)$", fm, re.M)
        return m.group(1).strip() if m else ""

    def listing(key):
        m = re.search(rf"^{re.escape(key)}:\s*\n((?:[ \t]+-\s+.*\n?)+)", fm, re.M)
        if not m:
            # conditions: [] のような空一覧
            if re.search(rf"^{re.escape(key)}:\s*\[\]", fm, re.M):
                return []
            raise BuildError(f"{path.name}: '{key}' の一覧が解析できません")
        return re.findall(r"-\s+(\S+)", m.group(1))

    return {
        "title": scalar("title"),
        "spdx_id": scalar("spdx-id"),
        "description": strip_html_tags(scalar("description")),
        "permissions": listing("permissions"),
        "conditions": listing("conditions"),
        "limitations": listing("limitations"),
    }


def load_items(spdx_dir, ca_dir, problems):
    summary = load_spdx_summary(spdx_dir)
    version = str(summary.get("licenseListVersion") or "")
    release = str(summary.get("releaseDate") or "")
    by_id = {e.get("licenseId"): e for e in summary.get("licenses", [])}
    items = []
    for spdx_id, slug, cat, alias in LICENSES:
        entry = by_id.get(spdx_id)
        if entry is None:
            raise BuildError(f"{spdx_id}: SPDX 概要一覧にありません。SPDX の更新で識別子が変わった可能性があります")
        if entry.get("isDeprecatedLicenseId"):
            problems.append(f"{spdx_id}: SPDX で deprecated とされています。現行識別子への置き換えを検討してください")
        text, route = load_spdx_text(spdx_dir, spdx_id)
        ca_path = None
        for cand in (ca_dir / "_licenses" / f"{slug}.txt", ca_dir / f"{slug}.txt"):
            if cand.is_file():
                ca_path = cand
                break
        if ca_path is None:
            raise BuildError(f"{spdx_id}: choosealicense の要約ファイル（{slug}.txt）が見つかりません")
        ca = parse_choosealicense(ca_path)
        expected_ids = {spdx_id} | ({alias} if alias else set())
        if ca["spdx_id"] not in expected_ids:
            problems.append(f"{spdx_id}: choosealicense の spdx-id '{ca['spdx_id']}' が想定（{sorted(expected_ids)}）と一致しません")
        for group in ("permissions", "conditions", "limitations"):
            for tag in ca[group]:
                key = rule_tag(tag, limitations=(group == "limitations"))
                if key not in RULES_JP:
                    problems.append(f"{spdx_id}: 未知の分類タグ '{tag}'（{group}）。RULES_JP への追加が必要です")
        items.append({
            "id": spdx_id, "slug": slug, "cat": cat, "alias": alias,
            "name": entry.get("name") or ca["title"],
            "text": text, "route": route, "ca": ca,
            "osi": bool(entry.get("isOsiApproved")), "fsf": bool(entry.get("isFsfLibre")),
        })
    return items, version, release


def conditions_of(item):
    return item["ca"]["conditions"]


def attribution_text(item):
    conds = conditions_of(item)
    extra = (EXTRA_NOTE.get(item["id"]) or (None, None))[0]
    if "include-copyright" in conds:
        base = "要します。ライセンスと著作権表示の写しを、ライセンス対象とともに同梱し、通知を保持してください（原文および choosealicense.com の分類 include-copyright）。"
    elif "include-copyright--source" in conds:
        base = "ソース形式では要します。ライセンスと著作権表示はソース形式の配布に含める必要がありますが、バイナリでは不要と分類されています（choosealicense.com の分類 include-copyright--source）。"
    else:
        base = "原文の条件として表示は求められません。choosealicense.com の分類でも include-copyright 系の条件はありません。出典の明記は権利の条件ではありませんが、出典情報として併記することを推奨します。"
    parts = [base]
    if extra:
        parts.append(extra)
    if "document-changes" in conds:
        parts.append("あわせて、変更の明示（document-changes）が条件に分類されています。詳しくは「改変時の条件」を参照してください。")
    return " ".join(parts)


def commercial_text(item):
    perm = item["ca"]["permissions"]
    lims = item["ca"]["limitations"]
    if "commercial-use" in perm:
        base = "可と分類されています。choosealicense.com は commercial-use を「ライセンス対象と派生物を商用目的で使える」と定義しています。"
    else:
        base = "choosealicense.com の分類で commercial-use の許諾はありません。使用前に原文を確認してください。"
    parts = [base]
    if "patent-use" in perm:
        parts.append("特許権については、寄与者からの明示的な許諾（patent-use）があると分類されています。")
    elif "patent-use" in lims:
        parts.append("特許権については、寄与者の特許権を与えないことを明示する制限（patent-use）があります。")
    else:
        parts.append("特許権の明示的な許諾は分類されていません。特許権が問題になる場合は原文で確認してください。")
    if "trademark-use" in lims:
        parts.append("商標権については、与えないことを明示する制限（trademark-use）があります。")
    extra = (EXTRA_NOTE.get(item["id"]) or (None, None))[1]
    if extra:
        parts.append(extra)
    return " ".join(parts)


def rule_list_html(tags, limitations=False):
    if not tags:
        return '<p class="none-note">該当なし（choosealicense.com の分類にありません）。</p>'
    out = ["<ul>"]
    for tag in tags:
        key = rule_tag(tag, limitations=limitations)
        label, expl = RULES_JP.get(key, (tag, "RULES_JP に未登録のタグです。"))
        out.append(f"<li><strong>{esc(label)}</strong>（<code>{esc(tag)}</code>）: {esc(expl)}</li>")
    out.append("</ul>")
    return "".join(out)


def rule_list_md(tags, limitations=False):
    if not tags:
        return "該当なし（choosealicense.com の分類にありません）。"
    lines = []
    for tag in tags:
        key = rule_tag(tag, limitations=limitations)
        label, expl = RULES_JP.get(key, (tag, "RULES_JP に未登録のタグです。"))
        lines.append(f"- **{label}**（`{tag}`）: {expl}")
    return "\n".join(lines)


def credit_html(version, release, date):
    ver = f"version {version}" + (f"（releaseDate {release}）" if release else "")
    return (
        "<strong>出典とクレジット:</strong> 識別子と原文の正本は "
        '<a href="https://spdx.org/licenses/">SPDX License List</a>'
        f"{esc(ver)}です。注意事項の要約は "
        '<a href="https://choosealicense.com/">choosealicense.com</a>'
        " の説明と分類を材料に、日本語で要約したものです。"
        "<p>このリファレンスは法的助言ではありません。各ライセンスの正確な条件は「原文」の節と正本で確認してください。</p>"
    )


def credit_plain(version, release, date):
    ver = f"version {version}" + (f"（releaseDate {release}）" if release else "")
    return (
        f"出典: SPDX License List https://spdx.org/licenses/ {ver} の識別子と原文。"
        "注意事項の要約: choosealicense.com https://choosealicense.com/ の説明と分類を材料に日本語で要約。"
        "本スキルは法的助言ではありません。正確な条件は各項目の「原文」と正本で確認してください。"
    )


def page_head(title, prefix):
    return (
        "<!DOCTYPE html>\n<html lang=\"ja\">\n<head>\n<meta charset=\"utf-8\">\n"
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{esc(title)}</title>\n"
        f'<link rel="stylesheet" href="{prefix}assets/style.css">\n'
        f'<script src="{prefix}assets/search.js" defer></script>\n'
        "</head>\n<body>\n<div class=\"wrap\">\n"
    )


def page_foot(version, release, date):
    ver = f"SPDX License List version {version}" + (f"（releaseDate {release}）" if release else "")
    return (
        "<footer>\n"
        f"<p>出典: <a href=\"https://spdx.org/licenses/\">SPDX License List</a> {esc(ver)} ／ "
        "<a href=\"https://choosealicense.com/\">choosealicense.com</a>。法的助言ではありません。</p>\n"
        f"<p>生成日: {esc(date)}</p>\n</footer>\n</div>\n</body>\n</html>\n"
    )


def item_filename(item):
    return f"{item['id']}.html"


def build_index(items, version, release, date):
    total = len(items)
    counts = {c: sum(1 for i in items if i["cat"] == c) for c, _, _ in CATEGORIES}
    cat_items = "".join(
        f'<li data-category-count="{c}:{counts[c]}"><a href="category/{c}.html">{esc(CAT_LABEL[c])}</a> '
        f'<span class="count">({counts[c]} 項目) — {esc(CAT_DESC[c])}</span></li>\n'
        for c, _, _ in CATEGORIES
    )
    body = f"""<header class="top">
<div class="crumbs">ライセンスリファレンス</div>
</header>
<h1>ライセンスリファレンス</h1>
<p>有名なソフトウェアライセンスとコンテンツ向けライセンス {total} 件について、SPDX の原文と日本語の注意事項をまとめたリファレンスです。各項目は「注意事項の要点／再配布の条件／表示の要否／商用利用の可否／改変時の条件／互換性の注意／原文」で構成されます。見出しと案内は日本語で、原文は英語のまま掲載しています。</p>
<div class="credit">{credit_html(version, release, date)}</div>
<p>取り込み範囲: <strong data-total-count="{total}">{total} 項目</strong>（下記 {len(CATEGORIES)} 分類）。生成日: {esc(date)}。対象の SPDX バージョンは {esc(version)} です。</p>
<h2>分類一覧</h2>
<ul class="item-list">
{cat_items}</ul>
<p><a href="all-items.html"><strong>索引（全項目・アルファベット順）へ</strong></a> — SPDX 識別子から探す場合はこちら。</p>
<h2>このリファレンスの見方</h2>
<ul>
<li><strong>注意事項の要点</strong>: 原文と choosealicense.com の説明・分類に基づく日本語の要約です。</li>
<li><strong>再配布の条件／表示の要否／商用利用の可否／改変時の条件</strong>: choosealicense.com の分類（permissions / conditions / limitations）と原文の該当箇所に基づきます。分類タグは各項目の「許諾・条件・制限の一覧」に示します。</li>
<li><strong>互換性の注意</strong>: 出典のある記述だけを示します。特定の組み合わせの可否を断定するものではありません。</li>
<li><strong>原文</strong>: SPDX License List のライセンス本文（英語）をそのまま掲載しています。</li>
<li>分類は読みやすさのための編集上の便宜であり、法的な分類の正本ではありません。</li>
</ul>
<h2>取り込み範囲と除外範囲</h2>
<p>取り込んだのは、MIT、Apache-2.0、BSD-2-Clause、BSD-3-Clause、ISC、0BSD、Zlib、Unlicense、GPL-2.0-only、GPL-3.0-only、LGPL-2.1-only、LGPL-3.0-only、AGPL-3.0-only、MPL-2.0、EPL-2.0、CC0-1.0、CC-BY-4.0、CC-BY-SA-4.0 の {total} 件です。GPL-2.0-or-later などの -or-later の表明は別項目にはしていません。除外範囲の詳細はこの一式の README.md を参照してください。</p>
"""
    return page_head("ライセンスリファレンス | ライセンスリファレンス", "") + body + page_foot(version, release, date)


def build_category(cat, items, version, release, date):
    label = CAT_LABEL[cat]
    cat_items = [i for i in items if i["cat"] == cat]
    lis = "".join(
        f'<li data-search="{esc(i["id"] + " " + i["name"] + " " + label + " " + i["slug"])}">'
        f'<a href="../item/{esc(item_filename(i))}"><code>{esc(i["id"])}</code></a> '
        f'<span class="count">{esc(i["name"])}</span></li>'
        for i in cat_items
    )
    body = f"""<header class="top">
<div class="crumbs"><a href="../index.html">ライセンスリファレンス</a> ／ <a href="../all-items.html">索引</a> ／ {esc(label)}</div>
</header>
<h1>{esc(label)} <span class="count">({len(cat_items)} 項目)</span></h1>
<p class="meta">{esc(CAT_DESC[cat])}</p>
<h2>項目一覧</h2>
<div class="searchbox"><label>このカテゴリ内を絞り込み: <input id="filter" type="search" placeholder="SPDX 識別子・正式名称など"></label></div>
<ul class="item-list">{lis}</ul>
"""
    return page_head(f"{label} | ライセンスリファレンス", "../") + body + page_foot(version, release, date)


def build_all_items(items, version, release, date):
    total = len(items)
    buckets = {}
    for i in items:
        b = i["id"][0].upper()
        buckets.setdefault(b, []).append(i)
    letters = "".join(f'<a href="#bucket-{esc(b)}">{esc(b)}</a>' for b in sorted(buckets))
    sections = []
    for b in sorted(buckets):
        members = sorted(buckets[b], key=lambda x: x["id"].lower())
        lis = "".join(
            f'<li data-bucket="{esc(b)}" data-search="{esc(i["id"] + " " + i["name"] + " " + CAT_LABEL[i["cat"]] + " " + i["slug"])}">'
            f'<a href="item/{esc(item_filename(i))}"><code>{esc(i["id"])}</code></a> '
            f'<span class="count">{esc(CAT_LABEL[i["cat"]])}</span></li>'
            for i in members
        )
        sections.append(f'<h2 data-bucket="{esc(b)}" id="bucket-{esc(b)}">{esc(b)} <span class="count">({len(members)})</span></h2>\n<ul class="item-list">{lis}</ul>')
    body = f"""<header class="top">
<div class="crumbs"><a href="index.html">ライセンスリファレンス</a> ／ 索引</div>
</header>
<h1>索引（全項目）</h1>
<p>{total} 項目を、SPDX 識別子の先頭文字で並べています。</p>
<p class="letters">{letters}</p>
<div class="searchbox"><label>絞り込み: <input id="filter" type="search" placeholder="例: MIT、GPL、Apache など"></label></div>
<p class="none-note">絞り込みは、このページの識別子・正式名称・分類を対象にします。本文中の文言での検索はブラウザのページ内検索（Ctrl+F）で各項目ページを開いてください。</p>
{chr(10).join(sections)}
"""
    return page_head("索引（全項目） | ライセンスリファレンス", "") + body + page_foot(version, release, date)


def build_item(item, items, idx, version, release, date):
    cur = CURATED[item["id"]]
    ca = item["ca"]
    label = CAT_LABEL[item["cat"]]
    alias_line = ""
    if item["alias"]:
        alias_line = f'<br>\n<strong>旧識別子（別名）:</strong> <code>{esc(item["alias"])}</code>（SPDX の現行識別子は <code>{esc(item["id"])}</code> です）'
    osi_line = "あり" if item["osi"] else "なし（SPDX 概要一覧の表示）"
    desc_block = ""
    if ca["description"]:
        desc_block = f"<h3>choosealicense.com の説明（英語原文）</h3>\n<blockquote>{esc(ca['description'])}</blockquote>\n"
    prev_link = ""
    next_link = ""
    if idx > 0:
        p = items[idx - 1]
        prev_link = f'<span><a href="../item/{esc(item_filename(p))}">前: {esc(p["id"])} ≪</a></span>'
    if idx + 1 < len(items):
        n = items[idx + 1]
        next_link = f'<span><a href="../item/{esc(item_filename(n))}">次: {esc(n["id"])} ≫</a></span>'
    others = "".join(
        f'<li><a href="../item/{esc(item_filename(i))}"><code>{esc(i["id"])}</code></a> <span class="count">({esc(label)})</span></li>'
        for i in items if i["cat"] == item["cat"] and i["id"] != item["id"]
    )
    body = f"""<header class="top">
<div class="crumbs"><a href="../index.html">ライセンスリファレンス</a> ／ <a href="../all-items.html">索引</a> ／ <a href="../category/{esc(item['cat'])}.html">{esc(label)}</a> ／ {esc(item['id'])}</div>
</header>
<h1>{esc(item['id'])} <span class="tag">[{esc(label)}]</span></h1>
<div class="meta"><strong>SPDX 識別子:</strong> <code>{esc(item['id'])}</code>{alias_line}<br>
<strong>正式名称（SPDX）:</strong> {esc(item['name'])}<br>
<strong>分類:</strong> {esc(label)}<br>
<strong>OSI Approved（SPDX 概要一覧）:</strong> {esc(osi_line)}<br>
<strong>出典:</strong> <a href="https://spdx.org/licenses/{esc(item['id'])}.html">SPDX License List の {esc(item['id'])} のページ</a> ／ <a href="https://choosealicense.com/licenses/{esc(item['slug'])}/">choosealicense.com の {esc(item['id'])} のページ</a></div>
<div class="credit">{credit_html(version, release, date)}</div>
<h2>注意事項の要点</h2>
<p>{esc(cur['summary'])}</p>
{desc_block}<h2>再配布の条件</h2>
<p>{esc(cur['redistribution'])}</p>
{rule_list_html(ca['conditions'])}
<h2>表示の要否</h2>
<p>{esc(attribution_text(item))}</p>
<h2>商用利用の可否</h2>
<p>{esc(commercial_text(item))}</p>
<h2>改変時の条件</h2>
<p>{esc(cur['modification'])}</p>
{rule_list_html(ca['conditions'])}
<h2>互換性の注意</h2>
<p>{esc(cur['compatibility'])}</p>
<h2>許諾・条件・制限の一覧</h2>
<h3>許諾（permissions）</h3>
{rule_list_html(ca['permissions'])}
<h3>条件（conditions）</h3>
{rule_list_html(ca['conditions'])}
<h3>制限（limitations）</h3>
{rule_list_html(ca['limitations'], limitations=True)}
<h2>原文</h2>
<p class="none-note">SPDX License List のライセンス本文（英語）です。</p>
<pre data-license-text="{esc(item['id'])}"><code>{esc(item['text'])}</code></pre>
<h2>関連項目</h2>
<ul>
<li><a href="../category/{esc(item['cat'])}.html">分類ページ: {esc(label)}</a></li>
{others}</ul>
<div class="prevnext">{prev_link}{next_link}</div>
"""
    return page_head(f"{item['id']} | ライセンスリファレンス", "../") + body + page_foot(version, release, date)


def item_md(item):
    cur = CURATED[item["id"]]
    ca = item["ca"]
    alias_note = f"（旧識別子: `{item['alias']}`）" if item["alias"] else ""
    desc = ""
    if ca["description"]:
        desc = f"\n**choosealicense.com の説明（英語原文）:** {ca['description']}\n"
    text = item["text"]
    if "```" in text:
        text = text.replace("```", "` ` `")
    return f"""## {item['id']}

<!-- source: SPDX License List {item['id']} -->
<!-- item: {item['id']} -->

**分類:** {CAT_LABEL[item['cat']]}
**SPDX 識別子:** `{item['id']}`{alias_note}
**正式名称（SPDX）:** {item['name']}

### 注意事項の要点

{cur['summary']}
{desc}
### 再配布の条件

{cur['redistribution']}

{rule_list_md(ca['conditions'])}

### 表示の要否

{attribution_text(item)}

### 商用利用の可否

{commercial_text(item)}

### 改変時の条件

{cur['modification']}

{rule_list_md(ca['conditions'])}

### 互換性の注意

{cur['compatibility']}

### 許諾・条件・制限の一覧

**許諾（permissions）**

{rule_list_md(ca['permissions'])}

**条件（conditions）**

{rule_list_md(ca['conditions'])}

**制限（limitations）**

{rule_list_md(ca['limitations'], limitations=True)}

### 原文

SPDX License List のライセンス本文（英語）です。

```text
{text}
```

<!-- /item: {item['id']} -->
"""


def build_skill_index(items, version, release, date):
    total = len(items)
    counts = {c: sum(1 for i in items if i["cat"] == c) for c, _, _ in CATEGORIES}
    lines = [
        "# ライセンスリファレンス索引（スキル同梱版）",
        "",
        credit_plain(version, release, date),
        "",
        f"対象: SPDX License List version {version} から再構成した全 {total} 項目"
        f"（許容的なライセンス {counts['permissive']}、コピーレフト系ライセンス {counts['copyleft']}、コンテンツ向けライセンス（CC） {counts['contents']}）。生成日: {date}。",
        "",
        "探し方: SPDX 識別子（例 `MIT`、`GPL-3.0-only`、`Apache-2.0`）でこのファイル内を検索し、該当項目の「同梱ファイル」と見出しを確認してから、対応する分類ファイルの該当見出しを開いてください。ファイル名ではなく、見出しの SPDX 識別子で検索してください。",
        "",
    ]
    for cat, label, _ in CATEGORIES:
        lines.append(f"## {label} — {counts[cat]} 項目 — 同梱ファイル: `{cat}.md`")
        lines.append("")
        for i in items:
            if i["cat"] == cat:
                lines.append(f"- `{i['id']}` — {i['name']} — {cat}.md （見出し: `## {i['id']}`）")
        lines.append("")
    return "\n".join(lines)


def build_category_md(cat, items, version, release, date):
    label = CAT_LABEL[cat]
    members = [i for i in items if i["cat"] == cat]
    head = [
        f"# {label}",
        "",
        credit_plain(version, release, date),
        "",
        f"出典: SPDX License List の各ライセンス本文と choosealicense.com の要約（{len(members)} 項目）。項目は一覧の順序です。各項目の冒頭に SPDX 識別子を示します。生成日: {date}。",
        "",
    ]
    return "\n".join(head) + "\n".join(item_md(i) for i in members)


def build_skill_md(items, version, release, date):
    total = len(items)
    counts = {c: sum(1 for i in items if i["cat"] == c) for c, _, _ in CATEGORIES}
    breakdown = f"許容的なライセンス {counts['permissive']}、コピーレフト系ライセンス {counts['copyleft']}、コンテンツ向けライセンス（CC） {counts['contents']}"
    file_lines = "\n".join(
        f"- `reference/{c}.md` — {CAT_LABEL[c]}（{counts[c]} 項目）" for c, _, _ in CATEGORIES
    )
    return f"""---
name: license-reference
description: SPDX License List の有名ライセンス{total}件（MIT、Apache-2.0、GPL、LGPL、AGPL、BSD、MPL、EPL、CC0、CC-BY、CC-BY-SA、Zlib、ISC、0BSD、Unlicense）のリファレンス。原文と、再配布・表示・商用利用・改変・互換性に関する注意事項を確認するときに使う。
---

# ライセンスリファレンス

{credit_plain(version, release, date)}

このスキルは SPDX License List version {version} から再構成した全 {total} 項目（{breakdown}）を同梱しています。識別子と原文の意味は SPDX によります。同梱リファレンスに無いライセンスや、出典のない互換性の判断は補っていません。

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
- 同梱範囲は上記 {total} 件です。-or-later の表明（GPL-2.0-or-later など）は別項目として同梱していません。その場合は、その旨を明示し、正本 https://spdx.org/licenses/ を参照するよう案内する。
- クレジット: 出典は SPDX License List と choosealicense.com です。再配布の条件はこの一式の LICENSES.md を参照してください。

## 同梱ファイル

- `reference/INDEX.md` — 全項目の索引（SPDX 識別子・正式名称・同梱ファイル）
{file_lines}
"""


def build_skill_yaml(items, version, release, date):
    total = len(items)
    return f"""name: license-reference
description: SPDX License List の有名ライセンス{total}件（MIT、Apache-2.0、GPL 系、LGPL 系、AGPL、BSD 系、MPL、EPL、CC）のリファレンス。識別子と原文を SPDX どおりに確認し、再配布・表示・商用利用・改変・互換性の注意事項を出典とともに示す。
activation: ライセンスの識別子、原文、再配布や表示の条件、商用利用や改変の可否、互換性の注意を確認するとき
trigger: ライセンスの識別子、原文、再配布や表示の条件、商用利用や改変の可否、互換性の注意を確認するとき
"""


def build_reference_readme(items, version, release, date):
    total = len(items)
    counts = {c: sum(1 for i in items if i["cat"] == c) for c, _, _ in CATEGORIES}
    breakdown = "、".join(f"{CAT_LABEL[c]} {counts[c]}" for c, _, _ in CATEGORIES)
    ver = f"version {version}" + (f"（releaseDate {release}）" if release else "")
    return f"""# ライセンスリファレンス（人間用 HTML）

SPDX License List の有名ライセンスと choosealicense.com の要約を項目ごとに再構成した静的 HTML リファレンスです。

- 入口: `index.html`
- 全項目索引: `all-items.html`
- 項目ページ: `item/`、分類ページ: `category/`、スタイル: `assets/style.css`、`assets/search.js`

出典: SPDX License List https://spdx.org/licenses/ （{ver}）の識別子と原文。注意事項の要約は choosealicense.com https://choosealicense.com/ の説明と分類を材料に日本語で要約したものです。本リファレンスは法的助言ではありません。

取り込み範囲は {total} 項目です（{breakdown}。分類ごとの内訳は `index.html` を参照）。
識別子と原文の意味は SPDX によります。出典に無い事実は補っていません。
生成日: {date}。
"""


def prepare_out(out_dir, expected_top, force):
    if out_dir.exists() and out_dir.is_dir():
        present = {p.name for p in out_dir.iterdir()}
        unexpected = present - set(expected_top)
        if unexpected and not force:
            raise BuildError(
                f"出力先 {out_dir.name}/ に想定外のものがあります: {sorted(unexpected)}。"
                "誤ったフォルダを指定していないか確認してください。続ける場合は --force を付けてください"
            )
        for name in expected_top:
            p = out_dir / name
            if p.is_dir():
                shutil.rmtree(p)
            elif p.exists():
                p.unlink()
    out_dir.mkdir(parents=True, exist_ok=True)


def write_outputs(items, version, release, date, out_html, out_skill, force):
    prepare_out(out_html, ["index.html", "all-items.html", "README.md", "assets", "category", "item"], force)
    prepare_out(out_skill, ["SKILL.md", "skill.yaml", "reference"], force)
    (out_html / "assets").mkdir(parents=True, exist_ok=True)
    (out_html / "category").mkdir(parents=True, exist_ok=True)
    (out_html / "item").mkdir(parents=True, exist_ok=True)
    (out_html / "assets" / "style.css").write_text(STYLE_CSS, encoding="utf-8")
    (out_html / "assets" / "search.js").write_text(SEARCH_JS, encoding="utf-8")
    (out_html / "index.html").write_text(build_index(items, version, release, date), encoding="utf-8")
    (out_html / "all-items.html").write_text(build_all_items(items, version, release, date), encoding="utf-8")
    (out_html / "README.md").write_text(build_reference_readme(items, version, release, date), encoding="utf-8")
    for cat, _, _ in CATEGORIES:
        (out_html / "category" / f"{cat}.html").write_text(build_category(cat, items, version, release, date), encoding="utf-8")
    for idx, item in enumerate(items):
        (out_html / "item" / item_filename(item)).write_text(build_item(item, items, idx, version, release, date), encoding="utf-8")
    (out_skill / "reference").mkdir(parents=True, exist_ok=True)
    (out_skill / "SKILL.md").write_text(build_skill_md(items, version, release, date), encoding="utf-8")
    (out_skill / "skill.yaml").write_text(build_skill_yaml(items, version, release, date), encoding="utf-8")
    (out_skill / "reference" / "INDEX.md").write_text(build_skill_index(items, version, release, date), encoding="utf-8")
    for cat, _, _ in CATEGORIES:
        (out_skill / "reference" / f"{cat}.md").write_text(build_category_md(cat, items, version, release, date), encoding="utf-8")


LOCAL_PATH_RE = re.compile(r"(/home/[^\"'\s<>]+|/Users/[^\"'\s<>]+|/tmp/[^\"'\s<>]+|[A-Za-z]:\\\\)")


def validate(items, version, release, date, out_html, out_skill, problems):
    results = []

    def check(name, ok, detail=""):
        results.append({"name": name, "status": "PASS" if ok else "FAIL", "detail": detail})
        return ok

    total = len(items)
    counts = {c: sum(1 for i in items if i["cat"] == c) for c, _, _ in CATEGORIES}
    item_files = sorted(p.name for p in (out_html / "item").glob("*.html"))
    check("項目ファイル数が項目総数と一致", len(item_files) == total, f"{len(item_files)} files / {total} items")

    index_html = (out_html / "index.html").read_text(encoding="utf-8")
    m = re.search(r'data-total-count="(\d+)"', index_html)
    check("入口ページの総数が項目総数と一致", bool(m) and int(m.group(1)) == total, m.group(1) if m else "no total")
    for cat, _, _ in CATEGORIES:
        mm = re.search(rf'data-category-count="{cat}:(\d+)"', index_html)
        check(f"分類 {cat} の件数が一致", bool(mm) and int(mm.group(1)) == counts[cat], mm.group(1) if mm else "missing")

    all_html = (out_html / "all-items.html").read_text(encoding="utf-8")
    linked = re.findall(r'href="item/([^"]+)"', all_html)
    check("全項目索引が各項目をちょうど1回ずつ載せる", sorted(linked) == item_files and len(linked) == total, f"{len(linked)} links")

    skill_md = (out_skill / "SKILL.md").read_text(encoding="utf-8")
    check("SKILL.md の項目総数表示が一致", f"全 {total} 項目" in skill_md)
    idx_md = (out_skill / "reference" / "INDEX.md").read_text(encoding="utf-8")
    idx_heads = re.findall(r"^## .+ — (\d+) 項目", idx_md, re.M)
    check("スキル索引の分類別件数が一致", [int(x) for x in idx_heads] == [counts[c] for c, _, _ in CATEGORIES], str(idx_heads))
    skill_heads = []
    for cat, _, _ in CATEGORIES:
        p = out_skill / "reference" / f"{cat}.md"
        txt = p.read_text(encoding="utf-8")
        skill_heads += re.findall(r"^## ([A-Za-z0-9.+\-]+)$", txt, re.M)
    check("スキル同梱の見出しが全項目と一致", sorted(skill_heads) == sorted(i["id"] for i in items), f"{len(skill_heads)} headings")

    broken = []
    for html_path in sorted(out_html.rglob("*.html")):
        content = html_path.read_text(encoding="utf-8")
        for href in re.findall(r'href="([^"]+)"', content):
            if href.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = href.split("#")[0]
            if target and not (html_path.parent / target).resolve().is_file():
                broken.append(f"{html_path.name} -> {href}")
    check("HTML 内の内部リンクが実在ファイルへ解決できる", not broken, "; ".join(broken[:5]))

    local_hits = []
    for base in (out_html, out_skill):
        for p in sorted(base.rglob("*")):
            if p.is_file():
                found = LOCAL_PATH_RE.findall(p.read_text(encoding="utf-8"))
                if found:
                    local_hits.append(f"{p.name}: {found[:2]}")
    check("生成物にローカル絶対パス表記がない", not local_hits, "; ".join(local_hits[:5]))

    heading_fail = []
    text_fail = []
    for item in items:
        content = (out_html / "item" / item_filename(item)).read_text(encoding="utf-8")
        for h in ITEM_HEADINGS:
            if f"<h2>{h}</h2>" not in content:
                heading_fail.append(f"{item['id']}: {h}")
        mm = re.search(r'<pre data-license-text="[^"]+"><code>(.*?)</code></pre>', content, re.S)
        rendered = html.unescape(mm.group(1)) if mm else ""
        if rendered.strip() != item["text"].strip():
            text_fail.append(item["id"])
    check("全項目に必須の見出しがある", not heading_fail, "; ".join(heading_fail[:5]))
    check("項目の原文が SPDX 本文と一致する", not text_fail, ", ".join(text_fail[:5]))

    for p_ in problems:
        check(f"入力の問題: {p_}", False)
    return results


def main(argv=None):
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="SPDX License List と choosealicense.com からライセンスリファレンスとスキルを再生成します。")
    parser.add_argument("--source-dir", required=True, help="SPDX データのフォルダ（json/licenses.json と各ライセンス本文を含む）")
    parser.add_argument("--choosealicense-dir", required=True, help="choosealicense.com の複製のフォルダ（_licenses/<slug>.txt を含む）")
    parser.add_argument("--out-html", default=str(here.parent / "license-reference"), help="HTML リファレンスの出力先（既定: ../license-reference）")
    parser.add_argument("--out-skill", default=str(here.parent / "license-skill"), help="スキルの出力先（既定: ../license-skill）")
    parser.add_argument("--date", default=None, help="生成日 YYYY-MM-DD（省略時は実行日）")
    parser.add_argument("--stats-out", default=None, help="統計を JSON で書き出すパス")
    parser.add_argument("--force", action="store_true", help="出力先に想定外のファイルがある場合でも生成を続ける")
    args = parser.parse_args(argv)

    date = args.date or datetime.date.today().isoformat()
    spdx_dir = Path(args.source_dir)
    ca_dir = Path(args.choosealicense_dir)
    if not spdx_dir.is_dir():
        print(f"FAIL: --source-dir がフォルダではありません: {spdx_dir}", file=sys.stderr)
        return 2
    if not ca_dir.is_dir():
        print(f"FAIL: --choosealicense-dir がフォルダではありません: {ca_dir}", file=sys.stderr)
        return 2
    try:
        problems = []
        items, version, release = load_items(spdx_dir, ca_dir, problems)
        if not version:
            problems.append("SPDX 概要一覧に licenseListVersion がありません")
        out_html = Path(args.out_html)
        out_skill = Path(args.out_skill)
        write_outputs(items, version, release, date, out_html, out_skill, args.force)
    except BuildError as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 2

    results = validate(items, version, release, date, out_html, out_skill, problems)
    counts = {c: sum(1 for i in items if i["cat"] == c) for c, _, _ in CATEGORIES}
    failed = [r for r in results if r["status"] == "FAIL"]
    stats = {
        "date": date,
        "spdxVersion": version,
        "spdxReleaseDate": release,
        "total": len(items),
        "byCategory": counts,
        "licenses": [i["id"] for i in items],
        "problems": problems,
        "validation": results,
    }
    print(f"SPDX version {version}（releaseDate {release}）/ 生成日 {date}")
    print(f"項目数: {len(items)}（" + "、".join(f"{CAT_LABEL[c]} {counts[c]}" for c, _, _ in CATEGORIES) + "）")
    for r in results:
        suffix = f" — {r['detail']}" if r["detail"] else ""
        print(f"{r['status']}: {r['name']}{suffix}")
    print("PASS" if not failed else "FAIL")
    if args.stats_out:
        Path(args.stats_out).write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
