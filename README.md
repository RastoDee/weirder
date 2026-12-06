# weirder. – projekt pre App Store a Google Play

Capacitor 9, appId `app.weirder` (dá sa zmeniť v `capacitor.config.json` pred prvým nahratím, potom už nie).

## Čo je vnútri
- `www/index.html` – celá appka (SK / EN / DE, jazyk podľa telefónu, prepínač dole na domovskej obrazovke)
- `www/fonts/` – písma pribalené, appka nepotrebuje internet
- `assets/` – ikona A a úvodná obrazovka (zdroj pre `npm run assets`)
- `android/`, `ios/` – natívne projekty, ikony už vygenerované, len na výšku

## Natívne veci
- zdieľanie cez systémový hárok (Share)
- vibrácie (Haptics)
- pripomienka: po prvej zastávke sa appka spýta vlastnou obrazovkou, až potom príde systémové okno; potom jedna správa na druhý deň o 18:00 a jedna po troch dňoch ticha (LocalNotifications)
- postup uložený aj v natívnom úložisku (Preferences), ak systém vymaže webové

## Postup (treba Node 24+)
```
npm install
npx cap sync
npx cap open ios
npx cap open android
```
Podpisovanie a build rovnako ako pri Paintiane (Codemagic alebo Xcode / Android Studio).

## Neoverené
Natívny build tu nebežal. Na skutočnom telefóne treba vyskúšať: zdieľanie, vibrácie, pripomienku, bezpečné okraje pri výreze displeja.

## Zdroj appky a práca v projekte Weirder
- Celý zdroj appky (texty 33 dní, kresby, hračky, Ihrisko, preklady) je v `src/`, kontroly a pomôcky v `tools/`.
  Build: `bash src/all.sh` → `www/index.html`.
- Pravidlá pre chaty a agentov: `CLAUDE.md`. Kto čo vlastní: `documentation/chats/README.md`.
