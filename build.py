#!/usr/bin/env python3
"""Personal site builder, on top of Quiet Report (Markdown + CSV -> interactive report pages).

    python build.py                       build the whole site into dist/
    python build.py posts/my-post         build one post
    python build.py new my-post           start a plain blog post (templates/note)
    python build.py new my-post --report  start a report with figures (templates/post)
    python build.py --drafts              also build posts marked `draft: true`

Site pages come from content/ (home.md, projects.yaml) and site.yaml.
Posts go to dist/blog/<post>/index.html; each one is a self-contained page.
Needs:  pip install markdown pyyaml
"""
import argparse
import base64
import csv, html, json, os, re, shutil, sys
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parent
THEME = ROOT / "theme"
CONTENT = ROOT / "content"
DIST = ROOT / "dist"

# Keys the builder handles itself; everything else in a figure block goes to the chart.
FRAME_KEYS = {"id", "data", "where", "views", "title", "subtitle", "tag", "caption", "source", "src", "srcs", "clips"}


def site_config(site_file=None):
    cfg = {"name": "Physical Intuitions", "author": "", "footer": "", "links": [], "blog_title": "Writing",
           "mathjax": "https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-svg.js"}
    # a site.yaml next to where you run the build wins over the library's own
    f = Path(site_file) if site_file else (Path.cwd() / "site.yaml" if (Path.cwd() / "site.yaml").exists() else ROOT / "site.yaml")
    if f.exists():
        cfg.update(yaml.safe_load(f.read_text(encoding="utf-8")) or {})
    if os.environ.get("QR_MATHJAX"):
        cfg["mathjax"] = os.environ["QR_MATHJAX"]
    return cfg


def num(v):
    try:
        f = float(v)
        return int(f) if f.is_integer() and "." not in v and "e" not in v.lower() else f
    except (TypeError, ValueError):
        return v


def load_rows(post_dir, name, where=None):
    path = post_dir / name
    if not path.exists():
        path = post_dir / "data" / name
    if not path.exists():
        sys.exit(f"  ! data file not found: {name} (looked in {post_dir} and {post_dir / 'data'})")
    if path.suffix == ".json":
        rows = json.loads(path.read_text(encoding="utf-8"))
    else:
        with open(path, newline="", encoding="utf-8-sig") as fh:
            rows = [{k.strip(): num(v.strip()) for k, v in r.items() if k} for r in csv.DictReader(fh)]
    for col, allowed in (where or {}).items():
        allowed = allowed if isinstance(allowed, list) else [allowed]
        keep = {str(a) for a in allowed}
        rows = [r for r in rows if str(r.get(col)) in keep]
    return rows


def deep_merge(base, over):
    """A view overrides single keys; nested dicts are merged, lists are replaced."""
    out = dict(base)
    for k, v in over.items():
        out[k] = deep_merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def load_nested(post_dir, node):
    """Any nested item with `data: file.csv` gets its rows loaded."""
    if isinstance(node, list):
        for n in node:
            load_nested(post_dir, n)
    elif isinstance(node, dict):
        for v in node.values():
            load_nested(post_dir, v)
        if node.get("kind") == "image" and isinstance(node.get("src"), str) and not node["src"].startswith("data:"):
            # pictures inside drawings are inlined, so the page stays a single file
            f = post_dir / node["src"]
            mime = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml", ".webp": "image/webp"}.get(f.suffix.lower(), "application/octet-stream")
            node["src"] = f"data:{mime};base64," + base64.b64encode(f.read_bytes()).decode()
        if isinstance(node.get("img"), str) and not node["img"].startswith("data:") and (post_dir / node["img"]).is_file():
            f = post_dir / node["img"]   # a picture inside a stack block
            mime = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}.get(f.suffix.lower(), "application/octet-stream")
            node["img"] = f"data:{mime};base64," + base64.b64encode(f.read_bytes()).decode()
        if isinstance(node.get("data"), str) and "rows" not in node:
            node["rows"] = load_rows(post_dir, node["data"], node.get("where"))


