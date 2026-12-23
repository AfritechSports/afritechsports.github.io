"""Newest-first check (Andrew, 23 Dec 2026): "Always the new info needs to be on top and the rest descending in that order ...
this applies to the whole website in all languages. That's the rule."

Reads the built pages (every language copy) and stops the build when
 - a dated list (data-dated="...") has an item without a date, or an item newer than the one above it;
 - a news card, event card, episode, month or news slide shows up anywhere without a date;
 - a list that must be there is missing from its page.
A pinned item (data-pin) may sit on top while its pin runs; nothing may sit above it.
Run: python3 scripts/newest_first_check.py [out]
"""
import pathlib, re, sys
from html.parser import HTMLParser

VOID = {"img", "input", "br", "source", "meta", "link", "hr", "path", "rect", "circle", "line", "wbr", "track", "area", "base", "col", "embed"}
MUST_DATE = {"ni": "news card", "evc": "event card", "nmonth": "news month", "hs-news": "news slide"}
NEED = {"news": {"news", "months", "episodes"}, "advisory": {"events", "work"}}
DAY = re.compile(r"\d{4}-\d{2}(-\d{2})?$")


class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.stack = []; self.lists = []; self.bad = []; self.slides = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs); cls = (a.get("class") or "").split(); d = a.get("data-date")
        for c, name in MUST_DATE.items():
            if c in cls and not DAY.match(d or ""):
                self.bad.append(f"a {name} has no date")
        if "hs-news" in cls:
            self.slides.append((d or "", "data-pin" in a))
        if self.stack and self.stack[-1][1] is not None:      # direct child of a dated list
            self.stack[-1][1][1].append((d or "", "data-pin" in a))
        entry = None
        if "data-dated" in a:
            entry = (a["data-dated"], []); self.lists.append(entry)
        if tag not in VOID:
            self.stack.append((tag, entry))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]; return


def order(name, items):
    out = []
    for n, (d, pin) in enumerate(items):
        if not DAY.match(d):
            out.append(f"{name}: item {n + 1} has no date")
    seen = False; rest = []
    for d, pin in items:
        if pin and seen:
            out.append(f"{name}: a pinned item is not on top")
        if not pin:
            seen = True; rest.append(d)
    for a, b in zip(rest, rest[1:]):
        if b > a:
            out.append(f"{name}: {b} comes below {a}")
    return out


def check(root):
    bad, lists = [], 0
    for f in sorted(root.rglob("*.html")):
        p = P(); p.feed(f.read_text(encoding="utf-8"))
        rel = f.relative_to(root)
        errs = list(p.bad) + (order("news slides", p.slides) if p.slides else [])
        for name, items in p.lists:
            lists += 1; errs += order(name, items)
            if not items:
                errs.append(f"{name}: empty list")
        if len(rel.parts) == 2 and rel.parts[0] in NEED:
            errs += [f"the {n} list is missing" for n in NEED[rel.parts[0]] - {x[0] for x in p.lists}]
            if rel.parts[0] == "news":   # the latest items, then the months: one unbroken run
                errs += order("whole News page", [x for name, items in p.lists if name == "news" for x in items])
        bad += [f"{rel}: {e}" for e in errs]
    return bad, lists


if __name__ == "__main__":
    bad, n = check(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "out"))
    print("\n".join(bad[:40]) if bad else f"newest-first check passed: {n} dated lists")
    sys.exit(1 if bad else 0)
