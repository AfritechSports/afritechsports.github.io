# -*- coding: utf-8 -*-
"""All page text for afritechsports.github.io, in English, French, Kiswahili and Brazilian Portuguese (pt_br.py)."""

from pt_br import PT
from now import COURSE_UNTIL, LIVE_DESK_UNTIL, GONE, is_on, nairobi_today, newest_first, pinned_first, until_attr


def L(en, fr, sw, pt=None):
    """One text in every site language. Portuguese comes from pt_br.PT by the English text; a missing one stops the build."""
    if pt is None:
        if en not in PT:
            raise KeyError("Missing Brazilian Portuguese for: " + en[:80])
        pt = PT[en]
    return {"en": en, "fr": fr, "sw": sw, "pt": pt}

CVD = "https://afritechsports.github.io/cv-desk/"
MIQ = "https://afritechsports.github.io/matchiq/"
DESK = "https://afritechsports.github.io/tournament-desk/"
POD = [("Spotify", "https://open.spotify.com/show/5ixoUtlCGjPJsQLjZaRYPs"),
       ("Apple Podcasts", "https://podcasts.apple.com/ae/podcast/deep-dive-into-soccer-football-futbol/id1803875534"),
       ("iHeartRadio", "https://www.iheart.com/podcast/269-deep-dive-into-soccer-foot-286910618/"),
       ("Amazon Music", "https://www.amazon.com/Deep-Dive-Into-Soccer-Football/dp/B0F42RJQK2")]

UI = {
 "nav_tech": L("Sports Technology", "Technologie sportive", "Teknolojia ya Michezo"),
 "nav_adv": L("Advisory Services", "Services de conseil", "Huduma za Ushauri"),
 "nav_inn": L("Innovation", "Innovation", "Ubunifu"),
 "nav_home": L("Home", "Accueil", "Nyumbani"),
 "nav_menu": L("Menu", "Menu", "Menyu"),
 "nav_desks": L("Our desks", "Nos plateformes", "Madawati yetu"),
 "nav_miq": L("MatchIQ library", "Bibliothèque MatchIQ", "Maktaba ya MatchIQ"),
 "nav_desk": L("U-17 Tournament Desk", "Desk Tournoi U-17", "Dawati la Mashindano U-17"),
 "nav_cv": L("CV Desk", "Bureau CV", "Dawati la CV"),
 "nav_talk": L("Talk to us", "Contactez-nous", "Wasiliana nasi"),
 "talk": L("Message us on WhatsApp", "Écrivez-nous sur WhatsApp", "Tutumie ujumbe WhatsApp"),
 "email": L("Email us", "Envoyez-nous un e-mail", "Tutumie barua pepe"),
 "reply": L("Tell us what you need and we'll come back to you.",
            "Dites-nous ce dont vous avez besoin et nous reviendrons vers vous.",
            "Tuambie unachohitaji na tutawasiliana nawe."),
 "open": L("Open", "Ouvrir", "Fungua"),
 "see": L("See what we offer", "Voir notre offre", "Angalia tunachotoa"),
 "msg": L("Message us", "Écrivez-nous", "Tutumie ujumbe"),
 "quote": L("Message us for a quote", "Demandez un devis", "Omba bei"),
 "interest": L("Register your interest", "Manifestez votre intérêt", "Onyesha nia yako"),
 "news_h": L("New this week", "Nouveau cette semaine", "Mpya wiki hii"),
 "latest": L("Latest", "Actualités", "Habari mpya"),
 "home": L("← Afritech Sports home", "← Accueil Afritech Sports", "← Ukurasa mkuu wa Afritech Sports"),
 "rights": L("All rights reserved.", "Tous droits réservés.", "Haki zote zimehifadhiwa."),
 "terms": L("The text, forms and design on this site belong to Afritech Sports. Please don't copy or republish them without our written permission.",
            "Les textes, formulaires et la mise en page de ce site appartiennent à Afritech Sports. Merci de ne pas les copier ni les republier sans notre accord écrit.",
            "Maandishi, fomu na muundo wa tovuti hii ni mali ya Afritech Sports. Tafadhali usinakili wala kuchapisha upya bila ruhusa yetu ya maandishi."),
 "privacy": L("Privacy", "Confidentialité", "Faragha"),
 "addr": L("Afritech Sports Technology and Innovation Group Limited, FCB Mihrab, Kilimani Rd, Nairobi, Kenya",
           "Afritech Sports Technology and Innovation Group Limited, FCB Mihrab, Kilimani Rd, Nairobi, Kenya",
           "Afritech Sports Technology and Innovation Group Limited, FCB Mihrab, Kilimani Rd, Nairobi, Kenya",
           "Afritech Sports Technology and Innovation Group Limited, FCB Mihrab, Kilimani Rd, Nairóbi, Quênia"),
 # Andrew, 17 Dec 2026 (free website check, Gatekeeper 2)
 "reply": L("We reply within 24 hours.", "Nous répondons sous 24 heures.", "Tunajibu ndani ya saa 24.", "Respondemos em até 24 horas."),
 "phone": L("Phone", "Téléphone", "Simu"),
 "cta_h": L("Tell us what you need", "Dites-nous ce dont vous avez besoin", "Tuambie unachohitaji"),
}

# ---------------------------------------------------------------- the picker (who are you?)
PICK = {
 "title": L("Tell us who you are", "Dites-nous qui vous êtes", "Tuambie wewe ni nani"),
 "sub": L("So the right person at Afritech Sports replies to you.",
          "Pour que la bonne personne chez Afritech Sports vous réponde.",
          "Ili mtu sahihi wa Afritech Sports akujibu."),
 "type": L("I am", "Je suis", "Mimi ni"),
 "team": L("Team", "Équipe", "Timu"),
 "level": L("League level", "Niveau de championnat", "Kiwango cha ligi"),
 # Andrew, 2 Jan 2027: a name and a way to reply on every request, so each one can be answered
 "name": L("Your name", "Votre nom", "Jina lako"),
 "contact": L("Email or WhatsApp number (with country code)", "E-mail ou numéro WhatsApp (avec l'indicatif du pays)", "Barua pepe au namba ya WhatsApp (pamoja na msimbo wa nchi)"),
 "country": L("Country", "Pays", "Nchi"),
 "city": L("City or town", "Ville", "Mji"),
 "org": L("Club, school or organisation (optional)", "Club, école ou organisation (facultatif)", "Klabu, shule au taasisi (si lazima)"),
 "consent": L("I agree that Afritech Sports keeps these details to reply to me and send me relevant updates. I can ask for them to be deleted at any time.",
              "J'accepte qu'Afritech Sports conserve ces informations pour me répondre et m'envoyer des nouvelles utiles. Je peux demander leur suppression à tout moment.",
              "Ninakubali Afritech Sports ihifadhi taarifa hizi ili kunijibu na kunitumia habari muhimu. Ninaweza kuomba zifutwe wakati wowote."),
 "minor": L("Players under 18: please ask a parent or guardian to contact us for you.",
            "Joueurs de moins de 18 ans : demandez à un parent ou tuteur de nous contacter.",
            "Wachezaji walio chini ya miaka 18: tafadhali mwombe mzazi au mlezi awasiliane nasi."),
 "go_wa": L("Continue to WhatsApp", "Continuer sur WhatsApp", "Endelea kwenye WhatsApp"),
 "go_mail": L("Send by email instead", "Envoyer plutôt par e-mail", "Tuma kwa barua pepe badala yake"),
 "cancel": L("Cancel", "Annuler", "Ghairi"),
 "choose": L("Choose…", "Choisir…", "Chagua…"),
 "need": L("Please choose who you are, add your name, country and a full email address or WhatsApp number, and tick the box.",
           "Merci d'indiquer qui vous êtes, votre nom, votre pays et une adresse e-mail ou un numéro WhatsApp complet, puis de cocher la case.",
           "Tafadhali chagua wewe ni nani, weka jina lako, nchi yako na barua pepe au namba kamili ya WhatsApp, kisha uweke alama kwenye kisanduku."),
 "hello": L("Hi Afritech Sports,", "Bonjour Afritech Sports,", "Habari Afritech Sports,"),
 "iam": L("I'm", "je suis", "mimi ni"),
 "from": L("from", "de", "kutoka"),
 "reach": L("You can reach me on", "Mes coordonnées", "Mawasiliano yangu"),
 "about": L("I'd like to talk about", "J'aimerais parler de", "Ningependa kuzungumza kuhusu"),
}
TYPES = [  # key, label, needs team, needs level
 ("parent", L("Parent or guardian", "Parent ou tuteur", "Mzazi au mlezi"), 0, 0),
 ("player", L("Player (18 or over)", "Joueur (18 ans ou plus)", "Mchezaji (miaka 18 au zaidi)"), 0, 0),
 ("coach", L("Coach", "Entraîneur", "Kocha"), 0, 0),
 ("scout", L("Scout", "Recruteur", "Skauti"), 0, 0),
 ("analyst", L("Analyst", "Analyste", "Mchambuzi"), 0, 0),
 ("agent", L("Agent", "Agent", "Wakala"), 0, 0),
 ("club", L("Club", "Club", "Klabu"), 1, 1),
 ("academy", L("Academy", "Académie", "Akademia"), 1, 0),
 ("school", L("School", "École", "Shule"), 1, 0),
 ("college", L("College", "Collège / institut", "Chuo"), 1, 0),
 ("university", L("University", "Université", "Chuo kikuu"), 1, 0),
 ("league", L("League", "Ligue", "Ligi"), 1, 1),
 ("federation", L("Federation", "Fédération", "Shirikisho"), 1, 0),
 ("sponsor", L("Sponsor or investor", "Sponsor ou investisseur", "Mdhamini au mwekezaji"), 0, 0),
 ("media", L("Media", "Média", "Vyombo vya habari"), 0, 0),
 ("other", L("Other", "Autre", "Nyingine"), 0, 0),
]
TEAMS = [("men", L("Men's", "Masculine", "Wanaume")), ("women", L("Women's", "Féminine", "Wanawake")),
         ("both", L("Men's and women's", "Masculine et féminine", "Wanaume na wanawake")),
         ("boys", L("Boys", "Garçons", "Wavulana")), ("girls", L("Girls", "Filles", "Wasichana"))]
LEVELS = [("top", L("Top division", "Première division", "Ligi kuu")),
          ("second", L("Second division", "Deuxième division", "Daraja la pili")),
          ("lower", L("Lower or regional division", "Division inférieure ou régionale", "Daraja la chini au la mkoa")),
          ("amateur", L("Amateur or community", "Amateur ou communautaire", "Ridhaa au jamii")),
          ("youth", L("Youth league", "Championnat de jeunes", "Ligi ya vijana")),
          ("schools", L("Schools or universities league", "Championnat scolaire ou universitaire", "Ligi ya shule au vyuo"))]

# ---------------------------------------------------------------- home
HOME = {
 "title": "Afritech Sports | Afritech Sports Technology and Innovation Group, Nairobi",
 "desc": "Afritech Sports Technology and Innovation Group (Afritech Sports), Nairobi: player tracking technology, match analysis, scouting dossiers, football CVs, legal guidance, training and innovation for African football.",
 "eyebrow": L("Afritech Sports · Nairobi, Kenya", "Afritech Sports · Nairobi, Kenya", "Afritech Sports · Nairobi, Kenya"),
 "h1": L("Find football talent, read the game and get the technology working, across Africa.",
         "Trouver les talents du football, lire le jeu et faire fonctionner la technologie, partout en Afrique.",
         "Pata vipaji vya soka, elewa mchezo na fanya teknolojia ifanye kazi, kote Afrika."),
 "lead": L("For football clubs, academies, agents and federations in Africa, and the players, coaches, scouts and analysts who want them to take notice. One place to find talent with a ready CV, get a match report or scouting dossier on a player, and get the tracking technology that shows how far and how fast your players run, set up and working.",
           "Pour les clubs, académies, agents et fédérations de football en Afrique, et pour les joueurs, entraîneurs, recruteurs et analystes qui veulent se faire remarquer d'eux. Un seul endroit pour trouver des talents avec un CV prêt, obtenir un rapport de match ou un dossier de recrutement sur un joueur, et disposer de la technologie de suivi qui montre la distance et la vitesse de course de vos joueurs, installée et opérationnelle.",
           "Kwa klabu, akademia, mawakala na mashirikisho ya soka barani Afrika, na kwa wachezaji, makocha, maskauti na wachambuzi wanaotaka kuonekana nao. Mahali pamoja pa kupata vipaji vyenye CV iliyo tayari, kupata ripoti ya mechi au ya uskauti kuhusu mchezaji, na kupata teknolojia ya kufuatilia inayoonyesha umbali na kasi ya wachezaji wako wanapokimbia, ikiwa imesimikwa na inafanya kazi."),
 "pillars_h": L("What we do", "Ce que nous faisons", "Tunachofanya"),
 "who_h": L("Who are you?", "Qui êtes-vous ?", "Wewe ni nani?"),
 "proof_h": L("Why work with us", "Pourquoi travailler avec nous", "Kwa nini ufanye kazi nasi"),
}
PILLARS = [
 ("technology", "nav_tech",
  L("Tracking hardware your coaches can use: smart shin guards and GPS vests, set up and your staff trained.",
    "Du matériel de suivi utilisable par vos entraîneurs : protège-tibias connectés et gilets GPS, installés et votre staff formé.",
    "Vifaa vya kufuatilia ambavyo makocha wako wanaweza kutumia: vilinda-muundi janja na fulana za GPS, vimesimikwa na wafanyakazi wako wamefunzwa."),
  [L("INSAIT JOY smart shin guards", "Protège-tibias connectés INSAIT JOY", "Vilinda-muundi janja vya INSAIT JOY"),
   L("Soccerbee GPS tracking", "Suivi GPS Soccerbee", "Ufuatiliaji wa GPS wa Soccerbee")]),
 ("advisory", "nav_adv",
  L("Match analysis, scouting dossiers, football CVs, legal guidance, and training for coaches and analysts.",
    "Analyse de match, dossiers de recrutement, CV football, conseil juridique et formation des entraîneurs et analystes.",
    "Uchambuzi wa mechi, ripoti za uskauti, CV za soka, ushauri wa kisheria, na mafunzo kwa makocha na wachambuzi."),
  [L("Analytics and MatchIQ", "Analyse et MatchIQ", "Uchambuzi na MatchIQ"),
   L("Scouting dossiers", "Dossiers de recrutement", "Ripoti za uskauti"),
   L("CV Desk", "Bureau CV", "Dawati la CV"),
   L("Legal", "Juridique", "Sheria"),
   L("Education: webinars and workshops", "Formation : webinaires et ateliers", "Elimu: semina na warsha")]),
 ("innovation", "nav_inn",
  L("What we build and run ourselves to put African football on the map.",
    "Ce que nous créons et faisons vivre nous-mêmes pour mettre le football africain en lumière.",
    "Tunachojenga na kuendesha wenyewe ili kuliweka soka la Afrika kwenye ramani."),
  [L("Tournament Desk: FIFA U-17 World Cup", "Desk Tournoi : Coupe du monde U-17 de la FIFA", "Dawati la Mashindano: Kombe la Dunia la FIFA U-17"),
   L("Commission a tournament desk for your competition", "Commandez un desk pour votre compétition", "Agiza dawati la mashindano kwa mashindano yako", "Contrate uma central para a sua competição"),
   L("Podcast: Deep Dive Into Soccer - Football - Futbol", "Podcast : Deep Dive Into Soccer - Football - Futbol", "Podikasti: Deep Dive Into Soccer - Football - Futbol")]),
]
WHO = [  # title, line, link, preset type
 (L("Clubs and academies", "Clubs et académies", "Klabu na akademia"),
  L("Find players and staff, read your matches, track your squad.", "Trouvez joueurs et staff, analysez vos matchs, suivez votre effectif.", "Pata wachezaji na wafanyakazi, chambua mechi zako, fuatilia kikosi chako."),
  "advisory/", "club"),
 (L("Players, coaches, scouts and analysts", "Joueurs, entraîneurs, recruteurs et analystes", "Wachezaji, makocha, maskauti na wachambuzi"),
  L("Get a football CV (a resume in the US) built to our standard so clubs and college coaches can find you.", "Obtenez un CV football à notre standard pour que les clubs vous trouvent.", "Pata CV ya soka iliyoandaliwa kwa kiwango chetu ili klabu zikupate."),
  "advisory/#cv", "coach"),
 (L("Parents, schools, colleges and universities", "Parents, écoles, collèges et universités", "Wazazi, shule, vyuo na vyuo vikuu"),
  L("Player records, CVs (resumes in the US) and tracking for young players and student teams.", "Dossiers, CV et suivi pour les jeunes joueurs et les équipes scolaires.", "Kumbukumbu, CV na ufuatiliaji kwa wachezaji vijana na timu za wanafunzi."),
  "advisory/#cv", "parent"),
 (L("Agents", "Agents", "Mawakala"),
  L("Scouting dossiers and match reports that help you place a player.", "Dossiers de recrutement et rapports de match pour placer un joueur.", "Ripoti za uskauti na za mechi zinazokusaidia kumpatia mchezaji klabu."),
  "advisory/#scouting", "agent"),
 (L("Federations and leagues", "Fédérations et ligues", "Mashirikisho na ligi"),
  L("Match intelligence, match data and technology for teams and competitions.", "Analyse, données de match et technologie pour les sélections et compétitions.", "Uchambuzi, data za mechi na teknolojia kwa timu na mashindano."),
  DESK + "commission/", "federation"),
 (L("Sports technology buyers", "Acheteurs de technologie sportive", "Wanunuzi wa teknolojia ya michezo"),
  L("Smart shin guards and GPS vests, chosen with you and set up.", "Protège-tibias connectés et gilets GPS, choisis avec vous et installés.", "Vilinda-muundi janja na fulana za GPS, tunavichagua pamoja nawe na kuvisimika."),
  "technology/", "club"),
]
PROOF = [
 (L("Based in Nairobi", "Basés à Nairobi", "Tuko Nairobi"),
  L("We work inside African football every day, with staff on the ground in Kenya.", "Nous travaillons chaque jour au cœur du football africain, avec une équipe au Kenya.", "Tunafanya kazi ndani ya soka la Afrika kila siku, tukiwa na wafanyakazi Kenya.")),
 (L("A founding team that knows the game", "Une équipe fondatrice qui connaît le jeu", "Timu waanzilishi wanaojua mchezo"),
  L("A sports lawyer, coaches, a financial advisor and a sports technology specialist.", "Un avocat du sport, des entraîneurs, un conseiller financier et un spécialiste des technologies du sport.", "Mwanasheria wa michezo, makocha, mshauri wa fedha na mtaalamu wa teknolojia ya michezo.")),
 (L("Work you can open today", "Un travail visible dès aujourd'hui", "Kazi unayoweza kuifungua leo"),
  L("Live CV Desks, a MatchIQ match library and our Tournament Desk for the U-17 World Cup.", "Des Bureaux CV en ligne, une bibliothèque MatchIQ et notre Desk Tournoi pour la Coupe du monde U-17.", "Madawati ya CV yaliyo hewani, maktaba ya MatchIQ na Dawati letu la Mashindano kwa Kombe la Dunia U-17.")),
 (L("Heard in 120 countries", "Écoutés dans 120 pays", "Tunasikilizwa katika nchi 120"),
  L("Our podcast covers African football in four languages on every major platform.", "Notre podcast couvre le football africain en quatre langues sur toutes les grandes plateformes.", "Podikasti yetu inahusu soka la Afrika kwa lugha nne kwenye majukwaa yote makubwa.")),
]

# ---------------------------------------------------------------- sports technology
TECH = {
 "title": "Afritech Sports | Sports Technology",
 "desc": "INSAIT JOY smart shin guards and Soccerbee GPS tracking for African clubs, academies, schools and federations, set up and staff trained by Afritech Sports.",
 "h1": L("Sports technology: see what your players do, set up and working.",
         "Technologie sportive : voyez ce que font vos joueurs, installée et opérationnelle.",
         "Teknolojia ya michezo: ona wachezaji wako wanachofanya, ikiwa imesimikwa na inafanya kazi."),
 "lead": L("Tracking hardware for clubs, academies, schools and federations. We choose it with you, set it up at your ground and train your staff to read the numbers. New hardware is added here as it comes on board.",
           "Du matériel de suivi pour les clubs, académies, écoles et fédérations. Nous le choisissons avec vous, l'installons sur votre terrain et formons votre staff à lire les chiffres. Les nouveaux équipements sont ajoutés ici au fur et à mesure.",
           "Vifaa vya kufuatilia kwa klabu, akademia, shule na mashirikisho. Tunavichagua pamoja nawe, tunavisimika uwanjani kwako na kuwafunza wafanyakazi wako kusoma takwimu. Vifaa vipya vinaongezwa hapa vinapopatikana."),
 "how_h": L("How we work with you", "Comment nous travaillons avec vous", "Jinsi tunavyofanya kazi nawe"),
 "how": [
  (L("Choose", "Choisir", "Chagua"), L("We match the kit to your squad, age group and budget.", "Nous adaptons l'équipement à votre effectif, à la catégorie d'âge et au budget.", "Tunalinganisha vifaa na kikosi chako, umri wa wachezaji na bajeti.")),
  (L("Set up", "Installer", "Simika"), L("We set it up with you at your own ground.", "Nous l'installons avec vous sur votre terrain.", "Tunavisimika pamoja nawe uwanjani kwako.")),
  (L("Train", "Former", "Funza"), L("Your coaches and analysts learn to read and use the numbers.", "Vos entraîneurs et analystes apprennent à lire et utiliser les chiffres.", "Makocha na wachambuzi wako wanajifunza kusoma na kutumia takwimu.")),
  (L("Support", "Accompagner", "Saidia"), L("We stay with you through the season.", "Nous restons à vos côtés toute la saison.", "Tunabaki nawe msimu mzima.")),
 ],
}
PRODUCTS = [
 {"id": "insait-joy", "img": "insait.jpg",
  "name": "INSAIT JOY Smart Shin Guards",
  "alt": L("INSAIT JOY smart shin guards, sensors, case and app report", "Protège-tibias connectés INSAIT JOY, capteurs, étui et rapport de l'application", "Vilinda-muundi janja vya INSAIT JOY, vihisi, mfuko na ripoti ya programu"),
  "what": L("A small sensor sits in each shin guard and records every run, touch and kick in training and matches. The report is ready on a phone after the session.",
            "Un petit capteur dans chaque protège-tibia enregistre chaque course, touche et frappe à l'entraînement et en match. Le rapport est prêt sur téléphone après la séance.",
            "Kihisi kidogo ndani ya kila kilinda-muundi kinarekodi kila mbio, mguso na teke mazoezini na kwenye mechi. Ripoti iko tayari kwenye simu baada ya kipindi."),
  "sees_h": L("What the coach sees", "Ce que voit l'entraîneur", "Kocha anachoona"),
  "sees": L("Distance and distance per minute · high-speed and sprint distance · high-speed runs and top speed · acceleration and sharp turns · jumps · left and right foot use · kick power",
            "Distance et distance par minute · distance à haute intensité et en sprint · courses rapides et vitesse max · accélération et changements de direction · sauts · usage du pied gauche et droit · puissance de frappe",
            "Umbali na umbali kwa dakika · umbali wa kasi ya juu na wa mbio za kasi · mbio za kasi na kasi ya juu kabisa · kuongeza kasi na kugeuka ghafla · kuruka · matumizi ya mguu wa kushoto na wa kulia · nguvu ya teke"),
  "suits_h": L("Who it suits", "Pour qui", "Inafaa kwa nani"),
  "suits": L("Youth and senior players, academies and schools. Available in Kenya, Tanzania, Uganda and Rwanda, and elsewhere in Africa on request.",
             "Joueurs jeunes et seniors, académies et écoles. Disponible au Kenya, en Tanzanie, en Ouganda et au Rwanda, et ailleurs en Afrique sur demande.",
             "Wachezaji vijana na wakubwa, akademia na shule. Inapatikana Kenya, Tanzania, Uganda na Rwanda, na kwingineko Afrika kwa ombi."),
  # Andrew, 16 Dec 2026: Anwar Suljić's shin guard readings from two of his matches, shown here and on his CV Desk
  # profile (GPS/EPTS tab). Numbers copied from the app screens he shared; the same record is in the CV Desk page.
  "match": {
   "h": L("In a real match: Anwar Suljić, NK Trnje U19", "En match : Anwar Suljić, NK Trnje U19", "Kwenye mechi halisi: Anwar Suljić, NK Trnje U19"),
   "p": L("Anwar, a winger in Croatia's top under-19 league, wears the shin guards in his matches. These are the sensor's own readings from two of them, as the app reports them.",
          "Anwar, ailier dans le premier championnat croate des moins de 19 ans, porte ces protège-tibias en match. Voici les relevés du capteur sur deux de ses matchs, tels que l'application les donne.",
          "Anwar, winga katika ligi kuu ya vijana chini ya miaka 19 ya Croatia, huvaa vilinda-muundi hivi kwenye mechi zake. Hizi ni takwimu za kihisi kutoka mechi zake mbili, kama programu inavyoziripoti."),
   "cols": ["NK Trnje 2-0 NK Osijek · 6.12.2026", "NK Trnje 2-1 NK Lokomotiva · 28.11.2026"],
   "rows": [
    (L("Time recorded by the sensor", "Durée enregistrée par le capteur", "Muda uliorekodiwa na kihisi"), "7:57", "100:14"),
    (L("Distance covered", "Distance parcourue", "Umbali uliotembea"), "79 m", "7,638 m"),
    (L("Distance per minute", "Distance par minute", "Umbali kwa dakika"), "9 m", "76 m"),
    (L("High-speed distance", "Distance à haute intensité", "Umbali wa kasi ya juu"), "0 m", "987 m"),
    (L("Sprint distance", "Distance en sprint", "Umbali wa mbio za kasi"), "0 m", "238 m"),
    (L("High-speed runs", "Courses à haute intensité", "Mbio za kasi ya juu"), "0", "62"),
    (L("Sprints", "Sprints", "Mbio za kasi"), "0", "19"),
    (L("Top speed (km/h)", "Vitesse max (km/h)", "Kasi ya juu kabisa (km/h)"), "14.0", "23.0"),
    (L("Ball touches, left / right foot", "Touches de balle, pied gauche / droit", "Miguso ya mpira, mguu wa kushoto / kulia"), "1 / 4", "106 / 66"),
    (L("Max kicking power (kg)", "Puissance de frappe max (kg)", "Nguvu ya juu ya teke (kg)"), "80", "181"),
   ],
   "note": L("He played the full 90 minutes against Lokomotiva and the first 55 against Osijek. The sensor recorded 7 min 57 s of the Osijek match, so that column covers only part of it.",
             "Il a joué les 90 minutes contre Lokomotiva et les 55 premières contre Osijek. Le capteur a enregistré 7 min 57 s du match contre Osijek : cette colonne n'en couvre donc qu'une partie.",
             "Alicheza dakika zote 90 dhidi ya Lokomotiva na dakika 55 za kwanza dhidi ya Osijek. Kihisi kilirekodi dakika 7 na sekunde 57 za mechi ya Osijek, kwa hiyo safu hiyo inaonyesha sehemu tu ya mechi."),
   "imgs": [("anwar-gps-2026-12-06.webp", L("Anwar Suljić's smart shin guard report, NK Trnje 2-0 NK Osijek, 6 December 2026", "Rapport des protège-tibias connectés d'Anwar Suljić, NK Trnje 2-0 NK Osijek, 6 décembre 2026", "Ripoti ya vilinda-muundi janja ya Anwar Suljić, NK Trnje 2-0 NK Osijek, 6 Desemba 2026")),
            ("anwar-gps-2026-11-28.webp", L("Anwar Suljić's smart shin guard report, NK Trnje 2-1 NK Lokomotiva, 28 November 2026", "Rapport des protège-tibias connectés d'Anwar Suljić, NK Trnje 2-1 NK Lokomotiva, 28 novembre 2026", "Ripoti ya vilinda-muundi janja ya Anwar Suljić, NK Trnje 2-1 NK Lokomotiva, 28 Novemba 2026"))],
   "link": (CVD + "anwar-suljic/#gps", L("See his GPS/EPTS tab on the CV Desk", "Voir son onglet GPS/EPTS sur le Bureau CV", "Tazama kichupo chake cha GPS/EPTS kwenye Dawati la CV")),
   "src": L("Source: GenGee INSAIT JOY app reports from the player's own matches, shared with Afritech Sports with his family's permission.",
            "Source : rapports de l'application GenGee INSAIT JOY sur les matchs du joueur, transmis à Afritech Sports avec l'accord de sa famille.",
            "Chanzo: ripoti za programu ya GenGee INSAIT JOY kutoka mechi za mchezaji mwenyewe, zilizoshirikiwa na Afritech Sports kwa ruhusa ya familia yake.")}},
 {"id": "soccerbee", "img": "soccerbee.jpg",
  "name": "Soccerbee GPS Tracking",
  "alt": L("Soccerbee app screens showing a player's top speed and running scores", "Écrans de l'application Soccerbee : vitesse max et scores de course d'un joueur", "Skrini za programu ya Soccerbee zinazoonyesha kasi ya juu na alama za mbio za mchezaji"),
  "what": L("A GPS pod worn in a light vest tracks each player's running in every session, and the app compares it with players of the same age and level.",
            "Un boîtier GPS porté dans un gilet léger suit la course de chaque joueur à chaque séance, et l'application la compare à celle de joueurs du même âge et niveau.",
            "Kifaa cha GPS kinachovaliwa ndani ya fulana nyepesi kinafuatilia mbio za kila mchezaji kila kipindi, na programu inalinganisha na wachezaji wa umri na kiwango sawa."),
  "sees_h": L("What the coach sees", "Ce que voit l'entraîneur", "Kocha anachoona"),
  "sees": L("Top speed · distance per minute · high-speed running · each player benchmarked against peers",
            "Vitesse max · distance par minute · course à haute intensité · chaque joueur comparé à ses pairs",
            "Kasi ya juu kabisa · umbali kwa dakika · mbio za kasi ya juu · kila mchezaji analinganishwa na wenzake"),
  "suits_h": L("Who it suits", "Pour qui", "Inafaa kwa nani"),
  "suits": L("Built for youth and academy squads, and used by senior teams too.",
             "Conçu pour les équipes de jeunes et les académies, et utilisé aussi par les équipes seniors.",
             "Imetengenezwa kwa vikosi vya vijana na akademia, na pia inatumiwa na timu za wakubwa.")},
]

