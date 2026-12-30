# Builds index.html (home v2). Keeps the existing header, nav, picker and scripts from the current page.
import re, pathlib, html as H
import os
R = pathlib.Path(os.environ.get("SITE_OUT", str(pathlib.Path(__file__).resolve().parent.parent)))
src = (R / 'index.html').read_text(encoding='utf-8')
L = ['en', 'fr', 'sw', 'pt']
import sys
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent))
from now import COURSE_UNTIL, LIVE_DESK_UNTIL, GONE, is_on, nairobi_today, newest_first, pinned_first, until_attr
from content import COURSE as _C, CREG as _R

def t(en, fr, sw, pt, tag='span'):
    out = ''
    for k, v in zip(L, (en, fr, sw, pt)):
        out += f'<{tag} class="t t-{k}" lang="{k}">{v}</{tag}>'
    return out

def tp(*a): return t(*a, tag='p')

import json
topic = lambda *a: H.escape(json.dumps(dict(zip(L, a)), ensure_ascii=False), quote=True)

def ctl(line, btn, pick='', topic_json='', href=None, ghost=False):
    cls = 'btn ghost' if ghost else 'btn go1'
    if href:
        ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
        b = f'<a class="{cls}" href="{href}"{ext}>{t(*btn)} <span class="ar" aria-hidden="true">→</span></a>'
    else:
        tp_ = f" data-topic='{topic_json}'" if topic_json else ''
        b = f'<button type="button" class="{cls}" data-pick="{pick}"{tp_}>{t(*btn)} <span class="ar" aria-hidden="true">→</span></button>'
    return f'<div class="cta-line">{tp(*line)}{b}</div>'


head = src[:src.index('<header class="top')]
header = src[src.index('<header class="top'):src.index('<main>')]
tail = src[src.index('<div class="modal" id="picker"'):]
foot = re.search(r'<footer class="foot">.*?</footer>', src, re.S).group(0)

DESK = 'https://afritech-advisory.github.io/Afritech-Advisory-afritech-tournament-desk/'
MIQ_URL = 'https://afritech-advisory.github.io/afritech-matchiq/matches/2026-11-07-japan-nigeria-u17w-final/'
MIQ = 'https://afritech-advisory.github.io/afritech-matchiq/matches/2026-11-07-japan-nigeria-u17w-final/'
CVD = 'https://afritech-advisory.github.io/afritech-sports-cv-desk/'

# live pill in header
live = f'<a class="live" href="{DESK}qatar-u17-2026/" target="_blank" rel="noopener"><i></i>' + t('Live: U-17 Tournament Desk', 'En direct : Desk U-17', 'Moja kwa moja: Dawati la U-17', 'Ao vivo: Central Sub-17') + '</a>'
if 'class="live"' not in header:
    header = header.replace('<div class="langs"', live + '<div class="langs"', 1)

arrow = '<span class="ar" aria-hidden="true">→</span>'
SND = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9v6h4l5 4V5L7 9H3zm13.5 3a4.5 4.5 0 0 0-2.5-4v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z"/></svg>' + t('Tap for sound', 'Activer le son', 'Gusa kupata sauti', 'Toque para ouvir')
PROJ = [
 dict(k='desk', href=DESK + 'qatar-u17-2026/', d='assets/work/desk-desktop.webp', m='assets/work/desk-phone.webp',
      lab=('Live desk','Desk en direct','Dawati hewani','Central ao vivo'),
      h=('Tournament Desk · Qatar 2026','Desk Tournoi · Qatar 2026','Dawati la Mashindano · Qatar 2026','Central do Torneio · Catar 2026'),
      p=('Africa’s ten nations at the U-17 World Cup, match by match, players scored.','Les dix nations africaines à la Coupe du monde U-17, match par match, joueurs notés.','Mataifa kumi ya Afrika Kombe la Dunia U-17, mechi kwa mechi, wachezaji wakipewa alama.','As dez seleções africanas na Copa Sub-17, jogo a jogo, jogadores avaliados.')),
 dict(k='miq', href=MIQ_URL, d='assets/work/miq-desktop.webp', m='assets/work/miq-phone.webp',
      lab=('Match report','Rapport de match','Ripoti ya mechi','Relatório de partida'),
      h=('MatchIQ · U-17 World Cup final','MatchIQ · finale Coupe du monde U-17','MatchIQ · fainali Kombe la Dunia U-17','MatchIQ · final da Copa Sub-17'),
      p=('Nigeria 2–1 Japan, read goal by goal: radars, phase reads and five dated next steps.','Nigeria 2–1 Japon, but par but : radars, lectures de phases et cinq étapes datées.','Nigeria 2–1 Japan, bao kwa bao: rada, uchambuzi wa awamu na hatua tano zenye tarehe.','Nigéria 2–1 Japão, gol a gol: radares, leitura das fases e cinco passos com data.')),
 dict(k='analysis', href='#video-analysis', d='assets/work/analysis-desktop.webp', m='assets/work/analysis-phone.webp',
      lab=('Video analysis','Analyse vidéo','Uchambuzi wa video','Análise de vídeo'),
      h=('Kenya 1–2 South Africa','Kenya 1–2 Afrique du Sud','Kenya 1–2 Afrika Kusini','Quênia 1–2 África do Sul'),
      p=('Post-match coaching review with tactical reconstruction and xT.','Revue d’après-match avec reconstruction tactique et xT.','Mapitio ya kocha baada ya mechi, na uundaji upya wa mbinu na xT.','Revisão pós-jogo com reconstrução tática e xT.')),
 dict(k='dossier', href='https://afritech-advisory.github.io/afritech-sports-cv-desk/scouts/alen-suljic/#verified', d='assets/work/dossier-desktop.webp', m='assets/work/dossier-phone.webp',
      lab=('Scouting dossier','Dossier de recrutement','Ripoti ya uskauti','Dossiê de scouting'),
      h=('Scouting dossiers','Dossiers de recrutement','Ripoti za uskauti','Dossiês de scouting'),
      p=('One player, eleven checks, one clear verdict a club or agent can act on.','Un joueur, onze vérifications, un avis clair pour agir.','Mchezaji mmoja, ukaguzi kumi na moja, uamuzi mmoja wa wazi.','Um jogador, onze verificações, uma recomendação clara.')),

 dict(k='cv', href=CVD, d='assets/work/cv-desktop.webp', m='assets/work/scout-phone.webp',
      lab=('CV Desk','Bureau CV','Dawati la CV','Central de CV'),
      h=('Football CVs','CV football','CV za soka','Currículos de futebol'),
      p=('Players, coaches, scouts and analysts, built to our standard so clubs can find them.','Joueurs, entraîneurs, recruteurs et analystes, à notre standard pour être trouvés.','Wachezaji, makocha, maskauti na wachambuzi, kwa kiwango chetu ili klabu ziwapate.','Jogadores, treinadores, olheiros e analistas, no nosso padrão para serem encontrados.')),
 dict(k='insait', href='technology/', d='assets/work/insait-desktop.webp', m='assets/work/insait-phone.webp',
      lab=('Sports technology','Technologie sportive','Teknolojia ya michezo','Tecnologia esportiva'),
      h=('INSAIT JOY smart shin guards','Protège-tibias connectés INSAIT JOY','Vilinda-muundi janja vya INSAIT JOY','Caneleiras inteligentes INSAIT JOY'),
      p=('Every run, touch and kick, on the coach’s phone after the session.','Chaque course, touche et frappe, sur le téléphone du coach après la séance.','Kila mbio, mguso na teke, kwenye simu ya kocha baada ya mazoezi.','Cada corrida, toque e chute, no celular do treinador após o treino.')),
 dict(k='soccerbee', href='technology/#soccerbee', d='assets/work/soccerbee-desktop.webp', m='assets/work/soccerbee-phone.webp',
      lab=('Sports technology','Technologie sportive','Teknolojia ya michezo','Tecnologia esportiva'),
      h=('Soccerbee GPS tracking','Suivi GPS Soccerbee','Ufuatiliaji wa GPS wa Soccerbee','Monitoramento GPS Soccerbee'),
      p=('Top speed and high-speed running, benchmarked against players of the same age.','Vitesse max et course à haute intensité, comparées aux joueurs du même âge.','Kasi ya juu na mbio za kasi, zikilinganishwa na wachezaji wa umri sawa.','Velocidade máxima e corrida intensa, comparadas com jogadores da mesma idade.')),
]

pitch_svg = """<div class="fx" aria-hidden="true"><svg viewBox="0 0 1200 700" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="gp" x1="0" x2="1"><stop offset="0" stop-color="#7DB8F2" stop-opacity="0"/><stop offset=".6" stop-color="#7DB8F2"/><stop offset="1" stop-color="#E6F0FA"/></linearGradient><linearGradient id="go" x1="0" x2="1"><stop offset="0" stop-color="#006CD2"/><stop offset=".5" stop-color="#7DB8F2"/><stop offset="1" stop-color="#006CD2" stop-opacity=".2"/></linearGradient></defs>
<g class="pitchlines"><rect x="40" y="40" width="1120" height="620"/><path d="M600 40V660"/><circle cx="600" cy="350" r="92"/><rect x="40" y="200" width="150" height="300"/><rect x="1010" y="200" width="150" height="300"/></g>
<g class="orb"><ellipse cx="880" cy="350" rx="330" ry="120" fill="none" stroke="url(#go)" stroke-width="10" opacity=".55" transform="rotate(-24 880 350)"/></g>
<g class="orb b"><ellipse cx="880" cy="350" rx="300" ry="300" fill="none" stroke="#7DB8F2" stroke-width="1.5" stroke-dasharray="4 14" opacity=".45"/></g>
<path class="trace" d="M0 560H180L230 510H420L470 460H560"/><path class="pulse" d="M0 560H180L230 510H420L470 460H560"/>
<path class="trace" d="M0 150H120L170 200H330L380 150H520"/><path class="pulse p2" d="M0 150H120L170 200H330L380 150H520"/>
<path class="trace" d="M1200 620H1040L990 570H860L820 610H700"/><path class="pulse p3" d="M1200 620H1040L990 570H860L820 610H700"/>
<path class="trace" d="M1200 90H1080L1030 140H930L890 100H780"/><path class="pulse p4" d="M1200 90H1080L1030 140H930L890 100H780"/>
<circle class="node" cx="560" cy="460" r="4"/><circle class="node" cx="520" cy="150" r="4"/><circle class="node" cx="700" cy="610" r="4"/><circle class="node" cx="780" cy="100" r="4"/>
<g>""" + ''.join(f'<rect class="bit" x="{980+i*23%140}" y="{230+i*37%150}" width="{4+i%3*2}" height="{4+i%3*2}" style="animation-delay:-{i*0.55:.2f}s"/>' for i in range(14)) + """</g></svg></div>"""

hero = f'''<section class="h-hero">{pitch_svg}<div class="h-in"><div>
<p class="eyebrow">{t('Football scouting, match analysis and player data · Africa', 'Recrutement, analyse de match et données joueurs · Afrique', 'Uskauti wa soka, uchambuzi wa mechi na data za wachezaji · Afrika', 'Scouting, análise de partidas e dados de jogadores · África')}</p>
<h1>{t('<span class="ln"><span>Find the talent,</span></span><span class="ln"><span>read the game</span></span><span class="ln"><span>&amp; run the tech</span></span><span class="ln tail"><span><i class="it">with real</i> <mark>evidence.</mark></span></span>',
'<span class="ln"><span>Trouver le talent,</span></span><span class="ln"><span>lire le jeu</span></span><span class="ln"><span>&amp; faire tourner la tech</span></span><span class="ln tail"><span><i class="it">avec de vraies</i> <mark>preuves.</mark></span></span>',
'<span class="ln"><span>Pata vipaji,</span></span><span class="ln"><span>soma mchezo</span></span><span class="ln"><span>na endesha teknolojia</span></span><span class="ln tail"><span><i class="it">kwa</i> <mark>ushahidi.</mark></span></span>',
'<span class="ln"><span>Encontre o talento,</span></span><span class="ln"><span>leia o jogo</span></span><span class="ln"><span>e faça a tecnologia rodar</span></span><span class="ln tail"><span><i class="it">com</i> <mark>evidências.</mark></span></span>')}</h1>
<p class="sub">{t('You play the game.<br>We bring the evidence.', 'Vous jouez.<br>Nous apportons les preuves.', 'Ninyi mnacheza.<br>Sisi tunaleta ushahidi.', 'Vocês jogam.<br>Nós trazemos as evidências.')}</p>
{'<div class="lead">' + tp('Match reports, scouting dossiers, football CVs and player tracking for clubs, academies, agents and federations across Africa. Built in Nairobi, made to open on any phone, even with no signal.', 'Rapports de match, dossiers de recrutement, CV football et suivi des joueurs pour les clubs, académies, agents et fédérations d’Afrique. Conçus à Nairobi, lisibles sur n’importe quel téléphone, même sans réseau.', 'Ripoti za mechi, ripoti za uskauti, CV za soka na ufuatiliaji wa wachezaji kwa klabu, akademia, mawakala na mashirikisho kote Afrika. Zimetengenezwa Nairobi, zinafunguka kwenye simu yoyote, hata bila mtandao.', 'Relatórios de partida, dossiês de scouting, currículos de futebol e monitoramento de jogadores para clubes, academias, agentes e federações da África. Feitos em Nairóbi, abrem em qualquer celular, mesmo sem sinal.') + '</div>'}
<div class="hcta"><button type="button" class="btn go1 big" data-pick="club">{t('Let’s talk about your club', 'Parlons de votre club', 'Tuzungumze kuhusu klabu yako', 'Vamos falar do seu clube')} {arrow}</button>
<a class="ulink" href="#work">{t('See the work', 'Voir le travail', 'Ona kazi yetu', 'Veja o trabalho')}</a>
<a class="slink" href="#first-move">{t('Or start with a free match read', 'Ou commencez par une analyse gratuite', 'Au anza na uchambuzi wa mechi bure', 'Ou comece com uma análise grátis')} ›</a></div>
<div class="h-meta"><span>{t('<b>EN · FR · SW · PT</b> four languages', '<b>EN · FR · SW · PT</b> quatre langues', '<b>EN · FR · SW · PT</b> lugha nne', '<b>EN · FR · SW · PT</b> quatro idiomas')}</span><span>{t('<b>Works offline</b> on any phone', '<b>Hors ligne</b> sur tout téléphone', '<b>Bila mtandao</b> kwenye simu yoyote', '<b>Funciona offline</b> em qualquer celular')}</span></div>
</div>
{f'''<div class="show" data-show>{"".join(f'<span hidden></span>' for _ in [])}
<div class="dev"><div class="mon"><div class="mon-scr">{''.join(f'<img class="sl{" on" if n==0 else ""}" {"src" if n==0 else "data-src"}="{x["d"]}" alt="" width="1400" height="875">' for n,x in enumerate(PROJ))}</div><i class="mon-stand"></i></div>
<div class="ph"><div class="ph-scr">{''.join(f'<img class="sl{" on" if n==0 else ""}" {"src" if n==0 else "data-src"}="{x["m"]}" alt="" width="560" height="1212">' for n,x in enumerate(PROJ))}</div></div></div>
<div class="show-meta">{''.join(f'<a class="smeta{" on" if n==0 else ""}" href="{x["href"]}"{" target=_blank rel=noopener" if x["href"].startswith("http") else ""}><span class="lbl"><i></i>{t(*x["lab"])} · 0{n+1}/0{len(PROJ)}</span><b>{t(*x["h"])}</b>{t(*x["p"])}</a>' for n,x in enumerate(PROJ))}</div>
<div class="show-ctl"><button type="button" class="pp" data-show-pp aria-label="Pause the showcase"><svg viewBox="0 0 14 14"><rect x="2" y="1" width="3.5" height="12"/><rect x="8.5" y="1" width="3.5" height="12"/></svg></button><div class="dots">{''.join(f'<button type="button" aria-label="Project {n+1}"{" class=on" if n==0 else ""}></button>' for n in range(len(PROJ)))}</div></div>
</div>'''}
</div></section>'''

