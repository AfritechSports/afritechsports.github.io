# Afritech Sports website: working rules

Live site: https://afritechsports.github.io/ (branch `main`). It is generated from this branch (`source`).
Method: change files here, run `python3 build.py` (it ends with `redesign/apply.py`), run `qa.py`, copy `out/` onto `main`, open a pull request for each branch. Andrew merges new features and new content himself. Claude may merge small fixes on its own (typos, broken links, re-builds of unchanged content) and then checks the live site (Andrew, 29 Nov 2026). Then check that GitHub Pages published.

## Afritech Sports, every repository (short form, Andrew's yes 24 Dec 2026)
- Andrew decides on content, tools, order of work and what goes live. Where a choice is open, ask him a lettered Gatekeeper question; don't decide it yourself.
- A template he shares is there for its ideas, its thought process and its visualisation. Build on it; don't replace it with your own approach.
- New published content waits in a pull request until he has seen it and merged it. Nothing goes on LinkedIn while the work behind it isn't ready.
- Every rule, skill, template and check already set applies in full. If one can't be met, stop and say so; don't ship around it.
- Every fact, number, name and claim comes from a checked source. Anything unconfirmed stays out.
- If Claude can't make a deliverable to the set standard (for example a LinkedIn PDF carousel to his template), the work goes to Gemini or ChatGPT and their result is sent. Nothing weak ships.
- Anything that did not open or work, and everything left undone because of it, goes in one section headed "Blocked: for you to deal with". One line each: what it is, why it failed, what it holds up, the fix or next step. It sits after the notes and before the Gatekeeper questions, which stay last. Nothing blocked, no section.

## Four Sentences (every page must pass them and the stranger test)
- Who it's for: clubs, academies, players and parents, agents, federations and sports technology buyers, in Africa and worldwide.
- What they get: talent found, games read and technology working across African football.
- Why believe us: a Nairobi-based team doing live work you can open today (the U-17 World Cup Tournament Desk, the CV Desk and MatchIQ).
- One action: Talk to us on WhatsApp.

## Read before any change to a page's look, photos or motion
`.claude/rules/design.md` holds the colour, type, layout, photo and animation rules in full, moved word for word on 24 Dec 2026. Claude Code loads it by itself when a matching file is opened. Before choosing or adding a photo, read it first.

## Navigation and pillar pages
### Navigation (4 Dec 2026, gate 6D)
- One menu bar on every page (redesign/site_chrome.py): Home · What we do ▾ (the three pillars and their services, each linking to its section) · Our desks ▾ (Intercontinental Cup Desk, U-17 Tournament Desk, 1. HNL Juniori Desk, CV Desk, MatchIQ) · News · About us · language ▾ · Talk to us. Phones get the same groups in the Menu panel, and the bottom bar holds Home, Free match read and Talk to us (Andrew, 16 Dec 2026, Gatekeeper 1D; Free match read opens the WhatsApp picker with that topic).
- A link to a section inside a folded block opens the fold (site_extra.js), so old links such as advisory/#cv keep working.
- The menu bar shows on every laptop and desktop from 900px wide (compact from 900 to 1079px); the Menu button with its word "Menu" is only for narrower screens (Andrew, 16 Dec 2026: "the desktop has no menu bar"). Check 900, 1000, 1080 and 1280px in all five languages after any change to the bar.

### Pillar pages (4 Dec 2026, gate 7D)
- Six blocks, in this order (redesign/declutter.py): hero; What we do (one line per service, opened for the detail); Proof (3 to 6 pieces, more folded under "More of our work"); four steps; "Who are you?" shortcut; one "Talk to us".
- News items, scores and podcast episodes live on the News page (/news/, built by build_news() in build.py): the latest five in full, older items folded by month. Nothing is deleted, only moved or folded.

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
- On /course/ the registration form comes last, after the fees, modules and laptop needs (Andrew, 28 Dec 2026: "The register button has to be after the fees and computer/laptop requirements."). Before the Register button works, the visitor answers the laptop question and ticks the fee, good Wi-Fi and "tell us about a power blackout" boxes. This replaces the 23 Dec order.
- Anything that markets the course carries the Afritech Sports logo and the FootLab logo together, as the agreement with FootLab asks (Andrew, 28 Dec 2026). On this site: the course page (top and above the form), its link preview (img/share-course.jpg), the course block on Home and the course section on Innovation (`course_logos()` in build.py). The files are img/logo-full.webp and img/footlab-logo.webp.
- One registration form for everybody, coaches included: https://afritechsports.github.io/course/#register (Andrew, 28 Dec 2026). No separate coach form.
- To see the site as of another day: `AFTS_TODAY=2027-01-05 python3 build.py`.

