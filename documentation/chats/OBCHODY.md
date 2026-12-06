# Obchody — handover (6 Dec 2026)

## 1. What this chat owns
The iOS app (TestFlight, App Store) and the Android app (Google Play): the Capacitor projects `android/`, `ios/`, `assets/`
(icon A and the launch screen), `capacitor.config.json`, `package*.json`, the workflows `.github/workflows/ios.yml` and
`android.yml`, store texts and pictures, reviews. The TestFlight upload through the branch `weirder-ci` of `RastoDee/paintiano`.

Not this chat's: the app's contents in `www/index.html` (built by `src/all.sh` from the other areas' sources).

## 2. State today
- **iOS:** the app record "weirder." exists in App Store Connect (bundle id `app.weirder`, created by him on 1 Dec 2026).
  TestFlight builds run on his iPhone. The newest upload: 5 Dec 2026, round 3 of the texts (weirder commit `0911552`).
  Not sent to App Store review. To verify at the start: the newest build number in TestFlight.
- **Android:** a debug APK and, on demand, a signed bundle are built on GitHub. Whether a Google Play listing exists is
  **not known** — ask him / check before planning a release.
- `main` holds changes newer than TestFlight (day 13 texts, 6 Dec 2026).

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
- **Only empty commits** go to `weirder-ci`; never weirder code, never another branch of the Paintiano repo (CLAUDE.md rule 9).
- **This repo's workflows** (on every push to main): `ios.yml` builds for the simulator (checks that the project compiles,
  no keys); `android.yml` builds a debug APK as an artifact; a commit marked `[aab]` builds the signed `.aab` for Google Play.
- Native features: share sheet, haptics, local notifications (a reminder the day after at 18:00 and one after three quiet
  days, asked for by the app's own screen first), progress also in native Preferences.

## 4. Decisions (his, newest last)
- weirder. is iOS and Android only, free, SK/EN/DE; name "weirder.", id `app.weirder`. (30 Nov)
- A separate `weirder-ci` branch in the Paintiano repo signs and uploads with Paintiano's keys. (1 Dec, "Y")
- He does not run git pushes himself; Claude writes to the repo. (1 Dec)
- He tests in TestFlight with all days open (test switch) and needs a reset. (1 Dec)
- Build numbers are TestFlight's, never Claude's own count. (4 Dec)

## 5. How to test
After an upload: the run is green, the build appears in TestFlight (he sees it on the iPhone). Ask him to check the changed
day in the app.

## 6. Open
- Google Play: does a listing exist, who creates it, store texts and screenshots in SK/EN/DE.
- App Store: store texts, screenshots, privacy answers, the first review — only when he decides the app is ready.
- Release the day 13 changes (and the following round-4 batches) to TestFlight when he asks.
