# Kresby — handover (6 Dec 2026)

## 1. What this chat owns
The pictures on the cards and in the toys' static drawings: that each picture shows what its card says, is readable on a phone
and striking ("bombastické obrázky", his word). The mascot (the particle from the logo). Colour conventions.

Not this chat's: the card texts (Obsah), how a toy reacts (Appka). A picture that would need a different text: agree the text
in Obsah first.

## 2. State today
- Days 1–11: every card's picture checked against its text with him (1–4 Dec 2026).
- Days 12–33: checked by Claude on 5 Dec 2026; new or redrawn: 12 (quarks u, u, d with letters; d white), 14 (magnet red/blue),
  15 (banana firing a positron instead of two cats), 19 (tiny magnets red/blue instead of arrows; nucleus as magnet), 22 (qubit
  as a magnet; measurement → up 0 / down 1), 23 (magnet whose setting moves instead of a cat), 25 (two walkers on the globe
  meet at the pole), 28 (galaxies moving away faster the farther they are + red-shifted barcode, instead of the oldest-light
  map). In TestFlight since 5 Dec 2026. He has not reviewed these pictures yet (his round-4 review goes card by card).

## 3. How it works
- **Card 3** ("Toto ti vyrazí dych") draws from `src/days.js` (`art: function…` or `art: A.<name>` from `src/art.js`).
- **Cards 4, 5, 6, 8** draw from `src/art3.js`: functions `d<day><letter>` — `a` = card 4, `b` = card 5, `h` = card 6,
  `l` = card 8 (e.g. `d22a` = day 22, card 4).
- **Overrides** after the mascot step: `src/v8.py`, the `ART` string. A card's picture is replaced with
  `DAYS[d-1].cards[c-1].art = function () { return svg(<svg content>, <label>); };`, the label registered with
  `q(('sk', 'en', 'de'))` so it gets translated.
- Helpers (`src/art3.js`, viewBox 300 × 240): `ci(x,y,r,fill)`, `re(x,y,w,h,fill,rx)`, `pa(path,fill)`, `li(path,colour,width,dash,opacity)`,
  `ar(x1,y1,x2,y2,colour,width)`, `wv(x,y,len,amp,wavelength,colour,width)`, `sp(x,y,r,colour)` sparkle, `gx(x,y,scale,colour)`
  galaxy, `tx(x,y,text,size,fill)`. Colours: `Y3` yellow, `G3` green, `P3` pink, `B3` blue, `V3` violet, `R3` red, `W3` white,
  `N3` near-black (outlines), `S3` grey, `O3` orange.
- **The mascot trap:** `src/pal_patch.py` turns the N-th `cat(me({ ` in the built page into the mascot when N is in `PAL`
  (`FULL` = whole body). It counts in page order and asserts the total (`cnt[0] == 23`). Adding or removing a `cat(me({ `
  anywhere before an index shifts all later ones: recompute PAL / FULL and the assert. Overrides in `v8.py` run after it and
  avoid the problem.

## 4. Decisions (his, newest last)
- Every card's picture must fit its text; a borrowed picture from another day is a bug. (1 Dec)
- The companion is a particle (the dot from the logo), not a cat; the cat stays only where it is physics: day 4's experiment
  and day 32. (30 Nov, 1 Dec)
- Day 10–11: the tiny magnet, north = red end up/down; magnets red (north) / blue (south) `#FF5A4D` / `#4DA3FF`. (4 Dec)
- Day 7: floors with rooms (hydrogen, helium, lithium), no rings that look like orbits. (2–4 Dec)
- Day 8: the long wave vs the single crest pictures swapped to match the text. (4 Dec)
- Quarks: u green, d white; the electron blue (day 12). (5 Dec, Claude — confirm with him in round 4)
- "Bombastické obrázky" for days 12–33. (5 Dec)
- Book (private, not in this repo), chapter 17 laser picture: redrawn to match the app's words (floors, electron lifted up, photon lures out its copy, "trochu priepustné zrkadlo"); approved. Source and PNG live in the private book folder `_work\kniha\kresby\`. (12 Dec)
- Day 24 card 5 ("Aj pohyb čas spomaľuje"): the light clock replaces person + rocket (`d24b`). Left: clock standing, light straight up and down between two mirrors. Right: the same clock flying right (fainter earlier positions), light goes up and down at a slant, a longer path; white arrow = direction of flight. Same picture height, SK/EN/DE 844 px. His Y. (13 Dec)
- Day 32 card 3 ("Možno sa stanú všetky výsledky"): the world branches into two, not three, to match the text. A closed box with "?" on the left; top branch dead cat + blue person, bottom branch living cat + green person (same order as the text, same figures and colours as card 5). Drawn in `src/days.js`. Same height, SK/EN/DE 844 px. His Y. (13 Dec)
- Day 14 card 8 ("Pole, ktoré dáva hmotnosť", Higgs): the lamp is replaced (`d14l`). The ring tunnel seen from above, two pink protons fly against each other and collide (white spark); below, the field as a flat orange line (like cards 3 and 5) with one ripple, the Higgs boson, rising from the collision. Orange so it is not the green electron field. Card 6 stays the close-up of the collision. Same height, SK/EN/DE 844 px. His Y. (13 Dec)
- The companion particle (`pal()` in `src/pal_patch.py`): the curly tail at the lower left is gone; he said it looked like a sperm cell. Instead a wave passes through the particle from both sides and fades outwards (`WAVE`): the particle is also a wave, like the "w" of the logo ("balík vlny"). One function, so it changes everywhere at once (intro, home header, "Deň hotový", reminder question, Ihrisko, cards and toys). The rejected proposals (A clean ball, B wave under it, C dots around, E wave on the belly) are in `documentation/kresby/archiv/`. His pick: D. (14 Dec)
- Day 29 card 6 ("Tri rôzne merania hovoria to isté", `d29h`): the pie with a 1/20 slice is replaced, because the new text (physics review, Obsah) says invisible matter is about five times the matter from atoms; dark energy is not in it. Three clues point to a stack of five violet blocks (dark matter, "5×") beside one green block (matter from atoms, "1×"). Labels are numbers only, same in SK/EN/DE; 844 px in all three. The rejected pie of six slices ("5 : 1") is in `documentation/kresby/archiv/`. His pick: B. (14 Dec)

## 5. How to test
- `python3 tools/sheet.py sk 22 23` → `/tmp/sheet/d22_sk.png`: every card of the day on one sheet.
- `python3 tools/artshot.py sk 22-3 22-4 28-3` → `/tmp/sheet/arts.png`: only the pictures, larger. Read the PNG and compare
  each with its card text.
- `python3 tools/tele.py` → the teleport toy's five steps (day 23).
- Then the fit check (a bigger picture can push a card over 846 px) and `python3 tools/t5.py sk en de`.

## 6. Open
- Day 33, card 3: only text ("100 rokov"); weak.
- Day 19 toy: still arrows for the tiny magnets (the card pictures are magnets now).
- His review of the round-3 pictures (comes with Obsah's card-by-card review).
