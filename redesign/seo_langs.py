"""One address per language for search engines (Andrew, 16 Dec 2026, Gatekeeper 4D: "the google search
should do the same for the other languages too").

Every page keeps its English address (technology/) and gets one copy per language in the same folder
(technology/fr.html, sw.html, pt.html, hr.html). Each copy opens in its language without any script,
carries its own <html lang>, title, description and share text, and lists every language version with
hreflang, so Google shows French searchers the French page, Croatian searchers the Croatian page, and so on.
Links inside a language copy go to the same language copy of the other pages. Runs last in the build.
"""
import os, re, html, json

SITE = "https://afritechsports.github.io/"
LANGS = ["en", "fr", "sw", "pt", "hr"]
HREFLANG = {"en": "en", "fr": "fr", "sw": "sw", "pt": "pt-BR", "hr": "hr"}
OG_LOCALE = {"en": "en_GB", "fr": "fr_FR", "sw": "sw_KE", "pt": "pt_BR", "hr": "hr_HR"}
PAGES = ["", "technology/", "advisory/", "innovation/", "about/", "news/", "privacy/", "course/", "course-payment/"]
NOT_IN_SITEMAP = {"course-payment/"}  # for registered learners only, kept out of search

# title, description per page and language
META = {
"": {
 "en": ("Afritech Sports | Football scouting, match analysis and player data for African football",
        "African football talent, backed by evidence. Afritech Sports in Nairobi delivers scouting dossiers, MatchIQ match analysis, video analysis, football CVs, GPS player tracking and FIFA training-reward guidance for clubs, academies, agents and federations, in English, French, Swahili, Portuguese and Croatian."),
 "fr": ("Afritech Sports | Recrutement, analyse de match et données joueurs pour le football africain",
        "Le talent du football africain, preuves à l’appui. Afritech Sports, à Nairobi, réalise des dossiers de recrutement, l’analyse de match MatchIQ, l’analyse vidéo, des CV football, le suivi GPS des joueurs et des conseils sur les indemnités de formation FIFA pour les clubs, académies, agents et fédérations."),
 "sw": ("Afritech Sports | Uskauti, uchambuzi wa mechi na takwimu za wachezaji kwa soka la Afrika",
        "Vipaji vya soka la Afrika vikiungwa mkono na ushahidi. Afritech Sports ya Nairobi inatoa ripoti za uskauti, uchambuzi wa mechi wa MatchIQ, uchambuzi wa video, CV za soka, ufuatiliaji wa GPS wa wachezaji na ushauri kuhusu fidia za mafunzo za FIFA kwa klabu, akademia, mawakala na mashirikisho."),
 "pt": ("Afritech Sports | Scouting, análise de jogo e dados de jogadores do futebol africano",
        "O talento do futebol africano, com evidências. A Afritech Sports, em Nairóbi, entrega dossiês de scouting, análise de jogo MatchIQ, análise de vídeo, currículos de futebol, monitoramento GPS de jogadores e orientação sobre as compensações de formação da FIFA para clubes, academias, agentes e federações."),
 "hr": ("Afritech Sports | Skautiranje, analiza utakmica i podaci o igračima afričkog nogometa",
        "Afrički nogometni talenti, potkrijepljeni dokazima. Afritech Sports iz Nairobija izrađuje skautske dosjee, MatchIQ analize utakmica, video analize, nogometne životopise, GPS praćenje igrača i savjete o FIFA naknadama za školovanje igrača za klubove, akademije, agente i saveze."),
},
"technology/": {
 "en": ("Afritech Sports | Sports Technology",
        "INSAIT JOY smart shin guards and Soccerbee GPS tracking for African clubs, academies, schools and federations, set up and staff trained by Afritech Sports."),
 "fr": ("Afritech Sports | Technologie sportive",
        "Protège-tibias connectés INSAIT JOY et suivi GPS Soccerbee pour les clubs, académies, écoles et fédérations africaines, installés par Afritech Sports, qui forme aussi votre staff."),
 "sw": ("Afritech Sports | Teknolojia ya Michezo",
        "Vilinda-muundi janja vya INSAIT JOY na ufuatiliaji wa GPS wa Soccerbee kwa klabu, akademia, shule na mashirikisho ya Afrika, vikisimikwa na Afritech Sports na wafanyakazi wakifunzwa."),
 "pt": ("Afritech Sports | Tecnologia Esportiva",
        "Caneleiras inteligentes INSAIT JOY e monitoramento GPS Soccerbee para clubes, academias, escolas e federações africanas, instalados pela Afritech Sports, que também treina sua equipe."),
 "hr": ("Afritech Sports | Sportska tehnologija",
        "INSAIT JOY pametni štitnici za potkoljenicu i Soccerbee GPS praćenje za klubove, akademije, škole i saveze, koje Afritech Sports postavlja i za koje obučava vaše stručno osoblje."),
},
"advisory/": {
 "en": ("Afritech Sports | Advisory Services",
        "Match analysis and MatchIQ, scouting dossiers, the CV Desk, sports legal guidance and training webinars and workshops from Afritech Sports, Nairobi."),
 "fr": ("Afritech Sports | Services de conseil",
        "Analyse de match et MatchIQ, dossiers de recrutement, le Bureau CV, conseil juridique sportif, webinaires et ateliers de formation par Afritech Sports, Nairobi."),
 "sw": ("Afritech Sports | Huduma za Ushauri",
        "Uchambuzi wa mechi na MatchIQ, ripoti za uskauti, Dawati la CV, ushauri wa kisheria wa michezo, pamoja na semina na warsha za mafunzo kutoka Afritech Sports, Nairobi."),
 "pt": ("Afritech Sports | Consultoria",
        "Análise de jogo e MatchIQ, dossiês de scouting, a Central de CV, orientação jurídica esportiva e webinars e workshops de formação da Afritech Sports, Nairóbi."),
 "hr": ("Afritech Sports | Savjetodavne usluge",
        "Analiza utakmica i MatchIQ, skautski dosjei, CV desk, pravni savjeti u sportu te edukacijski webinari i radionice tvrtke Afritech Sports iz Nairobija."),
},
"innovation/": {
 "en": ("Afritech Sports | Innovation",
        "From Footage to Analyst: an online video analysis course by Afritech Sports and FootLab, starting January 2027. Plus the Afritech Sports Tournament Desk for Africa at the FIFA U-17 World Cup 2026, our league desk for Croatia's 1. HNL Juniori, and the Deep Dive Into Soccer - Football - Futbol podcast."),
 "fr": ("Afritech Sports | Innovation",
        "From Footage to Analyst : une formation en ligne à l’analyse vidéo par Afritech Sports et FootLab, à partir de janvier 2027. Aussi : le Desk Tournoi Afritech Sports pour l’Afrique à la Coupe du monde U-17 de la FIFA 2026, notre desk de championnat pour la 1. HNL Juniori croate et le podcast Deep Dive Into Soccer - Football - Futbol."),
 "sw": ("Afritech Sports | Ubunifu",
        "From Footage to Analyst: kozi ya mtandaoni ya uchambuzi wa video ya Afritech Sports na FootLab, kuanzia Januari 2027. Pia Dawati la Mashindano la Afritech Sports kwa Afrika kwenye Kombe la Dunia la FIFA U-17 2026, dawati letu la ligi ya 1. HNL Juniori ya Croatia, na podikasti ya Deep Dive Into Soccer - Football - Futbol."),
 "pt": ("Afritech Sports | Inovação",
        "From Footage to Analyst: um curso online de análise de vídeo da Afritech Sports com a FootLab, a partir de janeiro de 2027. Também a Central do Torneio da Afritech Sports para a África na Copa do Mundo Sub-17 da FIFA 2026, nossa central da liga croata 1. HNL Juniori e o podcast Deep Dive Into Soccer - Football - Futbol."),
 "hr": ("Afritech Sports | Inovacije",
        "From Footage to Analyst: online tečaj video analize tvrtki Afritech Sports i FootLab, od siječnja 2027. Uz to Turnirski desk Afritech Sports za afričke reprezentacije na FIFA Svjetskom prvenstvu U-17 2026., naš ligaški desk za 1. HNL Juniori i podcast Deep Dive Into Soccer - Football - Futbol."),
},
"about/": {
 "en": ("About Afritech Sports | Football intelligence and sports technology from Nairobi",
        "Who we are: Afritech Sports Technology and Innovation Group, Nairobi. A sports lawyer, coaches, a financial advisor and a sports technology specialist building the evidence African football needs: match analysis, scouting dossiers, football CVs and player tracking."),
 "fr": ("À propos d’Afritech Sports | Intelligence football et technologie sportive depuis Nairobi",
        "Qui nous sommes : Afritech Sports Technology and Innovation Group, Nairobi. Un avocat du sport, des entraîneurs, un conseiller financier et un spécialiste des technologies sportives qui bâtissent les preuves dont le football africain a besoin : analyse de match, dossiers de recrutement, CV football et suivi des joueurs."),
 "sw": ("Kuhusu Afritech Sports | Ujasusi wa soka na teknolojia ya michezo kutoka Nairobi",
        "Sisi ni nani: Afritech Sports Technology and Innovation Group, Nairobi. Mwanasheria wa michezo, makocha, mshauri wa fedha na mtaalamu wa teknolojia ya michezo wanaojenga ushahidi ambao soka la Afrika linahitaji: uchambuzi wa mechi, ripoti za uskauti, CV za soka na ufuatiliaji wa wachezaji."),
 "pt": ("Sobre a Afritech Sports | Inteligência de futebol e tecnologia esportiva de Nairóbi",
        "Quem somos: Afritech Sports Technology and Innovation Group, Nairóbi. Um advogado esportivo, técnicos, um consultor financeiro e um especialista em tecnologia esportiva construindo as evidências de que o futebol africano precisa: análise de jogo, dossiês de scouting, currículos de futebol e monitoramento de jogadores."),
 "hr": ("O nama | Afritech Sports: nogometna analitika i sportska tehnologija iz Nairobija",
        "Tko smo: Afritech Sports Technology and Innovation Group, Nairobi. Sportski pravnik, treneri, financijski savjetnik i stručnjak za sportsku tehnologiju koji grade dokaze potrebne afričkom nogometu: analize utakmica, skautske dosjee, nogometne životopise i praćenje igrača."),
},
"news/": {
 "en": ("News | Afritech Sports",
        "Every Afritech Sports news item in one place: match reports and scores, podcast episodes and new work, in English, French, Kiswahili, Portuguese and Croatian."),
 "fr": ("Actualités | Afritech Sports",
        "Toutes les actualités d’Afritech Sports au même endroit : rapports de match et scores, épisodes du podcast et nouveaux travaux."),
 "sw": ("Habari | Afritech Sports",
        "Habari zote za Afritech Sports mahali pamoja: ripoti za mechi na matokeo, vipindi vya podikasti na kazi mpya."),
 "pt": ("Notícias | Afritech Sports",
        "Todas as notícias da Afritech Sports em um só lugar: relatórios de jogo e placares, episódios do podcast e novos trabalhos."),
 "hr": ("Novosti | Afritech Sports",
        "Sve novosti tvrtke Afritech Sports na jednom mjestu: izvještaji i rezultati utakmica, epizode podcasta i novi radovi."),
},
"course/": {
 "en": ("From Footage to Analyst: register for the online video analysis course | Afritech Sports",
        "Eight Monday evenings online with Afritech Sports and FootLab, from 11 January 2027. Film, tag and read a match, and turn it into a coaching report. Registration closes 4 January 2027."),
 "fr": ("De la vidéo à l’analyste : inscription à la formation en ligne d’analyse vidéo | Afritech Sports",
        "Huit lundis soir en ligne avec Afritech Sports et FootLab, à partir du 11 janvier 2027. Filmer, taguer et lire un match, puis en faire un rapport pour le staff. Inscriptions jusqu’au 4 janvier 2027."),
 "sw": ("Kutoka Video Hadi Mchambuzi: jisajili kwa kozi ya mtandaoni ya uchambuzi wa video | Afritech Sports",
        "Jioni nane za Jumatatu mtandaoni na Afritech Sports na FootLab, kuanzia 11 Januari 2027. Rekodi, weka alama na usome mechi, kisha uigeuze kuwa ripoti ya kocha. Usajili unafungwa 4 Januari 2027."),
 "pt": ("Do vídeo ao analista: inscrição no curso online de análise de vídeo | Afritech Sports",
        "Oito noites de segunda-feira online com a Afritech Sports e a FootLab, a partir de 11 de janeiro de 2027. Filme, marque e leia um jogo e transforme-o em relatório técnico. Inscrições até 4 de janeiro de 2027."),
 "hr": ("Od snimke do analitičara: prijava na online tečaj video analize nogometa | Afritech Sports",
        "Osam ponedjeljaka navečer online s Afritech Sportsom i FootLabom, od 11. siječnja 2027. Snimite, tagirajte i pročitajte utakmicu te je pretvorite u trenerski izvještaj. Prijave do 4. siječnja 2027."),
},
"course-payment/": {
 "en": ("Pay your course fee: From Footage to Analyst | Afritech Sports", "For registered learners: pay the first half or all of the From Footage to Analyst course fee."),
 "fr": ("Payer votre formation : From Footage to Analyst | Afritech Sports", "Pour les personnes inscrites : payez la première moitié ou la totalité de la formation From Footage to Analyst."),
 "sw": ("Lipa ada yako ya kozi: From Footage to Analyst | Afritech Sports", "Kwa waliojisajili: lipa nusu ya kwanza au ada yote ya kozi ya From Footage to Analyst."),
 "pt": ("Pague o seu curso: From Footage to Analyst | Afritech Sports", "Para quem já se inscreveu: pague a primeira metade ou o valor total do curso From Footage to Analyst."),
 "hr": ("Platite tečaj: From Footage to Analyst | Afritech Sports", "Za prijavljene polaznike: platite prvu polovicu ili cijeli tečaj From Footage to Analyst."),
},
"privacy/": {
 "en": ("Afritech Sports | Privacy", "How Afritech Sports handles visitor details."),
 "fr": ("Afritech Sports | Confidentialité", "Comment Afritech Sports traite les données des visiteurs."),
 "sw": ("Afritech Sports | Faragha", "Jinsi Afritech Sports inavyoshughulikia taarifa za wageni."),
 "pt": ("Afritech Sports | Privacidade", "Como a Afritech Sports trata os dados dos visitantes."),
 "hr": ("Afritech Sports | Privatnost", "Kako Afritech Sports postupa s podacima posjetitelja."),
},
}

