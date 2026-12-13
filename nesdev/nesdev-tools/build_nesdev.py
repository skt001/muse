#!/usr/bin/env python3
"""Build the NESdev HTML reference + skill from the NESdev Wiki.

Source: NESdev Wiki https://www.nesdev.org/wiki/ via its MediaWiki API
(https://www.nesdev.org/w/api.php). One run regenerates both deliverables:

  nesdev-reference/  static HTML, one page per wiki page (item)
  nesdev-skill/      SKILL.md + skill.yaml + reference/ (Markdown)

Input and output locations are command-line arguments; no local path is
fixed in this script.

  --api-url URL      MediaWiki API endpoint (default: the NESdev Wiki API)
  --source-dir DIR   snapshot directory holding snapshot.json (offline mode;
                     the snapshot is produced by a previous live run with
                     --save-snapshot, or by an equivalent capture)
  --out-html DIR     reference output (default: ../nesdev-reference)
  --out-skill DIR    skill output (default: ../nesdev-skill)
  --date YYYY-MM-DD  generation date shown in outputs (default: today)
  --stats-out PATH   write statistics JSON (default: stdout only)
  --save-snapshot F  live mode only: also write the fetched snapshot JSON
  --delay SECONDS    pause between API requests (default: 0.7, polite rate)
  --force            keep going even if an output folder holds files
                     that this tool did not generate

Itemisation rules (mechanical; see nesdev-tools/README.md):
  * One item per included wiki page (namespace 0, not a redirect).
  * Excluded: redirect pages; image-only pages (no text left after file
    links, category links, comments and magic words are removed);
    portal/meta/tool-list pages named in EXCLUDE_TITLES; game-list pages
    (Category:Lists of games or titles starting with "List of games").
    Other namespaces (User, Talk, File, Template, Category, Help, ...)
    are never fetched as items.
  * Images are not downloaded. Each image in the rendered body is
    replaced by a note linking to its File: page on the wiki.
  * Classification into 10 categories is by the ordered title/category
    rules in classify() below, applied to the page title and its wiki
    categories. It is an organisational rule, not a claim about content.

Live fetching uses curl when available (some bot filters reject the
Python standard library TLS fingerprint), otherwise urllib.request.
Requests are spaced by --delay and carry maxlag=5 so the wiki server
can throttle us. A full live run renders about a thousand pages one
by one (the read-parsed API is per-page), so it takes a while; use
--save-snapshot once and --source-dir afterwards for fast rebuilds.
"""
import datetime
import html
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from html.parser import HTMLParser

TOOL_DIR = pathlib.Path(__file__).resolve().parent
WIKI_URL = "https://www.nesdev.org/wiki/"
WIKI_DOMAIN = "https://www.nesdev.org"
DEFAULT_API_URL = "https://www.nesdev.org/w/api.php"
USER_AGENT = "nesdev-ref-builder/1.0 (reference regeneration; polite rate)"

CATEGORIES = [
    ("mapper", "マッパー"),
    ("cpu", "CPU"),
    ("ppu", "PPU"),
    ("apu", "APU・音源"),
    ("controller", "コントローラ"),
    ("fileformat", "ファイル形式"),
    ("hardware", "ハードウェア・ピンナウト"),
    ("programming", "プログラミング"),
    ("history", "歴史・用語"),
    ("misc", "その他"),
]
CAT_LABEL = dict(CATEGORIES)

EXCLUDE_TITLES = {
    "Nesdev Wiki",            # current main (portal) page
    "Main Page",              # stock MediaWiki installation page
    "Nesdev",                 # historical old main page (self-described outdated)
    "NESdev IRC channel",     # community/chat meta page
    "Tools",                  # directory of external tool downloads
    "Emulators",              # list of external emulator software
    "Projects",               # directory of external project pages/threads
    "List of NES music composers",  # directory of people
}

CREDIT_MD = (
    "出典: NESdev Wiki https://www.nesdev.org/wiki/ (MediaWiki API 経由で取得し項目ごとに再構成)。"
    "Wiki の免責ページは投稿情報はパブリックドメインとみなす旨を宣言していますが、"
    "既定ライセンスの設定はなく、投稿者によっては個別のライセンス表明があります。"
    "権利関係はこの一式の LICENSES.md を参照してください。"
)
CREDIT_HTML = (
    '出典: <a href="https://www.nesdev.org/wiki/">NESdev Wiki</a> '
    "(MediaWiki API 経由で取得し項目ごとに再構成)。"
    "Wiki の免責ページは投稿情報はパブリックドメインとみなす旨を宣言していますが、"
    "既定ライセンスの設定はなく、投稿者によっては個別のライセンス表明があります。"
    "権利関係はこの一式の LICENSES.md を参照してください。"
)
GENERATED = None  # YYYY-MM-DD, set in main()
FETCHED = "取得日時不明"  # YYYY-MM-DD from siteinfo, set in build()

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


def slugify_title(text):
    t = text.strip().lower()
    t = re.sub(r"[^\w]+", "-", t, flags=re.UNICODE)
    t = re.sub(r"-{2,}", "-", t).strip("-")
    return t or "item"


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


def esc(s):
    return html.escape(str(s), quote=False)


def esc_attr(s):
    return html.escape(str(s), quote=True)


def normalize_key(title):
    """MediaWiki-ish lookup key: underscores to spaces, first letter upper."""
    t = urllib.parse.unquote(title).replace("_", " ").strip()
    t = re.sub(r"\s+", " ", t)
    if t:
        t = t[0].upper() + t[1:]
    return t


def title_url(title):
    return WIKI_URL + urllib.parse.quote(title.replace(" ", "_"), safe="-._~()/:%")


def classify(title, categories):
    """Ordered mechanical rules over title + wiki categories (first match)."""
    cl = [c.replace("Category:", "", 1).lower() for c in categories]
    tl = title.lower()
    if (any("mapper" in c for c in cl) or "mapper" in tl or "multicart" in tl
            or re.match(r"^(MMC\d|VRC\d|NINA-)", title)):
        return "mapper"
    if ("6502" in title or re.match(r"^CPU(\s|$)", title)
            or title.startswith("Visual6502wiki") or title == "2A03"):
        return "cpu"
    if ("PPU" in title or "2C02" in title
            or title in ("Colour emphasis", "Mirroring")):
        return "ppu"
    if (title.startswith("APU") or " audio" in tl or tl.startswith("audio ")
            or any(c in cl for c in ("apu", "audio", "expansion audio", "apu demos"))
            or title in ("Music", "$4017") or re.match(r"^\$\d", title)):
        return "apu"
    if ("controller" in tl
            or any(c in cl for c in ("controllers", "pointing devices"))
            or title in ("Zapper", "Mouse", "Power Pad", "R.O.B.",
                         "R.O.B. Firmware", "Barcode Battler",
                         "Miracle Piano", "Oeka Kids tablet")):
        return "controller"
    if ("format" in tl or "file formats" in cl or " header" in tl
            or title in ("INES", "NES 2.0", "UNIF", "NSF", "NSF2", "NSFe",
                         ".pal", "Nintendo header")):
        return "fileformat"
    if (tl.endswith("pinout")
            or any(c in cl for c in ("hardware", "integrated circuits",
                                     "pinouts", "7400 series",
                                     "dumper and flasher devices"))
            or title in ("Cartridge connector", "Expansion port", "EXP pins",
                         "Vs. System", "NES cartridge dimensions",
                         "Famicom cartridge dimensions",
                         "Cartridge board reference", "CIC lockout chip",
                         "PRG RAM circuit", "Open bus behavior",
                         "Bus conflict", "Battery holder")):
        return "hardware"
    if (title.startswith("Programming") or "programming" in tl
            or any(c in cl for c in ("programming demos", "arithmetic"))
            or title in ("Init code", "Cycle counting", "Cycle reference chart",
                         "Detect TV system", "The frame and NMIs", "NMI", "DMA",
                         "Compression", "Text compression", "Tile compression",
                         "Level compression")):
        return "programming"
    if ("history" in tl or "history" in cl
            or title in ("Glossary", "Myths", "Patents", "Public domain",
                         "Forbidden Four", "Accuracy")):
        return "history"
    return "misc"


