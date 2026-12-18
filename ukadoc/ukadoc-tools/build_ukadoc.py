#!/usr/bin/env python3
"""Build Javadoc-style HTML reference + skill bundled markdown from UKADOC raw .md files.

統合ツール。原稿入力1つから、人間用リファレンス（ukadoc-reference）と
Muse 用スキル（ukadoc-skill）の両成果物を1回の実行で全部再生成する。
旧2本（list/ 限定版と全範囲版）の後継であり、全範囲版の生成ロジックを土台とする。

入力・出力先はすべて引数で指定する（スクリプト内に固定パスは置かない）。
  --source-zip PATH   公式オフライン zip（ukadoc-spec-offline.zip など）
  --source-dir DIR    展開済みの原稿ツリー（Markdown 一式）
  --site-url URL      サイトから Markdown 原稿を巡回取得する
  --out-html DIR      人間用リファレンスの出力先（既定: このツールの親フォルダ/ukadoc-reference）
  --out-skill DIR     スキルの出力先（既定: このツールの親フォルダ/ukadoc-skill）
  --date YYYY-MM-DD   生成日（既定: 実行日）
  --images-zip PATH   --source-dir 時に画像を取り出す zip（省略時は原稿ツリー内の image/ を探す）
  --stats-out PATH    統計 JSON の出力先（省略時は標準出力のみ）
  --force             出力先に想定外ファイルがあっても生成物の上書きを続ける

Source: https://ukatech.shillest.net/ukadoc-spec/ (CC BY 4.0, UKADOC project)
Scope: all manuscripts — INDEX.md, manual/, descript/, list/,
       spec/, dev/, memo/, migration/. Faithful restructuring only.
使い方の詳細は同フォルダの README.md を参照。
"""
import os, re, html, json, urllib.parse, urllib.request, collections, datetime, sys

# 以下は main() で引数から決まる。固定パスは置かない。
RAW = None        # 原稿ツリーの場所（--source-zip / --site-url 時は一時フォルダ）
SITE = "https://ukatech.shillest.net/ukadoc-spec/"  # 正本サイト（--site-url 時にその URL になる）
OUT_HTML = None   # 人間用リファレンス出力先
OUT_SKILL = None  # スキル出力先
GENERATED = None  # 生成日（YYYY-MM-DD）

GROUPS = [
    ("top", "トップページ"),
    ("manual", "ファイル構成"),
    ("descript", "設定ファイル"),
    ("sakura-script", "さくらスクリプト"),
    ("propertysystem", "プロパティシステム"),
    ("shiori-event", "SHIORI Event"),
    ("shiori-event-ex", "SHIORI Event（外部）"),
    ("shiori-resource", "SHIORI Resource"),
    ("plugin-event", "PLUGIN Event"),
    ("spec", "規格"),
    ("dev", "HowTo"),
    ("memo", "その他"),
    ("migration", "移行メモ"),
]
LIST_GROUPS = {"sakura-script", "propertysystem", "shiori-event",
               "shiori-event-ex", "shiori-resource", "plugin-event"}

def group_root_index(g):
    return f"list/{g}/index.md" if g in LIST_GROUPS else f"{g}/index.md"

def group_source(g):
    if g == "top":
        return "INDEX.md"
    if g in LIST_GROUPS:
        return f"list/{g}/"
    return f"{g}/"
GROUP_IDS = {g for g, _ in GROUPS}
GROUP_LABEL = dict(GROUPS)

CREDIT_HTML = (
    '出典: <a href="https://github.com/ukatech/ukadoc-spec">UKADOC project</a> '
    '「<a href="https://ukatech.shillest.net/ukadoc-spec/">UKADOC</a>」'
    '(<a href="https://ukatech.shillest.net/ukadoc-spec/llms.txt">llms.txt</a> / 各ページの Markdown 原稿)。'
    'このリファレンスは原稿を再構成したもので、仕様の意味は原稿によります。'
    'ライセンスは <a href="https://creativecommons.org/licenses/by/4.0/deed.ja">CC BY 4.0</a> です。'
)
CREDIT_MD = (
    "出典: UKADOC project「UKADOC」 https://ukatech.shillest.net/ukadoc-spec/ "
    "(各ページの Markdown 原稿)。ライセンスは CC BY 4.0 "
    "https://creativecommons.org/licenses/by/4.0/deed.ja です。"
    "原著作者は UKADOC project です。"
)

def slug_for(path):
    # path like list/sakura-script/surface/s-ID.md -> sakura-script__surface__s-ID
    # non-list paths keep their top folder: manual/ghost.md -> manual__ghost
    p = path[:-3] if path.endswith(".md") else path
    if p.startswith("list/"):
        p = p[len("list/"):]
    return p.replace("/", "__")

def plain_title(raw):
    t = raw.strip()
    # [text](url) -> text
    t = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = t.replace("**", "").replace("`", "")  # keep underscores in titles like \__w
    t = t.strip()
    if t.startswith("`") and t.endswith("`") and len(t) >= 2:
        t = t[1:-1]
    t = re.sub(r'\*\*([^*]*)\*\*', r'\1', t)
    return t.strip()

def sort_key(title):
    t = title.lstrip("\\")
    if t.startswith("!"):
        t = t[1:]
    t = t.lstrip("\\")
    return t.lower()

def alpha_bucket(title):
    t = sort_key(title)
    if not t:
        return "#"
    c = t[0].upper()
    if "A" <= c <= "Z":
        return c
    if c.isdigit():
        return "0-9"
    return "その他"

def resolve_link(current_path, href):
    """Resolve a markdown href relative to current_path (repo path). Returns repo path or None."""
    if href.startswith("#"):
        return None
    href = href.split("#")[0]
    if not href:
        return None
    joined = urllib.parse.urljoin(current_path, href)
    joined = urllib.parse.unquote(joined)
    return joined.lstrip("/")

def site_url(repo_path):
    return urllib.parse.urljoin(SITE, urllib.parse.quote(repo_path))

# ---------- markdown -> html ----------
HELD = []
def hold(s):
    HELD.append(s)
    return f"\x00{len(HELD)-1}\x00"

def escape(s):
    return html.escape(s, quote=False)

def inline(s, current_path, item_by_path, in_item_page=True):
    # protect br tags
    s = re.sub(r'<br\s*/?>', lambda m: hold("<br>"), s)
    # escaped brackets in markdown prose: \[ \] -> literal [ ]
    s = s.replace("\\[", hold("[")).replace("\\]", hold("]"))
    # code spans: `...` or ``...``
    def code_repl(m):
        inner = m.group(2) if m.group(2) is not None else m.group(1)
        return hold("<code>" + escape(inner) + "</code>")
    s = re.sub(r'``([^`]*)``|`([^`]*)`', lambda m: code_repl(type("M", (), {"group": lambda self, i, m=m: m.group(i)})()) if False else hold("<code>" + escape(m.group(1) if m.group(1) is not None else m.group(2)) + "</code>"), s)
    # images
    def img_repl(m):
        alt, src = m.group(1), m.group(2).split()[0]
        if src.startswith("http://") or src.startswith("https://"):
            url = src
        else:
            resolved = resolve_link(current_path, src) or src
            if resolved.startswith("assets/image/"):
                # bundled locally under assets/image/ (copied from the offline zip's image/)
                url = f"\x01A\x02assets/image/{os.path.basename(resolved)}\x03"
            else:
                url = site_url(resolved)
        return hold(f'<img src="{html.escape(url, quote=True)}" alt="{html.escape(alt, quote=True)}" loading="lazy">')
    s = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', img_repl, s)
    # links
    def link_repl(m):
        text, href = m.group(1), m.group(2).strip().split()[0]
        url = rewrite_href(current_path, href, item_by_path)
        return hold(f'<a href="{html.escape(url, quote=True)}">{escape(text)}</a>')
    s = re.sub(r'\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)]+)\)', link_repl, s)
    # autolinks <http://...>
    s = re.sub(r'<((?:https?://)[^>\s]+)>', lambda m: hold(f'<a href="{html.escape(m.group(1), quote=True)}">{escape(m.group(1))}</a>'), s)
    # escape rest
    s = escape(s)
    # bold / italic / strikethrough (after escape, markers intact)
    s = re.sub(r'~~([^~]+)~~', r'<del>\1</del>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![*])\*([^*\n]+)\*(?![*])', r'<em>\1</em>', s)
    # restore <br> that came through escape? already held.
    # unescape held placeholders (nested holds: repeatedly)
    for _ in range(5):
        if "\x00" not in s:
            break
        s = re.sub(r'\x00(\d+)\x00', lambda m: HELD[int(m.group(1))], s)
    return s

def rewrite_href(current_path, href, item_by_path):
    if href.startswith("http://") or href.startswith("https://") or href.startswith("mailto:"):
        return href
    if href.startswith("#"):
        return href
    frag = ""
    if "#" in href:
        frag = "#" + href.split("#", 1)[1]
    target = resolve_link(current_path, href)
    if target is None:
        return href
    if target in item_by_path:
        # relative from item/xxx.html or category pages handled by caller depth via placeholder?
        # We emit a marker resolved later per page depth: use absolute-ish relative from root file location.
        # Item pages live in item/, category pages in category/, index at root.
        # Emit token __ITEM__<slug>__ and page renderer replaces with correct relative path.
        return f"\x01I\x02{item_by_path[target]['slug']}\x03" + frag
    if target.endswith("/index.md") or target == "index.md":
        return f"\x01C\x02{target}\x03" + frag
    if target.startswith("assets/image/"):
        return f"\x01A\x02assets/image/{os.path.basename(target)}\x03" + frag
    if target.endswith(".md"):
        return site_url(target) + frag
    # other relative (images etc. in link form)
    return site_url(target) + frag

def heading_id(text, seen):
    t = plain_title(text).lower()
    t = re.sub(r'[^\w\- ]', '', t, flags=re.UNICODE)
    t = t.strip().replace(" ", "-")
    t = re.sub(r'-+', '-', t)
    base = t or "section"
    n = seen.get(base, 0)
    seen[base] = n + 1
    return base if n == 0 else f"{base}-{n}"

LIST_RE = re.compile(r'^(\s*)([-*+]|\d+[.)])\s+(.*)$')

