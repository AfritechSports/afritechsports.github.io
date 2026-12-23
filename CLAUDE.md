# Afritech Sports website: working rules

Live site: https://afritechsports.github.io/ (branch `main`). It is generated from this branch (`source`).
Method: change files here, run `python3 build.py` (it ends with `redesign/apply.py`), run `qa.py`, copy `out/` onto `main`, open a pull request for each branch. Andrew merges new features and new content himself. Claude may merge small fixes on its own (typos, broken links, re-builds of unchanged content) and then checks the live site (Andrew, 29 Nov 2026). Then check that GitHub Pages published.

## Four Sentences (every page must pass them and the stranger test)
- Who it's for: clubs, academies, players and parents, agents, federations and sports technology buyers, in Africa and worldwide.
- What they get: talent found, games read and technology working across African football.
- Why believe us: a Nairobi-based team doing live work you can open today (the U-17 World Cup Tournament Desk, the CV Desk and MatchIQ).
- One action: Talk to us on WhatsApp.

## Brand rules (settled by Andrew on 3 Dec 2026, applied to this site 4 Dec 2026; no further palette changes. The rule book is the "BRAND SYSTEM v7" and "v7" blocks in redesign/site.css)
### Colour
- One main colour, Afritech logo navy #041448, and one accent, Afritech blue #006CD2. The Afritech logo on every page. No orange, teal, gold or green accents.
- NEVER plain white or plain black backgrounds, anywhere, in any Afritech work. Light areas are tints: #EEF1F7 (page), #E4EAF3 (cards), #E6F0FA (blue band). Dark areas use logo navy #041448 (footer too), with surfaces on navy as white at 6 to 10 % opacity.
- Blue text on light tints is #0059AD (6.1:1); blue text on navy is #7DB8F2 (8.4:1); never #006CD2 as text on navy (3.4:1). Button text on blue is white.
- All text passes WCAG AA (4.5:1 body, 3:1 large). Kept for meaning only: chart series colours, the red error and loss state, and colours inside screenshots of our own work.
- The shared top bar uses the same two colours on all four sites: this site, the Tournament Desk, the CV Desk and MatchIQ.

### Type
- Montserrat only (self-hosted woff2 in redesign/assets/fonts, SIL OFL 1.1). Never Inter, Anton or any other family.
- Titles in Montserrat 800, sentence case. Scale, phone first: h1 clamp(34px, 5.6vw, 64px); h2 clamp(26px, 3.6vw, 42px); h3 19-23px bold; lead 18-21px; body 17px on phones and 18px from 900px, line height 1.65; labels 13px bold caps; buttons 15px bold.
- Body text is never under 16px on a phone.

### Navigation (4 Dec 2026, gate 6D)
- One menu bar on every page (redesign/site_chrome.py): Home · What we do ▾ (the three pillars and their services, each linking to its section) · Our desks ▾ (Intercontinental Cup Desk, U-17 Tournament Desk, 1. HNL Juniori Desk, CV Desk, MatchIQ) · News · About us · language ▾ · Talk to us. Phones get the same groups in the Menu panel, and the bottom bar holds Home, Free match read and Talk to us (Andrew, 16 Dec 2026, Gatekeeper 1D; Free match read opens the WhatsApp picker with that topic).
- A link to a section inside a folded block opens the fold (site_extra.js), so old links such as advisory/#cv keep working.
- The menu bar shows on every laptop and desktop from 900px wide (compact from 900 to 1079px); the Menu button with its word "Menu" is only for narrower screens (Andrew, 16 Dec 2026: "the desktop has no menu bar"). Check 900, 1000, 1080 and 1280px in all five languages after any change to the bar.

### Pillar pages (4 Dec 2026, gate 7D)
- Six blocks, in this order (redesign/declutter.py): hero; What we do (one line per service, opened for the detail); Proof (3 to 6 pieces, more folded under "More of our work"); four steps; "Who are you?" shortcut; one "Talk to us".
- News items, scores and podcast episodes live on the News page (/news/, built by build_news() in build.py): the latest five in full, older items folded by month. Nothing is deleted, only moved or folded.

### Layout and buttons
- Buttons in one list are the same size and share one edge. On phones they stack full width; from 900px they sit on an equal-width grid.
- Cards in a row are equal height and their buttons sit on the same bottom line.
- Check every change at 390px, 768px and 1280px in all four languages (French and Portuguese run longest).