tick_items = [('Match analysis','Analyse de match','Uchambuzi wa mechi','Análise de partidas'),('Scouting dossiers','Dossiers de recrutement','Ripoti za uskauti','Dossiês de scouting'),('Football CVs','CV football','CV za soka','Currículos de futebol'),('INSAIT JOY','INSAIT JOY','INSAIT JOY','INSAIT JOY'),('Soccerbee GPS','Soccerbee GPS','Soccerbee GPS','Soccerbee GPS'),('Contracts & transfers','Contrats & transferts','Mikataba na uhamisho','Contratos e transferências'),('Workshops','Ateliers','Warsha','Workshops'),('Tournament Desk','Desk Tournoi','Dawati la Mashindano','Central do Torneio')]
BALL = '<svg class="ball" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10.5"/><path d="M12 7.2l3.6 2.6-1.4 4.2H9.8L8.4 9.8z"/><path d="M12 1.5v5.7M15.6 9.8l5.2-1.6M14.2 14l3.2 4.6M9.8 14l-3.2 4.6M8.4 9.8L3.2 8.2"/></svg>'
tk = ''.join(f'<span class="{"o" if n%2 else ""}">' + t(*i) + '</span>' + BALL for n,i in enumerate(tick_items))
tk2 = ''.join(f'<span class="{"" if n%2 else "o"}">' + t(*i) + '</span>' + BALL for n,i in enumerate(reversed(tick_items)))
ticker = f'<div class="ticks" aria-hidden="true"><div class="tick t1"><div class="tick-in">{tk}{tk}</div></div><div class="tick t2"><div class="tick-in rev">{tk2}{tk2}</div></div></div>'

reality = f'''<section class="sx dark" id="reality"><div class="in"><div class="reality">
<div><p class="kick">{t('The reality', 'La réalité', 'Ukweli', 'A realidade')}</p>
<h2>{t('Africa develops the talent. <em>Evidence</em> decides who gets paid.', 'L’Afrique forme les talents. Les <em>preuves</em> décident qui est payé.', 'Afrika inakuza vipaji. <em>Ushahidi</em> unaamua nani analipwa.', 'A África forma o talento. As <em>evidências</em> decidem quem recebe.')}</h2>
{tp('When a player you developed moves abroad, FIFA pays your club training rewards, but only if you can prove it. No records, no money.', 'Quand un joueur que vous avez formé part à l’étranger, la FIFA verse des indemnités de formation, à condition de le prouver. Pas de dossier, pas d’argent.', 'Mchezaji uliyemkuza anapohamia nje, FIFA inailipa klabu yako fidia ya mafunzo, lakini tu ukithibitisha. Hakuna kumbukumbu, hakuna pesa.', 'Quando um jogador que você formou vai para o exterior, a FIFA paga compensações de formação, mas só se você provar. Sem registros, sem dinheiro.')}
<p class="src">{t('Source: FIFA Clearing House media release, July 2026', 'Source : communiqué FIFA Clearing House, juillet 2026', 'Chanzo: taarifa ya FIFA Clearing House, Julai 2026', 'Fonte: comunicado da FIFA Clearing House, julho de 2026')}</p></div>
<div><div class="big">$1<small>BN</small></div>
{tp('in training rewards generated through FIFA’s Clearing House since November 2022, with USD 639 million already paid to clubs that could prove their part.', 'd’indemnités de formation générées par la Clearing House de la FIFA depuis novembre 2022, dont 639 millions USD déjà versés aux clubs qui ont pu prouver leur rôle.', 'za fidia ya mafunzo zimezalishwa kupitia Clearing House ya FIFA tangu Novemba 2022, na dola milioni 639 tayari zimelipwa kwa klabu zilizothibitisha mchango wao.', 'em compensações de formação geradas pela Clearing House da FIFA desde novembro de 2022, com USD 639 milhões já pagos aos clubes que provaram sua parte.')}
<div class="sline"><div><b>639M</b>{t('USD paid out so far', 'USD déjà versés', 'USD zimelipwa hadi sasa', 'USD já pagos')}</div><div><b>12–23</b>{t('the ages a club is paid for', 'les âges pour lesquels un club est payé', 'umri ambao klabu inalipwa', 'as idades pelas quais o clube recebe')}</div></div></div>
</div>
{ctl(('Is your club owed money for a player it developed?', 'Votre club a-t-il droit à de l’argent pour un joueur formé chez lui ?', 'Je, klabu yako inadai pesa kwa mchezaji iliyemkuza?', 'Seu clube tem dinheiro a receber por um jogador que formou?'), ('Check your training rewards', 'Vérifiez vos indemnités', 'Kagua fidia yako ya mafunzo', 'Verifique suas compensações'), 'club', topic('Training rewards check','Vérification des indemnités de formation','Ukaguzi wa fidia ya mafunzo','Verificação de compensações de formação'))}
</div></section>'''

nums = f'''<section class="sx"><div class="in">
<p class="kick">{t('The scoreboard', 'Le tableau d’affichage', 'Ubao wa matokeo', 'O placar')}</p>
<div class="nums rv">
<div class="num"><b data-count="120">120</b><span>{t('countries where our podcast is heard', 'pays où notre podcast est écouté', 'nchi ambako podikasti yetu inasikilizwa', 'países onde nosso podcast é ouvido')}</span></div>
<div class="num"><b><span data-count="5">5</span>K<small>+</small></b><span>{t('streams and downloads, March 2026', 'écoutes et téléchargements, mars 2026', 'usikilizaji na upakuaji, Machi 2026', 'reproduções e downloads, março de 2026')}</span></div>
<div class="num"><b data-count="10">10</b><span>{t('African nations followed at the U-17 World Cup', 'nations africaines suivies à la Coupe du monde U-17', 'mataifa ya Afrika tunayofuatilia Kombe la Dunia U-17', 'seleções africanas acompanhadas na Copa Sub-17')}</span></div>
<div class="num"><b data-count="4">4</b><span>{t('languages on every page and every form', 'langues sur chaque page et chaque formulaire', 'lugha kwenye kila ukurasa na kila fomu', 'idiomas em cada página e cada formulário')}</span></div>
<div class="num"><b data-count="3">3</b><span>{t('live desks you can open today', 'desks en ligne à ouvrir aujourd’hui', 'madawati yaliyo hewani unayoweza kufungua leo', 'centrais no ar para abrir hoje')}</span></div>
</div>
<div class="partners rv"><span>{t('Working with', 'Avec', 'Tunafanya kazi na', 'Trabalhando com')}</span><strong>FootLab</strong><strong>INSAIT JOY</strong><strong>Soccerbee</strong></div>
</div></section>'''

news = re.search(r'<section data-news="home" hidden>.*?</section>', src, re.S).group(0)
news = f'<div class="wrap" style="padding-bottom:0">{news}</div>'

def wk(cls, href, frame, label, live_, h, p):
    ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
    return f'<a class="wk rv {cls}" href="{href}"{ext}><div class="frame {frame[0]}"><span class="lbl{"" if live_ else " s"}"><i></i>{label}</span>{frame[1]}</div><h3>{h}{arrow}</h3><p>{p}</p></a>'

def mini(v, poster, alt):
    return f'<div class="mini"><div class="screen"><video data-src="{v}" poster="{poster}" muted loop playsinline preload="none" aria-label="{alt}"></video></div></div>'

LIVE = t('Live', 'En ligne', 'Hewani', 'No ar')
FLIP_BUL = {
 'miq': [('Goals and key moments, clip by clip','Buts et moments clés, séquence par séquence','Mabao na matukio muhimu, kipande kwa kipande','Gols e lances-chave, clipe a clipe'),('Player radars for both squads','Radars des joueuses des deux effectifs','Rada za wachezaji wa vikosi vyote','Radares das jogadoras dos dois elencos'),('Opens on any phone, offline','S’ouvre sur tout téléphone, hors ligne','Inafunguka kwenye simu yoyote, bila mtandao','Abre em qualquer celular, offline')],
 'dossier': [('Ratings, strengths, video evidence','Notes, points forts, preuves vidéo','Alama, uwezo, ushahidi wa video','Avaliações, pontos fortes, vídeo'),('Compared with players in the same position','Comparé aux joueurs du même poste','Ikilinganishwa na wa nafasi hiyo','Comparado com a mesma posição'),('Eleven checks before any verdict','Onze vérifications avant tout avis','Ukaguzi 11 kabla ya uamuzi','Onze verificações antes do veredito')],
 'desk': [('Africa’s ten nations, match by match','Les dix nations africaines, match après match','Mataifa kumi ya Afrika, mechi kwa mechi','As dez seleções africanas, jogo a jogo'),('Players to watch, scored the same way','Joueurs à suivre, notés de la même façon','Wachezaji wa kufuatilia, kwa alama sawa','Jogadores a acompanhar, avaliados igual'),('Commission one for your competition','Commandez-en un pour votre compétition','Agiza moja kwa mashindano yako','Encomende uma para sua competição')],
 'cv': [('A short form on your phone','Un court formulaire sur téléphone','Fomu fupi kwenye simu','Um formulário curto no celular'),('Reviewed before anything is shared','Relu avant tout partage','Inapitiwa kabla ya kushirikishwa','Revisado antes de compartilhar'),('Four languages, four desks','Quatre langues, quatre desks','Lugha nne, madawati manne','Quatro idiomas, quatro centrais')],
 'insait': [('Sensor in each shin guard','Un capteur dans chaque protège-tibia','Kihisi ndani ya kila kilinda-muundi','Sensor em cada caneleira'),('Distance, sprints, kicks, foot use','Distance, sprints, frappes, pied utilisé','Umbali, mbio, mateke, mguu unaotumika','Distância, sprints, chutes, pé usado'),('Set up at your ground, staff trained','Installé chez vous, staff formé','Tunasimika uwanjani, tunafunza wafanyakazi','Instalado no seu campo, equipe treinada')],
 'soccerbee': [('GPS pod in a light vest','Boîtier GPS dans un gilet léger','Kifaa cha GPS ndani ya fulana nyepesi','Sensor GPS em colete leve'),('Benchmarked against peers','Comparé aux pairs','Ikilinganishwa na wenzao','Comparado com os pares'),('Built for youth and academy squads','Conçu pour les jeunes et les académies','Kwa vikosi vya vijana na akademia','Feito para base e academias')]}
FLIP_CTA = {'miq':(('Get your match read','Faites lire votre match','Chambuliwa mechi yako','Analise sua partida'),'club'),'dossier':(('Ask about a player','Demander pour un joueur','Uliza kuhusu mchezaji','Pergunte sobre um jogador'),'agent'),'desk':(('Commission a desk','Commander un desk','Agiza dawati','Encomende uma central'),'federation'),'cv':(('Start your CV','Commencer votre CV','Anza CV yako','Comece seu currículo'),'player'),'insait':(('Get a kit quote','Demander un devis','Pata bei ya vifaa','Peça um orçamento'),'club'),'soccerbee':(('Get a kit quote','Demander un devis','Pata bei ya vifaa','Peça um orçamento'),'club')}
def flip(n, x):
    ext = ' target="_blank" rel="noopener"' if x['href'].startswith('http') else ''
    bl = ''.join('<li>' + t(*b) + '</li>' for b in FLIP_BUL[x['k']])
    c = FLIP_CTA[x['k']]
    return f'''<div class="fc rv" tabindex="0"><div class="fc-in"><div class="fc-f"><div class="fc-img"><img src="{x['d']}" alt="" loading="lazy" width="1400" height="875"><div class="fc-ph"><img src="{x['m']}" alt="" loading="lazy" width="560" height="1212"></div></div><div class="fc-cap"><span class="lbl"><i></i>{t(*x['lab'])}</span><h3>{t(*x['h'])}</h3><span class="fc-hint">{t('Hover to flip', 'Survolez pour retourner', 'Gusa kugeuza', 'Passe o mouse para virar')} ↻</span></div></div>
<div class="fc-b"><span class="fc-n">0{n+1}</span><h3>{t(*x['h'])}</h3>{t(*x['p'], tag='p')}<ul>{bl}</ul><div class="acts"><button type="button" class="btn go1 sm" data-pick="{c[1]}" data-topic='{topic(*x['h'])}'>{t(*c[0])}</button><a class="btn ghost sm" href="{x['href']}"{ext}>{t('See it live', 'Voir en ligne', 'Ona hewani', 'Ver ao vivo')}</a></div></div></div></div>'''

work = f'''<section class="sx band-mint" id="work"><div class="in">
<div class="shead"><div><p class="kick">{t('Selected work', 'Travaux choisis', 'Kazi teule', 'Trabalhos selecionados')}</p><h2>{t('Work you can <em>open</em> today.', 'Du travail à <em>ouvrir</em> aujourd’hui.', 'Kazi unayoweza <em>kufungua</em> leo.', 'Trabalho para <em>abrir</em> hoje.')}</h2></div>
{tp('Every piece below is live and public. No mock-ups, no stock photos: the same reports, desks and CVs our clients receive.', 'Tout ce qui suit est en ligne et public. Pas de maquettes, pas de photos de banque d’images : les mêmes rapports, desks et CV que reçoivent nos clients.', 'Kila kazi hapa chini iko hewani na wazi kwa umma. Hakuna picha za kuigiza: ni ripoti, madawati na CV zile zile wanazopokea wateja wetu.', 'Tudo abaixo está no ar e é público. Sem maquetes, sem fotos de banco: os mesmos relatórios, centrais e currículos que nossos clientes recebem.')}</div>
<div class="flips">{"".join(flip(n,x) for n,x in enumerate([p for p in PROJ if p["k"]!="analysis"]))}</div>
{ctl(('Want your club’s next match to look like this?', 'Vous voulez que votre prochain match ressemble à ça ?', 'Ungependa mechi ijayo ya klabu yako ionekane hivi?', 'Quer que a próxima partida do seu clube fique assim?'), ('Send us your next match', 'Envoyez-nous votre prochain match', 'Tutumie mechi yako ijayo', 'Envie sua próxima partida'), 'club', topic('Match report','Rapport de match','Ripoti ya mechi','Relatório de partida'))}
</div></section>'''

