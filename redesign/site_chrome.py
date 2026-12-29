# Shared header + full-screen menu for every page (v4). Run: python3 tools/site_chrome.py
import re, pathlib
import os, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from htmlblocks import elem_end
R = pathlib.Path(os.environ.get("SITE_OUT", str(pathlib.Path(__file__).resolve().parent.parent)))
L = ['en', 'fr', 'sw', 'pt']
def t(*a, tag='span'):
    return ''.join(f'<{tag} class="t t-{k}" lang="{k}">{v}</{tag}>' for k, v in zip(L, a))
DESK = 'https://afritech-advisory.github.io/Afritech-Advisory-afritech-tournament-desk/'
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent))
from now import BARS, LIVE_BAR, GONE, is_on, until_attr
ITEMS = [
 ('', ('Home', 'Accueil', 'Nyumbani', 'Início')),
 ('technology/', ('Sports Technology', 'Technologie sportive', 'Teknolojia ya Michezo', 'Tecnologia Esportiva')),
 ('advisory/', ('Advisory Services', 'Services de conseil', 'Huduma za Ushauri', 'Consultoria')),
 ('innovation/', ('Innovation', 'Innovation', 'Ubunifu', 'Inovação')),
 ('about/', ('About us', 'À propos', 'Kuhusu sisi', 'Sobre nós')),
]
DESKS = [('https://afritech-advisory.github.io/afritech-matchiq/', 'MatchIQ'),
         (DESK, ('Tournament Desk', 'Desk Tournoi', 'Dawati la Mashindano', 'Central do Torneio')),
         ('https://afritech-advisory.github.io/afritech-sports-cv-desk/', ('CV Desk', 'Bureau CV', 'Dawati la CV', 'Central de CV'))]

