# Obchody — handover (6 Dec 2026)

## 1. What this chat owns
The iOS app (TestFlight, App Store) and the Android app (Google Play): the Capacitor projects `android/`, `ios/`, `assets/`
(icon A and the launch screen), `capacitor.config.json`, `package*.json`, the workflows `.github/workflows/ios.yml` and
`android.yml`, store texts and pictures, reviews. The TestFlight upload through the branch `weirder-ci` of `RastoDee/paintiano`.

Not this chat's: the app's contents in `www/index.html` (built by `src/all.sh` from the other areas' sources).

## 2. State today
- **iOS:** the app record "weirder." exists in App Store Connect (bundle id `app.weirder`, created by him on 1 Dec 2026).
  TestFlight builds run on his iPhone. The newest upload: 18 Dec 2026, build 45 (version 1.0), rounds 7 and 8 of the critical pass, home "5 minút"
  (weirder commit `7cc2eec`). Before it: build 44, tester mode "weirder. beta" (7 taps on the mascot)
  (weirder commit `80424dd`). Before it: build 43, physics corrections of 17 cards and the D23 K5
  window, the new companion particle with its wave, the D29 K6 picture (weirder commit `1495dd7`). Before it: build 42, days 1–33 after
  the strict pass, the 13 "Pomalšie" windows, moving toys (weirder commit `7246bbc`). Before it: build 41, days 1–29 after the strict
  pass, day 30 and day 31 cards 1–4 from review round 4, new toys of days 28 and 29 (weirder commit `eaa1e97`). Before it: build 40, days 1–21 after review and strict pass, day 22 cards 1–3 from review round 4
  (weirder commit `adbab2e`). Before it: build 39, days 1–14 after the strict second pass
  (SK/EN/DE) plus the day 15–20 changes of review round 4 so far (weirder commit `58b8a5a`). Before it: build 38, days 13–14
  (`c955ec8`).
  **Version 1.0 (build 45) sent to App Review on his "odošli" 18 Dec 2026 22:52 (Bratislava), auto-release after approval.**
  19 Dec 2026: Apple asked for information (Guideline 2.1, new app): notes are in App Review Information
  (`weirder/review_notes.txt` on `weirder-ci`), he replied with a screen-recording link, resubmitted by `[store-resubmit]`
  (item marked resolved, then submitted): Waiting for Review.
  Not in mainland China (his choice: security assessment and AIGC filing required there; `[store-nochina]`).
- **Android (checked 14 Dec 2026):** the Capacitor project `android/` is complete (id `app.weirder`, name "weirder.", icon and
  launch screen). Every push to main builds a green debug APK (artifact `weirder-debug-apk`, e.g. run 49291050440 on `c4eab7c`
  = build 44 content plus the iPhone tap fix of `ed90242`). No `[aab]` build has ever run, so no upload key exists in the
  secrets yet. No Google Play account or listing is known. The sandbox cannot download GitHub artifacts (blob host blocked):
  fetch them through his PC or a GitHub release.
  Google Play for a new personal developer account: before production, a closed test with at least 12 testers for 14 days.
- **Android, 18 Dec 2026:** test APK from main `f2fe1ec` (rounds 7 and 8) in the `android-test` release (commit `434acc8`).
  The Google Play upload key was made on 18 Dec (alias `upload`, PKCS12, SHA-256 E6:62:EE:C7:…:7F:50:06) and lies only on his PC in
  `_work\android-kluc\` (with a README). It goes into this repo's Actions secrets `ANDROID_KEYSTORE_B64` and
  `ANDROID_KEYSTORE_PASSWORD` — he pastes them himself (Claude may not write secrets). Then a commit marked `[aab]` builds the
  signed bundle. Store texts: shared with the App Store (the TestFlight thread writes them, Google Play reuses them after his Y).

## 3. How it works
- **TestFlight upload** (signed with Paintiano's App Store Connect keys, so he handles no keys):
  ```
  git clone --branch weirder-ci https://github.com/RastoDee/paintiano pt-wci   (or: git fetch; git reset --hard origin/weirder-ci)
  git commit --allow-empty -m "weirder. do TestFlightu [testflight]"            (+ the session's attribution lines)
  git push origin weirder-ci
  gh run list --repo RastoDee/paintiano -L 1                                    (no branch filter; wait for "completed success")
  ```
  The job checks out `RastoDee/weirder` **main**, runs `npm ci`, `npx cap sync ios`, archives and uploads. The build number is
  the workflow's run number (`CURRENT_PROJECT_VERSION = github.run_number`) — read it, never count. One upload at a time.
  A commit marked `[bundle]` runs `weirder/asc_bundle.py` (bundle id and state), with `[testers]` also `asc_testers.py`.
- In a fresh sandbox the first `bash src/all.sh` fails on a missing `/tmp/sel.json`: copy `tools/sel.json` there first.
  The checks need `pip install playwright` (Chrome is at `/usr/bin/google-chrome`).
- **Only empty commits** go to `weirder-ci`; never weirder code, never another branch of the Paintiano repo (CLAUDE.md rule 9).
- **This repo's workflows** (on every push to main): `ios.yml` builds for the simulator (checks that the project compiles,
  no keys); `android.yml` builds a debug APK as an artifact; a commit marked `[aab]` builds the signed `.aab` for Google Play.
  A commit marked `[apk]` also puts the debug APK into the GitHub pre-release `android-test` (public, because the repo is):
  his phone link is https://github.com/RastoDee/weirder/releases/download/android-test/weirder-test.apk (always the newest).
- Native features: share sheet, haptics, local notifications (a reminder the day after at 18:00 and one after three quiet
  days, asked for by the app's own screen first), progress also in native Preferences.

- **Store page by script** (his choice 18 Dec 2026, "Skriptom cez weirder-ci": an exception to "only empty commits" on
  `weirder-ci` for these scripts): an empty commit on `weirder-ci` marked `[store-upload]` runs `weirder/asc_store.py` +
  `asc_age.py`: texts from `documentation/obchody/store.json` (SK, en-US, de-DE), screenshots from `assets/store/{iphone,ipad}/<lg>/`
  (sets APP_IPHONE_67 and APP_IPAD_PRO_3GEN_129, old ones replaced), category, copyright, newest VALID build, age 4+, free,
  all territories. `[store-probe]` only reads the state. Nothing is sent to review by these. Not possible by the API: App Privacy
  and the App Review contact (he fills them in App Store Connect).

## 4. Decisions (his, newest last)
- weirder. is iOS and Android only, free, SK/EN/DE; name "weirder.", id `app.weirder`. (30 Nov)
- A separate `weirder-ci` branch in the Paintiano repo signs and uploads with Paintiano's keys. (1 Dec, "Y")
- He does not run git pushes himself; Claude writes to the repo. (1 Dec)
- He tests in TestFlight with all days open (test switch) and needs a reset. (1 Dec)
- Build numbers are TestFlight's, never Claude's own count. (4 Dec)
- "rob test flight s tým, čo máš": a TestFlight build from main as it is, days 1–14 reviewed, later days half-way. (12 Dec)
- No TestFlight with a half-reviewed day: "Testflight incl 20 den", then "Počkať na koniec 21. dňa" — the next build waits until day 21's review is finished; then "Treba ale počkať na ten prísny check ešte" — also its strict pass. (12 Dec)
- Day 21 done, main already had day 22 cards 1–2: "Nahrať teraz" — build 40 went out with them. (12 Dec)
- "Vytvor android app": start the Android version; first a test build with the same content as TestFlight build 44. (14 Dec)
- He tests on his own Android phone; delivery by a public download link ("A"). Package name `app.weirder` ("ok").
  Google Play: he already has a developer account, Paintiano is on Android ("to vieš, veď Paintiano je aj na Androide"). (14 Dec)
- "Môžeme urobiť build … ale už pripraviť treba na review verziu 1.0." — "a samozrejme aj na Google Play.": version 1.0 is
  prepared for review in both stores; nothing is submitted without his explicit yes. (18 Dec)
- Google Play pictures in `assets/store/android/`: feature graphic 1024×500 SK/EN/DE (icon, the headline of screenshot 1 and
  the approved subtitle; "Y"), icon 512, phone screenshots = the approved iPhone ones widened to 9:16 (1620×2880, Play needs 16:9 or 9:16) with the dark background. (18 Dec)
- 18 Dec: checked in Play Console (his signed-in browser): his only developer account "paintiano" was **closed by Google on
  20 Mar 2024 for inactivity**. Google Play needs a new developer account (fee and identity check are his). He does not want
  to do the GitHub/Play steps himself ("Nevieš to urobiť ty … mne sa to nechce robiť").
- 18 Dec: Paintiano is on Play under the **organization account "Paintiano"** (Google account rasto@paintiano.app, account id
  7716717981146246094, no 12-tester rule). Claude created **weirder.** there (app.weirder, app id 4975552171699791248, default
  language en-US, free) and filled all 11 App content declarations: privacy URL, no ads, no login, no ad ID, not government,
  no financial/health features, trader status as the account, content rating (IARC: PEGI 3 / ESRB E / USK 0, educational),
  target ages 9–12, 13–15, 16–17, 18+ (Families policy) and the **Teacher Approved** program, data safety "no data collected".
  Default store listing en-US: texts from STORE_TEXTY.md, icon, feature graphic, 6 phone screenshots (draft). SK and DE
  listings not added yet (the language menu offers only paid translation; to find).
  Signing without GitHub secrets: the `[aab]` run builds an unsigned bundle into the release `android-play`; Claude signs it
  with the upload key and puts it on main (`assets/store/android/play/`), from where the browser uploads it. First bundle
  versionCode 323 uploaded to the internal testing track (draft, not published, no testers yet).

- 18 Dec 2026: version 1.0 goes to App Store review (texts in `documentation/obchody/STORE_TEXTY.md`, screenshots in
  `assets/store/`). The hidden switches ("weirder. beta", his 7 taps on the logo) stay in 1.0 ("Nechať, ako sú"): one
  build for TestFlight and the App Store. Support contact hello@paintiano.app.

## 5. How to test
After an upload: the run is green, the build appears in TestFlight (he sees it on the iPhone). Ask him to check the changed
day in the app.

## 6. Open
- Google Play: does a listing exist, who creates it, store texts and screenshots in SK/EN/DE.
- App Store: store texts, screenshots, privacy answers, the first review — only when he decides the app is ready.
- Release the next reviewed days to TestFlight when he asks (days 13–14 went out as build 38, days 1–14 after the second pass as build 39, both 12 Dec 2026).
