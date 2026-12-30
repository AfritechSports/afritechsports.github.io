"""Croatian (hr) for every page of afritechsports.github.io, added as the build's last language pass.

Every piece of English text on the site sits in an element marked `t t-en` (or a `data-alt-en`
attribute, or an {"en": ..} entry in the page data in assets/site.js). This pass gives each one a
Croatian twin from hr.py (keyed by the English, whitespace collapsed), so no page, menu, news item or
picker can stay in English for a Croatian reader. A missing translation stops the build and is listed
in out/missing-hr.txt, the same way pt_br.py works for Portuguese.

It also copies every CSS rule written for Portuguese (l-pt, t-pt, lang=pt) to Croatian, so the
language switch, menus and layout behave the same in all five languages.
"""
import os, re, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
VOID = {"img", "input", "br", "source", "meta", "link"}


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def load_hr():
    import importlib.util
    spec = importlib.util.spec_from_file_location("hr", os.path.join(os.path.dirname(HERE), "hr.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return {norm(k): v for k, v in m.HR.items()}


# ---------------------------------------------------------------- HTML elements marked t-en
OPEN_EN = re.compile(r'<([a-zA-Z][a-zA-Z0-9]*)(\s[^>]*?\bclass="[^"]*\bt-en\b[^"]*"[^>]*)>')


def _end_of(h, tag, pos):
    """Index just after the closing tag that matches an element opened before pos."""
    depth, pat = 1, re.compile(r'<(/?)%s\b[^>]*?(/?)>' % re.escape(tag), re.I)
    for m in pat.finditer(h, pos):
        if m.group(2):
            continue
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.start(), m.end()
    raise ValueError("unclosed <%s> at %d" % (tag, pos))


def en_elements(h):
    """(start, end, tag, attrs, inner) for each outermost element marked t-en."""
    out, i = [], 0
    while True:
        m = OPEN_EN.search(h, i)
        if not m:
            return out
        tag, attrs = m.group(1), m.group(2)
        if tag.lower() in VOID or attrs.rstrip().endswith("/"):
            out.append((m.start(), m.end(), tag, attrs, None)); i = m.end(); continue
        cs, ce = _end_of(h, tag, m.end())
        out.append((m.start(), ce, tag, attrs, h[m.end():cs])); i = ce


ATTR_TXT = re.compile(r'\b(alt|aria-label|title|placeholder)="([^"]*)"')


def _hr_attrs(attrs, tr):
    a = re.sub(r'\bt-en\b', 't-hr', attrs)
    a = re.sub(r'\blang="en"', 'lang="hr"', a)
    a = re.sub(r'\bhreflang="en"', 'hreflang="hr"', a)
    # the searchable tables page has a Croatian copy at hr/tables/
    a = a.replace('afritech-tournament-desk/tables/', 'afritech-tournament-desk/hr/tables/')
    a = ATTR_TXT.sub(lambda m: '%s="%s"' % (m.group(1), html.escape(tr(html.unescape(m.group(2))), quote=True)) if m.group(2).strip() else m.group(0), a)
    return a


def strings_in(h):
    """Every English string the pass will look up (for the translation list)."""
    found = []
    for s, e, tag, attrs, inner in en_elements(h):
        for m in ATTR_TXT.finditer(attrs):
            if m.group(2).strip():
                found.append(html.unescape(m.group(2)))
        if inner is not None and norm(inner):
            found.append(inner)
    for m in re.finditer(r'data-rot="([^"]*)"', h):
        for ph in json.loads(html.unescape(m.group(1))).get("photos", []):
            found.append(ph[1])
    for m in re.finditer(r'\bdata-alt-en="([^"]*)"', h):
        if m.group(1).strip():
            found.append(html.unescape(m.group(1)))
    for m in TOPIC.finditer(h):
        d = _topic(m)
        if d and d.get("en"):
            found.append(d["en"])
    return found


# WhatsApp topic on picker buttons: data-topic='{"en":..,"fr":..,"sw":..,"pt":..}' -> add "hr"
TOPIC = re.compile(r"""data-topic=(['"])(.*?)\1""")


def _topic(m):
    try:
        d = json.loads(html.unescape(m.group(2)))
    except ValueError:
        return None
    return d if isinstance(d, dict) else None


def add_hr_html(h, tr):
    parts, last = [], 0
    for s, e, tag, attrs, inner in en_elements(h):
        parts.append(h[last:e])
        if inner is None:
            parts.append("<%s%s>" % (tag, _hr_attrs(attrs, tr)))
        else:
            parts.append("<%s%s>%s</%s>" % (tag, _hr_attrs(attrs, tr), tr(inner) if norm(inner) else inner, tag))
        last = e
    parts.append(h[last:])
    h = "".join(parts)
    # weekly Sports Technology photo: [src, en, fr, sw, pt] -> add hr
    def rot(m):
        d = json.loads(html.unescape(m.group(1)))
        for ph in d.get("photos", []):
            if len(ph) == 5:
                ph.append(tr(ph[1]))
        return 'data-rot="%s"' % html.escape(json.dumps(d, ensure_ascii=False), quote=True)
    h = re.sub(r'data-rot="([^"]*)"', rot, h)
    # data-alt-en="..." -> also data-alt-hr="..."
    h = re.sub(r'\bdata-alt-en="([^"]*)"',
               lambda m: m.group(0) + (' data-alt-hr="%s"' % html.escape(tr(html.unescape(m.group(1))), quote=True) if m.group(1).strip() else ''), h)
    def topic(m):
        d = _topic(m)
        if not d or not d.get("en") or "hr" in d:
            return m.group(0)
        d["hr"] = tr(d["en"])
        return "data-topic='%s'" % html.escape(json.dumps(d, ensure_ascii=False), quote=True)
    h = TOPIC.sub(topic, h)
    return h


# ---------------------------------------------------------------- CSS: copy every Portuguese rule to Croatian
PT_TOKENS = re.compile(r'l-pt\b|t-pt\b|lang="?pt"?\]|:lang\(pt\)|data-vl="?pt"?\]|data-alt-pt')


def _hr_sel(sel):
    return (sel.replace("l-pt", "l-hr").replace("t-pt", "t-hr").replace('lang="pt"]', 'lang="hr"]')
               .replace("lang=pt]", "lang=hr]").replace(":lang(pt)", ":lang(hr)")
               .replace('data-vl="pt"]', 'data-vl="hr"]').replace("data-vl=pt]", "data-vl=hr]").replace("data-alt-pt", "data-alt-hr"))


def add_hr_css(css):
    out, i, n = [], 0, len(css)
    sel_re = re.compile(r'([^{}]+)\{')
    while i < n:
        m = sel_re.match(css, i)
        if not m:
            out.append(css[i]); i += 1; continue
        sel = m.group(1)
        if sel.strip().startswith("@"):
            out.append(m.group(0)); i = m.end(); continue
        # find the end of this declaration block
        j = css.index("}", m.end())
        if PT_TOKENS.search(sel) and "-hr" not in sel:
            extra = [_hr_sel(x) for x in sel.split(",") if PT_TOKENS.search(x)]
            sel = sel.rstrip() + "," + ",".join(x.strip() for x in extra)
        out.append(sel + "{" + css[m.end():j + 1]); i = j + 1
    return "".join(out)


def css_in_html(h):
    return re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + add_hr_css(m.group(2)) + m.group(3), h, flags=re.S)


# ---------------------------------------------------------------- page data in site.js
def _walk(o, tr, found):
    if isinstance(o, dict):
        if "en" in o and "pt" in o and "hr" not in o and isinstance(o["en"], str):
            if found is not None:
                if o["en"].strip() and not o["en"].startswith(("http", "assets/", "../", "./")):
                    found.append(o["en"])
            else:
                v = o["en"]
                hr = v if (not v.strip() or v.startswith(("http", "assets/", "../", "./"))) else tr(v)
                items = list(o.items()); o.clear()
                for k, val in items:
                    o[k] = val
                    if k == "pt":
                        o["hr"] = hr
        for v in list(o.values()):
            _walk(v, tr, found)
    elif isinstance(o, list):
        for v in o:
            _walk(v, tr, found)


def _afts(js):
    i = js.find("window.AFTS=")
    if i < 0:
        return None
    j = js.find("\n", i)
    body = js[i + len("window.AFTS="):j].rstrip().rstrip(";")
    return i, j, json.loads(body)


def js_strings(js):
    r = _afts(js); found = []
    if r:
        _walk(r[2], None, found)
    return found


def add_hr_js(js, tr):
    r = _afts(js)
    if r:
        i, j, data = r
        _walk(data, tr, None)
        js = js[:i] + "window.AFTS=" + json.dumps(data, ensure_ascii=False) + ";" + js[j:]
    return js


# ---------------------------------------------------------------- run over the whole build
def _files(out):
    for d, _, fs in os.walk(out):
        for f in fs:
            yield os.path.join(d, f)


def collect(out):
    """All English strings that need Croatian, in first-seen order."""
    seen, order = set(), []
    for p in sorted(_files(out)):
        if p.endswith(".html"):
            ss = strings_in(open(p, encoding="utf-8").read())
        elif p.endswith("site.js"):
            ss = js_strings(open(p, encoding="utf-8").read())
        else:
            continue
        for s in ss:
            k = norm(s)
            if k and k not in seen:
                seen.add(k); order.append(k)
    return order


HR_MONTHS = ["siječanj", "veljača", "ožujak", "travanj", "svibanj", "lipanj", "srpanj", "kolovoz", "rujan", "listopad", "studeni", "prosinac"]
HR_OF = ["siječnja", "veljače", "ožujka", "travnja", "svibnja", "lipnja", "srpnja", "kolovoza", "rujna", "listopada", "studenoga", "prosinca"]
EN_MONTHS = "January February March April May June July August September October November December".split()


def compose(k, hr):
    """News months, slides and cards whose parts are already translated. The counts and what is on show change with
    the calendar (23 Dec 2026), so they can't wait for a typed entry. A part with no Croatian still stops the build."""
    get = lambda s: hr.get(norm(html.unescape(s))) or hr.get(norm(s))
    m = re.fullmatch(r"(\w+) (\d{4}) · (\d+) items", k)
    if m and m.group(1) in EN_MONTHS:
        n = int(m.group(3))
        w = "stavka" if n % 10 == 1 and n % 100 != 11 else "stavke" if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else "stavki"
        return f"{HR_MONTHS[EN_MONTHS.index(m.group(1))].capitalize()} {m.group(2)}. · {n} {w}"
    esc = lambda s: html.escape(s, quote=True)
    m = re.fullmatch(r"<small>New · (\d+/\d+)</small><b>(.*?)</b><em>(.*?)</em>", k)
    if m:
        b, e = get(m.group(2)), "Pročitajte →" if m.group(3) == "Read it →" else get(m.group(3))
        return b and e and f"<small>Novo · {m.group(1)}</small><b>{esc(b)}</b><em>{e}</em>"
    m = re.fullmatch(r'<span class="m">(\d+) (\w+) (\d{4})</span><b>(.*?)</b><span class="np">(.*?)</span>', k)
    if m and m.group(2) in EN_MONTHS:
        b, p = get(m.group(4)), get(m.group(5))
        return b and p and f'<span class="m">{m.group(1)}. {HR_OF[EN_MONTHS.index(m.group(2))]} {m.group(3)}.</span><b>{esc(b)}</b><span class="np">{esc(p)}</span>'
    return None


def apply_hr(out):
    hr = load_hr()
    missing = []

    def tr(s):
        k = norm(s)
        if k in hr:
            return hr[k]
        c = compose(k, hr)
        if c:
            return c
        if not re.search(r"[A-Za-z]", k) or k in KEEP:
            return s
        missing.append(k); return s

    for p in _files(out):
        if p.endswith(".html"):
            h = open(p, encoding="utf-8").read()
            if "t-en" not in h and "data-alt-en" not in h and "data-rot" not in h:
                continue
            h = css_in_html(add_hr_html(h, tr))
            open(p, "w", encoding="utf-8").write(h)
        elif p.endswith(".css"):
            c = add_hr_css(open(p, encoding="utf-8").read())
            open(p, "w", encoding="utf-8").write(c)
        elif p.endswith("site.js"):
            j = add_hr_js(open(p, encoding="utf-8").read(), tr)
            open(p, "w", encoding="utf-8").write(j)
    miss = sorted(set(missing))
    if miss:
        with open(os.path.join(out, "missing-hr.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(miss) + "\n")
        raise SystemExit("Croatian missing for %d texts: see out/missing-hr.txt (add them to hr.py)" % len(miss))


# Texts that read the same in Croatian (names, brands, numbers). Anything else needs an hr.py entry.
KEEP = {"MatchIQ", "Afritech Sports", "INSAIT JOY", "Soccerbee", "Podcast", "CV Desk"}
