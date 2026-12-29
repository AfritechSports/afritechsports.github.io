# -*- coding: utf-8 -*-
"""/caf-womens-champions-league-final/: the 2026 CAF Women's Champions League final, read from the match video
(Andrew's yes, 29 Dec 2026). Two teams only: no player is named, numbered or measured. Every text carries all
five languages here; hr.py picks the Croatian up from HR. Pictures hold no words, so one set serves every language."""
from now import newest_first  # noqa: F401  (keeps this file importable from hr.py and build.py alike)

PATH = "caf-womens-champions-league-final/"
HR = {}


def T(en, fr, sw, pt, hr):
    HR[en] = hr
    return {"en": en, "fr": fr, "sw": sw, "pt": pt}


TITLE = "AS FAR 3-1 Mamelodi Sundowns: CAF Women's Champions League final analysis | Afritech Sports"
DESC = "Match analysis of the 2026 CAF Women's Champions League final: who reached the dangerous space first before the first two goals, and how AS FAR defended."
KICK = T("Match analysis · Women's football", "Analyse de match · Football féminin", "Uchambuzi wa mechi · Soka la wanawake", "Análise de jogo · Futebol feminino", "Analiza utakmice · Ženski nogomet")
H1 = T("The first two goals came from crowded space", "Les deux premiers buts sont venus d'espaces encombrés", "Mabao mawili ya kwanza yalitoka kwenye nafasi finyu", "Os dois primeiros gols saíram de espaços apertados", "Prva dva gola pala su iz gužve")
LEAD = T("CAF Women's Champions League final, 15 November 2026, Ismailia, Egypt: AS FAR 3-1 Mamelodi Sundowns. Just before each of the first two goals, the team about to score reached less of the dangerous space first than the team defending.",
         "Finale de la Ligue des champions féminine de la CAF, 15 novembre 2026, Ismaïlia, Égypte : AS FAR 3-1 Mamelodi Sundowns. Juste avant chacun des deux premiers buts, l'équipe qui allait marquer atteignait en premier moins d'espace dangereux que l'équipe qui défendait.",
         "Fainali ya Ligi ya Mabingwa ya Wanawake ya CAF, 15 Novemba 2026, Ismailia, Misri: AS FAR 3-1 Mamelodi Sundowns. Muda mfupi kabla ya kila moja ya mabao mawili ya kwanza, timu iliyokaribia kufunga ilifika kwanza kwenye sehemu ndogo ya nafasi hatari kuliko timu iliyokuwa ikilinda.",
         "Final da Liga dos Campeões Feminina da CAF, 15 de novembro de 2026, Ismaília, Egito: AS FAR 3-1 Mamelodi Sundowns. Pouco antes de cada um dos dois primeiros gols, o time que ia marcar chegava primeiro a uma parte menor do espaço perigoso do que o time que defendia.",
         "Finale CAF Lige prvakinja, 15. studenoga 2026., Ismailija, Egipat: AS FAR 3-1 Mamelodi Sundowns. Neposredno prije svakog od prva dva gola momčad koja će zabiti prva je stizala do manjeg dijela opasnog prostora nego momčad koja se branila.")
FAR, SUN = "AS FAR", "Mamelodi Sundowns"


def share(a, x, b, y, z):
    """One team's share, the other's, and the part too close to call."""
    return T(f"{a} reach about {x}% of the dangerous space first and {b} about {y}%. The other {z}% is too close to call.",
             f"{a} atteint en premier environ {x} % de l'espace dangereux et {b} environ {y} %. Les {z} % restants sont trop serrés pour trancher.",
             f"{a} wanafika kwanza kwenye takriban {x}% ya nafasi hatari na {b} takriban {y}%. {z}% iliyobaki ni ya kukaribiana mno kuamua.",
             f"{a} chega primeiro a cerca de {x}% do espaço perigoso e {b} a cerca de {y}%. Os outros {z}% estão equilibrados demais para definir.",
             f"{a} prvi stiže do oko {x} % opasnog prostora, a {b} do oko {y} %. Preostalih {z} % preblizu je za odluku.")