def protect_math(text, store):
    def keep(m, display):
        store.append(("\\[" + m.group(1) + "\\]") if display else ("\\(" + m.group(1) + "\\)"))
        return f"QRMATH{len(store) - 1}X"
    text = re.sub(r"\$\$(.+?)\$\$", lambda m: keep(m, True), text, flags=re.S)
    text = re.sub(r"(?<![\\$])\$([^$\n]+?)\$", lambda m: keep(m, False), text)
    return text.replace("\\$", "$")


def restore_math(text, store):
    return re.sub(r"QRMATH(\d+)X", lambda m: html.escape(store[int(m.group(1))]), text)


def md_inline(text, store):
    out = markdown.markdown(protect_math(str(text), store), extensions=["extra"])
    return re.sub(r"^<p>|</p>$", "", out.strip())


def build_post(post_dir, cfg, out_dir=None, parts=False):
    """parts=True returns the rendered body and figure specs instead of writing a page (used by project pages)."""
    want_parts = parts  # `parts` is reused below for the section split
    post_dir = Path(post_dir).resolve()
    src = (post_dir / "post.md").read_text(encoding="utf-8")
    meta = {}
    if src.startswith("---"):
        _, fm, src = src.split("---", 2)
        meta = yaml.safe_load(fm) or {}
    slug = post_dir.name
    out_dir = Path(out_dir) if out_dir else DIST / "blog" / slug
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. pull out the figure blocks
    figs, counters = [], {"fig": 0, "tab": 0}

    def grab(m):
        try:
            spec = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError as e:
            sys.exit(f"  ! could not read a figure block in {slug}/post.md:\n{e}")
        kind = "tab" if spec.get("type") == "table" else "fig"
        counters[kind] += 1
        spec["_kind"], spec["_n"] = kind, counters[kind]
        spec.setdefault("id", f"{kind}-{counters[kind]}")
        figs.append(spec)
        return f"\n\nQRFIGURE{len(figs) - 1}X\n\n"

    src = re.sub(r"^```figure[ \t]*\n(.*?)^```[ \t]*$", grab, src, flags=re.S | re.M)

    # 2. Markdown to HTML
    math = []
    body = markdown.markdown(protect_math(src, math), extensions=["extra", "toc", "sane_lists"])

    # 3. number the headings, collect contents
    toc, secs, n2, n3 = [], {}, 0, 0

    def heading(m):
        nonlocal n2, n3
        level, attrs, inner = int(m.group(1)), m.group(2), m.group(3)
        hid = re.search(r'id="([^"]+)"', attrs).group(1)
        plain = "nonum" in attrs or "collapsed" in attrs
        if level == 2:
            n3 = 0
            if plain:
                label = ""
            else:
                n2 += 1
                label = f"{n2}"
            toc.append({"id": hid, "title": inner, "label": label, "subs": []})
        else:
            if plain or not toc or not toc[-1]["label"]:
                label = ""
            else:
                n3 += 1
                label = f"{n2}.{n3}"
            if toc:
                toc[-1]["subs"].append({"id": hid, "label": label, "title": inner})
        secs[hid] = label or re.sub(r"<[^>]+>", "", inner)
        num_html = f'<span class="hnum">{label}</span> ' if label else ""
        return f"<h{level}{attrs}>{num_html}{inner}</h{level}>"

    body = re.sub(r"<h([23])([^>]*)>(.*?)</h\1>", heading, body, flags=re.S)

    # 4. subsection pills under each h2, collapsed sections
    parts = re.split(r"(?=<h2[ >])", body)
    for i, part in enumerate(parts):
        m = re.match(r'<h2([^>]*)>(.*?)</h2>', part, flags=re.S)
        if not m:
            continue
        hid = re.search(r'id="([^"]+)"', m.group(1)).group(1)
        entry = next(t for t in toc if t["id"] == hid)
        rest = part[m.end():]
        subs = [s for s in entry["subs"] if s["label"]]
        pills = ""
        if len(subs) > 2:
            pills = '<nav class="pills">' + "".join(f'<a href="#{s["id"]}">{s["label"]}</a>' for s in subs) + "</nav>"
        if "collapsed" in m.group(1):
            parts[i] = (f'<details class="appendix" id="{hid}"><summary><h2>{m.group(2)}</h2>'
                        f'<span class="show">+ show</span><span class="hide">&minus; hide</span></summary>{rest}</details>')
        else:
            parts[i] = m.group(0) + pills + rest
    body = "".join(parts)

    # 5. figures
    ids = {f["id"]: f for f in figs}
    specs = {}

    def refs(text):
        def one(m):
            kind, key = m.group(1), m.group(2)
            if kind == "sec":
                if key not in secs:
                    print(f"  ! unknown section reference @sec:{key}")
                    return m.group(0)
                lab = secs[key]
                return f'<a class="ref" href="#{key}">{"Section " + lab if re.match(r"^[0-9.]+$", lab) else lab}</a>'
            f = ids.get(key)
            if not f or f["_kind"] != kind:
                print(f"  ! unknown reference @{kind}:{key}")
                return m.group(0)
            return f'<a class="ref" href="#{kind}-{key}">{"Fig." if kind == "fig" else "Table"}&nbsp;{f["_n"]}</a>'
        return re.sub(r"@(fig|tab|sec):([\w-]+)", one, text)

    def media(name):
        srcp = post_dir / name
        if not srcp.exists():
            sys.exit(f"  ! media file not found: {name}")
        dst = out_dir / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(srcp, dst)
        return html.escape(name)

    def figure_html(spec):
        n, kind, typ = spec["_n"], spec["_kind"], spec.get("type", "line")
        fid = f'{kind}-{spec["id"]}'
        cap = md_inline(spec["caption"], math) if spec.get("caption") else ""
        if kind == "tab":
            rows = load_rows(post_dir, spec["data"], spec.get("where"))
            cols = spec.get("columns") or (list(rows[0].keys()) if rows else [])
            head = "".join(f"<th>{html.escape(str(c))}</th>" for c in cols)
            trs = "".join("<tr>" + "".join(
                f'<td class="{"n" if isinstance(r.get(c), (int, float)) else ""}">{md_inline(r.get(c, ""), math)}</td>'
                for c in cols) + "</tr>" for r in rows)
            return (f'<figure class="tab" id="{fid}"><figcaption><em>Table {n}:</em> {cap}</figcaption>'
                    f'<div class="tscroll"><table><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div></figure>')
        tag = f" &mdash; {html.escape(str(spec['tag']).upper())}" if spec.get("tag") else ""
        head = f'<p class="fmeta">FIG. {n:02d}{tag}</p>'
        if spec.get("title"):
            head += f'<p class="ftitle">{md_inline(spec["title"], math)}</p>'
        if spec.get("subtitle"):
            head += f'<p class="fsub">{md_inline(spec["subtitle"], math)}</p>'
        bare = False
        if typ in ("image", "video", "filmstrip", "svg"):
            if typ == "svg":
                srcs = spec.get("srcs") or [spec["src"]]
                chart = '<div class="media">' + "".join((post_dir / s).read_text(encoding="utf-8") for s in srcs) + "</div>"
            else:
                # clips: [{src, label, badge, poster}] ; `src` / `srcs` still work for plain files
                clips = spec.get("clips") or [{"src": s} for s in (spec.get("srcs") or [spec["src"]])]
                cells = []
                for c in clips:
                    if typ == "video":
                        poster = f' poster="{media(c["poster"])}"' if c.get("poster") else ""
                        ctl = " controls" if spec.get("controls") else ""
                        box = (f'<video data-src="{media(c["src"])}"{poster}{ctl} muted loop playsinline preload="none"></video>'
                               '<span class="clip-load">Loading&hellip;</span>')
                    else:
                        box = f'<img src="{media(c["src"])}" alt="{html.escape(str(c.get("alt", spec.get("alt", ""))))}" loading="lazy">'
                    badge = f'<span class="clip-badge">{html.escape(str(c["badge"]))}</span>' if c.get("badge") else ""
                    label = f'<p class="clip-label">{md_inline(c["label"], math)}</p>' if c.get("label") else ""
                    cells.append(f'<div class="clip"><div class="clip-box">{box}{badge}</div>{label}</div>')
                ncol = int(spec.get("columns") or min(len(clips), 5 if typ == "filmstrip" else 3))
                extra = ' data-animate="1"' if typ == "filmstrip" and spec.get("animate", True) else ""
                chart = (f'<div class="media {typ}"{extra} style="grid-template-columns:repeat({ncol},minmax(0,1fr))">'
                         + "".join(cells) + "</div>")
                bare = not spec.get("title")
        else:
            base = {k: v for k, v in spec.items() if k not in FRAME_KEYS and not k.startswith("_")}
            base["type"] = typ
            views = []
            for v in spec.get("views") or [{}]:
                one = deep_merge(base, {k: val for k, val in v.items() if k not in ("data", "where")})
                data, where = v.get("data", spec.get("data")), v.get("where", spec.get("where"))
                if data:
                    one["rows"] = load_rows(post_dir, data, where)
                load_nested(post_dir, one)
                views.append(one)
            specs[fid] = views
            chart = f'<div class="controls"></div><div class="chart" data-fig="{fid}"></div>'
        source = spec.get("source")
        foot = (f'<p class="fsrc"><span>{"Source: " + md_inline(source, math) if source else ""}</span>'
                f'<span>{html.escape(cfg["name"])}</span></p>')
        if spec.get("bare") and typ not in ("image", "video", "filmstrip", "svg"):
            return f'<figure class="fig" id="{fid}"><div class="plate">{chart}</div></figure>'
        if bare:
            return f'<figure class="fig bare" id="{fid}">{chart}<figcaption><em>Fig. {n}:</em> {cap}</figcaption></figure>'
        return (f'<figure class="fig" id="{fid}"><div class="plate">{head}{chart}{foot}</div>'
                f'<figcaption><em>Fig. {n}:</em> {cap}</figcaption></figure>')

    # plain Markdown images (![alt](photo.jpg)) are copied next to the page
    for name in set(re.findall(r'<img[^>]*\ssrc="([^":#?]+)"', body)):
        if (post_dir / html.unescape(name)).is_file():
            media(html.unescape(name))
    body = re.sub(r"<p>QRFIGURE(\d+)X</p>", lambda m: figure_html(figs[int(m.group(1))]), body)
    body = sidenotes(refs(body))

    # 6. page furniture
    findings = ""
    if meta.get("findings"):
        items = "".join(f"<li>{refs(md_inline(f, math))}</li>" for f in meta["findings"])
        findings = f'<section class="findings"><p class="fmeta">KEY FINDINGS</p><ul>{items}</ul></section>'
    toc_html = '<nav class="toc"><p class="fmeta">ON THIS PAGE</p><ol>' + "".join(
        f'<li><a href="#{t["id"]}">{re.sub(r"<[^>]+>", "", t["title"])}</a></li>' for t in toc) + "</ol></nav>"
    cover = ""
    if meta.get("cover"):
        cover = f'<img class="cover" src="{media(meta["cover"])}" alt="{html.escape(str(meta.get("cover_alt", "")))}">'
    intro = f'<p class="lede">{refs(md_inline(meta["summary"], math))}</p>' if meta.get("summary") else ""
    byline = " &middot; ".join(html.escape(str(x)) for x in (meta.get("date"), meta.get("author") or cfg.get("author")) if x)

    if want_parts:
        return {"body": restore_math(body, math), "specs": specs}
    page = (THEME / "template.html").read_text(encoding="utf-8")
    fill = {
        "TITLE": html.escape(str(meta.get("title", slug))), "SITE": html.escape(cfg["name"]),
        "DESCRIPTION": html.escape(re.sub(r"\s+", " ", str(meta.get("summary", "")))[:300]),
        "BYLINE": byline, "COVER": cover, "INTRO": intro, "FINDINGS": findings, "TOC": toc_html,
        "BODY": body, "FOOTER": footer_html(cfg), "HOME": "../../index.html",
        "NAV": nav_html(cfg, "../../", "blog"), "LOGO": logo_html(cfg, "../../"), "TAGS": tags_html(meta.get("tags")),
        "CSS": site_css(),
        "JS": (THEME / "charts.js").read_text(encoding="utf-8"),
        "SPECS": json.dumps(specs, separators=(",", ":")).replace("</", "<\\/"),
        "MATHJAX": html.escape(cfg["mathjax"]),
    }
    page = re.sub(r"\{\{(\w+)\}\}", lambda m: fill.get(m.group(1), ""), page)
    page = restore_math(page, math)
    (out_dir / "index.html").write_text(page, encoding="utf-8")
    print(f"  built {out_dir / 'index.html'}  ({counters['fig']} figures, {counters['tab']} tables)")
    return {"slug": slug, "title": meta.get("title", slug), "date": str(meta.get("date", "")),
            "summary": meta.get("summary", ""), "tags": meta.get("tags") or [],
            "sort": sort_key(meta)}