# ---------------------------------------------------------------- advisory services
ADV = {
 "title": "Afritech Sports | Advisory Services",
 "desc": "Match analysis and MatchIQ, scouting dossiers, the CV Desk, sports legal guidance and training webinars and workshops from Afritech Sports, Nairobi.",
 "h1": L("Advisory services: the evidence and know-how behind every football decision.",
         "Services de conseil : les preuves et le savoir-faire derrière chaque décision football.",
         "Huduma za ushauri: ushahidi na ujuzi nyuma ya kila uamuzi wa soka."),
 "lead": L("Match analysis, scouting dossiers, football CVs, legal guidance and training, delivered by our team in Nairobi for clubs, academies, schools, agents and federations.",
           "Analyse de match, dossiers de recrutement, CV football, conseil juridique et formation, assurés par notre équipe à Nairobi pour les clubs, académies, écoles, agents et fédérations.",
           "Uchambuzi wa mechi, ripoti za uskauti, CV za soka, ushauri wa kisheria na mafunzo, yanayotolewa na timu yetu Nairobi kwa klabu, akademia, shule, mawakala na mashirikisho."),
}
ADV_SECTIONS = [
 {"id": "u19", "tag": L("Latest MatchIQ report", "Dernier rapport MatchIQ", "Ripoti mpya ya MatchIQ", "Relatório MatchIQ mais recente"),
  "h": L("A U19 comeback, read event by event, with video",
         "Une remontée en U19, lue action par action, avec la vidéo",
         "Ushindi wa kutoka nyuma wa U19, umechambuliwa tukio kwa tukio, pamoja na video",
         "Uma virada no Sub-19, lida lance a lance, com vídeo"),
  "p": L("A Croatian U19 league match, November 2026. The home side went a goal down, had 24 final-third entries to the visitors' 58, and won 2-1 from two second-half corners; the visitors had no shot after 49:08. We coded 473 events from the club's own single-camera recording and turned them into a match story you can watch in under 30 seconds. Send us your match and we will do the same for your team.",
         "Un match de championnat croate U19, novembre 2026. L'équipe à domicile a été menée, n'a compté que 24 entrées dans le dernier tiers contre 58 pour les visiteurs, et s'est imposée 2-1 grâce à deux corners en deuxième période ; les visiteurs n'ont plus tiré après 49:08. Nous avons codé 473 actions à partir de l'enregistrement du club, filmé avec une seule caméra, et en avons tiré un récit du match à regarder en moins de 30 secondes. Envoyez-nous votre match et nous ferons la même chose pour votre équipe.",
         "Mechi ya ligi ya U19 ya Croatia, Novemba 2026. Wenyeji walitanguliwa kufungwa, waliingia theluthi ya mwisho mara 24 dhidi ya 58 za wageni, na wakashinda 2-1 kwa kona mbili za kipindi cha pili; wageni hawakupiga shuti lolote baada ya 49:08. Tuliwekea alama matukio 473 kutoka kwenye rekodi ya kamera moja ya klabu na kuyageuza kuwa hadithi ya mechi unayoweza kutazama kwa chini ya sekunde 30. Tutumie mechi yako nasi tutafanya vivyo hivyo kwa timu yako.",
         "Um jogo da liga croata Sub-19, novembro de 2026. O time da casa saiu perdendo, teve 24 entradas no terço final contra 58 dos visitantes e venceu por 2 a 1 com dois escanteios no segundo tempo; os visitantes não finalizaram mais depois dos 49:08. Codificamos 473 lances na gravação do próprio clube, feita com uma única câmera, e transformamos tudo numa história do jogo para assistir em menos de 30 segundos. Envie o seu jogo e faremos o mesmo para o seu time."),
  "video": ("matchiq-u19-comeback-en.mp4", "matchiq-u19-comeback-en.webp", "MatchIQ match story: a Croatian U19 league comeback, 2-1, November 2026"),
  "credit": L("Footage: the club's own Pixellot recording, shared for match analysis. Club names left out.",
              "Images : enregistrement Pixellot du club, partagé pour l'analyse du match. Noms des clubs omis.",
              "Video: rekodi ya Pixellot ya klabu, iliyoshirikiwa kwa uchambuzi wa mechi. Majina ya klabu hayajatajwa.",
              "Imagens: gravação Pixellot do próprio clube, compartilhada para a análise da partida. Nomes dos clubes omitidos."),
  "link": None,
  "topic": L("a MatchIQ report with video like the U19 match", "un rapport MatchIQ avec vidéo comme celui du match U19", "ripoti ya MatchIQ yenye video kama ya mechi ya U19", "um relatório MatchIQ com vídeo como o do jogo Sub-19")},
 {"id": "final", "tag": L("MatchIQ report · World Cup final", "Rapport MatchIQ · finale de Coupe du monde", "Ripoti ya MatchIQ · fainali ya Kombe la Dunia", "Relatório MatchIQ · final de Copa do Mundo"),
  "h": L("Africa's first U-17 Women's World Cup title: our full read of the final", "Premier titre de l'Afrique en Coupe du monde féminine U-17 : notre analyse complète de la finale", "Taji la kwanza la Afrika katika Kombe la Dunia la Wanawake U-17: uchambuzi wetu kamili wa fainali"),
  "p": L("Nigeria beat Japan 2-1 in the FIFA U-17 Women's World Cup final in Rabat on 7 November 2026. Our MatchIQ dashboard shows how all three goals were made, where each team's game worked and where it broke down, player radars for both squads, and five dated next steps for the teams and federations. Built from 16 named sources, it opens on any phone and keeps working with no signal. Coaches, federations and clubs can have the same report on their own matches.",
         "Le Nigeria a battu le Japon 2-1 en finale de la Coupe du monde féminine U-17 de la FIFA à Rabat, le 7 novembre 2026. Notre tableau de bord MatchIQ montre comment les trois buts ont été construits, ce qui a fonctionné et ce qui a cédé dans le jeu de chaque équipe, les radars des joueuses des deux effectifs et cinq prochaines étapes datées pour les équipes et les fédérations. Fondé sur 16 sources citées, il s'ouvre sur n'importe quel téléphone et fonctionne même sans réseau. Entraîneurs, fédérations et clubs peuvent obtenir le même rapport sur leurs propres matchs.",
         "Nigeria iliifunga Japan 2-1 katika fainali ya Kombe la Dunia la Wanawake la FIFA U-17 mjini Rabat tarehe 7 Novemba 2026. Dashibodi yetu ya MatchIQ inaonyesha jinsi mabao yote matatu yalivyopatikana, mahali mchezo wa kila timu ulipofanya kazi na ulipovunjika, rada za wachezaji wa vikosi vyote viwili, na hatua tano zenye tarehe kwa timu na mashirikisho. Imejengwa kwa vyanzo 16 vilivyotajwa, inafunguka kwenye simu yoyote na inafanya kazi hata bila mtandao. Makocha, mashirikisho na klabu wanaweza kupata ripoti kama hii kwa mechi zao."),
  "img": ("final.jpg", "Afritech MatchIQ dashboard: Japan 1-2 Nigeria, FIFA U-17 Women's World Cup final, 7 November 2026"),
  "link": (MIQ + "matches/2026-11-07-japan-nigeria-u17w-final/", L("Open the final report", "Ouvrir le rapport de la finale", "Fungua ripoti ya fainali")),
  "topic": L("a MatchIQ report like the Japan v Nigeria final", "un rapport MatchIQ comme celui de la finale Japon-Nigeria", "ripoti ya MatchIQ kama ya fainali ya Japan na Nigeria")},
 {"id": "pitch3d", "tag": L("MatchIQ · 3D pitch analyses", "MatchIQ · analyses 3D sur terrain", "MatchIQ · uchambuzi wa uwanja wa 3D", "MatchIQ · análises 3D em campo"),
  "h": L("South Africa 2-2 Kenya, every passage on a 3D pitch",
         "Afrique du Sud 2-2 Kenya, chaque séquence sur un terrain 3D",
         "Afrika Kusini 2-2 Kenya, kila mfululizo kwenye uwanja wa 3D",
         "África do Sul 2-2 Quênia, cada lance num campo 3D"),
  "p": L("AFCON 2027 qualifier, 13 November 2026, Orlando Stadium, Johannesburg. We tagged ten passages from both halves, all four goals among them: 39 events placed by eye from the broadcast to within about 5 m. Turn the pitch, pause on any frame and click a pass to see its distance, the threat it added and the pressure on the ball, with coaching notes read aloud in four languages. The list below shows every match we have rebuilt this way. Send us your match recording and we will do the same for your team.",
         "Éliminatoires de la CAN 2027, 13 novembre 2026, Orlando Stadium, Johannesburg. Nous avons marqué dix séquences des deux périodes, dont les quatre buts : 39 actions placées à l'œil d'après la diffusion, à environ 5 m près. Faites tourner le terrain, arrêtez-vous sur n'importe quelle image et cliquez sur une passe pour voir sa distance, la menace créée et la pression sur le porteur, avec des notes de coaching lues à voix haute en quatre langues. La liste ci-dessous montre chaque match reconstitué de cette façon. Envoyez-nous l'enregistrement de votre match et nous ferons de même pour votre équipe.",
         "Mechi ya kufuzu AFCON 2027, 13 Novemba 2026, Uwanja wa Orlando, Johannesburg. Tuliweka alama mifululizo kumi kutoka vipindi vyote viwili, mabao yote manne yakiwemo: matukio 39 yaliyowekwa kwa macho kutoka matangazo kwa usahihi wa takriban mita 5. Zungusha uwanja, simama kwenye fremu yoyote na ubofye pasi kuona umbali wake, hatari iliyoongeza na shinikizo kwa mwenye mpira, pamoja na maelezo ya ukocha yanayosomwa kwa sauti kwa lugha nne. Orodha hapa chini inaonyesha kila mechi tuliyojenga upya hivi. Tutumie video ya mechi yako nasi tutafanya vivyo hivyo kwa timu yako.",
         "Eliminatórias da Copa Africana 2027, 13 de novembro de 2026, Estádio Orlando, Joanesburgo. Marcamos dez lances dos dois tempos, entre eles os quatro gols: 39 ações posicionadas a olho a partir da transmissão, com precisão de cerca de 5 m. Gire o campo, pare em qualquer quadro e clique num passe para ver a distância, a ameaça criada e a pressão na bola, com notas de treino lidas em voz alta em quatro idiomas. A lista abaixo mostra cada partida reconstruída desta forma. Envie a gravação da sua partida e faremos o mesmo para o seu time."),
  "img": ("pitch3d-south-africa-kenya.webp", "MatchIQ 3D pitch analysis by Afritech Sports: South Africa 2-2 Kenya, AFCON 2027 qualifier, 13 November 2026, Kenya's equaliser on the 3D pitch"),
  "feed": (MIQ + "3d/index.json", MIQ + "3d/", L("All 3D pitch analyses", "Toutes les analyses 3D", "Uchambuzi wote wa uwanja wa 3D", "Todas as análises 3D")),
  "link": (MIQ + "matches/2026-11-13-south-africa-kenya-afcon-q/", L("Open South Africa 2-2 Kenya in 3D", "Ouvrir Afrique du Sud 2-2 Kenya en 3D", "Fungua Afrika Kusini 2-2 Kenya kwa 3D", "Abrir África do Sul 2-2 Quênia em 3D")),
  "topic": L("a 3D pitch analysis of my match", "une analyse 3D sur terrain de mon match", "uchambuzi wa uwanja wa 3D wa mechi yangu", "uma análise 3D em campo da minha partida")},
 {"id": "analytics", "tag": L("Analytics", "Analyse", "Uchambuzi"),
  "h": L("Match analysis and MatchIQ", "Analyse de match et MatchIQ", "Uchambuzi wa mechi na MatchIQ"),
  "p": L("Pre-match briefs, post-match reports and interactive match dashboards that work on a phone with no signal. We also tag your match video: our Nairobi analysts log every pass, shot and duel so your coaches and scouts get the numbers.",
         "Briefings d'avant-match, rapports d'après-match et tableaux de bord interactifs qui fonctionnent sur téléphone, même sans réseau. Nous annotons aussi vos vidéos : nos analystes à Nairobi relèvent chaque passe, tir et duel pour que vos entraîneurs et recruteurs aient les chiffres.",
         "Muhtasari kabla ya mechi, ripoti baada ya mechi na dashibodi shirikishi zinazofanya kazi kwenye simu hata bila mtandao. Pia tunawekea alama video za mechi zako: wachambuzi wetu wa Nairobi wanarekodi kila pasi, shuti na pambano ili makocha na maskauti wapate takwimu."),
  "img": ("analysis.jpg", "South Africa 2-2 Kenya match analysis by Afritech Sports, 13 November 2026"),
  "link": (MIQ, L("Open the MatchIQ library", "Ouvrir la bibliothèque MatchIQ", "Fungua maktaba ya MatchIQ")),
  "topic": L("match analysis or MatchIQ", "l'analyse de match ou MatchIQ", "uchambuzi wa mechi au MatchIQ")},
 {"id": "scouting", "tag": L("Scouting", "Recrutement", "Uskauti"),
  "h": L("Scouting dossiers", "Dossiers de recrutement", "Ripoti za uskauti"),
  "p": L("A full file on one player: ratings, strengths, video evidence, comparison with players in the same position and a clear verdict a club or agent can act on.",
         "Un dossier complet sur un joueur : notes, points forts, preuves vidéo, comparaison avec des joueurs au même poste et un avis clair sur lequel un club ou un agent peut agir.",
         "Faili kamili ya mchezaji mmoja: alama, uwezo, ushahidi wa video, ulinganisho na wachezaji wa nafasi hiyo hiyo na uamuzi wa wazi ambao klabu au wakala anaweza kuufanyia kazi."),
  "link": None, "topic": L("a scouting dossier", "un dossier de recrutement", "ripoti ya uskauti")},
 {"id": "cv", "tag": L("CV Desk", "Bureau CV", "Dawati la CV"),
  "h": L("Football CVs for players, coaches, scouts and analysts (resumes in the US)", "CV football pour joueurs, entraîneurs, recruteurs et analystes", "CV za soka kwa wachezaji, makocha, maskauti na wachambuzi"),
  "p": L("Fill in a short form on your phone. We review it and build your CV to our standard before anything is shared. Parents fill in the form for players under 18.",
         "Remplissez un court formulaire sur votre téléphone. Nous le relisons et réalisons votre CV selon notre standard avant tout partage. Les parents remplissent le formulaire pour les joueurs de moins de 18 ans.",
         "Jaza fomu fupi kwenye simu yako. Tunaipitia na kuandaa CV yako kwa kiwango chetu kabla ya kushirikishwa popote. Wazazi wanajaza fomu kwa wachezaji walio chini ya miaka 18."),
  "img": ("cvform.jpg", "Afritech Sports player scouting and career profile form on a phone"),
  "link": (CVD, L("Open the CV Desk", "Ouvrir le Bureau CV", "Fungua Dawati la CV")),
  "topic": L("a football CV", "un CV football", "CV ya soka")},
 {"id": "legal", "tag": L("Legal", "Juridique", "Sheria"),
  "h": L("Contracts, registration and transfer guidance", "Contrats, enregistrement et transferts", "Mikataba, usajili na uhamisho"),
  "p": L("Guidance from our sports lawyer on player contracts, registration and transfers, including how clubs that trained a player claim FIFA training rewards.",
         "Les conseils de notre avocat du sport sur les contrats, l'enregistrement et les transferts, y compris la façon dont les clubs formateurs réclament les indemnités de formation de la FIFA.",
         "Ushauri kutoka kwa mwanasheria wetu wa michezo kuhusu mikataba ya wachezaji, usajili na uhamisho, ikiwemo jinsi klabu zilizomfunza mchezaji zinavyodai fidia ya mafunzo ya FIFA."),
  "link": None, "topic": L("legal guidance", "un conseil juridique", "ushauri wa kisheria")},
 {"id": "education", "tag": L("Education", "Formation", "Elimu"),
  "h": L("Webinars, workshops and conference meetings", "Webinaires, ateliers et conférences", "Semina, warsha na mikutano"),
  "p": L("Free webinars and hands-on workshops for coaches, analysts, scouts and club leaders across sub-Saharan Africa, in the men's and women's game. Run with FootLab (Morocco), our video analysis partner.",
         "Webinaires gratuits et ateliers pratiques pour entraîneurs, analystes, recruteurs et dirigeants de clubs d'Afrique subsaharienne, football masculin et féminin. Organisés avec FootLab (Maroc), notre partenaire en analyse vidéo.",
         "Semina za bure na warsha za vitendo kwa makocha, wachambuzi, maskauti na viongozi wa klabu kote Afrika kusini mwa Sahara, kwa soka la wanaume na wanawake. Zinaendeshwa pamoja na FootLab (Morocco), mshirika wetu wa uchambuzi wa video."),
  "img": ("webinar.jpg", "From Footage to Insight Part 2, Afritech Sports and FootLab live workshop, 16 November 2026"),
  "link": None, "topic": L("training, webinars or workshops", "la formation, les webinaires ou les ateliers", "mafunzo, semina au warsha")},
]
# Workshops and webinars. "on" is the ISO date: the build sorts by it, newest first (upcoming on top). "until" is the last day of a run of classes.
EVENTS = [
 {"on": "2026-11-02", "date": L("2 November 2026", "2 novembre 2026", "2 Novemba 2026"), "kind": L("Webinar · Part 1", "Webinaire · Partie 1", "Semina · Sehemu ya 1"),
  "h": "From Footage to Insight", "with": "Afritech Sports × FootLab",
  "p": L("Video analysis for African football: why match video matters, how tracking data and video build a player's record, and how FootLab tags a match.",
         "L'analyse vidéo pour le football africain : pourquoi la vidéo compte, comment les données de suivi et la vidéo construisent le dossier d'un joueur, et comment FootLab annote un match.",
         "Uchambuzi wa video kwa soka la Afrika: kwa nini video ya mechi ni muhimu, jinsi data za ufuatiliaji na video zinavyojenga kumbukumbu ya mchezaji, na jinsi FootLab inavyowekea alama mechi."),
  "status": "past"},
 {"on": "2026-11-16", "date": L("16 November 2026", "16 novembre 2026", "16 Novemba 2026"), "kind": L("Live workshop · Part 2", "Atelier en direct · Partie 2", "Warsha ya moja kwa moja · Sehemu ya 2"),
  "h": "From Footage to Insight, Part 2", "with": "Afritech Sports × FootLab",
  "p": L("How clubs that train players get paid when those players move (FIFA training rewards), a live tagging session on a real Kenyan match, and a preview of the FootLab platform.",
         "Comment les clubs formateurs sont rémunérés quand leurs joueurs sont transférés (indemnités de formation de la FIFA), une séance d'annotation en direct sur un vrai match kényan et un aperçu de la plateforme FootLab.",
         "Jinsi klabu zinazofunza wachezaji zinavyolipwa wachezaji hao wanapohama (fidia ya mafunzo ya FIFA), kipindi cha kuwekea alama mechi halisi ya Kenya moja kwa moja, na muhtasari wa jukwaa la FootLab."),
  "videos": [
   ("fifa-ghana-training-rewards.mp4",
    L("Story shown in the webinar: Ghana, Tamale Zaytuna FC, a grassroots club paid for training (1:39)",
      "Histoire présentée au webinaire : Ghana, Tamale Zaytuna FC, un club de base payé pour la formation (1:39)",
      "Hadithi iliyoonyeshwa kwenye semina: Ghana, Tamale Zaytuna FC, klabu ya mashinani iliyolipwa kwa mafunzo (1:39)",
      "História mostrada no webinar: Gana, Tamale Zaytuna FC, um clube de base pago pela formação (1:39)")),
   ("fifa-sarcelles-training-rewards.mp4",
    L("Story shown in the webinar: France, AAS Sarcelles, money the club didn't know it was owed (2:34)",
      "Histoire présentée au webinaire : France, AAS Sarcelles, un argent que le club ignorait (2:34)",
      "Hadithi iliyoonyeshwa kwenye semina: Ufaransa, AAS Sarcelles, pesa ambazo klabu haikujua inadaiwa (2:34)",
      "História mostrada no webinar: França, AAS Sarcelles, dinheiro que o clube não sabia que tinha a receber (2:34)")),
  ],
  "status": "past"},
 {"on": "2027-01-11", "until": "2027-03-01", "course": True,
  "date": L("Monday 11 January 2027", "Lundi 11 janvier 2027", "Jumatatu tarehe 11 Januari 2027", "Segunda-feira, 11 de janeiro de 2027"),
  "kind": L("Online course", "Formation en ligne", "Kozi ya mtandaoni", "Curso online"),
  "h": L("From Footage to Analyst", "De la vidéo à l'analyste", "Kutoka Video Hadi Mchambuzi", "Do vídeo ao analista"), "with": "Afritech Sports × FootLab",
  "p": L("Eight Mondays live online, 8 pm Nairobi time, from match film to a coaching report. Registration closes on Monday 4 January 2027.",
         "Huit lundis en direct, en ligne, à 20 h heure de Nairobi : du film de match au rapport pour le staff. Clôture des inscriptions le lundi 4 janvier 2027.",
         "Jumatatu nane moja kwa moja mtandaoni, saa 2 usiku kwa saa za Nairobi, kutoka video ya mechi hadi ripoti ya kocha. Usajili unafungwa Jumatatu tarehe 4 Januari 2027.",
         "Oito segundas-feiras ao vivo, online, às 20h no horário de Nairóbi: do vídeo do jogo ao relatório para o treinador. Inscrições até segunda-feira, 4 de janeiro de 2027."),
  "status": "next"},
]
PAST = L("Held", "Terminé", "Ilifanyika")
VCRED = L("Video: FIFA.", "Vidéo : FIFA.", "Video: FIFA.", "Vídeo: FIFA.")
NEXT = L("Coming up", "À venir", "Inakuja")
CONF = L("Conference talks and meetings are listed here as they are confirmed.",
         "Les conférences et rencontres sont ajoutées ici dès qu'elles sont confirmées.",
         "Mihadhara ya makongamano na mikutano inaorodheshwa hapa inapothibitishwa.")

# ---------------------------------------------------------------- innovation
INN = {
 "title": "Afritech Sports | Innovation",
 "desc": "From Footage to Analyst: an online video analysis course by Afritech Sports and FootLab, starting January 2027. Plus the Afritech Sports Tournament Desk for Africa at the FIFA U-17 World Cup 2026, our league desk for Croatia's 1. HNL Juniori, and the Deep Dive Into Soccer - Football - Futbol podcast.",
 "h1": L("Innovation: what we build and run ourselves.",
         "Innovation : ce que nous créons et faisons vivre nous-mêmes.",
         "Ubunifu: tunachojenga na kuendesha wenyewe."),
 "lead": L("Projects that put African football and its players in front of the people who make decisions.",
           "Des projets qui mettent le football africain et ses joueurs sous les yeux de ceux qui décident.",
           "Miradi inayoweka soka la Afrika na wachezaji wake mbele ya watu wanaofanya maamuzi."),
 "desk_tag": L("Tournament Desk", "Desk Tournoi", "Dawati la Mashindano"),
 "desk_h": L("Africa at the FIFA U-17 World Cup, Qatar 2026", "L'Afrique à la Coupe du monde U-17 de la FIFA, Qatar 2026", "Afrika kwenye Kombe la Dunia la FIFA U-17, Qatar 2026"),
 "desk_p": L("From 19 November to 13 December 2026 our Tournament Desk followed Africa's ten nations at the U-17 World Cup in Qatar match by match, tagging key moments and scoring players to find the standout talents of the tournament. Eight of the ten reached the round of 32, and Senegal won bronze, their first medal at a U-17 World Cup. The desk stays open as the record of Africa's tournament.",
             "Du 19 novembre au 13 décembre 2026, notre Desk Tournoi a suivi les dix nations africaines de la Coupe du monde U-17 au Qatar match après match, en annotant les moments clés et en notant les joueurs pour repérer les talents du tournoi. Huit des dix ont atteint les seizièmes de finale, et le Sénégal a pris le bronze, sa première médaille en Coupe du monde U-17. Le desk reste ouvert comme la mémoire du tournoi de l'Afrique.",
             "Kuanzia 19 Novemba hadi 13 Desemba 2026, Dawati letu la Mashindano lilifuatilia mataifa kumi ya Afrika kwenye Kombe la Dunia U-17 nchini Qatar mechi kwa mechi, likiwekea alama matukio muhimu na kuwapa wachezaji alama ili kupata vipaji bora vya mashindano. Manane kati ya kumi yalifika hatua ya 32 bora, na Senegal ilitwaa medali ya shaba, medali yao ya kwanza katika Kombe la Dunia U-17. Dawati linabaki wazi kama kumbukumbu ya mashindano ya Afrika.",
             "De 19 de novembro a 13 de dezembro de 2026, nossa Central do Torneio acompanhou as dez seleções africanas na Copa do Mundo Sub-17 no Catar jogo a jogo, marcando os lances decisivos e dando notas aos jogadores para encontrar os destaques do torneio. Oito das dez chegaram à fase de 32, e o Senegal ficou com o bronze, sua primeira medalha em uma Copa do Mundo Sub-17. A central continua aberta como o registro do torneio da África."),
 "jun_tag": L("League desk", "Desk championnat", "Dawati la ligi", "Central de liga"),
 "jun_h": L("1. HNL Juniori 2026/27: Croatia's top under-19 league", "1. HNL Juniori 2026/27 : le meilleur championnat U-19 de Croatie", "1. HNL Juniori 2026/27: ligi kuu ya Croatia ya chini ya miaka 19", "1. HNL Juniori 2026/27: a principal liga sub-19 da Croácia"),
 "jun_p": L("Our league desk follows all 16 clubs, counted from the official match reports: the table, every result, goals and minutes for every player, the league leaders and a page for each club. Counted to 13 December 2026: 109 matches and 357 goals. Sixteen of Croatia's 22 players at the U-17 World Cup play in this league, and the desk sets their league numbers beside their tournament numbers. Any league can commission a desk like this.",
            "Notre desk championnat suit les 16 clubs à partir des feuilles de match officielles : le classement, chaque résultat, les buts et les minutes de chaque joueur, les meilleurs du championnat et une page par club. Compté jusqu'au 13 décembre 2026 : 109 matchs et 357 buts. Seize des 22 joueurs croates de la Coupe du monde U-17 jouent dans ce championnat, et le desk place leurs chiffres en championnat à côté de leurs chiffres en tournoi. Tout championnat peut commander un desk comme celui-ci.",
            "Dawati letu la ligi linafuatilia klabu zote 16, kwa takwimu kutoka ripoti rasmi za mechi: msimamo, kila matokeo, mabao na dakika za kila mchezaji, vinara wa ligi na ukurasa kwa kila klabu. Imehesabiwa hadi 13 Desemba 2026: mechi 109 na mabao 357. Wachezaji 16 kati ya 22 wa Croatia kwenye Kombe la Dunia U-17 wanacheza katika ligi hii, na dawati linaweka takwimu zao za ligi kando ya takwimu zao za mashindano. Ligi yoyote inaweza kuagiza dawati kama hili.",
            "Nossa central de liga acompanha os 16 clubes a partir das súmulas oficiais: a classificação, cada resultado, gols e minutos de cada jogador, os líderes da liga e uma página para cada clube. Contado até 13 de dezembro de 2026: 109 jogos e 357 gols. Dezesseis dos 22 jogadores da Croácia na Copa do Mundo Sub-17 jogam nesta liga, e a central coloca os números deles na liga ao lado dos números no torneio. Qualquer liga pode encomendar uma central como esta."),
 "jun_open": L("Open the Juniori desk", "Ouvrir le desk Juniori", "Fungua dawati la Juniori", "Abrir a central da Juniori"),
 "jun_topic": L("the Juniori league desk", "le desk championnat Juniori", "dawati la ligi la Juniori", "a central de liga da Juniori"),
 "desk_open": L("Open the Tournament Desk", "Ouvrir le Desk Tournoi", "Fungua Dawati la Mashindano"),
 "desk_icc": L("Open the Intercontinental Cup desk", "Ouvrir le desk de la Coupe intercontinentale", "Fungua dawati la Kombe la Intercontinental", "Abrir a central da Copa Intercontinental"),
 "desk_comm": L("Commission a desk for your tournament", "Commandez un desk pour votre tournoi", "Agiza dawati kwa mashindano yako", "Contrate uma central para o seu torneio"),
 "desk_topic": L("the U-17 World Cup Tournament Desk", "le Desk Tournoi de la Coupe du monde U-17", "Dawati la Mashindano la Kombe la Dunia U-17"),
 "app_tag": L("Tournament app", "Application tournoi", "Programu ya mashindano", "Aplicativo do torneio"),
 "app_h": L("Your tournament in the Afritech Sports app", "Votre tournoi dans l'application Afritech Sports", "Mashindano yako kwenye programu ya Afritech Sports", "Seu torneio no aplicativo Afritech Sports"),
 "app_p": L("For organisers of any tournament, from grassroots to senior: live scores, fixtures, tables, goal alerts and an official record for every player, on iPhone, Android and the web. Scouts follow free, and the cost is added to each team's entry fee. Players under 18 appear to the public by initials and shirt number only.",
            "Pour les organisateurs de tout tournoi, des jeunes aux seniors : scores en direct, calendrier, classements, alertes de buts et une fiche officielle pour chaque joueur, sur iPhone, Android et le web. Les recruteurs suivent gratuitement, et le coût s'ajoute aux frais d'inscription de chaque équipe. Les joueurs de moins de 18 ans n'apparaissent au public que par leurs initiales et leur numéro de maillot.",
            "Kwa waandaaji wa mashindano yoyote, kuanzia soka la mashinani hadi la wakubwa: matokeo ya moja kwa moja, ratiba, misimamo, arifa za mabao na rekodi rasmi ya kila mchezaji, kwenye iPhone, Android na mtandaoni. Skauti hufuatilia bure, na gharama huongezwa kwenye ada ya usajili ya kila timu. Wachezaji walio chini ya miaka 18 huonekana kwa umma kwa herufi za kwanza za majina na namba ya jezi pekee.",
            "Para organizadores de qualquer torneio, da base ao profissional: placar ao vivo, tabela de jogos, classificação, alertas de gol e um registro oficial de cada jogador, no iPhone, no Android e na web. Olheiros acompanham de graça, e o custo entra na taxa de inscrição de cada equipe. Jogadores menores de 18 anos aparecem ao público só com as iniciais e o número da camisa."),
 "app_email": L("Email", "E-mail", "Barua pepe", "E-mail"),
 "app_demo": L("See the app demo", "Voir la démo de l'application", "Tazama onyesho la programu", "Ver a demonstração do aplicativo"),
 "app_contact": L("Commission your tournament app: WhatsApp or call +254 723 859 787, or email andrewrukidi@gmail.com.",
                  "Commandez l'application de votre tournoi : écrivez-nous sur WhatsApp ou appelez le +254 723 859 787, ou envoyez un e-mail à andrewrukidi@gmail.com.",
                  "Agiza programu ya mashindano yako: WhatsApp au piga simu +254 723 859 787, au tuma barua pepe kwa andrewrukidi@gmail.com.",
                  "Contrate o aplicativo do seu torneio: chame no WhatsApp ou ligue para +254 723 859 787, ou mande um e-mail para andrewrukidi@gmail.com."),
 "pod_tag": L("Podcast", "Podcast", "Podikasti"),
 "pod_h": "Deep Dive Into Soccer - Football - Futbol",
 "pod_p": L("Our podcast takes apart African football in four languages, on every major platform. It is heard in 120 countries and passed 5,000 streams and downloads in March 2026.",
            "Notre podcast décortique le football africain en quatre langues, sur toutes les grandes plateformes. Il est écouté dans 120 pays et a dépassé 5 000 écoutes et téléchargements en mars 2026.",
            "Podikasti yetu inachambua soka la Afrika kwa lugha nne, kwenye majukwaa yote makubwa. Inasikilizwa katika nchi 120 na ilipita usikilizaji na upakuaji 5,000 Machi 2026."),
 "pod_topic": L("the podcast", "le podcast", "podikasti"),
}

