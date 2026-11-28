# Visual redesign (November 2026)

`build.py` builds the site from `content.py`, then calls `redesign/apply.py`, which lays the redesign over `out/`:

- `site.css`: the full stylesheet (Anton, Montserrat, Cormorant Garamond; Afritech green and navy).
- `site_extra.js`: menu, roll-over text, showcase, galleries, videos, count-ups and the podcast player. It is appended to the generated `site.js`.
- `assets/`: fonts, media (videos and posters) and work (showcase, gallery and infographic images).
- `site_chrome.py`: the header, full-screen menu and phone action bar on every page.
- `build_home.py`: the homepage, in four languages. News still comes from `content.py` through `site.js`.
- `build_about.py`: the About us page.

To change homepage copy, edit `build_home.py`. To add news, edit `content.py` as before. Never skip `apply.py`: without it, the site goes back to the old design.
