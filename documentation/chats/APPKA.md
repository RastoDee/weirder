# Appka — handover (6 Dec 2026)

## 1. What this chat owns
What the app does: the 33-day journey's flow, the toys (card 7 of every day), the checks' mechanics, the Ihrisko dňa (play
space after a finished day), the task generator and what comes after day 33, the opening screens and the map, settings,
language switch, the test mode and reset, reminders, sharing, vibration.

Not this chat's: the wording (Obsah), the pictures (Kresby), store builds (Obchody). New toy or screen → it builds the
mechanics, Obsah writes the texts, Kresby draws.

## 2. State today
- 33 days × 11 cards in SK/EN/DE, a toy per day, Ihrisko dňa phase 1, daily tasks, the hidden test switch. In TestFlight.
- The app is the single page `www/index.html` in a Capacitor shell (`android/`, `ios/`): language from the phone, switch at the
  bottom of the home screen, fonts bundled (works offline), progress also stored natively (Preferences).

## 3. How it works
- `bash src/all.sh` builds everything. `src/build.py` puts `src/index.base.html` together with `src/widgets.js` (toys),
  `src/art.js`, `src/days.js` and `src/gen.build.js`; later steps patch the page (`deep_patch.py` deep cards, `ihrisko.py`
  Ihrisko, `v8.py` toy overrides), then the translation build and the store build.
- A day's cards: 1 opening, 2 tip (no right answer), 3 "Toto ti vyrazí dych", 4–5 "Prečo je to tak", 6 "Ako to vieme",
  7 toy, 8 "Kde to stretneš", 9 check (one right answer + a reply to each option), 10 the day's star, 11 "Zajtra".
- **Toys:** `src/widgets.js`, one section per day (`// 12` …), objects `W.<name>` with `html` and actions. Overridden in
  `src/v8.py`: `W.box` (day 4, things sent through the slits up to a cat), `W.blur` (day 8, the shrinking box and speeds in
  km/s), `W.pair` (day 10, two magnets), `W.bell` (day 11, devices with buttons), the qubit toy (day 22, drawn as a magnet)
  and `W.tele` (day 23, the qubit as a magnet instead of a cat).
- **Ihrisko dňa:** `src/ihrisko.py` — phase 1: a toy with a goal, retell the day, repetition from older stops. The day's goals
  are in it (e.g. day 22 "Natoč qubit presne na 1 a over to 20 meraniami").
- **Task generator:** `src/gen.js` → `src/gen.build.js` (built in) — `genBoard` makes the daily board from banks of tasks of the
  days already seen (`seen(day)`), seeded so a day's board is stable.
