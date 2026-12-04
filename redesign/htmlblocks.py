# Small helpers to cut whole elements out of the built pages (balanced tags, no parser dependency).
import re
VOID = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'col', 'area', 'base', 'embed', 'track', 'wbr'}
def elem_end(s, i):
    """i points at '<tag'; return the index just after its matching close tag."""
    tag = re.match(r'<([a-zA-Z0-9]+)', s[i:]).group(1).lower()
    if tag in VOID:
        return s.index('>', i) + 1
    pat = re.compile(r'<(/?)%s\b[^>]*?(/?)>' % tag, re.I)
    depth = 0
    for m in pat.finditer(s, i):
        if m.group(1):
            depth -= 1
            if depth == 0:
                return m.end()
        elif not m.group(2):
            depth += 1
    raise ValueError('unbalanced ' + tag)
def children(s, a, b):
    """top-level elements (and stray text) between a and b, as (start, end) pairs"""
    out, i = [], a
    while i < b:
        j = s.find('<', i)
        if j < 0 or j >= b:
            break
        if s.startswith('<!--', j):
            i = s.index('-->', j) + 3
            continue
        if s[j + 1] == '/':
            break
        e = elem_end(s, j)
        out.append((j, e))
        i = e
    return out
def inner(s, i):
    """(start, end) of the content of the element at i"""
    return s.index('>', i) + 1, elem_end(s, i) - len(re.match(r'<([a-zA-Z0-9]+)', s[i:]).group(1)) - 3
def label(x):
    m = re.match(r'<([a-zA-Z0-9]+)([^>]*)>', x)
    a = m.group(2)
    idm = re.search(r'\bid="([^"]+)"', a)
    cm = re.search(r'\bclass="([^"]+)"', a)
    dm = re.search(r'\b(data-[a-z]+)=', a)
    return m.group(1) + ('#' + idm.group(1) if idm else '') + ('.' + cm.group(1).replace(' ', '.') if cm else '') + ('[' + dm.group(1) + ']' if dm and not idm else '')
