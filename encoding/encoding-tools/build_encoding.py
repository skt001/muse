#!/usr/bin/env python3
"""文字コード リファレンス一式（encoding-reference/ と encoding-skill/）を再生成する道具。

一次情報からの入力:
  - WHATWG Encoding Standard の索引ファイル indexes.json（jis0208 / jis0212 配列）
    と仕様本文 encoding-spec.html（節の存在確認に使う）
  - Unicode Consortium の対応表 CP932.TXT、SHIFTJIS.TXT、JIS0201.TXT、
    JIS0208.TXT、JIS0212.TXT（表間の違いの比較に使う）
  - RFC 20（ASCII の正本）と RFC 3629（UTF-8 の正本）の本文

出力（1回の実行で両方を生成）:
  - encoding-reference/（方式ごとに ascii/、shift_jis/、euc-jp/、utf-8/ の
    サブフォルダを持つ HTML リファレンス）
  - encoding-skill/（同じ内容のスキル同梱版）

対応表の項目は一次情報から機械的に生成します。手で書き換えません。
使い方の詳細は同じフォルダの README.md を参照してください。
Python 3 の標準ライブラリのみを使います。
"""

import argparse
import datetime
import html
import json
import re
import sys
import urllib.request
from collections import Counter
from pathlib import Path

FETCH_URLS = {
    "indexes.json": "https://encoding.spec.whatwg.org/indexes.json",
    "encoding-spec.html": "https://encoding.spec.whatwg.org/",
    "CP932.TXT": "https://www.unicode.org/Public/MAPPINGS/VENDORS/MICSFT/WINDOWS/CP932.TXT",
    "SHIFTJIS.TXT": "https://www.unicode.org/Public/MAPPINGS/OBSOLETE/EASTASIA/JIS/SHIFTJIS.TXT",
    "JIS0201.TXT": "https://www.unicode.org/Public/MAPPINGS/OBSOLETE/EASTASIA/JIS/JIS0201.TXT",
    "JIS0208.TXT": "https://www.unicode.org/Public/MAPPINGS/OBSOLETE/EASTASIA/JIS/JIS0208.TXT",
    "JIS0212.TXT": "https://www.unicode.org/Public/MAPPINGS/OBSOLETE/EASTASIA/JIS/JIS0212.TXT",
    "rfc20.txt": "https://www.rfc-editor.org/rfc/rfc20.txt",
    "rfc3629.txt": "https://www.rfc-editor.org/rfc/rfc3629.txt",
}
REQUIRED_FILES = [
    "indexes.json", "CP932.TXT", "SHIFTJIS.TXT", "JIS0201.TXT",
    "JIS0208.TXT", "JIS0212.TXT", "rfc20.txt", "rfc3629.txt",
]
SPEC_URL = "https://encoding.spec.whatwg.org/"
U_README_URL = "https://www.unicode.org/Public/MAPPINGS/ReadMe.txt"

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

# ---------------------------------------------------------------------------
# 方式と分類のメタ情報

CATS = {
    "mapping": {"name": "対応表"},
    "rules": {"name": "規則"},
    "differences": {"name": "表間の違い"},
    "ranges": {"name": "範囲表"},
}

# credit_html は各ページの出典ボックスとフッターにそのまま入れます（HTML）。
# credit_md はスキル同梱版の出典行です（Markdown）。
ENCS = [
    {
        "id": "ascii", "dir": "ascii", "name": "ASCII",
        "ref_title": "ASCII リファレンス",
        "cats": ["mapping", "rules", "differences"],
        "skill_prefix": "ascii",
        "credit_html": (
            '出典: <a href="https://www.rfc-editor.org/rfc/rfc20.txt">RFC 20</a>（ASCII format for '
            'Network Interchange、本文の表と第3節）。このリファレンスの対応表の正本は RFC 20 です。'
            '表間の違いの節では Unicode Consortium の対応表 JIS0201.TXT と比較しています。'
        ),
        "credit_md": (
            "出典: RFC 20 https://www.rfc-editor.org/rfc/rfc20.txt "
            "（ASCII format for Network Interchange）。対応表の正本は RFC 20 です。"
        ),
        "intro": (
            "ASCII（American Standard Code for Information Interchange）の符号と文字の対応を、"
            "RFC 20 の表どおりに項目ごとにまとめています。各項目は「書式／対応／説明／関連項目」の形でまとめています。"
        ),
    },
    {
        "id": "shift_jis", "dir": "shift_jis", "name": "Shift_JIS",
        "ref_title": "Shift_JIS リファレンス",
        "cats": ["mapping", "rules", "differences"],
        "skill_prefix": "shift-jis",
        "credit_html": (
            f'出典: <a href="{SPEC_URL}">WHATWG Encoding Standard</a> の Shift_JIS 復号器（12.3.1 節）と'
            '索引 jis0208（`indexes.json`）。このリファレンスの対応表の正本は WHATWG の索引と復号器です。'
            '表間の違いの節では Unicode Consortium の対応表 SHIFTJIS.TXT と CP932.TXT と比較しています。'
        ),
        "credit_md": (
            f"出典: WHATWG Encoding Standard {SPEC_URL} の Shift_JIS 復号器（12.3.1 節）と索引 jis0208。"
            "対応表の正本は WHATWG の索引と復号器です。"
        ),
        "intro": (
            "Shift_JIS のバイト列と Unicode コードポイントの対応を、WHATWG Encoding Standard の索引 jis0208 と"
            "復号器の手順どおりに項目ごとにまとめています。JIS X 0208 の範囲（2区を含む全体）を含みます。"
            "各項目は「書式／対応／説明／関連項目」の形でまとめています。"
        ),
    },
    {
        "id": "euc-jp", "dir": "euc-jp", "name": "EUC-JP",
        "ref_title": "EUC-JP リファレンス",
        "cats": ["mapping", "rules", "differences"],
        "skill_prefix": "euc-jp",
        "credit_html": (
            f'出典: <a href="{SPEC_URL}">WHATWG Encoding Standard</a> の EUC-JP 復号器（12.1.1 節）と'
            '索引 jis0208 および jis0212（`indexes.json`）。このリファレンスの対応表の正本は WHATWG の索引と復号器です。'
            '表間の違いの節では Unicode Consortium の対応表 JIS0201.TXT、JIS0208.TXT、JIS0212.TXT から再構成した EUC-JP の対応と比較しています。'
        ),
        "credit_md": (
            f"出典: WHATWG Encoding Standard {SPEC_URL} の EUC-JP 復号器（12.1.1 節）と索引 jis0208・jis0212。"
            "対応表の正本は WHATWG の索引と復号器です。"
        ),
        "intro": (
            "EUC-JP のバイト列と Unicode コードポイントの対応を、WHATWG Encoding Standard の索引 jis0208・jis0212 と"
            "復号器の手順どおりに項目ごとにまとめています。JIS X 0208 の範囲と JIS X 0212 の範囲（3バイト）の両方を含みます。"
            "各項目は「書式／対応／説明／関連項目」の形でまとめています。"
        ),
    },
    {
        "id": "utf-8", "dir": "utf-8", "name": "UTF-8",
        "ref_title": "UTF-8 リファレンス",
        "cats": ["ranges", "rules"],
        "skill_prefix": "utf-8",
        "credit_html": (
            '出典: <a href="https://www.rfc-editor.org/rfc/rfc3629.txt">RFC 3629</a>（UTF-8, a transformation '
            'format of ISO 10646、第3節の表と第4節の ABNF）。このリファレンスの正本は RFC 3629 です。'
            f'WHATWG Encoding Standard（<a href="{SPEC_URL}">{SPEC_URL}</a>）の UTF-8 復号器との関係は規則の項目に記します。'
        ),
        "credit_md": (
            "出典: RFC 3629 https://www.rfc-editor.org/rfc/rfc3629.txt （第3節の表と第4節の ABNF）。"
            "正本は RFC 3629 です。"
        ),
        "intro": (
            "UTF-8 の符号化の規則と範囲表を、RFC 3629 の第3節の表と第4節の ABNF どおりに項目ごとにまとめています。"
            "Unicode の全文字の対応表は対象外です（範囲と規則だけを収めています）。"
            "各項目は「書式／説明／関連項目」の形でまとめています。"
        ),
    },
]
ENC_BY_ID = {e["id"]: e for e in ENCS}

KIND_LABELS = {
    "ascii": "ASCII 範囲（1バイト）",
    "rfc20": "RFC 20 の表（1バイト）",
    "u0080": "0x80 の特例（1バイト）",
    "halfwidth": "半角カタカナ（JIS X 0201）",
    "jis0208": "JIS X 0208",
    "jis0212": "JIS X 0212",
    "eudc": "EUDC（私用領域）",
    "extension": "索引 jis0208 の拡張範囲",
}


def esc(text):
    return html.escape(str(text), quote=True)


def markup(text):
    """スキル兼用の簡易マークアップ（`code` と **bold**）を HTML に変換します。"""
    out = esc(text)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    return out


def paras_html(paras):
    return "\n".join(f"<p>{markup(p)}</p>" for p in paras)


def hexbytes(bs):
    return "0x" + bs.hex().upper()


def upoint(cp):
    return f"U+{cp:04X}"


def char_display(cp):
    """コードポイントから文字の表示文字列を返す。表示しない場合は理由の注記を返す。"""
    if cp < 0x20 or 0x7F <= cp <= 0x9F:
        return None, "（制御文字のため文字は表示しません）"
    if 0xE000 <= cp <= 0xF8FF:
        return None, "（私用領域のため文字は表示しません）"
    return chr(cp), ""


# ---------------------------------------------------------------------------
# 一次情報のパーサと対応表の再構成

class BuildError(Exception):
    pass


def read_text(path):
    return path.read_text(encoding="utf-8", errors="replace")


def parse_unicode_2col(path):
    """Format A の2列表（コード、Unicode）を {int: cp} と {int: コメント名} で返す。

    2列目が空の行（未定義）は対応から除きます。行数は検証用に返します。
    """
    mapping, names, skipped = {}, {}, 0
    for line in read_text(path).splitlines():
        if not line.startswith("0x"):
            continue
        body, _, comment = line.partition("#")
        parts = body.split()
        if len(parts) != 2:
            skipped += 1
            continue
        try:
            key = int(parts[0], 16)
            val = int(parts[1], 16)
        except ValueError:
            skipped += 1
            continue
        mapping[key] = val
        names[key] = comment.strip() or None
    return mapping, names, skipped


def parse_jis0208(path):
    """JIS0208.TXT の3列表（Shift_JISコード、JISコード、Unicode）を返す。

    戻り値は {JISコード(0x2121形式): cp} とコメント名です。
    """
    mapping, names = {}, {}
    for line in read_text(path).splitlines():
        if not line.startswith("0x"):
            continue
        body, _, comment = line.partition("#")
        parts = body.split()
        if len(parts) != 3:
            continue
        try:
            jisk = int(parts[1], 16)
            val = int(parts[2], 16)
        except ValueError:
            continue
        mapping[jisk] = val
        names[jisk] = comment.strip() or None
    return mapping, names


def parse_rfc20(path):
    """RFC 20 本文の表（第2節）を解析して {バイト値: セルの文字列} を返す。

    表は16行（row 0-15）×8列（column 0-7）です。コード = 列×16+行。
    0x7C のセルは本文のテキストでは空に見えるため、文字 `|` として補います。
    """
    cells = {}
    for line in read_text(path).splitlines():
        if not line.startswith("|"):
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 15:
            continue
        if parts[1] not in ("0", "1") or not parts[5].isdigit():
            continue
        row = int(parts[5])
        if not (0 <= row <= 15):
            continue
        for col, cell in enumerate(parts[6:14]):
            cp = col * 16 + row
            if cp == 0x7C and cell == "":
                cell = "|"
            cells[cp] = cell
    if set(cells) != set(range(128)):
        raise BuildError(f"RFC 20 の表から128件を読み取れませんでした（{len(cells)}件）")
    empty = [k for k, v in cells.items() if v == ""]
    if empty:
        raise BuildError(f"RFC 20 の表に空のセルがあります: {[hex(x) for x in empty]}")
    return cells


RANGE_RE = re.compile(
    r"^\s+([0-9A-F]{4})\s*([0-9A-F]{4})-([0-9A-F]{4})\s*([0-9A-F]{4})\s*\|\s*(\S.*?)\s*$"
)


def parse_rfc3629_ranges(path):
    """RFC 3629 第3節の範囲表を4行読みます。戻り値は (lo, hi, バイト列パターン) の一覧。"""
    rows = []
    for line in read_text(path).splitlines():
        m = RANGE_RE.match(line)
        if m:
            lo = int(m.group(1) + m.group(2), 16)
            hi = int(m.group(3) + m.group(4), 16)
            rows.append((lo, hi, " ".join(m.group(5).split())))
    if len(rows) != 4:
        raise BuildError(f"RFC 3629 第3節の表が4行読み取れませんでした（{len(rows)}行）")
    return rows