# ---------------------------------------------------------------- course (Andrew, 2 Dec 2026)
# From Footage to Analyst, with FootLab (Oualid and Moncef Bakkali). Source: Andrew's email of 1 Dec 2026 to FootLab
# and its prototype PDF. Fee, closing date, exact start date and software name are NOT agreed yet (FootLab call 3 Dec 2026):
# keep "confirmed soon" until they are, and never show placeholder numbers.
COURSE = {
 "kick": L("Online video analysis course · with FootLab, Morocco",
           "Formation en ligne à l'analyse vidéo · avec FootLab (Maroc)",
           "Kozi ya mtandaoni ya uchambuzi wa video · pamoja na FootLab, Moroko",
           "Curso online de análise de vídeo · com a FootLab (Marrocos)"),
 "h": L("From Footage to Analyst", "De la vidéo à l'analyste", "Kutoka Video Hadi Mchambuzi", "Do vídeo ao analista"),
 "who": L("For data analysts across Africa, and coaches who have just finished CAF C or CAF D.",
          "Pour les analystes de données de toute l'Afrique et les entraîneurs qui viennent de terminer leur licence CAF C ou CAF D.",
          "Kwa wachambuzi wa data barani Afrika na makocha waliomaliza mafunzo ya CAF C au CAF D hivi karibuni.",
          "Para analistas de dados de toda a África e para treinadores que acabaram de concluir a licença CAF C ou CAF D."),
 "mods_h": L("Six modules", "Six modules", "Moduli sita", "Seis módulos"),
 "mods": [
  L("Reading the game", "Lire le jeu", "Kusoma mchezo", "Leitura de jogo"),
  L("Filming a usable match with a phone", "Filmer un match exploitable avec un téléphone", "Kurekodi kwa simu mechi inayofaa kuchambuliwa", "Gravar com o celular uma partida que sirva para análise"),
  L("The tagging software, hands-on", "Prise en main du logiciel de tagging", "Programu ya kuweka alama kwenye video, kwa vitendo", "O software de codificação de lances, na prática"),
  L("Players, shapes and the press", "Joueurs, organisation collective et pressing", "Wachezaji, mpangilio wa timu na presha", "Jogadores, estrutura da equipe e pressão"),
  L("Turning clips into a coaching report", "Des séquences vidéo au rapport pour l'entraîneur", "Kugeuza vipande vya video kuwa ripoti kwa kocha", "Dos lances ao relatório para o treinador"),
  L("Final project on a full African league match", "Projet final sur un match complet d'un championnat africain", "Mradi wa mwisho: mechi nzima ya ligi ya Kiafrika", "Projeto final sobre uma partida completa de uma liga africana"),
 ],
 "next": L("After the eight weeks, an advanced stage in player analysis and scouting.",
           "Après les huit semaines, un niveau avancé en analyse des joueurs et en recrutement.",
           "Baada ya wiki nane, inafuata ngazi ya juu ya uchambuzi wa wachezaji na uskauti.",
           "Depois das oito semanas, vem uma etapa avançada de análise de jogadores e scouting."),
 "facts": [L("8 weeks", "8 semaines", "Wiki 8", "8 semanas"),
           L("Online", "En ligne", "Mtandaoni", "Online"),
           L("Evenings", "En soirée", "Jioni", "À noite"),
           L("January 2027", "Janvier 2027", "Januari 2027", "Janeiro de 2027")],
 "soon": L("Fee and start date confirmed soon", "Tarif et date de début confirmés prochainement", "Ada na tarehe ya kuanza zitathibitishwa hivi karibuni", "Valor e data de início serão confirmados em breve"),
 "cta": L("Register your interest on WhatsApp", "Manifestez votre intérêt sur WhatsApp", "Tujulishe nia yako kupitia WhatsApp", "Registre seu interesse pelo WhatsApp"),
 "topic": L("From Footage to Analyst course", "la formation «\u00a0De la vidéo à l'analyste\u00a0»", "kozi ya Kutoka Video Hadi Mchambuzi", "o curso “Do vídeo ao analista”"),
}

# ---------------------------------------------------------------- news (shows on the home page for 7 days, and on its pillar page)
# PODCAST_LAST: newest Deep Dive Into Soccer episode already in NEWS (daily sync compares Spotify "newest" against this)
PODCAST_LAST = {"date": "2026-12-29", "en": "How Expected Goals Replaced Traditional Scouting", "id": "1XZiGHs1f7WI7yB1QXnyqC"}

