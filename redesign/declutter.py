# v7 declutter (4 Dec 2026, gate 7D): every pillar page reads in six blocks.
#   1 hero · 2 what we do (one line each, open for detail) · 3 proof · 4 four steps · 5 "Who are you?" · 6 one "Talk to us"
# Nothing is deleted. Longer sections fold inside the service they belong to; news, scores and podcast episodes live on /news/.
# Runs after build_home.relocate() (apply.py). Works on the built pages in out/.
import os, re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from htmlblocks import elem_end, children, inner, label
R = pathlib.Path(os.environ.get("SITE_OUT", str(pathlib.Path(__file__).resolve().parent.parent / "out")))
L = ['en', 'fr', 'sw', 'pt']
def t(*a, tag='span'):
    return ''.join(f'<{tag} class="t t-{k}" lang="{k}">{v}</{tag}>' for k, v in zip(L, a))

def blocks(s):
    """Map of every block in <main>: id (or a running anon-N) -> html, in page order."""
    a = s.index('<main'); a2 = s.index('>', a) + 1; b = elem_end(s, a) - len('</main>')
    out, n = {}, 0
    def take(x, y):
        nonlocal n
        h = s[x:y]
        lab = label(h)
        if lab.startswith(('div.wrap', 'div[data-moved')):
            p, q = inner(s, x)
            for u, v in children(s, p, q):
                take(u, v)
            return
        m = re.match(r'<[a-z0-9]+[^>]*\bid="([^"]+)"', h)
        if m:
            key = m.group(1)
        elif 'data-news=' in h[:80]:
            key = 'news'
        elif lab.startswith(('section.hero', 'section.h-hero')):
            key = 'hero'
        else:
            n += 1; key = f'anon{n}'
        out[key] = h
    for x, y in children(s, a2, b):
        take(x, y)
    return out, (a2, b)

def section(cls, sid, kick, h2, lead, body):
    k = f'<p class="kick">{t(*kick)}</p>' if kick else ''
    p = f'<p class="b7-lead">{t(*lead)}</p>' if lead else ''
    return f'<section class="b7 {cls}" id="{sid}"><div class="b7-in"><div class="b7-head">{k}<h2>{t(*h2)}</h2>{p}</div>{body}</div></section>'

def acc(rows):
    """rows: (anchor, title4, line4, html, open?)"""
    out = ''
    for n, (aid, title, line, html, op) in enumerate(rows, 1):
        out += (f'<details class="acc7" id="{aid}"{" open" if op else ""}><summary><span class="acc7-n">0{n}</span>'
                f'<span class="acc7-t"><b>{t(*title)}</b><small>{t(*line)}</small></span><i aria-hidden="true"></i></summary>'
                f'<div class="acc7-body">{html}</div></details>')
    return f'<div class="acc7s">{out}</div>'

def more(title, html, mid=''):
    i = f' id="{mid}"' if mid else ''
    return f'<details class="more7"{i}><summary>{t(*title)}<i aria-hidden="true"></i></summary><div class="more7-body">{html}</div></details>'

STEPS_H = ('How we work with you', 'Comment nous travaillons avec vous', 'Jinsi tunavyofanya kazi nawe', 'Como trabalhamos com você')
WHAT_H = ('What we do', 'Ce que nous faisons', 'Tunachofanya', 'O que fazemos')
WHAT_P = ('One line each. Open any service for the detail, the examples and how to start.',
          'Une ligne par service. Ouvrez-en un pour le détail, les exemples et comment commencer.',
          'Mstari mmoja kwa kila huduma. Fungua yoyote upate maelezo, mifano na jinsi ya kuanza.',
          'Uma linha por serviço. Abra qualquer um para ver os detalhes, os exemplos e como começar.')
PROOF_K = ('Proof', 'Preuves', 'Ushahidi', 'Provas')
MORE_WORK = ('More of our work', 'Plus de nos travaux', 'Kazi zetu zaidi', 'Mais do nosso trabalho')
WHO_H = ('Who are you?', 'Qui êtes-vous ?', 'Wewe ni nani?', 'Quem é você?')
WHO_P = ('Pick yours. The right person replies on WhatsApp.', 'Choisissez. La bonne personne vous répond sur WhatsApp.',
         'Chagua wako. Mtu sahihi atakujibu WhatsApp.', 'Escolha o seu. A pessoa certa responde no WhatsApp.')