# v7 (4 Dec 2026, gate 6D): one menu bar on every page. Home · What we do ▾ · Our desks ▾ · News · About · language ▾ · Talk to us.
# Phones get the same groups in the Menu panel. Services link straight to their section on the pillar page.
SERVICES = [
 ('technology/', ('Sports Technology', 'Technologie sportive', 'Teknolojia ya Michezo', 'Tecnologia Esportiva'),
  ('Kit set up and working for your squad', 'Du matériel installé et opérationnel', 'Vifaa vimesimikwa na vinafanya kazi', 'Equipamento instalado e funcionando'),
  [('#insait-joy', ('Smart shin guards', 'Protège-tibias connectés', 'Vilinda-muundi janja', 'Caneleiras inteligentes')),
   ('#soccerbee', ('GPS vests', 'Gilets GPS', 'Fulana za GPS', 'Coletes GPS')),
   ('#pilot', ('Kenya Police pilot', 'Pilote avec la Police du Kenya', 'Majaribio na Polisi wa Kenya', 'Piloto com a Polícia do Quênia'))]),
 ('advisory/', ('Advisory Services', 'Services de conseil', 'Huduma za Ushauri', 'Consultoria'),
  ('Evidence for every football decision', 'Des preuves pour chaque décision', 'Ushahidi kwa kila uamuzi wa soka', 'Evidências para cada decisão'),
  [('#analytics', ('Match analysis and MatchIQ', 'Analyse de match et MatchIQ', 'Uchambuzi wa mechi na MatchIQ', 'Análise de jogo e MatchIQ')),
   ('#scouting', ('Scouting dossiers', 'Dossiers de recrutement', 'Ripoti za uskauti', 'Dossiês de scouting')),
   ('#cv', ('Football CVs', 'CV football', 'CV za soka', 'Currículos de futebol')),
   ('#legal', ('Contracts and transfers', 'Contrats et transferts', 'Mikataba na uhamisho', 'Contratos e transferências')),
   ('#education', ('Workshops and webinars', 'Ateliers et webinaires', 'Warsha na semina za mtandaoni', 'Workshops e webinars'))]),
 ('innovation/', ('Innovation', 'Innovation', 'Ubunifu', 'Inovação'),
  ('What we build and run ourselves', 'Ce que nous construisons et faisons vivre', 'Tunachojenga na kuendesha wenyewe', 'O que criamos e operamos'),
  [('#course', ('From Footage to Analyst course', 'Formation De la vidéo à l’analyste', 'Kozi ya Kutoka Video Hadi Mchambuzi', 'Curso Do vídeo ao analista')),
   ('#desk', ('Tournament desks', 'Desks de tournoi', 'Madawati ya mashindano', 'Centrais de torneio')),
   ('#nations', ('Africa’s ten at the U-17 World Cup', 'Les dix d’Afrique au Mondial U-17', 'Kumi wa Afrika Kombe la Dunia U-17', 'As dez da África na Copa Sub-17')),
   ('#juniori', ('1. HNL Juniori desk', 'Desk 1. HNL Juniori', 'Dawati la 1. HNL Juniori', 'Central da 1. HNL Juniori')),
   ('#podcast', ('Deep Dive Into Soccer podcast', 'Podcast Deep Dive Into Soccer', 'Podikasti ya Deep Dive Into Soccer', 'Podcast Deep Dive Into Soccer'))]),
]
import json as _json, html as _html
DESK_LIST = [
 (DESK + 'intercontinental-cup-2026/', ('Intercontinental Cup Desk', 'Desk Coupe intercontinentale', 'Dawati la Kombe la Intercontinental', 'Central da Copa Intercontinental'),
  ('Every goal as an analysis film, in four languages', 'Chaque but en film d’analyse, en quatre langues', 'Kila bao kama filamu ya uchambuzi, kwa lugha nne', 'Cada gol em filme de análise, em quatro idiomas')),
 (DESK + 'qatar-u17-2026/', ('U-17 Tournament Desk', 'Desk Tournoi U-17', 'Dawati la Mashindano U-17', 'Central de Análise do Mundial Sub-17'),
  ('Every match of Africa’s ten at the U-17 World Cup', 'Chaque match des dix nations africaines au Mondial U-17', 'Kila mechi ya timu kumi za Afrika kwenye Kombe la Dunia U-17', 'Cada jogo das dez seleções africanas na Copa Sub-17')),
 (DESK + 'hnl-juniori/', ('1. HNL Juniori Desk', 'Desk 1. HNL Juniori', 'Dawati la 1. HNL Juniori', 'Central da 1. HNL Juniori'),
  ('Croatia’s under-19 league: table, results and every club', 'Le championnat croate des moins de 19 ans : classement, résultats et chaque club', 'Ligi ya Kroatia ya chini ya miaka 19: msimamo, matokeo na kila klabu', 'A liga croata sub-19: classificação, resultados e todos os clubes')),
 ('https://afritech-advisory.github.io/afritech-sports-cv-desk/', ('CV Desk', 'Bureau CV', 'Dawati la CV', 'Central de CV'),
  ('Football CVs for players, coaches, scouts and analysts', 'CV football pour joueurs, entraîneurs, recruteurs et analystes', 'CV za soka kwa wachezaji, makocha, maskauti na wachambuzi', 'Currículos para jogadores, técnicos, olheiros e analistas')),
 ('https://afritech-advisory.github.io/afritech-matchiq/', ('MatchIQ', 'MatchIQ', 'MatchIQ', 'MatchIQ'),
  ('Match analysis you can open on a phone', 'Analyse de match à ouvrir sur téléphone', 'Uchambuzi wa mechi unaofunguka kwenye simu', 'Análise de jogo para abrir no celular')),
]
LANG_NAMES = [('en', 'English'), ('fr', 'Français'), ('sw', 'Kiswahili'), ('pt', 'Português')]
# Croatian joined 16 Dec 2026; its text is added by redesign/croatian.py at the end of the build
LANG_PICK = LANG_NAMES + [('hr', 'Hrvatski')]
W_HOME = ('Home', 'Accueil', 'Nyumbani', 'Início')
W_WHAT = ('What we do', 'Ce que nous faisons', 'Tunachofanya', 'O que fazemos')
W_DESKS = ('Our desks', 'Nos desks', 'Madawati yetu', 'Nossas centrais de análise')
W_NEWS = ('News', 'Actualités', 'Habari', 'Notícias')
W_ABOUT = ('About us', 'À propos', 'Kuhusu sisi', 'Sobre nós')
W_TALK = ('Talk to us', 'Parlons-en', 'Ongea nasi', 'Fale com a gente')
# phone bottom bar, third button (Andrew, 16 Dec 2026, Gatekeeper 1D): wording as the free match read offer on Advisory
W_READ = ('Free match read', 'Lecture de match gratuite', 'Uchambuzi wa mechi bure', 'Leitura de partida grátis')
MB_READ_TOPIC = _html.escape(_json.dumps(dict(zip(('en', 'fr', 'sw', 'pt'), ('a free match read',) + W_READ[1:])), ensure_ascii=False), quote=True)
W_LANG = ('Language', 'Langue', 'Lugha', 'Idioma')
CONTACT = ('<a href="mailto:andrewrukidi@gmail.com">andrewrukidi@gmail.com</a> · <a href="tel:+254723859787">+254 723 859 787</a> · '
           '<a href="https://www.linkedin.com/company/afritech-sports-technology-and-innovation-group-limited/" target="_blank" rel="noopener">LinkedIn ↗</a>')