MONTHS = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july",
                                        "august", "september", "october", "november", "december"], 1)}


def sort_key(meta):
    """Sort newest first by `sort:` or `date:`; dates like 2026-12-20, 'December 2026' or '20 Dec 2026' all work."""
    raw = str(meta.get("sort", meta.get("date", "")))
    m = re.match(r"(\d{4})-(\d{1,2})(?:-(\d{1,2}))?", raw)
    if m:
        return f"{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3) or 0):02d}"
    year = re.search(r"\d{4}", raw)
    month = next((n for name, n in MONTHS.items() if name[:3] in raw.lower()), 0)
    day = re.match(r"\s*(\d{1,2})\b", raw)
    return f"{year.group(0) if year else '0000'}-{month:02d}-{int(day.group(1)) if day else 0:02d}"


def site_css():
    return (THEME / "report.css").read_text(encoding="utf-8") + (THEME / "site.css").read_text(encoding="utf-8")


NAV = [("home", "Home", "index.html"),
       ("blog", None, "blog/index.html")]


def nav_html(cfg, root, active):
    items = []
    for key, label, href in NAV:
        label = label or cfg.get("blog_title", "Writing")
        on = ' class="on" aria-current="page"' if key == active else ""
        items.append(f'<a href="{root}{href}"{on}>{html.escape(label)}</a>')
    return '<nav class="nav">' + "".join(items) + "</nav>"