def render_blocks(lines, current_path, item_by_path, seen_ids):
    out = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        # fenced code
        m = re.match(r'^```(\S*)\s*$', line.strip())
        if m:
            lang = m.group(1)
            i += 1
            buf = []
            while i < n and not re.match(r'^```\s*$', lines[i].strip()):
                buf.append(lines[i]); i += 1
            i += 1  # closing
            cls = f' class="language-{html.escape(lang, quote=True)}"' if lang else ""
            out.append(f"<pre><code{cls}>" + escape("\n".join(buf)) + "</code></pre>")
            continue
        # admonition: !!! type "title" + indented body
        madm = re.match(r'^(\s*)!!!\s+(\S+)\s*(?:"([^"]*)")?\s*$', line)
        if madm:
            base_indent = len(madm.group(1))
            atype = madm.group(2)
            atitle = madm.group(3) or atype
            i += 1
            buf = []
            while i < n:
                bl = lines[i]
                if not bl.strip():
                    j = i + 1
                    while j < n and not lines[j].strip():
                        j += 1
                    if j < n and (len(lines[j]) - len(lines[j].lstrip())) > base_indent:
                        buf.append(""); i += 1; continue
                    break
                if (len(bl) - len(bl.lstrip())) > base_indent:
                    buf.append(bl); i += 1; continue
                break
            indents = [len(x) - len(x.lstrip()) for x in buf if x.strip()]
            mi = min(indents) if indents else 0
            dedented = [(x[mi:] if len(x) >= mi else x.lstrip()) for x in buf]
            inner = render_blocks(dedented, current_path, item_by_path, seen_ids)
            out.append(f'<div class="admonition admonition-{html.escape(atype, quote=True)}"><p class="admonition-title">{escape(atitle)}</p>{inner}</div>')
            continue
        # heading
        m = re.match(r'^(#{1,6})\s+(.*)$', line)
        if m:
            lvl = len(m.group(1)) + 1  # body H2->h3 (page h1 + section h2 reserved)
            lvl = min(lvl, 6)
            hid = heading_id(m.group(2), seen_ids)
            out.append(f'<h{lvl} id="{hid}">' + inline(m.group(2).strip(), current_path, item_by_path) + f"</h{lvl}>")
            i += 1
            continue
        # hr
        if re.match(r'^\s*(-{3,}|\*{3,}|_{3,})\s*$', line):
            out.append("<hr>"); i += 1; continue
        # blockquote
        if line.lstrip().startswith(">"):
            buf = []
            while i < n and lines[i].lstrip().startswith(">"):
                buf.append(re.sub(r'^\s*>\s?', '', lines[i])); i += 1
            inner = render_blocks(buf, current_path, item_by_path, seen_ids)
            out.append("<blockquote>" + inner + "</blockquote>")
            continue
        # table
        if line.strip().startswith("|") and i + 1 < n and re.match(r'^\s*\|?[\s:|-]+\|[\s:|-]*$', lines[i+1]) and "-" in lines[i+1]:
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            cols = len(header)
            thead = "".join(f"<th>{inline(c, current_path, item_by_path)}</th>" for c in header)
            trs = ""
            for r in rows:
                r = (r + [""] * cols)[:cols]
                trs += "<tr>" + "".join(f"<td>{inline(c, current_path, item_by_path)}</td>" for c in r) + "</tr>"
            out.append(f"<table><thead><tr>{thead}</tr></thead><tbody>{trs}</tbody></table>")
            continue
        # list
        if LIST_RE.match(line):
            html_list, i = render_list(lines, i, current_path, item_by_path, seen_ids)
            out.append(html_list)
            continue
        # indented code (4 spaces) not in list context
        if line.startswith("    ") and (i == 0 or not lines[i-1].strip()):
            buf = []
            while i < n and (lines[i].startswith("    ") or not lines[i].strip()):
                buf.append(lines[i][4:] if lines[i].startswith("    ") else ""); i += 1
            while buf and not buf[-1].strip():
                buf.pop()
            out.append("<pre><code>" + escape("\n".join(buf)) + "</code></pre>")
            continue
        # raw html block: pass through lines starting with <
        if re.match(r'^\s*<[A-Za-z/]', line):
            buf = []
            while i < n and lines[i].strip():
                buf.append(lines[i]); i += 1
            out.append("\n".join(buf))
            continue
        # paragraph: collect until blank or block start
        buf = [line]; i += 1
        while i < n and lines[i].strip():
            nxt = lines[i]
            if re.match(r'^#{1,6}\s', nxt) or re.match(r'^```', nxt.strip()) or LIST_RE.match(nxt) or nxt.lstrip().startswith(">") or re.match(r'^\s*(-{3,}|\*{3,})\s*$', nxt) or re.match(r'^\s*!!!\s', nxt):
                break
            if nxt.strip().startswith("|") and i + 1 < n and "-" in lines[i+1] and "|" in lines[i+1]:
                break
            buf.append(nxt); i += 1
        text = "\n".join(x.strip() for x in buf)
        out.append("<p>" + inline(text, current_path, item_by_path) + "</p>")
    return "\n".join(out)

def render_list(lines, i, current_path, item_by_path, seen_ids):
    n = len(lines)
    first = LIST_RE.match(lines[i])
    base_indent = len(first.group(1))
    ordered = bool(re.match(r'\d', first.group(2)))
    items = []  # each: list of lines (first line content + continuations/subblocks)
    while i < n:
        line = lines[i]
        if not line.strip():
            # peek: blank inside list if next nonblank is list item at >= base or indented continuation
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n:
                mm = LIST_RE.match(lines[j])
                if mm and len(mm.group(1)) >= base_indent:
                    i = j
                    continue
                if len(lines[j]) - len(lines[j].lstrip()) > base_indent:
                    i = j
                    continue
            break
        m = LIST_RE.match(line)
        if m and len(m.group(1)) == base_indent and bool(re.match(r'\d', m.group(2))) == ordered:
            items.append([m.group(3)]); i += 1; continue
        if m and len(m.group(1)) > base_indent and items:
            items[-1].append(line); i += 1; continue
        if (len(line) - len(line.lstrip())) > base_indent and items:
            items[-1].append(line); i += 1; continue
        if m and len(m.group(1)) < base_indent:
            break
        if items and not m:
            # continuation line at same level (wrapped paragraph)
            items[-1].append(line.strip()); i += 1; continue
        break
    tag = "ol" if ordered else "ul"
    parts = [f"<{tag}>"]
    for it in items:
        # split first line vs subblocks
        first_text = it[0]
        rest = it[1:]
        # sublist detection inside rest
        sub_html = ""
        extra_lines = []
        k = 0
        while k < len(rest):
            if LIST_RE.match(rest[k]):
                sub, k2 = render_list_dedented(rest, k, current_path, item_by_path, seen_ids)
                sub_html += sub; k = k2
            else:
                extra_lines.append(rest[k]); k += 1
        body = inline(first_text, current_path, item_by_path)
        if extra_lines:
            if any(x.strip().startswith("|") or x.strip().startswith("```") or re.match(r'^\s*!!!\s', x) or re.match(r'^#{1,6}\s', x.strip()) for x in extra_lines):
                # table (or other blocks) inside a list item: render as blocks
                body += render_blocks(extra_lines, current_path, item_by_path, seen_ids)
            else:
                extra_text = " ".join(x.strip() for x in extra_lines if x.strip())
                if extra_text:
                    body += " " + inline(extra_text, current_path, item_by_path)
        parts.append(f"<li>{body}{sub_html}</li>")
    parts.append(f"</{tag}>")
    return "\n".join(parts), i

def render_list_dedented(lines, i, current_path, item_by_path, seen_ids):
    # normalize indents: strip min indent of this sublist block
    block = []
    j = i
    indents = []
    while j < len(lines):
        if LIST_RE.match(lines[j]):
            indents.append(len(LIST_RE.match(lines[j]).group(1)))
        block.append(lines[j]); j += 1
        if j < len(lines) and not lines[j].strip():
            block.append(lines[j]); j += 1
    # Instead: collect contiguous segment, dedent, reuse render_list via render_blocks on segment is simpler,
    # but render_list expects lines list; emulate: find segment end by scanning with render_list logic is complex.
    # Simpler: segment = from i while lines are list items or continuations belonging to sublist (indent>0 handled by caller rest already sublist-only region approximations)
    # We take lines until a non-list line with indent 0 that is not blank.
    seg = []
    k = i
    while k < len(lines):
        l = lines[k]
        if not l.strip():
            # lookahead
            kk = k + 1
            while kk < len(lines) and not lines[kk].strip():
                kk += 1
            if kk < len(lines) and LIST_RE.match(lines[kk]):
                seg.append(l); k += 1; continue
            break
        if LIST_RE.match(l) or (len(l) - len(l.lstrip())) > 0:
            seg.append(l); k += 1; continue
        break
    if indents:
        mi = min(indents)
        seg2 = [ (x[mi:] if len(x) >= mi else x.lstrip()) for x in seg]
    else:
        seg2 = seg
    h, _ = render_list(seg2, 0, current_path, item_by_path, seen_ids)
    return h, i + len(seg)

# ---------- parse source pages ----------
def read_raw(path):
    with open(os.path.join(RAW, path), encoding="utf-8") as f:
        return f.read()

def parse_index_links(path):
    """Links in order from an index.md, plus title & preamble lines."""
    text = read_raw(path)
    lines = text.splitlines()
    title = ""
    for l in lines:
        if l.startswith("# "):
            title = plain_title(l[2:]); break
    links = []
    for m in re.finditer(r'\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)]+)\)', text):
        href = m.group(2).strip().split()[0]
        if href.startswith("http") or href.startswith("#"):
            continue
        target = resolve_link(path, href)
        if target:
            links.append((m.group(1), target))
    return title, links, lines

def group_of(repo):
    if repo == "INDEX.md":
        return "top"
    top = repo.split("/")[0]
    if top == "list":
        return repo.split("/")[1]
    return top