- **Tester mode „weirder. beta“:** 7 taps on the mascot on the home screen → `S.beta`, days 1–33 open, nothing else.
- **Test mode:** a hidden switch "Všetky dni sú otvorené · zamknúť späť" (`S.all`); in the web preview also `#vsetko`.
- **„Ešte raz, pomalšie“:** `src/pomalsie.py` (build step after v8) adds the button „Pomalšie“ in the top row of a card,
  beside the close cross (so the card's height does not change), and a sheet from the bottom with a title, 3–5 numbered
  steps and a „Zo života“ box. Only on the cards listed in `src/pomalsie_texty.py` (key (day, card) from 1, SK/EN/DE
  together; Obsah/Oponentúra write the texts after his Y). The build stops if a language or the 3–5 steps are missing.
- Mechanics checks: `LG=sk python3 tools/t3w.py` (all toys), `LG=sk python3 tools/t4w.py` (daily tasks),
  `python3 tools/t6.py sk en de` (Ihrisko), `python3 tools/t7.py sk en de` (the „Pomalšie“ button and sheet on every
  card 4–6). All must end with `errors [] 0`.

## 4. Decisions (his, newest last)
- Not a web app: iOS and Android only; free; SK, EN, DE. (30 Nov)
- The journey must go on after day 33: the app generates varied tasks itself and combines them by difficulty (easiest to
  hardest, hardest to easiest…). He called it probably the most important thing. (30 Nov)
- A day must hold enough to understand (deep format, 11 cards), not five cards in 30 seconds. (1 Dec)
- For his testing: a version with all days open, and a reset to start from the first launch. (1 Dec)
- The opening screen shows clearly why the app is called weirder.: "Vesmír je zvláštnejší, než si myslíš". (1 Dec)
- Ihrisko dňa after every finished day, approved sketch: https://claude.ai/artifact/KH7xhxF7JYNrha3hpFcHAc — phase 1 built
  (toy with a goal, retell, repetition); phase 2 (true/myth, "čo je za tým") needs new reviewed statements first. (2 Dec)
- Toys use the same words and pictures as the cards (day 4 "obrie čiastočky", day 7 floors and rooms, day 8 box and km/s,
  days 10–11 magnets). (2–4 Dec)

- „Ešte raz, pomalšie“ (13 Dec, his idea, approved with Y): not on every card, only on chosen hard cards (mostly
  „Prečo je to tak“). A small button „Pomalšie“ beside the cross; a sheet from the bottom, the same thing retold in plain
  words: 3–5 numbered steps and one example from life, no 846 px limit. The card's own text stays complete and is not
  lengthened — the sheet is a second try, not a continuation. Approved look: `appka/pomalsie/` in the project files.
- Day 28 toy `W.rewind` (13 Dec, his Y via Oponentúra „D28 K7 DOHODA“): the window stays full, the dots only get denser
  going back (no centre, no explosion from one place); at 200 million years tiny yellow dots on dark; then dark (no light);
  at 380 thousand years (v ≥ 97) no dots, only a glowing orange fog. The background does not brighten gradually.
- Day 29 toy `W.galaxy` (13 Dec, his Y via Oponentúra „D29 K7 DOHODA“): an animated canvas. The stars always start
  at the measured speed (a flat speed curve that fits 5× dark matter) and the player never changes it. The slider adds
  invisible matter 0–10× of the visible (a purple halo grows): 0 the galaxy falls apart, 1–3 outer stars still fly off,
  4–6 it holds, 7–10 the stars fall inwards. Every 6 s (or when the number changes) the galaxy starts again whole.
  Ihrisko goal: „Pridávaj neviditeľnú hmotu, kým galaxia nedrží pokope.“ (4–6×). Preview: `appka/d29_k7/` in the project files.

- Day 31 toy `W.string` (13 Dec, his Y via Oponentúra „D31 K7 DOHODA“): every note has its own sentence and the particle's
  name shows beside the note's number (1 electron, 2 quark, 3 photon, 4 graviton; the pairing is only for show, the 4th text says so).

- Day 9 toy `W.throw` (13 Dec, his Y): a canvas. 100 particles really fly at the wall; most bounce back grey, a few
  appear behind it green and the counter „za stenou“ rises; underneath a wave runs, full before the wall, fading inside it,
  small behind it (the picture of card 4). The sentence under the toy appears only after the flight. Texts unchanged.
  The start of the toy review (13 Dec, his Y): one toy at a time, a preview first, into the app only after his Y.

- Day 18 toy `W.laser` (13 Dec, his Y): a canvas. Pumped atoms glow; one photon (a red wavelet) flies between the
  mirrors; at each pass copies come out of the charged atoms, all flying together in one rhythm; used atoms go dark; at 64
  a beam leaves through the right mirror. New sentence at the first photon (was „Z 0.5 sú 1“): „Prvý fotón letí medzi
  zrkadlami. Keď preletí okolo nabitého atómu, vyláka z neho svoju kópiu.“

- Day 24 toy `W.clocks` (13 Dec, his Y): a canvas. Both clocks run, one turn of the hand = one day, a counter „deň N“;
  the chosen place's clock runs ahead (grey hand = where the floor clock is, a lime sector = the growing difference, head
  slow, Everest faster, GPS fastest), loop of 12 days. New labels „deň“ and „rozdiel je zväčšený“ (EN day / difference
  magnified, DE Tag / Unterschied vergrößert). The big number and the sentences unchanged.

- Day 25 toy `W.bh` (13 Dec, his Y): light really flies along the path (a white dot with a lime tail, SVG animateMotion,
  repeating); it escapes, bends round, or runs to the horizon and vanishes. The path stays lime (dimmer). Texts unchanged.

- Day 19 toy `W.mri` (13 Dec, his Y): a canvas with tiny red-blue magnets like cards 3–4 (no arrows). They point anywhere
  and tremble; the big magnet turns most of them one way; after the radio waves (a yellow wave crosses) they tilt, circle
  like a top, slowly return, and the pink line below fades; repeats every 6 s. Texts unchanged.