E = lambda s: html.escape(s, quote=True)


def url(page, lang):
    return SITE + page + ("" if lang == "en" else lang + ".html")


def _alternates(page):
    return "".join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{url(page, l)}">' for l in LANGS) + \
        f'<link rel="alternate" hreflang="x-default" href="{url(page, "en")}">'


LINK = re.compile(r'(\shref=")([^"#?:]*)(#[^"]*)?"')


def _local_links(h, page, lang):
    """Point links to our own pages at the same language copy."""

    def fix(m):
        rel, hsh = m.group(2), m.group(3) or ""
        if rel.startswith(("http", "mailto", "tel", "data", "assets/", "../assets/")) or "." in rel.replace("../", "").replace("./", ""):
            return m.group(0)
        # resolve properly: start from the page's folder
        cur = [p for p in page.split("/") if p]
        for p in [p for p in rel.split("/") if p not in ("", ".")]:
            if p == "..":
                if cur: cur.pop()
            else:
                cur.append(p)
        tgt = "/".join(cur) + ("/" if cur else "")
        if tgt not in PAGES:
            return m.group(0)
        return f'{m.group(1)}{rel}{lang}.html{hsh}"'
    return LINK.sub(fix, h)


def _head(h, page, lang):
    t, d = META[page][lang]
    h = re.sub(r'<html lang="[^"]*"', f'<html lang="{HREFLANG[lang]}"', h, count=1)
    h = re.sub(r'<title>.*?</title>', f'<title>{E(t)}</title>', h, count=1, flags=re.S)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(d)}">', h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{E(t)}">', h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{E(d)}">', h, count=1)
    h = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url(page, lang)}"><meta property="og:locale" content="{OG_LOCALE[lang]}">', h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url(page, lang)}">', h, count=1)
    h = re.sub(r'(<link rel="alternate" hreflang="[^"]*" href="[^"]*">)+', _alternates(page), h, count=1)
    return h