# heading, text, picture, height, team on the ball (blue), the other team (navy), ball drawn, kind
MAPS = [
 (T("AS FAR win the ball and shoot two seconds later", "L'AS FAR récupère le ballon et tire deux secondes plus tard", "AS FAR wanapokonya mpira na kupiga shuti sekunde mbili baadaye", "AS FAR recupera a bola e finaliza dois segundos depois", "AS FAR osvaja loptu i puca dvije sekunde poslije"),
  T("22:16 to 22:18 on the match clock, shown at half speed. The move ends in AS FAR's first goal.", "De 22:16 à 22:18 au chronomètre, à demi-vitesse. L'action se termine par le premier but de l'AS FAR.", "Kuanzia 22:16 hadi 22:18 kwenye saa ya mechi, kwa nusu ya kasi. Shambulizi linaishia kwa bao la kwanza la AS FAR.", "De 22:16 a 22:18 no relógio do jogo, em meia velocidade. A jogada termina no primeiro gol do AS FAR.", "Od 22:16 do 22:18 na satu utakmice, u pola brzine. Akcija završava prvim golom AS FAR-a."),
  "video", FAR, SUN, False, "space"),
 (T("22:17: one second before AS FAR score", "22:17 : une seconde avant le but de l'AS FAR", "22:17: sekunde moja kabla ya AS FAR kufunga", "22:17: um segundo antes do gol do AS FAR", "22:17: sekundu prije gola AS FAR-a"), share(SUN, 63, FAR, 14, 23), "2217", FAR, SUN, False, "space"),
 (T("24:28: two seconds before Mamelodi Sundowns equalise", "24:28 : deux secondes avant l'égalisation de Mamelodi Sundowns", "24:28: sekunde mbili kabla ya Mamelodi Sundowns kusawazisha", "24:28: dois segundos antes do empate do Mamelodi Sundowns", "24:28: dvije sekunde prije izjednačenja Mamelodi Sundownsa"), share(FAR, 36, SUN, 20, 44), "2428", SUN, FAR, False, "space"),
 (T("3:09: an early Mamelodi Sundowns attack", "3:09 : une attaque de Mamelodi Sundowns en début de match", "3:09: shambulizi la mapema la Mamelodi Sundowns", "3:09: um ataque do Mamelodi Sundowns no início", "3:09: rani napad Mamelodi Sundownsa"), share(FAR, 34, SUN, 23, 43), "0309", SUN, FAR, True, "space"),
 (T("45+1:18: Mamelodi Sundowns attack before half-time", "45+1:18 : Mamelodi Sundowns attaque avant la pause", "45+1:18: Mamelodi Sundowns wanashambulia kabla ya mapumziko", "45+1:18: Mamelodi Sundowns ataca antes do intervalo", "45+1:18: Mamelodi Sundowns napada prije poluvremena"), share(FAR, 60, SUN, 19, 21), "4518", SUN, FAR, True, "space"),
 (T("11:39: AS FAR defend in a block about 27 m deep and 42 m wide", "11:39 : l'AS FAR défend dans un bloc d'environ 27 m de profondeur et 42 m de largeur", "11:39: AS FAR wanalinda wakiwa kwenye umbo la takriban mita 27 kwa urefu na mita 42 kwa upana", "11:39: AS FAR defende em um bloco de cerca de 27 m de profundidade e 42 m de largura", "11:39: AS FAR se brani u bloku dubokom oko 27 m i širokom oko 42 m"),
  T("The outline joins the outermost outfield players of each team, so a goalkeeper stands outside it.", "Le contour relie les joueuses de champ les plus éloignées de chaque équipe ; une gardienne se trouve donc à l'extérieur.", "Mstari unaunganisha wachezaji wa nje kabisa wa kila timu, bila makipa, hivyo kipa yuko nje ya mstari.", "O contorno une as jogadoras de linha mais afastadas de cada time, por isso uma goleira fica fora dele.", "Obris spaja krajnje igračice u polju svake momčadi, pa je vratarka izvan njega."),
  "shape", SUN, FAR, True, "shape"),
]


def _team(name, en, fr, sw, pt, hr):
    return {n: T(en.format(n), fr.format(n), sw.format(n), pt.format(n), hr.format(n)) for n in name}