### Photos
- Football first. Use Andrew's own real photos. No FIFA, broadcaster or other people's copyrighted images (broadcast frames are out, including stills from match footage).
- No AI-generated or fake-looking faces. No scene that puts a real league, club or federation's name on something that did not happen.
- No identifiable under-18 players unless Andrew confirms consent; prefer wide shots, action from a distance, equipment, coaches, adults and training scenes.
- WebP, about 1000px wide, under 250KB each (GitHub storage is limited). Alt text in all four languages (data-alt-en/fr/sw/pt; the page script swaps it with the language).
- Hero photo slot: redesign/hero_photos.json. Add a hero-N_*.webp (or list any approved photo already in redesign/assets/photos/) with four-language alt text. No code changes. "hold" lists photos kept off the site.
- The home hero rotates several approved photos plus one slide for each news item from the last 7 days (gate 9D): a news slide, such as a new CV or a match report, stays only as long as its news item, then drops out on its own.
- Parked (29 Nov 2026, look AI-generated): hero-1, hero-2, hero-3, advisory_analysts-pitchside-review, tournament-desk_match-filming_KWPL, technology_soccerbee-club-player. Removed: technology_soccerbee-youth-academy-player. hero-4 held until ownership is confirmed. They stay in Andrew's Drive folder "Afritech Sports site photos".
- No stock photo is licensed or bought without Andrew's yes in the chat.
- Supplier product photos (Andrew, 6 Dec 2026): photos from the makers' own sites (soccerbee.me, insaitjoy.com) may be used for Sports Technology. No identifiable under-18 faces, no other club or league logos.
- The home page Sports Technology card photo rotates every Monday (Doha time), Soccerbee and INSAIT JOY in turn, so each photo stays a full week: redesign/tech_photos.json (order, start date, alt text in four languages). The build picks the week's photo and the page script moves it on if the site is not rebuilt.

### Animation (calm, 4 Dec 2026, gate 9D)
- Subtle only: soft fade-and-rise on scroll (once), stat numbers count up once, hero crossfade every 7 seconds with a pause button, which also stops while the pointer or focus is on it.
- The live bar scrolls slowly (about 22 seconds per item) and stops while someone reads it (hover, keyboard focus, or a finger on it).
- Nothing flashes, bounces, pulses or loops for attention. Respect prefers-reduced-motion (no crossfade, no ticker scroll; the live bar can be swiped instead).
- Keep pages fast on a phone over mobile data.

## Content rules
- Third parties only in source lines (Andrew, 10 Dec 2026, Gatekeeper 1D): data providers, broadcasters and outlets used as a source are named only in a `<p class="src">` source line or a Sources section, never in body text. Competition names, rules (training rewards, the Clearing House paying clubs), news about FIFA itself and the "Not affiliated" disclaimer are fine. `scripts/source_names_check.py` (same file as the desk's `tools/source_names_check.py`) runs at the end of `build.py` and stops the build otherwise.
- Homepage holds only, in this order: the course block (From Footage to Analyst, first thing under the header until registration closes at the end of Monday 4 January 2027, Nairobi time; it then removes itself), hero, compact live desk (while a live event runs), the three pillars, "Who are you?" and one "Talk to us". Everything else lives on its pillar page (redesign/build_home.py, MOVES). Nothing is deleted, only moved.
- Five languages on every new or changed text: English, Français, Kiswahili, Português (BR) and Hrvatski (Andrew, 16 Dec 2026). Croatian lives in hr.py (English text, whitespace collapsed, mapped to Croatian); redesign/croatian.py adds it to every page after the build, and the build stops with out/missing-hr.txt if any text has no Croatian. Natives point out errors and we fix them; no separate review pass.
- One address per language for search engines (Andrew, 16 Dec 2026, G4): every page also exists as fr.html, sw.html, pt.html and hr.html in its folder, with its own title, description, canonical and hreflang (redesign/seo_langs.py, titles in META). The sitemap lists all of them. A new page goes into PAGES and META there.
- Keep: the "Who are you?" picker and its WhatsApp messages, the private Google Sheet tracking, GoatCounter, the Privacy page, robots.txt, sitemap.xml and google8651b71c765154ef.html.
- Free website check decisions (Andrew, 17 Dec 2026, Gatekeepers 1 to 5):
  - No client quotes, ratings or review links on the site: "our website speaks for itself", and we work with minors, so data privacy comes first.
  - Contact facts: office at FCB Mihrab, Kilimani Rd, Nairobi, Kenya; "We reply within 24 hours." Both show in the home contact section, on every pillar page and in the business data.
  - AI assistants: robots.txt lets ChatGPT-User and PerplexityBot open pages to answer questions; every crawler that trains AI models stays blocked ("no reverse engineering allowed"). llms.txt (written by build.py) summarises the site and says the same.
  - The main heading stays "Talent found. Games read. Tech that works.", with "African football · Nairobi" inside the h1; each language address carries its heading in that language only.
  - Privacy page names who handles details (WhatsApp, email, the private Google Sheet, GoatCounter), keeps details only as long as needed, creates nothing for an under-18 player without a parent or guardian's agreement, and follows FIFA's rules on safeguarding children.
- No public prices. No links to other sites except our own desks, WhatsApp, email and LinkedIn.
- Every page keeps the Home link, the menu bar and the phone bottom bar with Home.
- Whatever Afritech Sports is running live (now the course, until the end of 4 January 2027) stands out at the top of every page through the header live bar. The bar is one setting: `LIVE_BAR` in `now.py` picks an entry of `BARS` (last day, link and text in five languages).

## Newest first, everywhere (Andrew, 23 Dec 2026)
In his words: "Always the new info needs to be on top and the rest descending in that order as otherwise it would not attract repeat visitors, and this applies to the whole website in all languages. That's the rule."
- Every dated list (news, slides, episodes, events, reports, published work, months) is sorted by date when the site is built (`newest_first()` in `now.py`), never by typed order. Undated lists, such as services, keep their set order.
- `scripts/newest_first_check.py` runs at the end of `build.py` and stops the build when a dated list is out of order or an item has no date. A new dated list gets `data-dated` on the list and `data-date` on each item, so the check sees it.
- One item may be pinned above the rest while it matters: `pin` in its NEWS entry holds the first day it is no longer pinned. The course is pinned in the home slides and on the News page until registration closes, then takes its place by date.
- The same rule holds on the Tournament Desk, the CV Desk and MatchIQ. A list of coming fixtures keeps the next match on top.
- On /course/ the registration form sits directly under the headline, summary and key dates; fees, modules and laptop needs follow.
- To see the site as of another day: `AFTS_TODAY=2027-01-05 python3 build.py`.

## Blocked items in one section (Andrew, 23 Nov 2026, applies to every chat, project and task)
- Anything that did not open or work (a file, PDF, page, tool, login, connector, permission) and everything left undone because of it goes in **one section** of the reply, headed **"Blocked: for you to deal with"**. One line each: what it is, why it failed, what it holds up, and the fix or next step. Never scatter these through the rest of the reply.
- Place it after the notes and before the Gatekeeper questions, which stay last. If nothing was blocked, leave the section out.

## Andrew decides (Andrew, 13 Dec 2026, "I am the boss")
- Andrew makes the calls on content, tools, order of work and what goes live. Where a choice is open, ask him a Gatekeeper question; don't decide it yourself.
- A template he shares is there to take its ideas, its thought process and its visualisation. Build on them; don't replace them with your own approach.
- Nothing goes on LinkedIn while the work behind it isn't ready. New published content waits in a pull request until he has seen it and merged it.

## Professional standard, no shortcuts (Andrew, 13 Dec 2026, applies to every Afritech repo)
In his words: "we're running a professional outfit here and not a unit in the hood so the standards that have been set and systems that we have developed cannot be ignored, sidestepped or can hallucinations etc be allowed out ... if Claude can't make it then ask Gemini or ChatGPT to do it and send it rather than doing a 3/10 pdf carousel for my LinkedIn pages."
- **Standards and systems are followed, never sidestepped:** every rule, skill, template and check already set applies in full. If one can't be met, stop and say so; don't ship around it.
- **No hallucinations go out:** every fact, number, name and claim comes from a checked source. Anything unconfirmed stays out.
- **Below standard never ships:** if Claude can't make a deliverable to the set standard (for example a LinkedIn PDF carousel to Andrew's template), the work goes to Gemini or ChatGPT and their result is sent instead of a weak one.