SPAN_T = re.compile(r'<span class="t t-(\w+)" lang="\w+">')
H1 = re.compile(r'<h1([^>]*)>(.*?)</h1>', re.S)


def _only(inner, lang):
    """The heading's HTML with only one language's spans (t-xx spans are never nested inside each other)."""
    out, i = [], 0
    for m in SPAN_T.finditer(inner):
        if m.start() < i:
            continue
        out.append(inner[i:m.start()])
        depth, j = 1, m.end()
        while depth:
            a, b = inner.find('<span', j), inner.find('</span>', j)
            if a != -1 and a < b:
                depth, j = depth + 1, a + 5
            else:
                depth, j = depth - 1, b + 7
        if m.group(1) == lang:
            out.append(inner[m.start():j])
        i = j
    return ''.join(out) + inner[i:]


def _one_h1(h, lang):
    """Free website check, 17 Dec 2026: each language address carries its main heading in that language only,
    so search engines read one clear heading. The other languages sit in data-h1 and the page script swaps
    them in when a visitor changes language on the page."""
    m = H1.search(h)
    if not m or 'class="t t-' not in m.group(2):
        return h
    alts = {l: _only(m.group(2), l) for l in LANGS}
    tag = f'<h1{m.group(1)} data-h1="{E(json.dumps(alts, ensure_ascii=False))}">{alts[lang]}</h1>'
    return h[:m.start()] + tag + h[m.end():]