def collect_items():
    items = {}  # repo path -> dict
    tops = ["list", "manual", "descript", "spec", "dev", "memo", "migration"]
    repos = []
    for top in tops:
        base = os.path.join(RAW, top)
        for root, dirs, files in os.walk(base):
            dirs.sort()
            for fn in sorted(files):
                if fn.endswith(".md") and fn != "index.md":
                    repos.append(os.path.relpath(os.path.join(root, fn), RAW).replace(os.sep, "/"))
    # top page INDEX.md is an item too
    if os.path.exists(os.path.join(RAW, "INDEX.md")):
        repos.append("INDEX.md")
    for repo in repos:
        full = os.path.join(RAW, repo)
        fn = os.path.basename(repo)
        text = open(full, encoding="utf-8").read()
        lines = text.splitlines()
        title_raw = ""
        for l in lines:
            if l.startswith("# "):
                title_raw = l[2:].strip(); break
        items[repo] = {
            "path": repo,
            "slug": slug_for(repo),
            "title_raw": title_raw,
            "title": plain_title(title_raw) if title_raw else fn[:-3],
            "group": group_of(repo),
            "text": text,
            "lines": lines,
        }
    return items

def subgroup_of(path):
    parts = path.split("/")
    # list/<group>/<sub>/<file> -> sub ; list/<group>/<file> -> group ; others -> top folder
    if len(parts) >= 4 and parts[0] == "list":
        return "/".join(parts[1:3])
    if len(parts) >= 2:
        return parts[1] if parts[0] == "list" else parts[0]
    return "top"

SYNTH_CATS = [
    ("top/index.md", "トップページ"),
    ("manual/index.md", "ファイル構成"),
    ("descript/index.md", "設定ファイル"),
    ("spec/index.md", "規格"),
    ("dev/index.md", "HowTo"),
    ("memo/index.md", "その他"),
    ("migration/index.md", "移行メモ"),
]
DESCRIPT_STARTS = [
    "descript/ghost/index.md", "descript/shell/index.md",
    "descript/shell-surfaces/index.md", "descript/shell-surfacetable/index.md",
    "descript/balloon/index.md", "descript/plugin/index.md",
    "descript/headline/index.md", "descript/install/index.md",
]
SPEC_STARTS = [
    "spec/shiori3/index.md", "spec/sstp/index.md", "spec/saori-ex/index.md",
    "spec/fmo-mutex/index.md", "spec/web/index.md", "spec/update-file/index.md",
]
EXPLICIT_ORDER = [
    "INDEX.md",
    "manual/directory.md", "manual/ghost.md", "manual/shell.md",
    "manual/owner-draw-menu.md", "manual/install.md", "manual/update.md",
    "manual/translator.md", "manual/balloon.md",
    "dev/nar.md", "dev/update.md", "dev/shell.md", "dev/bind.md",
    "dev/ownerdraw.md", "dev/shell-error.md",
    "memo/shiori-event.md", "memo/memo.md",
    "migration/README.md",
]

def build_order(items):
    """Order per group by traversing index.md 一覧 recursively; explicit orders for
    index-less tops; orphans appended by path."""
    ordered_paths = []
    seen = set()
    cat_pages = {}  # index repo path -> {title, preamble_lines, children:[paths], subcats:[index paths]}
    for sp, st in SYNTH_CATS:
        cat_pages[sp] = {"title": st, "preamble": [], "children": [], "subcats": [], "path": sp}
    def walk_index(index_path):
        if index_path in cat_pages:
            return
        if not os.path.exists(os.path.join(RAW, index_path)):
            return
        title, links, lines = parse_index_links(index_path)
        # preamble: lines before '## 一覧'
        pre = []
        for l in lines:
            if re.match(r'^##\s*一覧', l):
                break
            pre.append(l)
        # drop H1 from preamble
        pre = [l for l in pre if not l.startswith("# ")]
        cat_pages[index_path] = {"title": title or index_path, "preamble": pre, "children": [], "subcats": [], "path": index_path}
        for _label, target in links:
            if target.endswith("/index.md") or target.endswith("index.md"):
                if target in items:
                    continue
                cat_pages[index_path]["subcats"].append(target)
                walk_index(target)
            elif target in items:
                # only order items of the same group here; cross-group links are
                # ordered by their own group's index (or explicit/orphan handling)
                if items[target]["group"] != group_of(index_path):
                    continue
                if target not in seen:
                    seen.add(target)
                    ordered_paths.append(target)
                    cat_pages[index_path]["children"].append(target)
            # else: link to item in another top / missing: ignore for ordering here
    for g in ("sakura-script", "propertysystem", "shiori-event",
              "shiori-event-ex", "shiori-resource", "plugin-event"):
        walk_index(f"list/{g}/index.md")
    for sp in DESCRIPT_STARTS:
        walk_index(sp)
    for sp in SPEC_STARTS:
        walk_index(sp)
    cat_pages["descript/index.md"]["subcats"] = list(DESCRIPT_STARTS)
    cat_pages["spec/index.md"]["subcats"] = list(SPEC_STARTS)
    # index-less tops in INDEX.md order
    for p in EXPLICIT_ORDER:
        if p in items and p not in seen:
            seen.add(p)
            ordered_paths.append(p)
    # orphans
    orphans = sorted(set(items.keys()) - seen)
    for p in orphans:
        ordered_paths.append(p)
    # prev/next within group order
    by_group = collections.defaultdict(list)
    for p in ordered_paths:
        by_group[items[p]["group"]].append(p)
    prevnext = {}
    for g, lst in by_group.items():
        for idx, p in enumerate(lst):
            prevnext[p] = {
                "prev": lst[idx-1] if idx > 0 else None,
                "next": lst[idx+1] if idx < len(lst)-1 else None,
            }
    # assign category index path per item: nearest ancestor index.md
    def cat_for(path):
        if path == "INDEX.md":
            return "top/index.md"
        d = os.path.dirname(path)
        cand = f"{d}/index.md" if d else "index.md"
        if cand in cat_pages:
            return cand
        # walk up
        while "/" in d:
            d = d.rsplit("/", 1)[0]
            cand = f"{d}/index.md"
            if cand in cat_pages:
                return cand
        g = items[path]["group"]
        if f"list/{g}/index.md" in cat_pages:
            return f"list/{g}/index.md"
        return f"{g}/index.md"
    for p, it in items.items():
        it["cat_index"] = cat_for(p)
        it["subgroup"] = subgroup_of(p)
    # Rebuild children from cat_index so each item appears exactly once,
    # in ordered order, under its nearest-index category (cross-links from
    # other indexes may have appended it elsewhere during the walk).
    for cat in cat_pages.values():
        cat["children"] = []
    for p in ordered_paths:
        ci = items[p]["cat_index"]
        if ci in cat_pages:
            cat_pages[ci]["children"].append(p)
    for cp, cat in cat_pages.items():
        deduped = []
        for sc in cat.get("subcats", []):
            if sc in cat_pages and sc != cp and sc not in deduped:
                deduped.append(sc)
        cat["subcats"] = deduped
    return ordered_paths, cat_pages, prevnext, orphans, by_group

def is_example_heading(hname):
    h = hname.strip()
    return h in ("記述例", "使用例") or "記述例" in h or "サンプル" in h

def split_item(it, item_by_path):
    lines = it["lines"]
    category = None
    support = None
    default = None
    desc_lines = []
    example_lines = []
    refs = []  # (name, rest_text_lines)
    section = "desc"  # desc | example
    current_ref = None
    def flush_ref():
        nonlocal current_ref
        if current_ref is not None:
            refs.append(current_ref); current_ref = None
    i = 0
    # skip H1
    while i < len(lines) and not lines[i].startswith("# "):
        if lines[i].strip():
            desc_lines.append(lines[i])  # leading non-H1 content (rare)
        i += 1
    i += 1  # skip H1
    in_fence = False
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            in_fence = not in_fence
            (example_lines if section == "example" else desc_lines).append(line)
            i += 1; continue
        if not in_fence:
            mcat = re.match(r'^\*\*カテゴリ:\*\*\s*(.*)$', line.strip())
            if mcat:
                category = mcat.group(1).strip(); i += 1; continue
            msup = re.match(r'^\*\*対応:\*\*\s*(.*)$', line.strip())
            if msup:
                support = msup.group(1).strip(); i += 1; continue
            mdef = re.match(r'^\*\*既定値:\*\*\s*(.*)$', line.strip())
            if mdef:
                default = mdef.group(1).strip(); i += 1
                # multi-line default: continuation lines while the value ends with <br />
                while re.search(r'<br\s*/?>\s*$', default) and i < len(lines):
                    nxt = lines[i]
                    if not nxt.strip() or re.match(r'^\*\*(対応|カテゴリ):', nxt.strip()) or re.match(r'^##\s', nxt):
                        break
                    default = default + " " + nxt.strip(); i += 1
                continue
            mh = re.match(r'^##\s+(.*)$', line)
            if mh:
                flush_ref()
                hname = mh.group(1).strip()
                if is_example_heading(hname):
                    section = "example"
                else:
                    # keep heading inside description block (rendered as h3)
                    section = "desc"
                    desc_lines.append(line)
                i += 1; continue
            # Reference extraction only in desc section
            if section == "desc":
                mref = re.match(r'^\s*[-*]\s*\*\*(Reference[^*\n]*)\*\*\s*[:：]?\s*(.*)$', line)
                if mref:
                    flush_ref()
                    current_ref = [mref.group(1).strip(), [mref.group(2).strip()]]
                    i += 1; continue
                mref2 = re.match(r'^\*\*(Reference[^*\n]*)\*\*\s*[:：]?\s*(.*)$', line.strip())
                if mref2 and not line.startswith("-") and not line.startswith("*") or (mref2 and line.strip().startswith("**Reference")):
                    flush_ref()
                    current_ref = [mref2.group(1).strip(), [mref2.group(2).strip()]]
                    i += 1; continue
                if current_ref is not None:
                    if line.strip() == "":
                        # blank ends ref block? keep collecting if next is indented continuation handled below by peek
                        flush_ref(); desc_lines.append(line); i += 1; continue
                    if line.startswith(" ") or line.startswith("\t"):
                        current_ref[1].append(line.strip()); i += 1; continue
                    flush_ref()
                    # fall through to normal handling
        (example_lines if section == "example" else desc_lines).append(line)
        i += 1
    flush_ref()
    # strip leading/trailing blanks
    while desc_lines and not desc_lines[0].strip():
        desc_lines.pop(0)
    while desc_lines and not desc_lines[-1].strip():
        desc_lines.pop()
    while example_lines and not example_lines[0].strip():
        example_lines.pop(0)
    while example_lines and not example_lines[-1].strip():
        example_lines.pop()
    it["category"] = category
    it["support"] = support
    it["default"] = default
    it["desc_lines"] = desc_lines
    it["example_lines"] = example_lines
    it["refs"] = [(name, " ".join(x for x in rests if x)) for name, rests in refs]
    # internal links (related): from full text
    related = []
    seen_r = set()
    for m in re.finditer(r'\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)]+)\)', it["text"]):
        href = m.group(2).strip().split()[0]
        if href.startswith("http") or href.startswith("#"):
            continue
        t = resolve_link(it["path"], href)
        if t in item_by_path and t != it["path"] and t not in seen_r:
            seen_r.add(t); related.append(t)
    it["related"] = related
    # syntax tokens: bracket contents top-level split
    it["tokens"] = syntax_tokens(it["title"])
    return it