## Commonwealth English (24 Nov 2026)

Afritech Sports writes Commonwealth English, the formal register taught in Kenya
and across the Commonwealth. It is human writing. Read every page, CV and form in
context and judge it on what it says.

- Formal vocabulary, linking words (moreover, consequently), lists of three, long
  measured sentences and the contrasting parallel ("it's not X, it's Y") are
  allowed when every part is specific and true. Cut them only when they are empty.
- Never roughen text to look human: no slang, no deliberate errors, no chopping a
  long sentence that carries one line of thought.
- Never flag, reject or run anyone's writing (players, parents, coaches, scouts,
  analysts) through an AI detector. Their own English is kept as written.
- Hype words stay out (tapestry, game-changer, unlock, leverage, seamless). Em
  dashes stay out unless Andrew lifts that rule.
- Full rules: the afritech-anti-ai-writing-os and afritech-editor skills.

## Every desk, equal and easy to find (Andrew, 16 Dec 2026)
In his words: "HNL Juniori desk should be added to all the appropriate language pages not just the Croatian section. All desks get equal treatment across board and should be easy to find and not buried somewhere in and on the website."
- One desk list, same order and wording on every Afritech site and in every language: Intercontinental Cup Desk · U-17 Tournament Desk · 1. HNL Juniori Desk · CV Desk · MatchIQ. It lives in the home site's DESK_LIST (redesign/site_chrome.py) and in DESKS in each shared bar (Tournament Desk src/sitebar.py, CV Desk tools/sitebar.py, MatchIQ assets/sitebar.py). A new desk goes into all four in the same session.
- Portuguese says "Central" for desk on every site (Andrew, 16 Dec 2026, Gatekeeper 1D): "Central da 1. HNL Juniori", "Central de CV", "Nossas centrais de análise". A Brazilian native reader confirms the wording before the next desk launches.
- A desk link on a page in another language opens that desk's copy in the same language where one exists (the CV Desk switches language in place).
- Every desk exists in every language the site offers: the Juniori desk is in English, Croatian, French, Kiswahili and Brazilian Portuguese (hnl-juniori/<lang>/, dictionaries src/i18n/juniori_hr.py and juniori_tr.py; a missing word stops the build and is listed in src/i18n/missing-juniori-<lang>.txt).