def is_textless(wikitext):
    """True when nothing remains after removing file links, category links,
    HTML comments, DEFAULTSORT/NOINDEX magic words and TOC switches."""
    s = re.sub(r"<!--.*?-->", "", wikitext, flags=re.S)
    s = re.sub(r"\[\[(?:File|Image):[^\]]*\]\]", "", s)
    s = re.sub(r"\[\[Category:[^\]]*\]\]", "", s)
    s = re.sub(r"\{\{(?:DEFAULTSORT|NOINDEX):[^}]*\}\}", "", s)
    s = re.sub(r"__(?:TOC|NOTOC|NOEDITSECTION)__", "", s)
    return s.strip() == ""


def exclusion_reason(page, redirect_titles):
    """Return an exclusion reason key, or None when the page is included."""
    title = page["title"]
    if title in redirect_titles:
        return "redirect"
    if title in EXCLUDE_TITLES:
        return "explicit_meta_or_list"
    cats = page.get("categories") or []
    if "Category:Lists of games" in cats or title.startswith("List of games"):
        return "game_list"
    if is_textless(page.get("wikitext") or ""):
        return "image_only"
    return None


VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input",
             "link", "meta", "param", "source", "track", "wbr"}


class Node(object):
    __slots__ = ("tag", "attrs", "children")

    def __init__(self, tag, attrs=None, children=None):
        self.tag = tag
        self.attrs = attrs or {}
        self.children = children or []

    def text_content(self):
        out = []
        for c in self.children:
            if isinstance(c, Node):
                out.append(c.text_content())
            else:
                out.append(c)
        return "".join(out)


class DomParser(HTMLParser):
    def __init__(self):
        HTMLParser.__init__(self, convert_charrefs=True)
        self.root = Node("[root]")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, {k: (v if v is not None else "") for k, v in attrs})
        self.stack[-1].children.append(node)
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(
            Node(tag, {k: (v if v is not None else "") for k, v in attrs}))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if data:
            self.stack[-1].children.append(data)

    def handle_comment(self, data):
        pass


def parse_dom(html_text):
    p = DomParser()
    p.feed(html_text or "")
    p.close()
    return p.root


def serialize(node):
    if isinstance(node, str):
        return esc(node)
    attrs = "".join(' %s="%s"' % (k, esc_attr(v)) for k, v in node.attrs.items())
    if node.tag in VOID_TAGS:
        return "<%s%s>" % (node.tag, attrs)
    inner = "".join(serialize(c) for c in node.children)
    return "<%s%s>%s</%s>" % (node.tag, attrs, inner, node.tag)


def descendants(node):
    for c in node.children:
        if isinstance(c, Node):
            yield c
            for d in descendants(c):
                yield d


class Resolver(object):
    """Resolves wiki titles to included items, following redirects."""

    def __init__(self, included_titles, slug_by_title, redirects, ids_by_title=None):
        self.included = {}
        for t in included_titles:
            self.included[normalize_key(t)] = t
        self.slug_by_title = slug_by_title
        self.redirects = {}
        for src, dst in (redirects or {}).items():
            if dst:
                self.redirects[normalize_key(src)] = dst
        self.ids_by_title = ids_by_title or {}
        self.dropped_anchors = 0

    def resolve(self, title):
        """Return canonical included title or None."""
        key = normalize_key(title)
        seen = set()
        for _ in range(12):
            if key in seen:
                return None
            seen.add(key)
            if key in self.included:
                return self.included[key]
            dst = self.redirects.get(key)
            if not dst:
                return None
            key = normalize_key(dst)
        return None

    def slug_for(self, title):
        final = self.resolve(title)
        return self.slug_by_title.get(final) if final else None


def _is_removable(node):
    if node.tag in ("script", "style"):
        return True
    if node.tag == "div" and node.attrs.get("id") == "toc":
        return True
    if node.tag == "span" and "mw-editsection" in node.attrs.get("class", ""):
        return True
    if node.tag == "input" and "toctogglecheckbox" in node.attrs.get("class", ""):
        return True
    return False


def _strip_removable(node):
    node.children = [c for c in node.children
                     if not (isinstance(c, Node) and _is_removable(c))]
    for c in node.children:
        if isinstance(c, Node):
            _strip_removable(c)


def _find_file_title(node):
    for d in descendants(node):
        if d.tag == "a":
            href = d.attrs.get("href", "")
            if href.startswith("/wiki/File:") or "/wiki/File:" in href:
                tail = href.split("/wiki/File:", 1)[1].split("#", 1)[0]
                return urllib.parse.unquote(tail).replace("_", " ")
    for d in descendants(node):
        if d.tag == "img" and d.attrs.get("alt"):
            return d.attrs["alt"]
    if node.tag == "img" and node.attrs.get("alt"):
        return node.attrs["alt"]
    return None


def _caption_text(node):
    for d in descendants(node):
        if d.tag == "figcaption":
            t = re.sub(r"\s+", " ", d.text_content()).strip()
            if t:
                return t
    return ""


def _image_note(node, counter):
    counter[0] += 1
    label = _find_file_title(node) or "画像"
    url = title_url("File:" + label) if not label.startswith("File:") else title_url(label)
    cap = _caption_text(node)
    children = ["［画像: "]
    a = Node("a", {"href": url}, [label if label.startswith("File:") else "File:" + label])
    children.append(a)
    children.append("]" + ((" " + cap) if cap else ""))
    return Node("p", {"class": "img-note"}, children)


def _rebuild_images(node, counter):
    if node.tag == "figure":
        return _image_note(node, counter)
    if node.tag == "img":
        return _image_note(node, counter)
    if node.tag == "a" and any(d.tag == "img" for d in descendants(node)):
        # thumbnail/image link: keep only if it carries real text besides the image
        txt = re.sub(r"\s+", "", node.text_content())
        if not txt:
            return _image_note(node, counter)
    node.children = [(_rebuild_images(c, counter) if isinstance(c, Node) else c)
                     for c in node.children]
    return node