- Day 8 toy `W.blur` (13 Dec, his Y): the dots in the box really fly and bounce off the walls; the smaller the box, the
  wilder; the measured speeds are measured anew every 1.4 s (small and similar in a big box, hundreds to thousands in a
  tiny one). Done as a wrapper `W.blur.run` in `src/v8.py`. Texts unchanged.

- Day 4 toy `W.box` (13 Dec, his Y): the dots land one by one (about 4 s), so the stripes (or one blurred heap) form before
  the eyes; „pásiky: áno / nie“ appears only at 70 %. A wrapper `W.box.run` in `src/v8.py`. Texts unchanged.

- Toys of days 5, 6, 10 set in motion (13 Dec, his Y, group B „len rozhýbať“, texts unchanged): D5 the electron falls
  from the chosen floor, then the photon flies out and its line lights up in the code; D6 the looks appear gradually over
  ~2 s, the newest ringed (`s.sh` = how many are already shown); D10 (`src/v8.py`) both magnets spin and stop together,
  the labels appear after the stop.

- Toys of days 12, 16, 20 set in motion (13 Dec, his Y, texts unchanged): D12 the previous picture grows and fades, the next
  grows from its centre (`s.pv`); D16 the waves vibrate, each in its own rhythm; D20 at −181 °C the magnet rises smoothly
  (only at the change, `s.sc`), field lines after it; the ceramic still changes colour at once („príde naraz“).

- Toys of days 22, 23, 26 set in motion (13 Dec, his Y, texts unchanged): D22 (`src/v8.py`, wrappers of act/run, `s.seq`,
  `s.fresh`) 20 measurements one by one, the magnet snaps to 0 or 1, a dot joins the heap of 0s or 1s, the result sentence
  after the last; D23 at step 4 the two bits fly from Alice to Bob; D26 the car-sized hole shrinks to a flash and repeats.

- Toys of days 27, 30, 32 set in motion (13 Dec, his Y, texts unchanged): D27 the nuclei named in the sentence fly in
  (4 H → He, 3 He → C, C + He → O, two unnamed → Fe), a flash, the new element (`s.go`); gold after a red explosion;
  D30 the joining line draws itself, then the force lights up; D32 the new branches grow from the old ends, dots after.
  With this the toy review of 13 Dec is done: group A (live experiments) 4, 8, 9, 18, 19, 24, 25; group B (set in
  motion) 5, 6, 10, 12, 16, 20, 22, 23, 26, 27, 30, 32; left as they are 7, 11, 13, 14, 15, 17, 21, 28, 29, 33; 31 texts.

- Tester version „weirder. beta“ (14 Dec, his words: „otvorenú verziu pre testerov … presne to isté, ako keby simulácia
  toho, aby tester vedel prejsť tie všetky dni. Žiadne prídavky“; name „weirder. beta“, „S bodkou“): the same build as
  TestFlight/the stores; 7 taps on the mascot beside the logo on the home screen open all 33 days (`S.beta`, in
  `src/pal_patch.py`), and „ beta“ appears after the logo. Nothing else changes: no Reset, the Výzva dňa, the task
  generator, the Ihrisko repetition and the secret stop behave as for a normal user. 7 more taps close it. His own mode
  (7 taps on the logo, `S.all`) stays as it was. Kept in the same build, so nothing different can reach the stores by mistake. In TestFlight from build 44; he confirmed it works on his iPhone („Funguje“, 14 Dec).

## 5. How to test
`bash src/all.sh`, then t3w / t4w / t6 as above. For a look: `python3 tools/sheet.py sk <day>` or `tools/tele.py`. The page for
the tools is `src/weirder.html` (the web build). Say plainly what headless Chrome cannot show (vibration, notifications, safe
areas around the notch, sharing) — those need his iPhone.

## 6. Open
- „Pomalšie“: built and tested, no texts yet (`src/pomalsie_texty.py` empty, so the button shows nowhere). Texts and the
  list of cards come from Oponentúra after his Y (candidates D22 K5, D23 K5, D24 K5). Android back button does not close
  the sheet yet (the app has no back-button handling at all). Not seen on a real phone.
- Check with him how far the current generator covers "after day 33" (difficulty ordering, variety) before building more.
- Ihrisko phase 2.
- Never verified on a real phone: sharing, vibration, the reminder, safe areas (from the repo README).