svc_items = [
 ('Match analysis & MatchIQ','Analyse de match & MatchIQ','Uchambuzi wa mechi na MatchIQ','Análise de partidas e MatchIQ','advisory/#analytics',
  ('Know what happened, and what to do on Monday.','Savoir ce qui s’est passé, et quoi faire lundi.','Jua kilichotokea, na la kufanya Jumatatu.','Saiba o que aconteceu e o que fazer na segunda-feira.'),
  [('Pre-match briefs and post-match reports','Briefings d’avant-match et rapports d’après-match','Muhtasari kabla ya mechi na ripoti baada ya mechi','Briefings pré-jogo e relatórios pós-jogo'),('Interactive dashboards that open with no signal','Tableaux de bord qui s’ouvrent sans réseau','Dashibodi zinazofunguka bila mtandao','Painéis que abrem sem sinal'),('Video tagging: every pass, shot and duel logged in Nairobi','Annotation vidéo : chaque passe, tir et duel relevé à Nairobi','Kuwekea video alama: kila pasi, shuti na pambano, Nairobi','Marcação de vídeo: cada passe, finalização e duelo, em Nairóbi')]),
 ('Scouting dossiers','Dossiers de recrutement','Ripoti za uskauti','Dossiês de scouting','advisory/#scouting',
  ('One player, one file, one clear verdict.','Un joueur, un dossier, un avis clair.','Mchezaji mmoja, faili moja, uamuzi mmoja wa wazi.','Um jogador, um arquivo, uma recomendação clara.'),
  [('Ratings, strengths and video evidence','Notes, points forts et preuves vidéo','Alama, uwezo na ushahidi wa video','Avaliações, pontos fortes e evidências em vídeo'),('Compared with players in the same position','Comparé aux joueurs du même poste','Ikilinganishwa na wachezaji wa nafasi hiyo','Comparado com jogadores da mesma posição'),('Eleven checks before a recruitment decision','Onze vérifications avant une décision','Ukaguzi kumi na moja kabla ya uamuzi','Onze verificações antes de uma decisão')]),
 ('CV Desk','Bureau CV','Dawati la CV','Central de CV','advisory/#cv',
  ('Be found by the clubs that matter.','Être trouvé par les clubs qui comptent.','Onekana na klabu zinazohusika.','Seja encontrado pelos clubes que importam.'),
  [('Players, coaches, scouts and analysts','Joueurs, entraîneurs, recruteurs et analystes','Wachezaji, makocha, maskauti na wachambuzi','Jogadores, treinadores, olheiros e analistas'),('A short form on your phone, in four languages','Un court formulaire sur téléphone, en quatre langues','Fomu fupi kwenye simu, kwa lugha nne','Um formulário curto no celular, em quatro idiomas'),('Parents fill in the form for players under 18','Les parents remplissent pour les moins de 18 ans','Wazazi wanajaza fomu kwa walio chini ya miaka 18','Os pais preenchem para menores de 18 anos')]),
 ('Player tracking','Suivi des joueurs','Ufuatiliaji wa wachezaji','Monitoramento de jogadores','technology/',
  ('See how far and how fast your players really run.','Voir jusqu’où et à quelle vitesse vos joueurs courent vraiment.','Ona umbali na kasi halisi ya wachezaji wako.','Veja quanto e quão rápido seus jogadores realmente correm.'),
  [('INSAIT JOY smart shin guards','Protège-tibias connectés INSAIT JOY','Vilinda-muundi janja vya INSAIT JOY','Caneleiras inteligentes INSAIT JOY'),('Soccerbee GPS vests, benchmarked against peers','Gilets GPS Soccerbee, comparés aux pairs','Fulana za GPS za Soccerbee, zikilinganishwa na wenzao','Coletes GPS Soccerbee, comparados com pares'),('Chosen with you, set up at your ground, staff trained','Choisis avec vous, installés chez vous, staff formé','Tunachagua nawe, tunasimika uwanjani, tunafunza wafanyakazi','Escolhidos com você, instalados no seu campo, equipe treinada')]),
 ('Contracts, registration & transfers','Contrats, enregistrement & transferts','Mikataba, usajili na uhamisho','Contratos, registro e transferências','advisory/#legal',
  ('Get paid for the players you develop.','Être payé pour les joueurs que vous formez.','Lipwa kwa wachezaji unaowakuza.','Seja pago pelos jogadores que você forma.'),
  [('Guidance from our sports lawyer','Les conseils de notre avocat du sport','Ushauri kutoka kwa mwanasheria wetu wa michezo','Orientação do nosso advogado esportivo'),('Player contracts and registration','Contrats et enregistrement des joueurs','Mikataba na usajili wa wachezaji','Contratos e registro de jogadores'),('Claiming FIFA training rewards','Réclamer les indemnités de formation FIFA','Kudai fidia ya mafunzo ya FIFA','Receber as compensações de formação da FIFA')]),
 ('Workshops & webinars','Ateliers & webinaires','Warsha na semina','Workshops e webinars','advisory/#education',
  ('Your staff, reading the numbers themselves.','Votre staff, qui lit les chiffres lui-même.','Wafanyakazi wako, wakisoma takwimu wenyewe.','Sua equipe lendo os números por conta própria.'),
  [('Free webinars for coaches, analysts and scouts','Webinaires gratuits pour entraîneurs, analystes et recruteurs','Semina za bure kwa makocha, wachambuzi na maskauti','Webinars gratuitos para treinadores, analistas e olheiros'),('Hands-on tagging and coding with FootLab','Annotation et codage pratiques avec FootLab','Mafunzo ya vitendo ya kuwekea alama pamoja na FootLab','Marcação e codificação na prática com a FootLab'),('Men’s and women’s game, across sub-Saharan Africa','Football masculin et féminin, en Afrique subsaharienne','Soka la wanaume na wanawake, Afrika kusini mwa Sahara','Futebol masculino e feminino, na África subsaariana')]),
 ('Tournament Desk','Desk Tournoi','Dawati la Mashindano','Central do Torneio','innovation/#desk',
  ('Your competition, covered like a World Cup.','Votre compétition, couverte comme une Coupe du monde.','Mashindano yako, yakifuatiliwa kama Kombe la Dunia.','Sua competição, coberta como uma Copa do Mundo.'),
  [('Squads followed match by match, players scored','Sélections suivies match après match, joueurs notés','Timu zinafuatiliwa mechi kwa mechi, wachezaji wakipewa alama','Seleções acompanhadas jogo a jogo, jogadores avaliados'),('Commission a desk at any level','Commandez un desk à tout niveau','Agiza dawati kwa kiwango chochote','Encomende uma central em qualquer nível'),('New: Croatia’s 1. HNL Juniori desk','Nouveau : le desk 1. HNL Juniori croate','Mpya: dawati la 1. HNL Juniori ya Croatia','Novo: a central da 1. HNL Juniori croata')]),
]
svc_cta = [
 (('Book a match read','Réserver une analyse de match','Agiza uchambuzi wa mechi','Agendar uma análise'),'club'),
 (('Ask about a player','Demander pour un joueur','Uliza kuhusu mchezaji','Pergunte sobre um jogador'),'agent'),
 (('Start your CV','Commencer votre CV','Anza CV yako','Comece seu currículo'),'player'),
 (('Get a kit quote','Demander un devis matériel','Pata bei ya vifaa','Peça um orçamento'),'club'),
 (('Check your training rewards','Vérifier vos indemnités','Kagua fidia yako','Verifique suas compensações'),'club'),
 (('Join the next workshop','Rejoindre le prochain atelier','Jiunge na warsha ijayo','Participe do próximo workshop'),'coach'),
 (('Commission a desk','Commander un desk','Agiza dawati','Encomende uma central'),'federation')]
det = ''
for i, s in enumerate(svc_items, 1):
    lis = ''.join('<li>' + t(*b) + '</li>' for b in s[6])
    det += f'''<details{" open" if i == 1 else ""}><summary><span class="n">0{i}</span><span class="sn">{t(*s[:4])}</span><span class="pl" aria-hidden="true"></span></summary><div class="body"><div>{tp(*s[5])}<div class="acts"><button type="button" class="btn go1 sm" data-pick="{svc_cta[i-1][1]}" data-topic='{topic(*s[:4])}'>{t(*svc_cta[i-1][0])} {arrow}</button><a class="btn ghost sm" href="{s[4]}">{t('Read more', 'En savoir plus', 'Soma zaidi', 'Saiba mais')}</a></div></div><ul>{lis}</ul></div></details>'''
services = f'''<section class="sx deep" id="services"><div class="in">
<div class="shead"><div><p class="kick">{t('What we do', 'Ce que nous faisons', 'Tunachofanya', 'O que fazemos')}</p><h2>{t('Seven ways we <em>help</em> you win.', 'Sept façons de vous <em>aider</em> à gagner.', 'Njia saba za <em>kukusaidia</em> kushinda.', 'Sete formas de <em>ajudar</em> você a vencer.')}</h2></div>
{tp('Evidence for every football decision, from the first scouting trip to the transfer paperwork.', 'Des preuves pour chaque décision football, du premier déplacement de recrutement aux papiers du transfert.', 'Ushahidi kwa kila uamuzi wa soka, kuanzia safari ya kwanza ya uskauti hadi nyaraka za uhamisho.', 'Evidências para cada decisão no futebol, da primeira viagem de scouting à papelada da transferência.')}</div>
<div class="svc">{det}</div></div></section>'''

def mv(no, tag, price, h, items, btn, fine, feat=False, pick=None, href=None):
    lis = ''.join('<li>' + t(*x) + '</li>' for x in items)
    b = f'<button type="button" class="btn {"go1" if feat else "ghost"}" data-pick="{pick or ""}" data-topic=\'{btn[1]}\'>{t(*btn[0])} {arrow}</button>' if href is None else f'<a class="btn {"go1" if feat else "ghost"}" href="{href}">{t(*btn[0])} {arrow}</a>'
    return f'<div class="mv rv{" feat" if feat else ""}"><div class="no"><span>{no}</span><span>{t(*tag)}</span></div><div class="price">{t(*price)}</div><h3>{t(*h)}</h3><ul>{lis}</ul>{b}<p class="fine">{t(*fine)}</p></div>'

moves = f'''<section class="sx dark" id="first-move"><div class="in">
<div class="shead"><div><p class="kick">{t('Three ways to start', 'Trois façons de commencer', 'Njia tatu za kuanza', 'Três formas de começar')}</p><h2>{t('Pick your first <em>move.</em>', 'Votre premier <em>pas.</em>', 'Chagua hatua ya <em>kwanza.</em>', 'Escolha o primeiro <em>passo.</em>')}</h2></div>
{tp('All three are low risk. See our work on your own match first, learn with us for free, or put one player under the microscope.', 'Les trois sont sans risque. Voyez notre travail sur votre propre match, apprenez gratuitement avec nous, ou passez un joueur au microscope.', 'Zote tatu hazina hatari. Ona kazi yetu kwenye mechi yako kwanza, jifunze nasi bure, au mchunguze mchezaji mmoja kwa kina.', 'As três têm baixo risco. Veja nosso trabalho na sua própria partida, aprenda com a gente de graça ou coloque um jogador no microscópio.')}</div>
<div class="moves">
{mv('01', ('Clubs · academies','Clubs · académies','Klabu · akademia','Clubes · academias'), ('Free','Gratuit','Bure','Grátis'), ('Your match, read','Votre match, analysé','Mechi yako, imechambuliwa','Sua partida, analisada'),
    [('Send us the video of one of your matches','Envoyez-nous la vidéo d’un de vos matchs','Tutumie video ya mechi yako moja','Envie o vídeo de uma das suas partidas'),('We send back a MatchIQ preview: key moments and three players to watch','Nous renvoyons un aperçu MatchIQ : moments clés et trois joueurs à suivre','Tunakurudishia muhtasari wa MatchIQ: matukio muhimu na wachezaji watatu wa kufuatilia','Devolvemos uma prévia MatchIQ: lances decisivos e três jogadores para acompanhar'),('Opens on any phone, no app, no signal needed','S’ouvre sur tout téléphone, sans appli ni réseau','Inafunguka kwenye simu yoyote, bila programu wala mtandao','Abre em qualquer celular, sem app e sem sinal')],
    (('Send us a match','Envoyez un match','Tutumie mechi','Envie uma partida'), topic('a free match read','Lecture de match gratuite','Uchambuzi wa mechi bure','Leitura de partida grátis')),
    ('One per club · within 5 working days','Une par club · sous 5 jours ouvrés','Moja kwa kila klabu · ndani ya siku 5 za kazi','Uma por clube · em até 5 dias úteis'), feat=True, pick='club')}
{mv('02', ('Coaches · analysts · scouts','Entraîneurs · analystes · recruteurs','Makocha · wachambuzi · maskauti','Treinadores · analistas · olheiros'), ('Free','Gratuit','Bure','Grátis'), ('Learn it with us','Apprenez avec nous','Jifunze nasi','Aprenda com a gente'),
    [('Live webinars with FootLab (Morocco)','Webinaires en direct avec FootLab (Maroc)','Semina za moja kwa moja na FootLab (Morocco)','Webinars ao vivo com a FootLab (Marrocos)'),('Real African matches tagged in front of you','De vrais matchs africains annotés devant vous','Mechi halisi za Afrika zikiwekewa alama mbele yako','Partidas africanas reais marcadas na sua frente'),('Recordings of past sessions','Les enregistrements des sessions passées','Rekodi za vipindi vilivyopita','Gravações das sessões anteriores')],
    (('See the workshops','Voir les ateliers','Ona warsha','Ver os workshops'),''), ('Open link · no sign-up','Lien ouvert · sans inscription','Kiungo wazi · bila kujisajili','Link aberto · sem cadastro'), href='advisory/#education')}
{mv('03', ('Clubs · agents','Clubs · agents','Klabu · mawakala','Clubes · agentes'), ('1 player','1 joueur','Mchezaji 1','1 jogador'), ('One scouting dossier','Un dossier de recrutement','Ripoti moja ya uskauti','Um dossiê de scouting'),
    [('Ratings, strengths and video evidence','Notes, points forts et preuves vidéo','Alama, uwezo na ushahidi wa video','Avaliações, pontos fortes e evidências em vídeo'),('Eleven checks: pathway, records, fit, verification','Onze vérifications : parcours, dossiers, adéquation, vérification','Ukaguzi 11: njia, kumbukumbu, ufanisi, uthibitisho','Onze verificações: trajetória, registros, encaixe, verificação'),('A clear verdict you can act on','Un avis clair sur lequel agir','Uamuzi wa wazi unaoweza kuufanyia kazi','Uma recomendação clara para agir')],
    (('Ask about a player','Demander pour un joueur','Uliza kuhusu mchezaji','Pergunte sobre um jogador'), topic('Scouting dossier','Dossier de recrutement','Ripoti ya uskauti','Dossiê de scouting')),
    ('Credited in full to a season package booked within 30 days','Déduit en totalité d’un forfait saison réservé sous 30 jours','Inahesabiwa kikamilifu kwenye kifurushi cha msimu ndani ya siku 30','Abatido integralmente de um pacote de temporada fechado em 30 dias'), pick='agent')}
</div></div></section>'''