def _rewrite_links(node, resolver, slug_by_title, related, current_title=None):
    if node.tag == "a":
        href = node.attrs.get("href", "")
        if href.startswith("#") and current_title:
            frag = urllib.parse.unquote(href[1:])
            known = resolver.ids_by_title.get(current_title)
            if frag and known is not None and frag not in known:
                resolver.dropped_anchors += 1
                node.attrs["href"] = "#"
            return
        if href.startswith("/wiki/") or href.startswith(WIKI_DOMAIN + "/wiki/"):
            rest = href.split("/wiki/", 1)[1]
            tpart, _, frag = rest.partition("#")
            title = urllib.parse.unquote(tpart).replace("_", " ")
            if ":" not in title:
                final = resolver.resolve(title)
                if final:
                    slug = slug_by_title[final]
                    new = "../item/" + urllib.parse.quote(slug, safe="-._~") + ".html"
                    if frag:
                        known = resolver.ids_by_title.get(final)
                        if known is not None and urllib.parse.unquote(frag) not in known:
                            resolver.dropped_anchors += 1
                        else:
                            new += "#" + frag
                    node.attrs["href"] = new
                    if final not in related:
                        related.append(final)
                    return
            node.attrs["href"] = WIKI_DOMAIN + "/wiki/" + rest
        elif href.startswith("/w/"):
            node.attrs["href"] = WIKI_DOMAIN + href
        elif href.startswith("//"):
            node.attrs["href"] = "https:" + href
    for c in node.children:
        if isinstance(c, Node):
            _rewrite_links(c, resolver, slug_by_title, related, current_title)


def clean_body(html_text, resolver, slug_by_title, current_title=None):
    """Parse wiki HTML, remove TOC/edit links, replace images with notes,
    rewrite internal links. Returns (children, html_str, img_count, related)."""
    root = parse_dom(html_text)
    outer = None
    for d in descendants(root):
        if d.tag == "div" and "mw-parser-output" in d.attrs.get("class", ""):
            outer = d
            break
    holder = outer if outer is not None else root
    _strip_removable(holder)
    counter = [0]
    new_children = [(_rebuild_images(c, counter) if isinstance(c, Node) else c)
                    for c in holder.children]
    holder.children = new_children
    related = []
    for c in holder.children:
        if isinstance(c, Node):
            _rewrite_links(c, resolver, slug_by_title, related, current_title)
    html_str = "".join(serialize(c) for c in holder.children)
    return holder.children, html_str, counter[0], related


def _collapse(s):
    return re.sub(r"\s+", " ", s).strip()


def _md_href(href, current_title, slug_to_title):
    if href.startswith("../item/"):
        rest = href[len("../item/"):]
        slug, _, frag = rest.partition("#")
        if slug.endswith(".html"):
            slug = slug[:-5]
        title = slug_to_title.get(urllib.parse.unquote(slug))
        if title:
            url = title_url(title)
            return url + ("#" + frag if frag else "")
        return href
    if href.startswith("#"):
        return title_url(current_title) + href
    return href


def _md_inline(node, current_title, slug_to_title):
    if isinstance(node, str):
        return re.sub(r"\s+", " ", node)
    tag = node.tag
    if tag == "br":
        return " "
    if tag == "code":
        inner = node.text_content().replace("`", "'")
        return "`" + inner + "`"
    if tag in ("strong", "b"):
        inner = "".join(_md_inline(c, current_title, slug_to_title) for c in node.children)
        return "**" + inner.strip() + "**" if inner.strip() else ""
    if tag in ("em", "i"):
        inner = "".join(_md_inline(c, current_title, slug_to_title) for c in node.children)
        return "*" + inner.strip() + "*" if inner.strip() else ""
    if tag in ("sup", "sub"):
        inner = "".join(_md_inline(c, current_title, slug_to_title) for c in node.children)
        return "<%s>%s</%s>" % (tag, inner, tag)
    if tag == "a":
        inner = "".join(_md_inline(c, current_title, slug_to_title) for c in node.children)
        href = node.attrs.get("href", "")
        if not href:
            return inner
        url = _md_href(href, current_title, slug_to_title)
        if inner.strip() == url:
            return "<" + url + ">"
        return "[%s](%s)" % (inner.strip() or url, url)
    if tag == "img":
        return ""
    return "".join(_md_inline(c, current_title, slug_to_title) for c in node.children)


def _md_table(node, current_title, slug_to_title):
    rows = []

    def collect(n, inside_nested):
        for c in n.children:
            if isinstance(c, Node):
                if c.tag == "table" and c is not node:
                    continue
                if c.tag == "tr" and not inside_nested:
                    rows.append(c)
                    continue
                collect(c, inside_nested or c.tag == "table")

    collect(node, False)
    out_rows = []
    for tr in rows:
        cells = [c for c in tr.children if isinstance(c, Node) and c.tag in ("td", "th")]
        vals = []
        for cell in cells:
            txt = _collapse("".join(_md_inline(c, current_title, slug_to_title)
                                    for c in cell.children))
            vals.append(txt.replace("|", "\\|"))
        if vals:
            out_rows.append(vals)
    if not out_rows:
        return ""
    width = max(len(r) for r in out_rows)
    out_rows = [r + [""] * (width - len(r)) for r in out_rows]
    lines = ["| " + " | ".join(out_rows[0]) + " |",
             "|" + "---|" * width]
    for r in out_rows[1:]:
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines) + "\n\n"


def _md_list(node, current_title, slug_to_title, depth):
    lines = []
    idx = 0
    for c in node.children:
        if not (isinstance(c, Node) and c.tag == "li"):
            continue
        idx += 1
        marker = ("%d." % idx) if node.tag == "ol" else "-"
        parts = []
        sublists = []
        for ch in c.children:
            if isinstance(ch, Node) and ch.tag in ("ul", "ol"):
                sublists.append(ch)
            else:
                parts.append(_md_inline(ch, current_title, slug_to_title))
        txt = _collapse("".join(parts))
        lines.append("%s%s %s" % ("  " * depth, marker, txt))
        for sl in sublists:
            lines.append(_md_list(sl, current_title, slug_to_title, depth + 1))
    return "\n".join(lines)


def _md_blocks(children, current_title, slug_to_title):
    out = []
    buf = []

    def flush():
        if buf:
            txt = _collapse("".join(buf))
            del buf[:]
            if txt:
                out.append(txt + "\n\n")

    for node in children:
        if isinstance(node, str):
            buf.append(node)
            continue
        tag = node.tag
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            flush()
            level = min(6, int(tag[1]) + 2)
            txt = _collapse("".join(_md_inline(c, current_title, slug_to_title)
                                    for c in node.children))
            if txt:
                out.append("#" * level + " " + txt + "\n\n")
        elif tag == "p":
            flush()
            txt = _collapse("".join(_md_inline(c, current_title, slug_to_title)
                                    for c in node.children))
            if txt:
                out.append(txt + "\n\n")
        elif tag == "pre":
            flush()
            raw = node.text_content()
            lang = ""
            for d in descendants(node):
                if d.tag == "code":
                    for cls in d.attrs.get("class", "").split():
                        if cls.startswith("language-"):
                            lang = cls[len("language-"):]
            out.append("```" + lang + "\n" + raw.rstrip("\n") + "\n```\n\n")
        elif tag == "blockquote":
            flush()
            inner = _md_blocks(node.children, current_title, slug_to_title).strip()
            quoted = "\n".join("> " + ln if ln.strip() else ">" for ln in inner.split("\n"))
            out.append(quoted + "\n\n")
        elif tag in ("ul", "ol"):
            flush()
            lst = _md_list(node, current_title, slug_to_title, 0)
            if lst:
                out.append(lst + "\n\n")
        elif tag == "table":
            flush()
            tbl = _md_table(node, current_title, slug_to_title)
            if tbl:
                out.append(tbl)
        elif tag == "hr":
            flush()
            out.append("---\n\n")
        elif tag in ("div", "section", "article", "figure", "center",
                     "main", "header", "footer", "body", "html"):
            flush()
            inner = _md_blocks(node.children, current_title, slug_to_title)
            if inner.strip():
                out.append(inner if inner.endswith("\n\n") else inner + "\n\n")
        else:
            buf.append(_md_inline(node, current_title, slug_to_title))
    flush()
    return "".join(out)


