# Applies the Nov 2026 visual redesign on top of build.py's output (out/).
# Run automatically at the end of build.py. Order matters: assets, technology galleries, header/menu, homepage, About page.
import os, shutil, re, runpy, pathlib
HERE = pathlib.Path(__file__).resolve().parent

def apply(out):
    out = pathlib.Path(out)
    os.environ["SITE_OUT"] = str(out)
    # 1. stylesheet, script additions, fonts, media, work images
    shutil.copy(HERE / "site.css", out / "assets" / "site.css")
    with open(out / "assets" / "site.js", "a", encoding="utf-8") as f:
        f.write("\n" + (HERE / "site_extra.js").read_text(encoding="utf-8"))
    for d in ("fonts", "media", "work", "photos"):
        shutil.copytree(HERE / "assets" / d, out / "assets" / d, dirs_exist_ok=True)
    # 2. inner pages: theme colour + font preload, technology slideshows
    for f in ["technology/index.html", "advisory/index.html", "innovation/index.html", "privacy/index.html"]:
        p = out / f; s = p.read_text(encoding="utf-8")
        if "theme-color" not in s: s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="theme-color" content="#0E1B3F">', 1)
        if "anton.woff2" not in s: s = s.replace("</head>", '<link rel="preload" href="../assets/fonts/anton.woff2" as="font" type="font/woff2" crossorigin>\n</head>', 1)
        p.write_text(s, encoding="utf-8")
    ALT4 = {  # fr, sw, pt alt text for gallery photos (en is passed in gal())
        "technology_insait-joy-kit.webp": ("Kit INSAIT JOY : protège-tibias connectés, capteurs, étui et chargeur", "Seti ya INSAIT JOY: vilinda-muundi janja, vifaa vya kufuatilia, mfuko na chaja", "Kit INSAIT JOY: caneleiras inteligentes, sensores, estojo e carregador"),
        "g-insait-pitch.webp": ("Protège-tibias connectés INSAIT JOY et l’application, avec de jeunes joueurs à l’entraînement", "Vilinda-muundi janja vya INSAIT JOY na programu, wachezaji vijana mazoezini", "Caneleiras inteligentes INSAIT JOY e o aplicativo, com jovens jogadores no treino"),
        "g-insait-report.webp": ("Rapport de séance INSAIT JOY sur un téléphone", "Ripoti ya zoezi ya INSAIT JOY kwenye simu", "Relatório de sessão INSAIT JOY no celular"),
        "technology_soccerbee-club-player.webp": ("Un joueur de club sprinte balle au pied, le GPS Soccerbee affiche sa vitesse max", "Mchezaji wa klabu anakimbia na mpira, GPS ya Soccerbee ikionyesha kasi ya juu", "Um jogador de clube arranca com a bola, o GPS Soccerbee mostra a velocidade máxima"),
        "technology_soccerbee-youth-academy-player.webp": ("Un joueur d’académie en action, le GPS Soccerbee affiche vitesse, distance et charge", "Mchezaji wa akademia akicheza, GPS ya Soccerbee ikionyesha kasi, umbali na mzigo", "Um jogador de academia em ação, o GPS Soccerbee mostra velocidade, distância e carga"),
        "technology_soccerbee-vest-and-app.webp": ("Gilet GPS Soccerbee avec l’application ouverte sur un téléphone", "Fulana ya GPS ya Soccerbee na programu ikiwa wazi kwenye simu", "Colete GPS Soccerbee com o aplicativo aberto no celular"),
        "technology_soccerbee-pro2-kit.webp": ("Kit Soccerbee Bee Pro : traceur GPS, gilet et application de relecture", "Seti ya Soccerbee Bee Pro: kifaa cha GPS, fulana na programu ya marudio", "Kit Soccerbee Bee Pro: rastreador GPS, colete e app de replay"),
    }
    def a4(src, en):
        o = ALT4.get(src.rsplit("/", 1)[-1])
        return f' data-alt-en="{en}"' + (''.join(f' data-alt-{k}="{v}"' for k, v in zip(("fr", "sw", "pt"), o)) if o else '')
    def gal(imgs):
        return '<div class="gal prodgal" data-gal>' + ''.join(f'<img class="g{" on" if n==0 else ""}" src="../{a}" alt="{b}"{a4(a, b)} loading="lazy">' for n, (a, b) in enumerate(imgs)) + '<div class="gdots">' + ''.join(f'<i{" class=on" if n==0 else ""}></i>' for n in range(len(imgs))) + '</div></div>'
    p = out / "technology/index.html"; s = p.read_text(encoding="utf-8")
    s = re.sub(r'<img src="\.\./assets/img/insait\.jpg"[^>]*>', gal([("assets/photos/technology_insait-joy-kit.webp", "INSAIT JOY kit: smart shin guards, trackers, zipper case and charger"), ("assets/work/g-insait-pitch.webp", "INSAIT JOY smart shin guards and the app, with young players training"), ("assets/work/g-insait-report.webp", "INSAIT JOY session report on a phone")]), s, count=1)
    s = re.sub(r'<img src="\.\./assets/img/soccerbee\.jpg"[^>]*>', gal([("assets/photos/technology_soccerbee-club-player.webp", "A club player sprints with the ball, Soccerbee GPS showing top speed"), ("assets/photos/technology_soccerbee-youth-academy-player.webp", "An academy player in action, Soccerbee GPS showing speed, distance and load"), ("assets/photos/technology_soccerbee-vest-and-app.webp", "Soccerbee GPS vest with the app open on a phone"), ("assets/photos/technology_soccerbee-pro2-kit.webp", "Soccerbee Bee Pro kit: GPS tracker, vest and replay app")]), s, count=1)
    p.write_text(s, encoding="utf-8")
    p = out / "innovation/index.html"; s = p.read_text(encoding="utf-8")
    s = s.replace('<img src="../assets/img/desk.jpg" alt="Afritech Tournament Desk, FIFA U-17 World Cup Qatar 2026" loading="lazy">', '<img src="../assets/photos/tournament-desk_match-filming_KWPL.webp" alt="A reporter films and commentates on a league match from the touchline" loading="lazy" width="1600" height="1067">', 1)
    p.write_text(s, encoding="utf-8")
    # 3. header + full-screen menu everywhere, then the new homepage, then About (built from the technology shell), then its header
    runpy.run_path(str(HERE / "site_chrome.py"), run_name="__main__")
    home = runpy.run_path(str(HERE / "build_home.py"), run_name="__main__")
    runpy.run_path(str(HERE / "build_about.py"), run_name="__main__")
    # v6: sections that left the homepage go to their pillar pages (after About is built)
    home["relocate"]()
    runpy.run_path(str(HERE / "site_chrome.py"), run_name="__main__")
    # 4. sitemap gets the About page
    sm = out / "sitemap.xml"; t = sm.read_text(encoding="utf-8")
    if "/about/" not in t:
        t = t.replace("<url><loc>https://afritechsports.github.io/privacy/</loc></url>", "<url><loc>https://afritechsports.github.io/about/</loc></url><url><loc>https://afritechsports.github.io/privacy/</loc></url>")
        sm.write_text(t, encoding="utf-8")
    print("redesign applied")