def who_block():
    home = (R / 'index.html').read_text(encoding='utf-8')
    i = home.index('<section class="sx" id="who">')
    w = home[i:elem_end(home, i)]
    btns = re.findall(r'<div class="au rv"><h3>(.*?)</h3>.*?(<button type="button" class="btn go1 sm" data-pick="[^"]*">)', w, re.S)
    row = ''.join(f'{b.replace("btn go1 sm", "who7-b")}{h}<span class="ar" aria-hidden="true">→</span></button>' for h, b in btns)
    return section('who7', 'who', None, WHO_H, WHO_P, f'<div class="who7-row">{row}</div>')

def rebuild(rel, build):
    p = R / rel
    s = p.read_text(encoding='utf-8')
    if 'data-v7' in s:
        return
    B, (a, b) = blocks(s)
    used = set()
    def g(k):
        used.add(k)
        return B.get(k, '')
    body = build(g, B)
    left = [k for k in B if k not in used and k not in ('news',)]
    if left:  # nothing may be lost: anything not placed folds in at the end, and the build says so
        print('  declutter: unplaced on', rel, left)
        body = body.replace('<!--rest-->', more(('More', 'Plus', 'Zaidi', 'Mais'), ''.join(B[k] for k in left)))
    body = body.replace('<!--rest-->', '')
    s = s[:a] + body + s[b:]
    s = s.replace('<main>', '<main data-v7>', 1)
    p.write_text(s, encoding='utf-8')
    print('  declutter ->', rel)

def strip_steps(B):
    """the technology page builds its own 'How we work with you' as h2 + .steps"""
    return ''

def tech(g, B):
    h2 = next((k for k in B if k.startswith('anon') and B[k].startswith('<h2')), None)
    steps = next((k for k in B if k.startswith('anon') and 'class="steps"' in B[k][:40]), None)
    spacer = [k for k in B if k.startswith('anon') and B[k].startswith('<div style="height')]
    for k in spacer: g(k)
    stepsec = f'<section class="b7 steps7" id="process"><div class="b7-in">{g(h2) if h2 else ""}{g(steps) if steps else ""}</div></section>'
    what = section('what7', 'what', None, WHAT_H, None, g('insait-joy') + g('soccerbee') +
                   more(('See all the kit: photos and what each piece does', 'Voir tout le matériel : photos et rôle de chaque élément', 'Tazama vifaa vyote: picha na kazi ya kila kimoja', 'Veja todo o equipamento: fotos e a função de cada peça'), g('kit')))
    pilot = TECH_PILOT
    proof = section('proof7', 'proof', PROOF_K, ('Working on real players', 'Sur de vrais joueurs', 'Inafanya kazi kwa wachezaji halisi', 'Funcionando com jogadores reais'), None, pilot)
    return g('hero') + '<div class="wrap wrap7">' + what + proof + stepsec + WHO + '<!--rest-->' + g('contact') + g('anon_back' if 'anon_back' in B else '') + back(g, B) + '</div>'

def back(g, B):
    k = next((k for k in B if k.startswith('anon') and B[k].startswith('<a class="back"')), None)
    return g(k) if k else ''