def dom_to_markdown(children, current_title, slug_to_title):
    text = _md_blocks(children, current_title, slug_to_title)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text + "\n" if text else ""


class Fetcher(object):
    """Polite MediaWiki API fetcher (curl when available, else urllib)."""

    def __init__(self, api_url, delay):
        self.api_url = api_url
        self.delay = max(0.0, float(delay))
        self.use_curl = shutil.which("curl") is not None
        self.count = 0
        self._first = True

    def get(self, params):
        p = dict(params)
        p.setdefault("format", "json")
        p.setdefault("maxlag", "5")
        url = self.api_url + "?" + urllib.parse.urlencode(p)
        if not self._first and self.delay:
            time.sleep(self.delay)
        self._first = False
        self.count += 1
        if self.use_curl:
            r = subprocess.run(
                ["curl", "-s", "-f", "-A", USER_AGENT, "--max-time", "120", url],
                capture_output=True, text=True)
            if r.returncode != 0:
                raise RuntimeError("curl failed rc=%d for %s" % (r.returncode, url))
            out = r.stdout
        else:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=60) as resp:
                out = resp.read().decode("utf-8")
        data = json.loads(out)
        if isinstance(data, dict) and "error" in data:
            raise RuntimeError("API error: %s" % data["error"].get("info", data["error"]))
        return data

    def get_retry(self, params, attempts=3):
        last = None
        for i in range(attempts):
            try:
                return self.get(params)
            except Exception as e:  # noqa: BLE001 - retry once, then fail loudly
                last = e
                if i + 1 < attempts:
                    time.sleep(max(self.delay * 2, 1.0))
        raise RuntimeError("request failed after retries: %s (%s)" % (params, last))


def _pages_values(data):
    pages = data.get("query", {}).get("pages", [])
    if isinstance(pages, dict):
        return list(pages.values())
    return pages


def _paged(fetcher, params, list_key, continue_key):
    items = []
    cont = None
    while True:
        p = dict(params)
        if cont:
            p[continue_key] = cont
        data = fetcher.get_retry(p)
        items.extend(data["query"][list_key])
        cont = data.get("continue", {}).get(continue_key)
        if not cont:
            return items


def fetch_bulk(fetcher, progress):
    """Fetch siteinfo, titles, wikitext, categories, redirects, ns counts.
    Returns (siteinfo_slim, titles, pages_by_title, redirects, ns_counts)."""
    si = fetcher.get_retry({"action": "query", "meta": "siteinfo",
                            "siprop": "general|namespaces|statistics|rightsinfo"})
    titles = [x["title"] for x in _paged(
        fetcher, {"action": "query", "list": "allpages", "apnamespace": "0",
                  "aplimit": "500"}, "allpages", "apcontinue")]
    progress("titles (ns0): %d" % len(titles))
    redirect_titles = [x["title"] for x in _paged(
        fetcher, {"action": "query", "list": "allpages", "apnamespace": "0",
                  "apfilterredir": "redirects", "aplimit": "500"},
        "allpages", "apcontinue")]
    progress("redirect titles: %d" % len(redirect_titles))

    pages = {}
    B = 50
    for i in range(0, len(titles), B):
        chunk = titles[i:i + B]
        d = fetcher.get_retry({"action": "query", "titles": "|".join(chunk),
                               "prop": "revisions",
                               "rvprop": "content|timestamp|ids"})
        for p in _pages_values(d):
            rev = (p.get("revisions") or [{}])[0]
            pages[p["title"]] = {
                "title": p["title"], "pageid": p.get("pageid"),
                "wikitext": rev.get("*", ""), "revid": rev.get("revid"),
                "timestamp": rev.get("timestamp"), "categories": [],
                "html": None, "images": [],
            }
        progress("wikitext retrieved: %d" % len(pages))
    missing = [t for t in titles if t not in pages]
    if missing:
        raise RuntimeError("wikitext missing for %d titles: %s" % (len(missing), missing[:5]))

    for i in range(0, len(titles), B):
        chunk = titles[i:i + B]
        cont = None
        while True:
            p = {"action": "query", "titles": "|".join(chunk),
                 "prop": "categories", "cllimit": "500"}
            if cont:
                p["clcontinue"] = cont
            d = fetcher.get_retry(p)
            for pg in _pages_values(d):
                lst = pages[pg["title"]]["categories"]
                for c in pg.get("categories", []):
                    if c["title"] not in lst:
                        lst.append(c["title"])
            cont = d.get("continue", {}).get("clcontinue")
            if not cont:
                break
        progress("categories batch done: %d" % (i + B))

    redirects = {}
    for t in redirect_titles:
        m = re.search(r"#REDIRECT\s*\[\[([^\]|#]+)",
                      pages.get(t, {}).get("wikitext") or "", re.I)
        redirects[t] = m.group(1).strip() if m else None

    ns_counts = {}
    for ns in (1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15):
        items = _paged(fetcher, {"action": "query", "list": "allpages",
                                 "apnamespace": str(ns), "aplimit": "500"},
                       "allpages", "apcontinue")
        ns_counts[str(ns)] = len(items)
    progress("namespace counts done")

    q = si.get("query", {})
    slim = {"general": q.get("general", {}), "statistics": q.get("statistics", {}),
            "rightsinfo": q.get("rightsinfo", {}), "namespaces": q.get("namespaces", {})}
    return slim, titles, pages, redirects, redirect_titles, ns_counts


def fetch_parsed(fetcher, title, progress):
    d = fetcher.get_retry({"action": "parse", "page": title,
                           "prop": "text|images"})
    parsed = d.get("parse") or {}
    text = parsed.get("text")
    if isinstance(text, dict):
        text = text.get("*", "")
    images = parsed.get("images") or []
    if text is None:
        raise RuntimeError("parse returned no text for %r" % title)
    return text, images


def fetch_snapshot(api_url, delay, progress=None):
    if progress is None:
        progress = lambda msg: None  # noqa: E731
    fetcher = Fetcher(api_url, delay)
    slim, titles, pages, redirects, redirect_titles, ns_counts = fetch_bulk(fetcher, progress)
    redirect_set = set(redirect_titles)
    included = [t for t in titles
                if exclusion_reason(pages[t], redirect_set) is None]
    progress("included pages to parse: %d" % len(included))
    for i, t in enumerate(included, 1):
        text, images = fetch_parsed(fetcher, t, progress)
        pages[t]["html"] = text
        pages[t]["images"] = images
        if i % 50 == 0 or i == len(included):
            progress("parsed %d/%d" % (i, len(included)))
    snapshot = {
        "api_url": api_url,
        "fetched_at": slim.get("general", {}).get("time", ""),
        "siteinfo": slim,
        "titles": titles,
        "redirects": redirects,
        "redirect_titles": redirect_titles,
        "ns_counts": ns_counts,
        "pages": [pages[t] for t in titles],
    }
    return snapshot


def load_snapshot(source_dir):
    path = pathlib.Path(source_dir)
    if path.is_dir():
        path = path / "snapshot.json"
    if not path.is_file():
        raise SystemExit("snapshot not found: %s (expected a snapshot.json "
                         "from a previous live run with --save-snapshot)" % path)
    data = json.loads(path.read_text(encoding="utf-8"))
    for key in ("titles", "pages"):
        if key not in data:
            raise SystemExit("snapshot %s lacks %r" % (path, key))
    return data