## The desks run from this website (Andrew, 30 Dec 2026)
In his words: "everything that includes the desks should all be on and run from the main website", then "Move the CV Desk first, then the rest".
- The CV Desk is live at https://afritechsports.github.io/cv-desk/, the `cv-desk/` folder on `main`. Its pages are made in Afritech-Advisory/afritech-sports-cv-desk (branch `source`, `tools/publish.py`), never edited here.
- The Tournament Desk (Intercontinental Cup, U-17 and 1. HNL Juniori desks, league tables, phone app) is at https://afritechsports.github.io/tournament-desk/ and MatchIQ at https://afritechsports.github.io/matchiq/. Each has its own repository under AfritechSports, Andrew's pick on 30 Dec 2026, because of its films. Pages there are made and changed in that repository.
- Never add a page or folder called `tournament-desk` or `matchiq` here: it would clash with those addresses.
- Copying `out/` onto `main` leaves `cv-desk/` as it is. Never delete that folder.
- The old addresses forward page by page and stay up for good. Every new link uses the new address.
- One GitHub Pages site holds 1 GB. Measure `main` before adding films.

## Every desk, equal and easy to find (Andrew, 16 Dec 2026)
In his words: "HNL Juniori desk should be added to all the appropriate language pages not just the Croatian section. All desks get equal treatment across board and should be easy to find and not buried somewhere in and on the website."
- One desk list, same order and wording on every Afritech site and in every language: Intercontinental Cup Desk · U-17 Tournament Desk · 1. HNL Juniori Desk · CV Desk · MatchIQ. It lives in the home site's DESK_LIST (redesign/site_chrome.py) and in DESKS in each shared bar (Tournament Desk src/sitebar.py, CV Desk tools/sitebar.py, MatchIQ assets/sitebar.py). A new desk goes into all four in the same session.
- Portuguese says "Central" for desk on every site (Andrew, 16 Dec 2026, Gatekeeper 1D): "Central da 1. HNL Juniori", "Central de CV", "Nossas centrais de análise". A Brazilian native reader confirms the wording before the next desk launches.
- A desk link on a page in another language opens that desk's copy in the same language where one exists (the CV Desk switches language in place).
- Every desk exists in every language the site offers: the Juniori desk is in English, Croatian, French, Kiswahili and Brazilian Portuguese (hnl-juniori/<lang>/, dictionaries src/i18n/juniori_hr.py and juniori_tr.py; a missing word stops the build and is listed in src/i18n/missing-juniori-<lang>.txt).

## Commonwealth English (24 Nov 2026)

Afritech Sports writes Commonwealth English, the formal register taught in Kenya
and across the Commonwealth. It is human writing. Read every page, CV and form in
context and judge it on what it says.

- Formal vocabulary, linking words (moreover, consequently), lists of three and long
  measured sentences are allowed when every part is specific and true. Cut them only
  when they are empty.
- The contrasting parallel ("it's not X, it's Y") is banned everywhere (Andrew,
  24 Dec 2026).
- Never roughen text to look human: no slang, no deliberate errors, no chopping a
  long sentence that carries one line of thought.
- Never flag, reject or run anyone's writing (players, parents, coaches, scouts,
  analysts) through an AI detector. Their own English is kept as written.
- Hype words stay out (tapestry, game-changer, unlock, leverage, seamless). Em
  dashes stay out unless Andrew lifts that rule.
- Full rules: the afritech-anti-ai-writing-os and afritech-editor skills.