def live_bar(base):
    """The bar under the menu on every page. What it says is a setting: LIVE_BAR in now.py."""
    b = BARS.get(LIVE_BAR) if LIVE_BAR else None
    if not b or not is_on(b["until"]):
        return ''
    ext = b["href"].startswith("http")
    a = f'href="{b["href"] if ext else base + b["href"]}"' + (' target="_blank" rel="noopener"' if ext else '')
    go = f'<a class="lb-go" {a}>{t(*b["go"])} <span class="lb-ar" aria-hidden="true">→</span></a>'
    if b.get("ticker"):  # a live desk: the bar scrolls the desk's latest news
        mid = (f'<a class="lb-tag" {a}><i></i>{t(*b["tag"])}<b>{t(*b["text"])}</b></a>\n'
               f'<div class="lb-tick" data-desk-ticker aria-label="Latest from the Tournament Desk" tabindex="0"><div class="lb-run"></div></div>\n')
        cls = 'lbar'
    else:
        mid = f'<span class="lb-tag">{t(*b["tag"])}</span><a class="lb-txt" {a}>{t(*b["text"])}</a>'
        cls = 'lbar lb-now'
    return f'<div class="{cls}"{until_attr(b["until"])}><div class="lbar-in">{mid}{go}</div></div>{GONE}'