def save_snapshot(path, snapshot):
    p = pathlib.Path(path)
    if p.parent and str(p.parent):
        p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(snapshot, ensure_ascii=False), encoding="utf-8")


def assemble_items(snapshot):
    """Split snapshot pages into included items and exclusion counts."""
    pages = snapshot["pages"]
    redirect_titles = set(snapshot.get("redirect_titles") or [])
    if not redirect_titles and snapshot.get("redirects"):
        redirect_titles = set(snapshot["redirects"].keys())
    excluded = {}
    included_pages = []
    for p in pages:
        reason = exclusion_reason(p, redirect_titles)
        if reason:
            excluded[reason] = excluded.get(reason, 0) + 1
        else:
            included_pages.append(p)
    missing_html = [p["title"] for p in included_pages if not p.get("html")]
    if missing_html:
        raise SystemExit(
            "snapshot lacks parsed HTML for %d included pages (%s). "
            "Re-capture with a live run (without --source-dir)."
            % (len(missing_html), ", ".join(missing_html[:5])))
    included_pages.sort(key=lambda p: p["title"])
    registry = SlugRegistry()
    slug_by_title = {}
    for p in included_pages:
        cat = classify(p["title"], p.get("categories") or [])
        base = "%s__%s" % (cat, slugify_title(p["title"]))
        slug_by_title[p["title"]] = registry.unique(base)
    ids_by_title = {}
    for p in included_pages:
        ids = set()
        for d in descendants(parse_dom(p["html"])):
            if d.attrs.get("id"):
                ids.add(d.attrs["id"])
        ids_by_title[p["title"]] = ids
    resolver = Resolver([p["title"] for p in included_pages], slug_by_title,
                        snapshot.get("redirects") or {}, ids_by_title)
    items = []
    for p in included_pages:
        title = p["title"]
        children, body_html, img_count, related = clean_body(
            p["html"], resolver, slug_by_title, current_title=title)
        slug_to_title = {v: k for k, v in slug_by_title.items()}
        body_md = dom_to_markdown(children, title, slug_to_title)
        items.append({
            "title": title,
            "slug": slug_by_title[title],
            "category": classify(title, p.get("categories") or []),
            "source_url": title_url(title),
            "revid": p.get("revid"), "timestamp": p.get("timestamp"),
            "categories": p.get("categories") or [],
            "body_html": body_html, "body_md": body_md,
            "img_count": img_count, "images": p.get("images") or [],
            "related": [r for r in related if r != title],
        })
    by_cat = {c: [] for c, _ in CATEGORIES}
    for it in items:
        by_cat[it["category"]].append(it)
    for c in by_cat:
        by_cat[c].sort(key=lambda it: it["title"])
    return items, by_cat, excluded, resolver.dropped_anchors


def _page_head(title_html, prefix):
    return (
        "<!DOCTYPE html>\n<html lang=\"ja\">\n<head>\n"
        "<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "<title>%s | NESdev リファレンス</title>\n"
        "<link rel=\"stylesheet\" href=\"%sassets/style.css\">\n"
        "<script src=\"%sassets/search.js\" defer></script>\n"
        "</head>\n<body>\n<div class=\"wrap\">\n"
        % (title_html, prefix, prefix))


def _footer(prefix_text):
    return (
        "<footer>\n"
        "<p>%s</p>\n"
        "<p>出典: <a href=\"https://www.nesdev.org/wiki/\">https://www.nesdev.org/wiki/</a>"
        " ／ 生成日: %s ／ 取得日: %s</p>\n"
        "</footer>\n</div>\n</body>\n</html>\n"
        % (CREDIT_HTML, GENERATED, FETCHED))


def _item_href(slug):
    return urllib.parse.quote(slug, safe="-._~") + ".html"


