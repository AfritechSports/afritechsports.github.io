"""What stands out on the site right now, and the newest-first rule (Andrew, 23 Dec 2026).

The next event is a one-line change: point LIVE_BAR at another entry in BARS (add the entry first if it is new).
Set LIVE_BAR = None for no bar. Everything here takes itself down at the end of its last day, Nairobi time:
the build leaves it out, and a small script on the page removes it for readers if the site has not been rebuilt.
"until" is the first day it is gone, so 2027-01-05 means "to the end of 4 January 2027".
Every text carries en, fr, sw, pt (Croatian comes from hr.py; a missing one stops the build).
"""
import datetime as dt
import os

DESK = "https://afritech-advisory.github.io/Afritech-Advisory-afritech-tournament-desk/"

LIVE_BAR = "course"          # <- the one line to change for the next event

BARS = {
    "course": {
        "until": "2027-01-05", "href": "course/",
        "tag": ("Online course", "Formation en ligne", "Kozi ya mtandaoni", "Curso online"),
        "text": ("<b>From Footage to Analyst</b> Register by Monday 4 January",
                 "<b>De la vidéo à l'analyste</b> Inscriptions jusqu'au lundi 4 janvier",
                 "<b>Kutoka Video Hadi Mchambuzi</b> Usajili hadi Jumatatu tarehe 4 Januari",
                 "<b>Do vídeo ao analista</b> Inscrições até segunda, 4 de janeiro"),
        "go": ("Register now", "S'inscrire maintenant", "Jisajili sasa", "Inscreva-se agora"),
    },
    # the U-17 World Cup desk, live until the final on 13 December 2026; "ticker" fills the bar with the desk's latest news
    "u17": {
        "until": "2026-12-14", "href": DESK + "qatar-u17-2026/", "ticker": True,
        "tag": ("Live", "En direct", "Moja kwa moja", "Ao vivo"),
        "text": ("U-17 World Cup · Qatar 2026", "Coupe du monde U-17 · Qatar 2026", "Kombe la Dunia U-17 · Qatar 2026", "Copa Sub-17 · Catar 2026"),
        "go": ("Open the desk", "Ouvrir le desk", "Fungua dawati", "Abrir a central"),
    },
}

COURSE_UNTIL = "2027-01-05"      # registration closes at the end of Monday 4 January 2027: block, news pin and slide go with it
LIVE_DESK_UNTIL = "2026-12-14"   # home page U-17 live desk (finished; the desk itself stays under Our desks and Innovation)


def nairobi_today():
    """Today in Nairobi. AFTS_TODAY=2027-01-05 python3 build.py builds the site as it will be on that day (for tests)."""
    if os.environ.get("AFTS_TODAY"):
        return dt.date.fromisoformat(os.environ["AFTS_TODAY"])
    return (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=3)).date()


def is_on(until):
    return nairobi_today() < dt.date.fromisoformat(until)


def until_attr(until):
    return f' data-show-until="{until}T00:00:00+03:00"'


# goes right after an element with data-show-until: takes it out before the reader sees it, so no gap is left
GONE = ("<script>(function(s){var e=s.previousElementSibling;if(e&&Date.now()>=Date.parse(e.getAttribute('data-show-until')))"
        "e.parentNode.removeChild(e)})(document.currentScript)</script>")


# ---------------------------------------------------------------- newest first
def newest_first(items, key="date", what="list"):
    """Sort a dated list by its ISO date, newest first. Items of the same day keep their typed order.
    An item with no date, or a date that is not YYYY-MM-DD, stops the build."""
    for it in items:
        d = it.get(key) if isinstance(it, dict) else it[key]
        try:
            assert isinstance(d, str) and len(d) == 10
            dt.date.fromisoformat(d)
        except (AssertionError, ValueError):
            raise SystemExit(f"Build stopped: an item in the {what} has no valid date ({key}={d!r}): {str(it)[:160]}")
    return sorted(items, key=lambda it: it[key], reverse=True)


def pinned_first(items):
    """Newest first, with any item whose "pin" date has not passed on top."""
    pins = [it for it in items if it.get("pin") and is_on(it["pin"])]
    return pins + [it for it in items if it not in pins]
