# The areas — who owns what

weirder. is developed in the Claude project **Weirder**: the owner talks to the project conversation (the coordinator),
which starts a thread for each task. Every task belongs to one of the areas below; each area has one handover file here, and
a thread stays inside its area's files. The rules common to all are in `/CLAUDE.md`.

The areas follow three layers he asked for (6 Dec 2026): **odbornosť** (what the app says and shows), **funkcionalita**
(what the app does) and **infraštruktúra** (how it is built, checked and shipped).

| Chat | Layer | Area | Mostly touches | Handover |
|---|---|---|---|---|
| **Rozcestník** | — | the project conversation: he says a problem, a question or a task; it decides the area and starts or reuses that area's thread. Changes nothing itself | nothing | `ROUTER.md` |
| **Obsah** | odbornosť | the texts of all 33 days in SK/EN/DE: cards, tips, checks, toy and Ihrisko wording; physics correctness; the card-by-card review with him; expert reviews | `tools/t15.py` → `src/fix/`, `src/deep_*.py`, `src/tr/` | `OBSAH.md` |
| **Kresby** | odbornosť | the pictures on the cards: they match the text, they are clear and striking; the mascot | `src/art.js`, `src/art3.js`, the art in `src/days.js`, the `ART` block of `src/v8.py`, `src/pal_patch.py` | `KRESBY.md` |
| **Appka** | funkcionalita | toys, Ihrisko dňa, the task generator and the journey after day 33, the home and first screens, settings, language switch, test mode and reset, reminders | `src/widgets.js`, `src/gen.js`, `src/ihrisko.py`, `src/index.base.html`, `src/build.py`, toy overrides in `src/v8.py` | `APPKA.md` |
| **Obchody** | infraštruktúra | TestFlight, App Store, Google Play: builds, signing, store texts and pictures, reviews | `android/`, `ios/`, `assets/`, `capacitor.config.json`, `package*.json`, `.github/workflows/`; branch `weirder-ci` in `RastoDee/paintiano` | `OBCHODY.md` |
| **Poistky** | infraštruktúra | the build, the checks and their automation, the web preview, this documentation, repo hygiene | `src/all.sh`, `src/i18n_*.py`, `src/store_build.py`, `tools/`, `documentation/`, `CLAUDE.md`, `.gitignore` | `POISTKY.md` |

**How it reads → Obsah. How it looks → Kresby. How it behaves → Appka.** A toy whose sentence is unclear: Obsah. A toy whose
drawing is wrong: Kresby. A toy that does not react: Appka.

## How the chats work side by side

- **One writer per file at a time.** `src/v8.py` is shared (Kresby's drawings, Appka's toy overrides, some texts): two chats
  that need it go one after the other — say so to the owner before you start. Obsah changes texts only through
  `tools/t15.py` → `src/fix/`, so it can run beside Kresby and Appka.
- **Everyone** starts from the newest `main` (`git fetch`, `git reset --hard origin/main`), rebuilds with `bash src/all.sh`,
  runs the checks, and commits `www/index.html` rebuilt together with the source change.
- **Only Obchody** sends something to TestFlight or a store. Another chat that finished a change says "ready for TestFlight"
  and the owner (or the coordinator) asks Obchody — or the chat does it itself when he asks it to, after checking that no
  other upload is running.
- **A chat that gets long** (slow, forgetful) is closed: update the handover file, and the next chat of the same area starts
  from it.

## Agents (run inside a thread, independent of whoever wrote the thing)

An agent gets a fresh start: it has not seen the writing, so it does not grade its own work. Give it the card texts (or the
screenshots) and one job. Its findings come back to the thread; the thread decides, and only the owner approves wording.

| Agent | Used by | Its one job |
|---|---|---|
| **Čitateľ 12** | Obsah | reads a day as a 12-year-old: marks every sentence where it loses the thread, every word it does not know, what it would ask |
| **Čitateľ 20** | Obsah | reads the same day as a 20-year-old Gen Z non-physicist: unclear, childish, boring or contradictory places |
| **Fyzik-oponent** | Obsah, Kresby | checks every fact, number and analogy against physics; sources for years and numbers |
| **Strážca pojmov** | Obsah | across all 33 days: the same word for the same thing, no term before its day, no tip given away by the opening card or yesterday's teaser |
| **Obrázok ↔ text** | Kresby | looks at each card as an image and says whether the picture shows what the text says |

A day goes to the owner only after both readers find no place where they lose the thread.

## The shape of a handover file

1. **What this chat owns** — and what it must not touch.
2. **State today** — commit on main, what is in TestFlight, what waits for his test.
3. **How it works** — the few files and functions everything hangs on.
4. **Decisions** — his rules for the area, newest last, with the date.
5. **How to test** — the commands and their traps.
6. **Open** — what is unfinished, unverified, or waiting for his yes.

## What only the owner can do

Type passwords and verification codes; approve a store submission; test on his iPhone; set the project's own instructions in
Claude; say Y to a wording.