def logo_html(cfg, root):
    return f'<img class="logo" src="{root}{html.escape(cfg["logo"])}" alt="">' if cfg.get("logo") else ""


def footer_html(cfg):
    links = " &middot; ".join(f'<a href="{html.escape(l["href"])}">{html.escape(l["text"])}</a>' for l in cfg.get("links") or [])
    return html.escape(str(cfg.get("footer", ""))) + (f" &nbsp;&middot;&nbsp; {links}" if links else "")


def tags_html(tags):
    if not tags:
        return ""
    return '<ul class="tags">' + "".join(f"<li>{html.escape(str(t))}</li>" for t in tags) + "</ul>"


def sidenotes(body):
    """Turn Markdown footnotes ([^key] ... [^key]: text) into numbered side notes next to their paragraph."""
    m = re.search(r'<div class="footnote">.*?<ol>(.*?)</ol>\s*</div>', body, flags=re.S)
    if not m:
        return body
    notes = {}
    for li in re.finditer(r'<li id="fn:([^"]+)">\s*(.*?)\s*</li>', m.group(1), flags=re.S):
        txt = re.sub(r'&#160;<a class="footnote-backref"[^>]*>.*?</a>', "", li.group(2), flags=re.S)
        notes[li.group(1)] = re.sub(r"^<p>|</p>$", "", txt.strip())
    body = body[:m.start()] + body[m.end():]
    order = {}

    def ref(r):
        key = r.group(1)
        n = order.setdefault(key, len(order) + 1)
        return f'<a class="sn-ref" href="#sn-{n}" data-sn="{n}"><sup>{n}</sup></a>'

    def block(b):
        inner = re.sub(r'<sup id="fnref\d*:([^"]+)"><a class="footnote-ref"[^>]*>[^<]*</a></sup>', ref, b.group(0))
        keys = list(dict.fromkeys(re.findall(r'<sup id="fnref\d*:([^"]+)"', b.group(0))))
        if not keys:
            return b.group(0)
        aside = "".join(f'<p class="sn" id="sn-{order[k]}" data-sn="{order[k]}"><sup>{order[k]}</sup>{notes.get(k, "")}</p>' for k in keys)
        return f'<div class="sn-row">{inner}<aside class="sn-col">{aside}</aside></div>'

    return re.sub(r"<(p|li)>.*?</\1>", block, body, flags=re.S)


