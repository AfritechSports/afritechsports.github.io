# Afritech Sports website: working rules

Live site: https://afritechsports.github.io/ (branch `main`). It is generated from this branch (`source`).
Method: change files here, run `python3 build.py` (it ends with `redesign/apply.py`), run `qa.py`, copy `out/` onto `main`, open a pull request for each branch. Andrew merges new features and new content himself. Claude may merge small fixes on its own (typos, broken links, re-builds of unchanged content) and then checks the live site (Andrew, 29 Nov 2026). Then check that GitHub Pages published.

## Four Sentences (every page must pass them and the stranger test)
- Who it's for: clubs, academies, players and parents, agents, federations and sports technology buyers, in Africa and worldwide.
- What they get: talent found, games read and technology working across African football.
- Why believe us: a Nairobi-based team doing live work you can open today (the U-17 World Cup Tournament Desk, the CV Desk and MatchIQ).
- One action: Talk to us on WhatsApp.

## Brand rules (set 29 Nov 2026; the rule book is the "BRAND SYSTEM v6" block at the end of redesign/site.css)
### Colour
- One main colour and one accent, both from the logo: Afritech navy #1B2C55 (main) and Afritech green #16843D (accent).
- NEVER plain white or plain black backgrounds, anywhere, in any Afritech work. Light areas are soft tints: #EEF1F7 (page), #E4EAF3 (cards), #EAF4EE (green band). Dark areas use deep navy #0E1B3F (footer #0A1638), never black.
- Green as text on light tints is #106A30; green as text on deep navy is #7FD39B. Button text on green is white.
- All text passes WCAG AA (4.5:1 body, 3:1 large). No blue, cyan, lime, orange or red accents.
- The shared top bar (Home, pillars, "Our desks", green "Talk to us", live bar) uses the same two colours on all four sites: this site, the Tournament Desk, the CV Desk and MatchIQ.

### Type
- Two families only: Anton (titles, uppercase) and Montserrat (everything else).
- Scale, phone first: display clamp(40px, 8vw, 84px); h2 clamp(30px, 4.8vw, 56px); h3 19-23px bold; lead 18-21px; body 17px on phones and 18px from 900px, line height 1.65; labels 13px bold caps; buttons 15px bold.
- Body text is never under 16px on a phone.

### Layout and buttons
- Buttons in one list are the same size and share one edge. On phones they stack full width; from 900px they sit on an equal-width grid.
- Cards in a row are equal height and their buttons sit on the same bottom line.
- Check every change at 390px, 768px and 1280px in all four languages (French and Portuguese run longest).

### Photos
- Football first. Use Andrew's own real photos. No FIFA, broadcaster or other people's copyrighted images (broadcast frames are out, including stills from match footage).
- No AI-generated or fake-looking faces. No scene that puts a real league, club or federation's name on something that did not happen.
- No identifiable under-18 players unless Andrew confirms consent; prefer wide shots, action from a distance, equipment, coaches, adults and training scenes.
- WebP, about 1000px wide, under 250KB each (GitHub storage is limited). Alt text in all four languages (data-alt-en/fr/sw/pt; the page script swaps it with the language).
- Hero photo slot: redesign/hero_photos.json. Add a hero-N_*.webp to redesign/assets/photos/ and, ideally, one entry with four-language alt text. No code changes. "hold" lists photos kept off the site.
- Parked (29 Nov 2026, look AI-generated): hero-1, hero-2, hero-3, advisory_analysts-pitchside-review, tournament-desk_match-filming_KWPL, technology_soccerbee-club-player. Removed: technology_soccerbee-youth-academy-player. hero-4 held until ownership is confirmed. They stay in Andrew's Drive folder "Afritech Sports site photos".
- No stock photo is licensed or bought without Andrew's yes in the chat.

### Animation
- Subtle only: soft fade-and-rise on scroll (once), stat numbers count up once, hero crossfade every 7 seconds with a pause button, the live bar keeps scrolling.
- Nothing flashes, bounces, pulses or loops for attention. Respect prefers-reduced-motion (no crossfade, no ticker scroll; the live bar can be swiped instead).
- Keep pages fast on a phone over mobile data.

## Content rules
- Homepage holds only: hero, compact live desk (while a live event runs), the three pillars, "Who are you?" and one "Talk to us". Everything else lives on its pillar page (redesign/build_home.py, MOVES). Nothing is deleted, only moved.
- Four languages on every new or changed text: English, Français, Kiswahili, Português (BR).
- Keep: the "Who are you?" picker and its WhatsApp messages, the private Google Sheet tracking, GoatCounter, the Privacy page, robots.txt, sitemap.xml and google8651b71c765154ef.html.
- No public prices. No links to other sites except our own desks, WhatsApp, email and LinkedIn.
- Every page keeps the Home button and the menu.
- Whatever Afritech is running live (now the U-17 Tournament Desk, until 14 Dec 2026) stands out at the top of every page through the header live bar.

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
