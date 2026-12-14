# Obsah — handover (6 Dec 2026)

Written when the work moved into the project Weirder. The full record of every agreed wording, card by card, is
`documentation/obsah/OPONENTURA.md` — read the part for the day you work on before you propose anything for it.

## 1. What this chat owns
Every sentence the reader sees, in SK, EN and DE: the 33 days' cards (opening, tip, "Toto ti vyrazí dych", two "Prečo je to
tak", "Ako to vieme", toy text, "Kde to stretneš", check, one-sentence star, "Zajtra"), the toys' and the Ihrisko's wording,
the daily tasks' statements. Physics correctness. The card-by-card review with the owner. Expert reviews.

Not this chat's: how a toy behaves (Appka), what a picture shows (Kresby), builds for the stores (Obchody). A text that needs a
new picture: agree the text, then hand the picture to Kresby.

## 2. State today
- **Days 1–11:** reviewed with him card by card (rounds 1–2, 2–4 Dec 2026). In TestFlight.
- **Days 12–33:** reworked by Claude on its own by the rules (round 3, 5 Dec 2026; the list is in OPONENTURA.md, "Kolo 3").
  In TestFlight since 5 Dec 2026 (run after weirder commit `0911552`).
- **Round 4 — his review of days 12–33, card by card (from 5 Dec 2026):** day 12 he answered "Okay" to the whole day; day 13
  went card by card, three cards changed (4, 5, 8). Day 14 (12 Dec) changed almost every card. Days 13 and 14 go to TestFlight together.
- **Where to go on:** day 14 done (12 Dec); day 15 done and on `main` (12 Dec, not yet in TestFlight); day 16 done and on `main` (12 Dec, not yet in TestFlight); days 17, 18 and 19 done and on `main` (12 Dec, not yet in TestFlight); days 20 and 21 done and on `main` (12 Dec, not yet in TestFlight; day 21 waits for the strict pass in the quality thread); day 22 done and on `main` (13 Dec; K4/K5/K7 rewritten on the day-3 wave picture); day 23 done and on `main` (13 Dec); day 24 done and on `main` (13 Dec; card 5 gets a new light-clock drawing from the Kresby thread); day 25 done and on `main` (13 Dec); day 26 done and on `main` (13 Dec); day 27 done and on `main` (13 Dec); day 28 done and on `main` (13 Dec); day 29 done and on `main` (13 Dec) except the toy (card 7), being rebuilt by Appka; day 30 done and on `main` (13 Dec); day 31 done and on `main` (13 Dec) except the toy texts per note (card 7, Appka); day 32 done and on `main` (13 Dec), card 3 picture being redrawn by Kresby; day 33 done and on `main` (13 Dec). "Pomalšie" button (13 Dec): Rasto agreed to 13 hard cards (list in OPONENTURA.md); window texts go to `src/pomalsie_texty.py`, each on his Y. Day 12: he later said he had not wanted to
  move on yet — ask him once whether to go through day 12 card by card.

## 3. How it works
- The texts live in layers. The original cards are in `src/days.js` and `src/deep_a|b|c.py` (+ `deep_data.py`); EN and DE in
  `src/tr/`. On top of them, **corrections** `src/fix/fx*.py` are applied in name order by the translation build; each is a
  list `F` of `(original SK key, new SK, EN, DE)`.
- **The current round's corrections are written in `tools/t15.py`** as `(prefix of the CURRENT Slovak text, new SK, EN, DE)`
  (`None` keeps that language). `python3 tools/gen15.py` turns them into `src/fix/fxhf.py`; then `bash src/all.sh`.
  - The prefix must match the text as it is now (after all earlier corrections and earlier lines of t15). Later lines win.
  - `"KEY:<the exact original key>"` instead of a prefix hits exactly one string. Use it when a prefix could match two.
  - Read gen15's output: `MISS [...]` = a prefix found nothing; `MULTI n <prefix>` = it hit several strings. **A MULTI that is
    not meant is a bug:** in round 2 one prefix changed day 23 card 3 into day 19's text and it went to TestFlight.
  - To change a line already in t15: write a small file with `U = {"<t15 prefix>": (sk|None, en|None, de|None)}` and/or
    `A = [new lines]` and run `python3 tools/upd15.py that_file.py`; it rewrites t15.py. Then gen15, then the build.
- Strings registered in `src/v8.py` with `q((sk, en, de))` are not in `tools/sel.json`; correct them with `KEY:` or in v8.py.
  A `<br>` inside a string must be split into separate `q()` pieces, or the build reports a missing key.
- **Find text:** `python3 tools/curgrep.py "regex"` searches all current texts. `python3 tools/dumpdays.py sk 14 14` writes the
  whole day (cards, check options and replies) to `_work/dump_sk_14_14.txt`.
- **Fit:** `python3 tools/peek.py de 14-3 14-5` prints the card height; ≤ 846 fits. `tools/peek2.py` adds the heading (H) and
  paragraph (P) heights: a heading line is about 40 px, a body line about 25 px. German headings often wrap to three lines —
  shorten the DE heading first. A Slovak change that no longer fits: tell him and propose the shortening.

## 4. Decisions (his, newest last)
- Readers: 11-year-old Julia, 13-year-old Ondrej, a 20-year-old non-physicist. Every sentence must say something to them;
  whole days must add up to a meaning. (1 Dec)
- No "tu neukážeme" ("we won't show this here") — there was far too much of it. (2 Dec)
- Five cross-day choices, all "A": identical electrons stated as a fact; "poschodia" not "schody"; touch = repulsion and full
  floors; day 6 electron returns into the cloud after a touch. (1 Dec)