def md(text):
    return sidenotes(markdown.markdown(str(text or ""), extensions=["extra"]))


def content_file(name):
    for base in (Path.cwd() / "content", CONTENT):
        if (base / name).exists():
            return base / name
    return None


def load_yaml(name, default):
    f = content_file(name)
    return (yaml.safe_load(f.read_text(encoding="utf-8")) or default) if f else default


def write_page(rel, title, body, cfg, active, description="", specs=None):
    """rel is the output path inside dist/, e.g. 'projects/index.html'."""
    root = "../" * rel.count("/")
    page = (THEME / "page.html").read_text(encoding="utf-8")
    fill = {"TITLE": html.escape(title), "SITE": html.escape(cfg["name"]), "HOME": root + "index.html",
            "NAV": nav_html(cfg, root, active), "LOGO": logo_html(cfg, root), "BODY": body.replace("{{ROOT}}", root), "FOOTER": footer_html(cfg),
            "CSS": site_css(), "DESCRIPTION": html.escape(description or cfg["name"]), "PAGECLASS": "pg-" + active}
    if specs:   # interactive figures: same runtime as the posts
        fill.update({"SPECS": json.dumps(specs, separators=(",", ":")).replace("</", "<\\/"),
                     "JS": (THEME / "charts.js").read_text(encoding="utf-8"), "MATHJAX": html.escape(cfg["mathjax"])})
    page = re.sub(r"\{\{(\w+)\}\}", lambda m: fill.get(m.group(1), ""), page)
    if not specs:   # drop the figure runtime blocks on plain pages
        page = re.sub(r'<script type="application/json" id="qr-specs"></script>\s*<script>\s*</script>\s*<script src="" async></script>\s*', "", page)
    out = DIST / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"  built {out}")


