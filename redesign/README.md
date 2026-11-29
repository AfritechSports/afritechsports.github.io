# Visual redesign (November 2026)

`build.py` builds the site from `content.py`, then calls `redesign/apply.py`, which lays the redesign over `out/`:

- `site.css`: the full stylesheet. Its last block, BRAND SYSTEM v6, is the rule book: navy + green, tinted backgrounds only, AA contrast, Anton + Montserrat, one type scale. See CLAUDE.md.
- `site_extra.js`: menu, roll-over text, showcase, galleries, videos, count-ups and the podcast player. It is appended to the generated `site.js`.
- `assets/`: fonts, media (videos and posters) and work (showcase, gallery and infographic images).
- `site_chrome.py`: the header, full-screen menu and phone action bar on every page.
- `build_home.py`: the homepage, in four languages. News still comes from `content.py` through `site.js`.
- `build_about.py`: the About us page.

To change homepage copy, edit `build_home.py`. To add news, edit `content.py` as before. Never skip `apply.py`: without it, the site goes back to the old design.

- `hero_photos.json`: the hero photo slot (order, four-language alt text, photos on hold).
- `assets/photos/`: Andrew's web-sized photos (WebP, under 250KB).
- Since v6 the homepage keeps only hero, live desk, pillars, "Who are you?" and "Talk to us"; `build_home.py` moves the other sections to their pillar pages (`MOVES`, run by `apply.py` after the About page is built).