def write_reference(out_html, items, by_cat, excluded, total_ns0):
    out_html = pathlib.Path(out_html)
    (out_html / "assets").mkdir(parents=True, exist_ok=True)
    (out_html / "category").mkdir(parents=True, exist_ok=True)
    (out_html / "item").mkdir(parents=True, exist_ok=True)
    (out_html / "assets" / "style.css").write_text(STYLE_CSS, encoding="utf-8")
    (out_html / "assets" / "search.js").write_text(SEARCH_JS, encoding="utf-8")

    total = len(items)
    # index.html
    cat_lis = []
    for cat_id, label in CATEGORIES:
        n = len(by_cat[cat_id])
        cat_lis.append(
            '<li data-category-count="%s:%d"><a href="category/%s.html">%s</a> '
            '<span class="count">(%d 項目)</span></li>'
            % (cat_id, n, cat_id, esc(label), n))
    img_total = sum(it["img_count"] for it in items)
    index = _page_head("NESdev リファレンス", "")
    index += '<header class="top">\n<div class="crumbs">NESdev リファレンス</div>\n</header>\n'
    index += "<h1>NESdev リファレンス</h1>\n"
    index += ("<p>NESdev Wiki のハードウェアとプログラミングの知識ページを、項目ごとにまとめた"
              "リファレンスです。各項目は「書式／説明／関連項目」で構成され、説明は Wiki の本文"
              "（英語のまま）です。見出しと案内は日本語です。</p>\n")
    index += ('<div class="credit"><strong>出典とクレジット:</strong> %s'
              "<p>仕様の最新版・正本は NESdev Wiki <a href=\"https://www.nesdev.org/wiki/\">"
              "https://www.nesdev.org/wiki/</a> です。このページはその記事ページを取得し、"
              "再構成したものです。Wiki に無い仕様は補っていません。画像は同梱せず、画像の"
              "場所には元のファイルページへのリンクを置いています。</p></div>\n" % CREDIT_HTML)
    index += ('<p>取り込み範囲: <strong data-total-count="%d">%d 項目</strong>'
              "（下記 %d 分類）。生成日: %s。取得日: %s。</p>\n"
              % (total, total, len(CATEGORIES), GENERATED, FETCHED))
    index += ("<h2>分類一覧</h2>\n<p>分類は、再生成ツールの規則（ページ題名と Wiki カテゴリによる"
              "機械的な規則）によります。Wiki 側のカテゴリ付けとは一致しません。</p>\n")
    index += '<ul class="item-list">\n' + "\n".join(cat_lis) + "\n</ul>\n"
    index += ('<p><a href="all-items.html"><strong>索引（全項目・アルファベット順）へ</strong></a>'
              " — 項目名から探す場合はこちら。</p>\n")
    index += ("<h2>このリファレンスの見方</h2>\n"
              "<ul><li><strong>書式</strong>: Wiki ページの題名です。</li>"
              "<li><strong>説明</strong>: Wiki 本文をそのまま載せています。意味の補足は加えていません。</li>"
              "<li><strong>関連項目</strong>: 本文中の内部リンクのうち、このリファレンスに含まれる項目と、"
              "分類ページへのリンクです。本文中の Wiki 内リンクは、対応する項目ページへ付け替えています。"
              "含まれないページへのリンクは Wiki 上の元の URL を指します。</li>"
              "<li><strong>画像</strong>: 画像ファイル自体は同梱していません。本文中の画像は "
              "[画像: File:…] という注記に置き換え、元のファイルページへリンクしています。"
              "置き換えた画像は全部で %d 件です。</li></ul>\n" % img_total)
    ns0_note = ("取り込んだのは名前空間 0（通常記事）のページのうち、リダイレクトではなく、"
                "画像のみのページでもなく、下記の除外にも当たらない %d 項目です。"
                "名前空間 0 は全部で %d ページあり、その内訳はリダイレクト %d 件、"
                "ポータル・外部ツール一覧等として明示的に除外した %d 件、ゲーム一覧ページ %d 件、"
                "画像のみのページ %d 件です。ユーザーページ、トークページ、ファイルページ、"
                "テンプレート、カテゴリページ、ヘルプなどの他の名前空間は項目に含めていません。"
                "除外範囲の詳細はこの一式の README.md を参照してください。"
                % (total, total_ns0, excluded.get("redirect", 0),
                   excluded.get("explicit_meta_or_list", 0),
                   excluded.get("game_list", 0), excluded.get("image_only", 0)))
    index += "<h2>取り込み範囲と除外範囲</h2>\n<p>" + ns0_note + "</p>\n"
    index += _footer("")
    (out_html / "index.html").write_text(index, encoding="utf-8")

    # category pages
    for cat_id, label in CATEGORIES:
        lst = []
        for it in by_cat[cat_id]:
            search = esc_attr("%s %s %s" % (it["title"], " ".join(it["categories"]), it["slug"]))
            lst.append('<li data-search="%s"><a href="../item/%s">%s</a> '
                       '<span class="count">%s</span></li>'
                       % (search, _item_href(it["slug"]), esc(it["title"]), esc(it["title"])))
        page = _page_head(esc(label), "../")
        page += ('<header class="top">\n<div class="crumbs"><a href="../index.html">NESdev '
                 'リファレンス</a> ／ <a href="../all-items.html">索引</a> ／ %s</div>\n</header>\n'
                 % esc(label))
        page += '<h1>%s <span class="count">(%d 項目)</span></h1>\n' % (esc(label), len(by_cat[cat_id]))
        page += ('<p class="meta">出典: NESdev Wiki（ページ題名と Wiki カテゴリによる分類）</p>\n')
        page += "<h2>項目一覧</h2>\n"
        page += ('<div class="searchbox"><label>このカテゴリ内を絞り込み: '
                 '<input id="filter" type="search" placeholder="項目名・Wikiカテゴリなど"></label></div>\n')
        page += '<ul class="item-list">' + "".join(lst) + "</ul>\n"
        page += _footer("")
        (out_html / "category" / ("%s.html" % cat_id)).write_text(page, encoding="utf-8")

    # all-items.html
    def bucket(title):
        ch = title[0] if title else ""
        return ch.upper() if (ch.isascii() and ch.isalpha()) else "#"

    buckets = {}
    for it in items:
        buckets.setdefault(bucket(it["title"]), []).append(it)
    order = [c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if c in buckets]
    if "#" in buckets:
        order.append("#")
    letters = "".join('<a href="#bucket-%s">%s</a>' % (b, esc("記号" if b == "#" else b))
                      for b in order)
    page = _page_head("索引（全項目）", "")
    page += ('<header class="top">\n<div class="crumbs"><a href="index.html">NESdev '
             'リファレンス</a> ／ 索引</div>\n</header>\n')
    page += "<h1>索引（全項目）</h1>\n"
    page += "<p>%d 項目を、項目名の先頭文字で並べています。</p>\n" % total
    page += '<p class="letters">%s</p>\n' % letters
    page += ('<div class="searchbox"><label>絞り込み: '
             '<input id="filter" type="search" placeholder="例: PPU、MMC3、iNES など"></label></div>\n')
    page += ('<p class="none-note">絞り込みは、このページの項目名・Wikiカテゴリ・分類を対象にします。'
             "本文中の文言での検索はブラウザのページ内検索（Ctrl+F）で各項目ページを開いてください。</p>\n")
    for b in order:
        blist = sorted(buckets[b], key=lambda it: it["title"])
        page += '<h2 data-bucket="%s" id="bucket-%s">%s <span class="count">(%d)</span></h2>\n' % (
            b, b, esc("記号・数字など" if b == "#" else b), len(blist))
        lis = []
        for it in blist:
            search = esc_attr("%s %s %s %s" % (
                it["title"], " ".join(it["categories"]),
                CAT_LABEL[it["category"]], it["slug"]))
            lis.append('<li data-bucket="%s" data-search="%s"><a href="item/%s">%s</a> '
                       '<span class="count">%s</span></li>'
                       % (b, search, _item_href(it["slug"]),
                          esc(it["title"]), esc(CAT_LABEL[it["category"]])))
        page += '<ul class="item-list">' + "".join(lis) + "</ul>\n"
    page += _footer("")
    (out_html / "all-items.html").write_text(page, encoding="utf-8")

    # item pages
    slug_of = {it["title"]: it["slug"] for it in items}
    pos_by_cat = {}
    for cat_id, _ in CATEGORIES:
        for idx, it in enumerate(by_cat[cat_id]):
            pos_by_cat[it["slug"]] = (cat_id, idx)
    for it in items:
        cat_id, label = it["category"], CAT_LABEL[it["category"]]
        page = _page_head(esc(it["title"]), "../")
        page += ('<header class="top">\n<div class="crumbs"><a href="../index.html">NESdev '
                 'リファレンス</a> ／ <a href="../all-items.html">索引</a> ／ '
                 '<a href="../category/%s.html">%s</a> ／ %s</div>\n</header>\n'
                 % (cat_id, esc(label), esc(it["title"])))
        page += '<h1>%s <span class="tag">[%s]</span></h1>\n' % (esc(it["title"]), esc(label))
        cats_html = ", ".join(
            '<a href="%s">%s</a>' % (title_url(c), esc(c)) for c in it["categories"]) or "（なし）"
        meta = ('<div class="meta"><strong>分類:</strong> %s<br>\n'
                '<strong>出典ページ:</strong> <a href="%s">%s</a>（NESdev Wiki）<br>\n'
                % (esc(label), esc_attr(it["source_url"]), esc(it["title"])))
        if it.get("timestamp"):
            meta += "<strong>最終編集:</strong> %s" % esc(it["timestamp"])
            if it.get("revid"):
                meta += "（rev %s）" % it["revid"]
            meta += "<br>\n"
        meta += "<strong>Wikiカテゴリ:</strong> %s<br>\n" % cats_html
        if it["img_count"]:
            meta += "<strong>画像:</strong> %d 件の画像を同梱せず、元のファイルページへのリンクに置き換えています<br>\n" % it["img_count"]
        meta += "</div>\n"
        page += meta
        page += "<h2>書式</h2>\n<div class=\"syntax\">%s</div>\n" % esc(it["title"])
        page += "<h2>説明</h2>\n" + it["body_html"] + "\n"
        page += "<h2>関連項目</h2>\n<ul>\n"
        page += '<li><a href="../category/%s.html">分類ページ: %s</a></li>\n' % (cat_id, esc(label))
        for rel in it["related"]:
            rslug = slug_of.get(rel)
            if rslug:
                page += '<li><a href="../item/%s">%s</a></li>\n' % (_item_href(rslug), esc(rel))
        page += "</ul>\n"
        _, idx = pos_by_cat[it["slug"]]
        seq = by_cat[cat_id]
        prev_html = ""
        next_html = ""
        if idx > 0:
            p = seq[idx - 1]
            prev_html = '<span><a href="../item/%s">≪ 前: %s</a></span>' % (_item_href(p["slug"]), esc(p["title"]))
        if idx + 1 < len(seq):
            n = seq[idx + 1]
            next_html = '<span><a href="../item/%s">次: %s ≫</a></span>' % (_item_href(n["slug"]), esc(n["title"]))
        page += '<div class="prevnext">%s%s</div>\n' % (prev_html, next_html)
        page += _footer("")
        (out_html / "item" / urllib.parse.unquote(_item_href(it["slug"]))).write_text(page, encoding="utf-8")

    # reference README.md
    readme = (
        "# NESdev リファレンス（人間用 HTML）\n\n"
        "NESdev Wiki の知識ページを項目ごとに再構成した静的 HTML リファレンスです。\n\n"
        "- 入口: `index.html`\n"
        "- 全項目索引: `all-items.html`\n"
        "- 項目ページ: `item/`、分類ページ: `category/`、スタイル: `assets/style.css`、`assets/search.js`\n\n"
        "%s\n\n"
        "取り込み範囲は %d 項目です（分類ごとの内訳は `index.html` を参照）。\n"
        "仕様の意味は Wiki 本体によります。Wiki に無い仕様は補っていません。画像は同梱していません。\n"
        "生成日: %s。取得日: %s。\n" % (CREDIT_MD, total, GENERATED, FETCHED))
    (out_html / "README.md").write_text(readme, encoding="utf-8")