# Newest first is done by the build (now.newest_first), never by the typed order. "pin": an item stays on top until that day
# (first day it is no longer pinned), then takes its place by date. "go": its own link text.
NEWS = [
 {"date": "2026-12-30", "pillar": "advisory", "href": "advisory/#films",
  "go": L("Watch now →", "Regarder →", "Tazama sasa →", "Assistir →"),
  "h": L("New film: how AS FAR scored three against Mamelodi Sundowns to win the CAF Women's Champions League",
         "Nouveau film : comment l'AS FAR a marqué trois buts à Mamelodi Sundowns pour gagner la Ligue des champions féminine de la CAF",
         'Filamu mpya: jinsi AS FAR ilivyofunga mabao matatu dhidi ya Mamelodi Sundowns na kutwaa Ligi ya Mabingwa ya CAF ya Wanawake',
         'Novo filme: como o AS FAR fez três gols no Mamelodi Sundowns e ganhou a Liga dos Campeões Feminina da CAF'),
  "p": L('AS FAR won the final 3-1 on 15 November 2026, and all three of their goals began the same way: Sundowns lost the ball. The shots came 1.7, 9 and 11 seconds later. Sundowns had levelled two minutes after going behind, when the shooter was left with about one second on the ball. The six-minute film shows all four goals at match speed, slows them down to mark what matters, and ends each AS FAR goal with a fix and a drill for the training pitch. Narrated in English. Got a match you want explained goal by goal? Message us on WhatsApp.',
         "L'AS FAR a remporté la finale 3-1 le 15 novembre 2026, et ses trois buts ont commencé de la même façon : Sundowns a perdu le ballon. Les tirs sont partis 1,7, 9 et 11 secondes plus tard. Sundowns avait égalisé deux minutes après l'ouverture du score, quand la tireuse avait eu environ une seconde avec le ballon. Le film de six minutes montre les quatre buts à vitesse réelle, les ralentit pour marquer l'essentiel, puis termine chaque but de l'AS FAR par une correction et un exercice pour l'entraînement. Commentaire en anglais. Vous voulez qu'on vous explique un match but par but ? Écrivez-nous sur WhatsApp.",
         'AS FAR ilishinda fainali 3-1 tarehe 15 Novemba 2026, na mabao yake yote matatu yalianza kwa njia ile ile: Sundowns ilipoteza mpira. Mashuti yalipigwa sekunde 1.7, 9 na 11 baadaye. Sundowns ilikuwa imesawazisha dakika mbili baada ya kufungwa, pale mpigaji alipopata takriban sekunde moja akiwa na mpira. Filamu ya dakika sita inaonyesha mabao yote manne kwa kasi ya mechi, inayapunguza kasi ili kuonyesha yaliyo muhimu, kisha inamalizia kila bao la AS FAR kwa marekebisho na zoezi la uwanjani. Maelezo ni kwa Kiingereza. Una mechi unayotaka ielezwe bao kwa bao? Tuandikie kwenye WhatsApp.',
         'O AS FAR venceu a final por 3-1 em 15 de novembro de 2026, e os três gols começaram do mesmo jeito: o Sundowns perdeu a bola. As finalizações vieram 1,7, 9 e 11 segundos depois. O Sundowns havia empatado dois minutos depois de sofrer o primeiro gol, quando a finalizadora teve cerca de um segundo com a bola. O filme de seis minutos mostra os quatro gols em velocidade real, desacelera os lances para marcar o que importa e termina cada gol do AS FAR com uma correção e um exercício para o treino. Narração em inglês. Quer um jogo explicado gol a gol? Fale com a gente pelo WhatsApp.')},
 {"date": "2026-12-30", "pillar": "advisory", "href": "advisory/#matchiq",
  "go": L("Watch now →", "Regarder →", "Tazama sasa →", "Assistir →"),
  "h": L("New MatchIQ film: The data never sleeps",
         "Nouveau film MatchIQ : les données ne dorment jamais",
         "Filamu mpya ya MatchIQ: data hailali kamwe",
         "Novo filme do MatchIQ: os dados nunca dormem"),
  "p": L("Kenya's runs and passes in the 2-2 draw with South Africa on 13 November 2026, then how Nigeria linked their play, created danger and took their shots against Iceland at the 2018 World Cup. The film plays in English, French, Kiswahili, Portuguese and Croatian. Clubs can send us their last match on WhatsApp.",
         "Les courses et les passes du Kenya lors du 2-2 contre l'Afrique du Sud, le 13 novembre 2026, puis la façon dont le Nigeria a relié son jeu, créé du danger et tiré au but face à l'Islande à la Coupe du monde 2018. Le film existe en anglais, en français, en kiswahili, en portugais et en croate. Les clubs peuvent nous envoyer leur dernier match sur WhatsApp.",
         "Mbio na pasi za Kenya katika sare ya 2-2 dhidi ya Afrika Kusini tarehe 13 Novemba 2026, kisha jinsi Nigeria ilivyounganisha mchezo wake, ikaleta hatari na kupiga mashuti dhidi ya Iceland kwenye Kombe la Dunia la 2018. Filamu ipo kwa Kiingereza, Kifaransa, Kiswahili, Kireno na Kikroeshia. Klabu zinaweza kututumia mechi yao ya mwisho kwenye WhatsApp.",
         "As infiltrações e os passes do Quênia no empate em 2-2 com a África do Sul, em 13 de novembro de 2026, e depois como a Nigéria conectou o jogo, criou perigo e finalizou contra a Islândia na Copa do Mundo de 2018. O filme está disponível em inglês, francês, suaíli, português e croata. Os clubes podem enviar sua última partida pelo WhatsApp.")},
 {"date": "2026-12-29", "pillar": "innovation", "href": "https://open.spotify.com/episode/1XZiGHs1f7WI7yB1QXnyqC",
  "h": L("New podcast episode: How Expected Goals Replaced Traditional Scouting",
         "Nouvel épisode du podcast : comment les expected goals (xG) ont remplacé le recrutement traditionnel",
         "Kipindi kipya cha podikasti: jinsi mabao yanayotarajiwa (xG) yalivyochukua nafasi ya uskauti wa jadi",
         "Novo episódio do podcast: como os gols esperados (xG) substituíram o scouting tradicional"),
  "p": L("Deep Dive Into Soccer on expected goals and the change they brought to scouting. 40 minutes, in English.",
         "Deep Dive Into Soccer sur les expected goals et le changement qu'ils ont apporté au recrutement. 40 minutes, en anglais.",
         "Deep Dive Into Soccer kuhusu mabao yanayotarajiwa na mabadiliko yaliyoleta kwenye uskauti. Dakika 40, kwa Kiingereza.",
         "Deep Dive Into Soccer sobre os gols esperados e a mudança que trouxeram ao scouting. 40 minutos, em inglês.")},
 {"date": "2026-12-26", "pillar": "advisory",
  "href": {"en": CVD + "juma-abushiri/", "fr": CVD + "juma-abushiri/fr.html", "sw": CVD + "juma-abushiri/sw.html", "pt": CVD + "juma-abushiri/pt.html"},
  "h": L("Our September report named him: Juma Issa Abushiri, Tanzania under-20 winger, is now on the CV Desk",
         "Notre rapport de septembre l'avait cité : Juma Issa Abushiri, ailier des U20 de Tanzanie, est désormais sur le Bureau CV",
         "Ripoti yetu ya Septemba ilimtaja: Juma Issa Abushiri, winga wa U20 ya Tanzania, sasa yuko kwenye Dawati la CV",
         "Nosso relatório de setembro citou o nome dele: Juma Issa Abushiri, ponta do sub-20 da Tanzânia, agora está na Central de CV"),
  "p": L("Our report of 20 September 2026 named him among Tanzania's scorers and wingers at the under-20 qualifiers. Two days later he scored in the semi-final, straight from a corner. The 18-year-old left-footer plays for Young Africans, was league Player of the Month for October 2025 and Best Young Player for 2025/26, and Palmeiras of Brazil have agreed a trial with his club for early 2027. His player CV and 89-second film are live in English, French, Kiswahili and Brazilian Portuguese; the film is narrated in English. Clubs and agents can message us on WhatsApp.",
         "Notre rapport du 20 septembre 2026 le citait parmi les buteurs et les ailiers de la Tanzanie aux éliminatoires U20. Deux jours plus tard, il marquait en demi-finale, directement sur corner. À 18 ans, ce gaucher joue à Young Africans, a été joueur du mois du championnat en octobre 2025 et meilleur jeune en 2025/26, et Palmeiras, au Brésil, a convenu d'un essai avec son club pour début 2027. Son CV et son film de 89 secondes sont en ligne en anglais, en français, en kiswahili et en portugais du Brésil ; le film est commenté en anglais. Les clubs et les agents peuvent nous écrire sur WhatsApp.",
         "Ripoti yetu ya tarehe 20 Septemba 2026 ilimtaja miongoni mwa wafungaji na mawinga wa Tanzania katika mechi za kufuzu za U20. Siku mbili baadaye alifunga kwenye nusu fainali, moja kwa moja kutoka kwenye kona. Mchezaji huyu wa miaka 18 anayetumia mguu wa kushoto anachezea Young Africans, alikuwa mchezaji bora wa mwezi Oktoba 2025 wa ligi na mchezaji bora chipukizi wa msimu wa 2025/26, na Palmeiras ya Brazil imekubaliana na klabu yake kuhusu majaribio mapema mwaka 2027. CV yake na filamu ya sekunde 89 ziko hewani kwa Kiingereza, Kifaransa, Kiswahili na Kireno cha Brazil; maelezo ya filamu ni kwa Kiingereza. Klabu na mawakala wanaweza kutuandikia kwenye WhatsApp.",
         "Nosso relatório de 20 de setembro de 2026 citou o nome dele entre os goleadores e pontas da Tanzânia nas eliminatórias sub-20. Dois dias depois, ele marcou na semifinal, direto de um escanteio. Aos 18 anos, o canhoto joga no Young Africans, foi o jogador do mês da liga em outubro de 2025 e o melhor jovem de 2025/26, e o Palmeiras acertou com o clube dele um período de testes para o início de 2027. O currículo e o filme de 89 segundos estão no ar em inglês, francês, suaíli e português do Brasil; a narração do filme é em inglês. Clubes e agentes podem falar com a gente pelo WhatsApp.")},
 {"date": "2026-12-25", "pillar": "advisory", "href": "advisory/#films",
  "go": L("Watch now →", "Regarder →", "Tazama sasa →", "Assistir →"),
  "h": L('New film: what is a decoy run worth?',
         'Nouveau film : que vaut un appel qui attire un défenseur ?',
         'Filamu mpya: mbio za kumvuta beki zina thamani gani?',
         'Novo filme: quanto vale uma corrida que arrasta o marcador?'),
  "p": L("A decoy run pulls a defender away to help a team-mate. It often gets no pass, so it rarely makes the match report. Our answer: credit the runner with the space the team-mates gain. In an Australian league match we took 33 runs that got no pass. Twelve helped in all nine checks, and eight of those also passed a harder test. In Kenya 1-2 South Africa, filmed with one camera, one run held a second defender for almost three seconds, about 15 metres or more from the ball. One camera can't show the rest, so we gave that run no score. The film lasts 107 seconds, in English, and the full 27-page report goes to clubs and coaches who message us.",
         "Un appel qui attire un défenseur libère un coéquipier. Son auteur ne reçoit souvent pas le ballon et apparaît donc rarement dans le rapport de match. Notre réponse : créditer le joueur de l'espace que gagnent ses coéquipiers. Dans un match du championnat d'Australie, nous avons pris 33 courses restées sans passe. Douze ont aidé dans les neuf vérifications, et huit d'entre elles ont aussi réussi un test plus dur. Lors de Kenya 1-2 Afrique du Sud, filmé par une seule caméra, une course a retenu un deuxième défenseur pendant près de trois secondes, à environ 15 mètres ou plus du ballon. Une seule caméra ne montre pas le reste, nous n'avons donc pas noté cette course. Le film dure 107 secondes, en anglais, et le rapport complet de 27 pages est envoyé aux clubs et aux entraîneurs qui nous écrivent.",
         'Mbio za kumvuta beki humwondoa beki ili kumsaidia mwenzake. Mara nyingi mkimbiaji hapati pasi, kwa hiyo mbio hizo huonekana kwa nadra kwenye ripoti ya mechi. Jibu letu: mpe mkimbiaji sifa kwa nafasi wanayopata wenzake. Katika mechi ya ligi ya Australia tulichukua mbio 33 ambazo hazikupata pasi. Kumi na mbili zilisaidia katika kaguzi zote tisa, na nane kati ya hizo zilipita pia jaribio gumu zaidi. Katika Kenya 1-2 Afrika Kusini, iliyorekodiwa kwa kamera moja, mbio moja zilimshikilia beki wa pili kwa karibu sekunde tatu, takriban mita 15 au zaidi kutoka kwenye mpira. Kamera moja haiwezi kuonyesha mengine, kwa hiyo hatukuzipa mbio hizo alama. Filamu ni ya sekunde 107, kwa Kiingereza, na ripoti kamili ya kurasa 27 hutumwa kwa klabu na makocha wanaotuandikia.',
         'Uma corrida que arrasta o marcador abre espaço para um companheiro. Muitas vezes ela não recebe o passe e, por isso, raramente aparece no relatório do jogo. Nossa resposta: dar ao jogador o crédito pelo espaço que os companheiros ganham. Em um jogo da liga australiana, analisamos 33 corridas que não receberam passe. Doze ajudaram nas nove verificações, e oito delas também passaram em um teste mais difícil. Em Quênia 1-2 África do Sul, filmado com uma só câmera, uma corrida segurou um segundo defensor por quase três segundos, a cerca de 15 metros ou mais da bola. Uma só câmera não mostra o resto, então não demos nota a essa corrida. O filme tem 107 segundos, em inglês, e o relatório completo de 27 páginas vai para os clubes e treinadores que nos escrevem.')},
 {"date": "2026-12-25", "pillar": "innovation", "href": L("https://open.spotify.com/episode/1mCM95jeBqc7r0QC3NpYvf", "https://open.spotify.com/episode/5rfsXZxFz7MGEuRI5Xprue", "https://open.spotify.com/episode/6xwpqhIM6cOJmNQbpVkUQH", "https://open.spotify.com/episode/7qHIof9tQXkJyMCoaTmQd9"),
  "h": L("New podcast episode: Brazil Secret African Youth Football Pipeline", "Nouvel épisode du podcast : la filière africaine des clubs brésiliens", "Kipindi kipya cha podikasti: Makinda wa Afrika Wanaosota Nchini Brazil", "Novo episódio do podcast: Promessas Africanas Presas no Futebol Brasileiro"),
  "p": L("Deep Dive Into Soccer on the path that takes young African footballers to Brazilian clubs, out now in English, French, Kiswahili and Portuguese.", "Deep Dive Into Soccer sur la filière qui mène de jeunes footballeurs africains vers les clubs brésiliens, disponible dès maintenant en anglais, en français, en kiswahili et en portugais.", "Deep Dive Into Soccer kuhusu njia inayowapeleka wachezaji chipukizi wa Afrika kwenye klabu za Brazil, sasa kinapatikana kwa Kiingereza, Kifaransa, Kiswahili na Kireno.", "Deep Dive Into Soccer sobre o caminho que leva jovens jogadores africanos aos clubes brasileiros, já disponível em inglês, francês, suaíli e português.")},
 {"date": "2026-12-24", "pillar": "advisory", "href": CVD + "seb-fisher/",
  "h": L("CV Desk update: Seb Fisher, Uganda U-17 forward, now starting for Partick Thistle U-19",
         "Mise à jour du Bureau CV : Seb Fisher, attaquant des U-17 de l'Ouganda, désormais titulaire avec les U-19 de Partick Thistle",
         "Habari mpya ya Dawati la CV: Seb Fisher, mshambuliaji wa U-17 ya Uganda, sasa anaanza kikosini U-19 ya Partick Thistle",
         "Atualização na Central de CV: Seb Fisher, atacante do sub-17 de Uganda, agora é titular no sub-19 do Partick Thistle"),
  "p": L("Seb Fisher's CV Desk profile now holds his 2026-27 match record for the Partick Thistle U-19s in Glasgow: six goals in seven starts and two substitute appearances, in league and Scottish Youth Cup matches to 15 December 2026, the latest away at Ayr United. That makes eleven goals for club and country in 2026. Next for him is the U-17 Africa Cup of Nations in Morocco in April and May 2027. Clubs and agents can message us on WhatsApp.",
         "Le profil de Seb Fisher sur le Bureau CV présente désormais sa fiche de matchs 2026-27 avec les U-19 de Partick Thistle, à Glasgow : six buts en sept titularisations et deux entrées en jeu, en championnat et en Coupe d'Écosse des jeunes jusqu'au 15 décembre 2026, le dernier à l'extérieur contre Ayr United. Cela fait onze buts en club et en sélection en 2026. Prochaine étape pour lui : la Coupe d'Afrique des nations U-17 au Maroc, en avril et mai 2027. Les clubs et les agents peuvent nous écrire sur WhatsApp.",
         "Wasifu wa Seb Fisher kwenye Dawati la CV sasa una rekodi yake ya mechi za 2026-27 akiwa na U-19 ya Partick Thistle mjini Glasgow: mabao sita katika mechi saba alizoanza na mbili alizoingia akitokea benchi, katika mechi za ligi na Kombe la Vijana la Scotland hadi tarehe 15 Desemba 2026, la mwisho ugenini dhidi ya Ayr United. Hivyo ana mabao kumi na moja kwa klabu na timu ya taifa mwaka 2026. Kinachofuata kwake ni Kombe la Mataifa ya Afrika U-17 nchini Morocco, Aprili na Mei 2027. Klabu na mawakala wanaweza kutuandikia kwenye WhatsApp.",
         "O perfil de Seb Fisher na Central de CV agora traz o registro de jogos dele em 2026-27 pelo sub-19 do Partick Thistle, em Glasgow: seis gols em sete jogos como titular e duas entradas no decorrer da partida, em jogos da liga e da Copa da Escócia de juniores até 15 de dezembro de 2026, o mais recente fora de casa contra o Ayr United. São onze gols por clube e seleção em 2026. A próxima etapa para ele é a Copa Africana de Nações Sub-17, no Marrocos, em abril e maio de 2027. Clubes e agentes podem falar com a gente pelo WhatsApp.")},
 {"date": "2026-12-23", "pillar": "innovation", "href": "course/", "pin": COURSE_UNTIL,
  "go": L("Register now →", "S'inscrire maintenant →", "Jisajili sasa →", "Inscreva-se agora →"),
  "h": L("From Footage to Analyst: registration for our online course is open until 4 January",
         "De la vidéo à l'analyste : les inscriptions à notre formation en ligne sont ouvertes jusqu'au 4 janvier",
         "Kutoka Video Hadi Mchambuzi: usajili wa kozi yetu ya mtandaoni uko wazi hadi tarehe 4 Januari",
         "Do vídeo ao analista: inscrições abertas para o nosso curso online até 4 de janeiro"),
  "p": L("Eight weeks live online for coaches, analysts and academy staff, taught by Afritech Sports with FootLab. You take a match from raw film to a coaching report. Classes start on Monday 11 January 2027 and run on Mondays at 8 pm Nairobi time. Registration closes on Monday 4 January 2027.",
         "Huit semaines en direct, en ligne, pour les entraîneurs, les analystes et le personnel des académies, animées par Afritech Sports avec FootLab. Vous menez un match du film brut au rapport pour le staff. Les cours commencent le lundi 11 janvier 2027 et ont lieu le lundi à 20 h, heure de Nairobi. Les inscriptions ferment le lundi 4 janvier 2027.",
         "Wiki nane moja kwa moja mtandaoni kwa makocha, wachambuzi na wafanyakazi wa akademia, zikifundishwa na Afritech Sports pamoja na FootLab. Unachukua mechi kutoka video ghafi hadi ripoti ya kocha. Madarasa yanaanza Jumatatu tarehe 11 Januari 2027 na hufanyika kila Jumatatu saa 2 usiku kwa saa za Nairobi. Usajili unafungwa Jumatatu tarehe 4 Januari 2027.",
         "Oito semanas ao vivo, online, para treinadores, analistas e equipes de academias, com aulas da Afritech Sports em parceria com a FootLab. Você leva uma partida do vídeo bruto ao relatório para o treinador. As aulas começam na segunda-feira, 11 de janeiro de 2027, e acontecem às segundas, às 20h no horário de Nairóbi. As inscrições se encerram na segunda-feira, 4 de janeiro de 2027.")},
 {"date": "2026-12-23", "pillar": "advisory", "href": "advisory/#films",
  "go": L("Watch now →", "Regarder →", "Tazama sasa →", "Assistir →"),
  "h": L("Three new films: two Kenya matches and Mohammed Bajaber",
         "Trois nouveaux films : deux matchs du Kenya et Mohammed Bajaber",
         "Filamu tatu mpya: mechi mbili za Kenya na Mohammed Bajaber",
         "Três filmes novos: dois jogos do Quênia e Mohammed Bajaber"),
  "p": L("Kenya 0-1 Senegal at the Women's Africa Cup of Nations, Kenya 1-2 South Africa in Nairobi, and a scouting film on Mohammed Bajaber. Each one shows the real match video, rebuilds the move in 3D and ends with something a coach or a club can use.",
         "Kenya 0-1 Sénégal à la Coupe d'Afrique des nations féminine, Kenya 1-2 Afrique du Sud à Nairobi, et un film de recrutement sur Mohammed Bajaber. Chacun montre la vraie vidéo du match, reconstitue l'action en 3D et se termine par un point utile à un entraîneur ou à un club.",
         "Kenya 0-1 Senegal kwenye Kombe la Mataifa ya Afrika kwa Wanawake, Kenya 1-2 Afrika Kusini jijini Nairobi, na filamu ya uskauti ya Mohammed Bajaber. Kila moja inaonyesha video halisi ya mechi, inajenga upya tukio kwa 3D na kumalizia na jambo ambalo kocha au klabu inaweza kutumia.",
         "Quênia 0-1 Senegal na Copa Africana de Nações Feminina, Quênia 1-2 África do Sul em Nairóbi e um filme de scouting sobre Mohammed Bajaber. Cada um mostra o vídeo real do jogo, reconstrói o lance em 3D e termina com algo que um treinador ou um clube pode usar.")},
 {"date": "2026-12-23", "pillar": "innovation",
  "href": {"en": DESK + "tables/", "fr": DESK + "fr/tables/", "sw": DESK + "sw/tables/", "pt": DESK + "pt/tables/"},
  "go": L("Search the tables →", "Consulter les tableaux →", "Tafuta kwenye majedwali →", "Pesquisar as tabelas →"),
  "h": L("Search the Kenya and Rwanda league tables on your phone",
         "Consultez les classements du Kenya et du Rwanda sur votre téléphone",
         "Tafuta kwenye majedwali ya ligi za Kenya na Rwanda kwa simu yako",
         "Pesquise as tabelas das ligas do Quênia e de Ruanda no celular"),
  "p": L("The Kenya men's league, the Rwanda women's and men's leagues and all 104 matches of the U-17 World Cup in Qatar, on one page you search and filter with no app to install. The league tables refresh every day, and the page reads in five languages. Tournament organisers can ask us for one of their own.",
         "Le championnat masculin du Kenya, les championnats féminin et masculin du Rwanda et les 104 matchs de la Coupe du monde U-17 au Qatar, sur une seule page à consulter et à filtrer sans application à installer. Les classements sont mis à jour chaque jour et la page se lit en cinq langues. Les organisateurs de tournois peuvent nous demander la leur.",
         "Ligi ya wanaume ya Kenya, ligi za wanawake na wanaume za Rwanda na mechi zote 104 za Kombe la Dunia U-17 nchini Qatar, kwenye ukurasa mmoja unaotafuta na kuchuja bila kusakinisha programu. Majedwali ya ligi husasishwa kila siku, na ukurasa unasomeka kwa lugha tano. Waandaaji wa mashindano wanaweza kutuomba ukurasa wao wenyewe.",
         "A liga masculina do Quênia, as ligas feminina e masculina de Ruanda e os 104 jogos da Copa do Mundo Sub-17 no Catar, em uma só página para pesquisar e filtrar sem instalar aplicativo. As tabelas das ligas são atualizadas todos os dias, e a página está em cinco idiomas. Organizadores de torneios podem pedir uma página própria.")},
 {"date": "2026-12-21", "pillar": "innovation", "href": L("https://open.spotify.com/episode/6Zd9c6KQC0lE3Sk72AWV1U", "https://open.spotify.com/episode/7nb1DXKKkl1ow6Vi5xLAV6", "https://open.spotify.com/episode/2oyI5cMusmYXzDlyzcuBJX", "https://open.spotify.com/episode/1xZEMlcOidrNuwKOUHmryE"),
  "h": L("New podcast episode: Breaking Into African Football Analytics", "Nouvel épisode du podcast : l'analyse de données du football africain", "Kipindi kipya cha podikasti: Uhalisia wa Takwimu za Soka Afrika", "Novo episódio do podcast: O Abismo de Dados no Futebol Africano"),
  "p": L("Deep Dive Into Soccer on breaking into African football analytics, out now in English, French, Kiswahili and Portuguese.", "Deep Dive Into Soccer sur l'analyse de données dans le football africain et la façon d'y entrer, disponible dès maintenant en anglais, en français, en kiswahili et en portugais.", "Deep Dive Into Soccer kuhusu uchambuzi wa takwimu katika soka la Afrika na jinsi ya kuingia kwenye fani hiyo, sasa kinapatikana kwa Kiingereza, Kifaransa, Kiswahili na Kireno.", "Deep Dive Into Soccer sobre a análise de dados no futebol africano e como entrar nessa área, já disponível em inglês, francês, suaíli e português.")},
 {"date": "2026-12-21", "pillar": "advisory", "href": CVD + "amini-nshimirimana/",
  "h": L("New on the CV Desk: Amini Nshimirimana, Vision FC striker and Burundi U20 captain",
         "Nouveau sur le Bureau CV : Amini Nshimirimana, attaquant de Vision FC et capitaine des U20 du Burundi",
         "Mpya kwenye Dawati la CV: Amini Nshimirimana, mshambuliaji wa Vision FC na nahodha wa U20 ya Burundi",
         "Novo na Central de CV: Amini Nshimirimana, centroavante do Vision FC e capitão do sub-20 de Burundi"),
  "p": L("Amini Nshimirimana captained Burundi U20 in every group match at the 2026 CECAFA U20 Championship in Tanzania, scored four of Burundi's six group goals and took the team to the semi-finals. In the league he scored 11 goals in 2024/25 and at least 12 in 2025/26. His player CV and scouting dashboard reads in English, French, Kiswahili, Brazilian Portuguese and Croatian. Clubs and agents can message us on WhatsApp.",
         "Amini Nshimirimana a été capitaine des U20 du Burundi à chaque match de groupe du championnat CECAFA U20 2026 en Tanzanie, a marqué quatre des six buts du Burundi en phase de groupes et a mené l'équipe en demi-finales. En championnat, il a marqué 11 buts en 2024/25 et au moins 12 en 2025/26. Son CV et son tableau de recrutement se lisent en anglais, en français, en kiswahili, en portugais du Brésil et en croate. Les clubs et les agents peuvent nous écrire sur WhatsApp.",
         "Amini Nshimirimana alikuwa nahodha wa U20 ya Burundi katika kila mechi ya makundi kwenye Mashindano ya CECAFA U20 ya 2026 nchini Tanzania, alifunga mabao manne kati ya sita ya Burundi katika makundi na akaiongoza timu hadi nusu fainali. Kwenye ligi alifunga mabao 11 msimu wa 2024/25 na angalau 12 msimu wa 2025/26. CV yake na dashibodi ya uskauti vinasomeka kwa Kiingereza, Kifaransa, Kiswahili, Kireno cha Brazil na Kikroeshia. Klabu na mawakala wanaweza kutuandikia kwenye WhatsApp.",
         "Amini Nshimirimana foi capitão do sub-20 de Burundi em todos os jogos do grupo no Campeonato CECAFA Sub-20 de 2026, na Tanzânia, marcou quatro dos seis gols de Burundi na fase de grupos e levou a equipe às semifinais. Na liga, ele marcou 11 gols em 2024/25 e pelo menos 12 em 2025/26. O currículo e o painel de scouting dele podem ser lidos em inglês, francês, suaíli, português do Brasil e croata. Clubes e agentes podem falar com a gente pelo WhatsApp.")},
 {"date": "2026-12-21", "pillar": "advisory", "href": CVD,
  "h": L("Our CV Desk now reads in Croatian",
         "Notre Bureau CV se lit désormais en croate",
         "Dawati letu la CV sasa linasomeka kwa Kikroeshia",
         "Nossa Central de CV agora também está em croata"),
  "p": L("Every CV Desk page, from the player, coach, scout and analyst desks to all ten forms, now reads in Croatian as well as English, French, Kiswahili and Brazilian Portuguese. The CVs of Mohammed Bajaber, Jackson Dwanga, Seb Fisher, Amini Nshimirimana, Anwar Suljić, Anthony Mwangi Muthee and Alen Suljić are in Croatian too.",
         "Chaque page du Bureau CV, des espaces joueurs, entraîneurs, recruteurs et analystes jusqu'aux dix formulaires, se lit désormais en croate, en plus de l'anglais, du français, du kiswahili et du portugais du Brésil. Les CV de Mohammed Bajaber, Jackson Dwanga, Seb Fisher, Amini Nshimirimana, Anwar Suljić, Anthony Mwangi Muthee et Alen Suljić sont aussi en croate.",
         "Kila ukurasa wa Dawati la CV, kuanzia madawati ya wachezaji, makocha, watafuta vipaji na wachambuzi hadi fomu zote kumi, sasa unasomeka kwa Kikroeshia pamoja na Kiingereza, Kifaransa, Kiswahili na Kireno cha Brazil. CV za Mohammed Bajaber, Jackson Dwanga, Seb Fisher, Amini Nshimirimana, Anwar Suljić, Anthony Mwangi Muthee na Alen Suljić pia ziko kwa Kikroeshia.",
         "Todas as páginas da Central de CV, das áreas de jogadores, técnicos, olheiros e analistas aos dez formulários, agora podem ser lidas em croata, além de inglês, francês, suaíli e português do Brasil. Os currículos de Mohammed Bajaber, Jackson Dwanga, Seb Fisher, Amini Nshimirimana, Anwar Suljić, Anthony Mwangi Muthee e Alen Suljić também estão em croata.")},
 {"date": "2026-12-17", "pillar": "innovation", "href": L("https://open.spotify.com/episode/2dCsDMNTA7AVeZz2FkgMFC", "https://open.spotify.com/episode/0kPy2TFbeojDuV5OzwJFCM", "https://open.spotify.com/episode/700j2k8CwcDKh3soOj1ZMq", "https://open.spotify.com/episode/2gALXlknrZhcYvjzA7Acx2"),
  "h": L("New podcast episode: From Law Student to Head of Football", "Nouvel épisode du podcast : d'étudiant en droit à responsable du football", "Kipindi kipya cha podikasti: Kutoka Mwanafunzi wa Sheria hadi Mkuu wa Soka", "Novo episódio do podcast: de estudante de direito a chefe de futebol"),
  "p": L("Deep Dive Into Soccer on the path from law student to head of football, out now in English, French, Kiswahili and Portuguese.", "Deep Dive Into Soccer sur le parcours d'étudiant en droit à responsable du football, disponible dès maintenant en anglais, en français, en kiswahili et en portugais.", "Deep Dive Into Soccer kuhusu safari kutoka mwanafunzi wa sheria hadi mkuu wa soka, sasa kinapatikana kwa Kiingereza, Kifaransa, Kiswahili na Kireno.", "Deep Dive Into Soccer sobre o caminho de estudante de direito a chefe de futebol, já disponível em inglês, francês, suaíli e português.")},
 {"date": "2026-12-16", "pillar": "innovation",
  "href": {"en": DESK + "intercontinental-cup-2026/sundowns/#psg-sun", "fr": DESK + "fr/intercontinental-cup-2026/sundowns/#psg-sun",
           "sw": DESK + "sw/intercontinental-cup-2026/sundowns/#psg-sun", "pt": DESK + "pt/intercontinental-cup-2026/sundowns/#psg-sun"},
  "h": L("Intercontinental Cup final: Paris Saint-Germain beat Mamelodi Sundowns 2-0 in Al Rayyan",
         "Finale de la Coupe intercontinentale : le Paris Saint-Germain bat Mamelodi Sundowns 2-0 à Al Rayyan",
         "Fainali ya Kombe la Intercontinental: Paris Saint-Germain yaifunga Mamelodi Sundowns 2-0 mjini Al Rayyan",
         "Final da Copa Intercontinental: o Paris Saint-Germain vence o Mamelodi Sundowns por 2 a 0 em Al Rayyan"),
  "p": L("Ferran Torres scored after 44 minutes from Nuno Mendes' pass, and substitute Quentin Ndjantou added the second after 87 minutes, on Wednesday 16 December at Ahmad Bin Ali Stadium. Sundowns defended in a back five and had two shots to Paris Saint-Germain's 21, and Ronwen Williams made four saves and kept the score at 1-0 until the 87th minute. Sundowns end the tournament as the first African club to reach the FIFA Intercontinental Cup final, after wins over Al-Ahli and Palmeiras. Match report, coach film and players to follow on our Tournament Desk.",
         "Ferran Torres a ouvert le score à la 44e minute sur une passe de Nuno Mendes, et le remplaçant Quentin Ndjantou a doublé la mise à la 87e, le mercredi 16 décembre au stade Ahmad Bin Ali. Sundowns ont défendu à cinq derrière et n'ont tenté que deux tirs contre 21 pour le Paris Saint-Germain, et Ronwen Williams a réalisé quatre arrêts et a maintenu le score à 1-0 jusqu'à la 87e minute. Sundowns terminent le tournoi comme le premier club africain à atteindre la finale de la Coupe intercontinentale de la FIFA, après leurs victoires sur Al-Ahli et Palmeiras. Compte rendu, film pour les coachs et joueurs à suivre sur notre Desk Tournoi.",
         "Ferran Torres alifunga baada ya dakika 44 kutokana na pasi ya Nuno Mendes, na mchezaji wa akiba Quentin Ndjantou akaongeza bao la pili baada ya dakika 87, Jumatano tarehe 16 Desemba katika Uwanja wa Ahmad Bin Ali. Sundowns walilinda kwa safu ya mabeki watano na walipiga mashuti mawili dhidi ya 21 ya Paris Saint-Germain, na Ronwen Williams aliokoa mara nne na kuweka matokeo 1-0 hadi dakika ya 87. Sundowns wanamaliza mashindano kama klabu ya kwanza ya Afrika kufika fainali ya Kombe la Intercontinental la FIFA, baada ya ushindi dhidi ya Al-Ahli na Palmeiras. Ripoti ya mechi, filamu ya makocha na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "Ferran Torres abriu o placar aos 44 minutos, após passe de Nuno Mendes, e o reserva Quentin Ndjantou fez o segundo aos 87, na quarta-feira, 16 de dezembro, no Estádio Ahmad Bin Ali. O Sundowns defendeu com uma linha de cinco e finalizou duas vezes, contra 21 do Paris Saint-Germain, e Ronwen Williams fez quatro defesas e segurou o 1 a 0 até os 87 minutos. O Sundowns termina o torneio como o primeiro clube africano a chegar à final da Copa Intercontinental da FIFA, depois das vitórias sobre o Al-Ahli e o Palmeiras. Relatório do jogo, filme para treinadores e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-12-16", "pillar": "advisory", "href": CVD + "anwar-suljic/",
  "h": L("New on the CV Desk: Anwar Suljić, winger at NK Trnje U19 in Croatia's 1. HNL Juniori",
         "Nouveau sur le Bureau CV : Anwar Suljić, ailier du NK Trnje U19 en 1. HNL Juniori croate",
         "Mpya kwenye Dawati la CV: Anwar Suljić, winga wa NK Trnje U19 katika 1. HNL Juniori ya Croatia",
         "Novo na Central de CV: Anwar Suljić, ponta do NK Trnje Sub-19 na 1. HNL Juniori da Croácia"),
  "p": L("Anwar Suljić plays on either wing for NK Trnje U19. His match profile is built from our scouting dossier and MatchIQ reports on four NK Trnje matches, and a GPS/EPTS tab shows his smart shin guard readings from two of them. Last season he made 22 appearances and scored 10 goals, from his record with the Croatian Football Federation. He is open to a trial with a club at a higher level, and his profile reads in English, French, Kiswahili, Brazilian Portuguese and Croatian. Clubs can message us on WhatsApp.",
         "Anwar Suljić joue sur les deux ailes au NK Trnje U19. Son profil de match est tiré de notre dossier de recrutement et des rapports MatchIQ sur quatre matchs du NK Trnje, et un onglet GPS/EPTS présente les relevés de ses protège-tibias connectés sur deux d'entre eux. La saison dernière, il a disputé 22 matchs et marqué 10 buts, d'après sa fiche à la Fédération croate de football. Il est ouvert à un essai dans un club de niveau supérieur, et son profil se lit en anglais, en français, en kiswahili, en portugais du Brésil et en croate. Les clubs peuvent nous écrire sur WhatsApp.",
         "Anwar Suljić anacheza winga zote mbili katika NK Trnje U19. Wasifu wake wa mechi umetokana na ripoti yetu ya uskauti na ripoti za MatchIQ za mechi nne za NK Trnje, na kichupo cha GPS/EPTS kinaonyesha takwimu za vilinda-muundi vyake janja kutoka mechi mbili kati ya hizo. Msimu uliopita alicheza mechi 22 na kufunga mabao 10, kwa mujibu wa rekodi yake katika Shirikisho la Soka la Croatia. Yuko tayari kufanya majaribio na klabu ya kiwango cha juu zaidi, na wasifu wake unasomeka kwa Kiingereza, Kifaransa, Kiswahili, Kireno cha Brazil na Kikroeshia. Klabu zinaweza kutuandikia kwenye WhatsApp.",
         "Anwar Suljić joga pelas duas pontas no NK Trnje Sub-19. O perfil de jogo dele foi feito a partir do nosso dossiê de scouting e dos relatórios MatchIQ de quatro partidas do NK Trnje, e uma aba GPS/EPTS mostra as leituras das caneleiras inteligentes dele em duas delas. Na temporada passada, ele fez 22 partidas e marcou 10 gols, segundo o registro dele na Federação Croata de Futebol. Ele está aberto a um período de testes num clube de nível mais alto, e o perfil pode ser lido em inglês, francês, suaíli, português do Brasil e croata. Os clubes podem falar com a gente pelo WhatsApp.")},
 {"date": "2026-12-15", "pillar": "innovation",
  "href": {"en": DESK + "hnl-juniori/", "fr": DESK + "hnl-juniori/", "sw": DESK + "hnl-juniori/", "pt": DESK + "hnl-juniori/"},
  "h": L("New league desk: Croatia's 1. HNL Juniori, counted from the official match reports",
         "Nouveau desk championnat : la 1. HNL Juniori croate, comptée à partir des feuilles de match officielles",
         "Dawati jipya la ligi: 1. HNL Juniori ya Croatia, kwa takwimu kutoka ripoti rasmi za mechi",
         "Nova central de liga: a 1. HNL Juniori da Croácia, contada a partir das súmulas oficiais"),
  "p": L("Our Tournament Desk now covers a league as well as tournaments: Croatia's top under-19 league, with the table, every result, goals and minutes for every player, the league leaders and a page for each of the 16 clubs. Counted to 13 December 2026: 109 matches and 357 goals. Sixteen of Croatia's 22 players at the U-17 World Cup play in this league, and the desk sets their league numbers beside their tournament numbers. Any league can commission a desk like this.",
         "Notre Desk Tournoi couvre désormais un championnat en plus des tournois : le meilleur championnat U-19 de Croatie, avec le classement, chaque résultat, les buts et les minutes de chaque joueur, les meilleurs du championnat et une page pour chacun des 16 clubs. Compté jusqu'au 13 décembre 2026 : 109 matchs et 357 buts. Seize des 22 joueurs croates de la Coupe du monde U-17 jouent dans ce championnat, et le desk place leurs chiffres en championnat à côté de leurs chiffres en tournoi. Tout championnat peut commander un desk comme celui-ci.",
         "Dawati letu la Mashindano sasa linafuatilia ligi pamoja na mashindano: ligi kuu ya Croatia ya chini ya miaka 19, ikiwa na msimamo, kila matokeo, mabao na dakika za kila mchezaji, vinara wa ligi na ukurasa kwa kila moja ya klabu 16. Imehesabiwa hadi 13 Desemba 2026: mechi 109 na mabao 357. Wachezaji 16 kati ya 22 wa Croatia kwenye Kombe la Dunia U-17 wanacheza katika ligi hii, na dawati linaweka takwimu zao za ligi kando ya takwimu zao za mashindano. Ligi yoyote inaweza kuagiza dawati kama hili.",
         "Nossa Central do Torneio agora cobre uma liga, além dos torneios: a principal liga sub-19 da Croácia, com a classificação, cada resultado, gols e minutos de cada jogador, os líderes da liga e uma página para cada um dos 16 clubes. Contado até 13 de dezembro de 2026: 109 jogos e 357 gols. Dezesseis dos 22 jogadores da Croácia na Copa do Mundo Sub-17 jogam nesta liga, e a central coloca os números deles na liga ao lado dos números no torneio. Qualquer liga pode encomendar uma central como esta.")},
 {"date": "2026-12-15", "pillar": "advisory",
  "href": {"en": MIQ + "matches/2026-11-13-south-africa-kenya-afcon-q/", "fr": MIQ + "fr/matches/2026-11-13-south-africa-kenya-afcon-q/",
           "sw": MIQ + "sw/matches/2026-11-13-south-africa-kenya-afcon-q/", "pt": MIQ + "pt/matches/2026-11-13-south-africa-kenya-afcon-q/"},
  "h": L("New in MatchIQ: South Africa 2-2 Kenya on a 3D pitch, and two more November matches",
         "Nouveau dans MatchIQ : Afrique du Sud 2-2 Kenya sur un terrain 3D, et deux autres matchs de novembre",
         "Mpya kwenye MatchIQ: Afrika Kusini 2-2 Kenya kwenye uwanja wa 3D, na mechi nyingine mbili za Novemba",
         "Novo no MatchIQ: África do Sul 2-2 Quênia num campo 3D, e mais duas partidas de novembro"),
  "p": L("Our 3D pitch analyses are now in the MatchIQ library, in English, French, Kiswahili and Portuguese: South Africa 2-2 Kenya (13 November 2026, Johannesburg), Kenya 1-2 South Africa (17 November 2026, Nairobi) and Kenya U23 2-1 Ivory Coast U23 (11 November 2026, Nairobi). Every passage is rebuilt on a pitch you can turn, pause and click, with coaching notes read aloud. All three were tagged by eye from broadcast footage.",
         "Nos analyses 3D sur terrain sont désormais dans la bibliothèque MatchIQ, en anglais, français, kiswahili et portugais : Afrique du Sud 2-2 Kenya (13 novembre 2026, Johannesburg), Kenya 1-2 Afrique du Sud (17 novembre 2026, Nairobi) et Kenya U23 2-1 Côte d'Ivoire U23 (11 novembre 2026, Nairobi). Chaque séquence est reconstituée sur un terrain que l'on peut tourner, mettre en pause et explorer, avec des notes de coaching lues à voix haute. Les trois ont été marqués à l'œil à partir des images de diffusion.",
         "Uchambuzi wetu wa uwanja wa 3D sasa uko kwenye maktaba ya MatchIQ, kwa Kiingereza, Kifaransa, Kiswahili na Kireno: Afrika Kusini 2-2 Kenya (13 Novemba 2026, Johannesburg), Kenya 1-2 Afrika Kusini (17 Novemba 2026, Nairobi) na Kenya U23 2-1 Ivory Coast U23 (11 Novemba 2026, Nairobi). Kila mfululizo umejengwa upya kwenye uwanja unaoweza kuzungusha, kusimamisha na kubofya, pamoja na maelezo ya ukocha yanayosomwa kwa sauti. Zote tatu ziliwekwa alama kwa macho kutoka video ya matangazo.",
         "Nossas análises 3D em campo agora estão na biblioteca MatchIQ, em inglês, francês, suaíli e português: África do Sul 2-2 Quênia (13 de novembro de 2026, Joanesburgo), Quênia 1-2 África do Sul (17 de novembro de 2026, Nairóbi) e Quênia Sub-23 2-1 Costa do Marfim Sub-23 (11 de novembro de 2026, Nairóbi). Cada lance é reconstruído num campo que você pode girar, pausar e clicar, com notas de treino lidas em voz alta. As três foram marcadas a olho a partir das imagens da transmissão.")},
 {"date": "2026-12-13", "pillar": "innovation",
  "href": {"en": DESK + "qatar-u17-2026/senegal/#sen-fra", "fr": DESK + "fr/qatar-u17-2026/senegal/#sen-fra",
           "sw": DESK + "sw/qatar-u17-2026/senegal/#sen-fra", "pt": DESK + "pt/qatar-u17-2026/senegal/#sen-fra"},
  "h": L("Final day: Senegal beat France 1-0 for bronze, and Italy beat Spain 3-1 in the final",
         "Dernier jour : le Sénégal bat la France 1-0 et prend le bronze, l'Italie bat l'Espagne 3-1 en finale",
         "Siku ya mwisho: Senegal yaifunga Ufaransa 1-0 na kutwaa shaba, Italia yaifunga Hispania 3-1 katika fainali",
         "Último dia: o Senegal vence a França por 1 a 0 e fica com o bronze, e a Itália vence a Espanha por 3 a 1 na final"),
  "p": L("Sega Mbodji scored the only goal after 50 minutes, his eighth in eight matches, and Senegal beat France 1-0 in the third-place match. France's Loan Merrifield hit the crossbar, and Pape Gueye put a Senegal penalty over the bar in added time. It is Senegal's first medal at a U-17 World Cup, and Mbodji was named Player of the Match. In the final, Italy beat Spain 3-1: Jacopo Landi scored after two minutes, Ebrima Tunkara equalised from the penalty spot after six, and Diego Perillo after 40 minutes and Tommaso Casagrande after 88 won it for Italy. Match report and players to follow on our Tournament Desk.",
         "Sega Mbodji a marqué le seul but à la 50e minute, son huitième en huit matchs, et le Sénégal a battu la France 1-0 dans le match pour la troisième place. Loan Merrifield a touché la barre transversale pour la France, et Pape Gueye a envoyé un penalty sénégalais au-dessus de la barre dans le temps additionnel. C'est la première médaille du Sénégal en Coupe du monde U-17, et Mbodji a été élu joueur du match. En finale, l'Italie a battu l'Espagne 3-1 : Jacopo Landi a marqué dès la 2e minute, Ebrima Tunkara a égalisé sur penalty à la 6e, puis Diego Perillo à la 40e et Tommaso Casagrande à la 88e ont offert le titre à l'Italie. Compte rendu et joueurs à suivre sur notre Desk Tournoi.",
         "Sega Mbodji alifunga bao pekee baada ya dakika 50, bao lake la nane katika mechi nane, na Senegal ikaifunga Ufaransa 1-0 katika mechi ya kuwania nafasi ya tatu. Loan Merrifield wa Ufaransa aligonga mwamba wa juu, na Pape Gueye alipiga penalti ya Senegal juu ya lango katika muda wa nyongeza. Hii ni medali ya kwanza ya Senegal katika Kombe la Dunia U-17, na Mbodji alitajwa Mchezaji Bora wa Mechi. Katika fainali, Italia iliifunga Hispania 3-1: Jacopo Landi alifunga baada ya dakika mbili, Ebrima Tunkara akasawazisha kwa penalti baada ya dakika sita, na Diego Perillo baada ya dakika 40 na Tommaso Casagrande baada ya dakika 88 wakaipa Italia ushindi. Ripoti ya mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "Sega Mbodji marcou o único gol aos 50 minutos, o seu oitavo em oito jogos, e o Senegal venceu a França por 1 a 0 na disputa do terceiro lugar. Loan Merrifield, da França, acertou o travessão, e Pape Gueye mandou por cima um pênalti do Senegal nos acréscimos. É a primeira medalha do Senegal em uma Copa do Mundo Sub-17, e Mbodji foi eleito o melhor em campo. Na final, a Itália venceu a Espanha por 3 a 1: Jacopo Landi marcou aos dois minutos, Ebrima Tunkara empatou de pênalti aos seis, e Diego Perillo aos 40 e Tommaso Casagrande aos 88 garantiram a vitória da Itália. Relatório do jogo e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-12-12", "pillar": "innovation",
  "href": {"en": DESK + "intercontinental-cup-2026/sundowns/#pal-sun", "fr": DESK + "fr/intercontinental-cup-2026/sundowns/#pal-sun",
           "sw": DESK + "sw/intercontinental-cup-2026/sundowns/#pal-sun", "pt": DESK + "pt/intercontinental-cup-2026/sundowns/#pal-sun"},
  "h": L("FIFA Challenger Cup: Mamelodi Sundowns beat Palmeiras 5-4 on penalties and reach the Intercontinental Cup final",
         "FIFA Challenger Cup : Mamelodi Sundowns battent Palmeiras 5-4 aux tirs au but et filent en finale de la Coupe intercontinentale",
         "FIFA Challenger Cup: Mamelodi Sundowns yaifunga Palmeiras 5-4 kwa penalti na kufika fainali ya Kombe la Intercontinental",
         "FIFA Challenger Cup: o Mamelodi Sundowns vence o Palmeiras por 5 a 4 nos pênaltis e chega à final da Copa Intercontinental"),
  "p": L("Mamelodi Sundowns and Palmeiras were still 0-0 after 120 minutes in Doha, and Sundowns won the shoot-out 5-4. Ronwen Williams made seven saves in the match and saved penalties from Gustavo Gómez and Felipe Anderson, and Marcelo Allende scored the decisive kick. Palmeiras had a goal ruled out for offside and hit the post twice. Sundowns are the first African club to reach the FIFA Intercontinental Cup final and meet Paris Saint-Germain on Wednesday 16 December at 19:00 Doha time, at Ahmad Bin Ali Stadium, Al Rayyan. Match report and players to follow on our Tournament Desk.",
         "Mamelodi Sundowns et Palmeiras étaient toujours à 0-0 après 120 minutes à Doha, et Sundowns ont remporté la séance de tirs au but 5-4. Ronwen Williams a réalisé sept arrêts pendant le match et a arrêté les tirs au but de Gustavo Gómez et de Felipe Anderson, et Marcelo Allende a marqué le tir décisif. Palmeiras ont vu un but refusé pour hors-jeu et ont touché le poteau à deux reprises. Sundowns sont le premier club africain à atteindre la finale de la Coupe intercontinentale de la FIFA et affrontent le Paris Saint-Germain le mercredi 16 décembre à 19 h, heure de Doha, au stade Ahmad Bin Ali d'Al Rayyan. Compte rendu et joueurs à suivre sur notre Desk Tournoi.",
         "Mamelodi Sundowns na Palmeiras walikuwa bado 0-0 baada ya dakika 120 mjini Doha, na Sundowns wakashinda mikwaju ya penalti 5-4. Ronwen Williams aliokoa mara saba katika mechi na akaokoa penalti za Gustavo Gómez na Felipe Anderson, na Marcelo Allende akafunga penalti ya ushindi. Palmeiras walikataliwa bao moja kwa kuotea na waligonga nguzo mara mbili. Sundowns ni klabu ya kwanza ya Afrika kufika fainali ya Kombe la Intercontinental la FIFA na watakutana na Paris Saint-Germain Jumatano 16 Desemba saa 1:00 usiku kwa saa za Doha, katika Uwanja wa Ahmad Bin Ali, Al Rayyan. Ripoti ya mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "Mamelodi Sundowns e Palmeiras seguiam no 0 a 0 depois de 120 minutos em Doha, e o Sundowns venceu a disputa de pênaltis por 5 a 4. Ronwen Williams fez sete defesas no jogo e defendeu as cobranças de Gustavo Gómez e Felipe Anderson, e Marcelo Allende converteu o pênalti decisivo. O Palmeiras teve um gol anulado por impedimento e acertou a trave duas vezes. O Sundowns é o primeiro clube africano a chegar à final da Copa Intercontinental da FIFA e enfrenta o Paris Saint-Germain na quarta-feira, 16 de dezembro, às 19h no horário de Doha, no Estádio Ahmad Bin Ali, em Al Rayyan. Relatório do jogo e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-12-11", "pillar": "innovation",
  "href": {"en": DESK + "intercontinental-cup-2026/#results", "fr": DESK + "fr/intercontinental-cup-2026/#results",
           "sw": DESK + "sw/intercontinental-cup-2026/#results", "pt": DESK + "pt/intercontinental-cup-2026/#results"},
  "h": L("Before Saturday in Doha: how Mamelodi Sundowns and Palmeiras score",
         "Avant samedi à Doha : comment marquent Mamelodi Sundowns et Palmeiras",
         "Kabla ya Jumamosi Doha: jinsi Mamelodi Sundowns na Palmeiras wanavyofunga",
         "Antes de sábado em Doha: como o Mamelodi Sundowns e o Palmeiras fazem gols"),
  "p": L("Mamelodi Sundowns meet Palmeiras in the FIFA Challenger Cup on Saturday 12 December at 20:00 Doha time, and the winner plays Paris Saint-Germain in the final. Sundowns beat Al-Ahli with two crosses and two Nuno Santos headers. Palmeiras beat Toluca with 48% of the ball but 28 touches in the Toluca box to 11, each goal from a single pass. Both match reports are on the Intercontinental Cup desk in four languages.",
         "Mamelodi Sundowns affrontent Palmeiras en FIFA Challenger Cup le samedi 12 décembre à 20 h, heure de Doha, et le vainqueur jouera la finale contre le Paris Saint-Germain. Sundowns ont battu Al-Ahli sur deux centres et deux têtes de Nuno Santos. Palmeiras ont battu Toluca avec 48 % du ballon mais 28 touches dans la surface de Toluca contre 11, chaque but venant d'une seule passe. Les deux comptes rendus sont sur le desk de la Coupe intercontinentale, en quatre langues.",
         "Mamelodi Sundowns watakutana na Palmeiras katika FIFA Challenger Cup Jumamosi tarehe 12 Desemba saa 2:00 usiku kwa saa za Doha, na mshindi atacheza fainali dhidi ya Paris Saint-Germain. Sundowns waliifunga Al-Ahli kwa krosi mbili na vichwa viwili vya Nuno Santos. Palmeiras waliifunga Toluca wakiwa na asilimia 48 ya mpira, lakini waligusa mpira mara 28 ndani ya eneo la hatari la Toluca dhidi ya 11, na kila bao lilitokana na pasi moja. Ripoti za mechi zote mbili ziko kwenye dawati la Kombe la Intercontinental kwa lugha nne.",
         "O Mamelodi Sundowns enfrenta o Palmeiras na FIFA Challenger Cup no sábado, 12 de dezembro, às 20h no horário de Doha, e o vencedor joga a final contra o Paris Saint-Germain. O Sundowns venceu o Al-Ahli com dois cruzamentos e duas cabeçadas de Nuno Santos. O Palmeiras venceu o Toluca com 48% de posse, mas 28 toques na área do Toluca contra 11, cada gol a partir de um único passe. Os dois relatórios estão na central da Copa Intercontinental, em quatro idiomas.")},
 {"date": "2026-12-11", "pillar": "innovation",
  "href": {"en": DESK + "intercontinental-cup-2026/pal-tol/#film", "fr": DESK + "fr/intercontinental-cup-2026/pal-tol/#film",
           "sw": DESK + "sw/intercontinental-cup-2026/pal-tol/#film", "pt": DESK + "pt/intercontinental-cup-2026/pal-tol/#film"},
  "h": L("New on the Intercontinental Cup desk: a coach film of Palmeiras 2-1 Toluca in four languages",
         "Nouveau sur le desk de la Coupe intercontinentale : un film pour les coachs sur Palmeiras 2-1 Toluca, en quatre langues",
         "Mpya kwenye dawati la Kombe la Intercontinental: filamu ya makocha ya Palmeiras 2-1 Toluca kwa lugha nne",
         "Novo na central da Copa Intercontinental: um filme para treinadores de Palmeiras 2 x 1 Toluca em quatro idiomas"),
  "p": L("The whole match for coaches, in English, French, Kiswahili and Portuguese: each moment plays first, then the analysis board, measured from the video, with a coaching point. It takes in José Manuel López's opener, Nicolás Castro's equaliser and Ramón Sosa's winner, and each goal on the match report jumps straight to its moment in the film.",
         "Tout le match pour les coachs, en anglais, français, kiswahili et portugais : chaque action d'abord en vidéo, puis le tableau d'analyse mesuré sur la vidéo, avec un point de coaching. On y retrouve l'ouverture du score de José Manuel López, l'égalisation de Nicolás Castro et le but de la victoire de Ramón Sosa, et chaque but du compte rendu renvoie directement à son moment dans le film.",
         "Mechi nzima kwa makocha, kwa Kiingereza, Kifaransa, Kiswahili na Kireno: kila tukio kwanza kwenye video, kisha ubao wa uchambuzi uliopimwa kutoka video, pamoja na somo kwa kocha. Inaonyesha bao la kwanza la José Manuel López, bao la kusawazisha la Nicolás Castro na bao la ushindi la Ramón Sosa, na kila bao kwenye ripoti ya mechi linakupeleka moja kwa moja kwenye wakati wake ndani ya filamu.",
         "O jogo inteiro para treinadores, em inglês, francês, suaíli e português: cada lance primeiro no vídeo, depois o quadro de análise medido no vídeo, com um ponto de treino. Mostra o gol de abertura de José Manuel López, o empate de Nicolás Castro e o gol da vitória de Ramón Sosa, e cada gol do relatório leva direto ao seu momento no filme.")},
 {"date": "2026-12-10", "pillar": "innovation",
  "href": {"en": DESK + "qatar-u17-2026/senegal/#esp-sen", "fr": DESK + "fr/qatar-u17-2026/senegal/#esp-sen",
           "sw": DESK + "sw/qatar-u17-2026/senegal/#esp-sen", "pt": DESK + "pt/qatar-u17-2026/senegal/#esp-sen"},
  "h": L("Semi-finals: Senegal hold Spain to 0-0 with ten men and go out on penalties",
         "Demi-finales : le Sénégal tient l'Espagne en échec 0-0 à dix et s'incline aux tirs au but",
         "Nusu fainali: Senegal yaizuia Hispania 0-0 ikiwa na wachezaji kumi na kutolewa kwa penalti",
         "Semifinais: o Senegal segura a Espanha no 0 a 0 com dez jogadores e cai nos pênaltis"),
  "p": L("Senegal kept Spain out for 90 minutes and played the last 18 with ten men after Ibrahima Dione was sent off after 72 minutes, following a VAR review. Assane Sarr came on in goal in added time and at once kept out Roberto Tomás from close range. Spain won the shoot-out 4-2: Cheikh Thior and El Hadji Sow scored for Senegal, Emile Sadio's kick was saved and Jérome Albis hit the crossbar. In the other semi-final, Italy beat France 3-0 through Federico Croci after 24 minutes and two goals from Jacopo Landi. Spain meet Italy in the final, and Senegal play France for third place on Sunday 13 December. Match report and players to watch on our Tournament Desk.",
         "Le Sénégal a tenu l'Espagne en échec pendant 90 minutes et a joué les 18 dernières à dix après l'exclusion d'Ibrahima Dione à la 72e minute, après examen de la VAR. Assane Sarr est entré dans les buts pendant le temps additionnel et a aussitôt repoussé une tentative de Roberto Tomás à bout portant. L'Espagne a remporté la séance de tirs au but 4-2 : Cheikh Thior et El Hadji Sow ont marqué pour le Sénégal, le tir d'Emile Sadio a été arrêté et Jérome Albis a touché la barre transversale. Dans l'autre demi-finale, l'Italie a battu la France 3-0 grâce à Federico Croci à la 24e minute et à un doublé de Jacopo Landi. L'Espagne affronte l'Italie en finale, et le Sénégal joue la France pour la troisième place le dimanche 13 décembre. Compte rendu et joueurs à suivre sur notre Desk Tournoi.",
         "Senegal iliizuia Hispania kwa dakika 90 na ikacheza dakika 18 za mwisho ikiwa na wachezaji kumi baada ya Ibrahima Dione kutolewa kwa kadi nyekundu katika dakika ya 72, kufuatia ukaguzi wa VAR. Assane Sarr aliingia golini katika muda wa nyongeza na mara moja akaokoa shuti la karibu la Roberto Tomás. Hispania ilishinda mikwaju ya penalti 4-2: Cheikh Thior na El Hadji Sow walifunga kwa Senegal, penalti ya Emile Sadio iliokolewa na Jérome Albis aligonga mwamba wa juu. Katika nusu fainali nyingine, Italia iliifunga Ufaransa 3-0 kupitia Federico Croci baada ya dakika 24 na mabao mawili ya Jacopo Landi. Hispania itakutana na Italia katika fainali, na Senegal itacheza na Ufaransa kuwania nafasi ya tatu Jumapili 13 Desemba. Ripoti ya mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "O Senegal segurou a Espanha por 90 minutos e jogou os últimos 18 com dez jogadores após a expulsão de Ibrahima Dione aos 72 minutos, depois de revisão do VAR. Assane Sarr entrou no gol nos acréscimos e logo defendeu uma finalização de Roberto Tomás à queima-roupa. A Espanha venceu a disputa de pênaltis por 4 a 2: Cheikh Thior e El Hadji Sow marcaram pelo Senegal, a cobrança de Emile Sadio foi defendida e Jérome Albis acertou o travessão. Na outra semifinal, a Itália venceu a França por 3 a 0, com gol de Federico Croci aos 24 minutos e dois de Jacopo Landi. A Espanha enfrenta a Itália na final, e o Senegal disputa o terceiro lugar contra a França no domingo, 13 de dezembro. Relatório do jogo e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-12-09", "pillar": "innovation",
  "href": {"en": DESK + "intercontinental-cup-2026/pal-tol/", "fr": DESK + "fr/intercontinental-cup-2026/pal-tol/",
           "sw": DESK + "sw/intercontinental-cup-2026/pal-tol/", "pt": DESK + "pt/intercontinental-cup-2026/pal-tol/"},
  "h": L("Intercontinental Cup, Derby of the Americas: Palmeiras beat Toluca 2-1 and meet Mamelodi Sundowns on Saturday",
         "Coupe intercontinentale, Derby des Amériques : Palmeiras bat Toluca 2-1 et affronte Mamelodi Sundowns samedi",
         "Kombe la Intercontinental, Derby ya Amerika: Palmeiras yaifunga Toluca 2-1 na itakutana na Mamelodi Sundowns Jumamosi",
         "Copa Intercontinental, Dérbi das Américas: o Palmeiras vence o Toluca por 2 a 1 e enfrenta o Mamelodi Sundowns no sábado"),
  "p": L("José Manuel López put Palmeiras ahead after 13 minutes from Gustavo Gómez's pass, and Nicolás Castro equalised for Toluca five minutes later. Ramón Sosa won it after 81 minutes, sent through by substitute Andreas Pereira. Palmeiras meet Mamelodi Sundowns in Doha on Saturday 12 December at 20:00 Doha time, and the winner plays Paris Saint-Germain in the final on Wednesday 16 December. The match report, key numbers and players to follow are on our Tournament Desk.",
         "José Manuel López a ouvert le score pour Palmeiras à la 13e minute sur une passe de Gustavo Gómez, et Nicolás Castro a égalisé pour Toluca cinq minutes plus tard. Ramón Sosa a donné la victoire à la 81e minute, lancé par Andreas Pereira, entré en jeu. Palmeiras affrontera Mamelodi Sundowns à Doha le samedi 12 décembre à 20 h, heure de Doha, et le vainqueur jouera la finale contre le Paris Saint-Germain le mercredi 16 décembre. Compte rendu, chiffres clés et joueurs à suivre sur notre Desk Tournoi.",
         "José Manuel López aliipa Palmeiras uongozi baada ya dakika 13 kutokana na pasi ya Gustavo Gómez, na Nicolás Castro akaisawazishia Toluca dakika tano baadaye. Ramón Sosa alifunga bao la ushindi baada ya dakika 81, akipenyezewa pasi na mchezaji wa akiba Andreas Pereira. Palmeiras itakutana na Mamelodi Sundowns mjini Doha Jumamosi 12 Desemba saa 20:00 kwa saa za Doha, na mshindi atacheza na Paris Saint-Germain katika fainali Jumatano 16 Desemba. Ripoti ya mechi, takwimu muhimu na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "José Manuel López abriu o placar para o Palmeiras aos 13 minutos, após passe de Gustavo Gómez, e Nicolás Castro empatou para o Toluca cinco minutos depois. Ramón Sosa marcou o gol da vitória aos 81 minutos, lançado pelo reserva Andreas Pereira. O Palmeiras enfrenta o Mamelodi Sundowns em Doha no sábado, 12 de dezembro, às 20h no horário de Doha, e o vencedor enfrenta o Paris Saint-Germain na final na quarta-feira, 16 de dezembro. Relatório do jogo, números principais e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-12-09", "pillar": "innovation", 
  "href": {"en": DESK + "intercontinental-cup-2026/sun-ahl/#tele-sun-ahl-g1", "fr": DESK + "fr/intercontinental-cup-2026/sun-ahl/#tele-sun-ahl-g1",
           "sw": DESK + "sw/intercontinental-cup-2026/sun-ahl/#tele-sun-ahl-g1", "pt": DESK + "pt/intercontinental-cup-2026/sun-ahl/#tele-sun-ahl-g1"},
  "h": L("New on the Intercontinental Cup desk: goal breakdown films in four languages",
         "Nouveau sur le desk de la Coupe intercontinentale : des films de décryptage des buts en quatre langues",
         "Mpya kwenye dawati la Kombe la Intercontinental: filamu za uchambuzi wa mabao kwa lugha nne",
         "Novo na central da Copa Intercontinental: filmes de análise dos gols em quatro idiomas"),
  "p": L("Nuno Santos's two headers for Mamelodi Sundowns against Al-Ahli, and Saleh Abu Al-Shamat's goal for Al-Ahli against Auckland FC, each drawn on the footage with player rings, ball lines and slow motion, and voiced in English, French, Kiswahili and Portuguese.",
         "Les deux têtes de Nuno Santos pour Mamelodi Sundowns face à Al-Ahli, et le but de Saleh Abu Al-Shamat pour Al-Ahli face à Auckland FC, dessinés sur les images avec des cercles autour des joueurs, la trajectoire du ballon et des ralentis, et commentés en anglais, en français, en kiswahili et en portugais.",
         "Vichwa viwili vya Nuno Santos kwa Mamelodi Sundowns dhidi ya Al-Ahli, na bao la Saleh Abu Al-Shamat kwa Al-Ahli dhidi ya Auckland FC, kila kimoja kimechorwa juu ya picha kwa duara kuzunguka wachezaji, mistari ya mpira na mwendo wa polepole, kwa sauti ya Kiingereza, Kifaransa, Kiswahili na Kireno.",
         "Os dois gols de cabeça de Nuno Santos pelo Mamelodi Sundowns contra o Al-Ahli, e o gol de Saleh Abu Al-Shamat pelo Al-Ahli contra o Auckland FC, desenhados sobre as imagens com círculos nos jogadores, linhas da bola e câmera lenta, com narração em inglês, francês, suaíli e português.")},
 {"date": "2026-12-09", "pillar": "innovation",
  "href": {"en": DESK + "intercontinental-cup-2026/sun-ahl/#film", "fr": DESK + "fr/intercontinental-cup-2026/sun-ahl/#film",
           "sw": DESK + "sw/intercontinental-cup-2026/sun-ahl/#film", "pt": DESK + "pt/intercontinental-cup-2026/sun-ahl/#film"},
  "h": L("New on the desk: analysis films of the Intercontinental Cup goals",
         "Nouveau sur le desk : les films d'analyse des buts de la Coupe intercontinentale",
         "Mpya kwenye dawati: filamu za uchambuzi wa mabao ya Kombe la Intercontinental",
         "Novo na Central: filmes de análise dos gols da Copa Intercontinental"),
  "p": L("Every goal from Al-Ahli 1-0 Auckland FC and Mamelodi Sundowns 2-1 Al-Ahli, at real speed and then in slow motion, with a tactical reconstruction of the move and the key saves, chances and cards. In English, French, Kiswahili and Portuguese, on each match report of our Tournament Desk.",
         "Tous les buts d'Al-Ahli 1-0 Auckland FC et de Mamelodi Sundowns 2-1 Al-Ahli, à vitesse réelle puis au ralenti, avec la reconstitution tactique de l'action, ainsi que les arrêts, les occasions et les cartons décisifs. En anglais, français, kiswahili et portugais, sur chaque compte rendu de notre Desk Tournoi.",
         "Kila bao la Al-Ahli 1-0 Auckland FC na Mamelodi Sundowns 2-1 Al-Ahli, kwa kasi halisi kisha kwa mwendo wa polepole, pamoja na mchoro wa kimbinu wa jinsi shambulizi lilivyojengwa, na uokoaji, nafasi na kadi muhimu. Kwa Kiingereza, Kifaransa, Kiswahili na Kireno, kwenye kila ripoti ya mechi ya Dawati letu la Mashindano.",
         "Todos os gols de Al-Ahli 1 x 0 Auckland FC e Mamelodi Sundowns 2 x 1 Al-Ahli, em velocidade real e depois em câmera lenta, com a reconstrução tática da jogada e as defesas, chances e cartões decisivos. Em inglês, francês, suaíli e português, em cada relatório de partida da nossa Central do Torneio.")},
 {"date": "2026-12-08", "pillar": "innovation", "href": DESK + "intercontinental-cup-2026/",
  "h": L("FIFA Intercontinental Cup on the desk: Mamelodi Sundowns beat Al-Ahli 2-1",
         "Coupe intercontinentale de la FIFA sur le desk : Mamelodi Sundowns bat Al-Ahli 2-1",
         "Kombe la Intercontinental la FIFA kwenye dawati: Mamelodi Sundowns yaifunga Al-Ahli 2-1",
         "Copa Intercontinental da FIFA na Central: o Mamelodi Sundowns vence o Al-Ahli por 2 a 1"),
  "p": L("Our Tournament Desk now covers the FIFA Intercontinental Cup 2026, with both rounds played so far: Al-Ahli beat Auckland FC 1-0 in Jeddah, and Mamelodi Sundowns beat Al-Ahli 2-1 at Loftus Versfeld in Pretoria. Sundowns meet the winner of Toluca v Palmeiras in Doha on Saturday 12 December at 20:00 Doha time, and the winner of that match plays Paris Saint-Germain in the final on Wednesday 16 December. Match reports, team numbers and what each result means on our Tournament Desk.",
         "Notre Desk Tournoi couvre désormais la Coupe intercontinentale de la FIFA 2026, avec les deux tours déjà joués : Al-Ahli a battu Auckland FC 1-0 à Djeddah, et Mamelodi Sundowns a battu Al-Ahli 2-1 au Loftus Versfeld de Pretoria. Les Sundowns affronteront le vainqueur de Toluca-Palmeiras à Doha le samedi 12 décembre à 20 h, heure de Doha, et le vainqueur de ce match jouera la finale contre le Paris Saint-Germain le mercredi 16 décembre. Comptes rendus, chiffres des équipes et portée de chaque résultat sur notre Desk Tournoi.",
         "Dawati letu la Mashindano sasa linafuatilia Kombe la Intercontinental la FIFA 2026, likiwa na raundi zote mbili zilizochezwa hadi sasa: Al-Ahli iliifunga Auckland FC 1-0 mjini Jeddah, na Mamelodi Sundowns iliifunga Al-Ahli 2-1 katika uwanja wa Loftus Versfeld, Pretoria. Sundowns itakutana na mshindi wa Toluca dhidi ya Palmeiras mjini Doha Jumamosi 12 Desemba saa 20:00 kwa saa za Doha, na mshindi wa mechi hiyo atacheza na Paris Saint-Germain katika fainali Jumatano 16 Desemba. Ripoti za mechi, takwimu za timu na maana ya kila matokeo kwenye Dawati letu la Mashindano.",
         "Nossa Central do Torneio agora cobre a Copa Intercontinental da FIFA 2026, com as duas fases já disputadas: o Al-Ahli venceu o Auckland FC por 1 a 0 em Jidá, e o Mamelodi Sundowns venceu o Al-Ahli por 2 a 1 no Loftus Versfeld, em Pretória. O Sundowns enfrenta o vencedor de Toluca x Palmeiras em Doha no sábado, 12 de dezembro, às 20h no horário de Doha, e o vencedor desse jogo enfrenta o Paris Saint-Germain na final na quarta-feira, 16 de dezembro. Relatórios dos jogos, números das equipes e o que cada resultado significa na nossa Central do Torneio.")},
 {"date": "2026-12-08", "pillar": "innovation", "href": L("https://open.spotify.com/episode/3UqgeerTijUqYEZSA0tBZX", "https://open.spotify.com/episode/7y5BgE6XtMO6wzRTL4a5ww", "https://open.spotify.com/episode/5IzAtyzN7UYe5vSmtxaSbk", "https://open.spotify.com/episode/05ZODaxLu9aojFYuSS4qAT"),
  "h": L("New podcast episode: Why Manchester United fans blocked Carrington", "Nouvel épisode du podcast : pourquoi les supporters de Manchester United ont bloqué Carrington", "Kipindi kipya cha podikasti: Kwa nini mashabiki wa Manchester United walizuia Carrington", "Novo episódio do podcast: por que torcedores do Manchester United bloquearam Carrington"),
  "p": L("Deep Dive Into Soccer on why Manchester United fans blocked the club's Carrington training ground, out now in English, French, Kiswahili and Portuguese.", "Deep Dive Into Soccer sur les raisons pour lesquelles les supporters de Manchester United ont bloqué le centre d'entraînement de Carrington, disponible dès maintenant en anglais, en français, en kiswahili et en portugais.", "Deep Dive Into Soccer kuhusu kwa nini mashabiki wa Manchester United walizuia uwanja wa mazoezi wa klabu wa Carrington, sasa kinapatikana kwa Kiingereza, Kifaransa, Kiswahili na Kireno.", "Deep Dive Into Soccer sobre por que torcedores do Manchester United bloquearam o centro de treinamento de Carrington, já disponível em inglês, francês, suaíli e português.")},
 {"date": "2026-12-07", "pillar": "innovation", "href": DESK + "qatar-u17-2026/senegal/#mli-sen",
  "h": L("Quarter-finals: Senegal beat Mali on penalties and reach their first semi-final",
         "Quarts de finale : le Sénégal bat le Mali aux tirs au but et atteint sa première demi-finale",
         "Robo fainali: Senegal yaishinda Mali kwa penalti na kufika nusu fainali kwa mara ya kwanza",
         "Quartas de final: o Senegal vence o Mali nos pênaltis e chega à sua primeira semifinal"),
  "p": L("In the first all-African match of the tournament, Senegal played almost 80 minutes with ten men after a red card in the 11th minute. Mali led 2-0 at half-time through Djigui Koïta's free kick after 13 minutes and Issiaka Koné's goal after 40. Sega Mbodji scored a minute after the restart and equalised from the penalty spot five minutes into added time, his seventh goal of the tournament. Senegal won the shoot-out 6-5: Assane Sarr saved Mali's sixth kick and Jérome Albis scored the winner. Senegal meet Spain in the semi-finals on Thursday 10 December at 16:00 Doha time. In the other quarter-finals, Spain drew 2-2 with Argentina and won 4-3 on penalties, Italy drew 0-0 with Brazil and won 3-2 on penalties, and France beat Japan 1-0. Match reports and players to watch on our Tournament Desk.",
         "Dans le premier match 100 % africain du tournoi, le Sénégal a joué près de 80 minutes à dix après un carton rouge à la 11e minute. Le Mali menait 2-0 à la mi-temps grâce au coup franc de Djigui Koïta à la 13e minute et au but d'Issiaka Koné à la 40e. Sega Mbodji a réduit l'écart une minute après la reprise puis a égalisé sur penalty à la cinquième minute du temps additionnel, son septième but du tournoi. Le Sénégal a remporté la séance de tirs au but 6-5 : Assane Sarr a arrêté le sixième tir malien et Jérome Albis a marqué le tir de la victoire. Le Sénégal affrontera l'Espagne en demi-finale le jeudi 10 décembre à 16 h, heure de Doha. Dans les autres quarts de finale, l'Espagne a fait match nul 2-2 avec l'Argentine avant de s'imposer 4-3 aux tirs au but, l'Italie a fait match nul 0-0 avec le Brésil avant de s'imposer 3-2 aux tirs au but, et la France a battu le Japon 1-0. Comptes rendus et joueurs à suivre sur notre Desk Tournoi.",
         "Katika mechi ya kwanza ya mashindano kati ya timu mbili za Afrika, Senegal ilicheza karibu dakika 80 ikiwa na wachezaji kumi baada ya kadi nyekundu katika dakika ya 11. Mali iliongoza 2-0 hadi mapumziko kupitia mpira wa adhabu wa Djigui Koïta baada ya dakika 13 na bao la Issiaka Koné baada ya dakika 40. Sega Mbodji alifunga dakika moja baada ya kipindi cha pili kuanza na akasawazisha kwa penalti dakika tano ndani ya muda wa nyongeza, bao lake la saba katika mashindano. Senegal ilishinda mikwaju ya penalti 6-5: Assane Sarr aliokoa penalti ya sita ya Mali na Jérome Albis akafunga penalti ya ushindi. Senegal itakutana na Hispania katika nusu fainali Alhamisi 10 Desemba saa 16:00 kwa saa za Doha. Katika robo fainali nyingine, Hispania ilitoka sare ya 2-2 na Argentina na kushinda 4-3 kwa penalti, Italia ilitoka sare ya 0-0 na Brazil na kushinda 3-2 kwa penalti, na Ufaransa iliifunga Japan 1-0. Ripoti za mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "No primeiro jogo entre duas seleções africanas no torneio, o Senegal jogou quase 80 minutos com dez jogadores após um cartão vermelho aos 11 minutos. O Mali foi para o intervalo vencendo por 2 a 0, com gol de falta de Djigui Koïta aos 13 minutos e gol de Issiaka Koné aos 40. Sega Mbodji descontou um minuto após o reinício e empatou de pênalti aos cinco minutos dos acréscimos, seu sétimo gol no torneio. O Senegal venceu a disputa de pênaltis por 6 a 5: Assane Sarr defendeu a sexta cobrança do Mali e Jérome Albis converteu a cobrança da vitória. O Senegal enfrenta a Espanha na semifinal na quinta-feira, 10 de dezembro, às 16h no horário de Doha. Nas outras quartas de final, a Espanha empatou por 2 a 2 com a Argentina e venceu por 4 a 3 nos pênaltis, a Itália empatou por 0 a 0 com o Brasil e venceu por 3 a 2 nos pênaltis, e a França venceu o Japão por 1 a 0. Relatórios dos jogos e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-12-07", "pillar": "innovation", "href": L("https://open.spotify.com/episode/6rAYdSnm57QC0uWIbUV44f", "https://open.spotify.com/episode/2ql0Nk6uB9xNPUPaR8yNFR", "https://open.spotify.com/episode/5DhNhuMiu1WPYpgwF9VX0e", "https://open.spotify.com/episode/6kbyKNHiupKrzeEfm1m9fP"),
  "h": L("New podcast episode: How Manchester City hid 830 million", "Nouvel épisode du podcast : comment Manchester City a dissimulé 830 millions", "Kipindi kipya cha podikasti: Jinsi Manchester City ilivyoficha milioni 830", "Novo episódio do podcast: como o Manchester City escondeu 830 milhões"),
  "p": L("Deep Dive Into Soccer on how Manchester City hid 830 million, out now in English, French, Kiswahili and Portuguese.", "Deep Dive Into Soccer sur la façon dont Manchester City a dissimulé 830 millions, disponible dès maintenant en anglais, en français, en kiswahili et en portugais.", "Deep Dive Into Soccer kuhusu jinsi Manchester City ilivyoficha milioni 830, sasa kinapatikana kwa Kiingereza, Kifaransa, Kiswahili na Kireno.", "Deep Dive Into Soccer sobre como o Manchester City escondeu 830 milhões, já disponível em inglês, francês, suaíli e português.")},
 {"date": "2026-12-06", "pillar": "advisory", "href": CVD + "coaches/anthony-mwangi-muthee/",
  "h": L("Our first Coach CV is live: Anthony Mwangi Muthee",
         "Notre premier CV d'entraîneur est en ligne : Anthony Mwangi Muthee",
         "CV yetu ya kwanza ya Kocha iko hewani: Anthony Mwangi Muthee",
         "Nosso primeiro CV de treinador está no ar: Anthony Mwangi Muthee"),
  "p": L("Anthony Mwangi Muthee is the first coach on our CV Desk: more than 20 years in coaching, head coach in the Kenyan Premier League and National Super League, Kenyan Premier League Coach of the Month in May 2018 and a CAF C licence holder. His CV reads in English, French, Kiswahili and Brazilian Portuguese. Clubs, schools and families looking for a coach can message us on WhatsApp.",
         "Anthony Mwangi Muthee est le premier entraîneur de notre Bureau CV : plus de 20 ans d'expérience, entraîneur principal en Kenyan Premier League et en National Super League, élu entraîneur du mois de la Kenyan Premier League en mai 2018 et titulaire de la licence CAF C. Son CV se lit en anglais, en français, en kiswahili et en portugais du Brésil. Clubs, écoles et familles à la recherche d'un entraîneur peuvent nous écrire sur WhatsApp.",
         "Anthony Mwangi Muthee ni kocha wa kwanza kwenye Dawati letu la CV: zaidi ya miaka 20 ya ukocha, kocha mkuu katika Kenyan Premier League na National Super League, Kocha Bora wa Mwezi wa Kenyan Premier League Mei 2018 na mwenye leseni ya CAF C. CV yake inasomeka kwa Kiingereza, Kifaransa, Kiswahili na Kireno cha Brazili. Klabu, shule na familia zinazotafuta kocha zinaweza kututumia ujumbe kwa WhatsApp.",
         "Anthony Mwangi Muthee é o primeiro treinador na nossa Central de CV: mais de 20 anos como treinador, treinador principal na Kenyan Premier League e na National Super League, eleito Treinador do Mês da Kenyan Premier League em maio de 2018 e com licença CAF C. O CV dele pode ser lido em inglês, francês, suaíli e português do Brasil. Clubes, escolas e famílias que procuram um treinador podem nos chamar no WhatsApp.")},
 {"date": "2026-12-05", "pillar": "innovation", "href": L("https://open.spotify.com/episode/3SeoKxBIHycRROTwamlcEo", "https://open.spotify.com/episode/6wfxrEwo1YHe2ZzoJmQKxi", "https://open.spotify.com/episode/7lzaRMAM17xBDMK3Dfz3wG", "https://open.spotify.com/episode/0TsPzMLAUjcJ36XtfCA4TK"),
  "h": L("New podcast episode: How mathematics replaced intuition in football", "Nouvel épisode du podcast : comment les mathématiques ont remplacé l'intuition dans le football", "Kipindi kipya cha podikasti: Jinsi hisabati ilivyochukua nafasi ya angavu katika soka", "Novo episódio do podcast: como a matemática substituiu a intuição no futebol"),
  "p": L("Deep Dive Into Soccer on how mathematics and data have taken the place of gut feeling in football decisions, out now in English, French, Kiswahili and Portuguese.", "Deep Dive Into Soccer sur la façon dont les mathématiques et les données ont pris la place de l'intuition dans les décisions du football, disponible dès maintenant en anglais, en français, en kiswahili et en portugais.", "Deep Dive Into Soccer kuhusu jinsi hisabati na data zilivyochukua nafasi ya hisia katika maamuzi ya soka, sasa kinapatikana kwa Kiingereza, Kifaransa, Kiswahili na Kireno.", "Deep Dive Into Soccer sobre como a matemática e os dados tomaram o lugar da intuição nas decisões do futebol, já disponível em inglês, francês, suaíli e português.")},
 {"date": "2026-12-04", "pillar": "innovation", "href": DESK + "qatar-u17-2026/mali/#mli-ven",
  "h": L("Round of 16, day two: Mali beat Venezuela 2-0 and Senegal reach their first quarter-final",
         "Huitièmes de finale, deuxième jour : le Mali bat le Venezuela 2-0 et le Sénégal atteint son premier quart de finale",
         "Hatua ya 16 bora, siku ya pili: Mali yaifunga Venezuela 2-0 na Senegal yafika robo fainali kwa mara ya kwanza",
         "Oitavas de final, segundo dia: o Mali vence a Venezuela por 2 a 0 e o Senegal chega às suas primeiras quartas de final"),
  "p": L("Mali were 2-0 up at half-time against Venezuela: Ismaël Kamissoko scored after 30 minutes from Issiaka Koné's pass, and Yaya Niang finished Djigui Koïta's cross on a counter-attack after 42. Youssouf Sylla was sent off after 64 minutes, and ten-man Mali held on for a fifth win in five matches. Senegal beat Greece 1-0 with Sega Mbodji's fifth goal of the tournament, from Mouhamed Faye's long pass after 18 minutes, to reach their first U-17 World Cup quarter-final. Mali and Senegal meet on Monday 7 December at 18:00 Doha time, so Africa is sure of a semi-finalist. Elsewhere, Japan beat Colombia 2-1 and France beat Serbia 1-0 with a goal in stoppage time. Match reports and players to watch on our Tournament Desk.",
         "Le Mali menait 2-0 à la mi-temps face au Venezuela : Ismaël Kamissoko a marqué à la 30e minute sur une passe d'Issiaka Koné, et Yaya Niang a conclu un centre de Djigui Koïta en contre-attaque à la 42e. Youssouf Sylla a été exclu à la 64e minute, et le Mali, à dix, a tenu pour signer une cinquième victoire en cinq matchs. Le Sénégal a battu la Grèce 1-0 grâce au cinquième but de Sega Mbodji dans le tournoi, sur une longue passe de Mouhamed Faye à la 18e minute, et atteint son premier quart de finale de Coupe du monde U-17. Le Mali et le Sénégal s'affrontent le lundi 7 décembre à 18 h, heure de Doha : l'Afrique est donc assurée d'avoir un demi-finaliste. Dans les autres rencontres, le Japon a battu la Colombie 2-1 et la France a battu la Serbie 1-0 sur un but dans le temps additionnel. Comptes rendus et joueurs à suivre sur notre Desk Tournoi.",
         "Mali iliongoza 2-0 hadi mapumziko dhidi ya Venezuela: Ismaël Kamissoko alifunga baada ya dakika 30 kwa pasi ya Issiaka Koné, na Yaya Niang akamalizia krosi ya Djigui Koïta katika shambulio la kushtukiza baada ya dakika 42. Youssouf Sylla alitolewa kwa kadi nyekundu baada ya dakika 64, na Mali wakiwa kumi walishikilia ushindi wa tano katika mechi tano. Senegal iliifunga Ugiriki 1-0 kwa bao la tano la Sega Mbodji katika mashindano, kutokana na pasi ndefu ya Mouhamed Faye baada ya dakika 18, na kufika robo fainali ya Kombe la Dunia U-17 kwa mara ya kwanza. Mali na Senegal zinakutana Jumatatu 7 Desemba saa 18:00 kwa saa za Doha, kwa hiyo Afrika ina uhakika wa kuwa na timu katika nusu fainali. Katika mechi nyingine, Japan iliifunga Colombia 2-1 na Ufaransa iliifunga Serbia 1-0 kwa bao la muda wa nyongeza. Ripoti za mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "O Mali foi para o intervalo vencendo a Venezuela por 2 a 0: Ismaël Kamissoko marcou aos 30 minutos após passe de Issiaka Koné, e Yaya Niang completou o cruzamento de Djigui Koïta num contra-ataque aos 42. Youssouf Sylla foi expulso aos 64 minutos, e o Mali, com dez, segurou a quinta vitória em cinco jogos. O Senegal venceu a Grécia por 1 a 0 com o quinto gol de Sega Mbodji no torneio, após lançamento longo de Mouhamed Faye aos 18 minutos, e chegou às suas primeiras quartas de final de Copa do Mundo Sub-17. Mali e Senegal se enfrentam na segunda-feira, 7 de dezembro, às 18h no horário de Doha, então a África já tem vaga garantida na semifinal. Nos outros jogos, o Japão venceu a Colômbia por 2 a 1 e a França venceu a Sérvia por 1 a 0 com um gol nos acréscimos. Relatórios dos jogos e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-12-04", "pillar": "advisory", "href": "advisory/#u19",
  "h": L("New MatchIQ video: what one camera at a U19 match can tell a coach",
         "Nouvelle vidéo MatchIQ : ce qu'une seule caméra sur un match U19 peut apprendre à un entraîneur",
         "Video mpya ya MatchIQ: kile kamera moja kwenye mechi ya U19 inaweza kumweleza kocha",
         "Novo vídeo MatchIQ: o que uma única câmera num jogo Sub-19 pode mostrar a um treinador"),
  "p": L("From the club's own Pixellot recording we coded 473 events and cut them into a match story under 30 seconds long. The home side went a goal down, got into the final third 24 times to the visitors' 58, and still won 2-1 from two second-half corners, with 6 of their 7 shots on target. Watch it on our Advisory Services page. Want the same for your team? Send us your match on WhatsApp.",
         "À partir de l'enregistrement Pixellot du club, nous avons codé 473 actions et en avons tiré un récit du match de moins de 30 secondes. L'équipe à domicile a été menée, n'est entrée que 24 fois dans le dernier tiers contre 58 pour les visiteurs, et s'est quand même imposée 2-1 sur deux corners en deuxième période, avec 6 tirs cadrés sur 7. À voir sur notre page Services de conseil. Vous voulez la même chose pour votre équipe ? Envoyez-nous votre match sur WhatsApp.",
         "Kutoka kwenye rekodi ya Pixellot ya klabu tuliwekea alama matukio 473 na kuyakata kuwa hadithi ya mechi ya chini ya sekunde 30. Wenyeji walitanguliwa kufungwa, waliingia theluthi ya mwisho mara 24 dhidi ya 58 za wageni, na bado wakashinda 2-1 kwa kona mbili za kipindi cha pili, mashuti 6 kati ya 7 yakilenga lango. Itazame kwenye ukurasa wetu wa Huduma za Ushauri. Unataka kama hii kwa timu yako? Tutumie mechi yako kwa WhatsApp.",
         "A partir da gravação Pixellot do próprio clube, codificamos 473 lances e montamos uma história do jogo com menos de 30 segundos. O time da casa saiu perdendo, entrou no terço final 24 vezes contra 58 dos visitantes e ainda venceu por 2 a 1 com dois escanteios no segundo tempo, acertando o gol em 6 de 7 finalizações. Assista na nossa página de Serviços de consultoria. Quer o mesmo para o seu time? Envie o seu jogo pelo WhatsApp.")},
 {"date": "2026-12-03", "pillar": "innovation", "href": DESK + "qatar-u17-2026/morocco/#mar-bra",
  "h": L("Round of 16, day one: Brazil beat Morocco 2-0",
         "Huitièmes de finale, premier jour : le Brésil bat le Maroc 2-0",
         "Hatua ya 16 bora, siku ya kwanza: Brazil yaifunga Morocco 2-0",
         "Oitavas de final, primeiro dia: o Brasil vence o Marrocos por 2 a 0"),
  "p": L("Morocco held Brazil to 0-0 at half-time, with goalkeeper Adam Mouak making a string of saves. Brazil broke through after 74 minutes, when Lucca Caramico headed in Kauê Furquim's cross, and Rodrigo Júnior made it 2-0 a minute from time. Morocco go home after five matches and 12 goals; Brazil meet Italy in the quarter-finals on Monday 7 December. Elsewhere, Italy beat Belgium 2-0, Argentina beat Croatia 4-2 with a second-half hat-trick from Facundo Salinas, and Spain beat the Republic of Ireland 1-0. Mali and Senegal are Africa's last two and play on Friday 4 December, Mali against Venezuela and Senegal against Greece. Match reports and players to watch on our Tournament Desk.",
         "Le Maroc a tenu le Brésil en échec 0-0 à la mi-temps, grâce à une série d'arrêts de son gardien Adam Mouak. Le Brésil a fait la différence à la 74e minute, quand Lucca Caramico a repris de la tête un centre de Kauê Furquim, et Rodrigo Júnior a porté le score à 2-0 à une minute de la fin. Le Maroc rentre après cinq matchs et 12 buts ; le Brésil affrontera l'Italie en quarts de finale le lundi 7 décembre. Dans les autres rencontres, l'Italie a battu la Belgique 2-0, l'Argentine a battu la Croatie 4-2 grâce à un triplé de Facundo Salinas en seconde période, et l'Espagne a battu la République d'Irlande 1-0. Le Mali et le Sénégal sont les deux dernières équipes africaines en course et jouent le vendredi 4 décembre, le Mali contre le Venezuela et le Sénégal contre la Grèce. Comptes rendus et joueurs à suivre sur notre Desk Tournoi.",
         "Morocco iliizuia Brazil 0-0 hadi mapumziko, kipa Adam Mouak akiokoa mara kadhaa. Brazil ilipenya baada ya dakika 74, Lucca Caramico alipofunga kwa kichwa krosi ya Kauê Furquim, na Rodrigo Júnior akafanya 2-0 dakika moja kabla ya mwisho. Morocco inarudi nyumbani baada ya mechi tano na mabao 12; Brazil itakutana na Italia katika robo fainali Jumatatu 7 Desemba. Katika mechi nyingine, Italia iliifunga Ubelgiji 2-0, Argentina iliifunga Croatia 4-2 kwa hat-trick ya Facundo Salinas katika kipindi cha pili, na Hispania iliifunga Jamhuri ya Ireland 1-0. Mali na Senegal ndizo timu mbili za mwisho za Afrika na zinacheza Ijumaa 4 Desemba, Mali dhidi ya Venezuela na Senegal dhidi ya Ugiriki. Ripoti za mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "O Marrocos segurou o Brasil no 0 a 0 até o intervalo, com uma série de defesas do goleiro Adam Mouak. O Brasil abriu o placar aos 74 minutos, quando Lucca Caramico cabeceou para o gol o cruzamento de Kauê Furquim, e Rodrigo Júnior fez 2 a 0 a um minuto do fim. O Marrocos volta para casa depois de cinco jogos e 12 gols; o Brasil enfrenta a Itália nas quartas de final na segunda-feira, 7 de dezembro. Nos outros jogos, a Itália venceu a Bélgica por 2 a 0, a Argentina venceu a Croácia por 4 a 2 com um hat-trick de Facundo Salinas no segundo tempo, e a Espanha venceu a Irlanda por 1 a 0. Mali e Senegal são as duas últimas seleções africanas no torneio e jogam na sexta-feira, 4 de dezembro, o Mali contra a Venezuela e o Senegal contra a Grécia. Relatórios dos jogos e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-12-02", "pillar": "innovation", "href": L("https://open.spotify.com/episode/3deFo4oBuVi8sF1WuECfCf", "https://open.spotify.com/episode/62TJoLUDXDwl0Knj82koUf", "https://open.spotify.com/episode/2QLzFIs3DS4HF2m9c7xvkB", "https://open.spotify.com/episode/4LJt7T1uu7SghWVKJl5eYK"),
  "h": L("New podcast episode: Benni McCarthy's sacking as Kenya national football coach", "Nouvel épisode du podcast : le limogeage de Benni McCarthy, sélectionneur du Kenya", "Kipindi kipya cha podikasti: Kufutwa kazi kwa Benni McCarthy kama kocha wa timu ya taifa ya Kenya", "Novo episódio do podcast: a demissão de Benni McCarthy do comando da seleção do Quênia"),
  "p": L("Deep Dive Into Soccer on Benni McCarthy's sacking as coach of Kenya's national football team, out now in English, French, Kiswahili and Portuguese.", "Deep Dive Into Soccer sur le limogeage de Benni McCarthy, sélectionneur de l'équipe nationale du Kenya, disponible dès maintenant en anglais, en français, en kiswahili et en portugais.", "Deep Dive Into Soccer kuhusu kufutwa kazi kwa Benni McCarthy kama kocha wa timu ya taifa ya soka ya Kenya, sasa kinapatikana kwa Kiingereza, Kifaransa, Kiswahili na Kireno.", "Deep Dive Into Soccer sobre a demissão de Benni McCarthy do comando da seleção do Quênia, já disponível em inglês, francês, suaíli e português.")},
 {"date": "2026-12-01", "pillar": "innovation", "href": DESK + "qatar-u17-2026/mali/#mli-dom",
  "h": L("Round of 32, day two: Mali beat the Dominican Republic 4-1 and Senegal go through",
         "Seizièmes de finale, deuxième jour : le Mali bat la République dominicaine 4-1 et le Sénégal se qualifie",
         "Hatua ya 32 bora, siku ya pili: Mali yaifunga Jamhuri ya Dominika 4-1 na Senegal yafuzu",
         "Fase de 32, segundo dia: o Mali vence a República Dominicana por 4 a 1 e o Senegal avança"),
  "p": L("Mali were three goals up after 30 minutes against the Dominican Republic, through Djigui Koïta, Makan Sacko and Issiaka Koné, and Cheick Coulibaly added a fourth in stoppage time. Senegal beat Australia 2-0 after a goalless first half, with Sega Mbodji and Ibrahima Dione scoring six minutes apart. Mali meet Venezuela and Senegal meet Greece in the round of 16 on Friday 4 December. Egypt lost 2-1 to Colombia, Algeria 2-0 to Venezuela and Uganda 1-0 to France; all three go home. Mali, Senegal and Morocco, who face Brazil on Thursday 3 December, are Africa's three still in. Match reports and players to watch on our Tournament Desk.",
         "Le Mali menait 3-0 après 30 minutes contre la République dominicaine, grâce à Djigui Koïta, Makan Sacko et Issiaka Koné, et Cheick Coulibaly a ajouté un quatrième but dans le temps additionnel. Le Sénégal a battu l'Australie 2-0 après une première période sans but, avec des buts de Sega Mbodji et d'Ibrahima Dione à six minutes d'intervalle. Le Mali affrontera le Venezuela et le Sénégal la Grèce en huitièmes de finale le vendredi 4 décembre. L'Égypte a perdu 2-1 contre la Colombie, l'Algérie 2-0 face au Venezuela et l'Ouganda 1-0 contre la France ; les trois sont éliminés. Le Mali, le Sénégal et le Maroc, qui affronte le Brésil le jeudi 3 décembre, sont les trois équipes africaines encore en course. Comptes rendus et joueurs à suivre sur notre Desk Tournoi.",
         "Mali iliongoza kwa mabao matatu baada ya dakika 30 dhidi ya Jamhuri ya Dominika, kupitia Djigui Koïta, Makan Sacko na Issiaka Koné, na Cheick Coulibaly akaongeza la nne katika muda wa nyongeza. Senegal iliifunga Australia 2-0 baada ya kipindi cha kwanza bila bao, Sega Mbodji na Ibrahima Dione wakifunga ndani ya dakika sita. Mali itakutana na Venezuela na Senegal na Ugiriki katika hatua ya 16 bora Ijumaa 4 Desemba. Misri ilifungwa 2-1 na Colombia, Algeria 2-0 na Venezuela na Uganda 1-0 na Ufaransa; zote tatu zimetolewa. Mali, Senegal na Morocco, itakayocheza na Brazil Alhamisi 3 Desemba, ndizo timu tatu za Afrika zilizobaki. Ripoti za mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "O Mali abriu 3 a 0 em 30 minutos contra a República Dominicana, com gols de Djigui Koïta, Makan Sacko e Issiaka Koné, e Cheick Coulibaly fez o quarto nos acréscimos. O Senegal venceu a Austrália por 2 a 0 depois de um primeiro tempo sem gols, com Sega Mbodji e Ibrahima Dione marcando com seis minutos de diferença. O Mali enfrenta a Venezuela e o Senegal enfrenta a Grécia nas oitavas de final na sexta-feira, 4 de dezembro. O Egito perdeu por 2 a 1 para a Colômbia, a Argélia por 2 a 0 para a Venezuela e Uganda por 1 a 0 para a França; as três seleções estão eliminadas. Mali, Senegal e Marrocos, que enfrenta o Brasil na quinta-feira, 3 de dezembro, são as três seleções africanas ainda vivas. Relatórios dos jogos e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-11-30", "pillar": "innovation", "href": DESK + "qatar-u17-2026/morocco/#mar-chi",
  "h": L("Round of 32, day one: Morocco come from behind to beat Chile 4-1",
         "Seizièmes de finale, premier jour : le Maroc renverse le Chili 4-1",
         "Hatua ya 32 bora, siku ya kwanza: Morocco yatoka nyuma na kuifunga Chile 4-1",
         "Fase de 32, primeiro dia: o Marrocos vira sobre o Chile e vence por 4 a 1"),
  "p": L("Morocco went a goal down after eight minutes against Chile, winners of Group J, then scored four: Rami Lougmani, Anass El Khazri, Ismail El Aoud and Ibrahim Rabbaj, with two assists from Adam Soudi. They meet Brazil in the round of 16 on Thursday 3 December. Brazil beat Mozambique 5-0 after a goalless first half, and Côte d'Ivoire drew 0-0 with the Republic of Ireland and lost 4-2 on penalties; both go home. Match reports and players to watch on our Tournament Desk.",
         "Mené au bout de huit minutes par le Chili, vainqueur du groupe J, le Maroc a ensuite marqué quatre fois : Rami Lougmani, Anass El Khazri, Ismail El Aoud et Ibrahim Rabbaj, avec deux passes décisives d'Adam Soudi. Il affrontera le Brésil en huitièmes de finale le jeudi 3 décembre. Le Brésil a battu le Mozambique 5-0 après une première période sans but, et la Côte d'Ivoire a fait match nul 0-0 contre la République d'Irlande avant de s'incliner 4-2 aux tirs au but ; les deux sont éliminés. Comptes rendus et joueurs à suivre sur notre Desk Tournoi.",
         "Morocco ilifungwa bao baada ya dakika nane na Chile, washindi wa Kundi J, kisha ikafunga mabao manne: Rami Lougmani, Anass El Khazri, Ismail El Aoud na Ibrahim Rabbaj, Adam Soudi akitoa pasi mbili za mabao. Itakutana na Brazil katika hatua ya 16 bora Alhamisi 3 Desemba. Brazil iliifunga Msumbiji 5-0 baada ya kipindi cha kwanza bila bao, na Côte d'Ivoire ilitoka sare ya 0-0 na Jamhuri ya Ireland kisha ikafungwa 4-2 kwa penalti; zote mbili zimetolewa. Ripoti za mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "O Marrocos sofreu um gol aos oito minutos contra o Chile, vencedor do Grupo J, e depois marcou quatro: Rami Lougmani, Anass El Khazri, Ismail El Aoud e Ibrahim Rabbaj, com duas assistências de Adam Soudi. A seleção enfrenta o Brasil nas oitavas de final na quinta-feira, 3 de dezembro. O Brasil venceu Moçambique por 5 a 0 depois de um primeiro tempo sem gols, e a Costa do Marfim empatou por 0 a 0 com a Irlanda e perdeu por 4 a 2 nos pênaltis; as duas seleções estão eliminadas. Relatórios dos jogos e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-11-28", "pillar": "innovation", "href": L("https://open.spotify.com/episode/0WzkkQs7FMOe8zt84G0NAb", "https://open.spotify.com/episode/7CPJ4bl5i1LE6u1lhQCCPx", "https://open.spotify.com/episode/7tQ8p1MmrxjU7v5xAKNKwd", "https://open.spotify.com/episode/2xkebGV7m6tSrWeCgf2jnj"),
  "h": L("New podcast episode: Argentine football abuse scandal hits the Senate", "Nouvel épisode du podcast : le scandale des abus dans le football argentin atteint le Sénat", "Kipindi kipya cha podikasti: Kashfa ya unyanyasaji katika soka ya Argentina yafika Seneti", "Novo episódio do podcast: escândalo de abusos no futebol argentino chega ao Senado"),
  "p": L("Deep Dive Into Soccer on how the abuse scandal in Argentine football has reached the country's Senate, in English, French, Kiswahili and Portuguese.", "Deep Dive Into Soccer sur la façon dont le scandale des abus dans le football argentin est arrivé jusqu'au Sénat du pays, en anglais, français, kiswahili et portugais.", "Deep Dive Into Soccer kuhusu jinsi kashfa ya unyanyasaji katika soka ya Argentina ilivyofika katika Seneti ya nchi hiyo, kwa Kiingereza, Kifaransa, Kiswahili na Kireno.", "Deep Dive Into Soccer sobre como o escândalo de abusos no futebol argentino chegou ao Senado do país, em inglês, francês, suaíli e português.")},
 {"date": "2026-11-28", "pillar": "innovation", "href": DESK + "qatar-u17-2026/#results",
  "h": L("Round of 32: eight African sides, eight ties on 30 November and 1 December",
         "Seizièmes de finale : huit équipes africaines, huit matchs les 30 novembre et 1er décembre",
         "Hatua ya 32 bora: timu nane za Afrika, mechi nane tarehe 30 Novemba na 1 Desemba",
         "Fase de 32: oito seleções africanas, oito jogos em 30 de novembro e 1º de dezembro"),
  "p": L("Eight of Africa's ten nations are in the knockout rounds. Monday 30 November (Doha time): Brazil v Mozambique 16:00, Republic of Ireland v Côte d'Ivoire 17:30, Chile v Morocco 18:30. Tuesday 1 December: Mali v Dominican Republic and Australia v Senegal 15:30, Egypt v Colombia 18:00, Venezuela v Algeria and France v Uganda 18:30. A tie level after 90 minutes goes straight to penalties.",
         "Huit des dix nations africaines disputent la phase à élimination directe. Lundi 30 novembre (heure de Doha) : Brésil-Mozambique 16 h, République d'Irlande-Côte d'Ivoire 17 h 30, Chili-Maroc 18 h 30. Mardi 1er décembre : Mali-République dominicaine et Australie-Sénégal 15 h 30, Égypte-Colombie 18 h, Venezuela-Algérie et France-Ouganda 18 h 30. En cas d'égalité après 90 minutes, place directement aux tirs au but.",
         "Mataifa manane kati ya kumi ya Afrika yako kwenye hatua ya mtoano. Jumatatu 30 Novemba (saa za Doha): Brazil v Msumbiji 16:00, Jamhuri ya Ireland v Côte d'Ivoire 17:30, Chile v Morocco 18:30. Jumanne 1 Desemba: Mali v Jamhuri ya Dominika na Australia v Senegal 15:30, Misri v Colombia 18:00, Venezuela v Algeria na Ufaransa v Uganda 18:30. Mechi ikiwa sare baada ya dakika 90 inaenda moja kwa moja kwenye penalti.",
         "Oito das dez seleções africanas estão no mata-mata. Segunda-feira, 30 de novembro (horário de Doha): Brasil x Moçambique 16h, Irlanda x Costa do Marfim 17h30, Chile x Marrocos 18h30. Terça-feira, 1º de dezembro: Mali x República Dominicana e Austrália x Senegal 15h30, Egito x Colômbia 18h, Venezuela x Argélia e França x Uganda 18h30. Empate após 90 minutos vai direto para os pênaltis.")},
 {"date": "2026-11-27", "pillar": "innovation", "href": DESK + "qatar-u17-2026/algeria/",
  "h": L("Matchday 9: Algeria reach the knockout rounds for the first time",
         "Journée 9 : l'Algérie atteint la phase à élimination directe pour la première fois",
         "Siku ya 9: Algeria yafika hatua ya mtoano kwa mara ya kwanza",
         "Rodada 9: a Argélia chega ao mata-mata pela primeira vez"),
  "p": L("Algeria beat the Dominican Republic 1-0 and finish second in Group J, their first U-17 World Cup knockout round: Yacine Abed scored from Ramy Benkhiat's cut-back, his fourth goal, one in every group match. Tanzania lost 3-1 to the Republic of Ireland, with Luqman Mbalasalu scoring, and Cameroon lost 3-1 to Romania; both go home. Eight of Africa's ten nations reach the round of 32.",
         "L'Algérie a battu la République dominicaine 1-0 et termine deuxième du groupe J, sa première phase à élimination directe en Coupe du monde U-17 : Yacine Abed a marqué sur un centre en retrait de Ramy Benkhiat, son quatrième but, un à chaque match de groupe. La Tanzanie s'est inclinée 3-1 face à la République d'Irlande, avec un but de Luqman Mbalasalu, et le Cameroun a perdu 3-1 contre la Roumanie ; les deux sont éliminés. Huit des dix nations africaines sont en seizièmes de finale.",
         "Algeria iliifunga Jamhuri ya Dominika 1-0 na kumaliza ya pili katika Kundi J, mara yao ya kwanza kufika hatua ya mtoano ya Kombe la Dunia U-17: Yacine Abed alifunga kutokana na pasi ya nyuma ya Ramy Benkhiat, bao lake la nne, moja katika kila mechi ya kundi. Tanzania ilifungwa 3-1 na Jamhuri ya Ireland, Luqman Mbalasalu akifunga, na Cameroon ilifungwa 3-1 na Romania; zote mbili zimetolewa. Mataifa manane kati ya kumi ya Afrika yamefika hatua ya 32 bora.",
         "A Argélia venceu a República Dominicana por 1 a 0 e termina em segundo no Grupo J, seu primeiro mata-mata em Copas do Mundo Sub-17: Yacine Abed marcou após passe para trás de Ramy Benkhiat, seu quarto gol, um em cada jogo do grupo. A Tanzânia perdeu por 3 a 1 para a Irlanda, com gol de Luqman Mbalasalu, e Camarões perdeu por 3 a 1 para a Romênia; as duas seleções estão eliminadas. Oito das dez seleções africanas chegam à fase de 32.")},
 {"date": "2026-11-27", "pillar": "innovation", "href": DESK + "commission/",
  "h": L("Commission a tournament desk for your competition, at any level",
         "Commandez un desk pour votre compétition, à tous les niveaux",
         "Agiza dawati la mashindano kwa mashindano yako, katika ngazi yoyote",
         "Contrate uma central para a sua competição, em qualquer nível"),
  "p": L("The desk we run at the U-17 World Cup is now on offer for any football tournament, youth to senior, men's and women's, from schools and counties to federations: results, goal clips, match reports, scout cards and radars in four languages. The one requirement is video of every match; a recording after the final whistle is enough.",
         "Le desk que nous faisons vivre à la Coupe du monde U-17 est désormais proposé pour tout tournoi de football, des jeunes aux seniors, masculin comme féminin, des écoles et départements jusqu'aux fédérations : résultats, clips des buts, comptes rendus de match, fiches d'observation et radars en quatre langues. Une seule condition : la vidéo de chaque match ; un enregistrement après le coup de sifflet final suffit.",
         "Dawati tunaloliendesha kwenye Kombe la Dunia U-17 sasa linapatikana kwa mashindano yoyote ya soka, kuanzia vijana hadi wakubwa, wanaume na wanawake, kuanzia shule na kaunti hadi mashirikisho: matokeo, klipu za mabao, ripoti za mechi, kadi za wachezaji na rada kwa lugha nne. Sharti moja ni video ya kila mechi; rekodi baada ya filimbi ya mwisho inatosha.",
         "A central que fazemos na Copa do Mundo Sub-17 agora está disponível para qualquer torneio de futebol, da base ao profissional, masculino e feminino, de escolas e municípios a federações: resultados, vídeos dos gols, relatórios de jogo, relatórios de observação e radares em quatro idiomas. A única exigência é o vídeo de todos os jogos; uma gravação depois do apito final já basta.")},
 {"date": "2026-11-27", "pillar": "advisory", "href": CVD,
  "h": L("Our CV Desk is now in four languages",
         "Notre Bureau CV est désormais en quatre langues",
         "Dawati letu la CV sasa liko kwa lugha nne",
         "Nossa Central de CV agora está em quatro idiomas"),
  "p": L("Every CV Desk page, from the player, coach, scout and analyst desks to the sample CVs and forms, now reads in English, French, Kiswahili and Brazilian Portuguese.",
         "Chaque page du Bureau CV, des espaces joueurs, entraîneurs, recruteurs et analystes aux exemples de CV et aux formulaires, se lit désormais en anglais, en français, en kiswahili et en portugais du Brésil.",
         "Kila ukurasa wa Dawati la CV, kuanzia madawati ya wachezaji, makocha, watafuta vipaji na wachambuzi hadi mifano ya CV na fomu, sasa unasomeka kwa Kiingereza, Kifaransa, Kiswahili na Kireno cha Brazil.",
         "Todas as páginas da Central de CV, das áreas de jogadores, técnicos, olheiros e analistas aos modelos de CV e formulários, agora podem ser lidas em inglês, francês, suaíli e português do Brasil.")},
 {"date": "2026-11-26", "pillar": "innovation", "href": DESK + "qatar-u17-2026/mali/#mli-vie",
  "h": L("Matchday 8: Mali win every group match, and three more African sides go through",
         "Journée 8 : le Mali gagne tous ses matchs de groupe, et trois autres équipes africaines se qualifient",
         "Siku ya 8: Mali yashinda mechi zote za kundi, na timu nyingine tatu za Afrika zafuzu",
         "Rodada 8: o Mali vence todos os jogos do grupo, e mais três seleções africanas se classificam"),
  "p": L("Mali beat Vietnam 2-0 and win Group G with three wins from three, the first African side at this tournament to win every group match: Sanaba Keita, Player of the Match, and Djigui Koïta scored. Côte d'Ivoire beat Jamaica 3-1, with two goals from Koudougnon Drebo, Player of the Match, and finish second in Group E. Senegal drew 1-1 with Tajikistan and Morocco lost 2-0 to Spain; both finish second in their groups and are through to the round of 32. Match reports and players to watch on our Tournament Desk.",
         "Le Mali a battu le Vietnam 2-0 et remporte le groupe G avec trois victoires en trois matchs, première équipe africaine de ce tournoi à gagner tous ses matchs de groupe : Sanaba Keita, joueur du match, et Djigui Koïta ont marqué. La Côte d'Ivoire s'est imposée 3-1 face à la Jamaïque, avec un doublé de Koudougnon Drebo, joueur du match, et termine deuxième du groupe E. Le Sénégal a fait match nul 1-1 contre le Tadjikistan et le Maroc a perdu 2-0 face à l'Espagne ; tous deux terminent deuxièmes de leur groupe et se qualifient pour les seizièmes de finale. Comptes rendus et joueurs à suivre sur notre Desk Tournoi.",
         "Mali iliifunga Vietnam 2-0 na kushinda Kundi G kwa ushindi mara tatu katika mechi tatu, timu ya kwanza ya Afrika katika mashindano haya kushinda mechi zote za kundi: Sanaba Keita, Mchezaji Bora wa Mechi, na Djigui Koïta walifunga. Côte d'Ivoire iliifunga Jamaica 3-1, Koudougnon Drebo, Mchezaji Bora wa Mechi, akifunga mabao mawili, na inamaliza ya pili katika Kundi E. Senegal ilitoka sare ya 1-1 na Tajikistan na Morocco ilifungwa 2-0 na Hispania; zote mbili zinamaliza za pili katika makundi yao na zimefuzu hatua ya 32 bora. Ripoti za mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "O Mali venceu o Vietnã por 2 a 0 e fica com o Grupo G com três vitórias em três jogos, a primeira seleção africana deste torneio a vencer todos os jogos do grupo: Sanaba Keita, melhor em campo, e Djigui Koïta marcaram. A Costa do Marfim venceu a Jamaica por 3 a 1, com dois gols de Koudougnon Drebo, melhor em campo, e termina em segundo no Grupo E. O Senegal empatou por 1 a 1 com o Tajiquistão e o Marrocos perdeu por 2 a 0 para a Espanha; os dois terminam em segundo em seus grupos e estão classificados para a fase de 32. Relatórios dos jogos e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-11-26", "pillar": "innovation", "href": L("https://open.spotify.com/episode/09QAUUg75sILrbSENW98v3", "https://open.spotify.com/episode/2DdpxB1eD0ItLcpWTH3hQn", "https://open.spotify.com/episode/1EnzlD1AVwu7U0TWlDqwZl", "https://open.spotify.com/episode/4OBpsNm0prEH8KoTtPlON3"),
  "h": L("New podcast episode: How math replaced the soccer scout, the state of MLS analytics in 2026", "Nouvel épisode du podcast : comment les mathématiques ont remplacé le recruteur de football, l'état des statistiques en MLS en 2026", "Kipindi kipya cha podikasti: Jinsi hisabati ilivyochukua nafasi ya skauti wa soka, hali ya uchanganuzi wa MLS mwaka 2026", "Novo episódio do podcast: como a matemática substituiu o olheiro de futebol e o panorama da análise de dados na MLS em 2026"),
  "p": L("Deep Dive Into Soccer on how data analytics is changing scouting in Major League Soccer in 2026, in English, French, Kiswahili and Portuguese.", "Deep Dive Into Soccer sur la façon dont l'analyse de données transforme le recrutement en Major League Soccer en 2026, en anglais, français, kiswahili et portugais.", "Deep Dive Into Soccer kuhusu jinsi uchanganuzi wa takwimu unavyobadilisha usakaji wa vipaji katika Major League Soccer mwaka 2026, kwa Kiingereza, Kifaransa, Kiswahili na Kireno.", "Deep Dive Into Soccer sobre como a análise de dados está mudando a observação de jogadores na Major League Soccer em 2026, em inglês, francês, suaíli e português.")},
 {"date": "2026-11-25", "pillar": "innovation", "href": "https://afritechsports.github.io/tournament-desk/qatar-u17-2026/uganda/#uga-ncl",
  "h": L("Matchday 7: Uganda win 6-0 and reach the round of 32",
         "Journée 7 : l'Ouganda gagne 6-0 et rejoint les seizièmes de finale",
         "Siku ya 7: Uganda yashinda 6-0 na kufuzu hatua ya 32 bora",
         "Rodada 7: Uganda vence por 6 a 0 e chega à fase de 32"),
  "p": L("Uganda beat New Caledonia 6-0 for their first win at a U-17 World Cup and are through to the round of 32: captain Owen Mukisa scored a hat-trick. Egypt beat Panama 4-1, with two goals from Youssef Abdullah, and go through as second in Group A. Mozambique led Australia 2-0 and drew 2-2, finishing third in Group C on four points. Match reports and players to watch on our Tournament Desk.",
         "L'Ouganda a battu la Nouvelle-Calédonie 6-0, sa première victoire en Coupe du monde U-17, et se qualifie pour les seizièmes de finale : le capitaine Owen Mukisa a signé un triplé. L'Égypte s'est imposée 4-1 face au Panama, avec un doublé de Youssef Abdullah, et se qualifie à la deuxième place du groupe A. Le Mozambique menait 2-0 contre l'Australie et a fait match nul 2-2 ; il termine troisième du groupe C avec quatre points. Comptes rendus et joueurs à suivre sur notre Desk Tournoi.",
         "Uganda iliifunga New Caledonia 6-0, ushindi wao wa kwanza katika Kombe la Dunia U-17, na imefuzu hatua ya 32 bora: nahodha Owen Mukisa alifunga hat-trick. Misri iliifunga Panama 4-1, Youssef Abdullah akifunga mabao mawili, na imefuzu ikiwa ya pili katika Kundi A. Msumbiji iliongoza 2-0 dhidi ya Australia na ikatoka sare ya 2-2, ikimaliza ya tatu katika Kundi C ikiwa na pointi nne. Ripoti za mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "Uganda venceu a Nova Caledônia por 6 a 0, sua primeira vitória em Copas do Mundo Sub-17, e está classificada para a fase de 32: o capitão Owen Mukisa marcou três gols. O Egito venceu o Panamá por 4 a 1, com dois gols de Youssef Abdullah, e avança em segundo lugar no Grupo A. Moçambique abriu 2 a 0 contra a Austrália e empatou por 2 a 2, terminando em terceiro no Grupo C com quatro pontos. Relatórios dos jogos e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-11-24", "pillar": "innovation", "href": "https://afritechsports.github.io/tournament-desk/qatar-u17-2026/algeria/#alg-mne",
  "h": L("Matchday 6: Algeria win for the first time at a U-17 World Cup",
         "Journée 6 : première victoire de l'Algérie en Coupe du monde U-17",
         "Siku ya 6: Algeria yapata ushindi wa kwanza katika Kombe la Dunia U-17",
         "Rodada 6: a Argélia vence pela primeira vez em uma Copa do Mundo Sub-17"),
  "p": L("Algeria were behind at half-time and beat Montenegro 2-1, their first win at a U-17 World Cup: Yacine Abed scored a penalty and won it with a solo run nine minutes from time, three goals in two matches. Tanzania lost 1-0 to Brazil, who are through to the round of 32, and Cameroon lost 4-0 to Mexico after a goalless first half. Match reports and players to watch on our Tournament Desk.",
         "Menée à la pause, l'Algérie a battu le Monténégro 2-1 et signe sa première victoire en Coupe du monde U-17 : Yacine Abed a transformé un penalty puis offert la victoire sur une course en solitaire à neuf minutes de la fin. Il compte trois buts en deux matchs. La Tanzanie s'est inclinée 1-0 face au Brésil, qualifié pour les seizièmes de finale, et le Cameroun a perdu 4-0 contre le Mexique après une première période sans but. Comptes rendus et joueurs à suivre sur notre Desk Tournoi.",
         "Algeria walikuwa nyuma wakati wa mapumziko na wakaifunga Montenegro 2-1, ushindi wao wa kwanza katika Kombe la Dunia U-17: Yacine Abed alifunga penalti na bao la ushindi baada ya kukimbia peke yake dakika tisa kabla ya mwisho, mabao matatu katika mechi mbili. Tanzania ilipoteza 1-0 dhidi ya Brazil, ambayo imefuzu hatua ya 32 bora, na Cameroon ilifungwa 4-0 na Mexico baada ya kipindi cha kwanza bila mabao. Ripoti za mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.",
         "A Argélia perdia no intervalo e venceu Montenegro por 2 a 1, sua primeira vitória em Copas do Mundo Sub-17: Yacine Abed converteu um pênalti e decidiu com uma arrancada individual a nove minutos do fim, somando três gols em dois jogos. A Tanzânia perdeu para o Brasil por 1 a 0, e os brasileiros estão classificados para a fase de 32. Camarões perdeu para o México por 4 a 0 depois de um primeiro tempo sem gols. Relatórios dos jogos e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-11-23", "pillar": "innovation", "href": "https://afritechsports.github.io/tournament-desk/qatar-u17-2026/senegal/#sen-cub",
  "h": L("Matchday 5: Senegal score nine, Mali are Africa's first team into the round of 32", "Journée 5 : le Sénégal en marque neuf, le Mali est la première équipe africaine qualifiée pour les seizièmes de finale", "Siku ya 5: Senegal yafunga mabao tisa, Mali timu ya kwanza ya Afrika kufuzu hatua ya 32 bora", "Rodada 5: o Senegal marca nove e o Mali é a primeira seleção africana classificada para a fase de 32"),
  "p": L("Senegal beat Cuba 9-0, the biggest win in their U-17 World Cup history, with seven different scorers and Ibrahima Konté named Player of the Match. Mali came from behind to beat Belgium 2-1 and are the first African side through to the round of 32. Morocco fought back from 2-0 down to draw 2-2 with China PR, Rami Lougmani equalising in added time, and Côte d'Ivoire lost 2-1 to Italy. Match reports and players to watch on our Tournament Desk.", "Le Sénégal a battu Cuba 9-0, la plus large victoire de son histoire en Coupe du monde U-17, avec sept buteurs différents. Ibrahima Konté a été élu joueur du match. Le Mali, mené au score, a battu la Belgique 2-1 et devient la première équipe africaine qualifiée pour les seizièmes de finale. Le Maroc, mené 2-0, a arraché le 2-2 contre la Chine grâce à Rami Lougmani dans le temps additionnel, et la Côte d'Ivoire s'est inclinée 2-1 face à l'Italie. Comptes rendus et joueurs à suivre sur notre Desk Tournoi.", "Senegal iliifunga Cuba 9-0, ushindi mkubwa zaidi katika historia yao ya Kombe la Dunia U-17, kwa wafungaji saba tofauti, na Ibrahima Konté alitajwa Mchezaji Bora wa Mechi. Mali walitoka nyuma na kuifunga Ubelgiji 2-1, na kuwa timu ya kwanza ya Afrika kufuzu hatua ya 32 bora. Morocco walitoka nyuma kwa 2-0 na kutoka sare ya 2-2 na China, Rami Lougmani akisawazisha katika muda wa nyongeza, na Côte d'Ivoire ilipoteza 2-1 dhidi ya Italia. Ripoti za mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.", "O Senegal goleou Cuba por 9 a 0, a maior vitória da sua história em Copas do Mundo Sub-17, com sete jogadores diferentes marcando, e Ibrahima Konté foi eleito o melhor em campo. O Mali virou o jogo contra a Bélgica, venceu por 2 a 1 e é a primeira seleção africana classificada para a fase de 32. O Marrocos, que perdia por 2 a 0, empatou por 2 a 2 com a China, com gol de Rami Lougmani nos acréscimos, e a Costa do Marfim perdeu para a Itália por 2 a 1. Relatórios dos jogos e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-11-23", "pillar": "innovation", "href": L("https://open.spotify.com/episode/7MMHmgTWpP1562Z1SLYGRW", "https://open.spotify.com/episode/4XudMM6pslxpjEPhVbAFdP", "https://open.spotify.com/episode/2rmIs3W72OIcR9vX1xqQa3", "https://open.spotify.com/episode/7HAr2b9TpS1Pjb32ZdCVal"),
  "h": L("New podcast episode: Manchester United training drone investigation", "Nouvel épisode du podcast : enquête sur un drone à l'entraînement de Manchester United", "Kipindi kipya cha podikasti: Uchunguzi kuhusu droni ya mazoezi ya Manchester United", "Novo episódio do podcast: investigação sobre um drone no treino do Manchester United"),
  "p": L("Deep Dive Into Soccer on the investigation into a drone at Manchester United's training, in English, French, Kiswahili and Portuguese.", "Deep Dive Into Soccer sur l'enquête autour d'un drone à l'entraînement de Manchester United, en anglais, français, kiswahili et portugais.", "Deep Dive Into Soccer kuhusu uchunguzi wa droni kwenye mazoezi ya Manchester United, kwa Kiingereza, Kifaransa, Kiswahili na Kireno.", "Deep Dive Into Soccer sobre a investigação de um drone no treino do Manchester United, em inglês, francês, suaíli e português.")},
 {"date": "2026-11-22", "pillar": "innovation", "href": "https://afritechsports.github.io/tournament-desk/qatar-u17-2026/egypt/#egy-qat",
  "h": L("Matchday 4: Egypt beat the hosts, Uganda earn a first point", "Journée 4 : l'Égypte bat le pays hôte, premier point pour l'Ouganda", "Siku ya 4: Misri yawafunga wenyeji, Uganda yapata pointi ya kwanza", "Rodada 4: o Egito vence os donos da casa e Uganda conquista o primeiro ponto"),
  "p": L("Egypt beat Qatar 2-0, with captain Ahmed Safwat scoring after two minutes and named Player of the Match. Uganda drew 0-0 with Ecuador, and Mozambique lost 2-1 to Argentina, with Alírio Cuna Júnior's third goal of the tournament. Match reports and players to watch on our Tournament Desk.", "L'Égypte a battu le Qatar 2-0 : le capitaine Ahmed Safwat a marqué dès la 2e minute et a été élu joueur du match. L'Ouganda a fait 0-0 contre l'Équateur, et le Mozambique s'est incliné 2-1 face à l'Argentine malgré le troisième but d'Alírio Cuna Júnior dans le tournoi. Comptes rendus et joueurs à suivre sur notre Desk Tournoi.", "Misri iliifunga Qatar 2-0: nahodha Ahmed Safwat alifunga baada ya dakika mbili na kutajwa Mchezaji Bora wa Mechi. Uganda ilitoka sare ya 0-0 na Ecuador, na Msumbiji ilipoteza 2-1 dhidi ya Argentina licha ya bao la tatu la Alírio Cuna Júnior kwenye mashindano. Ripoti za mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.", "O Egito venceu o Catar por 2 a 0: o capitão Ahmed Safwat marcou aos dois minutos e foi eleito o melhor em campo. Uganda empatou por 0 a 0 com o Equador, e Moçambique perdeu por 2 a 1 para a Argentina, com o terceiro gol de Alírio Cuna Júnior no torneio. Relatórios dos jogos e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-11-21", "pillar": "innovation", "href": "https://afritechsports.github.io/tournament-desk/qatar-u17-2026/tanzania/#tan-crc",
  "h": L("Matchday 3: Tanzania fight back on their World Cup debut", "Journée 3 : la Tanzanie revient au score pour ses débuts en Coupe du monde", "Siku ya 3: Tanzania warudi kutoka nyuma katika mechi yao ya kwanza ya Kombe la Dunia", "Rodada 3: a Tanzânia busca o empate na estreia em Copas"),
  "p": L("Two down after 15 minutes, Tanzania drew 2-2 with Costa Rica: Faraji Kayanda scored twice and was Player of the Match. Algeria led Chile 2-0 before losing 4-2, and Cameroon lost 2-1 to Venezuela. Match reports and players to watch on our Tournament Desk.", "Menée 2-0 après un quart d'heure, la Tanzanie a arraché le 2-2 contre le Costa Rica : Faraji Kayanda a marqué deux fois et a été élu joueur du match. L'Algérie menait 2-0 contre le Chili avant de s'incliner 4-2, et le Cameroun a perdu 2-1 face au Venezuela. Comptes rendus et joueurs à suivre sur notre Desk Tournoi.", "Wakiwa nyuma 2-0 baada ya dakika 15, Tanzania walitoka sare ya 2-2 na Costa Rica: Faraji Kayanda alifunga mara mbili na kuwa Mchezaji Bora wa Mechi. Algeria iliongoza 2-0 dhidi ya Chile kabla ya kupoteza 4-2, na Cameroon ilipoteza 2-1 dhidi ya Venezuela. Ripoti za mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.", "Perdendo por 2 a 0 aos 15 minutos, a Tanzânia empatou por 2 a 2 com a Costa Rica: Faraji Kayanda marcou duas vezes e foi o melhor em campo. A Argélia vencia o Chile por 2 a 0, mas perdeu por 4 a 2, e Camarões perdeu para a Venezuela por 2 a 1. Relatórios dos jogos e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-11-20", "pillar": "innovation", "href": "https://afritechsports.github.io/tournament-desk/qatar-u17-2026/cote-divoire/#civ-uzb",
  "h": L("Matchday 2: a late winner for Côte d'Ivoire, big wins for Morocco and Mali", "Journée 2 : victoire au bout du suspense pour la Côte d'Ivoire, larges succès du Maroc et du Mali", "Siku ya 2: Bao la dakika za mwisho kwa Côte d'Ivoire, ushindi mkubwa kwa Morocco na Mali", "Rodada 2: vitória no fim para a Costa do Marfim e goleadas de Marrocos e Mali"),
  "p": L("Substitute Abass Luc Diarrassouba won it 2-1 for Côte d'Ivoire against Uzbekistan in the 88th minute. Morocco beat Fiji 6-0, Mali beat New Zealand 3-0, and ten-man Senegal drew 1-1 with Croatia. Match reports and players to watch on our Tournament Desk.", "Entré en jeu, Abass Luc Diarrassouba a offert la victoire 2-1 à la Côte d'Ivoire contre l'Ouzbékistan à la 88e minute. Le Maroc a battu les Fidji 6-0, le Mali la Nouvelle-Zélande 3-0, et le Sénégal, à dix, a fait 1-1 contre la Croatie. Comptes rendus et joueurs à suivre sur notre Desk Tournoi.", "Mchezaji wa akiba Abass Luc Diarrassouba aliipa Côte d'Ivoire ushindi wa 2-1 dhidi ya Uzbekistan dakika ya 88. Morocco iliifunga Fiji 6-0, Mali iliifunga New Zealand 3-0, na Senegal wakiwa pungufu walitoka sare ya 1-1 na Croatia. Ripoti za mechi na wachezaji wa kufuatilia kwenye Dawati letu la Mashindano.", "O reserva Abass Luc Diarrassouba deu a vitória por 2 a 1 à Costa do Marfim sobre o Uzbequistão aos 88 minutos. Marrocos fez 6 a 0 em Fiji, o Mali venceu a Nova Zelândia por 3 a 0, e o Senegal, com dez, empatou por 1 a 1 com a Croácia. Relatórios dos jogos e jogadores para acompanhar na nossa Central do Torneio.")},
 {"date": "2026-11-20", "pillar": "innovation", "href": "",
  "h": L("Our website is now in Brazilian Portuguese", "Notre site est maintenant en portugais du Brésil", "Tovuti yetu sasa iko kwa Kireno cha Brazili"),
  "p": L("Every page of Afritech Sports is now in English, French, Kiswahili and Brazilian Portuguese: choose Português at the top of any page.", "Toutes les pages d'Afritech Sports sont maintenant en anglais, en français, en kiswahili et en portugais du Brésil : choisissez Português en haut de chaque page.", "Kila ukurasa wa Afritech Sports sasa uko kwa Kiingereza, Kifaransa, Kiswahili na Kireno cha Brazili: chagua Português juu ya ukurasa wowote.")},
 {"date": "2026-11-20", "pillar": "innovation", "href": "https://afritechsports.github.io/tournament-desk/qatar-u17-2026/mozambique/#moz-den",
  "h": L("Matchday 1: Africa's first win comes from Mozambique", "Journée 1 : la première victoire africaine vient du Mozambique", "Siku ya 1: Ushindi wa kwanza wa Afrika umetoka kwa Msumbiji"),
  "p": L("Mozambique beat Denmark 4-0 in their first U-17 World Cup match. Egypt lost 1-2 to Greece with ten men, and Uganda lost 0-3 to Korea Republic. Results and next fixtures on our Tournament Desk, updated every day.", "Le Mozambique a battu le Danemark 4-0 pour son premier match de Coupe du monde U-17. L'Égypte s'est inclinée 1-2 face à la Grèce à dix, et l'Ouganda a perdu 0-3 contre la Corée du Sud. Résultats et prochains matchs sur notre Desk Tournoi, mis à jour chaque jour.", "Msumbiji waliifunga Denmark 4-0 katika mechi yao ya kwanza ya Kombe la Dunia U-17. Misri ilipoteza 1-2 dhidi ya Ugiriki ikiwa na wachezaji kumi, na Uganda ilipoteza 0-3 dhidi ya Korea Kusini. Matokeo na mechi zijazo kwenye Dawati letu la Mashindano, linalosasishwa kila siku.")},
 {"date": "2026-11-20", "pillar": "advisory", "href": "advisory/#final",
  "h": L("Our full report on Africa's first U-17 Women's World Cup title", "Notre rapport complet sur le premier titre de l'Afrique en Coupe du monde féminine U-17", "Ripoti yetu kamili kuhusu taji la kwanza la Afrika katika Kombe la Dunia la Wanawake U-17"),
  "p": L("Japan 1-2 Nigeria, FIFA U-17 Women's World Cup final: goals, phase read, player radars and next steps.", "Japon 1-2 Nigeria, finale de la Coupe du monde féminine U-17 de la FIFA : buts, lecture des phases, radars des joueuses et prochaines étapes.", "Japan 1-2 Nigeria, fainali ya Kombe la Dunia la Wanawake la FIFA U-17: mabao, uchambuzi wa awamu, rada za wachezaji na hatua zinazofuata.")},
 {"date": "2026-11-19", "pillar": "innovation", "href": "innovation/#desk",
  "h": L("Our Tournament Desk is live for the FIFA U-17 World Cup", "Notre Desk Tournoi est lancé pour la Coupe du monde U-17 de la FIFA", "Dawati letu la Mashindano limeanza kwa Kombe la Dunia la FIFA U-17"),
  "p": L("Following Africa's ten nations in Qatar from 19 November to 13 December.", "Nous suivons les dix nations africaines au Qatar du 19 novembre au 13 décembre.", "Tunafuatilia mataifa kumi ya Afrika nchini Qatar kuanzia 19 Novemba hadi 13 Desemba.")},
 {"date": "2026-11-19", "pillar": "innovation", "href": L("https://open.spotify.com/episode/7kEKR8CPpdEb0Wu4IZGDYy", "https://open.spotify.com/episode/1PNit57s9JOsxdWpyGnGlO", "https://open.spotify.com/episode/3lodCF2ZGPEteUscyXWYE7"),
  "h": L("New podcast episode: Sir Alex Ferguson, beyond the trophies", "Nouvel épisode du podcast : Sir Alex Ferguson, au-delà des trophées", "Kipindi kipya cha podikasti: Sir Alex Ferguson, zaidi ya vikombe"),
  "p": L("Deep Dive Into Soccer on Manchester United's Sir Alex Ferguson, in English, French, Kiswahili and Portuguese.", "Deep Dive Into Soccer sur Sir Alex Ferguson et Manchester United, en anglais, français, kiswahili et portugais.", "Deep Dive Into Soccer kuhusu Sir Alex Ferguson wa Manchester United, kwa Kiingereza, Kifaransa, Kiswahili na Kireno.")},
 {"date": "2026-11-18", "pillar": "innovation", "href": "",
  "h": L("Our new website is live", "Notre nouveau site est en ligne", "Tovuti yetu mpya iko hewani"),
  "p": L("Sports technology, advisory services and innovation in one place, in English, French and Kiswahili.", "Technologie sportive, services de conseil et innovation en un seul endroit, en anglais, français et kiswahili.", "Teknolojia ya michezo, huduma za ushauri na ubunifu mahali pamoja, kwa Kiingereza, Kifaransa na Kiswahili.")},
 {"date": "2026-11-17", "pillar": "innovation", "href": L("https://open.spotify.com/episode/4pHjVYv66DU6z8VkvGgE0r", "https://open.spotify.com/episode/55SRP1i6FX0zPcmSJy3oB7", "https://open.spotify.com/episode/3t42lVkoaP2RXIwghomlJr"),
  "h": L("New podcast episode: UEFA's war against FIFA President Infantino", "Nouvel épisode du podcast : la guerre de l'UEFA contre le président de la FIFA, Infantino", "Kipindi kipya cha podikasti: Vita vya UEFA dhidi ya Rais wa FIFA Infantino"),
  "p": L("Deep Dive Into Soccer on the fight between UEFA and FIFA's president, in English, French, Kiswahili and Portuguese.", "Deep Dive Into Soccer sur le bras de fer entre l'UEFA et le président de la FIFA, en anglais, français, kiswahili et portugais.", "Deep Dive Into Soccer kuhusu mvutano kati ya UEFA na rais wa FIFA, kwa Kiingereza, Kifaransa, Kiswahili na Kireno.")},
 {"date": "2026-11-17", "pillar": "advisory", "href": "https://afritechsports.github.io/cv-desk/scouts/alen-suljic/",
  "h": L("Our first Scout CV is live", "Notre premier CV de recruteur est en ligne", "CV yetu ya kwanza ya Mtafuta Vipaji iko hewani"),
  "p": L("Alen Suljić's Scout CV on our CV Desk, in English and French on the same page.", "Le CV de recruteur d'Alen Suljić sur notre CV Desk, en anglais et en français sur la même page.", "CV ya Mtafuta Vipaji ya Alen Suljić kwenye CV Desk yetu, kwa Kiingereza na Kifaransa kwenye ukurasa mmoja.")},
 {"date": "2026-11-16", "pillar": "advisory", "href": "https://afritechsports.github.io/cv-desk/",
  "h": L("Our CV Desk now has four desks", "Notre CV Desk compte désormais quatre espaces", "CV Desk yetu sasa ina madawati manne"),
  "p": L("Players, coaches, scouts and football data analysts each have their own desk to build a CV with us.", "Joueurs, entraîneurs, recruteurs et analystes de données ont chacun leur espace pour créer leur CV avec nous.", "Wachezaji, makocha, watafuta vipaji na wachambuzi wa takwimu za soka kila mmoja ana dawati lake la kutengeneza CV pamoja nasi.")},
 {"date": "2026-11-16", "pillar": "advisory", "href": "advisory/#education",
  "h": L("From Footage to Insight, Part 2, with FootLab", "From Footage to Insight, Partie 2, avec FootLab", "From Footage to Insight, Sehemu ya 2, pamoja na FootLab"),
  "p": L("FIFA training rewards, a live tagging session on a Kenyan match, and the January training programme.", "Indemnités de formation FIFA, annotation en direct d'un match kényan et le programme de formation de janvier.", "Fidia ya mafunzo ya FIFA, kuwekea alama mechi ya Kenya moja kwa moja, na programu ya mafunzo ya Januari.")},
 {"date": "2026-11-12", "pillar": "innovation", "href": L("https://open.spotify.com/episode/0ZxOcsELmFowgoEu0xYwtm", "https://open.spotify.com/episode/0qIrYJx33LUC2FkrrsWHZX", "https://open.spotify.com/episode/2AwgMNXd1zAQPCOK0Dpa7V"),
  "h": L('New podcast episode: The Ramon Vega FIFA presidential challenge', 'Nouvel épisode du podcast : le défi de Ramon Vega pour la présidence de la FIFA', 'Kipindi kipya cha podikasti: Changamoto ya Ramon Vega ya kugombea urais wa FIFA'),
  "p": L("Deep Dive Into Soccer on Ramon Vega's bid for the FIFA presidency, in English, French, Kiswahili and Portuguese.", 'Deep Dive Into Soccer sur la candidature de Ramon Vega à la présidence de la FIFA, en anglais, français, kiswahili et portugais.', 'Deep Dive Into Soccer kuhusu azma ya Ramon Vega kugombea urais wa FIFA, kwa Kiingereza, Kifaransa, Kiswahili na Kireno.')},
 {"date": "2026-11-10", "pillar": "innovation", "href": L("https://open.spotify.com/episode/5BDUsSpQ2EnKGKRgomxqgT", "https://open.spotify.com/episode/1VpZNuWJjbkS1kEAnLndMi", "https://open.spotify.com/episode/2vKJ3c4b4bPRE1S1zFCIHK"),
  "h": L('New podcast episode: AI revolution in sports analytics', "Nouvel épisode du podcast : la révolution de l'IA dans l'analyse sportive", 'Kipindi kipya cha podikasti: Mapinduzi ya akili bandia katika uchambuzi wa michezo'),
  "p": L('Deep Dive Into Soccer on how AI is changing football analysis, in English, French, Kiswahili and Portuguese.', "Deep Dive Into Soccer sur la façon dont l'IA transforme l'analyse du football, en anglais, français, kiswahili et portugais.", 'Deep Dive Into Soccer kuhusu jinsi akili bandia inavyobadilisha uchambuzi wa soka, kwa Kiingereza, Kifaransa, Kiswahili na Kireno.')},
 {"date": "2026-11-10", "pillar": "innovation", "href": L("https://open.spotify.com/episode/2ITDJfRSotz97EZWlkEEuF", "https://open.spotify.com/episode/2ZWzkU9uYmxolOrIZWljjI", "https://open.spotify.com/episode/33cceeGkoWyH6N8wtE82Md"),
  "h": L("New podcast episode: How Nigeria masterminded the Women's U-17 World Cup", 'Nouvel épisode du podcast : comment le Nigeria a orchestré la Coupe du monde féminine U-17', 'Kipindi kipya cha podikasti: Jinsi Nigeria ilivyopanga Kombe la Dunia la Wanawake U-17'),
  "p": L("Deep Dive Into Soccer on Nigeria's run at the Women's U-17 World Cup, in English, French, Kiswahili and Portuguese.", 'Deep Dive Into Soccer sur le parcours du Nigeria à la Coupe du monde féminine U-17, en anglais, français, kiswahili et portugais.', 'Deep Dive Into Soccer kuhusu safari ya Nigeria katika Kombe la Dunia la Wanawake U-17, kwa Kiingereza, Kifaransa, Kiswahili na Kireno.')},
]

PRIV = {
 "title": "Afritech Sports | Privacy",
 "h1": L("Privacy", "Confidentialité", "Faragha"),
 # Andrew, 17 Dec 2026 (free website check, Gatekeeper 5D): who handles details, how long we keep them, children's safety
 "body2": L(
  "<p>Who handles your details: messages you send reach us through WhatsApp or email, the details from “Tell us who you are” are kept in a private Google Sheet that only Afritech Sports can open, and visits are counted with GoatCounter, which records no names. We keep your details only as long as we need them to work with you, and delete them sooner if you ask.</p><p>Children's safety comes first. We create nothing for a player under 18, whether a CV, a record or a match profile, without the agreement of a parent or guardian, and we follow FIFA's rules on safeguarding children.</p>",
  "<p>Qui traite vos informations : les messages que vous envoyez nous parviennent par WhatsApp ou par e-mail, les informations de « Dites-nous qui vous êtes » sont conservées dans un Google Sheet privé que seule Afritech Sports peut ouvrir, et les visites sont comptées avec GoatCounter, qui n'enregistre aucun nom. Nous conservons vos informations uniquement le temps nécessaire pour travailler avec vous, et les supprimons plus tôt si vous le demandez.</p><p>La sécurité des enfants passe avant tout. Nous ne créons rien pour un joueur de moins de 18 ans, qu'il s'agisse d'un CV, d'un dossier ou d'un profil de match, sans l'accord d'un parent ou d'un tuteur, et nous suivons les règles de la FIFA en matière de protection des enfants.</p>",
  "<p>Nani anashughulikia taarifa zako: ujumbe unaotutumia unatufikia kupitia WhatsApp au barua pepe, taarifa za “Tuambie wewe ni nani” zinahifadhiwa kwenye Google Sheet ya faragha ambayo Afritech Sports pekee inaweza kuifungua, na ziara zinahesabiwa kwa GoatCounter, isiyorekodi majina. Tunahifadhi taarifa zako kwa muda tunaouhitaji tu ili kufanya kazi nawe, na tunazifuta mapema ukituomba.</p><p>Usalama wa watoto unatangulia. Hatutengenezi chochote kwa mchezaji aliye chini ya miaka 18, iwe CV, rekodi au wasifu wa mechi, bila idhini ya mzazi au mlezi, na tunafuata kanuni za FIFA za kuwalinda watoto.</p>",
  "<p>Quem trata seus dados: as mensagens que você envia chegam até nós por WhatsApp ou e-mail, os dados de “Conte quem você é” ficam numa planilha privada do Google que só a Afritech Sports pode abrir, e as visitas são contadas com o GoatCounter, que não registra nomes. Guardamos seus dados apenas pelo tempo necessário para trabalhar com você e os apagamos antes, se você pedir.</p><p>A segurança das crianças vem em primeiro lugar. Não criamos nada para um jogador menor de 18 anos, seja um currículo, um registro ou um perfil de jogo, sem a autorização de um dos pais ou responsável, e seguimos as regras da FIFA de proteção à criança.</p>"),
 # Course registrations (Andrew, 23 Dec 2026): matches the optional FootLab box on /course/
 "course": L(
  "<p>When you register for the From Footage to Analyst course, we keep the details you enter on the form. We use them to manage your place and to contact you about the course. We share your name and contact details (email address and WhatsApp number) with FootLab, our partner on this course, only if you tick the FootLab box on the form. That box is optional, and you can register without it. If you leave it empty, we do not share your details with FootLab. To change your mind at any time, email andrewrukidi@gmail.com.</p>",
  "<p>Lorsque vous vous inscrivez à la formation From Footage to Analyst, nous conservons les informations que vous saisissez dans le formulaire. Nous les utilisons pour gérer votre place et vous contacter au sujet de la formation. Nous communiquons votre nom et vos coordonnées (adresse e-mail et numéro WhatsApp) à FootLab, notre partenaire pour cette formation, uniquement si vous cochez la case FootLab du formulaire. Cette case est facultative et vous pouvez vous inscrire sans la cocher. Si vous la laissez vide, nous ne communiquons pas vos informations à FootLab. Pour changer d'avis à tout moment, écrivez à andrewrukidi@gmail.com.</p>",
  "<p>Unapojisajili kwa kozi ya From Footage to Analyst, tunahifadhi taarifa unazojaza kwenye fomu. Tunazitumia kusimamia nafasi yako na kuwasiliana nawe kuhusu kozi. Tunashiriki jina lako na mawasiliano yako (barua pepe na namba ya WhatsApp) na FootLab, mshirika wetu katika kozi hii, ikiwa tu utaweka alama kwenye kisanduku cha FootLab kwenye fomu. Kisanduku hicho si cha lazima, na unaweza kujisajili bila kukiwekea alama. Ukikiacha wazi, hatushiriki taarifa zako na FootLab. Ukitaka kubadilisha uamuzi wako wakati wowote, tuma barua pepe kwa andrewrukidi@gmail.com.</p>",
  "<p>Quando você se inscreve no curso From Footage to Analyst, guardamos os dados que você preenche no formulário. Usamos esses dados para administrar sua vaga e entrar em contato com você sobre o curso. Compartilhamos seu nome e seus dados de contato (e-mail e número de WhatsApp) com a FootLab, nossa parceira neste curso, somente se você marcar a caixa da FootLab no formulário. Essa caixa é opcional, e você pode se inscrever sem marcá-la. Se você a deixar vazia, não compartilhamos seus dados com a FootLab. Para mudar de ideia a qualquer momento, escreva para andrewrukidi@gmail.com.</p>"),
 "body": L(
  "<p>When you use “Tell us who you are”, we keep what you choose to send: who you are, your name, your email address or WhatsApp number, your team and league level, country, city, organisation, what you'd like to talk about, the page you were on and the language you used. We use it only to reply to you and to send you updates relevant to you. We never sell it or share it outside Afritech Sports Technology and Innovation Group Limited.</p><p>We also count visits without names, for example how many people read a page and from which country, so we know what is useful. No advertising cookies are used.</p><p>Players under 18 should ask a parent or guardian to contact us. To see, correct or delete what we hold about you, email andrewrukidi@gmail.com. We follow the Kenya Data Protection Act, 2019.</p>",
  "<p>Lorsque vous utilisez « Dites-nous qui vous êtes », nous conservons ce que vous choisissez d'envoyer : qui vous êtes, votre nom, votre adresse e-mail ou numéro WhatsApp, votre équipe et niveau de championnat, pays, ville, organisation, le sujet souhaité, la page consultée et la langue utilisée. Nous l'utilisons uniquement pour vous répondre et vous envoyer des nouvelles utiles. Nous ne le vendons jamais et ne le partageons pas en dehors d'Afritech Sports Technology and Innovation Group Limited.</p><p>Nous comptons aussi les visites sans noms, par exemple combien de personnes lisent une page et depuis quel pays. Aucun cookie publicitaire n'est utilisé.</p><p>Les joueurs de moins de 18 ans doivent demander à un parent ou tuteur de nous contacter. Pour consulter, corriger ou supprimer vos données, écrivez à andrewrukidi@gmail.com. Nous respectons la loi kényane de 2019 sur la protection des données.</p>",
  "<p>Unapotumia “Tuambie wewe ni nani”, tunahifadhi unachochagua kutuma: wewe ni nani, jina lako, barua pepe yako au namba yako ya WhatsApp, timu yako na kiwango cha ligi, nchi, mji, taasisi, unachotaka kuzungumzia, ukurasa uliokuwa na lugha uliyotumia. Tunavitumia tu kukujibu na kukutumia habari zinazokuhusu. Hatuviuzi wala kuvishiriki nje ya Afritech Sports Technology and Innovation Group Limited.</p><p>Pia tunahesabu ziara bila majina, kwa mfano watu wangapi walisoma ukurasa na kutoka nchi gani. Hatutumii vidakuzi vya matangazo.</p><p>Wachezaji walio chini ya miaka 18 wamwombe mzazi au mlezi awasiliane nasi. Kuona, kurekebisha au kufuta taarifa zako, tuma barua pepe kwa andrewrukidi@gmail.com. Tunafuata Sheria ya Kenya ya Ulinzi wa Data, 2019.</p>"),
}

# Final scores for each Matchday news item (motion cards: the scores count up once in view). Built from the Tournament Desk data.
NEWS_SCORES = {
"Intercontinental Cup final": [
{"h": {"en": "Paris Saint-Germain", "fr": "Paris Saint-Germain", "sw": "Paris Saint-Germain", "pt": "Paris Saint-Germain"}, "a": {"en": "Mamelodi Sundowns", "fr": "Mamelodi Sundowns", "sw": "Mamelodi Sundowns", "pt": "Mamelodi Sundowns"}, "hs": 2, "as": 0, "af": "a"}
],
"Final day": [
{"h": {"en": "Senegal", "fr": "Sénégal", "sw": "Senegal", "pt": "Senegal"}, "a": {"en": "France", "fr": "France", "sw": "Ufaransa", "pt": "França"}, "hs": 1, "as": 0, "af": "h"},
{"h": {"en": "Spain", "fr": "Espagne", "sw": "Hispania", "pt": "Espanha"}, "a": {"en": "Italy", "fr": "Italie", "sw": "Italia", "pt": "Itália"}, "hs": 1, "as": 3, "af": ""}
],
"FIFA Challenger Cup": [
{"h": {"en": "Palmeiras", "fr": "Palmeiras", "sw": "Palmeiras", "pt": "Palmeiras"}, "a": {"en": "Mamelodi Sundowns", "fr": "Mamelodi Sundowns", "sw": "Mamelodi Sundowns", "pt": "Mamelodi Sundowns"}, "hs": 0, "as": 0, "af": "a"}
],
"Semi-finals": [
{"h": {"en": "Spain", "fr": "Espagne", "sw": "Hispania", "pt": "Espanha"}, "a": {"en": "Senegal", "fr": "Sénégal", "sw": "Senegal", "pt": "Senegal"}, "hs": 0, "as": 0, "af": "a"},
{"h": {"en": "France", "fr": "France", "sw": "Ufaransa", "pt": "França"}, "a": {"en": "Italy", "fr": "Italie", "sw": "Italia", "pt": "Itália"}, "hs": 0, "as": 3, "af": ""}
],
"Intercontinental Cup, Derby of the Americas": [
{"h": {"en": "Palmeiras", "fr": "Palmeiras", "sw": "Palmeiras", "pt": "Palmeiras"}, "a": {"en": "Toluca", "fr": "Toluca", "sw": "Toluca", "pt": "Toluca"}, "hs": 2, "as": 1, "af": ""}
],
"Quarter-finals": [
{"h": {"en": "Mali", "fr": "Mali", "sw": "Mali", "pt": "Mali"}, "a": {"en": "Senegal", "fr": "Sénégal", "sw": "Senegal", "pt": "Senegal"}, "hs": 2, "as": 2, "af": "a"}
],
"Round of 16, day two": [
{"h": {"en": "Mali", "fr": "Mali", "sw": "Mali", "pt": "Mali"}, "a": {"en": "Venezuela", "fr": "Venezuela", "sw": "Venezuela", "pt": "Venezuela"}, "hs": 2, "as": 0, "af": "h"},
{"h": {"en": "Greece", "fr": "Grèce", "sw": "Ugiriki", "pt": "Grécia"}, "a": {"en": "Senegal", "fr": "Sénégal", "sw": "Senegal", "pt": "Senegal"}, "hs": 0, "as": 1, "af": "a"}
],
"Round of 16, day one": [
{"h": {"en": "Brazil", "fr": "Brésil", "sw": "Brazil", "pt": "Brasil"}, "a": {"en": "Morocco", "fr": "Maroc", "sw": "Morocco", "pt": "Marrocos"}, "hs": 2, "as": 0, "af": "a"}
],
"Round of 32, day two": [
{"h": {"en": "Mali", "fr": "Mali", "sw": "Mali", "pt": "Mali"}, "a": {"en": "Dominican Republic", "fr": "République dominicaine", "sw": "Jamhuri ya Dominika", "pt": "República Dominicana"}, "hs": 4, "as": 1, "af": "h"},
{"h": {"en": "Australia", "fr": "Australie", "sw": "Australia", "pt": "Austrália"}, "a": {"en": "Senegal", "fr": "Sénégal", "sw": "Senegal", "pt": "Senegal"}, "hs": 0, "as": 2, "af": "a"},
{"h": {"en": "Egypt", "fr": "Égypte", "sw": "Misri", "pt": "Egito"}, "a": {"en": "Colombia", "fr": "Colombie", "sw": "Colombia", "pt": "Colômbia"}, "hs": 1, "as": 2, "af": "h"},
{"h": {"en": "Venezuela", "fr": "Venezuela", "sw": "Venezuela", "pt": "Venezuela"}, "a": {"en": "Algeria", "fr": "Algérie", "sw": "Algeria", "pt": "Argélia"}, "hs": 2, "as": 0, "af": "a"},
{"h": {"en": "France", "fr": "France", "sw": "Ufaransa", "pt": "França"}, "a": {"en": "Uganda", "fr": "Ouganda", "sw": "Uganda", "pt": "Uganda"}, "hs": 1, "as": 0, "af": "a"}
],
"Round of 32, day one": [
{"h": {"en": "Brazil", "fr": "Brésil", "sw": "Brazil", "pt": "Brasil"}, "a": {"en": "Mozambique", "fr": "Mozambique", "sw": "Msumbiji", "pt": "Moçambique"}, "hs": 5, "as": 0, "af": "a"},
{"h": {"en": "Republic of Ireland", "fr": "République d'Irlande", "sw": "Jamhuri ya Ireland", "pt": "Irlanda"}, "a": {"en": "Côte d'Ivoire", "fr": "Côte d'Ivoire", "sw": "Côte d'Ivoire", "pt": "Costa do Marfim"}, "hs": 0, "as": 0, "af": "a"},
{"h": {"en": "Chile", "fr": "Chili", "sw": "Chile", "pt": "Chile"}, "a": {"en": "Morocco", "fr": "Maroc", "sw": "Morocco", "pt": "Marrocos"}, "hs": 1, "as": 4, "af": "a"}
],
"Matchday 9": [
{
"h": {
"en": "Republic of Ireland",
"fr": "République d'Irlande",
"sw": "Jamhuri ya Ireland",
"pt": "Irlanda"
},
"a": {
"en": "Tanzania",
"fr": "Tanzanie",
"sw": "Tanzania",
"pt": "Tanzânia"
},
"hs": 3,
"as": 1,
"af": "a"
},
{
"h": {
"en": "Algeria",
"fr": "Algérie",
"sw": "Algeria",
"pt": "Argélia"
},
"a": {
"en": "Dominican Republic",
"fr": "République dominicaine",
"sw": "Jamhuri ya Dominika",
"pt": "República Dominicana"
},
"hs": 1,
"as": 0,
"af": "h"
},
{
"h": {
"en": "Romania",
"fr": "Roumanie",
"sw": "Romania",
"pt": "Romênia"
},
"a": {
"en": "Cameroon",
"fr": "Cameroun",
"sw": "Cameroon",
"pt": "Camarões"
},
"hs": 3,
"as": 1,
"af": "a"
}
],
"Matchday 8": [
{
"h": {
"en": "Jamaica",
"fr": "Jamaïque",
"sw": "Jamaica",
"pt": "Jamaica"
},
"a": {
"en": "Côte d'Ivoire",
"fr": "Côte d'Ivoire",
"sw": "Côte d'Ivoire",
"pt": "Costa do Marfim"
},
"hs": 1,
"as": 3,
"af": "a"
},
{
"h": {
"en": "Tajikistan",
"fr": "Tadjikistan",
"sw": "Tajikistan",
"pt": "Tajiquistão"
},
"a": {
"en": "Senegal",
"fr": "Sénégal",
"sw": "Senegal",
"pt": "Senegal"
},
"hs": 1,
"as": 1,
"af": "a"
},
{
"h": {
"en": "Vietnam",
"fr": "Vietnam",
"sw": "Vietnam",
"pt": "Vietnã"
},
"a": {
"en": "Mali",
"fr": "Mali",
"sw": "Mali",
"pt": "Mali"
},
"hs": 0,
"as": 2,
"af": "a"
},
{
"h": {
"en": "Morocco",
"fr": "Maroc",
"sw": "Morocco",
"pt": "Marrocos"
},
"a": {
"en": "Spain",
"fr": "Espagne",
"sw": "Hispania",
"pt": "Espanha"
},
"hs": 0,
"as": 2,
"af": "h"
}
],
"Matchday 7": [
{
"h": {
"en": "Panama",
"fr": "Panama",
"sw": "Panama",
"pt": "Panamá"
},
"a": {
"en": "Egypt",
"fr": "Égypte",
"sw": "Misri",
"pt": "Egito"
},
"hs": 1,
"as": 4,
"af": "a"
},
{
"h": {
"en": "Australia",
"fr": "Australie",
"sw": "Australia",
"pt": "Austrália"
},
"a": {
"en": "Mozambique",
"fr": "Mozambique",
"sw": "Msumbiji",
"pt": "Moçambique"
},
"hs": 2,
"as": 2,
"af": "a"
},
{
"h": {
"en": "Uganda",
"fr": "Ouganda",
"sw": "Uganda",
"pt": "Uganda"
},
"a": {
"en": "New Caledonia",
"fr": "Nouvelle-Calédonie",
"sw": "New Caledonia",
"pt": "Nova Caledônia"
},
"hs": 6,
"as": 0,
"af": "h"
}
],
"Matchday 6": [
{
"h": {
"en": "Brazil",
"fr": "Brésil",
"sw": "Brazil",
"pt": "Brasil"
},
"a": {
"en": "Tanzania",
"fr": "Tanzanie",
"sw": "Tanzania",
"pt": "Tanzânia"
},
"hs": 1,
"as": 0,
"af": "a"
},
{
"h": {
"en": "Algeria",
"fr": "Algérie",
"sw": "Algeria",
"pt": "Argélia"
},
"a": {
"en": "Montenegro",
"fr": "Monténégro",
"sw": "Montenegro",
"pt": "Montenegro"
},
"hs": 2,
"as": 1,
"af": "h"
},
{
"h": {
"en": "Mexico",
"fr": "Mexique",
"sw": "Mexico",
"pt": "México"
},
"a": {
"en": "Cameroon",
"fr": "Cameroun",
"sw": "Cameroon",
"pt": "Camarões"
},
"hs": 4,
"as": 0,
"af": "a"
}
],
"Matchday 5": [
{
"h": {
"en": "Italy",
"fr": "Italie",
"sw": "Italia",
"pt": "Itália"
},
"a": {
"en": "Côte d'Ivoire",
"fr": "Côte d'Ivoire",
"sw": "Côte d'Ivoire",
"pt": "Costa do Marfim"
},
"hs": 2,
"as": 1,
"af": "a"
},
{
"h": {
"en": "Senegal",
"fr": "Sénégal",
"sw": "Senegal",
"pt": "Senegal"
},
"a": {
"en": "Cuba",
"fr": "Cuba",
"sw": "Cuba",
"pt": "Cuba"
},
"hs": 9,
"as": 0,
"af": "h"
},
{
"h": {
"en": "Mali",
"fr": "Mali",
"sw": "Mali",
"pt": "Mali"
},
"a": {
"en": "Belgium",
"fr": "Belgique",
"sw": "Ubelgiji",
"pt": "Bélgica"
},
"hs": 2,
"as": 1,
"af": "h"
},
{
"h": {
"en": "Morocco",
"fr": "Maroc",
"sw": "Morocco",
"pt": "Marrocos"
},
"a": {
"en": "China PR",
"fr": "Chine",
"sw": "China",
"pt": "China"
},
"hs": 2,
"as": 2,
"af": "h"
}
],
"Matchday 4": [
{
"h": {
"en": "Qatar",
"fr": "Qatar",
"sw": "Qatar",
"pt": "Catar"
},
"a": {
"en": "Egypt",
"fr": "Égypte",
"sw": "Misri",
"pt": "Egito"
},
"hs": 0,
"as": 2,
"af": "a"
},
{
"h": {
"en": "Argentina",
"fr": "Argentine",
"sw": "Argentina",
"pt": "Argentina"
},
"a": {
"en": "Mozambique",
"fr": "Mozambique",
"sw": "Msumbiji",
"pt": "Moçambique"
},
"hs": 2,
"as": 1,
"af": "a"
},
{
"h": {
"en": "Ecuador",
"fr": "Équateur",
"sw": "Ecuador",
"pt": "Equador"
},
"a": {
"en": "Uganda",
"fr": "Ouganda",
"sw": "Uganda",
"pt": "Uganda"
},
"hs": 0,
"as": 0,
"af": "a"
}
],
"Matchday 3": [
{
"h": {
"en": "Tanzania",
"fr": "Tanzanie",
"sw": "Tanzania",
"pt": "Tanzânia"
},
"a": {
"en": "Costa Rica",
"fr": "Costa Rica",
"sw": "Costa Rica",
"pt": "Costa Rica"
},
"hs": 2,
"as": 2,
"af": "h"
},
{
"h": {
"en": "Chile",
"fr": "Chili",
"sw": "Chile",
"pt": "Chile"
},
"a": {
"en": "Algeria",
"fr": "Algérie",
"sw": "Algeria",
"pt": "Argélia"
},
"hs": 4,
"as": 2,
"af": "a"
},
{
"h": {
"en": "Cameroon",
"fr": "Cameroun",
"sw": "Cameroon",
"pt": "Camarões"
},
"a": {
"en": "Venezuela",
"fr": "Venezuela",
"sw": "Venezuela",
"pt": "Venezuela"
},
"hs": 1,
"as": 2,
"af": "h"
}
],
"Matchday 2": [
{
"h": {
"en": "Côte d'Ivoire",
"fr": "Côte d'Ivoire",
"sw": "Côte d'Ivoire",
"pt": "Costa do Marfim"
},
"a": {
"en": "Uzbekistan",
"fr": "Ouzbékistan",
"sw": "Uzbekistan",
"pt": "Uzbequistão"
},
"hs": 2,
"as": 1,
"af": "h"
},
{
"h": {
"en": "Senegal",
"fr": "Sénégal",
"sw": "Senegal",
"pt": "Senegal"
},
"a": {
"en": "Croatia",
"fr": "Croatie",
"sw": "Croatia",
"pt": "Croácia"
},
"hs": 1,
"as": 1,
"af": "h"
},
{
"h": {
"en": "Mali",
"fr": "Mali",
"sw": "Mali",
"pt": "Mali"
},
"a": {
"en": "New Zealand",
"fr": "Nouvelle-Zélande",
"sw": "New Zealand",
"pt": "Nova Zelândia"
},
"hs": 3,
"as": 0,
"af": "h"
},
{
"h": {
"en": "Fiji",
"fr": "Fidji",
"sw": "Fiji",
"pt": "Fiji"
},
"a": {
"en": "Morocco",
"fr": "Maroc",
"sw": "Morocco",
"pt": "Marrocos"
},
"hs": 0,
"as": 6,
"af": "a"
}
],
"Matchday 1": [
{
"h": {
"en": "Egypt",
"fr": "Égypte",
"sw": "Misri",
"pt": "Egito"
},
"a": {
"en": "Greece",
"fr": "Grèce",
"sw": "Ugiriki",
"pt": "Grécia"
},
"hs": 1,
"as": 2,
"af": "h"
},
{
"h": {
"en": "Mozambique",
"fr": "Mozambique",
"sw": "Msumbiji",
"pt": "Moçambique"
},
"a": {
"en": "Denmark",
"fr": "Danemark",
"sw": "Denmark",
"pt": "Dinamarca"
},
"hs": 4,
"as": 0,
"af": "h"
},
{
"h": {
"en": "Korea Republic",
"fr": "Corée du Sud",
"sw": "Korea Kusini",
"pt": "Coreia do Sul"
},
"a": {
"en": "Uganda",
"fr": "Ouganda",
"sw": "Uganda",
"pt": "Uganda"
},
"hs": 3,
"as": 0,
"af": "a"
}
]
}

# ---------------------------------------------------------------- course registration page /course/ (Andrew, 21 Dec 2026, Gatekeeper 1D 2D 4D)
# "How did you hear about the course?" is required and is the registrant's own answer; it alone records who brought them in.
# The ?src= link parameter is only logged in Page, never used as credit (Andrew, 21 Dec 2026).
# Andrew, 21 Dec 2026 (G1B G2D G3): registrants choose who brought them in (FootLab, Afritech Sports, an Afritech coach or team member...)
# and may name the person who invited them, so whoever promotes most gets the recognition. FootLab sees a count only, never details,
# unless the learner agrees (Andrew, 23 Dec 2026): the required consent line names Afritech Sports only, and a second, optional box,
# never ticked in advance, lets a learner agree to Afritech Sports sharing their name and contact details with FootLab. It posts as
# footlab_ok = yes or no. Anything but yes, including the blank on registrations made before the box existed, means no: never share those.
# Fees are the list fees agreed with FootLab (KES 50,000 / US$390 / US$490). Payment details go out by WhatsApp and email,
# not on the page. Registrations post to the Activepieces flow "Course registration - From Footage to Analyst"
# (table "Course registrations - From Footage to Analyst (Jan 2027)", HubSpot contact), and are copied to the Sheet
# kept private to Afritech Sports.
COURSE_HOOK = "https://cloud.activepieces.com/api/v1/webhooks/s4D0ewxDQeLB78MG6kAG6"
CREG = {
 "line": L("Eight weeks live online: from match film to a coaching report.",
           "Huit semaines en direct, en ligne : du film de match au rapport pour le staff.",
           "Wiki nane moja kwa moja mtandaoni: kutoka video ya mechi hadi ripoti ya kocha.",
           "Oito semanas ao vivo, online: do vídeo do jogo ao relatório para o treinador."),
 "when": L("Mondays, 8 pm Nairobi time", "Le lundi, 20 h heure de Nairobi", "Kila Jumatatu, saa 2 usiku kwa saa za Nairobi", "Às segundas, 20h no horário de Nairóbi"),
 "title": "From Footage to Analyst: register for the online video analysis course | Afritech Sports",
 "desc": "Eight Monday evenings online with Afritech Sports and FootLab, from 11 January 2027. Film, tag and read a match, and turn it into a coaching report. Registration closes 4 January 2027.",
 "kick": L("Online video analysis course · Afritech Sports × FootLab", "Formation en ligne à l'analyse vidéo · Afritech Sports × FootLab",
           "Kozi ya mtandaoni ya uchambuzi wa video · Afritech Sports × FootLab", "Curso online de análise de vídeo · Afritech Sports × FootLab"),
 "lead": L("Eight Monday evenings online. You learn to film a match on a phone, tag it, read the game and turn the clips into a report a coach will use. For data analysts across Africa, and coaches who have just finished CAF C or CAF D.",
           "Huit lundis soir en ligne. Vous apprenez à filmer un match avec un téléphone, à le tagger, à lire le jeu et à transformer les séquences en un rapport qu'un entraîneur utilisera. Pour les analystes de données de toute l'Afrique et les entraîneurs qui viennent de terminer leur licence CAF C ou CAF D.",
           "Jioni nane za Jumatatu mtandaoni. Utajifunza kurekodi mechi kwa simu, kuiwekea alama, kusoma mchezo na kugeuza vipande vya video kuwa ripoti ambayo kocha atatumia. Kwa wachambuzi wa data barani Afrika na makocha waliomaliza mafunzo ya CAF C au CAF D hivi karibuni.",
           "Oito segundas-feiras à noite, online. Você aprende a filmar uma partida com o celular, codificar os lances, ler o jogo e transformar os lances num relatório que o treinador vai usar. Para analistas de dados de toda a África e treinadores que acabaram de concluir a licença CAF C ou CAF D."),
 "facts": [
  (L("Starts", "Début", "Inaanza", "Início"), L("Monday 11 January 2027", "Lundi 11 janvier 2027", "Jumatatu tarehe 11 Januari 2027", "Segunda-feira, 11 de janeiro de 2027")),
  (L("Classes", "Cours", "Madarasa", "Aulas"), L("Eight Mondays, 8–10 pm Nairobi time (5–7 pm GMT), live on Google Meet", "Huit lundis, de 20 h à 22 h heure de Nairobi (17 h à 19 h GMT), en direct sur Google Meet", "Jumatatu nane, saa 2–4 usiku kwa saa za Nairobi (saa 11–1 jioni GMT), moja kwa moja kwenye Google Meet", "Oito segundas-feiras, das 20h às 22h no horário de Nairóbi (17h às 19h GMT), ao vivo no Google Meet")),
  (L("Registration closes", "Clôture des inscriptions", "Usajili unafungwa", "Inscrições até"), L("Monday 4 January 2027", "Lundi 4 janvier 2027", "Jumatatu tarehe 4 Januari 2027", "Segunda-feira, 4 de janeiro de 2027")),
  (L("Certificate", "Certificat", "Cheti", "Certificado"), L("Joint certificate from Afritech Sports and FootLab", "Certificat commun Afritech Sports et FootLab", "Cheti cha pamoja cha Afritech Sports na FootLab", "Certificado conjunto da Afritech Sports e da FootLab")),
  (L("Places", "Places", "Nafasi", "Vagas"), L("Limited places in the first cohort", "Places limitées pour la première promotion", "Nafasi chache kwa kundi la kwanza", "Vagas limitadas na primeira turma")),
 ],
 "fee_h": L("Course fee", "Tarif de la formation", "Ada ya kozi", "Valor do curso"),
 "fees": [
  (L("In Kenya", "Au Kenya", "Nchini Kenya", "No Quênia"), "KES 50,000"),
  (L("Rest of Africa", "Reste de l'Afrique", "Afrika nyingine", "Restante da África"), "US$390"),
  (L("Outside Africa", "Hors d'Afrique", "Nje ya Afrika", "Fora da África"), "US$490"),
 ],
 "group": L("Registering several people from one club or organisation? Choose “A club or organisation” in the form and we’ll send you the group rate.",
            "Vous inscrivez plusieurs personnes d'un même club ou d'une même organisation ? Choisissez « Un club ou une organisation » dans le formulaire et nous vous enverrons le tarif de groupe.",
            "Unasajili watu kadhaa kutoka klabu au taasisi moja? Chagua “Klabu au taasisi” kwenye fomu na tutakutumia bei ya kikundi.",
            "Vai inscrever várias pessoas do mesmo clube ou organização? Escolha “Um clube ou organização” no formulário e enviaremos o valor para grupos."),
 "pay": L("Register now to hold your place. We’ll send payment details, including M-Pesa, by WhatsApp and email before the course starts.",
          "Inscrivez-vous dès maintenant pour réserver votre place. Nous vous enverrons les modalités de paiement, y compris M-Pesa, par WhatsApp et par e-mail avant le début de la formation.",
          "Jisajili sasa kushikilia nafasi yako. Tutakutumia maelezo ya malipo, pamoja na M-Pesa, kwa WhatsApp na barua pepe kabla kozi haijaanza.",
          "Inscreva-se agora para garantir sua vaga. Enviaremos os dados de pagamento, incluindo M-Pesa, por WhatsApp e e-mail antes do início do curso."),
 # the form asks "Does your laptop meet the minimum above?": this link sits above the form and leads to the table
 "lap_min": L("Laptop minimum", "Ordinateur : le minimum", "Kiwango cha chini cha kompyuta", "Computador: o mínimo"),
 "lap_h": L("Laptop you will need", "L'ordinateur qu'il vous faut", "Kompyuta utakayohitaji", "Computador necessário"),
 "lap_p": L("The analysis software runs on your own laptop. Check yours against this list before you register.",
            "Le logiciel d'analyse fonctionne sur votre propre ordinateur. Vérifiez le vôtre avec cette liste avant de vous inscrire.",
            "Programu ya uchambuzi inaendeshwa kwenye kompyuta yako mwenyewe. Linganisha yako na orodha hii kabla ya kujisajili.",
            "O programa de análise roda no seu próprio computador. Confira o seu com esta lista antes de se inscrever."),
 "lap_cols": (L("Part", "Élément", "Sehemu", "Item"), L("Minimum", "Minimum", "Kiwango cha chini", "Mínimo"), L("Recommended", "Recommandé", "Inayopendekezwa", "Recomendado")),
 "lap_rows": [
  (L("Operating system", "Système d'exploitation", "Mfumo wa uendeshaji", "Sistema operacional"),
   L("Windows 10 or newer (64-bit), or macOS 12 or newer", "Windows 10 ou plus récent (64 bits), ou macOS 12 ou plus récent", "Windows 10 au mpya zaidi (64-bit), au macOS 12 au mpya zaidi", "Windows 10 ou mais recente (64 bits), ou macOS 12 ou mais recente"),
   L("Windows 10 or newer (64-bit), or macOS 12 or newer", "Windows 10 ou plus récent (64 bits), ou macOS 12 ou plus récent", "Windows 10 au mpya zaidi (64-bit), au macOS 12 au mpya zaidi", "Windows 10 ou mais recente (64 bits), ou macOS 12 ou mais recente")),
  (L("Processor (CPU)", "Processeur (CPU)", "Prosesa (CPU)", "Processador (CPU)"),
   L("Intel i5-8259U or AMD Ryzen 3 3300X", "Intel i5-8259U ou AMD Ryzen 3 3300X", "Intel i5-8259U au AMD Ryzen 3 3300X", "Intel i5-8259U ou AMD Ryzen 3 3300X"),
   L("Intel i7 (6 cores or more) or AMD Ryzen 7", "Intel i7 (6 cœurs ou plus) ou AMD Ryzen 7", "Intel i7 (core 6 au zaidi) au AMD Ryzen 7", "Intel i7 (6 núcleos ou mais) ou AMD Ryzen 7")),
  (L("Graphics card (GPU)", "Carte graphique (GPU)", "Kadi ya michoro (GPU)", "Placa de vídeo (GPU)"),
   L("Intel UHD Graphics or AMD Radeon Vega 8", "Intel UHD Graphics ou AMD Radeon Vega 8", "Intel UHD Graphics au AMD Radeon Vega 8", "Intel UHD Graphics ou AMD Radeon Vega 8"),
   L("NVIDIA RTX 3060 or AMD RX 6600", "NVIDIA RTX 3060 ou AMD RX 6600", "NVIDIA RTX 3060 au AMD RX 6600", "NVIDIA RTX 3060 ou AMD RX 6600")),
  (L("Memory (RAM)", "Mémoire (RAM)", "Kumbukumbu (RAM)", "Memória (RAM)"),
   L("8 GB", "8 Go", "8 GB", "8 GB"), L("16 GB", "16 Go", "16 GB", "16 GB")),
  (L("Storage", "Stockage", "Hifadhi", "Armazenamento"),
   L("SSD, at least 256 GB", "SSD, au moins 256 Go", "SSD, angalau GB 256", "SSD, pelo menos 256 GB"),
   L("SSD, 512 GB", "SSD, 512 Go", "SSD, GB 512", "SSD, 512 GB")),
 ],
 "lap_note": L("The processor and graphics card matter most for how smoothly the software runs. Not sure about yours? Send us your laptop model on WhatsApp and we'll check it.",
               "Le processeur et la carte graphique comptent le plus pour la fluidité du logiciel. Vous n'êtes pas sûr du vôtre ? Envoyez-nous le modèle de votre ordinateur sur WhatsApp et nous le vérifierons.",
               "Prosesa na kadi ya michoro ndizo muhimu zaidi kwa programu kufanya kazi vizuri. Huna uhakika na yako? Tutumie modeli ya kompyuta yako kwa WhatsApp tutaiangalia.",
               "O processador e a placa de vídeo são o que mais pesa para o programa rodar bem. Não tem certeza sobre o seu? Mande o modelo do seu computador pelo WhatsApp e nós conferimos."),
 "f_lap": L("Does your laptop meet the minimum above?", "Votre ordinateur atteint-il le minimum ci-dessus ?", "Je, kompyuta yako inafikia kiwango cha chini hapo juu?", "Seu computador atende ao mínimo acima?"),
 "laps": [("Yes", L("Yes", "Oui", "Ndiyo", "Sim")), ("Not sure", L("Not sure", "Je ne sais pas", "Sina uhakika", "Não tenho certeza")), ("No", L("No", "Non", "Hapana", "Não"))],
 "form_h": L("Register for the first cohort", "Inscription à la première promotion", "Jisajili kwa kundi la kwanza", "Inscreva-se na primeira turma"),
 "f_name": L("Full name", "Nom complet", "Jina kamili", "Nome completo"),
 "f_email": L("Email", "E-mail", "Barua pepe", "E-mail"),
 "f_wa": L("WhatsApp number, with country code", "Numéro WhatsApp, avec l'indicatif du pays", "Namba ya WhatsApp, pamoja na msimbo wa nchi", "Número de WhatsApp, com o código do país"),
 "f_country": L("Country", "Pays", "Nchi", "País"),
 "f_city": L("City", "Ville", "Mji", "Cidade"),
 "f_org": L("Club, school or organisation (optional)", "Club, école ou organisation (facultatif)", "Klabu, shule au taasisi (si lazima)", "Clube, escola ou organização (opcional)"),
 "f_role": L("I am a", "Je suis", "Mimi ni", "Eu sou"),
 "roles": [("Data analyst", L("Data analyst", "Analyste de données", "Mchambuzi wa data", "Analista de dados")),
           ("Coach", L("Coach", "Entraîneur", "Kocha", "Treinador")),
           ("Scout", L("Scout", "Recruteur", "Skauti", "Olheiro")),
           ("Player", L("Player", "Joueur", "Mchezaji", "Jogador")),
           ("Student", L("Student", "Étudiant", "Mwanafunzi", "Estudante")),
           ("Other", L("Other", "Autre", "Nyingine", "Outro"))],
 "f_as": L("Registering for", "Inscription pour", "Ninasajili kwa ajili ya", "Inscrição para"),
 "as": [("Myself", L("Myself", "Moi-même", "Mimi mwenyewe", "Mim mesmo")),
        ("Club or organisation", L("A club or organisation", "Un club ou une organisation", "Klabu au taasisi", "Um clube ou organização"))],
 "f_seats": L("Number of places", "Nombre de places", "Idadi ya nafasi", "Número de vagas"),
 "f_heard": L("How did you hear about the course?", "Comment avez-vous connu la formation ?", "Ulisikiaje kuhusu kozi hii?", "Como você soube do curso?"),
 "heard": [("FootLab", "FootLab"), ("Afritech Sports", "Afritech Sports"),
           ("An Afritech Sports coach or team member", L("An Afritech Sports coach or team member", "Un entraîneur ou un membre de l'équipe Afritech Sports", "Kocha au mwanatimu wa Afritech Sports", "Um treinador ou membro da equipe Afritech Sports")),
           ("LinkedIn", "LinkedIn"), ("WhatsApp", "WhatsApp"),
           ("A friend or colleague", L("A friend or colleague", "Un ami ou un collègue", "Rafiki au mwenzangu", "Um amigo ou colega")),
           ("Other", L("Other", "Autre", "Nyingine", "Outro"))],
 "f_inv": L("Name of the person who invited you (optional)", "Nom de la personne qui vous a invité (facultatif)", "Jina la mtu aliyekualika (si lazima)", "Nome da pessoa que convidou você (opcional)"),
 "consent": L("I agree that Afritech Sports may keep these details and contact me about this course.",
              "J'accepte qu'Afritech Sports conserve ces informations et me contacte au sujet de cette formation.",
              "Nakubali Afritech Sports ihifadhi taarifa hizi na kuwasiliana nami kuhusu kozi hii.",
              "Concordo que a Afritech Sports guarde estes dados e entre em contato comigo sobre este curso."),
 "consent_fl": L("I also agree that Afritech Sports may share my name and contact details with FootLab, our partner on this course (optional).",
                 "J'accepte également qu'Afritech Sports communique mon nom et mes coordonnées à FootLab, notre partenaire pour cette formation (facultatif).",
                 "Pia nakubali Afritech Sports ishiriki jina langu na mawasiliano yangu na FootLab, mshirika wetu katika kozi hii (si lazima).",
                 "Também concordo que a Afritech Sports compartilhe meu nome e meus dados de contato com a FootLab, nossa parceira neste curso (opcional)."),
 "send": L("Register", "S'inscrire", "Jisajili", "Inscrever-me"),
 "ready_h": L("Before you register, please confirm", "Avant de vous inscrire, merci de confirmer", "Kabla ya kujisajili, tafadhali thibitisha", "Antes de se inscrever, confirme"),
 # Andrew, 28 Dec 2026: nothing taken for granted. All three are required, with the laptop answer, before the Register button works.
 "fee_ok": L("I have read the course fee for my country.",
             "J'ai lu le tarif de la formation pour mon pays.",
             "Nimesoma ada ya kozi kwa nchi yangu.",
             "Li o valor do curso para o meu país."),
 "wifi_ok": L("I have good, steady Wi-Fi for a two-hour live class every Monday.",
              "J'ai une bonne connexion Wi-Fi, stable, pour un cours en direct de deux heures chaque lundi.",
              "Nina Wi-Fi nzuri na thabiti kwa darasa la moja kwa moja la saa mbili kila Jumatatu.",
              "Tenho Wi-Fi bom e estável para uma aula ao vivo de duas horas toda segunda-feira."),
 "power_ok": L("If I have a power blackout, I will let Afritech Sports know on WhatsApp straight away.",
               "En cas de coupure de courant, je préviendrai Afritech Sports sur WhatsApp sans attendre.",
               "Umeme ukikatika, nitaijulisha Afritech Sports kwa WhatsApp mara moja.",
               "Se faltar energia, avisarei a Afritech Sports pelo WhatsApp imediatamente."),
 "err": L("Please fill in your name, email, WhatsApp number and country, say how you heard about the course, answer the laptop question, and tick the fee, Wi-Fi, power blackout and contact boxes.",
          "Merci d'indiquer votre nom, votre e-mail, votre numéro WhatsApp et votre pays, de préciser comment vous avez connu la formation, de répondre à la question sur l'ordinateur et de cocher les cases tarif, Wi-Fi, coupure de courant et contact.",
          "Tafadhali jaza jina, barua pepe, namba ya WhatsApp na nchi yako, chagua ulivyosikia kuhusu kozi, jibu swali la kompyuta, kisha weka alama kwenye visanduku vya ada, Wi-Fi, umeme kukatika na mawasiliano.",
          "Preencha seu nome, e-mail, número de WhatsApp e país, diga como soube do curso, responda à pergunta sobre o computador e marque as caixas de valor, Wi-Fi, falta de energia e contato."),
 "ok_h": L("Thank you, you’re registered.", "Merci, votre inscription est enregistrée.", "Asante, umesajiliwa.", "Obrigado, sua inscrição foi feita."),
 "ok_p": L("We’ll be in touch by WhatsApp and email with payment details and your joining link. Questions? Message us on WhatsApp.",
           "Nous vous contacterons par WhatsApp et par e-mail avec les modalités de paiement et votre lien de connexion. Des questions ? Écrivez-nous sur WhatsApp.",
           "Tutawasiliana nawe kwa WhatsApp na barua pepe na maelezo ya malipo na kiungo cha kujiunga. Una swali? Tuandikie WhatsApp.",
           "Entraremos em contato por WhatsApp e e-mail com os dados de pagamento e o link de acesso. Dúvidas? Fale conosco pelo WhatsApp."),
 "inn_dates": L("Starts Monday 11 January 2027 · registration closes Monday 4 January",
                "Début le lundi 11 janvier 2027 · inscriptions jusqu'au lundi 4 janvier",
                "Inaanza Jumatatu tarehe 11 Januari 2027 · usajili unafungwa Jumatatu tarehe 4 Januari",
                "Início na segunda-feira, 11 de janeiro de 2027 · inscrições até segunda-feira, 4 de janeiro"),
 "inn_reg": L("Register now", "S'inscrire maintenant", "Jisajili sasa", "Inscreva-se agora"),
 "back": L("Back to Innovation", "Retour à Innovation", "Rudi kwenye Ubunifu", "Voltar para Inovação"),
}

# ---------------------------------------------------------------- newest first, everywhere (Andrew, 23 Dec 2026)
# "Always the new info needs to be on top and the rest descending in that order." An item with no date stops the build.
NEWS = newest_first(NEWS, what="News list (NEWS)")
EVENTS = newest_first(EVENTS, "on", "workshops and webinars list (EVENTS)")