DOT = _team((FAR, SUN), "{}, attacking to the right", "{}, attaque vers la droite", "{}, wanashambulia kuelekea kulia", "{}, ataca para a direita", "{}, napada udesno")
FIRST = _team((FAR, SUN), "{} first", "{} en premier", "{} kwanza", "{} primeiro", "{} prvi")
CLOSE = T("Too close to call", "Trop serré", "Karibu sawa", "Equilibrado", "Preblizu za odluku")
BALL = T("The ball", "Le ballon", "Mpira", "A bola", "Lopta")
HOW_H = T("How to read the maps", "Comment lire les cartes", "Jinsi ya kusoma ramani", "Como ler os mapas", "Kako čitati karte")
HOW = T("Each dot is a player and each spot is coloured by the team that gets there first. In the percentages, spots nearer goal count for more. Only the area around the players in view is judged, and running speed is not counted. All figures are estimated from video and describe the two teams as a whole.",
        "Chaque point est une joueuse et chaque zone prend la couleur de l'équipe qui y arrive en premier. Dans les pourcentages, les zones proches du but comptent davantage. Seule la zone autour des joueuses visibles est évaluée et la vitesse de course n'est pas prise en compte. Tous les chiffres sont estimés à partir de la vidéo et décrivent les deux équipes dans leur ensemble.",
        "Kila nukta ni mchezaji na kila sehemu ina rangi ya timu inayofika kwanza. Kwenye asilimia, sehemu zilizo karibu na goli zina uzito zaidi. Ni eneo linalozunguka wachezaji wanaoonekana pekee linalopimwa, na kasi ya kukimbia haihesabiwi. Takwimu zote ni makadirio kutoka kwenye video na zinaeleza timu mbili kwa ujumla.",
        "Cada ponto é uma jogadora e cada área tem a cor do time que chega primeiro. Nas porcentagens, as áreas mais próximas do gol pesam mais. Só a área em torno das jogadoras visíveis é avaliada, e a velocidade de corrida não é considerada. Todos os números são estimados a partir do vídeo e descrevem os dois times como um todo.",
        "Svaka je točka igračica, a svako mjesto ima boju momčadi koja prva stiže do njega. U postocima više vrijede mjesta bliže golu. Procjenjuje se samo prostor oko vidljivih igračica, a brzina trčanja nije uračunata. Sve su brojke procijenjene iz videa i opisuju dvije momčadi u cjelini.")
ASK_H = T("Try this with your own team", "À essayer avec votre équipe", "Jaribu hili na timu yako", "Experimente com o seu time", "Isprobajte sa svojom momčadi")
ASK = T("In your next match, count how often your team wins the ball near the opponent's box and shoots within two seconds.", "Lors de votre prochain match, comptez combien de fois votre équipe récupère le ballon près de la surface adverse et tire dans les deux secondes.", "Kwenye mechi yenu ijayo, hesabu ni mara ngapi timu yako inapokonya mpira karibu na boksi la wapinzani na kupiga shuti ndani ya sekunde mbili.", "No próximo jogo, conte quantas vezes o seu time recupera a bola perto da área adversária e finaliza em até dois segundos.", "Na sljedećoj utakmici izbrojite koliko puta vaša momčad osvoji loptu blizu protivničkog kaznenog prostora i puca u roku od dvije sekunde.")
SRC = T("Match video: CAF TV. Danger model: Pappalardo et al. (2019), open match events from 1,941 men's matches, not checked on women's football, CC BY 4.0, changed by Afritech Sports.",
        "Vidéo du match : CAF TV. Modèle de danger : Pappalardo et al. (2019), données ouvertes de 1 941 matchs masculins, non vérifié sur le football féminin, CC BY 4.0, modifié par Afritech Sports.",
        "Video ya mechi: CAF TV. Modeli ya hatari: Pappalardo et al. (2019), data huria ya mechi 1,941 za wanaume, haijathibitishwa kwa soka la wanawake, CC BY 4.0, imebadilishwa na Afritech Sports.",
        "Vídeo do jogo: CAF TV. Modelo de perigo: Pappalardo et al. (2019), dados abertos de 1.941 jogos masculinos, não verificado no futebol feminino, CC BY 4.0, modificado pela Afritech Sports.",
        "Video utakmice: CAF TV. Model opasnosti: Pappalardo et al. (2019), otvoreni podaci s 1941 muške utakmice, nije provjeren na ženskom nogometu, CC BY 4.0, izmijenio Afritech Sports.")
TOPIC = T("Match analysis for my team", "Analyse de match pour mon équipe", "Uchambuzi wa mechi kwa timu yangu", "Análise de jogo para o meu time", "Analiza utakmice za moju momčad")
BACK = T("← All news", "← Toutes les actualités", "← Habari zote", "← Todas as notícias", "← Sve novosti")