aud = [('Clubs and academies','Clubs et académies','Klabu na akademia','Clubes e academias','Find players and staff, read your matches, track your squad.','Trouvez joueurs et staff, analysez vos matchs, suivez votre effectif.','Pata wachezaji na wafanyakazi, chambua mechi zako, fuatilia kikosi chako.','Encontre jogadores e comissão técnica, entenda suas partidas, monitore seu elenco.','advisory/','club'),
 ('Players, coaches, scouts','Joueurs, entraîneurs, recruteurs','Wachezaji, makocha, maskauti','Jogadores, treinadores, olheiros','Get a football CV built to our standard so clubs can find you.','Obtenez un CV football à notre standard pour que les clubs vous trouvent.','Pata CV ya soka iliyoandaliwa kwa kiwango chetu ili klabu zikupate.','Tenha um currículo de futebol no nosso padrão para os clubes encontrarem você.','advisory/#cv','coach'),
 ('Parents and schools','Parents et écoles','Wazazi na shule','Pais e escolas','Player records, CVs and tracking for young players and student teams.','Dossiers, CV et suivi pour les jeunes joueurs et les équipes scolaires.','Kumbukumbu, CV na ufuatiliaji kwa wachezaji vijana na timu za wanafunzi.','Históricos, currículos e monitoramento para jovens jogadores e equipes estudantis.','advisory/#cv','parent'),
 ('Agents','Agents','Mawakala','Agentes','Scouting dossiers and match reports that help you place a player.','Dossiers de recrutement et rapports de match pour placer un joueur.','Ripoti za uskauti na za mechi zinazokusaidia kumpatia mchezaji klabu.','Dossiês de scouting e relatórios de partida que ajudam a colocar um jogador.','advisory/#scouting','agent'),
 ('Federations and leagues','Fédérations et ligues','Mashirikisho na ligi','Federações e ligas','Match intelligence, match data and technology for teams and competitions.','Analyse, données de match et technologie pour sélections et compétitions.','Uchambuzi, data za mechi na teknolojia kwa timu na mashindano.','Inteligência de jogo, dados e tecnologia para equipes e competições.',DESK + 'commission/','federation'),
 ('Tech buyers','Acheteurs de technologie','Wanunuzi wa teknolojia','Compradores de tecnologia','Smart shin guards and GPS vests, chosen with you and set up.','Protège-tibias connectés et gilets GPS, choisis avec vous et installés.','Vilinda-muundi janja na fulana za GPS, tunavichagua pamoja nawe na kuvisimika.','Caneleiras inteligentes e coletes GPS, escolhidos com você e instalados.','technology/','club')]
aud_cta = [('Talk to our club desk','Parler à notre desk clubs','Ongea na dawati la klabu','Fale com nosso time de clubes'),('Start my CV','Créer mon CV','Anza CV yangu','Criar meu currículo'),('Ask about my child’s record','Demander pour le dossier de mon enfant','Uliza kuhusu kumbukumbu za mtoto wangu','Pergunte sobre o histórico do meu filho'),('Request a dossier','Demander un dossier','Omba ripoti ya uskauti','Peça um dossiê'),('Commission a desk','Commander un desk','Agiza dawati','Encomende uma central'),('Get a kit quote','Demander un devis','Pata bei ya vifaa','Peça um orçamento')]
rows = ''
for i, a in enumerate(aud, 1):
    ext = ' target="_blank" rel="noopener"' if a[8].startswith('http') else ''
    rows += f'''<div class="au rv"><span class="n">0{i}</span><h3>{t(*[f'<span class="hl">{x}</span>' for x in a[:4]])}</h3>{tp(*a[4:8])}<div class="row"><a class="btn ghost sm" href="{a[8]}"{ext}>{t('What we offer','Notre offre','Tunachotoa','O que oferecemos')}</a><button type="button" class="btn go1 sm" data-pick="{a[9]}">{t(*aud_cta[i-1])}</button></div></div>'''
audiences = f'''<section class="sx" id="who"><div class="in">
<div class="shead"><div><p class="kick">{t('Who we help', 'Pour qui', 'Tunaowasaidia', 'Quem ajudamos')}</p><h2>{t('Who are <em>you?</em>', 'Qui êtes-<em>vous ?</em>', 'Wewe ni <em>nani?</em>', 'Quem é <em>você?</em>')}</h2></div>
{tp('Tell us who you are and the right person at Afritech Sports replies, on WhatsApp or by email.', 'Dites-nous qui vous êtes et la bonne personne chez Afritech Sports vous répond, sur WhatsApp ou par e-mail.', 'Tuambie wewe ni nani na mtu sahihi wa Afritech Sports atakujibu, kwa WhatsApp au barua pepe.', 'Conte quem você é e a pessoa certa da Afritech Sports responde, no WhatsApp ou por e-mail.')}</div>
<div class="aud">{rows}</div></div></section>'''

import sys as _sys; _sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import scoreboard_motion as _sbm
scoreboard_block = _sbm.block(t)
chk = [('ST','Club'),('LW','Agent'),('RW','Federation'),('LCM','Functional role'),('RCM','Game-model fit'),('CM','Pathway'),('LB','Live scouting'),('RB','Player records'),('LCB','Full-match video'),('RCB','EPTS data'),('GK','Verification')]
method = f'''<section class="sx ink" id="method"><div class="in"><div class="meth">
{scoreboard_block}
<div><p class="kick" style="color:var(--lime)">{t('Our scouting method', 'Notre méthode', 'Mbinu yetu ya uskauti', 'Nosso método')}</p>
<h2>{t('Beyond the <em>scoreboard.</em>', 'Au-delà du <em>score.</em>', 'Zaidi ya <em>matokeo.</em>', 'Além do <em>placar.</em>')}</h2>
{tp('A strong performance tells you something. It does not tell you everything. Before we recommend a player, we run eleven checks, lined up like a team.', 'Une belle performance dit quelque chose. Elle ne dit pas tout. Avant de recommander un joueur, nous faisons onze vérifications, alignées comme une équipe.', 'Mchezo mzuri unakueleza kitu. Haukuelezi kila kitu. Kabla ya kupendekeza mchezaji, tunafanya ukaguzi kumi na moja, uliopangwa kama timu.', 'Uma grande atuação diz alguma coisa. Não diz tudo. Antes de recomendar um jogador, fazemos onze verificações, escaladas como um time.')}
<div class="checks">{''.join(f'<div><i>{p}</i>{n}</div>' for p, n in chk)}</div>
{ctl(('Got a player you’re unsure about?', 'Un joueur vous fait hésiter ?', 'Una mchezaji unayemtilia shaka?', 'Tem um jogador que gera dúvida?'), ('Run the 11 checks', 'Lancer les 11 vérifications', 'Mfanyie ukaguzi 11', 'Faça as 11 verificações'), 'agent', topic('Scouting dossier','Dossier de recrutement','Ripoti ya uskauti','Dossiê de scouting'))}
</div></div></div></section>'''

listen = f'''<section class="sx band-mint" id="listen"><div class="in"><div class="listen">
<div class="cover rv"><img src="assets/img/podcast.jpg" alt="Deep Dive Into Soccer podcast: 5,000 streams and downloads" loading="lazy"><div class="eq" aria-hidden="true"><i></i><i></i><i></i><i></i></div></div>
<div><p class="kick">{t('Listen', 'Écouter', 'Sikiliza', 'Ouça')}</p>
<h2>{t('Deep Dive Into <em>Soccer.</em>', 'Deep Dive Into <em>Soccer.</em>', 'Deep Dive Into <em>Soccer.</em>', 'Deep Dive Into <em>Soccer.</em>')}</h2>
{tp('Our podcast takes African football apart, in your language: a separate episode in English, French, Swahili and Portuguese.', 'Notre podcast décortique le football africain dans votre langue : un épisode distinct en anglais, français, swahili et portugais.', 'Podikasti yetu inachambua soka la Afrika kwa lugha yako: kipindi tofauti kwa Kiingereza, Kifaransa, Kiswahili na Kireno.', 'Nosso podcast destrincha o futebol africano no seu idioma: um episódio próprio em inglês, francês, suaíli e português.')}
<div class="player" data-player><div class="pb"><button class="playb" type="button" aria-label="Play the latest episode"><svg viewBox="0 0 14 16"><path d="M0 0l14 8-14 8z"/></svg></button><div class="ep"><small>{t('Latest episode', 'Dernier épisode', 'Kipindi kipya', 'Último episódio')}</small><span data-ep></span></div></div></div>
<div class="pods"><a href="innovation/#podcast">{t('All episodes', 'Tous les épisodes', 'Vipindi vyote', 'Todos os episódios')} →</a></div>
{ctl(('Have a story African football needs to hear?', 'Une histoire que le football africain doit entendre ?', 'Una hadithi ambayo soka la Afrika linahitaji kusikia?', 'Tem uma história que o futebol africano precisa ouvir?'), ('Pitch us an episode', 'Proposez-nous un épisode', 'Tupendekezee kipindi', 'Sugira um episódio'), 'media', topic('Podcast','Podcast','Podikasti','Podcast'), ghost=True)}
</div></div></div></section>'''

founder = f'''<section class="sx" id="about" style="padding-top:0"><div class="in"><div class="half" style="margin:0 0 clamp(64px,9vw,120px)"></div><div class="fd solo">
<div><p class="kick">{t('Why Afritech', 'Pourquoi Afritech', 'Kwa nini Afritech', 'Por que a Afritech')}</p>
<blockquote>{t('Africa doesn’t have a talent problem. It has an evidence problem. Our players are seen by too few scouts, measured by too little data, and the clubs that raise them too often can’t prove it when the money moves. We build the video, the numbers and the records that change that.', 'L’Afrique n’a pas un problème de talent. Elle a un problème de preuves. Nos joueurs sont vus par trop peu de recruteurs, mesurés par trop peu de données, et les clubs qui les forment peinent trop souvent à le prouver quand l’argent circule. Nous produisons la vidéo, les chiffres et les dossiers qui changent cela.', 'Afrika haina tatizo la vipaji. Ina tatizo la ushahidi. Wachezaji wetu wanaonekana na maskauti wachache mno, wanapimwa kwa data kidogo mno, na klabu zinazowakuza mara nyingi hazina njia ya kuthibitisha pesa zinapohama. Tunatengeneza video, takwimu na kumbukumbu zinazobadilisha hilo.', 'A África não tem um problema de talento. Tem um problema de evidências. Nossos jogadores são vistos por poucos olheiros, medidos por poucos dados, e os clubes que os formam muitas vezes não conseguem provar isso quando o dinheiro circula. Nós produzimos o vídeo, os números e os registros que mudam isso.')}</blockquote>
<div class="sig"><div><b>Andrew Rukidi</b><span>{t('Founder · Football intelligence & sports technology', 'Fondateur · Intelligence football & technologie sportive', 'Mwanzilishi · Ujasusi wa soka na teknolojia ya michezo', 'Fundador · Inteligência de futebol e tecnologia esportiva')}</span></div></div>
{ctl(('Want to talk it through with us directly?', 'Vous voulez en parler directement avec nous ?', 'Ungependa kuzungumza nasi moja kwa moja?', 'Quer conversar diretamente com a gente?'), ('Message Afritech Sports on WhatsApp', 'Écrire à Afritech Sports sur WhatsApp', 'Tumia Afritech Sports ujumbe WhatsApp', 'Fale com a Afritech Sports no WhatsApp'), '')}
<div class="facts"><div><b>NBO</b><span>{t('Based in Nairobi, on the ground in Kenya', 'Basés à Nairobi, sur le terrain au Kenya', 'Tuko Nairobi, uwanjani Kenya', 'Em Nairóbi, presentes no Quênia')}</span></div><div><b>4</b><span>{t('Lawyer, coaches, finance, sports tech', 'Avocat, entraîneurs, finance, tech sportive', 'Mwanasheria, makocha, fedha, teknolojia', 'Advogado, treinadores, finanças, tecnologia')}</span></div><div><b>4</b><span>{t('Languages: English, French, Swahili, Portuguese', 'Langues : anglais, français, swahili, portugais', 'Lugha: Kiingereza, Kifaransa, Kiswahili, Kireno', 'Idiomas: inglês, francês, suaíli, português')}</span></div></div>
</div></div></div></section>'''

steps = [(('The <em>brief</em>','Le <em>brief</em>','<em>Maelezo</em>','O <em>briefing</em>'),('Who you are and what you need, on WhatsApp or email.','Qui vous êtes et ce dont vous avez besoin, sur WhatsApp ou par e-mail.','Wewe ni nani na unahitaji nini, kwa WhatsApp au barua pepe.','Quem você é e o que precisa, no WhatsApp ou por e-mail.')),
 (('The <em>plan</em>','Le <em>plan</em>','<em>Mpango</em>','O <em>plano</em>'),('A clear scope, a price and a date before any work starts.','Un cadre clair, un prix et une date avant tout travail.','Mpango wa wazi, bei na tarehe kabla ya kazi kuanza.','Escopo claro, preço e data antes de começar.')),
 (('The <em>delivery</em>','La <em>livraison</em>','<em>Uwasilishaji</em>','A <em>entrega</em>'),('Reports, dossiers, CVs or kit, on your phone, in your language.','Rapports, dossiers, CV ou matériel, sur votre téléphone, dans votre langue.','Ripoti, CV au vifaa, kwenye simu yako, kwa lugha yako.','Relatórios, dossiês, currículos ou equipamento, no seu celular.')),
 (('The <em>season</em>','La <em>saison</em>','<em>Msimu</em>','A <em>temporada</em>'),('We stay with you through the season, not just the handover.','Nous restons à vos côtés toute la saison.','Tunabaki nawe msimu mzima, si siku ya kukabidhi tu.','Ficamos com você a temporada toda.'))]
proc = ''.join(f'<div class="step rv"><span class="sn">0{n}</span><h3>{t(*a)}</h3>{t(*b, tag="p")}</div>' for n,(a,b) in enumerate(steps,1))
process = f'''<section class="sx steps4" id="process"><div class="in"><div class="shead"><div><p class="kick">{t('How we work', 'Notre façon de travailler', 'Jinsi tunavyofanya kazi', 'Como trabalhamos')}</p><h2>{t('Four steps.<br><span class="g">No surprises.</span>', 'Quatre étapes.<br><span class="g">Aucune surprise.</span>', 'Hatua nne.<br><span class="g">Hakuna mshangao.</span>', 'Quatro passos.<br><span class="g">Sem surpresas.</span>')}</h2></div>{tp('From the first message to the last match of the season, you always know what happens next.', 'Du premier message au dernier match de la saison, vous savez toujours ce qui suit.', 'Kuanzia ujumbe wa kwanza hadi mechi ya mwisho ya msimu, unajua kinachofuata.', 'Da primeira mensagem ao último jogo da temporada, você sempre sabe o que vem depois.')}</div>
<div class="steps-g">{proc}</div>
{ctl(('Ready for step one?', 'Prêt pour la première étape ?', 'Uko tayari kwa hatua ya kwanza?', 'Pronto para o primeiro passo?'), ('Tell us what you need', 'Dites-nous ce qu’il vous faut', 'Tuambie unachohitaji', 'Conte o que precisa'), '')}
</div></section>'''

final = f'''<section class="sx final grad" id="contact"><div class="in">
<p class="kick">{t('Kick-off', 'Coup d’envoi', 'Mwanzo wa mchezo', 'Pontapé inicial')}</p>
<h2>{t('Your next decision deserves <em>evidence.</em>', 'Votre prochaine décision mérite des <em>preuves.</em>', 'Uamuzi wako ujao unastahili <em>ushahidi.</em>', 'Sua próxima decisão merece <em>evidências.</em>')}</h2>
<div class="acts"><a class="btn wa" href="https://wa.me/254723859787" target="_blank" rel="noopener" data-pick="">{t('Message us on WhatsApp', 'Écrivez-nous sur WhatsApp', 'Tutumie ujumbe WhatsApp', 'Fale com a gente no WhatsApp')} {arrow}</a><a class="btn ghost" href="mailto:andrewrukidi@gmail.com">{t('Email us', 'Envoyez-nous un e-mail', 'Tutumie barua pepe', 'Mande um e-mail')}</a></div>
<div class="ftr"><div><b>{t('Office', 'Bureau', 'Ofisi', 'Escritório')}</b>Afritech Sports Technology and Innovation Group Limited<br>{t('FCB Mihrab, Kilimani Rd, Nairobi, Kenya', 'FCB Mihrab, Kilimani Rd, Nairobi, Kenya', 'FCB Mihrab, Kilimani Rd, Nairobi, Kenya', 'FCB Mihrab, Kilimani Rd, Nairóbi, Quênia')}</div>
<div><b>{t('Talk to us', 'Contact', 'Wasiliana nasi', 'Fale com a gente')}</b><a href="mailto:andrewrukidi@gmail.com">andrewrukidi@gmail.com</a><br><a href="tel:+254723859787">+254 723 859 787</a><br>{t('We reply within 24 hours.', 'Nous répondons sous 24 heures.', 'Tunajibu ndani ya saa 24.', 'Respondemos em até 24 horas.')}</div>
<div><b>{t('Follow', 'Suivre', 'Fuatilia', 'Siga')}</b><a href="https://www.linkedin.com/company/afritech-sports-technology-and-innovation-group-limited/" target="_blank" rel="noopener">Afritech Sports · LinkedIn</a><br><a href="https://www.linkedin.com/in/andrew-r-b1b514" target="_blank" rel="noopener">Andrew Rukidi · LinkedIn</a><br><a href="innovation/#podcast">{t('Podcast', 'Podcast', 'Podikasti', 'Podcast')}</a></div></div>
</div></section>'''