ADV_ROWS = [
 ('svc-analysis', ('Match analysis and MatchIQ', 'Analyse de match et MatchIQ', 'Uchambuzi wa mechi na MatchIQ', 'Análise de jogo e MatchIQ'),
  ('Your match read by analysts, with clips and numbers you can open on a phone.', 'Votre match lu par des analystes, avec clips et chiffres à ouvrir sur téléphone.', 'Mechi yako inasomwa na wachambuzi, kwa klipu na takwimu unazofungua kwenye simu.', 'Seu jogo lido por analistas, com clipes e números para abrir no celular.'),
  ['analytics', 'matchiq', 'video-analysis', 'method']),
 ('svc-scouting', ('Scouting dossiers', 'Dossiers de recrutement', 'Ripoti za uskauti', 'Dossiês de scouting'),
  ('One player checked eleven ways before you sign or sell.', 'Un joueur vérifié de onze façons avant de signer ou de vendre.', 'Mchezaji mmoja anakaguliwa kwa njia kumi na moja kabla ya kumsajili au kumuuza.', 'Um jogador verificado de onze formas antes de contratar ou vender.'),
  ['scouting']),
 ('svc-cv', ('Football CVs', 'CV football', 'CV za soka', 'Currículos de futebol'),
  ('CVs for players, coaches, scouts and analysts, in four languages.', 'Des CV pour joueurs, entraîneurs, recruteurs et analystes, en quatre langues.', 'CV kwa wachezaji, makocha, maskauti na wachambuzi, kwa lugha nne.', 'Currículos para jogadores, técnicos, olheiros e analistas, em quatro idiomas.'),
  ['cv']),
 ('svc-legal', ('Contracts, registration and transfers', 'Contrats, enregistrement et transferts', 'Mikataba, usajili na uhamisho', 'Contratos, registro e transferências'),
  ('Paperwork that protects the club that raised the player, training rewards included.', 'Des documents qui protègent le club formateur, indemnités de formation comprises.', 'Nyaraka zinazolinda klabu iliyomkuza mchezaji, pamoja na fidia ya mafunzo.', 'Documentação que protege o clube formador, incluindo as compensações de formação.'),
  ['legal', 'reality']),
 ('svc-education', ('Workshops and webinars', 'Ateliers et webinaires', 'Warsha na semina za mtandaoni', 'Workshops e webinars'),
  ('Learn to read footage and data yourself, with our analysts.', 'Apprenez à lire la vidéo et les données vous-même, avec nos analystes.', 'Jifunze kusoma video na data mwenyewe, pamoja na wachambuzi wetu.', 'Aprenda a ler vídeo e dados por conta própria, com nossos analistas.'),
  ['education']),
 ('svc-all', ('Every service side by side, and where to start', 'Tous les services côte à côte, et par où commencer', 'Huduma zote pamoja, na mahali pa kuanzia', 'Todos os serviços lado a lado, e por onde começar'),
  ('The full list in one view, with a first step for each.', 'La liste complète en un coup d’œil, avec une première étape pour chacun.', 'Orodha kamili kwa mtazamo mmoja, na hatua ya kwanza kwa kila huduma.', 'A lista completa de uma vez, com um primeiro passo para cada um.'),
  ['services', 'first-move']),
]
# Latest films (Andrew, 23 Dec 2026: "the new videos have to go up"): first thing in Proof, newest first.
CVB = 'https://afritech-advisory.github.io/afritech-sports-cv-desk/mohammed-bajaber/'
CVJ = 'https://afritech-advisory.github.io/afritech-sports-cv-desk/juma-abushiri/'
FILMS = [
 ('2026-12-30', '../assets/media/as-far-sundowns-film-en.mp4', 'as-far-sundowns-film.webp', 'Afritech Sports coaching film: AS FAR 3, Mamelodi Sundowns 1, CAF Women’s Champions League final',
  ('Coaching film · 6:07', 'Film de coaching · 6:07', 'Filamu ya ukocha · 6:07', 'Filme de treino · 6:07'),
  ('AS FAR 3-1 Mamelodi Sundowns: three goals, one habit', 'AS FAR 3-1 Mamelodi Sundowns : trois buts, une habitude', 'AS FAR 3-1 Mamelodi Sundowns: mabao matatu, tabia moja', 'AS FAR 3-1 Mamelodi Sundowns: três gols, um hábito'),
  ('CAF Women’s Champions League final, 15 November 2026. Every AS FAR goal began with Sundowns losing the ball. See all four goals, what went wrong and a drill to fix it.', 'Finale de la Ligue des champions féminine de la CAF, 15 novembre 2026. Chaque but de l’AS FAR a commencé par une perte de balle de Sundowns. Voyez les quatre buts, ce qui a péché et un exercice pour le corriger.', 'Fainali ya Ligi ya Mabingwa ya CAF ya Wanawake, 15 Novemba 2026. Kila bao la AS FAR lilianza kwa Sundowns kupoteza mpira. Tazama mabao yote manne, kilichokosewa na zoezi la kukirekebisha.', 'Final da Liga dos Campeões Feminina da CAF, 15 de novembro de 2026. Todos os gols do AS FAR começaram com uma perda de bola do Sundowns. Veja os quatro gols, o que deu errado e um exercício para corrigir.'),
  ('Footage: CAF TV broadcast, used for match analysis. Times and distances are our estimates from the video.', 'Images : diffusion CAF TV, utilisées pour l’analyse du match. Les temps et les distances sont nos estimations d’après la vidéo.', 'Video: matangazo ya CAF TV, yametumika kwa uchambuzi wa mechi. Muda na umbali ni makadirio yetu kutoka kwenye video.', 'Imagens: transmissão da CAF TV, usadas para análise da partida. Os tempos e as distâncias são estimativas nossas a partir do vídeo.'),
  None),
 ('2026-12-26', CVJ + 'film-en.mp4', 'juma-abushiri-film.webp', 'Afritech Sports scouting film: Juma Issa Abushiri, Young Africans and Tanzania under-20',
  ('Scouting film · 1:29', 'Film de recrutement · 1:29', 'Filamu ya uskauti · 1:29', 'Filme de scouting · 1:29'),
  ('Our September report named him: Juma Issa Abushiri', 'Notre rapport de septembre l’avait cité : Juma Issa Abushiri', 'Ripoti yetu ya Septemba ilimtaja: Juma Issa Abushiri', 'Nosso relatório de setembro citou o nome dele: Juma Issa Abushiri'),
  ('Six goals and two assists in 89 seconds. Every goal carries its match, date and minute on screen.', 'Six buts et deux passes décisives en 89 secondes. Chaque but est accompagné du match, de la date et de la minute à l’écran.', 'Mabao sita na pasi mbili za mabao kwa sekunde 89. Kila bao linaonyesha mechi, tarehe na dakika kwenye skrini.', 'Seis gols e duas assistências em 89 segundos. Cada gol traz o jogo, a data e o minuto na tela.'),
  ('Footage: Azam TV, FUFA Media and CAF TV broadcasts, used for match analysis.', 'Images : diffusions Azam TV, FUFA Media et CAF TV, utilisées pour l’analyse des matchs.', 'Video: matangazo ya Azam TV, FUFA Media na CAF TV, yametumika kwa uchambuzi wa mechi.', 'Imagens: transmissões da Azam TV, da FUFA Media e da CAF TV, usadas para análise dos jogos.'),
  (CVJ, ('Open his full profile', 'Ouvrir son profil complet', 'Fungua wasifu wake kamili', 'Abrir o perfil completo'))),
 ('2026-12-25', '../assets/media/decoy-run-film-en.mp4', 'decoy-run-film.webp', 'Afritech Sports analysis film: what a decoy run is worth, shown with pitch control',
  ('Analysis film · 1:47', 'Film d’analyse · 1:47', 'Filamu ya uchambuzi · 1:47', 'Filme de análise · 1:47'),
  ('Pitch control: what is a decoy run worth?', 'Pitch control : que vaut un appel qui attire un défenseur ?', 'Pitch control: mbio za kumvuta beki zina thamani gani?', 'Pitch control: quanto vale uma corrida que arrasta o marcador?'),
  ('Pitch control shows which team would win the ball anywhere on the pitch. We used it to credit the runner who never gets the pass, tested on 33 runs in Australia and one in Nairobi.', 'Le pitch control montre quelle équipe gagnerait le ballon à chaque endroit du terrain. Nous l’utilisons pour créditer le joueur qui ne reçoit jamais la passe, avec un test sur 33 courses en Australie et une à Nairobi.', 'Pitch control inaonyesha timu ambayo ingeupata mpira popote uwanjani. Tuliitumia kumpa sifa mkimbiaji asiyepata pasi, tukaijaribu kwa mbio 33 nchini Australia na moja jijini Nairobi.', 'O pitch control mostra qual equipe ficaria com a bola em cada ponto do campo. Nós o usamos para dar crédito a quem corre e não recebe o passe, com um teste em 33 corridas na Austrália e uma em Nairóbi.'),
  ('Footage: CAF host broadcast of Kenya v South Africa. Tracking data: SkillCorner Open Data. Distances are estimated from film.', 'Images : diffusion officielle CAF de Kenya - Afrique du Sud. Données de tracking : SkillCorner Open Data. Les distances sont estimées d’après la vidéo.', 'Video: matangazo rasmi ya CAF ya Kenya dhidi ya Afrika Kusini. Data ya ufuatiliaji: SkillCorner Open Data. Umbali umekadiriwa kutoka kwenye video.', 'Imagens: transmissão oficial da CAF de Quênia x África do Sul. Dados de rastreamento: SkillCorner Open Data. As distâncias são estimadas a partir do vídeo.'),
  ('https://afritech-advisory.github.io/afritech-matchiq/matches/2026-11-17-kenya-south-africa-afcon-q/', ('Open the Kenya v South Africa report', 'Ouvrir le rapport Kenya - Afrique du Sud', 'Fungua ripoti ya Kenya dhidi ya Afrika Kusini', 'Abrir o relatório de Quênia x África do Sul'))),
 ('2026-12-23', '../assets/media/kenya-senegal-women-film-en.mp4', 'kenya-senegal-women-film.webp', 'Afritech Sports coaching film: Kenya 0, Senegal 1, Women’s Africa Cup of Nations',
  ('Coaching film · 3:29', 'Film de coaching · 3:29', 'Filamu ya ukocha · 3:29', 'Filme de treino · 3:29'),
  ('Kenya 0-1 Senegal: 22 shots, no goals', 'Kenya 0-1 Sénégal : 22 tirs, aucun but', 'Kenya 0-1 Senegal: mashuti 22, hakuna bao', 'Quênia 0-1 Senegal: 22 finalizações, nenhum gol'),
  ('Women’s Africa Cup of Nations, 30 July 2026. Why Senegal scored, why Kenya didn’t, and two fixes a coach can train this week.', 'Coupe d’Afrique des nations féminine, 30 juillet 2026. Pourquoi le Sénégal a marqué, pourquoi le Kenya n’a pas marqué, et deux corrections à travailler cette semaine.', 'Kombe la Mataifa ya Afrika kwa Wanawake, 30 Julai 2026. Kwa nini Senegal ilifunga, kwa nini Kenya haikufunga, na marekebisho mawili kocha anayoweza kufundisha wiki hii.', 'Copa Africana de Nações Feminina, 30 de julho de 2026. Por que o Senegal marcou, por que o Quênia não marcou e duas correções para treinar nesta semana.'),
  ('Footage: beIN SPORTS and CAF TV broadcasts, used for match analysis.', 'Images : diffusions beIN SPORTS et CAF TV, utilisées pour l’analyse du match.', 'Video: matangazo ya beIN SPORTS na CAF TV, yametumika kwa uchambuzi wa mechi.', 'Imagens: transmissões da beIN SPORTS e da CAF TV, usadas para análise da partida.'), None),
 ('2026-12-23', CVB + 'film-en.mp4', 'mohammed-bajaber-film.webp', 'Afritech Sports scouting film: Mohammed Bajaber, Nairobi United and Kenya',
  ('Scouting film · 2:47', 'Film de recrutement · 2:47', 'Filamu ya uskauti · 2:47', 'Filme de scouting · 2:47'),
  ('Mohammed Bajaber: what he sees before he plays', 'Mohammed Bajaber : ce qu’il voit avant de jouer', 'Mohammed Bajaber: anachoona kabla ya kucheza', 'Mohammed Bajaber: o que ele vê antes de jogar'),
  ('Four goals he scored or made, with his looks and choices drawn on the match video. The film every player we scout now gets.', 'Quatre buts marqués ou offerts, avec ses regards et ses choix dessinés sur la vidéo des matchs. Le film que reçoit désormais chaque joueur que nous suivons.', 'Mabao manne aliyofunga au kutengeneza, huku macho na maamuzi yake yakichorwa kwenye video ya mechi. Filamu ambayo kila mchezaji tunayemskauti sasa anapata.', 'Quatro gols que ele marcou ou criou, com os olhares e as escolhas dele desenhados no vídeo dos jogos. O filme que todo jogador que avaliamos agora recebe.'),
  ('Footage: Azam TV and beIN SPORTS broadcasts, used for match analysis.', 'Images : diffusions Azam TV et beIN SPORTS, utilisées pour l’analyse des matchs.', 'Video: matangazo ya Azam TV na beIN SPORTS, yametumika kwa uchambuzi wa mechi.', 'Imagens: transmissões da Azam TV e da beIN SPORTS, usadas para análise dos jogos.'),
  (CVB, ('Open his full profile', 'Ouvrir son profil complet', 'Fungua wasifu wake kamili', 'Abrir o perfil completo'))),
 ('2026-12-23', '../assets/media/kenya-south-africa-film-en.mp4', 'kenya-south-africa-film.webp', 'Afritech Sports coaching film: Kenya 1, South Africa 2',
  ('Coaching film · 4:06', 'Film de coaching · 4:06', 'Filamu ya ukocha · 4:06', 'Filme de treino · 4:06'),
  ('Kenya 1-2 South Africa: all three goals', 'Kenya 1-2 Afrique du Sud : les trois buts', 'Kenya 1-2 Afrika Kusini: mabao yote matatu', 'Quênia 1-2 África do Sul: os três gols'),
  ('AFCON 2027 qualifier, 17 November 2026. How a Kenya attack became a South Africa goal, and three questions to ask your own team.', 'Éliminatoires de la CAN 2027, 17 novembre 2026. Comment une attaque du Kenya est devenue un but sud-africain, et trois questions à poser à votre équipe.', 'Mechi ya kufuzu AFCON 2027, 17 Novemba 2026. Jinsi shambulizi la Kenya lilivyogeuka bao la Afrika Kusini, na maswali matatu ya kuuliza timu yako.', 'Eliminatórias da Copa Africana 2027, 17 de novembro de 2026. Como um ataque do Quênia virou gol da África do Sul, e três perguntas para fazer ao seu time.'),
  ('Footage: beIN SPORTS broadcast, used for match analysis.', 'Images : diffusion beIN SPORTS, utilisées pour l’analyse du match.', 'Video: matangazo ya beIN SPORTS, yametumika kwa uchambuzi wa mechi.', 'Imagens: transmissão da beIN SPORTS, usadas para análise da partida.'), None),
]
TALL = {'decoy-run-film.webp'}  # portrait films: shown whole inside the 16:9 card, never cropped
FILMS_H = ('Watch our latest films', 'Regardez nos derniers films', 'Tazama filamu zetu mpya', 'Assista aos nossos filmes mais recentes')
FILMS_P = ('Real match video, the same moves rebuilt in 3D, and what to do about it on the training pitch. Narrated in English.', 'La vraie vidéo du match, les mêmes actions reconstituées en 3D, et ce qu’il faut en faire à l’entraînement. Commentaire en anglais.', 'Video halisi ya mechi, matukio yale yale yaliyojengwa upya kwa 3D, na la kufanya mazoezini. Maelezo ni kwa Kiingereza.', 'Vídeo real do jogo, os mesmos lances reconstruídos em 3D e o que fazer com isso no treino. Narração em inglês.')
def films():
    out = ''
    for day, src, poster, alt, tag, h, p, cred, link in sorted(FILMS, key=lambda f: f[0], reverse=True):
        go = f'<p class="fm-go"><a href="{link[0]}" target="_blank" rel="noopener">{t(*link[1])} →</a></p>' if link else ''
        out += (f'<article class="fm{' fm-tall' if poster in TALL else ''}" data-date="{day}"><video controls playsinline preload="none" poster="../assets/media/{poster}" aria-label="{alt}"><source src="{src}" type="video/mp4"></video>'
                f'<div class="fm-b"><p class="fm-t">{t(*tag)}</p><h3>{t(*h)}</h3><p>{t(*p)}</p>{go}<p class="src">{t(*cred)}</p></div></article>')
    return f'<div class="films" id="films"><h3 class="films-h">{t(*FILMS_H)}</h3><p class="b7-lead">{t(*FILMS_P)}</p><div class="fms" data-dated="films">{out}</div></div>'

