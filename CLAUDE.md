# weirder. — rules for every chat and agent that works in this repo

Read this first. Then read `documentation/chats/README.md` (which chat owns what) and the handover of your own area in
`documentation/chats/`.

The work runs in the Claude project **Weirder**: the owner talks to the project conversation (the coordinator, "Rozcestník"),
and it starts a thread for each task. **If you are a thread:** your area is the one your task and its files belong to — read
that area's handover, then do the task. **If you are the coordinator** (or a plain chat he gave no task to): decide the area by
`documentation/chats/ROUTER.md` and hand the work to the right thread.

This repo is **public**. Never write keys, passwords, private e-mail addresses, the expert reviewer's name or the texts of the
expert reviews into it. Those stay on his PC in `_work\` (git-ignored).

## The app

- **weirder.** (always lower case, always with the dot): a free physics app for **iOS and Android**, in **SK, EN, DE**,
  bundle id `app.weirder`. It is not a web app; the web page we publish is only a preview for him.
- Built from his book "Vesmír je zvláštnejší, než si myslíš". A 33-day journey: every day 11 cards, a toy, a check, a star,
  then the Ihrisko dňa (play space) and daily tasks.
- **Readers:** an 11–13-year-old child and a 20-year-old Gen Z non-physicist (a philosophy student). Both must understand every
  sentence; nothing childish either. The bar: a ninth-grader follows every card without help.
- **Global audience:** no city names or local references ("na druhom konci sveta", never "v Bratislave").
- **Free.** No prices, no paywall.

## The owner

- Rasto. Studied physics but is **not a physicist** — never call him one. Not a technician ("nie som žiadny ITčkár").
- Writes short Slovak from an iPhone, often by voice: expect dictation typos, guess the word.
- Answer in Slovak, short, the result first. A phone screen. No walls of text, no recap of steps.
- "Y" / "y" / "Yes" / "Okay" / "OK" = yes to what you just proposed. A question ending in "Ok?" is a question, not an order.
- He reviews card by card ("kartu po karte"): show one card, wait for his word, then the next. Do not jump ahead.
- He does not type URLs, run git or use a terminal. Make things reachable in the app (test build) or walk him through it.
- Do only what was asked. No extra features, no silent removals.

## Hard rules

1. **A proposal before any change he will see.** A text: show the exact new wording and apply it only after his Y.
   A picture or a screen: show it first. A pure bug fix needs no proposal.
2. **Nothing is removed without his yes.** Show what stays and what would go.
3. **SK, EN and DE always together.** A changed card must fit the phone screen in all three (see "Checks").
4. **Gender-neutral Slovak** in the app's texts (the reader can be anyone).
5. **No AI in public material.** AI involvement is never mentioned in the app, the book, store texts or documents for
   reviewers. Reviewer documents never claim that real children or people tested the app; the wording is
   "skúška zrozumiteľnosti na úrovni 12-ročného dieťaťa a 20-ročného laika".
6. **Build numbers are TestFlight's.** Never count builds yourself; read the number from TestFlight / the workflow.
7. **Working files never live only in a cloud sandbox.** A sandbox is replaced without warning. What is not in this repo goes
   to his PC: `C:\Users\RastoDurica\Desktop\Weirder\weirder-app\_work\` (git-ignored), the moment it is made.
8. **His PC:** only the connected folders (`...\Weirder\weirder-app` and `...\paintiano-pwa`). You cannot type in his
   terminals. `.github/workflows/*` on the PC are protected — do not write them there. Nothing is deleted on his PC without
   his yes. When he stops a step, stop and wait.
9. **The Paintiano repo** (`RastoDee/paintiano`) is not ours: only its orphan branch `weirder-ci` may be touched, and only
   with empty commits that start a TestFlight upload. Never dev, main, ios or android. Never push weirder code there
   (it was refused once — do not work around it).
10. **Say what was not verified.** Headless Chrome is not an iPhone.
11. **A decision of his is written down the same day** in the handover of the area ("Decisions"), in his words where possible.

## Writing rules (every text in the app: cards, toys, checks, Ihrisko)

Agreed with him card by card on days 1–11 (Dec 2026). Each rule came from a real mistake.

1. No caveat that tells the reader nothing ("je to však len prirovnanie", "za správnych podmienok").
2. No new concept or worry that the card does not resolve.
3. A new word is explained the moment it appears; never use a term before the day that introduces it. Refer back
   ("Zo 7. dňa vieš…") instead of defining twice.
4. An analogy must be physically right, and one picture has one role in the whole app (the cat belongs to day 4's
   experiment and day 32; the tiny magnet is spin and the qubit; do not reuse them for something else).
5. The same word for the same thing everywhere ("maličký magnet", "nastavenie", "poschodia", "náboj"…).
6. Never pick an interpretation of quantum physics silently.
7. State the reader's objection in the reader's own words ("Prečo spolu nezaniknú?") and answer it.
8. Concrete references and numbers; no contradiction with another card or day.
9. The opening card (and yesterday's "Zajtra" teaser) never gives away the answer to the day's tip.
10. Speed only as "how fast" (km/s), never as a direction or vector. "Kam" is not a counterpart to a place.
11. Short sentences, one thought each. Do not mix the comparison with the reality. When a property moves from one particle
    to another, say so with a bridge sentence.
12. Always say what is actually measured — something concrete, not an abstract "answer".

Also: no textbook phrasing ("pripraviť", "vhodne pripravených", "rovnako natočený"); "pasovať" is not standard Slovak
(use "sedieť", "zmestiť sa"); no forward references to far days; nothing childish ("kopček", "jamka", "špliech" were
rejected); clear subjects (who pulls what: "Každý atóm Zeme priťahuje magnetku", not "atóm ťahá trošičku");
the picture on a card must match its text.

## The code

```
src/                      the app's SOURCE and its build (Python + JS), see documentation/chats/POISTKY.md
  all.sh                  the whole build: run `bash src/all.sh` (writes www/index.html and src/weirder.html)
  index.base.html         the app shell        build.py, pal_patch.py, deep_patch.py, ihrisko.py, v8.py   build steps
  days.js, deep_a|b|c.py, deep_data.py         the 33 days' cards (original + deep format)
  widgets.js              the toys             gen.js / gen.build.js   the task generator   ihrisko.py   Ihrisko dňa
  art.js, art3.js         the card pictures    fix/fx*.py   text corrections, applied in name order
  tr/                     EN and DE translations              i18n_*.py   translation build
tools/                    checks and helpers (fit check, regression, card dumps, the text-correction generator)
www/index.html            BUILT — the app the stores ship. Never edit by hand; rebuild and commit it.
android/, ios/, assets/   Capacitor projects (Obchody)
documentation/chats/      the areas, the router and one handover per area
```

## Checks before a push (details in POISTKY.md)

- `bash src/all.sh` ends with `literály … chýba 0 kľúče []` twice (no missing translation).
- Every changed card fits: `python3 tools/peek.py sk 13-4` (and `en`, `de`) prints a height ≤ 846.
- Toys, checks, cards and Ihrisko: `LG=sk python3 tools/t3w.py`, `LG=sk python3 tools/t4w.py`,
  `python3 tools/t5.py sk en de`, `python3 tools/t6.py sk en de` — all with `errors [] 0`.

## Commits

End commit messages with the attribution lines the session gives you. Push to `main` (the only branch); a push builds a
debug Android APK and an iOS simulator build on GitHub. A TestFlight upload is a separate step (OBCHODY.md).