miq = f"""<section class="sx" id="matchiq"><div class="in"><div class="miq"><div class="miq-film">
<div class="vframe portrait rv"><button class="sound" type="button" data-sound>{SND}</button><video data-lv data-auto controls playsinline muted preload="metadata" poster="assets/media/matchiq-promo-en.jpg" aria-label="MatchIQ by Afritech Sports: The data never sleeps">
<source src="assets/media/matchiq-promo-en.mp4" type="video/mp4"></video></div>
<div class="vl-row" role="group" aria-label="Film language"><span>{t('Watch in', 'Voir en', 'Tazama kwa', 'Assista em')}</span><button type="button" data-vl="en">English</button><button type="button" data-vl="fr">Français</button><button type="button" data-vl="sw">Kiswahili</button><button type="button" data-vl="pt">Português</button><button type="button" data-vl="hr">Hrvatski</button></div>
<p class="film-credit">{t('In this film: Kenya’s runs and passes in the 2-2 draw with South Africa on 13 November 2026, then how Nigeria linked their play, created danger and took their shots against Iceland at the 2018 World Cup. We can bring different games together in one report for your team.', 'Dans ce film : les courses et les passes du Kenya lors du 2-2 contre l’Afrique du Sud, le 13 novembre 2026, puis la façon dont le Nigeria a relié son jeu, créé du danger et tiré au but face à l’Islande à la Coupe du monde 2018. Nous pouvons réunir plusieurs matchs dans un seul rapport pour votre équipe.', 'Katika filamu hii: mbio na pasi za Kenya katika sare ya 2-2 dhidi ya Afrika Kusini tarehe 13 Novemba 2026, kisha jinsi Nigeria ilivyounganisha mchezo wake, ikaleta hatari na kupiga mashuti dhidi ya Iceland kwenye Kombe la Dunia la 2018. Tunaweza kuunganisha mechi tofauti katika ripoti moja kwa ajili ya timu yako.', 'Neste filme: as infiltrações e os passes do Quênia no empate em 2-2 com a África do Sul, em 13 de novembro de 2026, e depois como a Nigéria conectou o jogo, criou perigo e finalizou contra a Islândia na Copa do Mundo de 2018. Podemos reunir jogos diferentes em um só relatório para o seu time.')}</p></div>
<div><p class="kick">MatchIQ</p>
<h2>{t('Every match has answers. We <em>find</em> them.', 'Chaque match a ses réponses. Nous les <em>trouvons.</em>', 'Kila mechi ina majibu. <em>Tunayapata.</em>', 'Toda partida tem respostas. Nós as <em>encontramos.</em>')}</h2>
{tp('Every match we analyse becomes one MatchIQ file: replay, tactics and the moments that changed the game. It opens on any phone.', 'Chaque match analysé devient un fichier MatchIQ : replay, tactique et moments décisifs. Il s’ouvre sur tout téléphone.', 'Kila mechi tunayochambua inakuwa faili moja la MatchIQ: marudio, mbinu na matukio yaliyobadilisha mchezo. Linafunguka kwenye simu yoyote.', 'Cada partida analisada vira um arquivo MatchIQ: replay, tática e os lances que mudaram o jogo. Abre em qualquer celular.')}
<div class="miq-f"><div><b>{t('Replay', 'Replay', 'Marudio', 'Replay')}</b>{t('real speed and freeze-frame', 'vitesse réelle et arrêt sur image', 'kasi halisi na picha iliyosimamishwa', 'velocidade real e quadro congelado')}</div><div><b>{t('Reconstruction', 'Reconstruction', 'Uundaji upya', 'Reconstrução')}</b>{t('runs, passes, danger and shots on one pitch', 'courses, passes, danger et tirs sur un seul terrain', 'mbio, pasi, hatari na mashuti kwenye uwanja mmoja', 'corridas, passes, perigo e finalizações em um só campo')}</div><div><b>{t('Your language', 'Votre langue', 'Lugha yako', 'Seu idioma')}</b>{t('English, French, Kiswahili, Portuguese and Croatian', 'anglais, français, kiswahili, portugais et croate', 'Kiingereza, Kifaransa, Kiswahili, Kireno na Kikroeshia', 'inglês, francês, suaíli, português e croata')}</div></div>
<div class="acts"><a class="btn go1" href="https://afritech-advisory.github.io/afritech-matchiq/" target="_blank" rel="noopener">{t('Open the MatchIQ library', 'Ouvrir la bibliothèque MatchIQ', 'Fungua maktaba ya MatchIQ', 'Abrir a biblioteca MatchIQ')} {arrow}</a><button type="button" class="btn ghost" data-pick="club" data-topic='{topic("MatchIQ","MatchIQ","MatchIQ","MatchIQ")}'>{t('Send us your last match', 'Envoyez-nous votre dernier match', 'Tutumie mechi yako ya mwisho', 'Envie sua última partida')}</button></div>
</div></div></div></section>"""

va_types = [('Post-match coaching review','Revue d’après-match pour le staff','Mapitio ya kocha baada ya mechi','Revisão pós-jogo para a comissão',"Possession, shots and the moments that decided it, cut for Monday's session.","Possession, tirs et moments décisifs, montés pour la séance du lundi.","Umiliki wa mpira, mashuti na matukio yaliyoamua mechi, kwa mazoezi ya Jumatatu.","Posse, finalizações e os lances decisivos, editados para o treino de segunda."),
 ('Goal and key-moment breakdown','Analyse des buts et moments clés','Uchambuzi wa mabao na matukio muhimu','Análise de gols e lances-chave','Every goal traced back: the run, the pass, the space, the mistake.','Chaque but décortiqué : la course, la passe, l’espace, l’erreur.','Kila bao linafuatiliwa: mbio, pasi, nafasi, kosa.','Cada gol rastreado: a corrida, o passe, o espaço, o erro.'),
 ('Tactical reconstruction','Reconstruction tactique','Uundaji upya wa mbinu','Reconstrução tática','Clips rebuilt on a 3D pitch with heat maps and expected threat (xT).','Séquences reconstruites sur un terrain 3D avec cartes de chaleur et menace attendue (xT).','Vipande vinajengwa upya kwenye uwanja wa 3D na ramani za joto na xT.','Lances reconstruídos em campo 3D com mapas de calor e ameaça esperada (xT).'),
 ('Full-match tagging','Annotation du match complet','Kuwekea alama mechi nzima','Marcação da partida completa','Every pass, shot, carry, duel and press logged by our Nairobi analysts.','Chaque passe, tir, conduite, duel et pressing relevé par nos analystes de Nairobi.','Kila pasi, shuti, ubebaji, pambano na kubana, Nairobi.','Cada passe, finalização, condução, duelo e pressão, registrado em Nairóbi.'),
 ('Opposition scouting','Analyse de l’adversaire','Kuchunguza mpinzani','Análise do adversário','How the next opponent builds, presses and defends set pieces.','Comment le prochain adversaire construit, presse et défend les coups de pied arrêtés.','Jinsi mpinzani ajaye anavyojenga, anavyobana na kulinda mipira ya adhabu.','Como o próximo adversário constrói, pressiona e defende bolas paradas.'),
 ('Player clip reels','Montages vidéo de joueurs','Video fupi za mchezaji','Vídeos de jogadores','Each player’s actions in one reel, for coaching, scouting dossiers and CVs.','Les actions d’un joueur dans un montage, pour le coaching, les dossiers et les CV.','Matendo ya mchezaji katika video moja, kwa ukocha, ripoti za uskauti na CV.','As ações de cada jogador num vídeo, para treino, dossiês e currículos.'),
 ('Tournament and squad packages','Forfaits tournoi et sélection','Vifurushi vya mashindano na timu za taifa','Pacotes de torneio e seleção','For federations: every match of a squad or competition, in four languages.','Pour les fédérations : chaque match d’une sélection ou d’une compétition, en quatre langues.','Kwa mashirikisho: kila mechi ya timu au mashindano, kwa lugha nne.','Para federações: cada jogo de uma seleção ou competição, em quatro idiomas.')]
va_rows = ''.join(f'<li><span class="n">{i:02d}</span><div><b>{t(*v[:4])}</b>{t(*v[4:])}</div></li>' for i, v in enumerate(va_types, 1))
video = f"""<section class="sx band-sky" id="video-analysis"><div class="in">
<div class="shead"><div><p class="kick">{t('Video analysis · Kenya 1–2 South Africa', 'Analyse vidéo · Kenya 1–2 Afrique du Sud', 'Uchambuzi wa video · Kenya 1–2 Afrika Kusini', 'Análise de vídeo · Quênia 1–2 África do Sul')}</p><h2>{t('One match. Every <em>angle.</em>', 'Un match. Tous les <em>angles.</em>', 'Mechi moja. Kila <em>pembe.</em>', 'Uma partida. Todos os <em>ângulos.</em>')}</h2></div>
{tp('Kenya 1–2 South Africa: 57% of the ball, two shots on target against eight. What decided it, and what a coaching staff takes from it.', 'Kenya 1–2 Afrique du Sud : 57 % de possession, deux tirs cadrés contre huit. Ce qui a fait la différence, et ce qu’un staff en retient.', 'Kenya 1–2 Afrika Kusini: umiliki 57%, mashuti mawili yaliyolenga lango dhidi ya manane. Kilichoamua mechi, na kile benchi la ufundi linachojifunza.', 'Quênia 1–2 África do Sul: 57% de posse, duas finalizações no alvo contra oito. O que decidiu o jogo e o que a comissão técnica tira disso.')}</div>
<div class="va"><div class="va-film"><div class="vframe wide rv"><video controls playsinline preload="none" poster="assets/media/kenya-south-africa-film.webp" aria-label="Afritech Sports coaching film: Kenya 1, South Africa 2"><source src="assets/media/kenya-south-africa-film-en.mp4" type="video/mp4"></video></div><p class="film-credit">{t('Footage: beIN SPORTS broadcast, used for match analysis.', 'Images : diffusion beIN SPORTS, utilisées pour l’analyse du match.', 'Video: matangazo ya beIN SPORTS, yametumika kwa uchambuzi wa mechi.', 'Imagens: transmissão da beIN SPORTS, usadas para análise da partida.')}</p></div>
<div class="va-side"><p class="va-h">{t('What we can do for clubs and federations', 'Ce que nous faisons pour les clubs et fédérations', 'Tunachoweza kufanya kwa klabu na mashirikisho', 'O que fazemos para clubes e federações')}</p><ol class="vt">{va_rows}</ol>
<button type="button" class="btn go1" data-pick="federation" data-topic='{topic("Video analysis","Analyse vidéo","Uchambuzi wa video","Análise de vídeo")}'>{t('Get your match analysed like this', 'Faites analyser votre match ainsi', 'Chambuliwa mechi yako hivi', 'Analise sua partida assim')} {arrow}</button></div></div>
</div></section>"""

_TP = json.loads((pathlib.Path(__file__).resolve().parent / 'tech_photos.json').read_text(encoding='utf-8'))
def _talt(src):
    return tuple(_TP['alts'].get(src.rsplit('/', 1)[-1], ['']*4))
def gal(key, imgs):
    return f'<div class="gal" data-gal>' + ''.join(f'<img class="g{" on" if n==0 else ""}" src="{src}" alt="{alt}"{"".join(f' data-alt-{k}="{H.escape(v, quote=True)}"' for k, v in zip(('en', 'fr', 'sw', 'pt'), _talt(src))) if _talt(src)[0] else ""} loading="lazy">' for n,(src,alt) in enumerate(imgs)) + '<div class="gdots">' + ''.join(f'<i{" class=on" if n==0 else ""}></i>' for n in range(len(imgs))) + '</div></div>'
