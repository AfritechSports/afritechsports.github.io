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
    for d in ("fonts", "media", "work"):
        shutil.copytree(HERE / "assets" / d, out / "assets" / d, dirs_exist_ok=True)
    # 2. inner pages: theme colour + font preload, technology slideshows
    for f in ["technology/index.html", "advisory/index.html", "innovation/index.html", "privacy/index.html"]:
        p = out / f; s = p.read_text(encoding="utf-8")
        if "theme-color" not in s: s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="theme-color" content="#0E1B3F">', 1)
        if "anton.woff2" not in s: s = s.replace("</head>", '<link rel="preload" href="../assets/fonts/anton.woff2" as="font" type="font/woff2" crossorigin>\n</head>', 1)
        p.write_text(s, encoding="utf-8")
    def gal(imgs):
        return '<div class="gal prodgal" data-gal>' + ''.join(f'<img class="g{" on" if n==0 else ""}" src="../{a}" alt="{b}" loading="lazy">' for n, (a, b) in enumerate(imgs)) + '<div class="gdots">' + ''.join(f'<i{" class=on" if n==0 else ""}></i>' for n in range(len(imgs))) + '</div></div>'
    p = out / "technology/index.html"; s = p.read_text(encoding="utf-8")
    s = re.sub(r'<img src="\.\./assets/img/insait\.jpg"[^>]*>', gal([("assets/work/g-insait-pitch.webp", "INSAIT JOY smart shin guards and the app, with young players training"), ("assets/work/g-insait-kit.webp", "INSAIT JOY kit: shin guards, trackers, case and charger"), ("assets/work/g-insait-report.webp", "INSAIT JOY session report on a phone")]), s, count=1)
    s = re.sub(r'<img src="\.\./assets/img/soccerbee\.jpg"[^>]*>', gal([("assets/work/g-soccerbee-set.webp", "Soccerbee GPS vest, pod and app"), ("assets/work/g-soccerbee-app.webp", "Soccerbee vest with the app open on a phone"), ("assets/work/g-soccerbee-vest.webp", "Soccerbee GPS vest")]), s, count=1)
    p.write_text(s, encoding="utf-8")
    # 3. header + full-screen menu everywhere, then the new homepage, then About (built from the technology shell), then its header
    runpy.run_path(str(HERE / "site_chrome.py"), run_name="__main__")
    runpy.run_path(str(HERE / "build_home.py"), run_name="__main__")
    runpy.run_path(str(HERE / "build_about.py"), run_name="__main__")
    runpy.run_path(str(HERE / "site_chrome.py"), run_name="__main__")
    # 4. sitemap gets the About page
    sm = out / "sitemap.xml"; t = sm.read_text(encoding="utf-8")
    if "/about/" not in t:
        t = t.replace("<url><loc>https://afritechsports.github.io/privacy/</loc></url>", "<url><loc>https://afritechsports.github.io/about/</loc></url><url><loc>https://afritechsports.github.io/privacy/</loc></url>")
        sm.write_text(t, encoding="utf-8")
    print("redesign applied")