def syntax_tokens(title):
    # find outermost [...] content
    start = title.find("[")
    if start == -1:
        return []
    depth = 0; end = -1
    for idx in range(start, len(title)):
        if title[idx] == "[":
            depth += 1
        elif title[idx] == "]":
            depth -= 1
            if depth == 0:
                end = idx; break
    if end == -1:
        return []
    inner = title[start+1:end]
    toks = []; depth = 0; cur = ""
    for ch in inner:
        if ch == "," and depth == 0:
            toks.append(cur.strip()); cur = ""
        else:
            if ch == "[": depth += 1
            elif ch == "]": depth -= 1
            cur += ch
    if cur.strip():
        toks.append(cur.strip())
    return toks

def is_sakura(it):
    return it["group"] == "sakura-script" and it["title"].startswith("\\")

# ---------- HTML page builders ----------
CSS = ':root{--sans-font:-apple-system, BlinkMacSystemFont, "Avenir Next", Avenir, "Nimbus Sans L", Roboto, "Noto Sans", "Segoe UI", Arial, Helvetica, "Helvetica Neue", sans-serif;--serif-font:ui-serif, Georgia, Cambria, "Times New Roman", Times, serif;--mono-font:Consolas, Menlo, Monaco, "Andale Mono", "Ubuntu Mono", monospace;--standard-border-radius:5px;--border-width:1px;--bg:#fff;--accent-bg:#f5f7ff;--text:#212121;--text-light:#585858;--border:#898ea4;--accent:#0d47a1;--accent-hover:#1266e2;--accent-text:var(--bg);--code:#d81b60;--preformatted:#444;--marked:#fd3;--disabled:#efefef}@media (prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#212121;--accent-bg:#2b2b2b;--text:#dcdcdc;--text-light:#ababab;--accent:#ffb300;--accent-hover:#ffe099;--accent-text:var(--bg);--code:#f06292;--preformatted:#ccc;--disabled:#111}img,video{opacity:.8}}*,:before,:after{box-sizing:border-box}textarea,select,input,progress{-webkit-appearance:none;-moz-appearance:none;appearance:none}html{font-family:var(--sans-font);scroll-behavior:smooth}body{color:var(--text);background-color:var(--bg);grid-template-columns:1fr min(45rem,90%) 1fr;margin:0;font-size:1.15rem;line-height:1.5;display:grid}body>*{grid-column:2}body>header{background-color:var(--accent-bg);border-bottom:var(--border-width) solid var(--border);text-align:center;grid-column:1/-1;padding:0 .5rem 2rem}body>header>:only-child{margin-block-start:2rem}body>header h1{max-width:1200px;margin:1rem auto}body>header p{max-width:40rem;margin:1rem auto}main{padding-top:1.5rem}body>footer{color:var(--text-light);text-align:center;border-top:var(--border-width) solid var(--border);margin-top:4rem;padding:2rem 1rem 1.5rem;font-size:.9rem}h1{font-size:3rem}h2{margin-top:3rem;font-size:2.6rem}h3{margin-top:3rem;font-size:2rem}h4{font-size:1.44rem}h5{font-size:1.15rem}h6{font-size:.96rem}p{margin:1.5rem 0}p,h1,h2,h3,h4,h5,h6{overflow-wrap:break-word}h1,h2,h3{line-height:1.1}@media only screen and (width<=720px){h1{font-size:2.5rem}h2{font-size:2.1rem}h3{font-size:1.75rem}h4{font-size:1.25rem}}a,a:visited{color:var(--accent)}a:hover{text-decoration:none}button,.button,a.button,input[type=submit],input[type=reset],input[type=button]{border:var(--border-width) solid var(--accent);background-color:var(--accent);color:var(--accent-text);padding:.5em;line-height:normal;text-decoration:none}.button[aria-disabled=true],input:disabled,textarea:disabled,select:disabled,button[disabled]{cursor:not-allowed;background-color:var(--disabled);border-color:var(--disabled);color:var(--text-light)}input[type=range]{padding:0}abbr[title]{cursor:help;text-decoration-line:underline;text-decoration-style:dotted}button:enabled:hover,.button:not([aria-disabled=true]):hover,input[type=submit]:enabled:hover,input[type=reset]:enabled:hover,input[type=button]:enabled:hover{background-color:var(--accent-hover);border-color:var(--accent-hover);cursor:pointer}.button:focus-visible,button:focus-visible:where(:enabled),input:enabled:focus-visible:where([type=submit],[type=reset],[type=button]){outline:2px solid var(--accent);outline-offset:1px}header nav{padding:1rem 0 0;font-size:1rem;line-height:2}header nav ul,header nav ol{flex-flow:wrap;place-content:space-around center;align-items:center;margin:0;padding:0;list-style-type:none;display:flex}header nav ul li,header nav ol li{display:inline-block}header nav a,header nav a:visited{border:var(--border-width) solid var(--border);border-radius:var(--standard-border-radius);color:var(--text);margin:0 .5rem 1rem;padding:.1rem 1rem;text-decoration:none;display:inline-block}header nav a:hover,header nav a.current,header nav a[aria-current=page],header nav a[aria-current=true]{background:var(--bg);border-color:var(--accent);color:var(--accent);cursor:pointer}@media only screen and (width<=720px){header nav a{border:none;padding:0;line-height:1;text-decoration:underline}header nav a.current{background:0 0}}aside,details,pre,progress{background-color:var(--accent-bg);border:var(--border-width) solid var(--border);border-radius:var(--standard-border-radius);margin-bottom:1rem}aside{float:right;width:30%;margin-inline-start:15px;padding:0 15px;font-size:1rem}[dir=rtl] aside{float:left}@media only screen and (width<=720px){aside{float:none;width:100%;margin-inline-start:0}}article,fieldset,dialog{border:var(--border-width) solid var(--border);border-radius:var(--standard-border-radius);margin-bottom:1rem;padding:1rem}article h2:first-child,section h2:first-child,article h3:first-child,section h3:first-child{margin-top:1rem}section{border-top:var(--border-width) solid var(--border);border-bottom:var(--border-width) solid var(--border);margin:3rem 0;padding:2rem 1rem}section+section,section:first-child{border-top:0;padding-top:0}section+section{margin-top:0}section:last-child{border-bottom:0;padding-bottom:0}details{padding:.7rem 1rem}summary{cursor:pointer;word-break:break-word;margin:-.7rem -1rem;padding:.7rem 1rem;font-weight:700}details[open]>summary+*{margin-top:0}details[open]>summary{margin-bottom:.5rem}details[open]>:last-child{margin-bottom:0}details h2:first-of-type{margin-top:0}table{border-collapse:collapse;margin:1.5rem 0}figure>table{width:max-content;margin:0}td,th{border:var(--border-width) solid var(--border);text-align:start;padding:.5rem}th{background-color:var(--accent-bg);font-weight:700}tr:nth-child(2n){background-color:var(--accent-bg)}table caption{margin-bottom:.5rem;font-weight:700}textarea,select,input,button,.button{font-size:inherit;border-radius:var(--standard-border-radius);box-shadow:none;max-width:100%;margin-bottom:.5rem;padding:.5em;font-family:inherit;display:inline-block}textarea,select,input{color:var(--text);background-color:var(--bg);border:var(--border-width) solid var(--border)}label{display:block}textarea:not([cols]){width:100%}select:not([multiple]){background-image:linear-gradient(45deg, transparent 49%, var(--text) 51%), linear-gradient(135deg, var(--text) 51%, transparent 49%);background-position:calc(100% - 15px),calc(100% - 10px);background-repeat:no-repeat;background-size:5px 5px,5px 5px;padding-inline-end:25px}[dir=rtl] select:not([multiple]){background-position:10px,15px}input[type=checkbox],input[type=radio]{vertical-align:middle;width:min-content;position:relative}input[type=checkbox]+label,input[type=radio]+label{display:inline-block}input[type=radio]{border-radius:100%}input[type=checkbox]:checked,input[type=radio]:checked{background-color:var(--accent)}input[type=checkbox]:checked:after{content:" ";border-right:solid var(--bg) .08em;border-bottom:solid var(--bg) .08em;background-color:#0000;border-radius:0;width:.2em;height:.4em;font-size:1.8em;position:absolute;top:.04em;left:.18em;transform:rotate(45deg)}input[type=radio]:checked:after{content:" ";background-color:var(--bg);border-radius:100%;width:.3em;height:.3em;font-size:1.8em;position:absolute;top:.125em;left:.125em}@media only screen and (width<=720px){textarea,select,input{width:100%}}input[type=color]{height:2.5rem;padding:.2rem}input[type=file]{border:0}hr{height:var(--border-width);background:var(--border);border:none;margin:1rem auto}mark{border-radius:var(--standard-border-radius);background-color:var(--marked);color:#000;padding:2px 5px}mark a{color:var(--accent)}img,video{border-radius:var(--standard-border-radius);max-width:100%;height:auto}figure{margin:0;display:block;overflow-x:auto}figure>img,figure>picture>img{margin-inline:auto;display:block}figcaption{text-align:center;color:var(--text-light);margin-block:1rem;font-size:.9rem;position:sticky;left:0}blockquote{border-inline-start:.35rem solid var(--accent);color:var(--text-light);margin-block:2rem;margin-inline:2rem 0;padding:.4rem .8rem;font-style:italic}cite{color:var(--text-light);font-size:.9rem;font-style:normal}dt{color:var(--text-light)}code,pre,pre span,kbd,samp{font-family:var(--mono-font);color:var(--code)}kbd{color:var(--preformatted);border:var(--border-width) solid var(--preformatted);border-bottom:3px solid var(--preformatted);border-radius:var(--standard-border-radius);padding:.1rem .4rem}pre{max-width:100%;color:var(--preformatted);padding:1rem 1.4rem;overflow:auto}pre code{color:var(--preformatted);background:0 0;margin:0;padding:0}progress{width:100%}progress:indeterminate{background-color:var(--accent-bg)}progress::-webkit-progress-bar{border-radius:var(--standard-border-radius);background-color:var(--accent-bg)}progress::-webkit-progress-value{border-radius:var(--standard-border-radius);background-color:var(--accent)}progress::-moz-progress-bar{border-radius:var(--standard-border-radius);background-color:var(--accent);transition-property:width;transition-duration:.3s}progress:indeterminate::-moz-progress-bar{background-color:var(--accent-bg)}dialog{background-color:var(--bg);max-width:40rem;margin:auto}dialog::backdrop{background-color:var(--bg);opacity:.8}dialog h2:first-of-type{margin-top:0}@media only screen and (width<=720px){dialog{max-width:calc(100vw - 2rem)}}sup,sub{vertical-align:baseline;position:relative}sup{top:-.4em}sub{top:.3em}.notice{background:var(--accent-bg);border:var(--border-width) solid var(--border);border-radius:var(--standard-border-radius);margin:2rem 0;padding:1.5rem}div.notice p:first-of-type{margin-top:0}div.notice p:last-of-type{margin-bottom:0}@media print{@page{margin:1cm}body{display:block}body>header{background-color:unset}body>header nav,body>footer{display:none}article{border:none;padding:0}a[href^=http]:after{content:" <" attr(href) ">"}abbr[title]:after{content:" (" attr(title) ")"}a{text-decoration:none}p{widows:3;orphans:3}hr{border-top:var(--border-width) solid var(--border)}mark{border:var(--border-width) solid var(--border)}figure{break-inside:avoid}pre code{white-space:pre-wrap}}'