def apply_langs(out):
    for page in PAGES:
        p = os.path.join(out, page, "index.html")
        if not os.path.exists(p):
            continue
        h = open(p, encoding="utf-8").read()
        assert 'hreflang=' in h, page
        en = _one_h1(_head(h, page, "en"), "en").replace("<body ", f'<body data-page="{page}" ', 1)
        open(p, "w", encoding="utf-8").write(en)
        for lang in LANGS[1:]:
            v = _head(h, page, lang)
            v = v.replace('id="l-en" class="lr" checked', 'id="l-en" class="lr"', 1)
            v = v.replace(f'id="l-{lang}" class="lr"', f'id="l-{lang}" class="lr" checked', 1)
            v = v.replace("<body ", f'<body data-page="{page}" data-lang="{lang}" ', 1)
            v = _local_links(_one_h1(v, lang), page, lang)
            open(os.path.join(out, page, lang + ".html"), "w", encoding="utf-8").write(v)
    # sitemap: every language address, each listing its alternates
    xs = []
    for page in PAGES:
        if page in NOT_IN_SITEMAP or not os.path.exists(os.path.join(out, page, "index.html")):
            continue
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{HREFLANG[l]}" href="{url(page, l)}"/>' for l in LANGS) + \
            f'<xhtml:link rel="alternate" hreflang="x-default" href="{url(page, "en")}"/>'
        xs += [f"<url><loc>{url(page, l)}</loc>{alts}</url>" for l in LANGS]
    open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
        + "".join(xs) + "</urlset>\n")