def _md_title(title):
    return title.replace("`", "'")


def write_skill(out_skill, items, by_cat, excluded, total_ns0):
    out_skill = pathlib.Path(out_skill)
    (out_skill / "reference").mkdir(parents=True, exist_ok=True)
    total = len(items)
    cat_names = "、".join("%s %d" % (CAT_LABEL[c], len(by_cat[c])) for c, _ in CATEGORIES)
    cat_files = " / ".join("`reference/%s.md`" % c for c, _ in CATEGORIES)

    skill_md = """---
name: nesdev-reference
description: NESdev Wiki の知識リファレンス（CPU、PPU、APU、マッパー、コントローラ、ファイル形式、ハードウェア・ピンナウト、プログラミング）。NES/Famicom の仕様・レジスタ・バンク切り替え・ファイル形式を確認するときに使う。
---

# NESdev リファレンス

%s

このスキルは、NESdev Wiki の記事ページ（名前空間 0）のうち %d 項目（%s）を、項目ごとに「書式／説明」へ再構成して同梱しています。仕様の意味は Wiki 本体によります。Wiki に無い仕様は補っていません。画像は同梱しておらず、画像の場所には元のファイルページへのリンク注記が入っています。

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
2. 該当項目の分類（同梱ファイル名）を確認し、`reference/<分類>.md` を開く。分類ファイル: %s。
3. 分類ファイル内で項目名の見出し（`## 項目名`）を探し、その項目の「書式」「説明」を読む。項目の冒頭コメントに出典ページと最終編集リビジョンがある。
4. 回答するときは、項目名と根拠（出典ページと本文の記述）を Wiki の記述どおりに示す。項目名と出典ページを併記すると確認しやすい。

## ルール

- 同梱リファレンスに無い仕様を補わない。推測でレジスタ値・チャンネル値・マッパー番号を足さない。
- 本文中の Wiki 内リンクは元の Wiki ページを指します。画像は同梱していないため、図やピンナウト図が必要な場合は、本文中のファイルページへのリンクから Wiki 本体の画像を確認してください。
- 同梱範囲は名前空間 0 の通常記事の一部です（リダイレクト、画像のみのページ、ポータルや外部ツールの一覧、ゲーム一覧は同梱していません）。ユーザーページ、トークページ、フォーラム、外部ツールの配布物も同梱していません。その場合は、その旨を明示し、正本 https://www.nesdev.org/wiki/ を参照するよう案内する。
- クレジット: 出典は NESdev Wiki です。権利関係（免責ページの宣言、既定ライセンスの有無、投稿者個別の表明）はこの一式の LICENSES.md を参照してください。

## 同梱ファイル

- `reference/INDEX.md` — 全項目の索引（項目名・出典ページ・同梱ファイル）
""" % (CREDIT_MD, total, cat_names, cat_files)
    for cat_id, label in CATEGORIES:
        skill_md += "- `reference/%s.md` — %s（%d 項目）\n" % (cat_id, label, len(by_cat[cat_id]))
    (out_skill / "SKILL.md").write_text(skill_md, encoding="utf-8")

    yaml_text = (
        "name: nesdev-reference\n"
        "description: NESdev Wiki の知識リファレンス（CPU、PPU、APU、マッパー、コントローラ、"
        "ファイル形式など全 %d 項目）。レジスタ、マッパー番号、ファイル形式を Wiki どおりに確認する。\n"
        "activation: NES/Famicom のハードウェアやプログラミングの仕様を確認するとき\n"
        "trigger: NES/Famicom のハードウェアやプログラミングの仕様を確認するとき\n" % total)
    (out_skill / "skill.yaml").write_text(yaml_text, encoding="utf-8")

    index_lines = []
    for it in items:
        rev_note = (" rev %s" % it["revid"]) if it.get("revid") else ""
        index_lines.append("- `%s` — NESdev Wiki:%s%s — %s.md （見出し: `## %s`）" % (
            _md_title(it["title"]), _md_title(it["title"]), rev_note,
            it["category"], _md_title(it["title"])))
    index_md = (
        "# NESdev リファレンス索引（スキル同梱版）\n\n"
        "%s\n\n"
        "対象: NESdev Wiki の記事ページから再構成した全 %d 項目（%s）。生成日: %s。取得日: %s。\n\n"
        "探し方: 項目名（例 `PPU registers`、`MMC3`、`iNES`）でこのファイル内を検索し、"
        "該当項目の「同梱ファイル」と見出しを確認してから、対応する分類ファイルの該当見出しを開いてください。"
        "ファイル名（スラッグ）ではなく本文の見出し（項目名）で検索してください。\n\n"
        % (CREDIT_MD, total, cat_names, GENERATED, FETCHED))
    index_md += "\n".join(index_lines) + "\n"
    (out_skill / "reference" / "INDEX.md").write_text(index_md, encoding="utf-8")

    for cat_id, label in CATEGORIES:
        parts = []
        parts.append("# %s\n\n" % label)
        parts.append("%s\n\n" % CREDIT_MD)
        parts.append("出典: NESdev Wiki の記事ページ（%d 項目）。項目は題名順です。"
                     "各項目の冒頭に出典ページと項目スラッグを示します。生成日: %s。取得日: %s。\n\n"
                     % (len(by_cat[cat_id]), GENERATED, FETCHED))
        for it in by_cat[cat_id]:
            parts.append("## %s\n\n" % _md_title(it["title"]))
            parts.append("<!-- source: NESdev Wiki:%s -->\n" % _md_title(it["title"]))
            parts.append("<!-- item: %s -->\n\n" % it["slug"])
            parts.append("**分類:** %s\n\n" % label)
            parts.append("### 書式\n\n`%s`\n\n" % _md_title(it["title"]))
            parts.append("最終編集: %s%s。出典: %s\n\n" % (
                it.get("timestamp") or "不明",
                (" rev %s" % it["revid"]) if it.get("revid") else "",
                it["source_url"]))
            parts.append("### 説明\n\n")
            parts.append(it["body_md"] if it["body_md"] else "（本文テキストはありません）\n")
            parts.append("\n<!-- /item: %s -->\n\n" % it["slug"])
        (out_skill / "reference" / ("%s.md" % cat_id)).write_text("".join(parts), encoding="utf-8")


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