kit = f"""<section class="sx kit" id="kit"><div class="in">
<div class="shead"><div><p class="kick">{t('Sports technology', 'Technologie sportive', 'Teknolojia ya michezo', 'Tecnologia esportiva')}</p><h2>{t('The kit. Set up and <em>working.</em>', 'Le matériel. Installé et <em>opérationnel.</em>', 'Vifaa. Vimesimikwa na <em>vinafanya kazi.</em>', 'O equipamento. Instalado e <em>funcionando.</em>')}</h2></div>{tp('We choose it with you, set it up at your ground and train your staff to read the numbers. Available in Kenya, Tanzania, Uganda and Rwanda, and across Africa on request.', 'Nous le choisissons avec vous, l’installons sur votre terrain et formons votre staff. Disponible au Kenya, en Tanzanie, en Ouganda et au Rwanda, et ailleurs en Afrique sur demande.', 'Tunavichagua pamoja nawe, tunavisimika uwanjani kwako na kuwafunza wafanyakazi wako. Vinapatikana Kenya, Tanzania, Uganda na Rwanda, na kwingineko Afrika kwa ombi.', 'Escolhemos com você, instalamos no seu campo e treinamos sua equipe. Disponível no Quênia, Tanzânia, Uganda e Ruanda, e em toda a África sob consulta.')}</div>
<div class="kits">
<div class="kp rv">{gal('insait', [('assets/work/g-insait-pitch.webp','INSAIT JOY smart shin guards and the app, with young players training'),('assets/work/g-insait-kit.webp','INSAIT JOY kit: shin guards, trackers, case and charger'),('assets/photos/technology_insait-joy-guard-and-app.webp','INSAIT JOY smart shin guard next to the session report on a phone'),('assets/photos/technology_insait-joy-kit-on-grass.webp','INSAIT JOY case, shin guards and trackers on an artificial pitch'),('assets/photos/technology_insait-joy-fitting-and-balance.webp','A player fits an INSAIT JOY shin guard while the app shows the balance score'),('assets/photos/technology_insait-joy-training.webp','Training in INSAIT JOY smart shin guards: every touch and kick recorded'),('assets/photos/technology_insait-joy-tracker.webp','INSAIT JOY tracker switched on, ready to slot into the shin guard'),('assets/work/g-insait-report.webp','INSAIT JOY session report on a phone: score, stamina, speed')])}
<div class="kb"><span class="lbl"><i></i>INSAIT JOY</span><h3>{t('Smart shin guards', 'Protège-tibias connectés', 'Vilinda-muundi janja', 'Caneleiras inteligentes')}</h3>{tp('A sensor in each shin guard records every run, touch and kick. The report is on the coach’s phone after the session.', 'Un capteur dans chaque protège-tibia enregistre chaque course, touche et frappe. Le rapport est sur le téléphone du coach après la séance.', 'Kihisi ndani ya kila kilinda-muundi kinarekodi kila mbio, mguso na teke. Ripoti iko kwenye simu ya kocha baada ya mazoezi.', 'Um sensor em cada caneleira registra cada corrida, toque e chute. O relatório fica no celular do treinador após o treino.')}
<ul class="ks"><li><b>18</b>{t('metrics per session', 'indicateurs par séance', 'vipimo kwa kila kipindi', 'métricas por sessão')}</li><li><b>8h</b>{t('of tracking per charge', 'de suivi par charge', 'za ufuatiliaji kwa chaji moja', 'de monitoramento por carga')}</li><li><b>L/R</b>{t('foot use and kick power', 'pied utilisé et puissance de frappe', 'mguu unaotumika na nguvu ya teke', 'pé usado e força do chute')}</li></ul>
<div class="acts"><button type="button" class="btn go1" data-pick="club" data-topic='{topic("INSAIT JOY","INSAIT JOY","INSAIT JOY","INSAIT JOY")}'>{t('Get a kit quote', 'Demander un devis', 'Pata bei ya vifaa', 'Peça um orçamento')} {arrow}</button></div></div></div>
<div class="kp rv">{gal('soccerbee', [('assets/work/g-soccerbee-set.webp','Soccerbee GPS vest, pod and app'),('assets/work/g-soccerbee-app.webp','Soccerbee vest with the app open on a phone'),('assets/work/g-soccerbee-vest.webp','Soccerbee GPS vest'),('assets/photos/technology_soccerbee-pod-and-app.webp','A Soccerbee BEE PRO pod in one hand and the session report on a phone in the other'),('assets/photos/technology_soccerbee-pod.webp','The Soccerbee BEE PRO GPS pod that slips into the vest'),('assets/photos/technology_soccerbee-app-in-hand.webp','Soccerbee app after a session: top speed, distance and sprints rated against peers'),('assets/photos/technology_soccerbee-team-dashboard.webp','Soccerbee team view on laptop, tablet and phone: the whole squad side by side'),('assets/photos/technology_soccerbee-vests-at-training.webp','Players walk out to training in Soccerbee GPS vests'),('assets/photos/technology_soccerbee-training.webp','A training game tracked by Soccerbee: every run and sprint recorded')])}
<div class="kb"><span class="lbl"><i></i>Soccerbee</span><h3>{t('GPS vests', 'Gilets GPS', 'Fulana za GPS', 'Coletes GPS')}</h3>{tp('A GPS pod in a light vest tracks each player’s running and benchmarks it against players of the same age and level.', 'Un boîtier GPS dans un gilet léger suit la course de chaque joueur et la compare aux joueurs du même âge et niveau.', 'Kifaa cha GPS ndani ya fulana nyepesi kinafuatilia mbio za kila mchezaji na kulinganisha na wa umri na kiwango sawa.', 'Um sensor GPS num colete leve monitora a corrida de cada jogador e compara com jogadores da mesma idade e nível.')}
<ul class="ks"><li><b>{t('Top', 'Max', 'Juu', 'Máx')}</b>{t('speed, every session', 'vitesse, à chaque séance', 'kasi, kila kipindi', 'velocidade, toda sessão')}</li><li><b>HSR</b>{t('high-speed running', 'course à haute intensité', 'mbio za kasi ya juu', 'corrida em alta velocidade')}</li><li><b>{t('Peers', 'Pairs', 'Wenzao', 'Pares')}</b>{t('benchmarked by age', 'comparés par âge', 'kulinganishwa kwa umri', 'comparação por idade')}</li></ul>
<div class="acts"><button type="button" class="btn go1" data-pick="club" data-topic='{topic("Soccerbee GPS","Soccerbee GPS","Soccerbee GPS","Soccerbee GPS")}'>{t('Get a kit quote', 'Demander un devis', 'Pata bei ya vifaa', 'Peça um orçamento')} {arrow}</button></div></div></div>
</div></div></section>"""

evs = [('assets/work/ev-talent-arbitrage.webp', ('The African talent arbitrage','L’arbitrage des talents africains','Usuluhishi wa vipaji vya Afrika','A arbitragem do talento africano'), ('Documentation, visibility, market access: what it really costs a family to do it alone.','Documentation, visibilité, accès au marché : ce que coûte vraiment de le faire seul.','Nyaraka, kuonekana, soko: gharama halisi ya familia kufanya peke yake.','Documentação, visibilidade, acesso ao mercado: quanto custa fazer sozinho.')),
       ('assets/work/ev-recruitment-form.webp', ('Recruitment assessment form','Formulaire d’évaluation','Fomu ya tathmini ya usajili','Formulário de avaliação'), ('The structured, evidence-led form our scouts and FIFA agents work from.','Le formulaire structuré, fondé sur les preuves, de nos recruteurs et agents FIFA.','Fomu yenye muundo na ushahidi wanayotumia maskauti na mawakala wa FIFA.','O formulário estruturado e baseado em evidências dos nossos olheiros e agentes FIFA.')),
       ('assets/work/ev-player-profile.webp', ('Player profile','Profil de joueuse','Wasifu wa mchezaji','Perfil de jogadora'), ('A one-page player infographic: scoring trail, why she matters, and the right next move.','Une infographie d’une page : parcours de buts, pourquoi elle compte, et le bon prochain pas.','Infografiki ya ukurasa mmoja: rekodi ya mabao, kwa nini ni muhimu, na hatua sahihi.','Um infográfico de uma página: trajetória de gols, por que importa e o próximo passo certo.'))]
evc = ''.join(f'<a class="evx" href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="" loading="lazy"><span class="lbl"><i></i>{t("Published","Publié","Imechapishwa","Publicado")}</span><b>{t(*h)}</b>{t(*d)}</a>' for src,h,d in evs)
evidence = f"""<section class="sx deep" id="evidence"><div class="in"><div class="shead"><div><p class="kick">{t('From our desk', 'De notre desk', 'Kutoka dawati letu', 'Da nossa central')}</p><h2>{t('Evidence you can <em>see.</em>', 'Des preuves à <em>voir.</em>', 'Ushahidi unaoweza <em>kuona.</em>', 'Evidências para <em>ver.</em>')}</h2></div>{tp('Swipe through work we have published. Tap any piece to open it full size.', 'Faites défiler nos publications. Touchez pour ouvrir en grand.', 'Pitia kazi tulizochapisha. Gusa yoyote kuifungua kubwa.', 'Deslize pelos trabalhos publicados. Toque para abrir em tamanho real.')}</div>
<div class="evrow">{evc}</div>
{ctl(('Want a profile like this for your player?', 'Un profil comme celui-ci pour votre joueur ?', 'Ungependa wasifu kama huu kwa mchezaji wako?', 'Quer um perfil assim para o seu jogador?'), ('Ask for a player profile', 'Demander un profil', 'Omba wasifu wa mchezaji', 'Peça um perfil'), 'agent', topic('Player profile','Profil de joueur','Wasifu wa mchezaji','Perfil de jogador'))}
</div></section>"""

desklive = f"""<section class="desklive" id="live-desk"{until_attr(LIVE_DESK_UNTIL)}><div class="in">
<div class="dl-head"><p class="dl-tag"><i></i>{t('Live now · Tournament Desk', 'En direct · Desk Tournoi', 'Hewani sasa · Dawati la Mashindano', 'Ao vivo · Central do Torneio')}</p>
<h2>{t('Africa at the U-17 World Cup. <em>Seen first.</em>', 'L’Afrique à la Coupe du monde U-17. <em>Vue en premier.</em>', 'Afrika kwenye Kombe la Dunia U-17. <em>Tunaiona kwanza.</em>', 'A África na Copa Sub-17. <em>Vista primeiro.</em>')}</h2>
{tp('Every African squad in Qatar, every match, the players who matter scored the same way. Match reports, goal clips and players to watch, in four languages, until the final on 13 December.', 'Chaque sélection africaine au Qatar, chaque match, les joueurs qui comptent notés de la même façon. Rapports, buts en vidéo et joueurs à suivre, en quatre langues, jusqu’à la finale du 13 décembre.', 'Kila timu ya Afrika Qatar, kila mechi, wachezaji muhimu wakipewa alama kwa njia moja. Ripoti za mechi, video za mabao na wachezaji wa kufuatilia, kwa lugha nne, hadi fainali tarehe 13 Desemba.', 'Cada seleção africana no Catar, cada jogo, os jogadores que importam avaliados do mesmo jeito. Relatórios, gols em vídeo e jogadores para acompanhar, em quatro idiomas, até a final de 13 de dezembro.')}
<div class="dl-count"><div><b data-days-to="2026-12-13">–</b><span>{t('days to the final', 'jours avant la finale', 'siku hadi fainali', 'dias até a final')}</span></div><div><b>10</b><span>{t('African nations followed', 'nations africaines suivies', 'mataifa ya Afrika yanayofuatiliwa', 'seleções africanas acompanhadas')}</span></div><div><b>13</b><span>{t('December: the final', 'décembre : la finale', 'Desemba: fainali', 'de dezembro: a final')}</span></div></div>
<div class="acts"><a class="btn go1" href="{DESK}qatar-u17-2026/" target="_blank" rel="noopener">{t('Open the live desk', 'Ouvrir le desk en direct', 'Fungua dawati hewani', 'Abrir a central ao vivo')} {arrow}</a><a class="btn ghost" href="{DESK}commission/" target="_blank" rel="noopener">{t('Commission a desk', 'Commander un desk', 'Agiza dawati', 'Encomende uma central')}</a></div></div>
<div class="dl-feed"><p class="dl-ft">{t('Latest from the desk', 'Dernières nouvelles du desk', 'Habari mpya kutoka dawatini', 'Últimas da central')}</p><div class="dl-cards" data-desk-cards></div></div>
</div></section>"""

# ---- v6 declutter (Nov 2026): the homepage keeps hero, pillars, "Who are you?" and one "Talk to us".
# Every other section is moved, unchanged in substance, to its pillar page (see MOVES below). Nothing is deleted.

# Hero photos: football first. The list lives in redesign/hero_photos.json (the hero photo slot); see "_how_to_add" there.
import json as _json
_HP = _json.loads((pathlib.Path(__file__).resolve().parent / 'hero_photos.json').read_text(encoding='utf-8'))
_PH = pathlib.Path(__file__).resolve().parent / 'assets' / 'photos'
_GEN = {'en': 'Football in Africa, from the Afritech Sports photo library', 'fr': 'Le football en Afrique, photothèque Afritech Sports', 'sw': 'Soka barani Afrika, kutoka maktaba ya picha ya Afritech Sports', 'pt': 'Futebol na África, do acervo de fotos da Afritech Sports'}
HERO_PHOTOS = [('assets/photos/' + x['file'], *[x['alt'][k] for k in L]) for x in _HP['photos'] if (_PH / x['file']).exists()]
_listed = {x['file'] for x in _HP['photos']} | set(_HP.get('hold', []))
HERO_PHOTOS += [('assets/photos/' + f.name, *[_GEN[k] for k in L]) for f in sorted(_PH.glob('hero-*.webp')) if f.name not in _listed]

def alt4(a):
    return ' '.join(f'data-alt-{k}="{H.escape(v, quote=True)}"' for k, v in zip(L, a))

# v7 hero (4 Dec 2026, gate 9D): several approved photos, plus one slide for each news item from the last 7 days.
# A news slide carries data-until (its date + 7 days): the page drops it after that, and the next build leaves it out.
import datetime as _dt
from content import NEWS as _NEWS
def _news_img(it):
    h = it.get('href')
    h = h.get('en', '') if isinstance(h, dict) else (h or '')
    if h == 'course/': return 'assets/img/pitch3d-south-africa-kenya.webp'
    if '#u19' in h: return 'assets/media/matchiq-u19-comeback-en-square.webp'
    if '#films' in h: return 'assets/media/kenya-senegal-women-film.webp'
    if '#film' in h: return 'assets/work/icc-film.webp'
    if 'spotify.com' in h: return 'assets/img/podcast.jpg'
    if 'cv-desk' in h: return 'assets/work/cv-desktop.webp'
    if 'matchiq' in h: return 'assets/work/miq-desktop.webp'
    if 'tournament-desk' in h: return 'assets/work/desk-desktop.webp'
    return {'technology': 'assets/photos/technology_soccerbee-vest-and-app.webp', 'advisory': 'assets/work/dossier-desktop.webp'}.get(it.get('pillar'), 'assets/work/desk-desktop.webp')
# A pinned item (the course) stays first until its pin ends, even past the 7 days; then up to three fresh items, newest first.
_today = nairobi_today()
_pins = [x for x in pinned_first(_NEWS) if x.get('pin') and is_on(x['pin'])]
_fresh = _pins + [x for x in _NEWS if x not in _pins and 0 <= (_today - _dt.date.fromisoformat(x['date'])).days < 7][:3]
_LATEST = {'en': 'New', 'fr': 'Nouveau', 'sw': 'Mpya', 'pt': 'Novo'}
_READ = ('Read it →', 'Lire →', 'Soma →', 'Ler →')
def _news_slide(it, first):
    h = it.get('href') or ''
    until = (_dt.date.fromisoformat(it['date']) + _dt.timedelta(days=7)).isoformat()
    pin = it.get('pin') if it.get('pin') and is_on(it['pin']) else None
    until = pin or until
    rd = tuple(it['go'][k] for k in L) if it.get('go') else _READ
    img = _news_img(it)
    src = 'src' if first else 'data-src'
    alt = tuple(H.escape(it['h'][k], quote=True) for k in L)
    if isinstance(h, dict):
        caps = ''.join(f'<a class="hs-cap t t-{k}" lang="{k}" href="{H.escape(h.get(k, h["en"]), quote=True)}" target="_blank" rel="noopener"><small>{_LATEST[k]} · {it["date"][8:].lstrip("0")}/{it["date"][5:7]}</small><b>{H.escape(it["h"][k])}</b><em>{r}</em></a>' for k, r in zip(L, rd))
    else:
        ext = ' target="_blank" rel="noopener"' if h.startswith('http') else ''
        caps = ''.join(f'<a class="hs-cap t t-{k}" lang="{k}" href="{H.escape(h, quote=True)}"{ext}><small>{_LATEST[k]} · {it["date"][8:].lstrip("0")}/{it["date"][5:7]}</small><b>{H.escape(it["h"][k])}</b><em>{r}</em></a>' for k, r in zip(L, rd))
    return f'<figure class="hs hs-news{" on" if first else ""}" data-date="{it["date"]}"{" data-pin" if pin else ""} data-until="{until}" style="--bg:url(\'/{img}\')"><img {src}="{img}" alt="{alt[0]}" {alt4(alt)} width="1000" height="1000"{" fetchpriority=\"high\"" if first else ""}>{caps}</figure>'
def _photo_slide(p, a, first):
    return f'<figure class="hs{" on" if first else ""}" style="--bg:url(\'/{p}\')"><img {"src" if first else "data-src"}="{p}" alt="{H.escape(a[0], quote=True)}" {alt4(a)} width="1000" height="1000"{" fetchpriority=\"high\"" if first else ""}></figure>'
_order = []
_ph = list(HERO_PHOTOS)
_nw = list(_fresh)
while _ph or _nw:
    if _nw: _order.append(('n', _nw.pop(0)))
    if _ph: _order.append(('p', _ph.pop(0)))