def post_list(posts, root):
    if not posts:
        return '<p class="empty">No posts yet.</p>'
    items = []
    for p in posts:
        tags = "".join(f"<span>{html.escape(str(t))}</span>" for t in p["tags"])
        items.append(
            f'<li><a href="{root}blog/{p["slug"]}/index.html"><span class="fmeta">{html.escape(p["date"])}</span>'
            f'<span class="ptitle">{html.escape(str(p["title"]))}</span>'
            f'<span class="psum">{html.escape(re.sub(r"[*_`]", "", str(p["summary"])).strip())}</span>'
            + (f'<span class="ptags">{tags}</span>' if tags else "") + "</a></li>")
    return '<ul class="posts">' + "".join(items) + "</ul>"


def link(href, root):
    """Links inside the site are written from the site root (blog/x/index.html); make them relative."""
    return href if re.match(r"^(https?:|mailto:|#|/)", href) else root + href


def build_pages(posts, cfg):
    blog = cfg.get("blog_title", "Writing")
    for sub in ("img", "files", "video"):   # pictures and downloads (PDFs) from content/
        f = content_file(sub)
        if f and f.is_dir():
            shutil.copytree(f, DIST / sub, dirs_exist_ok=True)
    # home
    f = content_file("home.md")
    meta, about = {}, ""
    if f:
        src = f.read_text(encoding="utf-8")
        if src.startswith("---"):
            _, fm, src = src.split("---", 2)
            meta = yaml.safe_load(fm) or {}
        about = md(src)
    links = "".join(f'<li><a href="{html.escape(l["href"])}">{html.escape(l["text"])}</a></li>' for l in cfg.get("links") or [])
    projects = load_yaml("projects.yaml", [])
    shown = [p for p in projects if not p.get("hidden")]
    cards = "".join(
        f'<a class="card" href="projects/{html.escape(p["id"])}/index.html">'
        + (f'<img class="cimg" src="{html.escape(p["images"][0])}" alt="" loading="lazy">' if p.get("images") else "")
        + f'<span class="cbody"><span class="fmeta">{" &middot; ".join(html.escape(str(x)) for x in (p.get("when"), p.get("where")) if x)}</span>'
        f'<span class="ptitle">{html.escape(p["title"])}</span>'
        f'<span class="psum">{html.escape(re.sub(r"[*_`]|\[|\]\([^)]*\)", "", p.get("body", "")).split(". ")[0].strip().rstrip("."))}.</span></span></a>'
        for p in shown)
    portrait = (f'<img class="portrait" src="{html.escape(meta["portrait"])}" alt="{html.escape(meta.get("name", cfg["name"]))}">'
                if meta.get("portrait") else "")
    body = (f'<section class="hero{" hero-grid" if portrait else ""}"><div><h1>{html.escape(meta.get("name", cfg["name"]))}</h1>'
            + (f'<p class="tagline">{html.escape(meta["tagline"])}</p>' if meta.get("tagline") else "")
            + f'<div class="about">{about}</div>'
            + (f'<ul class="linkrow">{links}</ul>' if links else "") + f"</div>{portrait}</section>"
            + '<div class="sec-head" id="projects"><h2>Projects</h2></div>'
            + f'<div class="cards">{cards}</div>')
    write_page("index.html", cfg["name"], body, cfg, "home", meta.get("tagline", ""))

    # one page per project, opened from its card
    shutil.rmtree(DIST / "projects", ignore_errors=True)
    root = "../../"
    for i, p in enumerate(shown):
        meta_line = " &middot; ".join(html.escape(str(x)) for x in (p.get("when"), p.get("where")) if x)
        plinks = "".join(f'<li><a href="{html.escape(link(l["href"], root))}">{html.escape(l["text"])}</a></li>' for l in p.get("links") or [])
        vid = (f'<div class="vid"><iframe src="https://www.youtube-nocookie.com/embed/{html.escape(str(p["video"]))}" '
               f'title="{html.escape(p["title"])}" loading="lazy" allowfullscreen '
               f'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture"></iframe></div>') if p.get("video") else ""
        clips = "".join(
            f'<figure class="pclip"><video src="{root}{html.escape(c["src"])}"'
            + (f' poster="{root}{html.escape(c["poster"])}"' if c.get("poster") else "")
            + ' autoplay muted loop playsinline preload="auto"></video>'
            + (f'<figcaption>{html.escape(c["label"])}</figcaption>' if c.get("label") else "") + "</figure>"
            for c in p.get("clips") or [])
        clips = f'<div class="pclips">{clips}</div>' if clips else ""
        ims = p.get("images") or []
        show_hero = ims and p.get("hero", True)
        hero = f'<span class="phero zoom"><img src="{root}{html.escape(ims[0])}" alt="{html.escape(p["title"])}"></span>' if show_hero else ""
        if p.get("hero_row"):   # several hero pictures side by side at the top
            hero = ('<div class="phero-row">' + "".join(
                f'<span class="zoom"><img src="{root}{html.escape(x)}" alt="{html.escape(p["title"])}"></span>'
                for x in p["hero_row"]) + "</div>")

        def img_row(row):
            return (f'<div class="pimgs{" one" if len(row) == 1 else ""}" style="grid-template-columns:repeat({len(row)},minmax(0,1fr))">'
                    + "".join(f'<span class="zoom"><img src="{root}{html.escape(x)}" alt="{html.escape(p["title"])}" loading="lazy"></span>' for x in row)
                    + "</div>")
        if p.get("gallery"):   # explicit rows: [[a, b, c], [d], [e]]
            gallery = "".join(img_row(r if isinstance(r, list) else [r]) for r in p["gallery"])
        else:
            rest = ims[1:] if show_hero else ims
            gallery = (f'<div class="pimgs{" one" if len(rest) == 1 else ""}">'
                       + "".join(f'<span class="zoom"><img src="{root}{html.escape(x)}" alt="{html.escape(p["title"])}" loading="lazy"></span>' for x in rest)
                       + "</div>") if rest else ""
        prev_p, next_p = shown[i - 1] if i else None, shown[i + 1] if i + 1 < len(shown) else None
        pager = '<nav class="pager">' + (
            f'<a href="../{html.escape(prev_p["id"])}/index.html">&larr; {html.escape(prev_p["title"])}</a>' if prev_p else "<span></span>") + (
            f'<a class="next" href="../{html.escape(next_p["id"])}/index.html">{html.escape(next_p["title"])} &rarr;</a>' if next_p else "") + "</nav>"
        figs, specs = "", None
        if p.get("figures"):
            fdir = content_file(p["figures"])
            if fdir and (fdir / "post.md").exists():
                got = build_post(fdir, cfg, out_dir=DIST / "projects" / p["id"], parts=True)
                specs = got["specs"]
                figs = f'<section class="pfigs"><h2>Key figures</h2>{got["body"]}</section>'
        body = (f'<p class="back"><a href="{root}index.html#projects">&larr; All projects</a></p>'
                f'<article class="project-page"><p class="fmeta">{meta_line}</p><h1>{html.escape(p["title"])}</h1>{tags_html(p.get("tags"))}'
                f'{hero}<div class="body">{md(p.get("body"))}</div>'
                + (f'<ul class="plinks">{plinks}</ul>' if plinks else "") + f"{clips}{figs}{gallery}{vid}</article>{pager}")
        summary = re.sub(r"[*_`]|\[|\]\([^)]*\)", "", p.get("body", "")).split(". ")[0].strip()
        write_page(f'projects/{p["id"]}/index.html', p["title"], body, cfg, "home", summary, specs)

    # blog index
    write_page("blog/index.html", blog, f'<div class="page-head"><h1>{html.escape(blog)}</h1>'
               '<p class="lede">Notes and interactive write-ups from research and projects.</p></div>'
               + post_list(posts, "../"), cfg, "blog")