def verify_outputs(out_html, out_skill, items, by_cat, source_label):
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
    for cat_id, _ in CATEGORIES:
        expected = len(by_cat.get(cat_id, []))
        mm = re.search(r'data-category-count="%s:(\d+)"' % re.escape(cat_id), index_text)
        cat_page = out_html / "category" / ("%s.html" % cat_id)
        li_count = cat_page.read_text(encoding="utf-8").count("data-search=") if cat_page.exists() else 0
        checks.append(("category %s count (index/category page/items)" % cat_id,
                       bool(mm) and int(mm.group(1)) == expected and li_count == expected,
                       "index=%s page=%d expected=%d" % (mm.group(1) if mm else "?", li_count, expected)))
    all_text = (out_html / "all-items.html").read_text(encoding="utf-8") if (out_html / "all-items.html").exists() else ""
    hrefs = [urllib.parse.unquote(h[:-5]) if h.endswith(".html") else h
             for h in re.findall(r'href="item/([^"]+)"', all_text)]
    checks.append(("all-items.html lists each item exactly once",
                   sorted(hrefs) == sorted(slugs),
                   "%d hrefs" % len(hrefs)))
    broken = []
    for html_path in sorted(out_html.rglob("*.html")):
        text = html_path.read_text(encoding="utf-8", errors="ignore")
        for href in re.findall(r'href="([^"]+)"', text):
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", href):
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
            elif frag and ('id="%s"' % frag) not in target.read_text(encoding="utf-8", errors="ignore"):
                broken.append("%s -> %s (missing anchor)" % (html_path.relative_to(out_html), href))
    checks.append(("all internal hrefs resolve inside the reference",
                   not broken, "; ".join(broken[:5]) if broken else "0 broken"))
    skill_ok = True
    skill_detail = []
    for cat_id, _ in CATEGORIES:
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
        # INDEX bullets start with "- `" (title in backticks); count only those lines
        if bullets != len(items):
            skill_ok = False
            skill_detail.append("INDEX.md bullets=%d expected=%d" % (bullets, len(items)))
    else:
        skill_ok = False
        skill_detail.append("INDEX.md missing")
    checks.append(("skill reference headings and INDEX bullets == items",
                   skill_ok, "; ".join(skill_detail) if skill_detail else "ok"))
    # images must be replaced by notes, never embedded
    img_tags = 0
    notes = 0
    for html_path in sorted((out_html / "item").glob("*.html")) if (out_html / "item").is_dir() else []:
        t = html_path.read_text(encoding="utf-8", errors="ignore")
        img_tags += t.count("<img")
        notes += t.count('class="img-note"')
    expected_notes = sum(it["img_count"] for it in items)
    checks.append(("no <img> tags; image notes == replaced images (%d)" % expected_notes,
                   img_tags == 0 and notes == expected_notes,
                   "img tags=%d notes=%d" % (img_tags, notes)))
    # Forbid this builder's own local paths. Generic prefixes are not used:
    # wiki content legitimately contains them (e.g. external URLs with a
    # /home/ path segment, or documented install paths like /home/<user>/...).
    forbidden = [str(pathlib.Path.home()) + "/", tempfile.gettempdir() + "/"]
    if source_label and source_label not in ("/", ""):
        forbidden.append(source_label)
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


def build(snapshot, out_html, out_skill, force):
    global FETCHED
    fetched_at = str(snapshot.get("fetched_at") or "")
    FETCHED = fetched_at[:10] if len(fetched_at) >= 10 else (fetched_at or "取得日時不明")
    items, by_cat, excluded, dropped_anchors = assemble_items(snapshot)
    total_ns0 = len(snapshot.get("titles") or snapshot.get("pages") or [])
    prepare_output(out_html, {"index.html", "all-items.html", "README.md"},
                   {"assets", "category", "item"}, force, "reference output")
    prepare_output(out_skill, {"SKILL.md", "skill.yaml"},
                   {"reference"}, force, "skill output")
    write_reference(out_html, items, by_cat, excluded, total_ns0)
    write_skill(out_skill, items, by_cat, excluded, total_ns0)
    checks = verify_outputs(out_html, out_skill, items, by_cat,
                            str(snapshot.get("_source_label") or ""))
    for name, ok, detail in checks:
        print("%s: %s (%s)" % ("PASS" if ok else "FAIL", name, detail))
    if not all(ok for _, ok, _ in checks):
        raise SystemExit("verification failed; outputs were written for inspection")
    distinct_files = set()
    for it in items:
        distinct_files.update(it["images"])
    stats = {
        "generated": GENERATED,
        "fetched_at": snapshot.get("fetched_at", ""),
        "source_url": WIKI_URL,
        "api_url": snapshot.get("api_url", ""),
        "generator": (snapshot.get("siteinfo") or {}).get("general", {}).get("generator", ""),
        "wiki_statistics": (snapshot.get("siteinfo") or {}).get("statistics", {}),
        "total_ns0_pages": total_ns0,
        "excluded": excluded,
        "total_items": len(items),
        "by_category": dict((c, len(by_cat[c])) for c, _ in CATEGORIES),
        "images_replaced": sum(it["img_count"] for it in items),
        "anchors_dropped_missing_target": dropped_anchors,
        "distinct_files_referenced": len(distinct_files),
        "ns_counts": snapshot.get("ns_counts", {}),
        "verification": dict((name, ok) for name, ok, _ in checks),
    }
    return stats


def main(argv):
    global GENERATED
    import argparse
    parser = argparse.ArgumentParser(
        description="Regenerate nesdev-reference/ and nesdev-skill/ from the NESdev Wiki.")
    group = parser.add_mutually_exclusive_group(required=False)
    group.add_argument("--source-dir", help="snapshot directory holding snapshot.json (offline)")
    group.add_argument("--api-url", help="MediaWiki API endpoint (default: %s)" % DEFAULT_API_URL)
    parser.add_argument("--out-html", default=str(TOOL_DIR.parent / "nesdev-reference"))
    parser.add_argument("--out-skill", default=str(TOOL_DIR.parent / "nesdev-skill"))
    parser.add_argument("--date", help="generation date YYYY-MM-DD (default: today)")
    parser.add_argument("--stats-out", help="write statistics JSON to this path")
    parser.add_argument("--save-snapshot", help="live mode: also write the fetched snapshot JSON to this path")
    parser.add_argument("--delay", type=float, default=0.7,
                        help="seconds between API requests in live mode (default: 0.7)")
    parser.add_argument("--force", action="store_true",
                        help="allow overwriting even if outputs hold non-generated files")
    args = parser.parse_args(argv)
    GENERATED = args.date or datetime.date.today().isoformat()

    def progress(msg):
        print(msg, file=sys.stderr, flush=True)

    if args.source_dir:
        snapshot = load_snapshot(args.source_dir)
        snapshot["_source_label"] = str(pathlib.Path(args.source_dir).resolve())
    else:
        api_url = args.api_url or DEFAULT_API_URL
        snapshot = fetch_snapshot(api_url, args.delay, progress)
        snapshot["_source_label"] = ""
        if args.save_snapshot:
            save_snapshot(args.save_snapshot, snapshot)
            progress("saved snapshot: %s" % args.save_snapshot)
    stats = build(snapshot, args.out_html, args.out_skill, args.force)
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