slides = ''.join(_news_slide(x, n == 0) if k == 'n' else _photo_slide(x[0], x[1:], n == 0) for n, (k, x) in enumerate(_order))
slides += '<div class="hs-dots" aria-hidden="true">' + ''.join(f'<i{" class=on" if n == 0 else ""}></i>' for n in range(len(_order))) + '</div>'
hero_ctl = ('<button type="button" class="hs-pp" data-hs-pp aria-pressed="false">' + t('Pause photos', 'Mettre en pause', 'Simamisha picha', 'Pausar fotos') + '</button>') if len(_order) > 1 else ''
hero = f'''<section class="hx" data-hs><div class="in hx-grid">
<div class="hx-media">{slides}{hero_ctl}</div>
<div class="hx-copy rv">
<h1><span class="eyebrow">{t('African football · Nairobi', 'Football africain · Nairobi', 'Soka la Afrika · Nairobi', 'Futebol africano · Nairóbi')}</span> {t('Talent found.<br>Games read.<br>Tech that works.', 'Talents repérés.<br>Matchs décryptés.<br>Une tech qui marche.', 'Vipaji vinapatikana.<br>Mechi zinasomwa.<br>Teknolojia inafanya kazi.', 'Talentos encontrados.<br>Jogos lidos.<br>Tecnologia que funciona.')}</h1>
{tp('For clubs, academies, players, parents, agents and federations, in Africa and worldwide.', 'Pour les clubs, académies, joueurs, parents, agents et fédérations, en Afrique et dans le monde.', 'Kwa klabu, akademia, wachezaji, wazazi, mawakala na mashirikisho, Afrika na duniani kote.', 'Para clubes, academias, jogadores, pais, agentes e federações, na África e no mundo.')}
<div class="acts"><a class="btn wa" href="https://wa.me/254723859787" target="_blank" rel="noopener" data-pick="">{t('Talk to us on WhatsApp', 'Parlez-nous sur WhatsApp', 'Ongea nasi WhatsApp', 'Fale com a gente no WhatsApp')} {arrow}</a></div>
<p class="proof">{t('Live work you can open today:', 'Du travail en ligne, à ouvrir dès maintenant :', 'Kazi hai unayoweza kufungua leo:', 'Trabalho ao vivo para abrir hoje:')} <a href="{DESK}intercontinental-cup-2026/" target="_blank" rel="noopener">{t('Intercontinental Cup Desk', 'Desk Coupe intercontinentale', 'Dawati la Kombe la Intercontinental', 'Central da Copa Intercontinental')}</a> · <a href="{DESK}qatar-u17-2026/" target="_blank" rel="noopener">{t('U-17 Tournament Desk', 'Desk U-17', 'Dawati la U-17', 'Central de Análise do Mundial Sub-17')}</a> · <a href="{DESK}hnl-juniori/" target="_blank" rel="noopener">{t('1. HNL Juniori Desk', 'Desk 1. HNL Juniori', 'Dawati la 1. HNL Juniori', 'Central da 1. HNL Juniori')}</a> · <a href="{CVD}" target="_blank" rel="noopener">{t('CV Desk', 'Bureau CV', 'Dawati la CV', 'Central de CV')}</a> · <a href="{MIQ}" target="_blank" rel="noopener">MatchIQ</a></p>
</div></div></section>'''

# compact live desk: tag, headline, countdown, one button, latest reports
desklive = f"""<section class="desklive" id="live-desk"{until_attr(LIVE_DESK_UNTIL)}><div class="in">
<div class="dl-head"><p class="dl-tag"><i></i>{t('Live · U-17 World Cup', 'En direct · Coupe du monde U-17', 'Hewani · Kombe la Dunia U-17', 'Ao vivo · Copa Sub-17')}</p>
<h2>{t('Africa’s ten nations in Qatar.', 'Les dix nations africaines au Qatar.', 'Mataifa kumi ya Afrika Qatar.', 'As dez seleções africanas no Catar.')}</h2>
<div class="dl-count"><div><b data-days-to="2026-12-13">–</b><span>{t('days to the final', 'jours avant la finale', 'siku hadi fainali', 'dias até a final')}</span></div><div><b>10</b><span>{t('African nations', 'nations africaines', 'mataifa ya Afrika', 'seleções africanas')}</span></div></div>
<div class="acts"><a class="btn go1" href="{DESK}qatar-u17-2026/" target="_blank" rel="noopener">{t('Open the desk', 'Ouvrir le desk', 'Fungua dawati', 'Abrir a central')} {arrow}</a></div></div>
<div class="dl-feed"><p class="dl-ft">{t('Latest match reports', 'Derniers rapports de match', 'Ripoti mpya za mechi', 'Últimos relatórios')}</p><div class="dl-cards" data-desk-cards></div></div>
</div></section>"""

PILLARS = [
 ('technology/', 'assets/photos/technology_soccerbee-vest-and-app.webp', ('A Soccerbee GPS vest with its pod and the app open on a phone', 'Un gilet GPS Soccerbee avec son capteur et l’application ouverte sur un téléphone', 'Fulana ya GPS ya Soccerbee na kifaa chake, programu ikiwa wazi kwenye simu', 'Um colete GPS Soccerbee com o sensor e o aplicativo aberto no celular'),
  ('Sports Technology', 'Technologie sportive', 'Teknolojia ya Michezo', 'Tecnologia Esportiva'),
  ('Smart shin guards and GPS vests, set up and working for your squad.', 'Protège-tibias connectés et gilets GPS, installés et opérationnels.', 'Vilinda-muundi janja na fulana za GPS, vimesimikwa na vinafanya kazi.', 'Caneleiras inteligentes e coletes GPS, instalados e funcionando.')),
 ('advisory/', 'assets/photos/hero-5_soccerbee-pilot-player-real.webp', ('Players in Soccerbee GPS vests at a pilot session in Kenya, read by our analysts', 'Des joueurs en gilets GPS Soccerbee lors d’une séance pilote au Kenya, lue par nos analystes', 'Wachezaji wenye fulana za GPS za Soccerbee katika zoezi la majaribio Kenya, likisomwa na wachambuzi wetu', 'Jogadores com coletes GPS Soccerbee numa sessão piloto no Quênia, lida pelos nossos analistas'),
  ('Advisory Services', 'Services de conseil', 'Huduma za Ushauri', 'Consultoria'),
  ('Scouting dossiers, match analysis and football CVs that clubs can act on.', 'Dossiers de recrutement, analyse de match et CV football exploitables.', 'Ripoti za uskauti, uchambuzi wa mechi na CV za soka zenye maamuzi.', 'Dossiês de scouting, análise de partidas e currículos de futebol prontos para decidir.')),
 ('innovation/', 'assets/work/desk-desktop.webp', ('The live Afritech Sports Tournament Desk for the U-17 World Cup', 'Le Desk Tournoi Afritech Sports en direct pour la Coupe du monde U-17', 'Dawati la Mashindano la Afritech Sports hewani kwa Kombe la Dunia U-17', 'A Central do Torneio da Afritech Sports ao vivo para a Copa Sub-17'),
  ('Innovation', 'Innovation', 'Ubunifu', 'Inovação'),
  ('Live tournament desks, workshops and our podcast, in four languages.', 'Desks de tournoi en direct, ateliers et podcast, en quatre langues.', 'Madawati ya mashindano, warsha na podikasti, kwa lugha nne.', 'Centrais de torneio ao vivo, workshops e podcast, em quatro idiomas.')),
]

def _tall(img):
    """Portrait photos in the 3:2 pillar cards crop from near the top (faces), not the middle (photo fit v1)."""
    import os
    try:
        from PIL import Image
        for base in ('redesign', '.', 'out'):
            f = os.path.join(base, img)
            if os.path.exists(f):
                w, h = Image.open(f).size
                return ' class="tall"' if h > w else ''
    except Exception:
        pass
    return ''