def main():
    global DIST
    ap = argparse.ArgumentParser(
        description="Build Markdown reports with interactive figures into self-contained HTML pages.",
        epilog="examples:\n"
               "  python build.py                            build every post in ./posts (or the library's posts)\n"
               "  python build.py posts/my-post              build one post\n"
               "  python build.py --posts figures/posts --out figures/html\n"
               "  python build.py new my-post --posts figures/posts",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("items", nargs="*", help="post folders to build, or: new NAME")
    ap.add_argument("--posts", help="folder that holds the posts (default: ./posts if it exists, else the library's posts/)")
    ap.add_argument("--out", help="output folder (default: dist/ next to build.py)")
    ap.add_argument("--site", help="site.yaml to use (default: ./site.yaml if it exists, else the library's)")
    ap.add_argument("--report", action="store_true", help="with `new`: start from the figure-report template")
    ap.add_argument("--drafts", action="store_true", help="also build posts marked `draft: true`")
    a = ap.parse_args()
    cfg = site_config(a.site)
    posts_dir = Path(a.posts) if a.posts else (Path.cwd() / "posts" if (Path.cwd() / "posts").is_dir() else ROOT / "posts")
    DIST = Path(a.out).resolve() if a.out else DIST
    if a.items and a.items[0] == "new":
        if len(a.items) < 2:
            sys.exit("usage: python build.py new my-post-name [--posts DIR]")
        dst = posts_dir / a.items[1]
        if dst.exists():
            sys.exit(f"{dst} already exists")
        shutil.copytree(ROOT / "templates" / ("post" if a.report else "note"), dst)
        f = dst / "post.md"
        from datetime import date
        f.write_text(f.read_text(encoding="utf-8").replace("DATE", date.today().isoformat()), encoding="utf-8")
        print(f"Created {dst}. Edit post.md, add CSV files to data/, then run: python build.py {dst}")
        return
    DIST.mkdir(parents=True, exist_ok=True)
    if a.items:
        for item in a.items:
            build_post(item, cfg)
        return
    def is_draft(p):
        head = (p / "post.md").read_text(encoding="utf-8").split("---", 2)
        return len(head) == 3 and bool((yaml.safe_load(head[1]) or {}).get("draft"))
    shutil.rmtree(DIST / "blog", ignore_errors=True)
    posts = [build_post(p, cfg) for p in sorted(posts_dir.iterdir())
             if (p / "post.md").exists() and not p.name.startswith("_") and (a.drafts or not is_draft(p))]
    build_pages(sorted(posts, key=lambda p: p["sort"], reverse=True), cfg)


if __name__ == "__main__":
    main()