- Card by card review, he gives feedback, Claude pushes back with reasons, the agreement is written down. (2 Dec)
- The writing rules 1–12 in `/CLAUDE.md` and everything in OPONENTURA.md: houses with floors and rooms (day 7), "obrie
  čiastočky" on day 4, the tiny magnet with north up/down for days 10–11, "vrchol/dolina" not "kopček/jamka/hrebeň", speed
  only as how fast, no cities. (2–4 Dec)
- After days 1–11: Claude reworks days 12–33 alone, "bombastic" pictures, wordings and facts, understandable; then he reviews
  again. (5 Dec)
- Day 13: cards 4, 5, 8 as in OPONENTURA.md "Kolo 4". (5 Dec)
- Day 14, all cards, as in OPONENTURA.md "Kolo 4". (11–12 Dec: "Y")
- Day 15, all cards (12 Dec), as in OPONENTURA.md "Kolo 4".
- "Vlnky poľa", never "na poli"/"v poli" (sounds like a grain field; a field fills a volume, not a surface). (12 Dec)
- The water surface is only a picture ("ako"); the real field fills all space. Introduced once (D14 K3), said once to be flat (D14 K4); never mix picture and reality. (12 Dec)
- Day 16 from 12 Dec, card by card, as in OPONENTURA.md "Kolo 4".
- Not many references to other days on one card ("prepchaté"); a word may be repeated when it means something there. (12 Dec)
- One word for the thing: "častica" everywhere; "čiastočky" only once, on day 2 card 6, where the word is introduced ("Fyzici takým čiastočkám hovoria častice."). (12 Dec: "Yes")
- Never "sever častice": first the tiny magnet, then "severný pól" of that magnet, everywhere. (12 Dec: "Nemôže byť sever častice. Musí to byť konzistentné.")
- A "room" (izba, day 7) is explained as "možnosť" (the day 4 word), never as "stav". (Y 12 Dec 2026)
- Forces and waves "sa zrušia" (cancel); never "vyrušia sa" (reads as "disturb"). (Y 12 Dec 2026)
- Higgs (13 Dec 2026): the Higgs field and boson live on day 14, card 8 ("Pole, ktoré dáva hmotnosť"), as in the book's chapter 13; always with the sentence that most of your weight is not from this field but from the energy in protons and neutrons (day 12). No separate day for it.
- The day 13 changes go to TestFlight together with the next reviewed days, not alone. (6 Dec: "pôjdu s ďalšími dňami")
- Round 6, physics review (14 Dec): the Physics Professional thread proposes finished card wordings "in the app's style", only cards with a real problem, short (today / proposal / why); Rasto approves with Y, approval must be little work for him ("nechcem, aby z toho bola strašná robota"). Obsah writes them in SK/EN/DE and logs them in OPONENTURA.md, "Kolo 6".
- Who it is written for (14 Dec, Rasto): "Nesmie to byť učebnica, nesmie to byť moc infantilné… skôr to má byť písané pre 54-ročnú zvedavú slečnu a zároveň 25-ročného Gen Z lajka." It may suit a 12-year-old who likes physics, but not one who does not. "Musí to byť naozaj kvalitná kniha." Apply it to shortening and to the EN/DE wording too.

## 5. How to test
After `bash src/all.sh`: the fit check for every changed card in sk, en, de; then `python3 tools/t5.py sk en de` (all cards
open), and for toy texts `LG=sk python3 tools/t3w.py`. Show him the new wording in the chat; he reads the app in TestFlight.

## 6. Open
- Round 4: days 14–33 card by card with him (day 17 from card 11), and day 12 if he wants.
- Round 5 (12 Dec): the check of days 1–14 against the bar "material for ministries of education"; the list of findings is on his PC, `_work\kontrola_dni_1-14_2026-12-12.md`; he goes through them one by one (OPONENTURA.md "Kolo 5"). The strict second pass of days 1–14 (every card and toy read as a 12-year-old and as a 25-year-old layperson, findings per day, his Y per day) is done and on main, 12 Dec. The same pass is done for days 15–20 too (12 Dec, on main); from day 21 on it starts only when he says so, after the other content thread has gone through the day card by card. The EN/DE-only wording items from the first list are fixed too (his word: "oprav určite"). Update 13 Dec: the strict pass is now done for all days 1–33 and on `main` (days 21–31 one by one on his word, then days 29–33 checked and harmonised as a whole; entries per day in OPONENTURA.md).
- Round 4: days 14–33 card by card with him (days 14–33 all done 13 Dec; next: go through the „Pomalšie“ windows with him; all 13 approved windows done with his Y and on main 13 Dec night, SK/EN/DE in `src/pomalsie_texty.py`; open on his word: the 7 „možno“ cards and candidates from days 29–33), and day 12 if he wants.
- Round 5 (12 Dec): the check of days 1–14 against the bar "material for ministries of education"; the list of findings is on his PC, `_work\kontrola_dni_1-14_2026-12-12.md`; he goes through them one by one (OPONENTURA.md "Kolo 5"). The strict second pass of days 1–14 (every card and toy read as a 12-year-old and as a 25-year-old layperson, findings per day, his Y per day) is done and on main, 12 Dec. He will say when the same pass starts from day 15 on; until then the other content thread works card by card. Still open from the first list: a few EN/DE-only wording items (he has not answered whether to fix them).
- Release of the day 13 changes to TestFlight together with the next reviewed days (his decision, 6 Dec).
- Agents for a rewritten day (README): Čitateľ 12, Čitateľ 20, Fyzik-oponent, Strážca pojmov.
- The expert's review PDFs and our own working dumps are on his PC in `_work\` (not in this public repo).