SEARCH_JS = r"""
document.addEventListener('DOMContentLoaded', function () {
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

def cat_slug_for_index(index_path):
    # list/shiori-event/boot-close-change/index.md -> shiori-event__boot-close-change
    # descript/ghost/descript-txt/index.md -> descript__ghost__descript-txt ; manual/index.md -> manual
    p = index_path
    if p.startswith("list/"):
        p = p[5:]
    if p.endswith("/index.md"):
        p = p[:-len("/index.md")]
    elif p == "index.md":
        p = "index"
    return p.replace("/", "__")

def fix_tokens(html_str, depth, item_by_path, cat_pages):
    """Replace internal-link tokens with relative links for a page at given depth.
    depth: 0 = root (index.html), 1 = in item/ or category/ subdir.
    Only tokens actually present are replaced (fast for 1275 pages)."""
    prefix = "" if depth == 0 else "../"
    s = html_str
    if "\x01I\x02" in s:
        slugs = set(re.findall(r'\x01I\x02([^\x03]*)\x03', s))
        for slug in slugs:
            s = s.replace(f"\x01I\x02{slug}\x03", f"{prefix}item/{urllib.parse.quote(slug)}.html")
    if "\x01C\x02" in s:
        targets = set(re.findall(r'\x01C\x02([^\x03]*)\x03', s))
        for t in targets:
            if t in cat_pages:
                repl = f"{prefix}category/{urllib.parse.quote(cat_slug_for_index(t))}.html"
            else:
                # index outside the bundled scope (e.g. spec/): link to the original site
                repl = site_url(t)
            s = s.replace(f"\x01C\x02{t}\x03", repl)
    if "\x01A\x02" in s:
        for p in set(re.findall(r'\x01A\x02([^\x03]*)\x03', s)):
            s = s.replace(f"\x01A\x02{p}\x03", f"{prefix}{p}")
    return s

def page_shell(title_plain, body_html, depth=1, crumbs_html="", head_extra=""):
    prefix = "" if depth == 0 else "../"
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title_plain)} | UKADOC リファレンス</title>
<link rel="stylesheet" href="{prefix}assets/style.css">
{head_extra}
</head>
<body>
<div class="wrap">
<header class="top">
<div class="crumbs">{crumbs_html}</div>
</header>
{body_html}
<footer>
<p>{CREDIT_HTML}</p>
<p>原稿: <a href="https://ukatech.shillest.net/ukadoc-spec/">https://ukatech.shillest.net/ukadoc-spec/</a> ／ 生成日: {GENERATED}</p>
</footer>
</div>
</body>
</html>
"""

def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def render_md_lines(lines, current_path, item_by_path, seen_ids=None):
    if seen_ids is None:
        seen_ids = {}
    return render_blocks(lines, current_path, item_by_path, seen_ids)

def item_link_html(it, item_by_path, cat_pages, depth=1):
    prefix = "../" if depth == 1 else ""
    # for sakura code titles show as code
    title_html = html.escape(it["title"])
    if it["title"].startswith("\\"):
        title_html = f"<code>{title_html}</code>"
    return f'<a href="{prefix}item/{urllib.parse.quote(it["slug"])}.html">{title_html}</a>'

def first_sentence(it):
    for line in it.get("desc_lines", []):
        t = line.strip()
        if not t or t.startswith("#") or t.startswith("|") or t.startswith("```"):
            continue
        t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
        t = t.replace("**", "").replace("`", "").strip()
        if not t:
            continue
        m = re.match(r"^.*?[。．]", t)
        return m.group(0) if m else t
    return ""

def build_item_page(it, item_by_path, cat_pages, prevnext):
    group_label = GROUP_LABEL[it["group"]]
    cat = cat_pages.get(it["cat_index"], {"title": group_label})
    cat_href = f"../category/{urllib.parse.quote(cat_slug_for_index(it['cat_index']))}.html"
    crumbs = f'<a href="../index.html">UKADOC リファレンス</a> ／ <a href="../all-items.html">索引</a> ／ <a href="{cat_href}">{html.escape(cat["title"])}</a> ／ {html.escape(it["title"])}'
    tag = ""
    if it["group"] == "sakura-script":
        tag = "さくらスクリプト"
    elif it["group"] in ("shiori-event", "shiori-event-ex", "plugin-event"):
        tag = "イベント"
    elif it["group"] == "shiori-resource":
        tag = "SHIORI Resource"
    elif it["group"] == "propertysystem":
        tag = "プロパティシステム"
    elif it["group"] == "manual":
        tag = "ファイル構成"
    elif it["group"] == "descript":
        tag = "設定ファイル"
    elif it["group"] == "spec":
        tag = "規格"
    elif it["group"] == "dev":
        tag = "HowTo"
    elif it["group"] == "memo":
        tag = "その他"
    elif it["group"] == "migration":
        tag = "移行メモ"
    elif it["group"] == "top":
        tag = "トップページ"
    meta_bits = []
    if it.get("category"):
        meta_bits.append(f"<strong>カテゴリ:</strong> {html.escape(it['category'])}")
    meta_bits.append(f"<strong>分類:</strong> {html.escape(group_label)}" + (f" ／ {html.escape(cat['title'])}" if cat["title"] != group_label else ""))
    if it.get("default"):
        meta_bits.append(f"<strong>既定値:</strong> {inline(it['default'], it['path'], item_by_path)}")
    if it.get("support"):
        meta_bits.append(f"<strong>対応:</strong> {html.escape(it['support'])}")
    meta_bits.append(f"<strong>原稿:</strong> <a href=\"{site_url(it['path'])}\">{html.escape(it['path'])}</a>")
    meta_html = '<div class="meta">' + "<br>\n".join(meta_bits) + "</div>"
    title_display = html.escape(it["title"])
    if it["title"].startswith("\\"):
        title_display = f"<code>{title_display}</code>"
    h1 = f'<h1>{title_display} <span class="tag">[{html.escape(tag)}]</span></h1>' if tag else f"<h1>{title_display}</h1>"

    # 書式
    if it["title"].startswith("\\"):
        syntax_html = f'<div class="syntax">{html.escape(it["title"])}</div>'
    elif it.get("tokens"):
        syntax_html = f'<div class="syntax">{html.escape(it["title"])}</div>'
    else:
        # event / resource name itself is the identifier in the source H1
        syntax_html = f'<div class="syntax">{html.escape(it["title"])}</div><p class="none-note">書式は原稿の項目名です。イベントの場合はこの名前で通知されます。</p>' if it["group"] in ("shiori-event","shiori-event-ex","plugin-event") else f'<div class="syntax">{html.escape(it["title"])}</div>'
    parts = [h1, meta_html, "<h2>書式</h2>", syntax_html]

    # 引数・Reference
    parts.append("<h2>引数・Reference</h2>")
    has_args = False
    if it.get("tokens"):
        has_args = True
        rows = "".join(f"<tr><td><code>{html.escape(t)}</code></td></tr>" for t in it["tokens"])
        parts.append("<p>書式に現れる要素（原稿の書式表記の順序どおり）:</p>")
        parts.append(f"<table><thead><tr><th>要素</th></tr></thead><tbody>{rows}</tbody></table>")
        parts.append('<p class="none-note">各要素の意味は「説明」を参照してください。この一覧は書式表記からの機械的な抽出であり、意味を補っていません。</p>')
    if it.get("refs"):
        has_args = True
        rows = ""
        for name, desc in it["refs"]:
            rows += f"<tr><td><code>{html.escape(name)}</code></td><td>{inline(desc, it['path'], item_by_path)}</td></tr>"
        parts.append(f"<table><thead><tr><th>Reference</th><th>説明（原稿）</th></tr></thead><tbody>{rows}</tbody></table>")
    if not has_args:
        parts.append('<p class="none-note">原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。</p>')

    # 説明
    parts.append("<h2>説明</h2>")
    if it["desc_lines"]:
        parts.append(render_md_lines(it["desc_lines"], it["path"], item_by_path))
    else:
        parts.append('<p class="none-note">原稿に説明文はありません。</p>')

    # 使用例
    parts.append("<h2>使用例</h2>")
    if it["example_lines"]:
        parts.append(render_md_lines(it["example_lines"], it["path"], item_by_path))
    else:
        parts.append('<p class="none-note">原稿に記述例はありません。</p>')

    # 関連項目
    parts.append("<h2>関連項目</h2>")
    rel_items = []
    for rp in it.get("related", []):
        rit = item_by_path[rp]
        rel_items.append(f'<li>{item_link_html(rit, item_by_path, cat_pages, depth=1)} <span class="count">{html.escape(rit.get("category") or GROUP_LABEL[rit["group"]])}</span></li>')
    rel_items.append(f'<li><a href="{cat_href}">{html.escape(cat["title"])}</a> <span class="count">（目次）</span></li>')
    parts.append('<ul class="item-list">' + "".join(rel_items) + "</ul>")
    parts.append('<p class="none-note">「関連項目」は、原稿本文中のリンクと所属する目次から作っています。</p>')

    pn = prevnext.get(it["path"], {})
    pn_parts = []
    if pn.get("prev"):
        pit = item_by_path[pn["prev"]]
        pn_parts.append(f'<span>← 前: {item_link_html(pit, item_by_path, cat_pages, depth=1)}</span>')
    else:
        pn_parts.append("<span>← 前: なし</span>")
    pn_parts.append(f'<span><a href="{cat_href}">目次へ</a></span>')
    if pn.get("next"):
        nit = item_by_path[pn["next"]]
        pn_parts.append(f'<span>次: {item_link_html(nit, item_by_path, cat_pages, depth=1)} →</span>')
    else:
        pn_parts.append("<span>次: なし →</span>")
    parts.append('<div class="prevnext">' + "".join(pn_parts) + "</div>")

    body = "\n".join(parts)
    body = fix_tokens(body, 1, item_by_path, cat_pages)
    return page_shell(it["title"], body, depth=1, crumbs_html=crumbs)

