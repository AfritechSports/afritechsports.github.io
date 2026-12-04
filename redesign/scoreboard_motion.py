"""Beyond the Scoreboard: the 11 checks building up on a 4-3-3, as one inline SVG.

Brand settled 3 Dec 2026: navy #041448, blue #006CD2, tints #EEF1F7 / #E4EAF3 / #E6F0FA, Montserrat only.
Motion rule: plays once when it scrolls into view, then holds the finished graphic with a Replay button.
No loop. prefers-reduced-motion, no JavaScript or the lite (data-saver) mode show the finished graphic.
The same SVG renders the LinkedIn GIF and MP4 (scripts/render_scoreboard.py).
"""

LANGS = ("en", "fr", "sw", "pt")

TITLE = ("BEYOND THE SCOREBOARD", "AU-DELÀ DU SCORE", "ZAIDI YA MATOKEO", "ALÉM DO PLACAR")
SUB = ("11 checks before a recruitment decision", "11 vérifications avant de recruter",
       "Ukaguzi 11 kabla ya uamuzi wa usajili", "11 verificações antes de contratar")
END = ("11 checks. One clear decision.", "11 vérifications. Une décision claire.",
       "Ukaguzi 11. Uamuzi mmoja wa wazi.", "11 verificações. Uma decisão clara.")
REPLAY = ("Replay", "Rejouer", "Cheza tena", "Ver de novo")

# position, pitch x, pitch y, side, card y, names (en, fr, sw, pt): every name fits its card
CHECKS = [
    ("ST", 360, 232, "L", 196, ("Club", "Club", "Klabu", "Clube")),
    ("LW", 300, 296, "L", 276, ("Agent", "Agent", "Wakala", "Agente")),
    ("RW", 420, 296, "R", 236, ("Federation", "Fédération", "Shirikisho", "Federação")),
    ("LCM", 306, 452, "L", 420, ("Functional role", "Rôle fonctionnel", "Jukumu uwanjani", "Função em campo")),
    ("RCM", 414, 452, "R", 380, ("Game-model fit", "Adéquation au jeu", "Ufanisi kwa mfumo", "Encaixe no modelo")),
    ("CM", 360, 512, "R", 470, ("Pathway", "Parcours", "Njia ya maendeleo", "Trajetória")),
    ("LB", 290, 640, "L", 576, ("Live scouting", "Observation directe", "Uskauti uwanjani", "Observação ao vivo")),
    ("RB", 430, 640, "R", 576, ("Player records", "Dossiers joueur", "Kumbukumbu", "Registros")),
    ("LCB", 334, 700, "L", 666, ("Full-match video", "Vidéo match entier", "Video ya mechi", "Vídeo do jogo todo")),
    ("RCB", 386, 700, "R", 666, ("EPTS data", "Données EPTS", "Data za EPTS", "Dados EPTS")),
    ("GK", 360, 806, "R", 762, ("Verification", "Vérification", "Uthibitisho", "Verificação")),
]

NAVY, GREEN, GREEN_TXT = "#041448", "#006CD2", "#0059AD"
TINT, CARD, MINT, DEEP = "#EEF1F7", "#E4EAF3", "#E6F0FA", "#041448"
START, STEP = 1.6, 0.75          # seconds: first check, gap between checks
TOTAL = START + STEP * len(CHECKS) + 1.2   # end line lands, then the graphic holds


def _txt(x, y, words, cls, extra="", only=None):
    """One <text> per language; the site's language switch shows one of them."""
    out = []
    for i, l in enumerate(LANGS):
        if only and l != only:
            continue
        lang_cls = "" if only else f" t t-{l}"
        out.append(f'<text x="{x}" y="{y}" class="{cls}{lang_cls}" lang="{l}"{extra}>{words[i]}</text>')
    return "".join(out)