def parse_rfc3629_abnf(path):
    """RFC 3629 第4節の ABNF を {生成名: 右辺} で返します（折り返し行を結合します）。"""
    lines = read_text(path).splitlines()
    start = end = None
    for i, line in enumerate(lines):
        if "UTF8-octets" in line and "=" in line and start is None:
            start = i
        if start is not None and "UTF8-tail" in line and "%x80-BF" in line:
            end = i
            break
    if start is None or end is None:
        raise BuildError("RFC 3629 第4節の ABNF を見つけられませんでした")
    text = " ".join(" ".join(lines[start:end + 1]).split())
    hits = list(re.finditer(r"(UTF8-(?:octets|char|tail|[1-4]))\s*=", text))
    if len(hits) != 7:
        raise BuildError(f"RFC 3629 第4節の ABNF が7生成読み取れませんでした（{len(hits)}）")
    out = {}
    for j, hit in enumerate(hits):
        seg_end = hits[j + 1].start() if j + 1 < len(hits) else len(text)
        out[hit.group(1)] = text[hit.end():seg_end].strip()
    return out


def build_sjis_map(j0208):
    """WHATWG Shift_JIS 復号器（12.3.1）の手順で bytes -> (cp, kind, pointer) を作ります。"""
    out = {}
    for b in range(0x00, 0x80):
        out[bytes([b])] = (b, "ascii", None)
    out[bytes([0x80])] = (0x80, "u0080", None)
    for b in range(0xA1, 0xE0):
        out[bytes([b])] = (0xFF61 - 0xA1 + b, "halfwidth", None)
    for lead in list(range(0x81, 0xA0)) + list(range(0xE0, 0xFD)):
        lead_off = 0x81 if lead < 0xA0 else 0xC1
        for trail in list(range(0x40, 0x7F)) + list(range(0x80, 0xFD)):
            offset = 0x40 if trail < 0x7F else 0x41
            pointer = (lead - lead_off) * 188 + trail - offset
            if 8836 <= pointer <= 10715:
                out[bytes([lead, trail])] = (0xE000 - 8836 + pointer, "eudc", pointer)
                continue
            cp = j0208[pointer]
            if cp is None:
                continue
            kind = "jis0208" if pointer < 8836 else "extension"
            out[bytes([lead, trail])] = (cp, kind, pointer)
    return out


def build_euc_map(j0208, j0212):
    """WHATWG EUC-JP 復号器（12.1.1）の手順で bytes -> (cp, kind, pointer) を作ります。"""
    out = {}
    for b in range(0x00, 0x80):
        out[bytes([b])] = (b, "ascii", None)
    for b in range(0xA1, 0xE0):
        out[bytes([0x8E, b])] = (0xFF61 - 0xA1 + b, "halfwidth", None)
    for b1 in range(0xA1, 0xFF):
        for b2 in range(0xA1, 0xFF):
            p = (b1 - 0xA1) * 94 + (b2 - 0xA1)
            cp = j0208[p]
            if cp is not None:
                out[bytes([b1, b2])] = (cp, "jis0208", p)
            cp2 = j0212[p]
            if cp2 is not None:
                out[bytes([0x8F, b1, b2])] = (cp2, "jis0212", p)
    return out


# ---------------------------------------------------------------------------
# 項目の組み立て

def make_item(slug, cat, title, source_file, source_note, fmt, desc,
              mapping_rows=None, diff_rows=None, diff_slug=None,
              related=None, search_extra=""):
    return {
        "slug": slug, "cat": cat, "title": title,
        "source_file": source_file, "source_note": source_note,
        "format": fmt, "desc": desc, "mapping_rows": mapping_rows,
        "diff_rows": diff_rows, "diff_slug": diff_slug,
        "related": list(related or []), "search_extra": search_extra,
    }


def cp_cell(cp):
    ch, note = char_display(cp)
    if ch is None:
        return f"{upoint(cp)}{note}"
    return f"{upoint(cp)}（{ch}）"


def sorted_seqs(mapping):
    return sorted(mapping.keys(), key=lambda b: (len(b), b))


def build_ascii(src):
    cells = parse_rfc20(src / "rfc20.txt")
    j201, j201_names, _ = parse_unicode_2col(src / "JIS0201.TXT")
    conflicts = {b: j201[b] for b in range(128)
                 if b in j201 and j201[b] != b}
    items = []
    for b in range(128):
        cell = cells[b]
        slug = f"map-{b:02x}"
        ch, note = char_display(b)
        rows = [
            ["バイト列", hexbytes(bytes([b]))],
            ["Unicode", upoint(b)],
            ["文字", ch if ch is not None else note],
            ["RFC 20 の表のセル", cell],
            ["区分", KIND_LABELS["rfc20"]],
        ]
        if len(cell) == 1:
            desc = [f"RFC 20 第2節の表では、バイト列 `0x{b:02X}` のセルは文字「{cell}」を示します。"
                    f"このリファレンスでは Unicode の U+{b:04X} への対応として収めています。"]
        else:
            desc = [f"RFC 20 第2節の表では、バイト列 `0x{b:02X}` のセルは略号 `{cell}` を示します。"
                    f"このリファレンスでは Unicode の U+{b:04X} への対応として収めています。"]
        related = ["rule-7bit"]
        diff_slug = None
        if b in conflicts:
            diff_slug = f"diff-{b:02x}"
            related.append(diff_slug)
            diff_rows = [["Unicode コードポイント",
                          cp_cell(b), cp_cell(conflicts[b])]]
        else:
            diff_rows = None
        items.append(make_item(
            slug, "mapping", f"0x{b:02X} → U+{b:04X}", "rfc20.txt",
            "RFC 20 第2節の表", f"0x{b:02X} → U+{b:04X}", desc,
            mapping_rows=rows, diff_rows=diff_rows, diff_slug=diff_slug,
            related=related, search_extra=f"{cell} 0x{b:02X} U+{b:04X}"))
    items.append(make_item(
        "rule-7bit", "rules", "7ビット符号と8ビットバイトへの埋め込み",
        "rfc20.txt", "RFC 20 冒頭と第3節",
        "高位ビット b7 = 0（7ビットの符号を8ビットバイトに埋め込む）",
        ["RFC 20 の冒頭は、標準の7ビット ASCII を8ビットバイトに埋め込み、高位ビットを常に0にすることを提案しています。",
         "第3節では、7ビットの文字表現（b7 が高位ビット、b1 が低位ビット）と、列（column）と行（row）による位置の表し方（例: 文字 K は4/11）を示しています。列はビット b7、b6、b5 を合わせた数、行はビット b4、b3、b2、b1 を合わせた数です。",
         "本リファレンスの対応表は、この7ビットの符号（0x00–0x7F）と Unicode コードポイントの対応です。"],
        related=["map-00", "map-41"]))
    items.append(make_item(
        "rule-whatwg-labels", "rules", "WHATWG における ASCII ラベルの扱い",
        "encoding-spec.html", "WHATWG Encoding Standard 第4.2節（名前とラベル）",
        "ascii、us-ascii 等のラベル → windows-1252",
        ["WHATWG Encoding Standard 第4.2節の名前とラベルの表では、`ascii`、`us-ascii`、`iso-8859-1`、`latin1` などのラベルは encoding 名 windows-1252 に対応します。",
         "したがって WHATWG の名前解決で ASCII 系ラベルを使うと、0x00–0x7F の範囲だけでなく 0x80–0xFF を含む windows-1252 全体の復号器が選ばれます。本リファレンスの ASCII リファレンスの正本は RFC 20 であり、取り込み範囲は 0x00–0x7F のみに限ります。"],
        related=["map-5c"]))
    for b in sorted(conflicts):
        ucp = conflicts[b]
        cname = j201_names.get(b) or ""
        suffix = f"（{cname}）" if cname else ""
        items.append(make_item(
            f"diff-{b:02x}", "differences", f"0x{b:02X} の対応の違い{suffix}",
            "JIS0201.TXT", "RFC 20 と JIS0201.TXT の比較",
            f"0x{b:02X}",
            [f"バイト列 `0x{b:02X}` について、正本の RFC 20 は {cp_cell(b)} を示しますが、"
             f"比較表 JIS0201.TXT は {cp_cell(ucp)} を示します{'（'+cname+'）' if cname else ''}。"
             f"本リファレンスの対応表では正本の {upoint(b)} を採ります。"],
            diff_rows=[["Unicode コードポイント", cp_cell(b), cp_cell(ucp)]],
            related=[f"map-{b:02x}"]))
    stats = {"mapping": 128, "rules": 2, "differences": len(conflicts)}
    return items, stats


def sjis_rule_items():
    src_file = "encoding-spec.html"
    src_note = "WHATWG Encoding Standard 12.3.1 節（Shift_JIS 復号器）"
    return [
        make_item(
            "rule-ascii-byte", "rules", "1バイト: ASCII バイト範囲（0x00–0x7F）",
            src_file, src_note, "0x00–0x7F → U+0000–U+007F",
            ["WHATWG Shift_JIS 復号器（12.3.1 節）は、先行バイトを持たない状態で ASCII バイト（0x00–0x7F）を受け取ると、バイト値と等しいコードポイントを返します。",
             "この範囲には `0x5C`（U+005C）と `0x7E`（U+007E）も含まれます。復号器の段階では円記号やオーバーラインへの対応は行われません。JIS X 0201 の表との違いは「表間の違い」の項目に記します。"],
            related=["map-5c", "map-7e"]),
        make_item(
            "rule-byte-80", "rules", "1バイト: 0x80 → U+0080",
            src_file, src_note, "0x80 → U+0080",
            ["WHATWG Shift_JIS 復号器（12.3.1 節）は、ASCII バイトのほかに `0x80` を単独で受け取り、U+0080 を返します。",
             "比較表 CP932.TXT では `0x80` は未定義とされています。SHIFTJIS.TXT にも対応はありません。"],
            related=["map-80"]),
        make_item(
            "rule-halfwidth-katakana", "rules", "1バイト: 半角カタカナ（0xA1–0xDF）",
            src_file, src_note, "0xA1–0xDF → U+FF61–U+FF9F",
            ["WHATWG Shift_JIS 復号器（12.3.1 節）は、先行バイトを持たない状態で `0xA1`–`0xDF` を受け取ると、U+FF61−0xA1+バイト値 を返します。対応するコードポイントの範囲は U+FF61–U+FF9F です。",
             "これは JIS X 0201 の半角カタカナの範囲です。"],
            related=["map-a1", "map-df"]),
        make_item(
            "rule-lead-byte", "rules", "2バイト文字の先行バイトの範囲",
            src_file, src_note, "0x81–0x9F、0xE0–0xFC",
            ["WHATWG Shift_JIS 復号器（12.3.1 節）は、先行バイトを持たない状態で `0x81`–`0x9F` または `0xE0`–`0xFC` を受け取ると、そのバイトを先行バイトとして保持します。",
             "先行バイトの次に来るバイトは後続バイトとして扱われ、2バイトで1文字を決めます。"],
            related=["rule-trail-and-pointer", "map-8140"]),
        make_item(
            "rule-trail-and-pointer", "rules", "後続バイトの範囲とポインタの計算",
            src_file, src_note,
            "ポインタ = (先行 − 先行オフセット) × 188 + 後続 − オフセット",
            ["WHATWG Shift_JIS 復号器（12.3.1 節）では、後続バイトは `0x40`–`0x7E` または `0x80`–`0xFC` の範囲にあるときに2バイト文字として扱われます。",
             "ポインタは次のように求めます。先行オフセットは、先行バイトが `0x9F` 以下なら `0x81`、そうでなければ `0xC1` です。オフセットは、後続バイトが `0x7F` 未満なら `0x40`、そうでなければ `0x41` です。",
             "後続バイトとして読み取られたバイトは、単独の文字としては扱われません。後続バイトの値には ASCII の記号と同じ値が含まれます。"],
            related=["rule-lead-byte", "map-8140"]),
        make_item(
            "rule-eudc", "rules", "EUDC 範囲（ポインタ 8836–10715）",
            src_file, src_note, "U+E000 − 8836 + ポインタ",
            ["WHATWG Shift_JIS 復号器（12.3.1 節）は、ポインタが 8836–10715 の範囲にある場合、索引を引く前に U+E000−8836+ポインタ を返すと定めています。仕様はこの範囲を Windows の互換機能として EUDC と呼んでいます。",
             "対応するコードポイントの範囲は U+E000–U+E757 です。比較表 SHIFTJIS.TXT と CP932.TXT のいずれにも、この範囲の対応はありません。"],
            related=["map-f040"]),
        make_item(
            "rule-index-lookup", "rules", "索引 jis0208 の参照",
            src_file, src_note, "ポインタ → 索引 jis0208 のコードポイント",
            ["ポインタが EUDC 範囲（8836–10715）にない場合、WHATWG Shift_JIS 復号器（12.3.1 節）は、索引 jis0208 のそのポインタの項目を引き、項目が空でなければそのコードポイントを返します。",
             "索引 jis0208 は `indexes.json` の配列で、ポインタ 0 が先頭です。ポインタが 8836 未満の範囲は、ポインタ = (区−1) × 94 + (点−1) の順序で JIS X 0208 の区と点に対応します。ポインタが 10715 を超える範囲にも索引の項目があり、2バイト文字として返されます。"],
            related=["map-8140"]),
        make_item(
            "rule-error-handling", "rules", "誤りとなるバイト列の扱い",
            src_file, src_note,
            "0xFD–0xFF の単独バイト、後続バイトの範囲外、終端途切れ",
            ["WHATWG Shift_JIS 復号器（12.3.1 節）が誤り（error）を返すのは、主に次の場合です。先行バイトを持たない状態で `0xFD`–`0xFF` を受け取った場合。先行バイトの後に後続バイトの範囲（0x40–0x7E、0x80–0xFC）にないバイトが来た場合。先行バイトを保持したまま入力が終わった場合です。",
             "後続バイトの範囲外のバイトが ASCII バイトである場合は、そのバイトをキューに戻して再処理します。このとき2バイト文字は成立せず、誤りが1回返されます。",
             "誤りを返したときに上位の復号手順が置換文字 U+FFFD を出力するかどうかは、WHATWG Encoding Standard の第7章の復号手順（replacement モード）が定めます。本リファレンスの対応表には、誤りとなるバイト列の対応は収めていません。"],
            related=["rule-lead-byte"]),
        make_item(
            "rule-encoder-asymmetry", "rules", "符号化器における非対称な対応",
            "encoding-spec.html", "WHATWG Encoding Standard 12.3.2 節（Shift_JIS 符号器）",
            "U+00A5 → 0x5C、U+203E → 0x7E、U+2212 → U+FF0D への変換",
            ["WHATWG Shift_JIS 符号器（12.3.2 節）は、復号器とは異なる対応を定めています。U+00A5（¥）を符号化すると `0x5C` になり、U+203E（‾）を符号化すると `0x7E` になります。",
             "また U+2212（−）は符号化の前に U+FF0D（－）に置き換えられます。",
             "このため、符号化してから復号すると元のコードポイントに戻らない場合があります。たとえば U+00A5 を符号化した `0x5C` を復号すると U+005C になります。本リファレンスの対応表は復号器の対応（バイト列 → コードポイント）で構成しています。"],
            related=["map-5c", "map-7e"]),
        make_item(
            "rule-labels", "rules", "WHATWG における Shift_JIS のラベル",
            "encoding-spec.html", "WHATWG Encoding Standard 第4.2節（名前とラベル）",
            "csshiftjis、ms932、ms_kanji、shift-jis、shift_jis、sjis、windows-31j、x-sjis",
            ["WHATWG Encoding Standard 第4.2節の名前とラベルの表では、`csshiftjis`、`ms932`、`ms_kanji`、`shift-jis`、`shift_jis`、`sjis`、`windows-31j`、`x-sjis` のラベルが Shift_JIS に対応します。",
             "ラベルは前後の ASCII 空白を取り除き、ASCII の大文字小文字を区別せずに照合されます（同節）。"],
            related=["map-8140"]),
    ]