def search_attr(it):
    bits = [it["title"], it["path"], it.get("category") or "", GROUP_LABEL[it["group"]]]
    if it.get("support"):
        bits.append(it["support"])
    if it.get("default"):
        bits.append(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', it["default"]))
    return html.escape(" ".join(bits), quote=True)

def build_category_page(cat_path, cat, item_by_path, cat_pages, by_group):
    title = cat["title"]
    crumbs = f'<a href="../index.html">UKADOC リファレンス</a> ／ <a href="../all-items.html">索引</a> ／ {html.escape(title)}'
    parts = [f"<h1>{html.escape(title)}</h1>"]
    if cat.get("preamble"):
        pre = [l for l in cat["preamble"] if l.strip()]
        if pre:
            parts.append(render_md_lines(pre, cat_path, item_by_path))
    # subcategories
    if cat.get("subcats"):
        parts.append("<h2>下位カテゴリ</h2>")
        lis = ""
        for sc in cat["subcats"]:
            if sc in cat_pages:
                sct = cat_pages[sc]
                # count descendant items
                cnt = count_cat_items(sc, cat_pages, item_by_path)
                lis += f'<li><a href="{urllib.parse.quote(cat_slug_for_index(sc))}.html">{html.escape(sct["title"])}</a> <span class="count">({cnt} 項目)</span></li>'
        if lis:
            parts.append('<ul class="item-list">' + lis + "</ul>")
    if cat.get("children"):
        parts.append("<h2>項目一覧</h2>")
        parts.append('<div class="searchbox"><label>このカテゴリ内を絞り込み: <input id="filter" type="search" placeholder="項目名・カテゴリ名など"></label></div>')
        lis = ""
        for p in cat["children"]:
            it = item_by_path[p]
            lis += f'<li data-search="{search_attr(it)}">{item_link_html(it, item_by_path, cat_pages, depth=1)}'
            if it.get("support"):
                lis += f' <span class="count">対応: {html.escape(it["support"])}</span>'
            desc = first_sentence(it)
            if desc:
                lis += f'<br><span class="count">{html.escape(desc)}</span>'
            lis += "</li>"
        parts.append('<ul class="item-list">' + lis + "</ul>")
    body = "\n".join(parts)
    body = fix_tokens(body, 1, item_by_path, cat_pages)
    head = '<script src="../assets/search.js" defer></script>'
    return page_shell(title, body, depth=1, crumbs_html=crumbs, head_extra=head)

def count_cat_items(cat_path, cat_pages, item_by_path):
    cat = cat_pages.get(cat_path)
    if not cat:
        return 0
    total = len(cat.get("children", []))
    for sc in cat.get("subcats", []):
        total += count_cat_items(sc, cat_pages, item_by_path)
    return total

def build_top_index(item_by_path, cat_pages, by_group, ordered, orphans):
    parts = []
    crumbs = "UKADOC リファレンス"
    total = len(item_by_path)
    parts.append("<h1>UKADOC リファレンス</h1>")
    parts.append("<p>伺か（Ukagaka）向けの仕様リファレンスです。ファイル構成、設定ファイル、さくらスクリプト、イベント、規格、HowTo、その他メモまで、原稿の全範囲を項目ごとにまとめています。各項目は「書式／引数・Reference／説明／使用例／関連項目」の形でまとめています。</p>")
    parts.append(f'<div class="credit"><strong>出典とクレジット:</strong> {CREDIT_HTML}<p>仕様の最新版・正本は原稿サイト <a href="https://ukatech.shillest.net/ukadoc-spec/">https://ukatech.shillest.net/ukadoc-spec/</a> です。このページはその Markdown 原稿（同じパスに <code>.md</code> を付けた URL）を取得し、再構成したものです。原稿に無い仕様は補っていません。</p></div>')
    parts.append(f"<p>取り込み範囲: <strong>{total} 項目</strong>（下記 {len(GROUPS)} 分類）。生成日: {GENERATED}。" + (f" 目次に無い原稿 {len(orphans)} 件は分類末尾に追加しています。" if orphans else "") + "</p>")
    parts.append("<h2>分類一覧</h2>")
    lis = ""
    for g, label in GROUPS:
        idx = group_root_index(g)
        cnt = len(by_group.get(g, []))
        lis += f'<li><a href="category/{urllib.parse.quote(cat_slug_for_index(idx))}.html">{html.escape(label)}</a> <span class="count">({cnt} 項目) — {html.escape(group_source(g))}</span></li>'
    parts.append('<ul class="item-list">' + lis + "</ul>")
    parts.append('<p><a href="all-items.html"><strong>索引（全項目・五十音/アルファベット順）へ</strong></a> — 項目名から探す場合はこちら。</p>')
    parts.append("<h2>このリファレンスの見方</h2>")
    parts.append("<ul><li><strong>書式</strong>: 原稿の項目名（さくらスクリプトの場合はタグ表記そのもの、設定ファイルの場合はキー名と型の表記）です。</li><li><strong>引数・Reference</strong>: 書式中の要素（表記の順序どおり）／ 原稿の Reference 一覧／ 設定ファイル項目の既定値（メタ情報）です。意味を補った説明は加えていません。</li><li><strong>説明</strong>: 原稿本文です。</li><li><strong>使用例</strong>: 原稿の「記述例」（「サンプル」と題する節を含みます）です。原稿に無い項目はその旨を表示します。</li><li><strong>関連項目</strong>: 原稿本文中のリンクと、所属目次です。</li></ul>")
    parts.append("<h2>取り込み範囲について</h2>")
    parts.append(f"<p>原稿の Markdown ファイルは項目 {total} 件と分類（<code>index.md</code>）{len(cat_pages) - len(SYNTH_CATS)} 件です。分類ページは、<code>index.md</code> の無い範囲のために用意した合成の分類 {len(SYNTH_CATS)} 件を加えて {len(cat_pages)} 件あります。原稿の全 Markdown ファイルを取り込み済みです。取り込んでいないのは、原稿サイトの表示機構（HTML/CSS/JS）と、原稿からリンクされた外部サイトの本文です。仕様の最新版・正本は原稿サイトです。</p>")
    body = "\n".join(parts)
    body = fix_tokens(body, 0, item_by_path, cat_pages)
    head = '<script src="assets/search.js" defer></script>'
    return page_shell("UKADOC リファレンス", body, depth=0, crumbs_html=crumbs, head_extra=head)

def build_all_items(item_by_path, cat_pages, by_group):
    crumbs = '<a href="index.html">UKADOC リファレンス</a> ／ 索引'
    buckets = collections.defaultdict(list)
    for p, it in item_by_path.items():
        buckets[alpha_bucket(it["title"])].append(it)
    order = [chr(c) for c in range(ord("A"), ord("Z")+1)] + ["0-9", "#", "その他"]
    parts = ["<h1>索引（全項目）</h1>"]
    parts.append(f"<p>{len(item_by_path)} 項目を、項目名の先頭文字（さくらスクリプトは <code>\\</code> と <code>\\!</code> を除いた先頭）で並べています。</p>")
    letters = "".join(f'<a href="#bucket-{b}">{html.escape(b)}</a>' for b in order if buckets.get(b))
    parts.append(f'<p class="letters">{letters}</p>')
    parts.append('<div class="searchbox"><label>絞り込み: <input id="filter" type="search" placeholder="例: OnBoot、surface、\\s など"></label></div>')
    parts.append('<p class="none-note">絞り込みは、このページの項目名・原稿パス・カテゴリ・対応ベースウェアを対象にします。本文中の文言での検索はブラウザのページ内検索（Ctrl+F）で各項目ページを開いてください。</p>')
    for b in order:
        if not buckets.get(b):
            continue
        lst = sorted(buckets[b], key=lambda it: sort_key(it["title"]))
        parts.append(f'<h2 data-bucket="{html.escape(b)}" id="bucket-{html.escape(b)}">{html.escape(b)} <span class="count">({len(lst)})</span></h2>')
        lis = ""
        for it in lst:
            lis += f'<li data-bucket="{html.escape(b)}" data-search="{search_attr(it)}">{item_link_html(it, item_by_path, cat_pages, depth=0)} <span class="count">{html.escape(GROUP_LABEL[it["group"]])}</span>'
            desc = first_sentence(it)
            if desc:
                lis += f'<br><span class="count">{html.escape(desc)}</span>'
            lis += "</li>"
        parts.append('<ul class="item-list">' + lis + "</ul>")
    body = "\n".join(parts)
    body = fix_tokens(body, 0, item_by_path, cat_pages)
    head = '<script src="assets/search.js" defer></script>'
    return page_shell("索引（全項目）", body, depth=0, crumbs_html=crumbs, head_extra=head)

# ---------- skill bundled markdown ----------
def item_to_md(it):
    lines = []
    lines.append(f"## {it['title']}")
    lines.append("")
    lines.append(f"<!-- source: {it['path']} -->")
    if it.get("category"):
        lines.append(f"**カテゴリ:** {it['category']}")
        lines.append("")
    lines.append(f"**分類:** {GROUP_LABEL[it['group']]}")
    lines.append("")
    if it.get("default"):
        lines.append(f"**既定値:** {it['default']}")
        lines.append("")
    if it.get("support"):
        lines.append(f"**対応:** {it['support']}")
        lines.append("")
    lines.append("### 書式")
    lines.append("")
    lines.append(f"`{it['title']}`")
    lines.append("")
    lines.append("### 引数・Reference")
    lines.append("")
    has = False
    if it.get("tokens"):
        has = True
        lines.append("書式に現れる要素（原稿の書式表記の順序どおり）:")
        lines.append("")
        for t in it["tokens"]:
            lines.append(f"- `{t}`")
        lines.append("")
        lines.append("各要素の意味は「説明」を参照してください。")
        lines.append("")
    if it.get("refs"):
        has = True
        for name, desc in it["refs"]:
            lines.append(f"- **{name}**: {desc}")
        lines.append("")
    if not has:
        lines.append("原稿に独立した引数・Referenceの一覧はありません。「説明」にそのまま記載されています。")
        lines.append("")
    lines.append("### 説明")
    lines.append("")
    if it["desc_lines"]:
        lines.append("\n".join(it["desc_lines"]))
    else:
        lines.append("原稿に説明文はありません。")
    lines.append("")
    lines.append("### 使用例")
    lines.append("")
    if it["example_lines"]:
        lines.append("\n".join(it["example_lines"]))
    else:
        lines.append("原稿に記述例はありません。")
    lines.append("")
    lines.append("### 関連項目")
    lines.append("")
    if it.get("related"):
        for rp in it["related"]:
            rit_title = None
            lines.append(f"- [{rp}]({rp})")
        lines.append("")
    lines.append(f"- 目次: {it['cat_index']}")
    lines.append("")
    return "\n".join(lines)

def build_skill(item_by_path, cat_pages, by_group, ordered):
    refdir = os.path.join(OUT_SKILL, "reference")
    os.makedirs(refdir, exist_ok=True)
    # INDEX.md
    idx = []
    idx.append("# UKADOC リファレンス索引（スキル同梱版）")
    idx.append("")
    idx.append(CREDIT_MD)
    idx.append("")
    idx.append(f"対象: UKADOC 原稿の全 {len(item_by_path)} 項目（トップページ・ファイル構成・設定ファイル・さくらスクリプト・プロパティシステム・SHIORI Event・SHIORI Event（外部）・SHIORI Resource・PLUGIN Event・規格・HowTo・その他・移行メモ）。生成日: {GENERATED}。")
    idx.append("")
    idx.append("探し方: 項目名（例 `OnBoot`、`\\![execute,filewatch]`）でこのファイル内を検索し、該当項目の「同梱ファイル」と見出しを確認してから、対応する分類ファイルの該当見出しを開いてください。ファイル名（スラッグ）ではなく本文の見出し（項目名）で検索してください。")
    idx.append("")
    for g, label in GROUPS:
        lst = by_group.get(g, [])
        idx.append(f"## {label} (`{group_source(g)}`) — {len(lst)} 項目 — 同梱ファイル: `{g}.md`")
        idx.append("")
        for p in lst:
            it = item_by_path[p]
            idx.append(f"- `{it['title']}` — {p} — {g}.md （見出し: `## {it['title']}`）")
        idx.append("")
    write(os.path.join(refdir, "INDEX.md"), "\n".join(idx) + "\n")
    # per-group files
    for g, label in GROUPS:
        lst = by_group.get(g, [])
        out = []
        out.append(f"# {label}")
        out.append("")
        out.append(CREDIT_MD)
        out.append("")
        out.append(f"原稿範囲: `{group_source(g)}`（{len(lst)} 項目）。項目は原稿の目次順です。各項目の末尾に原稿パスを示すコメントがあります。")
        out.append("")
        for p in lst:
            out.append(item_to_md(item_by_path[p]))
            out.append("---")
            out.append("")
        write(os.path.join(refdir, f"{g}.md"), "\n".join(out) + "\n")
    # skill.yaml
    skill_yaml = """name: ukadoc-reference
description: UKADOC仕様（ファイル構成、設定ファイル、さくらスクリプト、SHIORI Event / Resource、PLUGIN Event、プロパティシステム、規格、HowToを含む全範囲）のリファレンス。書式、引数、Reference、既定値、対応ベースウェア、記述例を原稿どおりに確認する。
activation: さくらスクリプトやイベント、設定ファイル、ファイル構成、規格など伺かの仕様を確認するとき
trigger: さくらスクリプトやイベント、設定ファイル、ファイル構成、規格など伺かの仕様を確認するとき
"""
    write(os.path.join(OUT_SKILL, "skill.yaml"), skill_yaml)
    counts_str = "、".join(f"{label} {len(by_group.get(g, []))}" for g, label in GROUPS)
    files_str = " / ".join(f"`{g}.md`" for g, _label in GROUPS)
    bundled_list = "\n".join(
        f"- `reference/{g}.md` — {label}（{len(by_group.get(g, []))} 項目）" for g, label in GROUPS)
    # SKILL.md
    skill_md = f"""---
name: ukadoc-reference
description: UKADOC仕様（ファイル構成、設定ファイル、さくらスクリプト、SHIORI Event / Resource、PLUGIN Event、プロパティシステム、規格、HowToを含む全範囲）のリファレンス。伺かの仕様を確認するときに使う。
---

# UKADOC リファレンス

{CREDIT_MD}

このスキルは、UKADOC の Markdown 原稿の全 {len(item_by_path)} 項目（{counts_str}）を、項目ごとに「書式／引数・Reference／説明／使用例／関連項目」へ再構成して同梱したものです。仕様の意味は原稿によります。

## いつ使うか

- さくらスクリプトやイベント、設定ファイルなど、伺かの仕様を確認するとき
- さくらスクリプトのタグ（例: `\\s[100]`、`\\![open,browser,...]`）の引数や対応ベースウェアを確認するとき
- SHIORI Event / PLUGIN Event の発生条件や Reference（Reference0 など）の意味を確認するとき
- SHIORI Resource やプロパティの名前・意味を確認するとき
- 設定ファイル（descript.txt など）の項目名・既定値・対応ベースウェアを確認するとき
- ファイル構成（ゴーストやシェルのファイル配置）や配布・ネットワーク更新の手順を確認するとき
- 規格（SHIORI/3.0、SSTP、SAORI など）の通信形式やヘッダの意味を確認するとき

## 手順

1. まず `reference/INDEX.md` で項目名を検索する。ファイル名（スラッグ）ではなく、項目名そのもの（例: `OnBoot`、`\\![execute,filewatch]`）で検索すること。さくらスクリプトのファイル名は機械的なスラッグで、タグは各項目の見出しに書かれている。
2. 該当項目の分類（同梱ファイル名）を確認し、`reference/<分類>.md` を開く。分類ファイル: {files_str}。
3. 分類ファイル内で項目名の見出し（`## 項目名`）を探し、その項目の「書式」「引数・Reference」「説明」「使用例」「関連項目」を読む。項目の末尾コメントに原稿パス（例: `list/shiori-event/boot-close-change/OnBoot.md`）がある。
4. 回答するときは、項目名と根拠（Reference の番号、既定値、対応ベースウェア、記述例など）を原稿の記述どおりに示す。項目名と原稿パスを併記すると確認しやすい。

## ルール

- 同梱リファレンスに無い仕様を補わない。推測で引数・Reference・対応ベースウェアを足さない。
- 「引数・Reference」のうち書式中の要素の一覧は、書式表記からの機械的な抽出であり、意味は各項目の「説明」（原稿本文）に従う。
- 原稿に記述例が無い項目は「原稿に記述例はありません」とある。その場合は例を作らない。
- 同梱範囲は原稿の全 Markdown ファイル（全項目）です。同梱リファレンスに無い仕様は、原稿からリンクされた外部サイトの本文のみです。その場合は、その旨を明示し、正本 https://ukatech.shillest.net/ukadoc-spec/ を参照するよう案内する。
- クレジット: 出典は UKADOC project「UKADOC」、ライセンスは CC BY 4.0 です。引用・転載・改変の際は原著作者として UKADOC project を表示してください。

## 同梱ファイル

- `reference/INDEX.md` — 全項目の索引（項目名・原稿パス・同梱ファイル）
{bundled_list}
"""
    write(os.path.join(OUT_SKILL, "SKILL.md"), skill_md)

def _extract_zip_manuscripts(zippath, dest):
    """オフライン zip から Markdown 原稿一式を dest へ展開する（zip 内の共通親フォルダは剥がす）。"""
    import zipfile
    with zipfile.ZipFile(zippath) as z:
        names = [n for n in z.namelist() if n.endswith(".md") and not n.endswith("/")]
        tops = {n.split("/")[0] for n in names if "/" in n}
        peel = len(tops) == 1 and all("/" in n for n in names)
        for n in names:
            rel = "/".join(n.split("/")[1:]) if peel else n
            if rel.startswith("en/"):
                continue
            outp = os.path.join(dest, rel)
            os.makedirs(os.path.dirname(outp) or dest, exist_ok=True)
            with open(outp, "wb") as f:
                f.write(z.read(n))
    return dest


def _fetch_site_manuscripts(base, dest):
    """サイトから Markdown 原稿を巡回取得して dest へ書き出す（INDEX.md からリンクを辿る）。"""
    if not base.endswith("/"):
        base += "/"
    seen = set()
    queue = ["INDEX.md"]
    while queue:
        path = queue.pop(0)
        if path in seen:
            continue
        seen.add(path)
        url = base + urllib.parse.quote(path)
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                text = r.read().decode("utf-8")
        except Exception as e:
            print(f"WARNING fetch failed: {url} ({e})", file=sys.stderr)
            continue
        outp = os.path.join(dest, path)
        os.makedirs(os.path.dirname(outp) or dest, exist_ok=True)
        with open(outp, "w", encoding="utf-8") as f:
            f.write(text)
        for m in re.finditer(r'\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)]+)\)', text):
            href = m.group(2).strip().split()[0]
            if href.startswith("http://") or href.startswith("https://") or href.startswith("#"):
                continue
            target = resolve_link(path, href)
            if target and target.endswith(".md") and target not in seen:
                queue.append(target)
        if len(seen) % 500 == 0:
            print(f"fetched {len(seen)} pages...")
    print(f"site fetch: {len(seen)} manuscripts")
    return dest


def _prepare_outputs(out_html, out_skill, force):
    """出力先を作り直す。生成物として決まった中身だけを消し、想定外ファイルがある場合は止まる。"""
    import shutil
    specs = [
        (out_html, {"item", "category", "assets", "index.html", "all-items.html", "README.md"}),
        (out_skill, {"reference", "SKILL.md", "skill.yaml"}),
    ]
    for d, known in specs:
        if os.path.isdir(d):
            extra = sorted(set(os.listdir(d)) - known)
            if extra and not force:
                raise SystemExit(
                    f"出力先 {d} に想定外のファイルがあります: {extra}\n"
                    "空のフォルダを使うか --force を指定してください。")
            for name in known:
                p = os.path.join(d, name)
                if os.path.isdir(p):
                    shutil.rmtree(p)
                elif os.path.exists(p):
                    os.remove(p)
        os.makedirs(d, exist_ok=True)


def _bundle_images(out_html, image_zip, site_base):
    """原稿から参照される画像を同梱する。戻り値は (参照数, 同梱数)。"""
    import zipfile
    img_names = set()
    for root, dirs, files in os.walk(RAW):
        for fn in files:
            if fn.endswith(".md"):
                txt = open(os.path.join(root, fn), encoding="utf-8").read()
                for m in re.finditer(r'assets/image/([^\s)\]]+)', txt):
                    img_names.add(os.path.basename(m.group(1)))
    bundled = 0
    z = None
    if image_zip:
        try:
            z = zipfile.ZipFile(image_zip)
        except Exception as e:
            print(f"WARNING image zip open failed: {e}", file=sys.stderr)
    for name in sorted(img_names):
        data = None
        if z is not None:
            for cand in (f"ukadoc-spec/image/{name}", f"image/{name}"):
                try:
                    data = z.read(cand)
                    break
                except KeyError:
                    continue
            if data is None:
                for n in z.namelist():
                    if n.endswith(f"/image/{name}") and "/en/" not in n:
                        data = z.read(n)
                        break
        elif site_base:
            try:
                with urllib.request.urlopen(site_base + "image/" + urllib.parse.quote(name), timeout=30) as r:
                    data = r.read()
            except Exception as e:
                print(f"WARNING image fetch failed: {name} ({e})", file=sys.stderr)
        else:
            for cand_dir in (os.path.join(RAW, "image"),
                             os.path.join(os.path.dirname(os.path.abspath(RAW)), "image")):
                p = os.path.join(cand_dir, name)
                if os.path.isfile(p):
                    data = open(p, "rb").read()
                    break
        if data is None:
            print(f"WARNING referenced image not bundled: {name}", file=sys.stderr)
            continue
        dest = os.path.join(out_html, "assets", "image", name)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "wb").write(data)
        bundled += 1
    if z is not None:
        z.close()
    print(f"referenced images: {len(img_names)} (bundled {bundled})")
    return len(img_names), bundled