def header(base, active):
    def cur(href):
        return ' aria-current="page" class="on"' if href == active else ''
    home = base or './'
    cols = ''
    for href, name, line, items in SERVICES:
        sub = ''.join(f'<li><a href="{base}{href}{h}">{t(*n)}</a></li>' for h, n in items)
        cols += f'<div class="dd7-col"><a class="dd7-h" href="{base}{href}"{cur(href)}>{t(*name)}<small>{t(*line)}</small></a><ul>{sub}</ul></div>'
    desks = ''.join(f'<a class="dd7-desk" href="{u}" target="_blank" rel="noopener"><b>{t(*n)} <span aria-hidden="true">↗</span></b><small>{t(*d)}</small></a>' for u, n, d in DESK_LIST)
    what_on = ' data-on' if active in ('technology/', 'advisory/', 'innovation/') else ''
    nav = (f'<nav class="nav7" aria-label="Main"><a class="n7" href="{home}"{cur("")}>{t(*W_HOME)}</a>'
           f'<details class="dd7"{what_on}><summary class="n7">{t(*W_WHAT)}<i aria-hidden="true"></i></summary><div class="dd7-panel dd7-what">{cols}</div></details>'
           f'<details class="dd7"><summary class="n7">{t(*W_DESKS)}<i aria-hidden="true"></i></summary><div class="dd7-panel dd7-desks">{desks}</div></details>'
           f'<a class="n7" href="{base}news/"{cur("news/")}>{t(*W_NEWS)}</a><a class="n7" href="{base}about/"{cur("about/")}>{t(*W_ABOUT)}</a></nav>')
    lang = ('<details class="lang7"><summary><span class="sr7">' + t(*W_LANG) + ': </span>' + ''.join(f'<span class="t t-{k}" lang="{k}">{k.upper()}</span>' for k, _ in LANG_NAMES)
            + '<i aria-hidden="true"></i></summary><div class="lang7-panel">' + ''.join(f'<label for="l-{k}">{n}</label>' for k, n in LANG_PICK) + '</div></details>')
    mcols = ''
    for href, name, line, items in SERVICES:
        mcols += f'<li><a class="m7-h" href="{base}{href}"{cur(href)}>{t(*name)}</a><ul>' + ''.join(f'<li><a href="{base}{href}{h}">{t(*n)}</a></li>' for h, n in items) + '</ul></li>'
    mdesks = ''.join(f'<li><a class="m7-h" href="{u}" target="_blank" rel="noopener">{t(*n)} ↗</a><small>{t(*d)}</small></li>' for u, n, d in DESK_LIST)
    mlangs = ''.join(f'<label for="l-{k}">{n}</label>' for k, n in LANG_PICK)
    menu = (f'<nav class="menu menu7" id="menu" aria-label="Menu" aria-hidden="true"><div class="menu-in">'
            f'<a class="m7-top" href="{home}"{cur("")}>{t(*W_HOME)}</a>'
            f'<details class="m7" open><summary>{t(*W_WHAT)}</summary><ul class="m7-list">{mcols}</ul></details>'
            f'<details class="m7"><summary>{t(*W_DESKS)}</summary><ul class="m7-list">{mdesks}</ul></details>'
            f'<a class="m7-top" href="{base}news/"{cur("news/")}>{t(*W_NEWS)}</a>'
            f'<a class="m7-top" href="{base}about/"{cur("about/")}>{t(*W_ABOUT)}</a>'
            f'<p class="mk">{t(*W_LANG)}</p><div class="mlangs">{mlangs}</div>'
            f'<button type="button" class="btn go1 m7-talk" data-pick="">{t(*W_TALK)}</button>'
            f'<p class="m7-contact">{CONTACT}</p></div></nav>')
    top = (f'<header class="top top7"><div class="top-in"><a class="brand" href="{home}" aria-label="Afritech Sports home"><img src="{base}assets/img/logo.jpg" alt="Afritech Sports logo" width="44" height="44"><b>Afritech Sports<small>Technology &amp; Innovation Group · Nairobi</small></b></a>\n'
           f'{nav}{lang}<button type="button" class="talk7" data-pick="">{t(*W_TALK)}</button>\n'
           f'<button type="button" class="menu-btn" aria-expanded="false" aria-controls="menu"><span class="mb-l">{t("Menu", "Menu", "Menyu", "Menu")}</span><span class="mb-x" aria-hidden="true"><i></i><i></i></span></button></div>\n'
           f'{live_bar(base)}</header>\n')
    mbar = (f'<div class="mbar"><a href="{home}" class="mb-home">{t(*W_HOME)}</a><button type="button" class="mb-read" data-pick="club" data-topic=\'{MB_READ_TOPIC}\'>{t(*W_READ)}</button><button type="button" data-pick=""><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18v14H3z" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3 6l9 7 9-7" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>{t(*W_TALK)}</button></div>')
    return top + menu + '\n' + mbar

PAGES = {'index.html': ('', ''), 'technology/index.html': ('../', 'technology/'), 'advisory/index.html': ('../', 'advisory/'),
         'innovation/index.html': ('../', 'innovation/'), 'privacy/index.html': ('../', ''), 'about/index.html': ('../', 'about/'), 'news/index.html': ('../', 'news/'), 'course/index.html': ('../', 'innovation/'), 'caf-womens-champions-league-final/index.html': ('../', 'news/')}
if __name__ == '__main__':
    for f, (base, act) in PAGES.items():
        p = R / f
        if not p.exists(): continue
        s = p.read_text(encoding='utf-8')
        a = s.index('<header class="top')
        b = elem_end(s, a)
        for tag in ('<nav class="menu', '<div class="mbar">'):
            k = len(s[b:]) - len(s[b:].lstrip())
            if s[b + k:].startswith(tag):
                b = elem_end(s, b + k)
        s = s[:a] + header(base, act) + s[b:]
        p.write_text(s, encoding='utf-8'); print('header ->', f)