NEWS_ITEM = {"date": "2026-12-29", "pillar": "advisory", "href": PATH,
 "h": T("CAF Women's Champions League final: how AS FAR's first goal was made", "Finale de la Ligue des champions féminine de la CAF : comment est né le premier but de l'AS FAR", "Fainali ya Ligi ya Mabingwa ya Wanawake ya CAF: jinsi bao la kwanza la AS FAR lilivyopatikana", "Final da Liga dos Campeões Feminina da CAF: como nasceu o primeiro gol do AS FAR", "Finale CAF Lige prvakinja: kako je nastao prvi gol AS FAR-a"),
 "p": T("AS FAR won the ball and shot two seconds later. Our new match page maps that move, Mamelodi Sundowns' equaliser and four more team pictures from the 3-1 final in Ismailia.",
        "L'AS FAR a récupéré le ballon et tiré deux secondes plus tard. Notre nouvelle page de match cartographie cette action, l'égalisation de Mamelodi Sundowns et d'autres moments de la finale (3-1) à Ismaïlia.",
        "AS FAR walipokonya mpira na kupiga shuti sekunde mbili baadaye. Ukurasa wetu mpya wa mechi unaonyesha shambulizi hilo, bao la kusawazisha la Mamelodi Sundowns na matukio mengine ya fainali hiyo ya 3-1 mjini Ismailia.",
        "O AS FAR recuperou a bola e finalizou dois segundos depois. Nossa nova página de jogo mapeia essa jogada, o empate do Mamelodi Sundowns e outros momentos da final de 3-1 em Ismaília.",
        "AS FAR je osvojio loptu i pucao dvije sekunde poslije. Naša nova stranica utakmice prikazuje tu akciju, izjednačenje Mamelodi Sundownsa i druge trenutke finala (3-1) u Ismailiji.")}
NEWS_ITEM["p"]["en"] = NEWS_ITEM["p"]["en"].replace("four more team pictures from", "other moments from")
HR[NEWS_ITEM["p"]["en"]] = "AS FAR je osvojio loptu i pucao dvije sekunde poslije. Naša nova stranica utakmice prikazuje tu akciju, izjednačenje Mamelodi Sundownsa i druge trenutke finala (3-1) u Ismailiji."

# what a search engine and a shared link show, per language
META = {"en": (TITLE, DESC),
 "fr": ("AS FAR 3-1 Mamelodi Sundowns : analyse de la finale de la Ligue des champions féminine de la CAF | Afritech Sports", "Analyse de la finale 2026 : qui atteignait l'espace dangereux en premier avant les deux premiers buts, et comment l'AS FAR a défendu."),
 "sw": ("AS FAR 3-1 Mamelodi Sundowns: uchambuzi wa fainali ya Ligi ya Mabingwa ya Wanawake ya CAF | Afritech Sports", "Uchambuzi wa fainali ya 2026: nani alifika kwanza kwenye nafasi hatari kabla ya mabao mawili ya kwanza, na jinsi AS FAR walivyolinda."),
 "pt": ("AS FAR 3-1 Mamelodi Sundowns: análise da final da Liga dos Campeões Feminina da CAF | Afritech Sports", "Análise da final de 2026: quem chegava primeiro ao espaço perigoso antes dos dois primeiros gols e como o AS FAR defendeu."),
 "hr": ("AS FAR 3-1 Mamelodi Sundowns: analiza finala CAF Lige prvakinja | Afritech Sports", "Analiza finala 2026.: tko je prvi stizao do opasnog prostora prije prva dva gola i kako se AS FAR branio.")}

CSS = """<style>.mp{display:grid;gap:clamp(18px,3vw,28px);margin:clamp(18px,3vw,32px) 0}.mp figure{margin:0;background:#E4EAF3;border-radius:16px;overflow:hidden;display:flex;flex-direction:column}
.mp img,.mp video{display:block;width:100%;height:auto;background:#E3E9F3}.mp figcaption{padding:18px;color:#041448}.mp h2{font-size:clamp(21px,2.3vw,26px);line-height:1.2;margin:0 0 8px;max-width:none;text-transform:none}.mp p{margin:0 0 14px;font-size:17px;line-height:1.6}
.mp ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px 18px;font-size:16px;line-height:1.4}.mp li{display:flex;gap:8px;align-items:center;margin:0}.mp i{flex:none;width:16px;height:16px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 1px #8A96B5}
.mp i.s{border-radius:3px;border:0}.mp i.b{background:#fff;border-color:#E11D2A;box-shadow:none}@media (min-width:900px){.mp{grid-template-columns:1fr 1fr}}.mpx h2{margin-top:28px}.mpx .src{text-transform:none!important;letter-spacing:0!important;font-weight:500!important;font-size:14px!important;line-height:1.5}</style>"""