def main(argv=None):
    import argparse, shutil, tempfile
    ap = argparse.ArgumentParser(description="UKADOC 原稿からリファレンスとスキルを再生成する統合ツール")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--source-zip", help="公式オフライン zip のパス")
    src.add_argument("--source-dir", help="展開済み原稿ツリー（Markdown 一式）のパス")
    src.add_argument("--site-url", help="原稿サイトのベース URL（Markdown 原稿を巡回取得）")
    ap.add_argument("--images-zip", help="画像を取り出す zip（--source-dir 時用）")
    ap.add_argument("--out-html", help="人間用リファレンスの出力先（既定: ツールの親フォルダ/ukadoc-reference）")
    ap.add_argument("--out-skill", help="スキルの出力先（既定: ツールの親フォルダ/ukadoc-skill）")
    ap.add_argument("--date", help="生成日 YYYY-MM-DD（既定: 実行日）")
    ap.add_argument("--stats-out", help="統計 JSON の出力先（省略時は標準出力のみ）")
    ap.add_argument("--force", action="store_true", help="出力先に想定外ファイルがあっても生成物の上書きを続ける")
    args = ap.parse_args(argv)

    global RAW, SITE, OUT_HTML, OUT_SKILL, GENERATED
    GENERATED = args.date or datetime.date.today().isoformat()
    try:
        datetime.date.fromisoformat(GENERATED)
    except ValueError:
        print(f"--date の形式が不正です: {GENERATED}", file=sys.stderr)
        return 2
    workspace = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    OUT_HTML = os.path.abspath(args.out_html) if args.out_html else os.path.join(workspace, "ukadoc-reference")
    OUT_SKILL = os.path.abspath(args.out_skill) if args.out_skill else os.path.join(workspace, "ukadoc-skill")

    tmpdir = None
    image_zip = None
    site_base = None
    try:
        if args.source_zip:
            if not os.path.isfile(args.source_zip):
                print(f"source zip not found: {args.source_zip}", file=sys.stderr)
                return 2
            tmpdir = tempfile.mkdtemp(prefix="ukadoc-build-")
            RAW = _extract_zip_manuscripts(os.path.abspath(args.source_zip), tmpdir)
            image_zip = os.path.abspath(args.source_zip)
            print(f"source zip: {args.source_zip} -> {RAW}")
        elif args.source_dir:
            RAW = os.path.abspath(args.source_dir)
            image_zip = os.path.abspath(args.images_zip) if args.images_zip else None
        else:
            SITE = args.site_url if args.site_url.endswith("/") else args.site_url + "/"
            site_base = SITE
            tmpdir = tempfile.mkdtemp(prefix="ukadoc-build-")
            RAW = _fetch_site_manuscripts(SITE, tmpdir)
        if not os.path.isdir(RAW):
            print(f"RAW not found: {RAW}", file=sys.stderr)
            return 2
        if args.images_zip and not args.source_zip and not os.path.isfile(args.images_zip):
            print(f"images zip not found: {args.images_zip}", file=sys.stderr)
            return 2
        items = collect_items()
        print(f"items collected: {len(items)}")
        ordered, cat_pages, prevnext, orphans, by_group = build_order(items)
        print(f"ordered: {len(ordered)} orphans: {len(orphans)}")
        for g, _ in GROUPS:
            print(f"  {g}: {len(by_group.get(g, []))}")
        print(f"category pages: {len(cat_pages)}")
        if orphans:
            for p in orphans:
                print(f"  ORPHAN {p}")
        for p, it in items.items():
            split_item(it, items)
        _prepare_outputs(OUT_HTML, OUT_SKILL, args.force)
        os.makedirs(os.path.join(OUT_HTML, "item"), exist_ok=True)
        os.makedirs(os.path.join(OUT_HTML, "category"), exist_ok=True)
        os.makedirs(os.path.join(OUT_HTML, "assets"), exist_ok=True)
        # bundle every image referenced as assets/image/... (zip stores them under image/, md refs use assets/image/)
        _img_ref, _img_bundled = _bundle_images(OUT_HTML, image_zip, site_base)
        write(os.path.join(OUT_HTML, "assets", "style.css"), CSS.strip() + "\n")
        write(os.path.join(OUT_HTML, "assets", "search.js"), SEARCH_JS.strip() + "\n")
        # item pages
        for p in ordered:
            it = items[p]
            write(os.path.join(OUT_HTML, "item", f"{it['slug']}.html"), build_item_page(it, items, cat_pages, prevnext))
        # category pages
        for cp, cat in cat_pages.items():
            write(os.path.join(OUT_HTML, "category", f"{cat_slug_for_index(cp)}.html"), build_category_page(cp, cat, items, cat_pages, by_group))
        write(os.path.join(OUT_HTML, "index.html"), build_top_index(items, cat_pages, by_group, ordered, orphans))
        write(os.path.join(OUT_HTML, "all-items.html"), build_all_items(items, cat_pages, by_group))
        # README for html deliverable
        readme = f"""# UKADOC リファレンス（人間用 HTML）

ファイル構成・設定ファイル・さくらスクリプト・イベント・規格・HowToを含む全範囲の Javadoc 風リファレンスです。

- 入り口: `index.html`
- 全項目索引: `all-items.html`
- 項目ページ: `item/`、分類ページ: `category/`、スタイル: `assets/style.css`

{CREDIT_MD}

取り込み範囲は原稿の全 Markdown 項目 {len(items)} 項目です（分類ごとの内訳は `index.html` を参照）。
仕様の意味は原稿によります。原稿に無い記述例などは「原稿にありません」と明示しています。
生成日: {GENERATED}。
"""
        write(os.path.join(OUT_HTML, "README.md"), readme)
        build_skill(items, cat_pages, by_group, ordered)
        # stats for caller
        stats = {
            "total_items": len(items),
            "by_group": {g: len(by_group.get(g, [])) for g, _ in GROUPS},
            "category_pages": len(cat_pages),
            "orphans": orphans,
            "with_example": sum(1 for it in items.values() if it["example_lines"]),
            "with_refs": sum(1 for it in items.values() if it["refs"]),
            "with_support": sum(1 for it in items.values() if it.get("support")),
            "with_default": sum(1 for it in items.values() if it.get("default")),
            "images_referenced": _img_ref,
            "images_bundled": _img_bundled,
        }
        if args.stats_out:
            write(os.path.abspath(args.stats_out), json.dumps(stats, ensure_ascii=False, indent=2))
        print(json.dumps(stats, ensure_ascii=False, indent=2))
        return 0
    finally:
        if tmpdir:
            shutil.rmtree(tmpdir, ignore_errors=True)

if __name__ == "__main__":
    raise SystemExit(main())