def svg(only=None, uid="sb"):
    """The graphic. only='en' renders one language (for the video files)."""
    p = []
    a = p.append
    a(f'<svg class="sb-svg" viewBox="0 0 720 900" role="img" aria-labelledby="{uid}-t" xmlns="http://www.w3.org/2000/svg">')
    a(f'<title id="{uid}-t">Afritech Sports scouting method: Beyond the Scoreboard. Eleven checks before a recruitment decision, '
      'lined up on a 4-3-3: club, agent, federation, functional role, game-model fit, pathway, live scouting, '
      'player records, full-match video, EPTS data and verification.</title>')
    a(f'<rect width="720" height="900" fill="{TINT}"/>')
    # header
    a('<g class="sbh">')
    a(f'<text x="36" y="44" class="sb-brand">AFRITECH SPORTS</text>')
    a(f'<rect x="36" y="56" width="64" height="5" fill="{GREEN}"/>')
    a(_txt(36, 112, TITLE, "sb-title", only=only))
    a(_txt(36, 148, SUB, "sb-sub", only=only))
    a('</g>')
    # pitch: 180 wide, attacking upward
    a('<g class="sbp">')
    a(f'<rect x="270" y="186" width="180" height="660" rx="6" fill="{GREEN}"/>')
    for k in range(6):
        a(f'<rect x="270" y="{186 + k * 110}" width="180" height="55" fill="#1A9147" opacity=".55"/>')
    L = f'fill="none" stroke="{MINT}" stroke-width="2.5" class="sbl"'
    a(f'<path d="M282 198H438V834H282Z" {L} pathLength="1"/>')
    a(f'<line x1="282" y1="516" x2="438" y2="516" {L} pathLength="1"/>')
    a(f'<circle cx="360" cy="516" r="34" {L} pathLength="1"/>')
    a(f'<path d="M318 198V258H402V198" {L} pathLength="1"/>')
    a(f'<path d="M318 834V774H402V834" {L} pathLength="1"/>')
    a('</g>')
    # the eleven checks
    for i, (pos, px, py, side, cy, names) in enumerate(CHECKS):
        d = START + STEP * i
        cx, cw, ch = (12 if side == "L" else 466), 242, 58
        lx = cx + cw if side == "L" else cx
        a(f'<g class="sbi" style="--d:{d:.2f}s">')
        mx = (lx + px) / 2
        a(f'<polyline points="{lx},{cy + ch / 2} {mx},{cy + ch / 2} {mx},{py} {px},{py}" '
          f'fill="none" stroke="{NAVY}" stroke-width="2.5" pathLength="1" class="sbc"/>')
        a(f'<g class="sbd"><circle cx="{px}" cy="{py}" r="19" fill="{NAVY}" stroke="{TINT}" stroke-width="3"/>'
          f'<text x="{px}" y="{py + 5}" class="sb-pos" text-anchor="middle">{pos}</text></g>')
        a(f'<g class="sbk"><rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="8" fill="{CARD}" stroke="{NAVY}" stroke-width="2"/>'
          f'<rect x="{cx}" y="{cy}" width="7" height="{ch}" rx="3" fill="{GREEN}"/>'
          f'<text x="{cx + 20}" y="{cy + 22}" class="sb-n">{i + 1:02d} · {pos}</text>')
        a(_txt(cx + 20, cy + 46, names, "sb-name", only=only))
        a('</g></g>')
    # end line
    a(f'<g class="sbe" style="--d:{START + STEP * len(CHECKS) + .2:.2f}s"><rect x="36" y="852" width="648" height="38" rx="19" fill="{NAVY}"/>')
    a(_txt(360, 878, END, "sb-end", extra=' text-anchor="middle"', only=only))
    a('</g></svg>')
    return "".join(p)


