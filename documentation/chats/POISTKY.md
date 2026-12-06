# Poistky — handover (6 Dec 2026)

## 1. What this chat owns
What keeps quality without the owner's eyes: the build, the checks and their automation, the web preview, this
documentation and `CLAUDE.md`, repo hygiene (`.gitignore`, what may be public). Files: `src/all.sh`, `src/i18n_*.py`,
`src/store_build.py`, `tools/`, `documentation/`, `CLAUDE.md`, `.gitignore`.

When a check finds a bug in a text, a picture or a toy, the fix belongs to that area's chat; this chat adds the check.

## 2. State today
- Until 6 Dec 2026 the whole source lived only in a cloud sandbox; the repo held only the built app. On 6 Dec it moved here
  (`src/`, `tools/`), with the paths made relative. A build from a fresh clone gives exactly the same `www/index.html`
  as the sandbox did.
- A copy of the old sandbox (sources, tools, review files) is on his PC: `_work\weirder-work-2026-12-06.tar.gz`.
- The checks run by hand in a chat; **nothing runs them automatically yet.**

## 3. How it works
- **Environment** (a cloud sandbox): `python3`, `node` (for `node --check`), Python `playwright` with Chrome at
  `/usr/bin/google-chrome`, Pillow for the sheets. Nothing to install for the build itself.
- **Build:** `bash src/all.sh` →
  `build.py` (shell + toys + pictures + days → `src/index.html`) → `pal_patch.py` (mascot) → `deep_patch.py` (deep cards,
  `tr/deep.json`) → `ihrisko.py` (`tr/ihrisko.json`) → `v8.py` (overrides, `tr/v8.json`) → `i18n_build.py` twice (store and web;
  applies `src/fix/fx*.py` in name order, writes `src/weirder.html`; must print `literály … chýba 0 kľúče []`) →
  `store_build.py` (writes `www/index.html`). Temporary files go to `/tmp` (`app.js`, `store_src.html`, `store.js`, `sel.json`).
- `src/index.html`, `src/weirder.html`, `src/pub/` are build outputs (git-ignored). `www/index.html` is committed.
- **Checks** (all read `src/weirder.html`):
  - `tools/peek.py LANG D-C …` card height ≤ 846; `tools/peek2.py` heading/paragraph heights; `tools/probe.py` tries
    alternative texts for one card.
  - `LG=xx tools/t3w.py` every toy; `LG=xx tools/t4w.py` daily tasks; `tools/t5.py sk en de` every card;
    `tools/t6.py sk en de` Ihrisko. Each ends with `errors [] 0`.
  - `tools/sheet.py`, `tools/artshot.py`, `tools/tele.py` pictures to look at (Kresby).
  - `tools/curgrep.py`, `tools/dumpdays.py` text search and day dumps (Obsah). Dumps go to `_work/` (git-ignored).
- **Text corrections:** `tools/t15.py` → `tools/gen15.py` → `src/fix/fxhf.py` (see OBSAH.md). `tools/sel.json` is the list of
  original strings the generator matches against; `tools/h/` holds round 2's generator for reference.
- **Web preview** (for him only, the app is not a web app): publish `src/weirder.html` as `index.html` to the artifact
  `51d1c1d9-bea7-4478-aced-d9da9a10d923` ("weirder."); read its current version first (`get_artifact`) and pass it as the base.
- **His PC:** `C:\Users\RastoDurica\Desktop\Weirder\weirder-app` is an older clone of this repo (from 1 Dec). GitHub `main` is
  the truth. The PC holds what must not be public: `_work\` (git-ignored) — expert reviews, review dumps, backups.

## 4. Decisions (his, newest last)
- Separate infrastructure, functionality and expertise into chats and agents, as in Paintiano 3.0. (6 Dec, "Y")
- The repo stays public (a private one would pay for the Mac builds). (6 Dec, "Y")
- Working files never only in a cloud sandbox. (preference, Dec 2026)

## 5. How to test
From a fresh clone: `bash src/all.sh` and `git status` — only intended files change; then the checks above.

## 6. Open (proposals, not decisions)
- A GitHub workflow that runs the build and the checks (fit in sk/en/de for all cards, t3w/t4w/t5/t6) on every push to main,
  so a broken card is seen before TestFlight. Written in the cloud, never onto the PC's `.github/` (protected).
- A check for MULTI hits in the text generator, so one prefix can never change two cards again.
- A check that no opening card or teaser contains the day's tip answer (rule 9).