SJIS_RULE_FOR_KIND = {
    "ascii": "rule-ascii-byte", "u0080": "rule-byte-80",
    "halfwidth": "rule-halfwidth-katakana",
    "jis0208": "rule-trail-and-pointer", "eudc": "rule-eudc",
    "extension": "rule-index-lookup",
}


def coverage_groups_sjis(only_ints, wmap):
    """WHATWGにのみある Shift_JIS バイト列を項目単位にまとめた一覧を返す。

    1バイトは連続範囲、2バイトは（区分、先行バイト）でまとめます。
    戻り値: (slug, title, fmt, desc_paras, related_rule_slug, seq_ints)
    """
    groups = []
    singles = sorted(k for k in only_ints if k <= 0xFF)
    runs = []
    for k in singles:
        if runs and k == runs[-1][1] + 1:
            runs[-1][1] = k
        else:
            runs.append([k, k])
    for lo, hi in runs:
        seqs = list(range(lo, hi + 1))
        if lo == hi:
            title = f"1バイト列 0x{lo:02X} の対応（WHATWG のみ）"
            fmt = f"0x{lo:02X}"
        else:
            title = f"1バイト列 0x{lo:02X}–0x{hi:02X} の対応（WHATWG のみ）"
            fmt = f"0x{lo:02X}–0x{hi:02X}"
        desc = [f"バイト列 {fmt} の {len(seqs)} 件は、正本の WHATWG には対応がありますが、"
                "比較表 SHIFTJIS.TXT には対応がありません。主なものは制御文字の範囲と `0x80`（U+0080）です。"
                "本リファレンスの対応表では WHATWG の対応を収めています。"]
        groups.append((f"diff-only-single-{lo:02x}-{hi:02x}", title, fmt, desc,
                       "rule-ascii-byte", seqs))
    by_key = {}
    for k in sorted(only_ints):
        if k <= 0xFF:
            continue
        bs = k.to_bytes(2, "big")
        kind = wmap[bs][1]
        by_key.setdefault((kind, bs[0]), []).append(k)
    for (kind, lead), seqs in sorted(by_key.items()):
        trails = [s & 0xFF for s in seqs]
        tlo, thi = min(trails), max(trails)
        label = KIND_LABELS[kind]
        title = f"{label}の先行バイト 0x{lead:02X}（WHATWG のみ）"
        fmt = f"0x{lead:02X}（先行）: 後続 0x{tlo:02X}–0x{thi:02X} の {len(seqs)} 件"
        desc = [f"先行バイト `0x{lead:02X}`、{label}に属するバイト列は {len(seqs)} 件あり、"
                f"正本の WHATWG のみに寄せています。後続バイトは 0x{tlo:02X}–0x{thi:02X} の範囲に分かれます"
                "（対応のないポインタは除きます）。比較表 SHIFTJIS.TXT にはこれらのバイト列の対応がありません。"]
        groups.append((f"diff-only-{kind}-{lead:02x}", title, fmt, desc,
                       SJIS_RULE_FOR_KIND[kind], seqs))
    return groups