def _tech_week():
    """Index of this week's Sports Technology card photo (weeks start Monday, Doha time)."""
    today = (_dt.datetime.utcnow() + _dt.timedelta(hours=3)).date()
    return ((today - _dt.date.fromisoformat(_TP['start'])).days // 7) % len(_TP['photos'])
_tw = _TP['photos'][_tech_week()]
PILLARS[0] = (PILLARS[0][0], _tw, _talt(_tw)) + tuple(PILLARS[0][3:])
_ROT = H.escape(json.dumps({'start': _TP['start'], 'photos': [[p, *_talt(p)] for p in _TP['photos']]}, ensure_ascii=False), quote=True)
pcards = ''.join(f'''<a class="pc rv" href="{href}"><span class="pc-img"><img{_tall(img)}{(' data-rot="' + _ROT + '"') if n == 1 else ''} src="{img}" alt="{H.escape(a[0], quote=True)}" {alt4(a)} loading="lazy" width="1100" height="740"></span><span class="pc-body"><span class="pc-n">0{n}</span><h3>{t(*h)}</h3>{tp(*d)}<span class="pc-go">{t('Explore', 'Découvrir', 'Gundua', 'Explorar')} {arrow}</span></span></a>''' for n, (href, img, a, h, d) in enumerate(PILLARS, 1))
# Course chip on the Innovation card (2 Dec 2026): the course is the first section on innovation/ (#course)
_chip = f'<span class="pc-chip">{t("Course · January", "Formation · janvier", "Kozi · Januari", "Curso · Janeiro")}</span>'
pcards = pcards.replace('<a class="pc rv" href="innovation/">', '<a class="pc rv" href="innovation/#course">', 1)
pcards = pcards.replace('<span class="pc-n">03</span>', '<span class="pc-n">03</span>' + _chip, 1)
pillars = f'''<section class="sx pillars-sec" id="pillars"><div class="in">
<div class="shead"><h2>{t('Three ways we work', 'Trois façons de travailler', 'Njia tatu tunazofanya kazi', 'Três formas de trabalhar')}</h2></div>
<div class="pillars">{pcards}</div></div></section>'''

# "Who are you?": same six audiences and picker buttons, one line each, one button each
rows = ''
for i, a in enumerate(aud, 1):
    rows += f'''<div class="au rv"><h3>{t(*a[:4])}</h3>{tp(*a[4:8])}<div class="row"><button type="button" class="btn go1 sm" data-pick="{a[9]}">{t(*aud_cta[i-1])} {arrow}</button></div></div>'''
audiences = f'''<section class="sx" id="who"><div class="in">
<div class="shead"><h2>{t('Who are you?', 'Qui êtes-vous ?', 'Wewe ni nani?', 'Quem é você?')}</h2>{tp('Pick yours. The right person replies on WhatsApp.', 'Choisissez. La bonne personne vous répond sur WhatsApp.', 'Chagua wako. Mtu sahihi atakujibu WhatsApp.', 'Escolha o seu. A pessoa certa responde no WhatsApp.')}</div>
<div class="aud">{rows}</div></div></section>'''

final = final.replace(f'''<p class="kick">{t('Kick-off', 'Coup d’envoi', 'Mwanzo wa mchezo', 'Pontapé inicial')}</p>\n''', '')
final = final.replace(t('Your next decision deserves <em>evidence.</em>', 'Votre prochaine décision mérite des <em>preuves.</em>', 'Uamuzi wako ujao unastahili <em>ushahidi.</em>', 'Sua próxima decisão merece <em>evidências.</em>'), t('Talk to us.', 'Parlons-en.', 'Ongea nasi.', 'Fale com a gente.'))
final = final.replace(t('Message us on WhatsApp', 'Écrivez-nous sur WhatsApp', 'Tutumie ujumbe WhatsApp', 'Fale com a gente no WhatsApp'), t('Talk to us on WhatsApp', 'Parlez-nous sur WhatsApp', 'Ongea nasi WhatsApp', 'Fale com a gente no WhatsApp'))


# Advisory: proof of live work (Soccerbee pilot with Kenya Police, real app screens)
_pilot = [('advisory_soccerbee-pitch-map_kenya-police-pilot.webp', ('Soccerbee app: one player’s match positions mapped on the pitch', 'Application Soccerbee : les positions d’un joueur sur le terrain', 'Programu ya Soccerbee: nafasi za mchezaji uwanjani', 'App Soccerbee: as posições de um jogador no campo')),
          ('advisory_soccerbee-playback_kenya-police-pilot.webp', ('Soccerbee app: session playback with play time, distance and top speed', 'Application Soccerbee : relecture de séance, temps de jeu, distance et vitesse max', 'Programu ya Soccerbee: marudio ya zoezi, muda, umbali na kasi ya juu', 'App Soccerbee: replay da sessão com tempo, distância e velocidade máxima')),
          ('advisory_soccerbee-session-metrics_kenya-police-pilot.webp', ('Soccerbee app: session metrics compared with the last session', 'Application Soccerbee : indicateurs de séance comparés à la précédente', 'Programu ya Soccerbee: vipimo vya zoezi vikilinganishwa na lililopita', 'App Soccerbee: métricas da sessão comparadas com a anterior'))]
pilot = f'''<section class="sx" id="pilot"><div class="in"><div class="pilot">
<div class="pilot-txt rv"><p class="kick">{t('Live work', 'Travail en cours', 'Kazi hai', 'Trabalho ao vivo')}</p>
<h2>{t('Kenya Police pilot', 'Pilote avec la Police du Kenya', 'Majaribio na Polisi wa Kenya', 'Piloto com a Polícia do Quênia')}</h2>
{tp('GPS vests on real players, read by our analysts after every session.', 'Des gilets GPS sur de vrais joueurs, lus par nos analystes après chaque séance.', 'Fulana za GPS kwa wachezaji halisi, zikisomwa na wachambuzi wetu baada ya kila zoezi.', 'Coletes GPS em jogadores reais, lidos pelos nossos analistas após cada sessão.')}
<figure class="pilot-photo"><img src="assets/photos/hero-5_soccerbee-pilot-player-real.webp" alt="Players wear Soccerbee GPS vests at the pilot training session" {alt4(('Players wear Soccerbee GPS vests at the pilot training session', 'Des joueurs portent des gilets GPS Soccerbee lors de la séance pilote', 'Wachezaji wamevaa fulana za GPS za Soccerbee katika zoezi la majaribio', 'Jogadores usam coletes GPS Soccerbee na sessão piloto'))} loading="lazy" width="720" height="1280"></figure></div>
<div class="pilot-screens">{''.join(f'<img class="rv" src="assets/photos/{f}" alt="{H.escape(a[0], quote=True)}" {alt4(a)} loading="lazy" width="720" height="1600">' for f, a in _pilot)}</div>
</div></div></section>'''

# Published, approved work (Andrew, 29 Nov 2026): shown on its pillar page, links to our own desks.
# Each entry starts with the day it was published on its desk; the build sorts newest first (Andrew, 23 Dec 2026).
WORK = [
 ('2026-12-26', CVD + 'juma-abushiri/', 'assets/work/w-juma-abushiri.webp',
  ('Player CV and film', 'CV et film du joueur', 'CV na filamu ya mchezaji', 'Currículo e filme do jogador'),
  ('Juma Issa Abushiri · Young Africans', 'Juma Issa Abushiri · Young Africans', 'Juma Issa Abushiri · Young Africans', 'Juma Issa Abushiri · Young Africans'),
  ('Our September report named him. Tanzania under-20 winger, with a trial at Palmeiras agreed for early 2027.', 'Notre rapport de septembre l’avait cité. Ailier des U20 de Tanzanie, avec un essai convenu à Palmeiras pour début 2027.', 'Ripoti yetu ya Septemba ilimtaja. Winga wa U20 ya Tanzania, mwenye majaribio yaliyokubaliwa Palmeiras mapema 2027.', 'Nosso relatório de setembro citou o nome dele. Ponta do sub-20 da Tanzânia, com testes acertados no Palmeiras para o início de 2027.'),
  ('Juma Issa Abushiri player CV', 'CV de Juma Issa Abushiri', 'CV ya Juma Issa Abushiri', 'Currículo de Juma Issa Abushiri')),
 ('2026-11-05', CVD + 'jackson-dwanga/', 'assets/work/w-jackson-dwanga.webp',
  ('Scouting dashboard', 'Tableau de recrutement', 'Dashibodi ya uskauti', 'Painel de scouting'),
  ('Jackson Dwanga · Gor Mahia FC', 'Jackson Dwanga · Gor Mahia FC', 'Jackson Dwanga · Gor Mahia FC', 'Jackson Dwanga · Gor Mahia FC'),
  ('League-winning central midfielder and South Sudan international, graded for the January 2027 window.', 'Milieu axial champion et international sud-soudanais, évalué pour le mercato de janvier 2027.', 'Kiungo wa kati bingwa wa ligi na mchezaji wa kimataifa wa Sudan Kusini, amepimwa kwa dirisha la Januari 2027.', 'Volante campeão da liga e jogador da seleção do Sudão do Sul, avaliado para a janela de janeiro de 2027.'),
  ('Jackson Dwanga scouting dashboard', 'Tableau de recrutement de Jackson Dwanga', 'Dashibodi ya uskauti ya Jackson Dwanga', 'Painel de scouting de Jackson Dwanga')),
 ('2026-12-21', CVD + 'amini-nshimirimana/', 'assets/work/w-amini-nshimirimana.webp',
  ('Scouting dashboard', 'Tableau de recrutement', 'Dashibodi ya uskauti', 'Painel de scouting'),
  ('Amini Nshimirimana · Burundi U20', 'Amini Nshimirimana · Burundi U20', 'Amini Nshimirimana · Burundi U20', 'Amini Nshimirimana · Burundi Sub-20'),
  ('Captain and top scorer of the CECAFA U20 group stage, with two double-figure league seasons at Vision FC.', 'Capitaine et meilleur buteur de la phase de groupes de la CECAFA U20, avec deux saisons à plus de dix buts à Vision FC.', 'Nahodha na mfungaji bora wa hatua ya makundi ya CECAFA U20, akiwa na misimu miwili ya mabao zaidi ya kumi Vision FC.', 'Capitão e artilheiro da fase de grupos da CECAFA Sub-20, com duas temporadas de dois dígitos no Vision FC.'),
  ('Amini Nshimirimana scouting dashboard', 'Tableau de recrutement d’Amini Nshimirimana', 'Dashibodi ya uskauti ya Amini Nshimirimana', 'Painel de scouting de Amini Nshimirimana')),
 ('2026-12-23', CVD + 'mohammed-bajaber/', 'assets/work/w-mohammed-bajaber.webp',
  ('Player profile and film', 'Profil et film du joueur', 'Wasifu na filamu ya mchezaji', 'Perfil e filme do jogador'),
  ('Mohammed Bajaber · Nairobi United', 'Mohammed Bajaber · Nairobi United', 'Mohammed Bajaber · Nairobi United', 'Mohammed Bajaber · Nairobi United'),
  ('Two goals and two assists since 25 November, with his film and four moments drawn on the match video.', 'Deux buts et deux passes décisives depuis le 25 novembre, avec son film et quatre moments dessinés sur la vidéo des matchs.', 'Mabao mawili na pasi mbili za mabao tangu tarehe 25 Novemba, pamoja na filamu yake na matukio manne yaliyochorwa kwenye video ya mechi.', 'Dois gols e duas assistências desde 25 de novembro, com o filme dele e quatro lances desenhados no vídeo dos jogos.'),
  ('Mohammed Bajaber player profile', 'Profil de Mohammed Bajaber', 'Wasifu wa Mohammed Bajaber', 'Perfil de Mohammed Bajaber')),
 ('2026-11-05', CVD + 'seb-fisher/', 'assets/work/w-seb-fisher.webp',
  ('Player profile', 'Profil joueur', 'Wasifu wa mchezaji', 'Perfil de jogador'),
  ('Seb Fisher · Uganda U-17', 'Seb Fisher · Ouganda U-17', 'Seb Fisher · Uganda U-17', 'Seb Fisher · Uganda Sub-17'),
  ('Partick Thistle forward named in Uganda’s provisional World Cup squad, checked against 57 public sources.', 'Attaquant de Partick Thistle retenu dans la pré-liste de l’Ouganda pour la Coupe du monde, vérifié sur 57 sources publiques.', 'Mshambuliaji wa Partick Thistle aliyetajwa kwenye kikosi cha awali cha Uganda cha Kombe la Dunia, amethibitishwa kwa vyanzo 57 vya umma.', 'Atacante do Partick Thistle convocado na pré-lista de Uganda para a Copa, verificado em 57 fontes públicas.'),
  ('Seb Fisher player profile, no photo', 'Profil de Seb Fisher, sans photo', 'Wasifu wa Seb Fisher, bila picha', 'Perfil de Seb Fisher, sem foto')),
 ('2026-11-17', CVD + 'scouts/alen-suljic/', 'assets/work/w-alen-suljic.webp',
  ('Scout CV', 'CV de recruteur', 'CV ya skauti', 'Currículo de olheiro'),
  ('Alen Suljić · independent scout', 'Alen Suljić · recruteur indépendant', 'Alen Suljić · skauti huru', 'Alen Suljić · olheiro independente'),
  ('Covers Senegal and Mali from Zagreb, reviewed by Afritech Sports, with a sample report.', 'Suit le Sénégal et le Mali depuis Zagreb, vérifié par Afritech Sports, avec un rapport type.', 'Anafuatilia Senegal na Mali kutoka Zagreb, amekaguliwa na Afritech Sports, pamoja na ripoti ya mfano.', 'Acompanha Senegal e Mali a partir de Zagreb, revisado pela Afritech Sports, com um relatório de exemplo.'),
  ('Alen Suljić scout CV', 'CV de recruteur d’Alen Suljić', 'CV ya skauti Alen Suljić', 'Currículo de olheiro de Alen Suljić')),
 ('2026-11-10', MIQ, 'assets/work/miq-desktop.webp',
  ('MatchIQ report', 'Rapport MatchIQ', 'Ripoti ya MatchIQ', 'Relatório MatchIQ'),
  ('Nigeria 2–1 Japan · U-17 Women’s World Cup final', 'Nigeria 2–1 Japon · finale Coupe du monde U-17 féminine', 'Nigeria 2–1 Japan · fainali Kombe la Dunia U-17 wanawake', 'Nigéria 2–1 Japão · final da Copa Sub-17 feminina'),
  ('Goal by goal: radars, phase reads and five dated next steps.', 'But par but : radars, lecture des phases et cinq étapes datées.', 'Bao kwa bao: rada, uchambuzi wa awamu na hatua tano zenye tarehe.', 'Gol a gol: radares, leitura das fases e cinco passos com data.'),
  ('MatchIQ dashboard for the U-17 Women’s World Cup final', 'Tableau MatchIQ de la finale de la Coupe du monde U-17 féminine', 'Dashibodi ya MatchIQ ya fainali ya Kombe la Dunia U-17 wanawake', 'Painel MatchIQ da final da Copa Sub-17 feminina')),
]
WORK = newest_first(WORK, 0, 'published work list (WORK)')
wcards = ''.join(f'''<a class="pc rv" data-date="{day}" href="{href}" target="_blank" rel="noopener"><span class="pc-img"><img src="{img}" alt="{H.escape(al[0], quote=True)}" {alt4(al)} loading="lazy" width="1000" height="625"></span><span class="pc-body"><span class="pc-n">{t(*lab)}</span><h3>{t(*h)}</h3>{tp(*d)}<span class="pc-go">{t('Open it', 'Ouvrir', 'Fungua', 'Abrir')} {arrow}</span></span></a>''' for day, href, img, lab, h, d, al in WORK)
published = f'''<section class="sx" id="published"><div class="in">
<div class="shead"><div><p class="kick">{t('Published work', 'Travaux publiés', 'Kazi zilizochapishwa', 'Trabalhos publicados')}</p><h2>{t('Open it today', 'À ouvrir dès aujourd’hui', 'Ifungue leo', 'Abra hoje')}</h2></div>{tp('Real dossiers, profiles and match reports our clients receive, approved and live.', 'De vrais dossiers, profils et rapports de match, ceux que reçoivent nos clients, validés et en ligne.', 'Ripoti, wasifu na uchambuzi halisi wanaopokea wateja wetu, zimeidhinishwa na ziko hewani.', 'Dossiês, perfis e relatórios reais, os mesmos que nossos clientes recebem, aprovados e no ar.')}</div>
<div class="pillars" data-dated="work">{wcards}</div></div></section>'''

NATIONS = [('algeria', ('Algeria', 'Algérie', 'Algeria', 'Argélia')), ('cameroon', ('Cameroon', 'Cameroun', 'Kamerun', 'Camarões')),
 ('cote-divoire', ('Côte d’Ivoire', 'Côte d’Ivoire', 'Côte d’Ivoire', 'Costa do Marfim')), ('egypt', ('Egypt', 'Égypte', 'Misri', 'Egito')),
 ('mali', ('Mali', 'Mali', 'Mali', 'Mali')), ('morocco', ('Morocco', 'Maroc', 'Moroko', 'Marrocos')),
 ('mozambique', ('Mozambique', 'Mozambique', 'Msumbiji', 'Moçambique')), ('senegal', ('Senegal', 'Sénégal', 'Senegal', 'Senegal')),
 ('tanzania', ('Tanzania', 'Tanzanie', 'Tanzania', 'Tanzânia')), ('uganda', ('Uganda', 'Ouganda', 'Uganda', 'Uganda'))]
nchips = ''.join(f'<a class="btn ghost sm" href="{DESK}qatar-u17-2026/{k}/" target="_blank" rel="noopener">{t(*n)} {arrow}</a>' for k, n in NATIONS)
nations = f'''<section class="sx band-mint" id="nations"><div class="in"><div class="pilot">
<div class="rv"><p class="kick">{t('Tournament Desk · live', 'Desk Tournoi · en direct', 'Dawati la Mashindano · hewani', 'Central do Torneio · ao vivo')}</p>
<h2>{t('Africa’s ten, match by match', 'Les dix d’Afrique, match par match', 'Kumi wa Afrika, mechi kwa mechi', 'As dez da África, jogo a jogo')}</h2>
{tp('Every African side at the U-17 World Cup in Qatar has its own page: results, goals and what each match tells clubs.', 'Chaque sélection africaine à la Coupe du monde U-17 au Qatar a sa page : résultats, buts et ce que chaque match dit aux clubs.', 'Kila timu ya Afrika kwenye Kombe la Dunia U-17 Qatar ina ukurasa wake: matokeo, mabao na kile kila mechi inachoambia klabu.', 'Cada seleção africana na Copa Sub-17 no Catar tem sua página: resultados, gols e o que cada jogo diz aos clubes.')}
<div class="nchips">{nchips}</div></div>
<a class="pilot-photo" href="{DESK}qatar-u17-2026/senegal/" target="_blank" rel="noopener"><img src="assets/work/w-desk-senegal.webp" alt="The Senegal page on the Tournament Desk" {alt4(('The Senegal page on the Tournament Desk', 'La page Sénégal du Desk Tournoi', 'Ukurasa wa Senegal kwenye Dawati la Mashindano', 'A página do Senegal na Central do Torneio'))} loading="lazy" width="1000" height="625"></a>
</div></div></section>'''

# where each moved section goes (inserted before the page's own "Tell us what you need" band)
MOVES = {
 'advisory/index.html': [published, pilot, reality, nums, miq, work, services, video, moves, method, process],
 'technology/index.html': [kit],
 'innovation/index.html': [nations, evidence, listen],
 'about/index.html': [founder],
}
def to_inner(sx):
    sx = re.sub(r'(src|data-src|poster|href)="assets/', r'\1="../assets/', sx)
    for d in ('technology/', 'advisory/', 'innovation/', 'about/', 'privacy/'):
        sx = sx.replace(f'href="{d}', f'href="../{d}')
    return sx
def relocate():
    for f, secs in MOVES.items():
        pth = R / f
        if not pth.exists():
            continue
        s = pth.read_text(encoding='utf-8')
        if 'data-moved="v6"' in s:
            continue
        block = '<div data-moved="v6">' + ''.join(to_inner(x) for x in secs) + '</div>'
        m = re.search(r'<section class="band" id="contact">|<section class="sx final grad"', s)
        s = s[:m.start()] + block + s[m.start():] if m else s.replace('</main>', block + '</main>', 1)
        pth.write_text(s, encoding='utf-8')
        print('moved ->', f, len(secs))

# The course, first thing under the header until registration closes (Andrew, 23 Dec 2026). No fees here: they stay on /course/.
_f = _R['facts']
_v = lambda d: t(*[d[k] for k in L])
courseblock = f'''<section class="cb7" id="course-now"{until_attr(COURSE_UNTIL)} aria-labelledby="cb7-h"><div class="in cb7-in">
<div class="cb7-t"><div class="duo"><img class="duo-a" src="assets/img/logo-full.webp" width="640" height="725" alt="Afritech Sports Technology and Innovation Group Limited"><img class="duo-f" src="assets/img/footlab-logo.webp" width="831" height="239" alt="FootLab"></div><p class="kick">{_v(_R['kick'])}</p><h2 id="cb7-h">{_v(_C['h'])}</h2><p class="cb7-p">{_v(_R['line'])}</p></div>
<a class="btn go1 cb7-go" href="course/">{_v(_R['inn_reg'])} {arrow}</a>
<dl class="cb7-d"><div><dt>{_v(_f[0][0])}</dt><dd>{_v(_f[0][1])}</dd></div><div><dt>{_v(_f[1][0])}</dt><dd>{_v(_R['when'])}</dd></div><div class="cb7-end"><dt>{_v(_f[2][0])}</dt><dd>{_v(_f[2][1])}</dd></div></dl>
</div></section>{GONE}''' if is_on(COURSE_UNTIL) else ''
if not is_on(LIVE_DESK_UNTIL):
    desklive = ''  # the U-17 World Cup is over; the desk stays under Our desks and on Innovation
else:
    desklive += GONE
main = '<main>' + courseblock + hero + desklive + pillars + audiences + final + '</main>\n' + foot + '\n'
head = head.replace('<html lang="en">', '<html lang="en" class="no-js">', 1)
import re as _re
T_ = 'Afritech Sports | Football scouting, match analysis and player data for African football'
D_ = 'African football talent, backed by evidence. Afritech Sports in Nairobi delivers scouting dossiers, MatchIQ match analysis, video analysis, football CVs, GPS player tracking and FIFA training-reward guidance for clubs, academies, agents and federations, in English, French, Swahili and Portuguese.'
head = _re.sub(r'<title>.*?</title>', '<title>' + T_ + '</title>', head, count=1, flags=_re.S)
head = _re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + D_ + '">', head, count=1)
head = _re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="' + T_ + '">', head, count=1)
head = _re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="' + D_ + '">', head, count=1)
if 'theme-color' not in head:
    head = head.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="theme-color" content="#041448">', 1)
if 'rel="preload"' not in head:
    head = head.replace('</head>', '<link rel="preload" href="assets/fonts/mont-800.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/mont-400.woff2" as="font" type="font/woff2" crossorigin>\n</head>', 1)
out = head + header + main + tail
(R / 'index.html').write_text(out, encoding='utf-8')
print('index.html', len(out))