def adv(g, B):
    rows = [(aid, ti, li, ''.join(g(k) for k in keys), False) for aid, ti, li, keys in ADV_ROWS]
    what = section('what7', 'what', None, WHAT_H, WHAT_P, acc(rows))
    anon = [k for k in B if k.startswith('anon') and B[k].startswith('<section')]
    proof = section('proof7', 'proof', PROOF_K, ('Work you can open today', 'Du travail à ouvrir dès aujourd’hui', 'Kazi unayoweza kufungua leo', 'Trabalho para abrir hoje'), None,
                    films() + strip_head(g('published')) + (g('pitch3d') if 'pitch3d' in B else '') + more(MORE_WORK, (g('u19') if 'u19' in B else '') + g('final') + ''.join(g(k) for k in anon) + g('work')))
    steps = g('process')
    hero = g('hero').replace('<div class="acts">', '<p class="hero-films"><a href="#films">' + t('Watch our latest films ↓', 'Voir nos derniers films ↓', 'Tazama filamu zetu mpya ↓', 'Ver nossos filmes mais recentes ↓') + '</a></p><div class="acts">', 1)
    assert 'hero-films' in hero
    return hero + '<div class="wrap wrap7">' + what + proof + steps + WHO + '<!--rest-->' + g('contact') + back(g, B) + '</div>'