def build_shift_jis(src, j0208):
    wmap = build_sjis_map(j0208)
    w_int = {int.from_bytes(bs, "big"): v[0] for bs, v in wmap.items()}
    shiftjis, sj_names, _ = parse_unicode_2col(src / "SHIFTJIS.TXT")
    cp932, _cp_names, cp_skipped = parse_unicode_2col(src / "CP932.TXT")
    conflicts = {k: shiftjis[k] for k in w_int
                 if k in shiftjis and shiftjis[k] != w_int[k]}
    only_w = sorted(set(w_int) - set(shiftjis))
    items = []
    for bs in sorted_seqs(wmap):
        cp, kind, pointer = wmap[bs]
        kint = int.from_bytes(bs, "big")
        slug = f"map-{bs.hex()}"
        ch, note = char_display(cp)
        rows = [
            ["バイト列", hexbytes(bs)],
            ["Unicode", upoint(cp)],
            ["文字", ch if ch is not None else note],
            ["区分", KIND_LABELS[kind]],
        ]
        hb = hexbytes(bs)
        if kind == "ascii":
            desc = [f"Shift_JIS のバイト列 `{hb}` は ASCII バイトの範囲（0x00–0x7F）にあるため、"
                    f"WHATWG Shift_JIS 復号器（12.3.1 節）により {upoint(cp)} に対応します。"]
            rows.append(["位置", "ASCII バイト範囲（1バイト）"])
        elif kind == "u0080":
            desc = [f"Shift_JIS のバイト列 `{hb}` は復号器の特例により {upoint(cp)} に対応します"
                    "（12.3.1 節は ASCII バイトのほかに 0x80 を単独で扱います）。"]
            rows.append(["位置", "0x80 の特例（1バイト）"])
        elif kind == "halfwidth":
            desc = [f"Shift_JIS のバイト列 `{hb}` は JIS X 0201 の半角カタカナの範囲（0xA1–0xDF）にあります。"
                    f"WHATWG Shift_JIS 復号器（12.3.1 節）は U+FF61−0xA1+バイト値 を返します（{upoint(cp)}）。"]
            rows.append(["位置", "JIS X 0201 の範囲（1バイト）"])
        elif kind == "jis0208":
            ku, ten = pointer // 94 + 1, pointer % 94 + 1
            rows.append(["位置", f"ポインタ {pointer}（JIS X 0208 {ku}区{ten}点）"])
            desc = [f"Shift_JIS のバイト列 `{hb}` の先行バイトと後続バイトから、WHATWG Shift_JIS 復号器（12.3.1 節）の手順でポインタ {pointer} を求めます。",
                    f"ポインタは EUDC 範囲（8836–10715）にないため、索引 jis0208 を引くと {upoint(cp)} が得られます。これは JIS X 0208 の {ku}区{ten}点です。"]
        elif kind == "eudc":
            rows.append(["位置", f"ポインタ {pointer}（EUDC 範囲 8836–10715）"])
            desc = [f"Shift_JIS のバイト列 `{hb}` から求めるポインタは {pointer} で、EUDC 範囲（8836–10715）にあります。",
                    f"WHATWG Shift_JIS 復号器（12.3.1 節）はこの範囲では索引を引かず、U+E000−8836+ポインタ により {upoint(cp)} を返します。"]
        else:
            rows.append(["位置", f"ポインタ {pointer}（索引の拡張範囲）"])
            desc = [f"Shift_JIS のバイト列 `{hb}` から求めるポインタは {pointer} です。",
                    f"ポインタは EUDC 範囲（8836–10715）にないため、索引 jis0208 を引くと {upoint(cp)} が得られます。このポインタ範囲は索引の拡張範囲です。"]
        related = [SJIS_RULE_FOR_KIND[kind]]
        diff_slug = None
        diff_rows = None
        if kint in conflicts:
            diff_slug = f"diff-{kint:x}"
            related.append(diff_slug)
            diff_rows = [["Unicode コードポイント", cp_cell(cp),
                          cp_cell(conflicts[kint])]]
        items.append(make_item(
            slug, "mapping", f"{hb} → {upoint(cp)}",
            "indexes.json", "WHATWG Encoding Standard 12.3.1 節と索引 jis0208",
            f"{hb} → {upoint(cp)}", desc, mapping_rows=rows,
            diff_rows=diff_rows, diff_slug=diff_slug, related=related,
            search_extra=f"{hb} {upoint(cp)} {kind}"))
    items.extend(sjis_rule_items())
    for kint in sorted(conflicts):
        bs = kint.to_bytes((kint.bit_length() + 7) // 8, "big")
        cp, ucp = w_int[kint], conflicts[kint]
        cname = sj_names.get(kint) or ""
        suffix = f"（{cname}）" if cname else ""
        items.append(make_item(
            f"diff-{kint:x}", "differences",
            f"{hexbytes(bs)} の対応の違い{suffix}",
            "SHIFTJIS.TXT", "WHATWG と SHIFTJIS.TXT の比較", hexbytes(bs),
            [f"バイト列 `{hexbytes(bs)}` について、正本の WHATWG は {cp_cell(cp)} を示しますが、"
             f"比較表 SHIFTJIS.TXT は {cp_cell(ucp)} を示します{'（'+cname+'）' if cname else ''}。"
             f"本リファレンスの対応表では正本の {upoint(cp)} を採ります。"],
            diff_rows=[["Unicode コードポイント", cp_cell(cp), cp_cell(ucp)]],
            related=[f"map-{bs.hex()}"]))
    for slug, title, fmt, desc, rule_slug, _seqs in coverage_groups_sjis(only_w, wmap):
        items.append(make_item(
            slug, "differences", title, "SHIFTJIS.TXT",
            "WHATWG と SHIFTJIS.TXT の比較", fmt, desc,
            related=[rule_slug]))
    cp_conf = sum(1 for k in w_int if k in cp932 and cp932[k] != w_int[k])
    cp_only_w = [k for k in w_int if k not in cp932]
    by_kind = Counter(wmap[k.to_bytes((k.bit_length() + 7) // 8, "big")][1]
                      for k in cp_only_w)
    breakdown = "、".join(f"{KIND_LABELS[k]} {n} 件" for k, n in sorted(by_kind.items()))
    items.append(make_item(
        "diff-cp932", "differences", "CP932.TXT との比較",
        "CP932.TXT", "WHATWG と CP932.TXT の比較", "CP932.TXT",
        [f"正本の WHATWG と比較表 CP932.TXT をバイト列単位で比較すると、コードポイントが食い違うバイト列は {cp_conf} 件、"
         f"WHATWG にのみ対応があるバイト列は {len(cp_only_w)} 件（{breakdown}）、CP932.TXT にのみ対応があるバイト列は {len(set(cp932) - set(w_int))} 件でした。",
         f"CP932.TXT の中で2列目が空の未定義行は {cp_skipped} 行あり、対応の比較からは除いています。"
         "未定義のバイト列への対応は、CP932.TXT には示されていません。"]))
    stats = {
        "mapping": sum(1 for i in items if i["cat"] == "mapping"),
        "rules": sum(1 for i in items if i["cat"] == "rules"),
        "differences": sum(1 for i in items if i["cat"] == "differences"),
        "sjis_conflicts_vs_shiftjis": len(conflicts),
        "sjis_conflicts_vs_cp932": cp_conf,
    }
    return items, stats


EUC_RULE_FOR_KIND = {
    "ascii": "rule-ascii-byte", "halfwidth": "rule-halfwidth-8e",
    "jis0208": "rule-jis0208-two-byte", "jis0212": "rule-jis0212-three-byte",
}


def build_euc_reconstructed(src):
    """JIS0201/JIS0208/JIS0212.TXT から EUC-JP のバイト列への対応を再構成します。

    JIS0208.TXT と JIS0212.TXT のキーは JIS コード（区+0x20、点+0x20）形式です。
    EUC-JP のバイトは各バイトに 0x80 を加えた形で、JIS0212 は先頭に 0x8F が付きます。
    JIS0201.TXT の半角カタカナ（0xA1–0xDF）は EUC-JP では 0x8E + そのバイトです。
    戻り値: ({int-key: cp}, {int-key: コメント名})
    """
    j201, j201_names, _ = parse_unicode_2col(src / "JIS0201.TXT")
    j208, j208_names = parse_jis0208(src / "JIS0208.TXT")
    j212, j212_names, _ = parse_unicode_2col(src / "JIS0212.TXT")
    out, names = {}, {}
    for k, v in j201.items():
        if k < 0x80:
            out[k] = v
            names[k] = j201_names.get(k)
        elif 0xA1 <= k <= 0xDF:
            ek = (0x8E << 8) | k
            out[ek] = v
            names[ek] = j201_names.get(k)
    for k, v in j208.items():
        ek = (((k >> 8) + 0x80) << 8) | ((k & 0xFF) + 0x80)
        out[ek] = v
        names[ek] = j208_names.get(k)
    for k, v in j212.items():
        ek = (0x8F << 16) | (((k >> 8) + 0x80) << 8) | ((k & 0xFF) + 0x80)
        out[ek] = v
        names[ek] = j212_names.get(k)
    return out, names


def coverage_groups_euc(only_ints, wmap):
    groups = []
    singles = sorted(k for k in only_ints if k <= 0xFF)
    runs = []
    for k in singles:
        if runs and k == runs[-1][1] + 1:
            runs[-1][1] = k
        else:
            runs.append([k, k])
    for lo, hi in runs:
        seqs = list(range(lo, hi + 1))
        if lo == hi:
            title = f"1バイト列 0x{lo:02X} の対応（WHATWG のみ）"
            fmt = f"0x{lo:02X}"
        else:
            title = f"1バイト列 0x{lo:02X}–0x{hi:02X} の対応（WHATWG のみ）"
            fmt = f"0x{lo:02X}–0x{hi:02X}"
        desc = [f"バイト列 {fmt} の {len(seqs)} 件は、正本の WHATWG には対応がありますが、"
                "比較表（JIS0201.TXT、JIS0208.TXT、JIS0212.TXT の再構成）には対応がありません。"
                "主なものは制御文字の範囲です。本リファレンスの対応表では WHATWG の対応を収めています。"]
        groups.append((f"diff-only-single-{lo:02x}-{hi:02x}", title, fmt, desc,
                       "rule-ascii-byte"))
    by_key = {}
    for k in sorted(only_ints):
        if k <= 0xFF:
            continue
        n = 3 if k > 0xFFFF else 2
        bs = k.to_bytes(n, "big")
        kind = wmap[bs][1]
        by_key.setdefault((kind, bs[0]), []).append(k)
    for (kind, lead), seqs in sorted(by_key.items()):
        trails = [s & 0xFF for s in seqs]
        tlo, thi = min(trails), max(trails)
        label = KIND_LABELS[kind]
        title = f"{label}の先行バイト 0x{lead:02X}（WHATWG のみ）"
        fmt = f"0x{lead:02X}（先行）: 後続 0x{tlo:02X}–0x{thi:02X} の {len(seqs)} 件"
        desc = [f"先行バイト `0x{lead:02X}`、{label}に属するバイト列は {len(seqs)} 件あり、"
                f"正本の WHATWG のみに寄せています。後続バイトは 0x{tlo:02X}–0x{thi:02X} の範囲に分かれます"
                "（対応のないポインタは除きます）。比較表にはこれらのバイト列の対応がありません。"]
        groups.append((f"diff-only-{kind}-{lead:02x}", title, fmt, desc,
                       EUC_RULE_FOR_KIND[kind]))
    return groups


def euc_rule_items():
    src_file = "encoding-spec.html"
    src_note = "WHATWG Encoding Standard 12.1.1 節（EUC-JP 復号器）"
    return [
        make_item(
            "rule-ascii-byte", "rules", "1バイト: ASCII バイト範囲（0x00–0x7F）",
            src_file, src_note, "0x00–0x7F → U+0000–U+007F",
            ["WHATWG EUC-JP 復号器（12.1.1 節）は、先行バイトを持たない状態で ASCII バイト（0x00–0x7F）を受け取ると、バイト値と等しいコードポイントを返します。",
             "この範囲には `0x5C`（U+005C）と `0x7E`（U+007E）も含まれます。復号器の段階では円記号やオーバーラインへの対応は行われません。JIS X 0201 の表との違いは「表間の違い」の項目に記します。"],
            related=["map-5c", "map-7e"]),
        make_item(
            "rule-halfwidth-8e", "rules", "2バイト: 0x8E に続く半角カタカナ",
            src_file, src_note, "0x8E + 0xA1–0xDF → U+FF61–U+FF9F",
            ["WHATWG EUC-JP 復号器（12.1.1 節）は、先行バイト `0x8E` の後に `0xA1`–`0xDF` が続くと、U+FF61−0xA1+バイト値 を返します。",
             "これは JIS X 0201 の半角カタカナを EUC-JP で表す形です。"],
            related=["map-8ea1", "map-8edf"]),
        make_item(
            "rule-jis0208-two-byte", "rules", "2バイト: JIS X 0208 の範囲",
            src_file, src_note, "0xA1–0xFE + 0xA1–0xFE → 索引 jis0208",
            ["WHATWG EUC-JP 復号器（12.1.1 節）は、両方のバイトが `0xA1`–`0xFE` の範囲にあるときに、ポインタ = (先行バイト − 0xA1) × 94 + 後続バイト − 0xA1 として索引 jis0208 を引きます。",
             "先行バイトから `0xA0` を引いた値が区、後続バイトから `0xA0` を引いた値が点に対応します。"],
            related=["map-a1a1"]),
        make_item(
            "rule-jis0212-three-byte", "rules", "3バイト: JIS X 0212 の範囲（0x8F で始まる）",
            src_file, src_note, "0x8F + 0xA1–0xFE + 0xA1–0xFE → 索引 jis0212",
            ["WHATWG EUC-JP 復号器（12.1.1 節）は、先行バイト `0x8F` の後に `0xA1`–`0xFE` のバイトが2つ続く場合に、2バイト目と3バイト目からポインタ = (2バイト目 − 0xA1) × 94 + 3バイト目 − 0xA1 を求めて索引 jis0212 を引きます。",
             "2バイト目から `0xA0` を引いた値が区、3バイト目から `0xA0` を引いた値が点に対応します（JIS X 0212）。"],
            related=["map-8fa2b7"]),
        make_item(
            "rule-error-handling", "rules", "誤りとなるバイト列の扱い",
            src_file, src_note,
            "0x80–0x8D、0x90–0xA0、0xFF の単独バイト、後続バイトの範囲外、終端途切れ",
            ["WHATWG EUC-JP 復号器（12.1.1 節）が誤りを返すのは、主に次の場合です。先行バイトを持たない状態で `0x80`–`0x8D`、`0x90`–`0xA0`、`0xFF` を受け取った場合。先行バイト `0x8E` の後に `0xA1`–`0xDF` の範囲外が来た場合。先行バイト `0x8F` の後に `0xA1`–`0xFE` の範囲外が来た場合。2バイト目と3バイト目の組が `0xA1`–`0xFE` の範囲にない場合。先行バイトを保持したまま入力が終わった場合です。",
             "後続バイトが ASCII バイトである場合はキューに戻して再処理します。誤りを返したときの置換については、WHATWG の第7章の復号手順が定めます。本リファレンスの対応表には誤りのバイト列の対応は収めていません。"],
            related=["rule-jis0208-two-byte"]),
        make_item(
            "rule-encoder-asymmetry", "rules", "符号化器における非対称な対応",
            "encoding-spec.html", "WHATWG Encoding Standard 12.1.2 節（EUC-JP 符号器）",
            "U+00A5 → 0x5C、U+203E → 0x7E、U+2212 → U+FF0D への変換",
            ["WHATWG EUC-JP 符号器（12.1.2 節）は、復号器とは異なる対応を定めています。U+00A5（¥）を符号化すると `0x5C` になり、U+203E（‾）を符号化すると `0x7E` になります。",
             "U+FF61–U+FF9F の半角カタカナは `0x8E` + 1バイトで符号化されます。また U+2212（−）は符号化の前に U+FF0D（－）に置き換えられます。",
             "このため、符号化してから復号すると元のコードポイントに戻らない場合があります。本リファレンスの対応表は復号器の対応（バイト列 → コードポイント）で構成しています。"],
            related=["map-5c", "map-7e"]),
        make_item(
            "rule-labels", "rules", "WHATWG における EUC-JP のラベル",
            "encoding-spec.html", "WHATWG Encoding Standard 第4.2節（名前とラベル）",
            "cseucpkdfmtjapanese、euc-jp、x-euc-jp",
            ["WHATWG Encoding Standard 第4.2節の名前とラベルの表では、`cseucpkdfmtjapanese`、`euc-jp`、`x-euc-jp` のラベルが EUC-JP に対応します。",
             "ラベルは前後の ASCII 空白を取り除き、ASCII の大文字小文字を区別せずに照合されます（同節）。"],
            related=["map-a1a1"]),
    ]


def build_euc_jp(src, j0208, j0212):
    wmap = build_euc_map(j0208, j0212)
    w_int = {int.from_bytes(bs, "big"): v[0] for bs, v in wmap.items()}
    umap, unames = build_euc_reconstructed(src)
    conflicts = {k: umap[k] for k in w_int
                 if k in umap and umap[k] != w_int[k]}
    only_w = sorted(set(w_int) - set(umap))
    comp_name = "比較表（JIS0201.TXT、JIS0208.TXT、JIS0212.TXT の再構成）"
    items = []
    for bs in sorted_seqs(wmap):
        cp, kind, pointer = wmap[bs]
        kint = int.from_bytes(bs, "big")
        slug = f"map-{bs.hex()}"
        ch, note = char_display(cp)
        rows = [
            ["バイト列", hexbytes(bs)],
            ["Unicode", upoint(cp)],
            ["文字", ch if ch is not None else note],
            ["区分", KIND_LABELS[kind]],
        ]
        hb = hexbytes(bs)
        if kind == "ascii":
            desc = [f"EUC-JP のバイト列 `{hb}` は ASCII バイトの範囲（0x00–0x7F）にあるため、"
                    f"WHATWG EUC-JP 復号器（12.1.1 節）により {upoint(cp)} に対応します。"]
            rows.append(["位置", "ASCII バイト範囲（1バイト）"])
        elif kind == "halfwidth":
            desc = [f"EUC-JP のバイト列 `{hb}` は `0x8E` に JIS X 0201 の半角カタカナ（0xA1–0xDF）が続く形です。"
                    f"WHATWG EUC-JP 復号器（12.1.1 節）は U+FF61−0xA1+バイト値 を返します（{upoint(cp)}）。"]
            rows.append(["位置", "JIS X 0201 の範囲（0x8E + 1バイト）"])
        elif kind == "jis0208":
            ku, ten = bs[0] - 0xA0, bs[1] - 0xA0
            rows.append(["位置", f"ポインタ {pointer}（JIS X 0208 {ku}区{ten}点）"])
            desc = [f"EUC-JP のバイト列 `{hb}` は両方のバイトが 0xA1–0xFE の範囲にあります。"
                    f"WHATWG EUC-JP 復号器（12.1.1 節）はポインタ {pointer} として索引 jis0208 を引き、{upoint(cp)} を返します。これは JIS X 0208 の {ku}区{ten}点です。"]
        else:
            ku, ten = bs[1] - 0xA0, bs[2] - 0xA0
            rows.append(["位置", f"ポインタ {pointer}（JIS X 0212 {ku}区{ten}点）"])
            desc = [f"EUC-JP のバイト列 `{hb}` は `0x8F` に続く3バイトの形です。"
                    f"WHATWG EUC-JP 復号器（12.1.1 節）は2バイト目と3バイト目からポインタ {pointer} を求めて索引 jis0212 を引き、{upoint(cp)} を返します。これは JIS X 0212 の {ku}区{ten}点です。"]
        related = [EUC_RULE_FOR_KIND[kind]]
        diff_slug = None
        diff_rows = None
        if kint in conflicts:
            diff_slug = f"diff-{kint:x}"
            related.append(diff_slug)
            diff_rows = [["Unicode コードポイント", cp_cell(cp),
                          cp_cell(conflicts[kint])]]
        items.append(make_item(
            slug, "mapping", f"{hb} → {upoint(cp)}",
            "indexes.json", "WHATWG Encoding Standard 12.1.1 節と索引 jis0208・jis0212",
            f"{hb} → {upoint(cp)}", desc, mapping_rows=rows,
            diff_rows=diff_rows, diff_slug=diff_slug, related=related,
            search_extra=f"{hb} {upoint(cp)} {kind}"))
    items.extend(euc_rule_items())
    for kint in sorted(conflicts):
        n = 3 if kint > 0xFFFF else (1 if kint <= 0xFF else 2)
        bs = kint.to_bytes(n, "big")
        cp, ucp = w_int[kint], conflicts[kint]
        cname = unames.get(kint) or ""
        suffix = f"（{cname}）" if cname else ""
        items.append(make_item(
            f"diff-{kint:x}", "differences",
            f"{hexbytes(bs)} の対応の違い{suffix}",
            "JIS0208.TXT", f"WHATWG と{comp_name}の比較", hexbytes(bs),
            [f"バイト列 `{hexbytes(bs)}` について、正本の WHATWG は {cp_cell(cp)} を示しますが、"
             f"比較表は {cp_cell(ucp)} を示します{'（'+cname+'）' if cname else ''}。"
             f"本リファレンスの対応表では正本の {upoint(cp)} を採ります。"],
            diff_rows=[["Unicode コードポイント", cp_cell(cp), cp_cell(ucp)]],
            related=[f"map-{bs.hex()}"]))
    for slug, title, fmt, desc, rule_slug in coverage_groups_euc(only_w, wmap):
        items.append(make_item(
            slug, "differences", title, "JIS0208.TXT",
            f"WHATWG と{comp_name}の比較", fmt, desc, related=[rule_slug]))
    stats = {
        "mapping": sum(1 for i in items if i["cat"] == "mapping"),
        "rules": sum(1 for i in items if i["cat"] == "rules"),
        "differences": sum(1 for i in items if i["cat"] == "differences"),
        "euc_conflicts_vs_jis": len(conflicts),
    }
    return items, stats


ABNF_NOTES = {
    "UTF8-octets": "UTF-8 文字列は UTF8-char の繰り返しとして定義されます。",
    "UTF8-char": "1文字は UTF8-1 から UTF8-4 のいずれか1つで表されます。",
    "UTF8-1": "0x00–0x7F は US-ASCII の範囲と一致します。プレーンな ASCII 文字列はそのまま有効な UTF-8 文字列です（第1節）。",
    "UTF8-2": "先行バイトが `%xC2-DF` であるため、`%xC0` と `%xC1` を先頭とする列（過長表現）は文法で除かれます。",
    "UTF8-3": "第2バイトの範囲が先行バイトごとに分かれています。`%xE0` の後に `%xA0-BF` が続くことで U+0800 未満の過長表現を除き、`%xED` の後に `%x80-9F` が続くことでサロゲート U+D800–U+DFFF を除きます。",
    "UTF8-4": "`%xF0` の後に `%x90-BF` が続くことで U+10000 未満の過長表現を除き、`%xF4` の後に `%x80-8F` が続くことで U+10FFFF を超える列を除きます。",
    "UTF8-tail": "継続バイトは第2バイト以降のすべての位置で `%x80-BF` です。",
}
ABNF_ORDER = ["UTF8-octets", "UTF8-char", "UTF8-1", "UTF8-2", "UTF8-3", "UTF8-4", "UTF8-tail"]
ABNF_SLUGS = {"UTF8-octets": "abnf-octets", "UTF8-char": "abnf-char",
              "UTF8-1": "abnf-1", "UTF8-2": "abnf-2", "UTF8-3": "abnf-3",
              "UTF8-4": "abnf-4", "UTF8-tail": "abnf-tail"}


def build_utf8(src):
    ranges = parse_rfc3629_ranges(src / "rfc3629.txt")
    abnf = parse_rfc3629_abnf(src / "rfc3629.txt")
    items = []
    for i, (lo, hi, pattern) in enumerate(ranges, 1):
        nbytes = len(pattern.split())
        items.append(make_item(
            f"range-{nbytes}byte", "ranges",
            f"U+{lo:04X}–U+{hi:04X} の符号化（{nbytes}バイト）",
            "rfc3629.txt", "RFC 3629 第3節の表", pattern,
            [f"RFC 3629 第3節の表では、文字番号の範囲 U+{lo:04X}–U+{hi:04X} はバイト列 `{pattern}` で表されます。",
             "この表の行同士は互いに排他であり、1つの文字番号に対する有効な符号化は1通りだけです（同節の符号化手順1）。パターンの `x` は文字番号のビットを入れる位置を示します。"],
            related=[ABNF_SLUGS[f"UTF8-{nbytes}"]]))
    for name in ABNF_ORDER:
        rhs = abnf[name]
        desc = [f"RFC 3629 第4節の ABNF では、`{name}` は `{rhs}` と定義されます。",
                ABNF_NOTES[name]]
        items.append(make_item(
            ABNF_SLUGS[name], "rules", f"ABNF の生成 {name}",
            "rfc3629.txt", "RFC 3629 第4節の ABNF", f"{name} = {rhs}", desc,
            related=[]))
    items.append(make_item(
        "rule-surrogates", "rules", "サロゲートの禁止（U+D800–U+DFFF）",
        "rfc3629.txt", "RFC 3629 第3節",
        "U+D800–U+DFFF は UTF-8 では符号化しません",
        ["RFC 3629 第3節は、U+D800–U+DFFF の文字番号を UTF-8 で符号化することを禁止しています。これらは UTF-16 のサロゲート対のために予約された値であり、文字を直接表すものではありません。",
         "UTF-16 のデータから UTF-8 へ符号化する場合は、先に文字番号へ復号してから符号化する必要があります（同節）。"],
        related=["abnf-3"]))
    items.append(make_item(
        "rule-overlong", "rules", "過長表現と不正な先行バイトの禁止",
        "rfc3629.txt", "RFC 3629 第1節と第3節",
        "C0、C1、F5–FF は現れません。過長表現は不正です",
        ["RFC 3629 第1節は、オクテット値 C0、C1、F5–FF が UTF-8 の流れに現れることは決してないと述べています。",
         "第3節は、復号の実装が不正な列の復号から保護されなければならないと要求しています。単純な実装が過長表現 C0 80 を U+0000 と読んだり、サロゲート対の列を1つの文字番号と読んだりする例が同節に示されています。不正な列の復号はセキュリティ上の問題になり得ます（同節は第10節を参照するよう案内しています）。"],
        related=["abnf-2", "rule-surrogates"]))
    items.append(make_item(
        "rule-cesu8", "rules", "CESU-8 との違い",
        "rfc3629.txt", "RFC 3629 第3節", "CESU-8 は有効な UTF-8 ではありません",
        ["RFC 3629 第3節は、CESU-8 を UTF-8 に似た符号化でありインターネットでの使用を意図しないものだと説明しています。CESU-8 は文字番号ではなく UTF-16 のコード値（16ビット量）を符号化するため、U+FFFF を超える文字では結果が UTF-8 と異なります。CESU-8 の符号化は有効な UTF-8 ではありません（同節）。"],
        related=["rule-surrogates"]))
    items.append(make_item(
        "rule-ascii-compat", "rules", "ASCII との互換性",
        "rfc3629.txt", "RFC 3629 第1節",
        "U+0000–U+007F はオクテット 00–7F に対応します",
        ["RFC 3629 第1節によれば、U+0000–U+007F（US-ASCII の範囲）はオクテット 00–7F に対応します。その帰結として、プレーンな ASCII 文字列はそのまま有効な UTF-8 文字列です。",
         "また US-ASCII のオクテット値は、UTF-8 で符号化された文字の流れの中で他の場所に現れることはありません。これにより、US-ASCII 値で解析するファイルシステムやソフトウェアとの互換性が保たれます（同節）。"],
        related=["abnf-1", "range-1byte"]))
    items.append(make_item(
        "rule-whatwg-decoder", "rules", "WHATWG UTF-8 復号器との関係",
        "encoding-spec.html", "WHATWG Encoding Standard 8.1.1 節（UTF-8 復号器）",
        "error に対する U+FFFD への置き換え（WHATWG の復号手順）",
        ["WHATWG Encoding Standard の UTF-8 復号器（8.1.1 節）は、境界の制約について、Unicode の U+FFFD に関する推奨（Best Practices for Using U+FFFD）に一致すると述べています。",
         "復号器が誤り（error）を返した場合、WHATWG の第7章の復号手順は replacement モードで置換文字 U+FFFD を出力します。一方 RFC 3629 は不正な列の復号からの保護を要求しますが、置換文字を指定していません。",
         "本リファレンスの範囲表と ABNF は RFC 3629 を正本として収めています。有効か不正かの範囲は両仕様で一致しますが、不正な列を文字列へ変換する際の置き換え方は仕様ごとに異なります。"],
        related=["rule-overlong"]))
    items.append(make_item(
        "rule-whatwg-labels", "rules", "WHATWG における UTF-8 のラベル",
        "encoding-spec.html", "WHATWG Encoding Standard 第4.2節（名前とラベル）",
        "unicode-1-1-utf-8、unicode11utf8、unicode20utf8、utf-8、utf8、x-unicode20utf8",
        ["WHATWG Encoding Standard 第4.2節の名前とラベルの表では、`unicode-1-1-utf-8`、`unicode11utf8`、`unicode20utf8`、`utf-8`、`utf8`、`x-unicode20utf8` のラベルが UTF-8 に対応します。",
         "ラベルは前後の ASCII 空白を取り除き、ASCII の大文字小文字を区別せずに照合されます（同節）。"],
        related=["range-1byte"]))
    stats = {
        "ranges": sum(1 for i in items if i["cat"] == "ranges"),
        "rules": sum(1 for i in items if i["cat"] == "rules"),
    }
    return items, stats


# ---------------------------------------------------------------------------
# HTML の生成

DIFF_COLS = {
    "ascii": ("RFC 20（正本）", "JIS0201.TXT"),
    "shift_jis": ("WHATWG（正本）", "SHIFTJIS.TXT"),
    "euc-jp": ("WHATWG（正本）", "再構成した比較表"),
}

ENC_SCOPE = {
    "ascii": "取り込んだのは RFC 20 の表の128符号（0x00–0x7F）と本文の規則です。0x80–0xFF は対象外です。WHATWG が ASCII 系ラベルを windows-1252 に対応させる点は規則の項目に記しています。",
    "shift_jis": "取り込んだのは WHATWG Shift_JIS 復号器が対応を定めるすべてのバイト列です（1バイトと2バイト。JIS X 0208 の範囲を含みます）。誤りとなるバイト列の対応と、WHATWG の他の符号化（windows-1252 など）は対象外です。",
    "euc-jp": "取り込んだのは WHATWG EUC-JP 復号器が対応を定めるすべてのバイト列です（1バイト、2バイトの JIS X 0208 の範囲、0x8E に続く半角カタカナ、0x8F で始まる3バイトの JIS X 0212 の範囲）。誤りとなるバイト列の対応は対象外です。",
    "utf-8": "取り込んだのは RFC 3629 第3節の表の4行、第4節の ABNF、および同 RFC の規則の記述です。Unicode の全文字の対応表は対象外です。",
}


def page_head(title, prefix, with_search=False):
    js = f'<script src="{prefix}assets/search.js" defer></script>\n' if with_search else ""
    return (
        "<!DOCTYPE html>\n<html lang=\"ja\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        f"<title>{esc(title)}</title>\n"
        f"<link rel=\"stylesheet\" href=\"{prefix}assets/style.css\">\n{js}</head>\n<body>\n"
    )


def page_footer(enc, date):
    return (
        "<footer>\n"
        f"<p>{enc['credit_html']}</p>\n"
        f"<p>生成日: {esc(date)}</p>\n"
        "</footer>\n</div>\n</body>\n</html>\n"
    )


def diff_table_html(enc, rows):
    c1, c2 = DIFF_COLS[enc["id"]]
    head = f"<table><tr><th>項目</th><th>{esc(c1)}</th><th>{esc(c2)}</th></tr>"
    body = "".join(
        f"<tr><th>{esc(r[0])}</th><td>{esc(r[1])}</td><td>{esc(r[2])}</td></tr>"
        for r in rows)
    return head + body + "</table>"


def item_page_html(enc, item, by_slug, cat_items, date, idx=None):
    cat = item["cat"]
    cat_name = CATS[cat]["name"]
    if idx is None:
        idx = next(i for i, x in enumerate(cat_items) if x["slug"] == item["slug"])
    parts = [page_head(f"{item['title']} | {enc['ref_title']}", "../")]
    parts.append("<div class=\"wrap\">\n")
    parts.append(
        f"<header class=\"top\"><div class=\"crumbs\">"
        f"<a href=\"../index.html\">{esc(enc['ref_title'])}</a> ／ "
        f"<a href=\"../all-items.html\">索引</a> ／ "
        f"<a href=\"../category/{cat}.html\">{esc(cat_name)}</a> ／ {esc(item['title'])}</div></header>\n")
    parts.append(
        f"<h1>{esc(item['title'])} <span class=\"tag\">[{esc(cat_name)}]</span></h1>\n")
    parts.append(
        f"<div class=\"meta\"><strong>分類:</strong> {esc(cat_name)}<br>\n"
        f"<strong>出典:</strong> {esc(item['source_note'])}\n</div>\n")
    parts.append("<h2>書式</h2>\n")
    parts.append(f"<div class=\"syntax\"><pre>{esc(item['format'])}</pre></div>\n")
    if item["mapping_rows"]:
        rows = "".join(
            f"<tr><th>{esc(r[0])}</th><td>{esc(r[1])}</td></tr>"
            for r in item["mapping_rows"])
        parts.append(f"<h2>対応</h2>\n<table>{rows}</table>\n")
    if cat == "differences" and item["diff_rows"]:
        parts.append("<h2>表間の違い</h2>\n")
        parts.append(diff_table_html(enc, item["diff_rows"]) + "\n")
    parts.append("<h2>説明</h2>\n")
    parts.append(paras_html(item["desc"]) + "\n")
    if cat != "differences" and item["diff_rows"] and item["diff_slug"]:
        d = by_slug[item["diff_slug"]]
        parts.append("<h2>表間の違い</h2>\n")
        parts.append(diff_table_html(enc, item["diff_rows"]) + "\n")
        parts.append(
            f"<p>詳しくは「<a href=\"../item/{d['slug']}.html\">{esc(d['title'])}</a>」を参照してください。</p>\n")
    related = [f"<li><a href=\"../category/{cat}.html\">{esc(cat_name)}</a> "
               f"<span class=\"count\">（目次）</span></li>"]
    for slug in item["related"]:
        if slug not in by_slug:
            raise BuildError(f"関連項目のスラッグが見つかりません: {enc['id']}/{item['slug']} -> {slug}")
        r = by_slug[slug]
        related.append(
            f"<li><a href=\"../item/{slug}.html\">{esc(r['title'])}</a> "
            f"<span class=\"count\">{esc(CATS[r['cat']]['name'])}</span></li>")
    parts.append("<h2>関連項目</h2>\n<ul class=\"item-list\">" + "".join(related) + "</ul>\n")
    prev_html = ""
    if idx > 0:
        p = cat_items[idx - 1]
        prev_html = f"← 前: <a href=\"../item/{p['slug']}.html\">{esc(p['title'])}</a>"
    next_html = ""
    if idx + 1 < len(cat_items):
        n = cat_items[idx + 1]
        next_html = f"次: <a href=\"../item/{n['slug']}.html\">{esc(n['title'])}</a> →"
    parts.append(
        f"<div class=\"prevnext\"><span>{prev_html}</span>"
        f"<span><a href=\"../category/{cat}.html\">目次へ</a></span>"
        f"<span>{next_html}</span></div>\n")
    parts.append(page_footer(enc, date))
    return "".join(parts)


def search_text(item):
    return f"{item['title']} {item['slug']} {item['search_extra']}".strip()


def item_li(item):
    return (f"<li data-search=\"{esc(search_text(item))}\">"
            f"<a href=\"../item/{item['slug']}.html\">{esc(item['title'])}</a></li>")


def category_page_html(enc, cat, items, date):
    cat_name = CATS[cat]["name"]
    parts = [page_head(f"{cat_name} | {enc['ref_title']}", "../", with_search=True)]
    parts.append("<div class=\"wrap\">\n")
    parts.append(
        f"<header class=\"top\"><div class=\"crumbs\">"
        f"<a href=\"../index.html\">{esc(enc['ref_title'])}</a> ／ "
        f"<a href=\"../all-items.html\">索引</a> ／ {esc(cat_name)}</div></header>\n")
    parts.append(f"<h1>{esc(cat_name)}</h1>\n<p>{len(items)} 項目</p>\n")
    parts.append("<h2>項目一覧</h2>\n")
    parts.append(
        "<div class=\"searchbox\"><label>この分類内を絞り込み: "
        "<input id=\"filter\" type=\"search\" placeholder=\"項目名など\"></label></div>\n")
    parts.append("<ul class=\"item-list\">" + "".join(item_li(i) for i in items) + "</ul>\n")
    parts.append(page_footer(enc, date))
    return "".join(parts)


def all_items_html(enc, by_cat, date):
    total = sum(len(v) for v in by_cat.values())
    letters = "".join(
        f"<a href=\"#bucket-{c}\">{esc(CATS[c]['name'])}</a>" for c in enc["cats"])
    parts = [page_head(f"索引（全項目） | {enc['ref_title']}", "", with_search=True)]
    parts.append("<div class=\"wrap\">\n")
    parts.append(
        f"<header class=\"top\"><div class=\"crumbs\">"
        f"<a href=\"index.html\">{esc(enc['ref_title'])}</a> ／ 索引</div></header>\n")
    parts.append("<h1>索引（全項目）</h1>\n")
    parts.append(f"<p>{total} 項目を、分類ごとに並べています。</p>\n")
    parts.append(f"<p class=\"letters\">{letters}</p>\n")
    parts.append(
        "<div class=\"searchbox\"><label>絞り込み: "
        "<input id=\"filter\" type=\"search\" placeholder=\"例: 0x8160、U+FF5E、波ダッシュ など\"></label></div>\n")
    parts.append(
        "<p class=\"none-note\">絞り込みは、このページの項目名・スラッグ・メタ情報を対象にします。本文中の文言での検索はブラウザのページ内検索（Ctrl+F）で各項目ページを開いてください。</p>\n")
    for cat in enc["cats"]:
        items = by_cat[cat]
        parts.append(
            f"<h2 data-bucket=\"{cat}\" id=\"bucket-{cat}\">"
            f"{esc(CATS[cat]['name'])} <span class=\"count\">({len(items)})</span></h2>\n")
        lis = "".join(
            f"<li data-search=\"{esc(search_text(i))}\">"
            f"<a href=\"item/{i['slug']}.html\">{esc(i['title'])}</a> "
            f"<span class=\"count\">{esc(CATS[cat]['name'])}</span></li>"
            for i in items)
        parts.append(f"<ul class=\"item-list\">{lis}</ul>\n")
    parts.append(page_footer(enc, date))
    return "".join(parts)


def enc_index_html(enc, by_cat, date):
    total = sum(len(v) for v in by_cat.values())
    parts = [page_head(enc["ref_title"], "", with_search=True)]
    parts.append("<div class=\"wrap\">\n")
    parts.append(f"<header class=\"top\"><div class=\"crumbs\">{esc(enc['ref_title'])}</div></header>\n")
    parts.append(f"<h1>{esc(enc['ref_title'])}</h1>\n")
    parts.append(f"<p>{esc(enc['intro'])}</p>\n")
    parts.append(f"<div class=\"credit\">{enc['credit_html']}</div>\n")
    parts.append(
        f"<p>取り込み範囲: <strong data-total-count=\"{total}\">{total} 項目</strong>"
        f"（下記 {len(enc['cats'])} 分類）。生成日: {esc(date)}。</p>\n")
    parts.append("<h2>分類一覧</h2>\n<ul class=\"item-list\">\n")
    for cat in enc["cats"]:
        src_short = cat_source_short(enc, cat, by_cat)
        parts.append(
            f"<li data-category-count=\"{cat}:{len(by_cat[cat])}\">"
            f"<a href=\"category/{cat}.html\">{esc(CATS[cat]['name'])}</a> "
            f"<span class=\"count\">({len(by_cat[cat])} 項目) — {esc(src_short)}</span></li>\n")
    parts.append("</ul>\n")
    parts.append(
        "<p><a href=\"all-items.html\"><strong>索引（全項目）へ</strong></a> — 項目名から探す場合はこちら。</p>\n")
    parts.append("<h2>このリファレンスの見方</h2>\n<ul>")
    parts.append("<li><strong>書式</strong>: バイト列とコードポイントの対応（対応表の項目）、範囲やパターン（規則と範囲表の項目）、比較するバイト列（表間の違いの項目）です。</li>")
    if "mapping" in enc["cats"]:
        parts.append("<li><strong>対応</strong>: バイト列、Unicode コードポイント、文字、区分（どの範囲の規則で決まるか）、位置（ポインタや区点）の表です。文字はコードポイントから機械的に表示しています。制御文字と私用領域の文字は表示しません。</li>")
    parts.append("<li><strong>説明</strong>: 正本の記述に基づく説明です。対応はどの節の手順で決まるかを示します。</li>")
    if "differences" in enc["cats"]:
        parts.append("<li><strong>表間の違い</strong>: 正本と他の対応表でコードポイントが食い違うバイト列、および一方にのみ対応がある範囲を項目として示します。対応表の項目にも、食い違いがある場合はこの節を付けています。</li>")
    parts.append("<li><strong>関連項目</strong>: その対応を定める規則の項目、表間の違いの項目、分類ページへのリンクです。</li></ul>\n")
    parts.append("<h2>取り込み範囲と除外範囲</h2>\n")
    parts.append(f"<p>{esc(ENC_SCOPE[enc['id']])}</p>\n")
    parts.append(
        "<p>他の符号化方式のリファレンスは <a href=\"../index.html\">文字コード リファレンスの入口</a>、"
        "AI エージェント向けの同梱版は <a href=\"../../encoding-skill/SKILL.md\">encoding-skill</a> を参照してください。</p>\n")
    parts.append(page_footer(enc, date))
    return "".join(parts)


def cat_source_short(enc, cat, by_cat):
    eid = enc["id"]
    if cat == "mapping":
        return {"ascii": "RFC 20 第2節の表",
                "shift_jis": "WHATWG 索引 jis0208 と 12.3.1 節",
                "euc-jp": "WHATWG 索引 jis0208・jis0212 と 12.1.1 節"}[eid]
    if cat == "ranges":
        return "RFC 3629 第3節の表"
    if cat == "differences":
        return {"ascii": "RFC 20 と JIS0201.TXT の比較",
                "shift_jis": "WHATWG と SHIFTJIS.TXT・CP932.TXT の比較",
                "euc-jp": "WHATWG と JIS 対応表（再構成）の比較"}[eid]
    return {"ascii": "RFC 20 本文ほか", "utf-8": "RFC 3629 第4節ほか"}.get(
        eid, "WHATWG Encoding Standard の該当節")


TOP_CREDIT_HTML = (
    '出典: <a href="https://www.rfc-editor.org/rfc/rfc20.txt">RFC 20</a>（ASCII）、'
    f'<a href="{SPEC_URL}">WHATWG Encoding Standard</a> の索引と復号器（Shift_JIS、EUC-JP）、'
    '<a href="https://www.rfc-editor.org/rfc/rfc3629.txt">RFC 3629</a>（UTF-8）、および表間の違いの比較に用いた '
    '<a href="https://www.unicode.org/Public/MAPPINGS/">Unicode Consortium の対応表</a>（Public/MAPPINGS の各ファイル）。'
    '各方式の対応表の正本は方式ごとに明示します。このリファレンス一式は上記の一次情報だけから組み立てたもので、正本に無い対応は補っていません。'
)
TOP_CREDIT_MD = (
    "出典: RFC 20 https://www.rfc-editor.org/rfc/rfc20.txt 、"
    f"WHATWG Encoding Standard {SPEC_URL} 、"
    "RFC 3629 https://www.rfc-editor.org/rfc/rfc3629.txt 、"
    "Unicode Consortium の対応表 https://www.unicode.org/Public/MAPPINGS/ 。"
)


def top_index_html(enc_totals, date):
    total_all = sum(enc_totals[e["id"]] for e in ENCS)
    parts = [page_head("文字コード リファレンス", "")]
    parts.append("<div class=\"wrap\">\n")
    parts.append("<header class=\"top\"><div class=\"crumbs\">文字コード リファレンス</div></header>\n")
    parts.append("<h1>文字コード リファレンス</h1>\n")
    parts.append(
        "<p>文字コードの対応表と規則を、符号化方式ごとにまとめたリファレンスです。"
        "方式ごとに独立したサブフォルダ（ascii、shift_jis、euc-jp、utf-8）に分かれています。"
        "各項目は「書式／対応・説明／関連項目」の形でまとめています。表同士で対応が食い違う箇所は、"
        "「表間の違い」の項目として記録しています。</p>\n")
    parts.append(f"<div class=\"credit\">{TOP_CREDIT_HTML}</div>\n")
    parts.append(
        f"<p>取り込み範囲: <strong data-total-count=\"{total_all}\">{total_all} 項目</strong>（下記 4 方式）。生成日: {esc(date)}。</p>\n")
    parts.append("<h2>方式一覧</h2>\n<ul class=\"item-list\">\n")
    honpon = {
        "ascii": "正本: RFC 20 の表（0x00–0x7F）",
        "shift_jis": "正本: WHATWG 索引 jis0208 と Shift_JIS 復号器（JIS X 0208 を含む）",
        "euc-jp": "正本: WHATWG 索引 jis0208・jis0212 と EUC-JP 復号器（JIS X 0208 を含む）",
        "utf-8": "正本: RFC 3629 第3節の表と第4節の ABNF（規則と範囲表のみ）",
    }
    for enc in ENCS:
        parts.append(
            f"<li data-enc-count=\"{enc['id']}:{enc_totals[enc['id']]}\">"
            f"<a href=\"{enc['dir']}/index.html\">{esc(enc['ref_title'])}</a> "
            f"<span class=\"count\">({enc_totals[enc['id']]} 項目) — {esc(honpon[enc['id']])}</span></li>\n")
    parts.append("</ul>\n")
    parts.append("<h2>このリファレンスの見方</h2>\n<ul>")
    parts.append("<li><strong>書式</strong>: バイト列と Unicode コードポイントの対応、範囲やパターン、比較するバイト列です。</li>")
    parts.append("<li><strong>対応</strong>: バイト列、Unicode コードポイント、文字、区分、位置（ポインタや区点）の表です。文字はコードポイントから機械的に表示しています。</li>")
    parts.append("<li><strong>説明</strong>: 正本の手順や表に基づく説明です。出典の節を示します。</li>")
    parts.append("<li><strong>表間の違い</strong>: 正本と他の対応表で対応が食い違う箇所（波ダッシュの扱いや 0x5C、0x7E の扱いなど）を示します。どちらか一方に寄せず、両方の対応を明記しています。</li>")
    parts.append("<li><strong>関連項目</strong>: その対応を定める規則の項目と、分類ページへのリンクです。</li></ul>\n")
    parts.append(
        "<p>AI エージェント向けの同梱版は <a href=\"../encoding-skill/SKILL.md\">encoding-skill</a>、"
        "一式の案内は <a href=\"../README.md\">README.md</a>、出典と権利の記録は "
        "<a href=\"../LICENSES.md\">LICENSES.md</a>、再生成の道具は "
        "<a href=\"../encoding-tools/README.md\">encoding-tools</a> を参照してください。</p>\n")
    parts.append("<footer>\n")
    parts.append(f"<p>{TOP_CREDIT_HTML}</p>\n")
    parts.append(f"<p>生成日: {esc(date)}</p>\n")
    parts.append("</footer>\n</div>\n</body>\n</html>\n")
    return "".join(parts)


def enc_readme_md(enc, by_cat, date):
    total = sum(len(v) for v in by_cat.values())
    breakdown = "、".join(f"{CATS[c]['name']} {len(by_cat[c])}" for c in enc["cats"])
    lines = [
        f"# {enc['ref_title']}（人間用 HTML）",
        "",
        enc["intro"],
        "",
        "- 入口: `index.html`",
        "- 全項目索引: `all-items.html`",
        "- 項目ページ: `item/`、分類ページ: `category/`、スタイル: `assets/style.css`、`assets/search.js`",
        "",
        enc["credit_md"],
        "",
        f"取り込み範囲は {total} 項目です（{breakdown}。分類ごとの内訳は `index.html` を参照）。",
        "意味は出典によります。出典に無い対応は補っていません。",
        f"生成日: {date}。",
        "",
    ]
    return "\n".join(lines)


def top_readme_md(encs_data, date):
    total_all = sum(d["total"] for d in encs_data.values())
    lines = [
        "# 文字コード リファレンス（人間用 HTML）",
        "",
        "文字コードの対応表と規則を、符号化方式ごとにまとめた静的 HTML リファレンスです。",
        "方式ごとのサブフォルダから読みます。",
        "",
        "- 入口: `index.html`",
        "- 方式ごとの入口: `ascii/index.html`、`shift_jis/index.html`、`euc-jp/index.html`、`utf-8/index.html`",
        "- 各方式の中に全項目索引（`all-items.html`）、項目ページ（`item/`）、分類ページ（`category/`）があります",
        "",
        TOP_CREDIT_MD,
        "",
        f"取り込み範囲は合計 {total_all} 項目です（方式ごとの内訳は `index.html` を参照）。",
        "意味は出典によります。出典に無い対応は補っていません。",
        f"生成日: {date}。",
        "",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# スキルの生成

def skill_filename(enc, cat):
    return f"{enc['skill_prefix']}-{cat}.md"


def md_table(rows, header):
    out = ["| " + " | ".join(header) + " |",
           "|" + "---|" * len(header)]
    for r in rows:
        cells = [str(c).replace("|", "\\|") for c in r]
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


def item_md(enc, item):
    cat_name = CATS[item["cat"]]["name"]
    lines = [f"## {item['title']}", "",
             f"<!-- source: {item['source_file']} -->",
             f"<!-- item: {item['slug']} -->", "",
             f"**分類:** {cat_name}（{enc['name']}）", "",
             "### 書式", "",
             f"`{item['format']}`", ""]
    if item["mapping_rows"]:
        lines += ["### 対応", "", md_table(item["mapping_rows"], ["項目", "内容"]), ""]
    if item["cat"] == "differences" and item["diff_rows"]:
        c1, c2 = DIFF_COLS[enc["id"]]
        lines += ["### 表間の違い", "",
                  md_table(item["diff_rows"], ["項目", c1, c2]), ""]
    lines += ["### 説明", ""]
    for p in item["desc"]:
        lines += [p, ""]
    if item["cat"] != "differences" and item["diff_rows"] and item["diff_slug"]:
        c1, c2 = DIFF_COLS[enc["id"]]
        lines += ["### 表間の違い", "",
                  md_table(item["diff_rows"], ["項目", c1, c2]), ""]
    lines.append(f"<!-- /item: {item['slug']} -->")
    lines.append("")
    return "\n".join(lines)


def skill_reference_md(enc, cat, items, date):
    cat_name = CATS[cat]["name"]
    lines = [f"# {enc['name']} — {cat_name}", "",
             enc["credit_md"], "",
             f"出典ファイル: `{cat_source_short(enc, cat, None)}`（{len(items)} 項目）。"
             "項目は出典の出現順です。各項目の冒頭に出典ファイルと項目スラッグを示します。"
             f"生成日: {date}。", ""]
    for item in items:
        lines.append(item_md(enc, item))
    return "\n".join(lines)


def skill_index_md(encs_data, date):
    total_all = sum(d["total"] for d in encs_data.values())
    lines = ["# 文字コード リファレンス索引（スキル同梱版）", "",
             TOP_CREDIT_MD, "",
             f"対象: 一次情報から再構成した全 {total_all} 項目（ASCII、Shift_JIS、EUC-JP、UTF-8 の対応表・規則・範囲表・表間の違い）。生成日: {date}。", "",
             "探し方: 項目名（例 `0x8160 → U+FF5E`、`U+0000–U+007F の符号化（1バイト）`、`ABNF の生成 UTF8-3`）でこのファイル内を検索し、該当項目の「同梱ファイル」と見出しを確認してから、対応する分類ファイルの該当見出しを開いてください。ファイル名（スラッグ）ではなく本文の見出し（項目名）で検索してください。", ""]
    for enc in ENCS:
        by_cat = encs_data[enc["id"]]["by_cat"]
        for cat in enc["cats"]:
            items = by_cat[cat]
            fname = skill_filename(enc, cat)
            lines.append(
                f"## {enc['name']} — {CATS[cat]['name']} — {len(items)} 項目 — 同梱ファイル: `{fname}`")
            lines.append("")
            for item in items:
                lines.append(
                    f"- `{item['title']}` — {item['source_file']} — {fname} （見出し: `## {item['title']}`）")
            lines.append("")
    return "\n".join(lines)


def skill_md(encs_data, date):
    total_all = sum(d["total"] for d in encs_data.values())
    parts = []
    for enc in ENCS:
        d = encs_data[enc["id"]]
        seg = "、".join(f"{CATS[c]['name']} {len(d['by_cat'][c])}" for c in enc["cats"])
        parts.append(f"{enc['name']} {d['total']} 項目（{seg}）")
    counts_line = "、".join(parts)
    file_lines = []
    for enc in ENCS:
        d = encs_data[enc["id"]]
        for cat in enc["cats"]:
            file_lines.append(
                f"- `reference/{skill_filename(enc, cat)}` — {enc['name']}: {CATS[cat]['name']}（{len(d['by_cat'][cat])} 項目）")
    files_block = "\n".join(file_lines)
    return f"""---
name: encoding-reference
description: 文字コード（ASCII、Shift_JIS、EUC-JP、UTF-8）の対応表と規則のリファレンス。バイト列と Unicode コードポイントの対応、JIS X 0208・JIS X 0212 の範囲、UTF-8 の範囲表と ABNF、表間で対応が食い違う箇所（波ダッシュや 0x5C・0x7E の扱いなど）を正本どおりに確認する。
---

# 文字コード リファレンス

{TOP_CREDIT_MD}各方式の対応表の正本は方式ごとに明示します（ASCII は RFC 20、Shift_JIS と EUC-JP は WHATWG の索引と復号器、UTF-8 は RFC 3629）。

このスキルは一次情報から再構成した全 {total_all} 項目（{counts_line}）を同梱しています。表同士で対応が食い違う箇所は、どちらか一方に寄せず「表間の違い」として明記しています。意味は正本によります。正本に無い対応は補っていません。

## いつ使うか

- バイト列（例: `0x8160`）がどの Unicode コードポイントに対応するかを確認するとき
- Unicode コードポイント（例: `U+FF5E`）が Shift_JIS や EUC-JP で何バイトになるかを確認するとき
- JIS X 0208 の区点（例: 1区33点）や JIS X 0212 の範囲を確認するとき
- 半角カタカナ（JIS X 0201）のバイト列を確認するとき
- UTF-8 のバイト列の形式（何バイト文字か、どの範囲か、過長表現やサロゲートが不正か）を確認するとき
- 波ダッシュ（`0x8160`）や `0x5C`、`0x7E` の扱いが表によって違う理由を確認するとき
- RFC 20 の表の略号（例: `NUL`、`SP`、`DEL`）とコードを確認するとき

## 手順

1. まず `reference/INDEX.md` で項目名を検索する。ファイル名（スラッグ）ではなく、項目名そのもの（例: `0x8160 → U+FF5E`、`ABNF の生成 UTF8-3`）で検索すること。
2. 該当項目の分類（同梱ファイル名）を確認し、`reference/<分類>.md` を開く。分類ファイルは下記の同梱ファイル一覧のとおりです。
3. 分類ファイル内で項目名の見出し（`## 項目名`）を探し、その項目の「書式」「対応」（および、あれば「表間の違い」）「説明」を読む。項目の冒頭コメントに出典ファイルとスラッグがある。
4. 回答するときは、項目名と根拠（バイト列、コードポイント、出典の節）を正本の記述どおりに示す。項目名と出典を併記すると確認しやすい。

## ルール

- 同梱リファレンスに無い対応を補わない。推測でバイト列やコードポイントを足さない。
- 「対応」の表のうち文字の表示はコードポイントからの機械的な表示であり、意味は「説明」（正本の手順や表）に従う。制御文字と私用領域の文字は表示しません。
- 表間で対応が食い違う場合は、どちらか一方を正として断定せず、違いをそのまま示す（「表間の違い」節と分類ファイルの「表間の違い」の項目を参照）。本リファレンスの対応表が採る正本は方式ごとに明示しています。
- 誤りとなるバイト列の対応は同梱していません（規則の項目に誤りの条件を記しています）。その場合は、その旨を明示し、正本（WHATWG Encoding Standard または RFC）を参照するよう案内する。
- UTF-8 については Unicode の全文字表を同梱していません。範囲と規則だけを収めています。個々の文字の UTF-8 バイト列は、範囲表の項目のパターンと規則から決まります。
- クレジット: 出典は本文に示す各一次情報です。再配布の条件はこの一式の LICENSES.md を参照してください。

## 同梱ファイル

- `reference/INDEX.md` — 全項目の索引（項目名・出典ファイル・同梱ファイル）
{files_block}
"""


def skill_yaml(encs_data):
    total_all = sum(d["total"] for d in encs_data.values())
    return (
        "name: encoding-reference\n"
        f"description: 文字コード（ASCII、Shift_JIS、EUC-JP、UTF-8、全 {total_all} 項目）の対応表と規則のリファレンス。バイト列と Unicode コードポイントの対応、JIS X 0208・JIS X 0212 の範囲、UTF-8 の範囲表と ABNF、表間で対応が食い違う箇所を正本どおりに確認する。\n"
        "activation: 文字コードの対応・規則・範囲を確認するとき（波ダッシュや 0x5C・0x7E の扱いの違いを含む）\n"
        "trigger: 文字コードの対応・規則・範囲を確認するとき（波ダッシュや 0x5C・0x7E の扱いの違いを含む）\n"
    )


# ---------------------------------------------------------------------------
# 組み立て・検証・実行

def collect_items(src):
    idx_path = src / "indexes.json"
    data = json.loads(read_text(idx_path))
    j0208 = data.get("jis0208")
    j0212 = data.get("jis0212")
    if not isinstance(j0208, list) or len(j0208) != 11280:
        raise BuildError("indexes.json の jis0208 配列が11280件ではありません")
    if not isinstance(j0212, list) or len(j0212) != 8836:
        raise BuildError("indexes.json の jis0212 配列が8836件ではありません")
    builders = {}
    builders["ascii"] = lambda: build_ascii(src)
    builders["shift_jis"] = lambda: build_shift_jis(src, j0208)
    builders["euc-jp"] = lambda: build_euc_jp(src, j0208, j0212)
    builders["utf-8"] = lambda: build_utf8(src)
    encs_data = {}
    for enc in ENCS:
        items, stats = builders[enc["id"]]()
        slugs = [i["slug"] for i in items]
        if len(slugs) != len(set(slugs)):
            dup = [s for s, n in Counter(slugs).items() if n > 1][:5]
            raise BuildError(f"スラッグの重複があります（{enc['id']}）: {dup}")
        by_cat = {c: [i for i in items if i["cat"] == c] for c in enc["cats"]}
        encs_data[enc["id"]] = {
            "enc": enc, "items": items, "by_cat": by_cat,
            "total": len(items), "stats": stats,
        }
    return encs_data


def build_plans(encs_data, date):
    ref_plan, skill_plan = {}, {}
    enc_totals = {eid: d["total"] for eid, d in encs_data.items()}
    ref_plan["index.html"] = top_index_html(enc_totals, date)
    ref_plan["README.md"] = top_readme_md(encs_data, date)
    ref_plan["assets/style.css"] = STYLE_CSS
    ref_plan["assets/search.js"] = SEARCH_JS
    for enc in ENCS:
        d = encs_data[enc["id"]]
        by_cat = d["by_cat"]
        by_slug = {i["slug"]: i for i in d["items"]}
        base = enc["dir"]
        ref_plan[f"{base}/index.html"] = enc_index_html(enc, by_cat, date)
        ref_plan[f"{base}/all-items.html"] = all_items_html(enc, by_cat, date)
        ref_plan[f"{base}/README.md"] = enc_readme_md(enc, by_cat, date)
        ref_plan[f"{base}/assets/style.css"] = STYLE_CSS
        ref_plan[f"{base}/assets/search.js"] = SEARCH_JS
        for cat in enc["cats"]:
            ref_plan[f"{base}/category/{cat}.html"] = category_page_html(
                enc, cat, by_cat[cat], date)
            for pos, item in enumerate(by_cat[cat]):
                ref_plan[f"{base}/item/{item['slug']}.html"] = item_page_html(
                    enc, item, by_slug, by_cat[cat], date, idx=pos)
    skill_plan["SKILL.md"] = skill_md(encs_data, date)
    skill_plan["skill.yaml"] = skill_yaml(encs_data)
    skill_plan["reference/INDEX.md"] = skill_index_md(encs_data, date)
    for enc in ENCS:
        d = encs_data[enc["id"]]
        for cat in enc["cats"]:
            skill_plan[f"reference/{skill_filename(enc, cat)}"] = \
                skill_reference_md(enc, cat, d["by_cat"][cat], date)
    return ref_plan, skill_plan


ABS_PATH_RE = re.compile(r"/(?:home|Users|tmp|private/tmp|var/folders|mnt)/[^\s\"'<>)]*")
WIN_ABS_RE = re.compile(r"[A-Za-z]:\\")
HREF_RE = re.compile(r'href="([^"]+)"')


def verify(ref_root, skill_root, encs_data, src, date):
    checks = []

    def add(name, ok, detail=""):
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    # 仕様本文の節の存在（ファイルがある場合だけ）
    spec_path = src / "encoding-spec.html"
    if spec_path.is_file():
        text = read_text(spec_path)
        missing = [a for a in ("shift_jis-decoder", "euc-jp-decoder", "utf-8-decoder")
                   if f'id="{a}"' not in text]
        add("WHATWG仕様の復号器の節が存在する", not missing,
            f"不足: {missing}" if missing else "Shift_JIS/EUC-JP/UTF-8 復号器の節を確認")
    grand = sum(d["total"] for d in encs_data.values())
    for enc in ENCS:
        d = encs_data[enc["id"]]
        base = ref_root / enc["dir"]
        item_files = sorted(p.stem for p in (base / "item").glob("*.html"))
        want = sorted(i["slug"] for i in d["items"])
        add(f"{enc['name']}: 項目ファイル数（{d['total']}）", item_files == want,
            f"実ファイル {len(item_files)} 件" if item_files != want else "")
        for cat in enc["cats"]:
            ctext = read_text(base / "category" / f"{cat}.html")
            links = re.findall(r'href="\.\./item/([^"]+)\.html"', ctext)
            want_c = [i["slug"] for i in d["by_cat"][cat]]
            add(f"{enc['name']}/{CATS[cat]['name']}: 分類ページの件数（{len(want_c)}）",
                links == want_c, "" if links == want_c else f"実リンク {len(links)} 件")
        atext = read_text(base / "all-items.html")
        alinks = sorted(re.findall(r'href="item/([^"]+)\.html"', atext))
        add(f"{enc['name']}: 索引の項目集合", alinks == want,
            "" if alinks == want else f"索引 {len(alinks)} 件")
        itext = read_text(base / "index.html")
        m = re.search(r'data-total-count="(\d+)"', itext)
        cats_ok = all(
            re.search(rf'data-category-count="{c}:(\d+)"', itext) and
            int(re.search(rf'data-category-count="{c}:(\d+)"', itext).group(1)) == len(d["by_cat"][c])
            for c in enc["cats"])
        add(f"{enc['name']}: 入口ページの件数表示",
            bool(m) and int(m.group(1)) == d["total"] and cats_ok)
    ttext = read_text(ref_root / "index.html")
    m = re.search(r'data-total-count="(\d+)"', ttext)
    enc_ok = all(
        (mm := re.search(rf'data-enc-count="{e["id"]}:(\d+)"', ttext)) and
        int(mm.group(1)) == encs_data[e["id"]]["total"] for e in ENCS)
    add("トップ入口の件数表示", bool(m) and int(m.group(1)) == grand and enc_ok,
        f"合計 {grand} 項目")
    idx_text = read_text(skill_root / "reference" / "INDEX.md")
    n_idx = sum(1 for ln in idx_text.splitlines() if ln.startswith("- `"))
    add(f"スキル索引の項目行（{grand}）", n_idx == grand, f"実 {n_idx} 行" if n_idx != grand else "")
    for enc in ENCS:
        d = encs_data[enc["id"]]
        for cat in enc["cats"]:
            ftext = read_text(skill_root / "reference" / skill_filename(enc, cat))
            n = ftext.count("<!-- item: ")
            add(f"スキル {skill_filename(enc, cat)} の項目数（{len(d['by_cat'][cat])}）",
                n == len(d["by_cat"][cat]),
                "" if n == len(d["by_cat"][cat]) else f"実 {n} 件")
    bad_links = []
    for html_path in sorted(ref_root.rglob("*.html")):
        text = read_text(html_path)
        for href in HREF_RE.findall(text):
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = href.split("#", 1)[0]
            if not target:
                continue
            if not (html_path.parent / target).is_file():
                bad_links.append(f"{html_path.relative_to(ref_root)} -> {href}")
                if len(bad_links) >= 20:
                    break
        if len(bad_links) >= 20:
            break
    add("内部リンクの解決", not bad_links,
        "; ".join(bad_links[:5]) if bad_links else "全HTMLの内部リンクが実在ファイルに解決")
    abs_hits = []
    for root in (ref_root, skill_root):
        for p in sorted(root.rglob("*")):
            if p.is_file():
                t = read_text(p)
                if ABS_PATH_RE.search(t) or WIN_ABS_RE.search(t):
                    abs_hits.append(str(p.relative_to(root)))
    add("ローカル環境の絶対パス表記の混入なし", not abs_hits,
        f"該当: {abs_hits[:5]}" if abs_hits else "該当なし")
    return checks


def fetch_missing(src_dir):
    src_dir.mkdir(parents=True, exist_ok=True)
    fetched = []
    for name, url in FETCH_URLS.items():
        dest = src_dir / name
        if dest.is_file() and dest.stat().st_size > 0:
            continue
        print(f"取得中: {url}")
        try:
            with urllib.request.urlopen(url, timeout=120) as resp:  # noqa: S310
                data = resp.read()
        except Exception as exc:
            raise BuildError(f"取得に失敗しました: {url}（{exc}）") from exc
        if not data:
            raise BuildError(f"取得結果が空でした: {url}")
        dest.write_bytes(data)
        fetched.append(name)
    return fetched


def check_force(out_root, planned_keys, force):
    if out_root.resolve() in (Path("/").resolve(), Path.home().resolve()):
        raise BuildError(f"出力先として不適切なフォルダです: {out_root}")
    if not out_root.is_dir():
        return
    existing = {str(p.relative_to(out_root)) for p in out_root.rglob("*") if p.is_file()}
    foreign = sorted(existing - set(planned_keys))
    if foreign and not force:
        raise BuildError(
            f"出力先 {out_root} に生成物以外のファイルがあります（{len(foreign)} 件）: "
            f"{foreign[:5]}。--force を付けない場合は、出力先を空にするか別のフォルダを指定してください。")


def write_plan(out_root, plan):
    for rel, content in plan.items():
        dest = out_root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8", newline="\n")


def main(argv=None):
    tool_dir = Path(__file__).resolve().parent
    default_out_base = tool_dir.parent
    parser = argparse.ArgumentParser(
        description="文字コード リファレンス（HTML）とスキルを一次情報から再生成します。")
    parser.add_argument("--source-dir", required=True,
                        help="一次情報のファイルを置いたフォルダ（indexes.json ほか）")
    parser.add_argument("--fetch", action="store_true",
                        help="不足する一次情報ファイルを FETCH_URLS の正本 URL から取得します")
    parser.add_argument("--out-html", default=None,
                        help="HTML リファレンスの出力先（省略時はこの道具の親フォルダの encoding-reference/）")
    parser.add_argument("--out-skill", default=None,
                        help="スキルの出力先（省略時はこの道具の親フォルダの encoding-skill/）")
    parser.add_argument("--date", default=None, help="生成日 YYYY-MM-DD（省略時は実行日）")
    parser.add_argument("--stats-out", default=None,
                        help="統計を JSON で書き出すパス（省略時は標準出力のみ）")
    parser.add_argument("--force", action="store_true",
                        help="出力先に生成物以外のファイルがあっても上書きを続けます")
    args = parser.parse_args(argv)
    date = args.date or datetime.date.today().isoformat()
    src = Path(args.source_dir)
    ref_root = Path(args.out_html) if args.out_html else default_out_base / "encoding-reference"
    skill_root = Path(args.out_skill) if args.out_skill else default_out_base / "encoding-skill"
    try:
        if src.resolve() in (ref_root.resolve(), skill_root.resolve()):
            raise BuildError("出力先と入力フォルダを同じにできません")
        fetched = fetch_missing(src) if args.fetch else []
        missing = [n for n in REQUIRED_FILES if not (src / n).is_file()]
        if missing:
            raise BuildError(
                f"入力フォルダに必要なファイルがありません: {missing}。"
                "--fetch を付けるか、正本 URL から取得して配置してください。")
        encs_data = collect_items(src)
        ref_plan, skill_plan = build_plans(encs_data, date)
        check_force(ref_root, ref_plan.keys(), args.force)
        check_force(skill_root, skill_plan.keys(), args.force)
        write_plan(ref_root, ref_plan)
        write_plan(skill_root, skill_plan)
        checks = verify(ref_root, skill_root, encs_data, src, date)
    except BuildError as exc:
        print(f"エラー: {exc}", file=sys.stderr)
        return 1
    grand = sum(d["total"] for d in encs_data.values())
    print(f"生成日: {date} / 合計 {grand} 項目を生成しました")
    for enc in ENCS:
        d = encs_data[enc["id"]]
        seg = "、".join(f"{CATS[c]['name']} {len(d['by_cat'][c])}" for c in enc["cats"])
        print(f"  {enc['name']}: {d['total']} 項目（{seg}）")
    if fetched:
        print(f"取得したファイル: {', '.join(fetched)}")
    n_fail = 0
    for ch in checks:
        mark = "PASS" if ch["ok"] else "FAIL"
        if not ch["ok"]:
            n_fail += 1
        detail = f" — {ch['detail']}" if ch["detail"] else ""
        print(f"[{mark}] {ch['name']}{detail}")
    all_ok = n_fail == 0
    print("検証結果: " + ("PASS（すべて一致）" if all_ok else f"FAIL（{n_fail} 件の不一致）"))
    if args.stats_out:
        stats = {
            "date": date,
            "total": grand,
            "encodings": {
                eid: {
                    "total": d["total"],
                    "categories": {c: len(d["by_cat"][c]) for c in d["by_cat"]},
                    "extra": {k: v for k, v in d["stats"].items()
                              if k not in d["by_cat"]},
                } for eid, d in encs_data.items()
            },
            "checks": checks,
            "ok": all_ok,
        }
        Path(args.stats_out).write_text(
            json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())