CSS = f"""
.sb{{position:relative}}
.poster.sb{{border-color:{CARD};background:{CARD}!important}}
.poster.sb:after{{background:{GREEN};opacity:.85}}
.sb-svg{{width:100%;height:auto;display:block}}
.sb-brand{{font:700 15px Montserrat,system-ui,sans-serif;letter-spacing:.18em;fill:{NAVY}}}
.sb-title{{font:800 40px Montserrat,system-ui,sans-serif;fill:{NAVY};letter-spacing:.01em}}
.sb-sub{{font:600 20px Montserrat,system-ui,sans-serif;fill:{GREEN_TXT}}}
.sb-pos{{font:700 12px Montserrat,system-ui,sans-serif;fill:{TINT}}}
.sb-n{{font:700 13px Montserrat,system-ui,sans-serif;letter-spacing:.08em;fill:{GREEN_TXT}}}
.sb-name{{font:700 18px Montserrat,system-ui,sans-serif;fill:{NAVY}}}
.sb-end{{font:700 18px Montserrat,system-ui,sans-serif;fill:{TINT}}}
.sb-replay{{display:block;margin:10px auto 2px;font:700 15px Montserrat,system-ui,sans-serif;color:#fff;background:{GREEN};border:0;border-radius:999px;padding:10px 18px;min-height:44px;cursor:pointer;opacity:0;pointer-events:none;transition:opacity .3s}}
.sb.done .sb-replay{{opacity:1;pointer-events:auto}}
.sb-replay:focus-visible{{outline:3px solid {NAVY};outline-offset:3px}}
/* only animate when the script has armed it; otherwise the finished graphic shows */
.sb.armed .sbh,.sb.armed .sbp>rect,.sb.armed .sbd,.sb.armed .sbk,.sb.armed .sbe{{opacity:0}}
.sb.armed .sbl,.sb.armed .sbc{{stroke-dasharray:1;stroke-dashoffset:1}}
.sb.play .sbh{{animation:sbFade .6s ease-out forwards}}
.sb.play .sbp>rect{{animation:sbFade .6s ease-out .3s forwards}}
.sb.play .sbl{{animation:sbDraw 1s ease-out .5s forwards}}
.sb.play .sbd{{animation:sbFade .35s ease-out var(--d) forwards}}
.sb.play .sbc{{animation:sbDraw .4s ease-out calc(var(--d) + .15s) forwards}}
.sb.play .sbk{{animation:sbRise .45s ease-out calc(var(--d) + .3s) forwards}}
.sb.play .sbe{{animation:sbFade .5s ease-out var(--d) forwards}}
.sbk{{transform-box:fill-box}}
@keyframes sbFade{{to{{opacity:1}}}}
@keyframes sbDraw{{to{{stroke-dashoffset:0}}}}
@keyframes sbRise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{.sb .sbh,.sb .sbp>rect,.sb .sbd,.sb .sbk,.sb .sbe{{opacity:1!important;animation:none!important}}.sb .sbl,.sb .sbc{{stroke-dashoffset:0!important;animation:none!important}}}}
"""

JS = f"""<script>(function(){{var b=document.querySelectorAll('.sb');if(!b.length)return;
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var lite=navigator.connection&&(navigator.connection.saveData||/2g/.test(navigator.connection.effectiveType||''));
if(reduce||lite||!('IntersectionObserver' in window))return;
b.forEach(function(el){{el.classList.add('armed');var btn=el.querySelector('.sb-replay'),t;
function play(){{el.classList.remove('play','done');void el.offsetWidth;el.classList.add('play');clearTimeout(t);t=setTimeout(function(){{el.classList.add('done')}},{int(TOTAL * 1000)})}}
if(btn)btn.addEventListener('click',play);
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{io.unobserve(el);play()}}}})}},{{threshold:.35}});io.observe(el)}})}})();</script>"""


def block(t):
    """Site block. t() is the site's four-language helper."""
    return (f'<div class="poster sb">{svg()}'
            f'<button type="button" class="sb-replay">{t(*REPLAY)}</button></div>')