def strip_head(sec):
    """drop a section's own big heading block when the six-block heading already says it"""
    i = sec.find('<div class="shead">')
    return sec if i < 0 else sec[:i] + sec[elem_end(sec, i):]

INN_ROWS = [
 ('svc-course', ('From Footage to Analyst course', 'Formation De la vidéo à l’analyste', 'Kozi ya Kutoka Video Hadi Mchambuzi', 'Curso Do vídeo ao analista'),
  ('Eight weeks online with FootLab: film a match, tag it and turn it into a coaching report.', 'Huit semaines en ligne avec FootLab : filmer un match, le taguer et en faire un rapport pour le staff.', 'Wiki nane mtandaoni pamoja na FootLab: rekodi mechi, iwekee alama na uigeuze kuwa ripoti ya kocha.', 'Oito semanas online com a FootLab: filmar um jogo, marcar os lances e transformar tudo em relatório para o treinador.'),
  ['course'], True),
 ('svc-desk', ('Tournament desks', 'Desks de tournoi', 'Madawati ya mashindano', 'Centrais de torneio'),
  ('Results, goal clips, match reports and scout cards for a whole competition, in four languages.', 'Résultats, buts en vidéo, comptes rendus et fiches de recrutement pour toute une compétition, en quatre langues.', 'Matokeo, klipu za mabao, ripoti za mechi na kadi za wachezaji kwa mashindano yote, kwa lugha nne.', 'Resultados, gols em vídeo, relatórios e fichas de scouting para uma competição inteira, em quatro idiomas.'),
  ['desk', 'juniori', 'app', 'nations'], True),
 ('svc-podcast', ('Deep Dive Into Soccer podcast', 'Podcast Deep Dive Into Soccer', 'Podikasti ya Deep Dive Into Soccer', 'Podcast Deep Dive Into Soccer'),
  ('African football taken apart, a separate episode in each of four languages.', 'Le football africain décortiqué, un épisode distinct dans chacune des quatre langues.', 'Soka la Afrika likichambuliwa, kipindi tofauti kwa kila lugha kati ya nne.', 'O futebol africano destrinchado, um episódio próprio em cada um dos quatro idiomas.'),
  ['podcast', 'listen'], False),
]
EPS_LINK = ('Every episode, newest first, is on our News page →', 'Tous les épisodes, du plus récent au plus ancien, sont sur notre page Actualités →', 'Vipindi vyote, vipya kwanza, viko kwenye ukurasa wetu wa Habari →', 'Todos os episódios, do mais recente ao mais antigo, estão na nossa página de Notícias →')
def inn(g, B):
    pod = B.get('podcast', '')
    if '<h4 class="eph">' in pod:
        i = pod.index('<h4 class="eph">'); j = pod.index('</ol>', i) + 5
        B['podcast'] = pod[:i] + f'<p class="eps7"><a href="../news/#podcast-episodes">{t(*EPS_LINK)}</a></p>' + pod[j:]
    rows = [(aid, ti, li, ''.join(g(k) for k in keys), op) for aid, ti, li, keys, op in INN_ROWS]
    what = section('what7', 'what', None, WHAT_H, WHAT_P, acc(rows))
    proof = section('proof7', 'proof', PROOF_K, ('Evidence you can see', 'Des preuves visibles', 'Ushahidi unaouona', 'Evidências que você vê'), None, strip_head(g('evidence')))
    return g('hero') + '<div class="wrap wrap7">' + what + proof + ADV_STEPS + WHO + '<!--rest-->' + g('contact') + back(g, B) + '</div>'

def run():
    global WHO, TECH_PILOT, ADV_STEPS
    WHO = who_block()
    adv_s = (R / 'advisory/index.html').read_text(encoding='utf-8')
    B, _ = blocks(adv_s)
    TECH_PILOT = B.get('pilot', '')
    ADV_STEPS = B.get('process', '')
    # the pilot moves to Sports Technology (it is GPS vests on players); remove it from Advisory first
    if TECH_PILOT:
        adv_s = adv_s.replace(TECH_PILOT, '', 1)
        (R / 'advisory/index.html').write_text(adv_s, encoding='utf-8')
    rebuild('technology/index.html', tech)
    rebuild('advisory/index.html', adv)
    rebuild('innovation/index.html', inn)

if __name__ == '__main__':
    run()
