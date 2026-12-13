#!/usr/bin/env python3
"""Build the Muse Gadget HTML reference + skill from the official SDK.

Muse Gadget SDK (https://github.com/facebookincubator/muse-gadget-sdk),
Apache-2.0.  One run regenerates both deliverables:

  gadget-reference/  static HTML, one page per item
  gadget-skill/      SKILL.md + skill.yaml + reference/ (Markdown)

Input and output locations are command-line arguments; no local path is
fixed in this script.

  --source-dir DIR   SDK clone root (contains protocols/ and linux/)
  --source-zip ZIP   SDK zip (protocols/ is located inside it)
  --out-html DIR     reference output (default: ../gadget-reference)
  --out-skill DIR    skill output (default: ../gadget-skill)
  --date YYYY-MM-DD  generation date shown in outputs (default: today)
  --stats-out PATH   write statistics JSON (default: stdout only)
  --force            keep going even if an output folder holds files
                     that this tool did not generate

Itemisation rules (mechanical; see gadget-tools/README.md):
  * protocols/*.md and linux/README.md: one item per level-2/3 heading,
    plus one item for the part before the first such heading.
  * protocols/mgcommands.h: one item per section of the leading
    protocol comment, one per MG_ENUM type, one per MG_* #define
    (the MG_ENUM macro definition itself is excluded).
  * linux/src/musegadget/**/*.py: one item per module file; the item
    lists public top-level classes, functions and constants with
    their docstrings (or the comment above them).
  * linux/src/musegadget/data/guide.md: one item (whole file).

Excluded on purpose: android/, esp32/, ios/, zephyr/, xplat/,
web-flasher/, avatar_pixel/, skills/ (device skills),
protocols/test-vectors/, linux/tests/, linux/examples/, linux/docs/,
linux/wakeword/ and the SDK root documents other than the licence.
"""
import ast
import collections
import datetime
import html
import json
import os
import pathlib
import re
import shutil
import sys
import tempfile
import urllib.parse
import zipfile

TOOL_DIR = pathlib.Path(__file__).resolve().parent
SDK_URL = "https://github.com/facebookincubator/muse-gadget-sdk"
SDK_LICENSE_URL = "http://www.apache.org/licenses/LICENSE-2.0"

CATEGORIES = [
    ("overview", "プロトコル概要", "protocols/README.md"),
    ("device", "デバイスの自己記述", "protocols/DEVICE.md"),
    ("error-report", "クラッシュ報告", "protocols/ERROR_REPORT.md"),
    ("mirror", "ケーブルミラー", "protocols/MIRROR.md"),
    ("pixel-avatar", "ピクセルアバター", "protocols/PIXEL_AVATAR.md"),
    ("ui", "UI ストリーミング", "protocols/UI.md"),
    ("video", "ビデオストリーミング", "protocols/VIDEO.md"),
    ("ble-commands", "BLE コマンド (mgcommands.h)", "protocols/mgcommands.h"),
    ("linux-guide", "Linux SDK ガイド", "linux/README.md"),
    ("linux-sdk", "Linux SDK 実装モジュール", "linux/src/musegadget/"),
]
CAT_LABEL = dict((c[0], c[1]) for c in CATEGORIES)
CAT_SOURCE = dict((c[0], c[2]) for c in CATEGORIES)

CREDIT_MD = (
    "出典: Muse Gadget SDK https://github.com/facebookincubator/muse-gadget-sdk "
    "(protocols/ のプロトコル文書と linux/ の Python 実装)。"
    "ライセンスは Apache-2.0 http://www.apache.org/licenses/LICENSE-2.0 です。"
    "著作権表示は各ファイル冒頭の Copyright (c) Meta Platforms, Inc. and "
    "affiliates. によります (protocols/PIXEL_AVATAR.md には冒頭表示がありません)。"
)
CREDIT_HTML = (
    '出典: <a href="https://github.com/facebookincubator/muse-gadget-sdk">'
    "Muse Gadget SDK</a> (protocols/ のプロトコル文書と linux/ の Python 実装)。"
    "このリファレンスは SDK を再構成したもので、意味は SDK によります。"
    'ライセンスは <a href="http://www.apache.org/licenses/LICENSE-2.0">Apache-2.0</a> です。'
    "著作権表示は各ファイル冒頭の Copyright (c) Meta Platforms, Inc. and "
    "affiliates. によります (protocols/PIXEL_AVATAR.md には冒頭表示がありません)。"
)
GENERATED = None  # YYYY-MM-DD, set in main()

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


def slugify(text):
    t = text.strip().lower()
    t = re.sub(r"[`\[\](){}]", "", t)
    t = re.sub(r"[^a-z0-9]+", "-", t)
    return t.strip("-") or "item"


class SlugRegistry(object):
    def __init__(self):
        self.used = set()

    def unique(self, base):
        slug = base
        n = 2
        while slug in self.used:
            slug = "%s-%d" % (base, n)
            n += 1
        self.used.add(slug)
        return slug


def plain_title(raw):
    t = raw.strip()
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = t.replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", t).strip()


def esc(s):
    return html.escape(s, quote=False)


def esc_attr(s):
    return html.escape(str(s), quote=True)


class LinkResolver(object):
    """Maps SDK-internal Markdown links to generated item pages."""

    def __init__(self):
        self.top = {}     # sdk doc path -> preamble item slug
        self.anchor = {}  # (sdk doc path, anchor slug) -> item slug

    def register(self, doc_path, heading, slug, is_top=False):
        if is_top:
            self.top[doc_path] = slug
        key = (doc_path, slugify(heading))
        self.anchor.setdefault(key, slug)

    def resolve(self, current_doc, href):
        """Return a site-relative href ('../item/x.html') or None."""
        href = href.strip()
        if not href:
            return None
        if href.startswith(("http://", "https://", "mailto:")):
            return href
        if href.startswith("#"):
            slug = self.anchor.get((current_doc, slugify(urllib.parse.unquote(href[1:]))))
            return ("../item/%s.html" % slug) if slug else None
        path_part, _, frag = href.partition("#")
        path_part = urllib.parse.unquote(path_part)
        base = pathlib.PurePosixPath(current_doc).parent
        target = str((base / path_part).as_posix())
        parts = []
        for seg in target.split("/"):
            if seg == "..":
                if parts:
                    parts.pop()
            elif seg in ("", "."):
                continue
            else:
                parts.append(seg)
        target = "/".join(parts)
        if frag:
            slug = self.anchor.get((target, slugify(urllib.parse.unquote(frag))))
            if slug:
                return "../item/%s.html" % slug
        slug = self.top.get(target)
        return ("../item/%s.html" % slug) if slug else None


def _emphasis(escaped_text):
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped_text)
    t = re.sub(r"~~([^~]+)~~", r"<del>\1</del>", t)
    t = re.sub(r"(^|\W)\*([^*\n]+)\*(?=$|\W)", r"\1<em>\2</em>", t)
    return t


_LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(\s*([^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")


def md_inline(text, resolver, current_doc):
    out = []
    pos = 0
    for m in re.finditer(r"``[^`]*``|`[^`]*`", text):
        out.append(_inline_segment(text[pos:m.start()], resolver, current_doc))
        code = m.group(0)[2:-2] if m.group(0).startswith("``") else m.group(0)[1:-1]
        out.append("<code>%s</code>" % esc(code))
        pos = m.end()
    out.append(_inline_segment(text[pos:], resolver, current_doc))
    return "".join(out)


def _inline_segment(text, resolver, current_doc):
    out = []
    pos = 0
    for m in _LINK_RE.finditer(text):
        out.append(_emphasis(esc(text[pos:m.start()])))
        bang, label, href = m.group(1), m.group(2), m.group(3)
        resolved = resolver.resolve(current_doc, href) if resolver else None
        if bang == "!":
            if resolved and resolved.startswith(("http://", "https://")):
                out.append('<img src="%s" alt="%s" loading="lazy">' % (esc_attr(resolved), esc_attr(label)))
            else:
                out.append(_emphasis(esc(label)))
        elif resolved:
            out.append('<a href="%s">%s</a>' % (esc_attr(resolved), _emphasis(esc(label))))
        else:
            out.append(_emphasis(esc(label)))
        pos = m.end()
    out.append(_emphasis(esc(text[pos:])))
    return "".join(out)


def md_delink(text, current_doc, resolver):
    """Markdown for the skill: keep external links, drop internal ones."""
    def repl(m):
        bang, label, href = m.group(1), m.group(2), m.group(3)
        if bang == "!":
            return label
        if href.startswith(("http://", "https://", "mailto:")):
            return m.group(0)
        return label
    codes = []
    def stash(m):
        codes.append(m.group(0))
        return "\x00%d\x00" % (len(codes) - 1)
    text = re.sub(r"``[^`]*``|`[^`]*`", stash, text)
    text = _LINK_RE.sub(repl, text)
    for i, c in enumerate(codes):
        text = text.replace("\x00%d\x00" % i, c)
    return text


def strip_leading_html_comment(lines):
    i = 0
    while i < len(lines) and lines[i].strip() == "":
        i += 1
    if i < len(lines) and lines[i].lstrip().startswith("<!--"):
        j = i
        while j < len(lines) and "-->" not in lines[j]:
            j += 1
        return lines[j + 1:]
    return lines


def md_block(text, resolver, current_doc):
    lines = text.splitlines()
    lines = strip_leading_html_comment(lines)
    out = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()
        if stripped == "":
            i += 1
            continue
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            j = i + 1
            buf = []
            while j < n and not lines[j].strip().startswith("```"):
                buf.append(lines[j])
                j += 1
            out.append('<pre><code class="language-%s">%s</code></pre>'
                       % (esc_attr(lang), esc("\n".join(buf))))
            i = j + 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", stripped)
        if m:
            level = min(len(m.group(1)) + 1, 4)
            out.append("<h%d>%s</h%d>" % (level, md_inline(plain_title(m.group(2)), resolver, current_doc), level))
            i += 1
            continue
        if re.match(r"^([-*_]\s*){3,}$", stripped):
            out.append("<hr>")
            i += 1
            continue
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", lines[i + 1]) and "-" in lines[i + 1]:
            header = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            thead = "".join("<th>%s</th>" % md_inline(c, resolver, current_doc) for c in header)
            body = ""
            for row in rows:
                row = (row + [""] * len(header))[:len(header)]
                body += "<tr>%s</tr>" % "".join("<td>%s</td>" % md_inline(c, resolver, current_doc) for c in row)
            out.append("<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % (thead, body))
            continue
        if stripped.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote><p>%s</p></blockquote>" % md_inline(" ".join(buf), resolver, current_doc))
            continue
        if re.match(r"^\s*([-*+]|\d+[.)])\s+", line):
            ordered = bool(re.match(r"^\s*\d+[.)]\s+", line))
            items = []
            while i < n and re.match(r"^\s*([-*+]|\d+[.)])\s+", lines[i]):
                item = re.sub(r"^\s*([-*+]|\d+[.)])\s+", "", lines[i]).strip()
                i += 1
                while i < n and lines[i].strip() and re.match(r"^\s{2,}\S", lines[i]) \
                        and not re.match(r"^\s*([-*+]|\d+[.)])\s+", lines[i]):
                    item += " " + lines[i].strip()
                    i += 1
                items.append("<li>%s</li>" % md_inline(item, resolver, current_doc))
            tag = "ol" if ordered else "ul"
            out.append("<%s>%s</%s>" % (tag, "".join(items), tag))
            continue
        buf = [stripped]
        i += 1
        while i < n and lines[i].strip() != "" \
                and not lines[i].strip().startswith(("```", "#", ">", "|")) \
                and not re.match(r"^\s*([-*+]|\d+[.)])\s+", lines[i]) \
                and not re.match(r"^#{1,6}\s", lines[i].strip()):
            buf.append(lines[i].strip())
            i += 1
        out.append("<p>%s</p>" % md_inline(" ".join(buf), resolver, current_doc))
    return "\n".join(out)


def new_item(registry, slug_base, title, category, source, kind, syntax, body):
    return {
        "slug": registry.unique(slug_base),
        "title": title,
        "category": category,
        "source": source,
        "kind": kind,
        "syntax": syntax,
        "body": body,
        "enumerators": [],
        "symbols": [],
    }


def extract_md_doc(sdk_root, rel_path, category, prefix, registry, resolver, items, whole_file=False):
    text = (sdk_root / rel_path).read_text(encoding="utf-8", errors="ignore")
    lines = strip_leading_html_comment(text.splitlines())
    h1_title = prefix
    for line in lines:
        m = re.match(r"^#\s+(.*)$", line.strip())
        if m:
            h1_title = plain_title(m.group(1))
            break
    starts = []  # (line index, title) for h2/h3
    if not whole_file:
        in_fence = False
        for idx, line in enumerate(lines):
            s = line.strip()
            if s.startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            m = re.match(r"^#{2,3}\s+(.*)$", s)
            if m:
                starts.append((idx, plain_title(m.group(1))))
    records = []
    if whole_file or not starts:
        body_lines = [ln for ln in lines if not re.match(r"^#\s+", ln.strip())]
        records.append((h1_title, body_lines, True))
    else:
        first = starts[0][0]
        preamble = [ln for ln in lines[:first] if not re.match(r"^#\s+", ln.strip())]
        records.append((h1_title, preamble, True))
        for k, (idx, title) in enumerate(starts):
            end = starts[k + 1][0] if k + 1 < len(starts) else len(lines)
            records.append((title, lines[idx + 1:end], False))
    for title, body_lines, is_top in records:
        body = "\n".join(body_lines).strip()
        if is_top:
            slug_base = "%s__top" % prefix
        else:
            slug_base = "%s__%s" % (prefix, slugify(title))
        item = new_item(registry, slug_base, title, category, rel_path, "md", title, body)
        resolver.register(rel_path, title, item["slug"], is_top=is_top)
        items.append(item)
    return h1_title


def preceding_comment(lines, idx, marker):
    """Contiguous comment lines immediately above lines[idx] (0-based idx of target)."""
    buf = []
    j = idx - 1
    while j >= 0:
        s = lines[j].lstrip()
        if s.startswith(marker):
            buf.append(s[len(marker):].lstrip())
            j -= 1
        else:
            break
    buf.reverse()
    return "\n".join(buf).strip()


def _header_comment_sections(lines):
    """Split the big protocol comment in mgcommands.h into (pos, title, body)."""
    start = None
    for i, ln in enumerate(lines):
        if "musegadgets BLE Protocol" in ln:
            start = i
            while start > 0 and lines[start].strip() != "/*":
                start -= 1
            break
    if start is None or start < 0:
        return []
    end = None
    for j in range(start + 1, len(lines)):
        if lines[j].strip() == "*/":
            end = j
            break
    if end is None:
        return []
    inner = []  # (file lineno, text without leading '*')
    for j in range(start + 1, end):
        raw = lines[j]
        s = raw.strip()
        if s.startswith("*"):
            s = s[1:]
            if s.startswith(" "):
                s = s[1:]
        inner.append((j + 1, s))
    # Banners are: ==== line, title line, ==== line, then body lines
    # until the next banner's opening ==== line.
    sections = []
    k = 0
    while k < len(inner):
        if re.match(r"^={5,}$", inner[k][1].strip()):
            t = k + 1
            while t < len(inner) and inner[t][1].strip() == "":
                t += 1
            close = t + 1
            while close < len(inner) and inner[close][1].strip() == "":
                close += 1
            if t >= len(inner) or close >= len(inner) \
                    or not re.match(r"^={5,}$", inner[close][1].strip()):
                k += 1
                continue
            title = inner[t][1].strip()
            body = []
            k = close + 1
            while k < len(inner) and not re.match(r"^={5,}$", inner[k][1].strip()):
                body.append(inner[k][1])
                k += 1
            sections.append((inner[t][0], title, body))
        else:
            k += 1
    out = []
    for pos, title, body in sections:
        if title.rstrip().endswith("Protocol Overview") or title == "Protocol Overview":
            for sub_pos, sub_title, sub_body in _split_protocol_overview(body, pos):
                out.append((sub_pos, sub_title, sub_body))
        else:
            out.append((pos, title, body))
    return out


def _split_protocol_overview(body, base_pos):
    """Subsections are base-indent lines ending with 'Title:' (possibly wrapped)."""
    subs = []  # (index in body, title)
    i = 0
    while i < len(body):
        line = body[i]
        if line and not line.startswith((" ", "\t")) and re.match(r"^[A-Z]", line) \
                and "." not in line:
            cand = [line.strip()]
            j = i
            while not cand[-1].endswith(":") and j + 1 < len(body) \
                    and body[j + 1] and not body[j + 1].startswith((" ", "\t")) \
                    and len(" ".join(cand)) <= 100:
                j += 1
                cand.append(body[j].strip())
            title = " ".join(cand)
            if title.endswith(":") and len(title) <= 140 and "  " not in title:
                subs.append((i, title[:-1].strip()))
                i = j + 1
                continue
        i += 1
    if not subs:
        return [(base_pos, "Protocol Overview", body)]
    out = []
    first = subs[0][0]
    out.append((base_pos, "Protocol Overview", body[:first]))
    for k, (idx, title) in enumerate(subs):
        end = subs[k + 1][0] if k + 1 < len(subs) else len(body)
        out.append((base_pos + idx, title, body[idx:end]))
    return out


def extract_mgcommands(sdk_root, registry, resolver, items):
    rel = "protocols/mgcommands.h"
    lines = (sdk_root / rel).read_text(encoding="utf-8", errors="ignore").splitlines()
    found = []  # (pos, item)
    for pos, title, body_lines in _header_comment_sections(lines):
        body = "\n".join(body_lines).strip()
        item = new_item(registry, "ble-commands__header-%s" % slugify(title),
                        title, "ble-commands", rel, "header", title, body)
        found.append((pos, item))
    i = 0
    while i < len(lines):
        m = re.match(r"^#define\s+(MG_[A-Z0-9_]+)\b\s*(.*)$", lines[i])
        if m and m.group(1) != "MG_ENUM":
            name = m.group(1)
            parts = [m.group(2)]
            j = i
            while parts[-1].rstrip().endswith("\\") and j + 1 < len(lines):
                parts[-1] = parts[-1].rstrip()[:-1].rstrip()
                j += 1
                parts.append(lines[j].strip())
            value = re.sub(r"\s+", " ", " ".join(parts)).strip()
            comment = preceding_comment(lines, i, "//")
            item = new_item(registry, "ble-commands__%s" % name, name,
                            "ble-commands", rel, "define",
                            "#define %s %s" % (name, value), comment)
            found.append((i + 1, item))
            i = j + 1
            continue
        m = re.match(r"^MG_ENUM\(\s*(\w+)\s*,\s*(\w+)\s*\)\s*\{\s*$", lines[i])
        if m:
            start = i
            j = i + 1
            while j < len(lines) and lines[j].strip() != "};":
                j += 1
            code = "\n".join(lines[start:j + 1])
            comment = preceding_comment(lines, start, "//")
            item = new_item(registry, "ble-commands__%s" % m.group(2), m.group(2),
                            "ble-commands", rel, "enum",
                            "MG_ENUM(%s, %s)" % (m.group(1), m.group(2)), comment)
            item["syntax"] = code
            pending = []
            for ln in lines[start + 1:j]:
                s = ln.strip()
                if s.startswith("//"):
                    pending.append(s[2:].lstrip())
                    continue
                mm = re.match(r"^(\w+)\s*(?:=\s*([^,]+?))?\s*,\s*(//.*)?$", s)
                if mm:
                    desc = " ".join(pending + ([mm.group(3)[2:].lstrip()] if mm.group(3) else [])).strip()
                    item["enumerators"].append({
                        "name": mm.group(1),
                        "value": (mm.group(2) or "").strip(),
                        "desc": desc,
                    })
                    pending = []
            found.append((start + 1, item))
            i = j + 1
            continue
        i += 1
    found.sort(key=lambda t: t[0])
    for _, item in found:
        items.append(item)
    if found:
        resolver.register(rel, "mgcommands.h", found[0][1]["slug"], is_top=True)
    return found


def _py_preceding_comment(lines, lineno):
    buf = []
    j = lineno - 2  # 0-based index of line above (lineno is 1-based)
    while j >= 0 and lines[j].lstrip().startswith("#"):
        text = lines[j].lstrip()[1:]
        if text.startswith(" "):
            text = text[1:]
        buf.append(text)
        j -= 1
    buf.reverse()
    return "\n".join(buf).strip()


def extract_linux_modules(sdk_root, registry, items):
    src = sdk_root / "linux" / "src" / "musegadget"
    files = sorted(src.rglob("*.py"))
    for path in files:
        rel = "linux/src/musegadget/" + path.relative_to(src).as_posix()
        parts = list(path.relative_to(src).with_suffix("").parts)
        if parts and parts[-1] == "__init__":
            parts = parts[:-1]
        dotted = ".".join(["musegadget"] + parts)
        slug_base = "__".join(["musegadget"] + parts)
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        try:
            tree = ast.parse(text)
        except SyntaxError:
            tree = None
        doc = ast.get_docstring(tree) if tree is not None else None
        item = new_item(registry, slug_base, dotted, "linux-sdk", rel,
                        "module", dotted, doc or "")
        if tree is not None:
            for node in tree.body:
                if isinstance(node, ast.ClassDef) and not node.name.startswith("_"):
                    bases = ", ".join(ast.unparse(b) for b in node.bases)
                    sig = "class %s(%s)" % (node.name, bases) if bases else "class %s" % node.name
                    desc = ast.get_docstring(node) or _py_preceding_comment(lines, node.lineno)
                    item["symbols"].append({"kind": "クラス", "name": node.name,
                                            "signature": sig, "desc": desc})
                elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) \
                        and not node.name.startswith("_"):
                    sig = "%s%s" % (node.name, ast.unparse(node.args))
                    if node.returns is not None:
                        sig += " -> " + ast.unparse(node.returns)
                    kind = "非同期関数" if isinstance(node, ast.AsyncFunctionDef) else "関数"
                    desc = ast.get_docstring(node) or _py_preceding_comment(lines, node.lineno)
                    item["symbols"].append({"kind": kind, "name": node.name,
                                            "signature": sig, "desc": desc})
                elif isinstance(node, (ast.Assign, ast.AnnAssign)):
                    targets = []
                    if isinstance(node, ast.Assign):
                        targets = [t.id for t in node.targets if isinstance(t, ast.Name)]
                        value = node.value
                    elif isinstance(node.target, ast.Name):
                        targets = [node.target.id]
                        value = node.value
                    for name in targets:
                        if not name.startswith("_"):
                            val = re.sub(r"\s+", " ", ast.unparse(value)).strip() if value is not None else ""
                            if len(val) > 160:
                                val = val[:157] + "..."
                            desc = _py_preceding_comment(lines, node.lineno)
                            item["symbols"].append({"kind": "定数", "name": name,
                                                    "signature": "%s = %s" % (name, val),
                                                    "desc": desc})
        items.append(item)
    return files


def bucket_of(title):
    t = title.lstrip("\\!").strip()
    if not t:
        return "その他"
    c = t[0].upper()
    if "A" <= c <= "Z":
        return c
    if c.isdigit():
        return "0-9"
    return "その他"


def page_head(title, prefix):
    return (
        "<!DOCTYPE html>\n<html lang=\"ja\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "<title>%s | Muse Gadget リファレンス</title>\n"
        "<link rel=\"stylesheet\" href=\"%sassets/style.css\">\n"
        "<script src=\"%sassets/search.js\" defer></script>\n</head>\n<body>\n<div class=\"wrap\">\n"
        % (esc(title), prefix, prefix)
    )


def page_footer(prefix):
    return (
        "<footer>\n<p>%s</p>\n"
        "<p>出典: <a href=\"%s\">%s</a> ／ 生成日: %s</p>\n</footer>\n</div>\n</body>\n</html>\n"
        % (CREDIT_HTML, SDK_URL, SDK_URL, GENERATED)
    )


def write_text(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def render_item_html(item, prev_item, next_item, same_source, resolver):
    cat = item["category"]
    label = CAT_LABEL[cat]
    parts = [page_head(item["title"], "../")]
    parts.append(
        "<header class=\"top\">\n<div class=\"crumbs\">"
        "<a href=\"../index.html\">Muse Gadget リファレンス</a> ／ "
        "<a href=\"../all-items.html\">索引</a> ／ "
        "<a href=\"../category/%s.html\">%s</a> ／ %s</div>\n</header>\n"
        % (cat, esc(label), esc(item["title"]))
    )
    parts.append("<h1>%s <span class=\"tag\">[%s]</span></h1>\n" % (esc(item["title"]), esc(label)))
    parts.append(
        "<div class=\"meta\"><strong>分類:</strong> %s<br>\n"
        "<strong>出典ファイル:</strong> <code>%s</code></div>\n"
        % (esc(label), esc(item["source"]))
    )
    parts.append("<h2>書式</h2>\n")
    if item["kind"] == "enum":
        parts.append("<pre><code>%s</code></pre>\n" % esc(item["syntax"]))
    elif item["kind"] == "define":
        parts.append("<div class=\"syntax\">%s</div>\n" % esc(item["syntax"]))
    else:
        parts.append("<div class=\"syntax\">%s</div>\n" % esc(item["syntax"]))
    parts.append("<h2>説明</h2>\n")
    if item["body"].strip():
        parts.append(md_block(item["body"], resolver, item["source"]) + "\n")
    else:
        parts.append("<p class=\"none-note\">この項目に、付随する説明コメントや docstring は出典ファイルにありません。定義そのものが意味の根拠です。</p>\n")
    if item["kind"] == "enum":
        parts.append("<h2>値の一覧</h2>\n")
        if item["enumerators"]:
            rows = ""
            for e in item["enumerators"]:
                rows += "<tr><td><code>%s</code></td><td><code>%s</code></td><td>%s</td></tr>\n" % (
                    esc(e["name"]), esc(e["value"] or "―"), md_block(e["desc"], resolver, item["source"]) if e["desc"] else "")
            parts.append("<table><thead><tr><th>名前</th><th>値</th><th>出典コメント</th></tr></thead><tbody>%s</tbody></table>\n" % rows)
        else:
            parts.append("<p class=\"none-note\">列挙子の表は出典コメントからは抽出できませんでした。</p>\n")
    if item["kind"] == "module":
        parts.append("<h2>公開シンボル</h2>\n")
        if item["symbols"]:
            rows = ""
            for s in item["symbols"]:
                desc = md_block(s["desc"], resolver, item["source"]) if s["desc"] else "<span class=\"none-note\">docstring・直前のコメントはありません。</span>"
                rows += "<tr><td>%s</td><td><code>%s</code></td><td><code>%s</code></td><td>%s</td></tr>\n" % (
                    esc(s["kind"]), esc(s["name"]), esc(s["signature"]), desc)
            parts.append("<table><thead><tr><th>区分</th><th>名前</th><th>シグネチャ・値</th><th>説明 (docstring または直前のコメント)</th></tr></thead><tbody>%s</tbody></table>\n" % rows)
        else:
            parts.append("<p class=\"none-note\">公開 (先頭が _ でない) トップレベルシンボルはありません。</p>\n")
    parts.append("<h2>関連項目</h2>\n<ul>\n")
    parts.append("<li><a href=\"../category/%s.html\">分類ページ: %s</a></li>\n" % (cat, esc(label)))
    for other in same_source:
        if other["slug"] != item["slug"]:
            parts.append("<li><a href=\"../item/%s.html\">%s</a> <span class=\"count\">(%s)</span></li>\n"
                         % (other["slug"], esc(other["title"]), esc(other["source"])))
    parts.append("</ul>\n")
    nav = ""
    if prev_item is not None:
        nav += "<span><a href=\"../item/%s.html\">≪ 前: %s</a></span>" % (prev_item["slug"], esc(prev_item["title"]))
    if next_item is not None:
        nav += "<span><a href=\"../item/%s.html\">次: %s ≫</a></span>" % (next_item["slug"], esc(next_item["title"]))
    if nav:
        parts.append("<div class=\"prevnext\">%s</div>\n" % nav)
    parts.append(page_footer("../"))
    return "".join(parts)


def search_text(item):
    return re.sub(r"\s+", " ", "%s %s %s %s" % (
        item["title"], item["source"], CAT_LABEL[item["category"]], item["slug"])).strip()


def render_index_html(by_cat, total):
    parts = [page_head("Muse Gadget リファレンス", "")]
    parts.append("<header class=\"top\">\n<div class=\"crumbs\">Muse Gadget リファレンス</div>\n</header>\n")
    parts.append("<h1>Muse Gadget リファレンス</h1>\n")
    parts.append(
        "<p>Muse Gadget SDK のプロトコル文書 (protocols/) と Linux Device SDK の "
        "Python 実装 (linux/) を、項目ごとにまとめたリファレンスです。各項目は "
        "「書式／説明」[と「値の一覧」または「公開シンボル」]「関連項目」で構成されます。</p>\n"
    )
    parts.append("<div class=\"credit\"><strong>出典とクレジット:</strong> %s"
                 "<p>仕様の最新版・正本は SDK リポジトリ <a href=\"%s\">%s</a> です。"
                 "このページはその protocols/ と linux/ を取得し、再構成したものです。"
                 "SDK に無い仕様は補っていません。</p></div>\n" % (CREDIT_HTML, SDK_URL, SDK_URL))
    parts.append("<p>取り込み範囲: <strong data-total-count=\"%d\">%d 項目</strong>（下記 %d 分類）。"
                 "生成日: %s。</p>\n" % (total, total, len(CATEGORIES), GENERATED))
    parts.append("<h2>分類一覧</h2>\n<ul class=\"item-list\">\n")
    for cat_id, label, src in CATEGORIES:
        n = len(by_cat.get(cat_id, []))
        parts.append("<li data-category-count=\"%s:%d\"><a href=\"category/%s.html\">%s</a> "
                     "<span class=\"count\">(%d 項目) — %s</span></li>\n" % (cat_id, n, cat_id, esc(label), n, esc(src)))
    parts.append("</ul>\n")
    parts.append("<p><a href=\"all-items.html\"><strong>索引（全項目・アルファベット順）へ</strong></a> — 項目名から探す場合はこちら。</p>\n")
    parts.append(
        "<h2>このリファレンスの見方</h2>\n<ul>"
        "<li><strong>書式</strong>: 項目の見出し (Markdown 文書) / <code>MG_ENUM</code>・<code>#define</code> の定義 (mgcommands.h) / モジュール名 (Linux SDK) です。</li>"
        "<li><strong>説明</strong>: 出典ファイルの本文・コメント・docstring をそのまま載せています。意味の補足は加えていません。</li>"
        "<li><strong>値の一覧</strong>: enum の列挙子と値、直前の出典コメントの機械的な一覧です。</li>"
        "<li><strong>公開シンボル</strong>: Python モジュールの公開トップレベル定義の一覧です。説明は docstring、無ければ直前のコメントです。</li>"
        "<li><strong>関連項目</strong>: 同じ出典ファイルの項目と、分類ページへのリンクです。本文中の SDK 内リンクは、対応する項目ページへ付け替えています。</li></ul>\n"
    )
    parts.append(
        "<h2>取り込み範囲と除外範囲</h2>\n"
        "<p>取り込んだのは protocols/ の Markdown 文書 7 件と mgcommands.h、"
        "linux/README.md と linux/src/musegadget/data/guide.md、"
        "linux/src/musegadget 配下の Python モジュールです。"
        "取り込んでいないのは android/、esp32/、ios/、zephyr/、xplat/、"
        "web-flasher/、avatar_pixel/、skills/ のデバイススキル、"
        "protocols/test-vectors/、linux/tests/、linux/examples/、linux/docs/、"
        "linux/wakeword/ と SDK ルートの文書です。除外範囲の詳細はこの一式の README.md を参照してください。</p>\n"
    )
    parts.append(page_footer(""))
    return "".join(parts)


def render_category_html(cat_id, cat_items):
    label = CAT_LABEL[cat_id]
    parts = [page_head(label, "../")]
    parts.append(
        "<header class=\"top\">\n<div class=\"crumbs\"><a href=\"../index.html\">Muse Gadget リファレンス</a> ／ "
        "<a href=\"../all-items.html\">索引</a> ／ %s</div>\n</header>\n" % esc(label))
    parts.append("<h1>%s <span class=\"count\">(%d 項目)</span></h1>\n" % (esc(label), len(cat_items)))
    parts.append("<p class=\"meta\">出典: <code>%s</code></p>\n" % esc(CAT_SOURCE[cat_id]))
    parts.append("<h2>項目一覧</h2>\n"
                 "<div class=\"searchbox\"><label>このカテゴリ内を絞り込み: "
                 "<input id=\"filter\" type=\"search\" placeholder=\"項目名・出典ファイル名など\"></label></div>\n")
    parts.append("<ul class=\"item-list\">")
    for item in cat_items:
        parts.append("<li data-search=\"%s\"><a href=\"../item/%s.html\">%s</a> "
                     "<span class=\"count\">%s</span></li>"
                     % (esc_attr(search_text(item)), item["slug"], esc(item["title"]), esc(item["source"])))
    parts.append("</ul>\n")
    parts.append(page_footer("../"))
    return "".join(parts)


def render_all_items_html(items):
    buckets = collections.OrderedDict()
    for item in sorted(items, key=lambda it: it["title"].lower()):
        buckets.setdefault(bucket_of(item["title"]), []).append(item)
    order = [c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"] + ["0-9", "その他"]
    letters = "".join('<a href="#bucket-%s">%s</a>' % (b, b) for b in order if b in buckets)
    parts = [page_head("索引（全項目）", "")]
    parts.append("<header class=\"top\">\n<div class=\"crumbs\"><a href=\"index.html\">Muse Gadget リファレンス</a> ／ 索引</div>\n</header>\n")
    parts.append("<h1>索引（全項目）</h1>\n")
    parts.append("<p>%d 項目を、項目名の先頭文字で並べています。</p>\n" % len(items))
    parts.append("<p class=\"letters\">%s</p>\n" % letters)
    parts.append("<div class=\"searchbox\"><label>絞り込み: <input id=\"filter\" type=\"search\" "
                 "placeholder=\"例: mg_command_t、VIDEO、link_client など\"></label></div>\n")
    parts.append("<p class=\"none-note\">絞り込みは、このページの項目名・出典ファイル・分類を対象にします。本文中の文言での検索はブラウザのページ内検索（Ctrl+F）で各項目ページを開いてください。</p>\n")
    for b in order:
        if b not in buckets:
            continue
        parts.append("<h2 data-bucket=\"%s\" id=\"bucket-%s\">%s <span class=\"count\">(%d)</span></h2>\n"
                     % (b, b, b, len(buckets[b])))
        parts.append("<ul class=\"item-list\">")
        for item in buckets[b]:
            parts.append("<li data-bucket=\"%s\" data-search=\"%s\"><a href=\"item/%s.html\">%s</a> "
                         "<span class=\"count\">%s</span></li>"
                         % (b, esc_attr(search_text(item)), item["slug"], esc(item["title"]), esc(CAT_LABEL[item["category"]])))
        parts.append("</ul>\n")
    parts.append(page_footer(""))
    return "".join(parts)


def skill_item_md(item, resolver):
    out = ["## %s\n\n" % item["title"]]
    out.append("<!-- source: %s -->\n<!-- item: %s -->\n\n" % (item["source"], item["slug"]))
    out.append("**分類:** %s\n\n" % CAT_LABEL[item["category"]])
    out.append("### 書式\n\n")
    if item["kind"] == "enum":
        out.append("```c\n%s\n```\n\n" % item["syntax"])
    else:
        out.append("`%s`\n\n" % item["syntax"])
    out.append("### 説明\n\n")
    if item["body"].strip():
        out.append(md_delink(item["body"], item["source"], resolver) + "\n\n")
    else:
        out.append("この項目に、付随する説明コメントや docstring は出典ファイルにありません。定義そのものが意味の根拠です。\n\n")
    if item["kind"] == "enum" and item["enumerators"]:
        out.append("### 値の一覧\n\n")
        out.append("| 名前 | 値 | 出典コメント |\n|---|---|---|\n")
        for e in item["enumerators"]:
            desc = re.sub(r"\s+", " ", e["desc"]).replace("|", "\\|")
            out.append("| `%s` | `%s` | %s |\n" % (e["name"], e["value"] or "―", desc))
        out.append("\n")
    if item["kind"] == "module" and item["symbols"]:
        out.append("### 公開シンボル\n\n")
        for s in item["symbols"]:
            out.append("- `%s` (%s) — `%s`\n" % (s["name"], s["kind"], re.sub(r"\s+", " ", s["signature"])))
            if s["desc"].strip():
                for ln in s["desc"].splitlines():
                    out.append("  %s\n" % ln if ln.strip() else "\n")
            else:
                out.append("  docstring・直前のコメントはありません。\n")
        out.append("\n")
    out.append("<!-- /item: %s -->\n" % item["slug"])
    return "".join(out)


def skill_category_md(cat_id, cat_items, resolver):
    out = ["# %s\n\n" % CAT_LABEL[cat_id]]
    out.append("%s\n\n" % CREDIT_MD)
    out.append("出典ファイル: `%s`（%d 項目）。項目は出典の出現順です。各項目の冒頭に出典ファイルと項目スラッグを示します。生成日: %s。\n\n"
               % (CAT_SOURCE[cat_id], len(cat_items), GENERATED))
    for item in cat_items:
        out.append(skill_item_md(item, resolver))
        out.append("\n")
    return "".join(out)


def skill_index_md(by_cat, total):
    out = ["# Muse Gadget リファレンス索引（スキル同梱版）\n\n"]
    out.append("%s\n\n" % CREDIT_MD)
    out.append("対象: Muse Gadget SDK の protocols/ と linux/ から再構成した全 %d 項目（%s）。生成日: %s。\n\n"
               % (total, "、".join(CAT_LABEL[c] for c, _, _ in CATEGORIES), GENERATED))
    out.append("探し方: 項目名（例 `mg_command_t`、`link.register`、`musegadget.link_client`）でこのファイル内を検索し、"
               "該当項目の「同梱ファイル」と見出しを確認してから、対応する分類ファイルの該当見出しを開いてください。"
               "ファイル名（スラッグ）ではなく本文の見出し（項目名）で検索してください。\n")
    for cat_id, label, src in CATEGORIES:
        cat_items = by_cat.get(cat_id, [])
        out.append("\n## %s (`%s`) — %d 項目 — 同梱ファイル: `%s.md`\n\n" % (label, src, len(cat_items), cat_id))
        for item in cat_items:
            out.append("- `%s` — %s — %s.md （見出し: `## %s`）\n" % (item["title"], item["source"], cat_id, item["title"]))
    return "".join(out)


def skill_main_md(by_cat, total):
    counts = "、".join("%s %d" % (CAT_LABEL[c], len(by_cat.get(c, []))) for c, _, _ in CATEGORIES)
    files = "\n".join("- `reference/%s.md` — %s（%d 項目）" % (c, CAT_LABEL[c], len(by_cat.get(c, [])))
                      for c, _, _ in CATEGORIES)
    catlist = " / ".join("`%s.md`" % c for c, _, _ in CATEGORIES)
    return (
        "---\n"
        "name: gadget-reference\n"
        "description: Muse Gadget SDK（protocols/ プロトコル文書と linux/ Python 実装）のリファレンス。BLE コマンド (mgcommands.h)、デバイス自己記述、エラー報告、ビデオ・UI・ミラー、ピクセルアバター、Linux SDK のセットアップとモジュールを確認するときに使う。\n"
        "---\n\n"
        "# Muse Gadget リファレンス\n\n"
        + CREDIT_MD + "\n\n"
        "このスキルは SDK の protocols/ と linux/ を再構成した全 %d 項目（%s）を同梱しています。仕様の意味は SDK によります。SDK に無い仕様は補っていません。\n\n"
        "## いつ使うか\n\n"
        "- Muse Gadget の BLE プロトコル (コマンド、データ種別、設定パラメータ、エラーコードなど) を確認するとき\n"
        "- ガジェットが自分を Muse にどう伝えるか (link.register、device.guide) を確認するとき\n"
        "- クラッシュ報告 (error report) の形式と送ってはいけない内容を確認するとき\n"
        "- 画面ミラー、ピクセルアバター、UI ストリーミング、ビデオストリーミングのプロトコルを確認するとき\n"
        "- Linux Device SDK のセットアップ手順や、musegadget パッケージのモジュール・公開シンボルを確認するとき\n\n"
        "## 手順\n\n"
        "1. まず `reference/INDEX.md` で項目名を検索する。ファイル名（スラッグ）ではなく、項目名そのもの（例: `mg_command_t`、`musegadget.link_client`）で検索すること。\n"
        "2. 該当項目の分類（同梱ファイル名）を確認し、`reference/<分類>.md` を開く。分類ファイル: %s。\n"
        "3. 分類ファイル内で項目名の見出し（`## 項目名`）を探し、その項目の「書式」「説明」（および、あれば「値の一覧」「公開シンボル」）を読む。項目の冒頭コメントに出典ファイルとスラッグがある。\n"
        "4. 回答するときは、項目名と根拠（出典ファイルと本文の記述）を SDK の記述どおりに示す。項目名と出典ファイルを併記すると確認しやすい。\n\n"
        "## ルール\n\n"
        "- 同梱リファレンスに無い仕様を補わない。推測でコマンド値・列挙子・シグネチャを足さない。\n"
        "- 「値の一覧」の出典コメントと「公開シンボル」の説明は出典からの機械的な抽出であり、意味は各項目の「説明」（出典本文・コメント・docstring）に従う。\n"
        "- 出典に説明コメントや docstring が無い項目は、その旨が書かれている。その場合は例や意味を作らない。\n"
        "- 同梱範囲は protocols/ の文書と mgcommands.h、linux/README.md、linux/src/musegadget/data/guide.md、linux/src/musegadget 配下の Python モジュールです。android/、esp32/、ios/、zephyr/、xplat/、web-flasher/、avatar_pixel/、skills/ のデバイススキル、protocols/test-vectors/、linux/tests/、linux/examples/、linux/docs/、linux/wakeword/ は同梱していません。その場合は、その旨を明示し、正本 https://github.com/facebookincubator/muse-gadget-sdk を参照するよう案内する。\n"
        "- クレジット: 出典は Muse Gadget SDK、ライセンスは Apache-2.0 です。再配布の条件はこの一式の LICENSES.md を参照してください。\n\n"
        "## 同梱ファイル\n\n"
        "- `reference/INDEX.md` — 全項目の索引（項目名・出典ファイル・同梱ファイル）\n"
        "%s\n"
        % (total, counts, catlist, files)
    )


def skill_yaml_text(by_cat, total):
    return (
        "name: gadget-reference\n"
        "description: Muse Gadget SDK（protocols/ プロトコル文書と linux/ Python 実装、全 %d 項目）のリファレンス。BLE コマンド (mgcommands.h)、デバイス自己記述、エラー報告、ビデオ・UI・ミラー、ピクセルアバター、Linux SDK のモジュールとシグネチャを SDK どおりに確認する。\n"
        "activation: Muse Gadget のプロトコルや Linux SDK の仕様を確認するとき\n"
        "trigger: Muse Gadget のプロトコルや Linux SDK の仕様を確認するとき\n" % total
    )


def prepare_output(path, generated_files, generated_dirs, force, label):
    path = pathlib.Path(path)
    if path.exists() and not path.is_dir():
        raise SystemExit("%s: output is not a directory: %s" % (label, path))
    unexpected = []
    if path.is_dir():
        for p in sorted(path.rglob("*")):
            if p.is_dir():
                continue
            rel = p.relative_to(path).as_posix()
            if rel in generated_files:
                continue
            if any(rel == d or rel.startswith(d + "/") for d in generated_dirs):
                continue
            unexpected.append(rel)
    if unexpected and not force:
        raise SystemExit(
            "%s: output folder holds files this tool did not generate (%s). "
            "Re-run with --force, or point --out-* at a clean folder."
            % (label, ", ".join(unexpected[:5])))
    for rel in generated_files:
        p = path / rel
        if p.is_file():
            p.unlink()
    for rel in generated_dirs:
        d = path / rel
        if d.is_dir():
            shutil.rmtree(d)
    path.mkdir(parents=True, exist_ok=True)


def write_reference(out_html, items, by_cat, resolver):
    out_html = pathlib.Path(out_html)
    write_text(out_html / "assets" / "style.css", STYLE_CSS)
    write_text(out_html / "assets" / "search.js", SEARCH_JS)
    write_text(out_html / "index.html", render_index_html(by_cat, len(items)))
    write_text(out_html / "all-items.html", render_all_items_html(items))
    for cat_id, _, _ in CATEGORIES:
        write_text(out_html / "category" / ("%s.html" % cat_id),
                   render_category_html(cat_id, by_cat.get(cat_id, [])))
    by_source = collections.defaultdict(list)
    for it in items:
        by_source[it["source"]].append(it)
    for cat_id, _, _ in CATEGORIES:
        cat_items = by_cat.get(cat_id, [])
        for idx, item in enumerate(cat_items):
            prev_item = cat_items[idx - 1] if idx > 0 else None
            next_item = cat_items[idx + 1] if idx + 1 < len(cat_items) else None
            write_text(out_html / "item" / ("%s.html" % item["slug"]),
                       render_item_html(item, prev_item, next_item,
                                        by_source[item["source"]], resolver))
    total = len(items)
    counts = "、".join("%s %d" % (CAT_LABEL[c], len(by_cat.get(c, []))) for c, _, _ in CATEGORIES)
    write_text(out_html / "README.md",
               "# Muse Gadget リファレンス（人間用 HTML）\n\n"
               "Muse Gadget SDK の protocols/ と linux/ を項目ごとに再構成した静的 HTML リファレンスです。\n\n"
               "- 入口: `index.html`\n"
               "- 全項目索引: `all-items.html`\n"
               "- 項目ページ: `item/`、分類ページ: `category/`、スタイル: `assets/style.css`、`assets/search.js`\n\n"
               + CREDIT_MD + "\n\n"
               "取り込み範囲は %d 項目です（%s。分類ごとの内訳は `index.html` を参照）。\n"
               "仕様の意味は SDK によります。SDK に無い仕様は補っていません。\n"
               "生成日: %s。\n" % (total, counts, GENERATED))


def write_skill(out_skill, items, by_cat, resolver):
    out_skill = pathlib.Path(out_skill)
    write_text(out_skill / "SKILL.md", skill_main_md(by_cat, len(items)))
    write_text(out_skill / "skill.yaml", skill_yaml_text(by_cat, len(items)))
    for cat_id, _, _ in CATEGORIES:
        write_text(out_skill / "reference" / ("%s.md" % cat_id),
                   skill_category_md(cat_id, by_cat.get(cat_id, []), resolver))
    write_text(out_skill / "reference" / "INDEX.md", skill_index_md(by_cat, len(items)))


def verify_outputs(out_html, out_skill, items, by_cat, source_root):
    out_html = pathlib.Path(out_html)
    out_skill = pathlib.Path(out_skill)
    checks = []
    slugs = [it["slug"] for it in items]
    item_files = sorted((out_html / "item").glob("*.html")) if (out_html / "item").is_dir() else []
    checks.append(("item file count == total items (%d)" % len(items),
                   len(item_files) == len(items) and len(set(slugs)) == len(items),
                   "%d files, %d unique slugs" % (len(item_files), len(set(slugs)))))
    index_text = (out_html / "index.html").read_text(encoding="utf-8") if (out_html / "index.html").exists() else ""
    m = re.search(r'data-total-count="(\d+)"', index_text)
    checks.append(("index.html total-count == items",
                   bool(m) and int(m.group(1)) == len(items),
                   m.group(1) if m else "missing"))
    for cat_id, _, _ in CATEGORIES:
        expected = len(by_cat.get(cat_id, []))
        mm = re.search(r'data-category-count="%s:(\d+)"' % re.escape(cat_id), index_text)
        cat_page = out_html / "category" / ("%s.html" % cat_id)
        li_count = 0
        if cat_page.exists():
            li_count = cat_page.read_text(encoding="utf-8").count("data-search=")
        checks.append(("category %s count (index/category page/items)" % cat_id,
                       bool(mm) and int(mm.group(1)) == expected and li_count == expected,
                       "index=%s page=%d expected=%d" % (mm.group(1) if mm else "?", li_count, expected)))
    all_text = (out_html / "all-items.html").read_text(encoding="utf-8") if (out_html / "all-items.html").exists() else ""
    hrefs = re.findall(r'href="item/([^"]+)\.html"', all_text)
    checks.append(("all-items.html lists each item exactly once",
                   sorted(hrefs) == sorted(slugs),
                   "%d hrefs" % len(hrefs)))
    broken = []
    for html_path in sorted(out_html.rglob("*.html")):
        text = html_path.read_text(encoding="utf-8", errors="ignore")
        for href in re.findall(r'href="([^"]+)"', text):
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            path_part, _, frag = href.partition("#")
            if path_part == "":
                if frag and ('id="%s"' % frag) not in text:
                    broken.append("%s -> #%s (missing anchor)" % (html_path.name, frag))
                continue
            target = (html_path.parent / urllib.parse.unquote(path_part)).resolve()
            try:
                inside = str(target).startswith(str(out_html.resolve()))
            except Exception:
                inside = False
            if not inside or not target.exists():
                broken.append("%s -> %s" % (html_path.relative_to(out_html), href))
    checks.append(("all internal hrefs resolve inside the reference",
                   not broken, "; ".join(broken[:5]) if broken else "0 broken"))
    skill_ok = True
    skill_detail = []
    for cat_id, _, _ in CATEGORIES:
        f = out_skill / "reference" / ("%s.md" % cat_id)
        if not f.exists():
            skill_ok = False
            skill_detail.append("%s.md missing" % cat_id)
            continue
        heads = f.read_text(encoding="utf-8").count("<!-- /item: ")
        if heads != len(by_cat.get(cat_id, [])):
            skill_ok = False
            skill_detail.append("%s.md item markers=%d expected=%d" % (cat_id, heads, len(by_cat.get(cat_id, []))))
    index_md = out_skill / "reference" / "INDEX.md"
    if index_md.exists():
        bullets = len(re.findall(r"^- `", index_md.read_text(encoding="utf-8"), re.M))
        if bullets != len(items):
            skill_ok = False
            skill_detail.append("INDEX.md bullets=%d expected=%d" % (bullets, len(items)))
    else:
        skill_ok = False
        skill_detail.append("INDEX.md missing")
    checks.append(("skill reference headings and INDEX bullets == items",
                   skill_ok, "; ".join(skill_detail) if skill_detail else "ok"))
    # Split literals so this source does not itself contain the searched strings.
    forbidden = ["/" + "home/", "/" + "tmp/"]
    src_str = str(pathlib.Path(source_root).resolve()) if source_root else ""
    if src_str and src_str not in ("/", ""):
        forbidden.append(src_str)
    hits = []
    for base in (out_html, out_skill):
        for p in sorted(base.rglob("*")):
            if p.is_file():
                t = p.read_text(encoding="utf-8", errors="ignore")
                for bad in forbidden:
                    if bad in t:
                        hits.append("%s contains %s" % (p.relative_to(base.parent), bad))
    checks.append(("no local absolute paths in generated outputs",
                   not hits, "; ".join(hits[:5]) if hits else "0 hits"))
    return checks


def locate_sdk_in_zip(zip_path):
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="gadget-sdk-"))
    with zipfile.ZipFile(str(zip_path)) as z:
        z.extractall(str(tmp))
    candidates = [tmp] + sorted(p for p in tmp.rglob("*") if p.is_dir())
    for cand in candidates:
        if (cand / "protocols").is_dir() and (cand / "linux" / "src").is_dir():
            return cand, tmp
    shutil.rmtree(str(tmp), ignore_errors=True)
    raise SystemExit("zip does not contain protocols/ and linux/src/: %s" % zip_path)


def build(sdk_root, out_html, out_skill, force):
    sdk_root = pathlib.Path(sdk_root)
    for need in ("protocols", "linux/src/musegadget"):
        if not (sdk_root / need).is_dir():
            raise SystemExit("source directory lacks %s: %s" % (need, sdk_root))
    registry = SlugRegistry()
    resolver = LinkResolver()
    items = []
    extract_md_doc(sdk_root, "protocols/README.md", "overview", "overview", registry, resolver, items)
    extract_md_doc(sdk_root, "protocols/DEVICE.md", "device", "device", registry, resolver, items)
    extract_md_doc(sdk_root, "protocols/ERROR_REPORT.md", "error-report", "error-report", registry, resolver, items)
    extract_md_doc(sdk_root, "protocols/MIRROR.md", "mirror", "mirror", registry, resolver, items)
    extract_md_doc(sdk_root, "protocols/PIXEL_AVATAR.md", "pixel-avatar", "pixel-avatar", registry, resolver, items)
    extract_md_doc(sdk_root, "protocols/UI.md", "ui", "ui", registry, resolver, items)
    extract_md_doc(sdk_root, "protocols/VIDEO.md", "video", "video", registry, resolver, items)
    extract_mgcommands(sdk_root, registry, resolver, items)
    extract_md_doc(sdk_root, "linux/README.md", "linux-guide", "linux-guide", registry, resolver, items)
    extract_md_doc(sdk_root, "linux/src/musegadget/data/guide.md", "linux-guide",
                   "linux-guide-data", registry, resolver, items, whole_file=True)
    extract_linux_modules(sdk_root, registry, items)
    by_cat = collections.OrderedDict((c, []) for c, _, _ in CATEGORIES)
    for it in items:
        by_cat[it["category"]].append(it)
    prepare_output(out_html, {"index.html", "all-items.html", "README.md"},
                   {"assets", "category", "item"}, force, "reference output")
    prepare_output(out_skill, {"SKILL.md", "skill.yaml"},
                   {"reference"}, force, "skill output")
    write_reference(out_html, items, by_cat, resolver)
    write_skill(out_skill, items, by_cat, resolver)
    checks = verify_outputs(out_html, out_skill, items, by_cat, sdk_root)
    for name, ok, detail in checks:
        print("%s: %s (%s)" % ("PASS" if ok else "FAIL", name, detail))
    if not all(ok for _, ok, _ in checks):
        raise SystemExit("verification failed; outputs were written for inspection")
    stats = {
        "generated": GENERATED,
        "total_items": len(items),
        "by_category": dict((c, len(by_cat[c])) for c, _, _ in CATEGORIES),
        "kinds": dict(collections.Counter(it["kind"] for it in items)),
        "verification": dict((name, ok) for name, ok, _ in checks),
    }
    return stats


def main(argv):
    global GENERATED
    import argparse
    parser = argparse.ArgumentParser(
        description="Regenerate gadget-reference/ and gadget-skill/ from a Muse Gadget SDK checkout.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--source-dir", help="SDK clone root (contains protocols/ and linux/)")
    group.add_argument("--source-zip", help="SDK zip containing protocols/ and linux/")
    parser.add_argument("--out-html", default=str(TOOL_DIR.parent / "gadget-reference"))
    parser.add_argument("--out-skill", default=str(TOOL_DIR.parent / "gadget-skill"))
    parser.add_argument("--date", help="generation date YYYY-MM-DD (default: today)")
    parser.add_argument("--stats-out", help="write statistics JSON to this path")
    parser.add_argument("--force", action="store_true",
                        help="allow overwriting even if outputs hold non-generated files")
    args = parser.parse_args(argv)
    GENERATED = args.date or datetime.date.today().isoformat()
    if args.source_zip:
        sdk_root, tmp = locate_sdk_in_zip(args.source_zip)
        try:
            stats = build(sdk_root, args.out_html, args.out_skill, args.force)
        finally:
            shutil.rmtree(str(tmp), ignore_errors=True)
    else:
        stats = build(args.source_dir, args.out_html, args.out_skill, args.force)
    text = json.dumps(stats, ensure_ascii=False, indent=2)
    if args.stats_out:
        p = pathlib.Path(args.stats_out)
        if p.parent and str(p.parent) != "":
            p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))














