# Ihrisko dňa, fáza 1: hračka s cieľom, prerozprávaj deň, opakovanie zo starších zastávok.
import json
s = open('index.html').read()
def rep(a, b):
    global s
    assert s.count(a) >= 1, a[:80]; s = s.replace(a, b, 1)
inc, tr = set(), {'en': {}, 'de': {}}
def q(x):
    inc.add(x[0].strip()); tr['en'][x[0].strip()] = x[1].strip(); tr['de'][x[0].strip()] = x[2].strip()
    return "'" + x[0].replace("\\", "\\\\").replace("'", "\\'") + "'"

# cieľ, kontrola (s = stav hračky, z = videné hodnoty sledovaného kľúča), sledovaný kľúč
G = [
 (("Stlm svetlo, kým uvidíš jednotlivé bodky.", "Dim the light until you see single dots.", "Dimme das Licht, bis du einzelne Punkte siehst."), "s.dim !== undefined && s.dim <= 12", None),
 (("Nájdi farbu, ktorá vyrazí elektróny, aj keď svetlo nezosilníš.", "Find a colour that knocks out electrons even if you do not make the light stronger.", "Finde eine Farbe, die Elektronen herausschlägt, auch wenn du das Licht nicht stärker machst."), "s.pc !== undefined && PH[s.pc][2] > 0 && !s.pm", None),
 (("Zapni sledovanie ciest a vystreľ aspoň 80 elektrónov.", "Turn on tracking the paths and fire at least 80 electrons.", "Schalte das Verfolgen der Wege ein und schieße mindestens 80 Elektronen."), "s.sw && (s.sd || []).length >= 80", None),
 (("Posúvaj od elektrónu až po mačku a sleduj, kedy zmiznú pásiky.", "Slide from the electron all the way to the cat and watch when the stripes vanish.", "Schieb vom Elektron bis zur Katze und schau, wann die Streifen verschwinden."), "z.v['0'] && z.v['4']", "st"),
 (("Vyrob všetky tri farby vodíka, ktoré hračka ukazuje.", "Make all three hydrogen colours the toy shows.", "Erzeuge alle drei Wasserstofffarben, die das Spielzeug zeigt."), "(s.seen || []).length >= 3", None),
 (("Zmeraj 200 atómov vodíka a pozri sa, kde elektrón nájdeš najčastejšie.", "Measure 200 hydrogen atoms and see where you find the electron most often.", "Miss 200 Wasserstoffatome und schau, wo du das Elektron am häufigsten findest."), "(s.d || []).length >= 200", None),
 (("Pridávaj elektróny až po neón.", "Add electrons up to neon.", "Füge Elektronen bis zum Neon hinzu."), "(s.n || 1) >= 10", None),
 (("Nastav miesto čo najpresnejšie a pozri sa, čo urobí rýchlosť.", "Set the place as precisely as you can and see what the speed does.", "Stell den Ort so genau wie möglich ein und schau, was die Geschwindigkeit macht."), "s.v !== undefined && s.v >= 95", None),
 (("Hoď 100 častíc o najhrubšiu stenu. Prejde aspoň jedna?", "Throw 100 particles at the thickest wall. Does even one get through?", "Wirf 100 Teilchen gegen die dickste Wand. Kommt wenigstens eins durch?"), "s.t === 2 && (s.h || []).length > 0", None),
 (("Zmeraj svoju časticu 6-krát a sleduj tú druhú.", "Measure your particle 6 times and watch the other one.", "Miss dein Teilchen 6-mal und beobachte das andere."), "(s.n || 0) >= 6", None),
 (("Porovnaj aspoň 4 rôzne plány s hranicou 33 %.", "Compare at least 4 different plans with the 33 % limit.", "Vergleiche mindestens 4 verschiedene Pläne mit der Grenze von 33 %."), "z.n >= 4", "p"),
 (("Priblíž až na samé dno, ku kvarkom.", "Zoom in all the way down, to the quarks.", "Zoom ganz nach unten, bis zu den Quarks."), "s.i === 5", None),
 (("Priraď všetky sily bez jedinej chyby.", "Match all the forces without a single mistake.", "Ordne alle Kräfte ohne einen einzigen Fehler zu."), "(s.i || 0) >= FQ.length && s.ok === FQ.length", None),
 (("Vyrob v poli aspoň päť kúskov vlnenia.", "Make at least five pieces of ripple in the field.", "Erzeuge im Feld mindestens fünf Stücke Welle."), "(s.r || []).length >= 5", None),
 (("Nechaj časticu a antičasticu stretnúť sa trikrát.", "Let the particle and antiparticle meet three times.", "Lass Teilchen und Antiteilchen dreimal aufeinandertreffen."), "(s.n || 0) >= 3", None),
 (("Priblíž platne k sebe čo najviac.", "Bring the plates as close together as you can.", "Bring die Platten so nah wie möglich zusammen."), "s.v !== undefined && s.v <= 3", None),
 (("Zapni a vypni bránu štyrikrát: 1, 0, 1, 0.", "Switch the gate on and off four times: 1, 0, 1, 0.", "Schalte das Gate viermal ein und aus: 1, 0, 1, 0."), "(s.n || 0) >= 4", None),
 (("Rozbehni lavínu až na 64 fotónov.", "Run the avalanche up to 64 photons.", "Lass die Lawine bis auf 64 Photonen wachsen."), "(s.p || 0) >= 64", None),
 (("Zapni magnet a pošli rádiový impulz.", "Switch on the magnet and send a radio pulse.", "Schalte den Magneten ein und sende einen Funkimpuls."), "z.v['2']", "st"),
 (("Schlaď keramiku tak, aby sa magnet vznášal.", "Cool the ceramic until the magnet floats.", "Kühle die Keramik, bis der Magnet schwebt."), "s.v !== undefined && s.v >= 94", None),
 (("Spoznaj všetky tri fľaše.", "Identify all three bottles.", "Erkenne alle drei Flaschen."), "Object.keys(s.ok || {}).length >= 3", None),
 (("Natoč qubit presne na 1 a over to 20 meraniami.", "Turn the qubit exactly to 1 and check it with 20 measurements.", "Dreh das Qubit genau auf 1 und prüf es mit 20 Messungen."), "s.v === 100 && s.c1 === 20", None),
 (("Prejdi teleportáciu až po posledný krok.", "Go through the teleportation to the last step.", "Geh die Teleportation bis zum letzten Schritt durch."), "z.v['4']", "i"),
 (("Porovnaj stôl so všetkými tromi miestami.", "Compare the table with all three places.", "Vergleiche den Tisch mit allen drei Orten."), "z.v['1'] && z.v['2'] && z.v['3']", "i"),
 (("Pošli svetlo tak blízko, aby sa už nevrátilo.", "Send the light so close that it never comes back.", "Schick das Licht so nah heran, dass es nie zurückkommt."), "s.v !== undefined && ray(1.6 + s.v * .064).cap", None),
 (("Vyskúšaj všetky tri veľkosti čiernej diery.", "Try all three sizes of black hole.", "Probiere alle drei Größen von Schwarzen Löchern."), "z.v['0'] && z.v['1'] && z.v['2']", "i"),
 (("Doveď hviezdu až po železo.", "Take the star all the way to iron.", "Bring den Stern bis zum Eisen."), "z.v['5']", "i"),
 (("Pretoč model až k najskoršiemu zobrazenému času.", "Rewind the model to the earliest time shown.", "Spul das Modell bis zur frühesten gezeigten Zeit zurück."), "s.v !== undefined && s.v >= 99", None),
 (("Pridaj toľko neviditeľnej hmoty, aby rýchlosť sedela s meraním.", "Add enough invisible matter for the speed to match the measurement.", "Füge so viel unsichtbare Masse hinzu, dass die Geschwindigkeit zur Messung passt."), "s.v !== undefined && Math.abs(Math.round(90 * Math.sqrt(1 + s.v / 10)) - 220) <= 15", None),
 (("Spájaj sily, kým sa dá.", "Join the forces as far as you can.", "Verbinde die Kräfte, so weit es geht."), "z.v['4']", "i"),
 (("Zahraj všetky štyri tóny.", "Play all four tones.", "Spiel alle vier Töne."), "z.v['0'] && z.v['1'] && z.v['2'] && z.v['3']", "m"),
 (("Otvor 10 krabíc v modeli mnohých svetov a pozri sa, koľko je vetiev.", "Open 10 boxes in the many-worlds model and see how many branches there are.", "Öffne 10 Kisten im Viele-Welten-Modell und schau, wie viele Zweige es gibt."), "z.v['10']", "n"),
 (("Prečítaj si všetky štyri výklady.", "Read all four interpretations.", "Lies alle vier Deutungen."), "z.v['0'] && z.v['1'] && z.v['2'] && z.v['3']", "i"),
]
U = {k: q(v) for k, v in {
 'pill': ("Ihrisko dňa ", "Playground · day ", "Spielplatz · Tag "),
 'rest': ("Zvyšok dňa je tvoj", "The rest of the day is yours", "Der Rest des Tages gehört dir"),
 'open': ("Ihrisko dňa je otvorené: krátke hry o dnešku. Asi tri minúty.", "Today's playground is open: short games about today. About three minutes.", "Der Spielplatz des Tages ist offen: kurze Spiele über heute. Etwa drei Minuten."),
 'go': ("Pohraj sa s dneškom", "Play with today", "Spiel mit dem heutigen Tag"),
 'later': ("Neskôr, domov", "Later, home", "Später, nach Hause"),
 'any': ("Hraj v akomkoľvek poradí.", "Play in any order.", "Spiel in beliebiger Reihenfolge."),
 'toy': ("Hračka s cieľom", "Toy with a goal", "Spielzeug mit Ziel"),
 'ret': ("Prerozprávaj deň", "Retell the day", "Erzähl den Tag nach"),
 'retsub': ("Zoraď štyri vety tak, ako išiel deň", "Put four sentences in the order of the day", "Bring vier Sätze in die Reihenfolge des Tages"),
 'rev': ("Na zopakovanie", "To review", "Zum Wiederholen"),
 'revsub': ("Otázky zo starších zastávok", "Questions from earlier stops", "Fragen von früheren Stationen"),
 'okk': ("Splnené", "Done", "Geschafft"),
 'fin': ("Hotovo, ukáž výsledok", "Done, show the result", "Fertig, zeig das Ergebnis"),
 'home': ("Späť domov", "Back home", "Zurück zum Start"),
 'rh': ("Zoraď vety tak, ako išiel deň", "Put the sentences in the order of the day", "Ordne die Sätze so, wie der Tag lief"),
 'rhelp': ("Ťukaj na vety v správnom poradí. Ťuknutím na zaradenú vetu ju vrátiš.", "Tap the sentences in the right order. Tap a placed sentence to put it back.", "Tippe die Sätze in der richtigen Reihenfolge an. Tippe auf einen eingereihten Satz, um ihn zurückzulegen."),
 'rok': ("Presne tak. Takto išiel deň.", "Exactly. That is how the day went.", "Genau. So lief der Tag."),
 'rbad': ("Niečo je inak. Zelené sedí, ružové nie.", "Something is off. Green fits, pink does not.", "Etwas stimmt nicht. Grün passt, Rosa nicht."),
 'rshow': ("Takto išiel deň. Nabudúce to dáš.", "This is how the day went. Next time you will get it.", "So lief der Tag. Nächstes Mal schaffst du es."),
 'again': ("Skúsiť znova", "Try again", "Noch mal versuchen"),
 'back': ("Späť na ihrisko", "Back to the playground", "Zurück zum Spielplatz"),
 'next': ("Ďalej", "Next", "Weiter"),
 'revp': ("Na zopakovanie · deň ", "Review · day ", "Wiederholung · Tag "),
 'revn': ("Otázky sa vracajú zo starších zastávok. Tak si to zapamätáš najlepšie.", "Questions come back from earlier stops. That is how you remember best.", "Fragen von früheren Stationen kommen zurück. So merkst du es dir am besten."),
 'fh': ("Dnešok máš v hlave.", "Today is in your head.", "Den heutigen Tag hast du im Kopf."),
 'done': ("splnené", "done", "geschafft"),
 'first': ("na prvý raz", "first try", "beim ersten Mal"),
 'more': ("na viac pokusov", "in a few tries", "mit mehreren Versuchen"),
 'right': ("správne ", "correct ", "richtig "),
 'star': ("Hviezda tohto dňa teraz na mape žiari naplno.", "This day's star now shines at full strength on the map.", "Der Stern dieses Tages leuchtet jetzt voll auf der Karte."),
 'map': ("Na mapu", "To the map", "Zur Karte"),
 'ph': ("Každá zastávka má svoje ihrisko", "Every stop has its playground", "Jede Station hat ihren Spielplatz"),
 'pp': ("Hračka s cieľom, prerozprávanie dňa a opakovanie. Hraj sa, ako dlho chceš.", "A toy with a goal, retelling the day and review. Play as long as you like.", "Ein Spielzeug mit Ziel, den Tag nacherzählen und wiederholen. Spiel, so lange du willst."),
 'd1': (" deň", " day", " Tag"),
 'd2': (" dni", " days", " Tage"),
 'd5': (" dní", " days", " Tage"),
 'pl': ("Ihrisko", "Playground", "Spielplatz"),
}.items()}
GJS = ',\n  '.join('[%s, function (s, z) { return %s; }%s]' % (q(t), c, (", '%s'" % k) if k else '') for t, c, k in G)
X = '\\u2713'
JS = r'''
// ---------- ihrisko dňa ----------
var GOALS = [
  ''' + GJS + r'''
];
function ihToy(d) { var c = DAYS[d].cards; for (var i = 0; i < c.length; i++) if (c[i].w) return i; return -1; }
function ihSt(d) { S.ih = S.ih || {}; S.ih[d] = S.ih[d] || {}; return S.ih[d]; }
function ihRet(d) { var c = DAYS[d].cards, out = []; for (var i = 2; i < c.length - 1 && out.length < 4; i++) { var k = c[i]; if (k.qz || k.w || k.end || k.map || k.k === DAYS[d].cards[c.length - 1].k) continue; out.push(i); } return out.length === 4 ? out : []; }
function ihQz(d) { var c = DAYS[d].cards; for (var i = c.length - 1; i >= 0; i--) if (c[i].qz && c[i].qz.a !== undefined) return i; return -1; }
function ihRev(d) { var L = [], ok = function (x) { return x >= 0 && x < 33 && (S.done.indexOf(x) >= 0 || S.all || location.hash === '#vsetko') && ihQz(x) >= 0; }; if (ok(d - 1)) L.push(d - 1); var o = d >= 7 ? d - 7 : d - 3; if (o !== d - 1 && ok(o)) L.push(o); return L; }
function ihGames(d) { if (d === undefined || d < 0 || d >= 33 || DAYS[d].secret) return []; var g = []; if (GOALS[d] && ihToy(d) >= 0) g.push('g'); if (ihRet(d).length) g.push('r'); if (ihRev(d).length) g.push('o'); return g; }
function ihDoneN(d) { var st = (S.ih || {})[d] || {}; return ihGames(d).filter(function (k) { return !!st[k]; }).length; }
function ihAll(d) { var n = ihGames(d).length; return n > 0 && ihDoneN(d) === n; }
function ihBz(p) { try { if (navigator.vibrate) navigator.vibrate(p); } catch (e) {} }
function ihX() { return '<button class="x" data-a="home" aria-label="Zavrieť"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button>'; }
function ihPill(t, dark) { return '<span class="pill sg" style="background:' + (dark ? '#0A0A0F' : '#C8FF3E') + ';color:' + (dark ? '#C8FF3E' : '#0A0A0F') + ';transform:rotate(-3deg)">' + t + '</span>'; }
function ihGoalTxt() { var d = V.goal, ok = !!ihSt(d).g; return (ok ? '<span style="color:#C8FF3E">''' + X + r''' </span>' : '') + GOALS[d][0] + (ok ? ' <span class="pop" style="display:inline-block;color:#0A0A0F;background:#C8FF3E;border-radius:99px;padding:2px 10px;font-size:15px;vertical-align:middle">' + ''' + U['okk'] + r''' + '</span>' : ''); }
function ihWrap(h) { var k = DAYS[V.day].cards[V.card]; h = h.replace('>' + k.k + '</span>', '>' + ''' + U['toy'] + r''' + '</span>'); return h.replace('>' + k.h.replace('{m}', esc(S.name)) + '</h1>', ' style="font-size:clamp(22px,6.4vw,27px);line-height:1.12"><span id="gl">' + ihGoalTxt() + '</span></h1>'); }
var IHZ = { v: {}, n: 0 };
function ihCheck() {
  if (V.goal === undefined || V.view !== 'story' || !S.started) return; var g = GOALS[V.goal], s = V.w || {};
  if (g[2] && s[g[2]] !== undefined) { var key = typeof s[g[2]] === 'object' ? JSON.stringify(s[g[2]]) : String(s[g[2]]); if (!IHZ.v[key]) { IHZ.v[key] = 1; IHZ.n++; } }
  var st = ihSt(V.goal); if (st.g) return; var ok = false; try { ok = !!g[1](s, IHZ); } catch (e) {}
  if (ok) { st.g = 1; save(); ihBz([12, 60, 12]); var el = document.getElementById('gl'); if (el) el.innerHTML = ihGoalTxt(); }
}
setInterval(ihCheck, 300);
function ihRow(a, n, t, sub, ok) { return '<button class="day" data-a="' + a + '" style="background:' + (ok ? '#16161F' : '#C8FF3E') + ';color:' + (ok ? '#fff' : '#0A0A0F') + ';min-height:72px;padding:12px 16px"><span class="n sg" style="font-size:30px;' + (ok ? 'color:#C8FF3E' : '') + '">' + (ok ? '\u2713' : n) + '</span><span class="sg" style="font-size:18px;line-height:1.1">' + t + '<small style="font-size:13px;line-height:1.25">' + sub + '</small></span></button>'; }
function viewIhk() { var d = V.ihd; return '<div class="row" style="margin-top:0">' + ihPill(''' + U['pill'] + r''' + (d + 1)) + ihX() + '</div><h1 class="sg big">' + ''' + U['rest'] + r''' + '</h1><p style="font-size:17px;color:#E4E4EC">' + ''' + U['open'] + r''' + '</p><div class="art"><svg class="flo" width="200" height="200" viewBox="-14 -6 248 248" aria-hidden="true">' + pal(me({ full: 1, eyes: 'j' })) + '</svg></div><button class="cta sg" data-a="ihd" data-v="' + d + '" style="background:#C8FF3E;color:#0A0A0F">' + ''' + U['go'] + r''' + '</button><button class="ghostb sg" data-a="home" style="margin-top:10px">' + ''' + U['later'] + r''' + '</button>'; }
function viewIh() {
  var d = V.ihd, st = ihSt(d), gs = ihGames(d), n = ihDoneN(d), rows = '', num = 0;
  gs.forEach(function (k) { num++;
    if (k === 'g') rows += ihRow('ihg', num, ''' + U['toy'] + r''', GOALS[d][0], st.g);
    if (k === 'r') rows += ihRow('ihr', num, ''' + U['ret'] + r''', ''' + U['retsub'] + r''', st.r);
    if (k === 'o') rows += ihRow('iho', num, ''' + U['rev'] + r''', DAYS[ihRev(d)[0]].cards[ihQz(ihRev(d)[0])].h, st.o); });
  return '<div class="row" style="margin-top:0">' + ihPill(''' + U['pill'] + r''' + (d + 1)) + ihX() + '</div><h1 class="sg">' + DAYS[d].star + '</h1><p style="font-size:16px;color:#E4E4EC">' + ''' + U['any'] + r''' + '</p>' + rows +
    '<div class="sg" style="text-align:center;font-size:15px;color:#B9B9C6;margin-top:14px">' + n + ' / ' + gs.length + '</div><div style="flex:1"></div>' +
    (n === gs.length ? '<button class="cta sg" data-a="ihf" style="background:#C8FF3E;color:#0A0A0F">' + ''' + U['fin'] + r''' + '</button>' : '<button class="ghostb sg" data-a="home" style="margin-top:8px">' + ''' + U['home'] + r''' + '</button>');
}
function viewIhr() {
  var d = V.ihd, R = V.rt, L = ihRet(d), done = R.pick.length === 4, chk = R.res;
  var slots = R.pick.map(function (ci, j) { var c = DAYS[d].cards[ci], col = chk === undefined ? '#fff' : L[j] === ci ? '#C8FF3E' : '#FF5CA8';
    return '<button class="sg" data-a="ihx" data-v="' + j + '" style="display:flex;gap:10px;align-items:flex-start;width:100%;text-align:left;border-radius:18px;padding:11px 14px;font-size:16px;line-height:1.2;margin-top:8px;background:' + col + ';color:#0A0A0F;border:3px solid ' + col + '"><b style="font-size:20px;line-height:1">' + (j + 1) + '</b><span>' + c.h + '</span></button>'; }).join('');
  var left = R.order.filter(function (ci) { return R.pick.indexOf(ci) < 0; }).map(function (ci) { return '<button class="sg" data-a="ihp" data-v="' + ci + '" style="display:block;width:100%;text-align:left;border-radius:18px;padding:11px 14px;font-size:16px;line-height:1.2;margin-top:8px;border:3px solid #fff">' + DAYS[d].cards[ci].h + '</button>'; }).join('');
  var fb = chk === 1 ? ''' + U['rok'] + r''' : chk === 0 ? ''' + U['rbad'] + r''' : chk === 2 ? ''' + U['rshow'] + r''' : ''' + U['rhelp'] + r''';
  return '<div class="row" style="margin-top:0">' + ihPill(''' + U['ret'] + r''') + ihX() + '</div><h1 class="sg" style="font-size:clamp(24px,7vw,30px)">' + ''' + U['rh'] + r''' + '</h1>' + slots + left +
    '<p class="' + (chk !== undefined ? 'pop' : '') + '" style="font-size:16px;margin-top:12px;' + (chk === undefined ? 'color:#B9B9C6' : '') + '">' + fb + '</p><div style="flex:1"></div>' +
    (chk === 0 ? '<button class="cta sg" data-a="ihz" style="background:#fff;color:#0A0A0F">' + ''' + U['again'] + r''' + '</button>' : chk !== undefined ? '<button class="cta sg" data-a="ihb" style="background:#C8FF3E;color:#0A0A0F">' + ''' + U['back'] + r''' + '</button>' : '');
}
function viewIho() {
  var O = V.oq, x = O.list[O.i], ci = ihQz(x), c = DAYS[x].cards[ci], z = c.qz, pick = O.pick, done = pick !== undefined;
  var opts = z.o.map(function (t, i) { var st = 'border:3px solid #fff;';
    if (done && i === z.a) st = 'border:3px solid #C8FF3E;background:#C8FF3E;color:#0A0A0F;'; else if (done && i === pick) st = 'border:3px solid #FF5CA8;background:#FF5CA8;color:#0A0A0F;'; else if (done) st += 'opacity:.45;';
    return '<button class="sg" data-a="ihq" data-v="' + i + '" style="display:block;width:100%;text-align:left;border-radius:20px;padding:13px 16px;font-size:17px;line-height:1.2;margin-top:10px;' + st + '">' + t + '</button>'; }).join('');
  return '<div class="row" style="margin-top:0">' + ihPill(''' + U['revp'] + r''' + (x + 1)) + ihX() + '</div><h1 class="sg" style="font-size:clamp(24px,7vw,30px);line-height:1.08">' + c.h + '</h1>' + opts +
    (done ? '<p class="pop" style="font-size:16px">' + z.w[pick] + '</p>' : '<p style="font-size:14px;color:#B9B9C6;margin-top:12px">' + ''' + U['revn'] + r''' + '</p>') + '<div style="flex:1"></div>' +
    '<button class="cta sg" data-a="ihn" style="background:#C8FF3E;color:#0A0A0F' + (done ? '' : ';opacity:.35') + '">' + (O.i < O.list.length - 1 ? ''' + U['next'] + r''' : ''' + U['back'] + r''') + '</button>';
}
function viewIhf() {
  var d = V.ihd, st = ihSt(d), gs = ihGames(d), rows = '';
  gs.forEach(function (k) { var t = k === 'g' ? ''' + U['toy'] + r''' : k === 'r' ? ''' + U['ret'] + r''' : ''' + U['rev'] + r''', r = k === 'g' ? ''' + U['done'] + r''' : k === 'r' ? (st.r === 2 ? ''' + U['first'] + r''' : ''' + U['more'] + r''') : ''' + U['right'] + r''' + (st.o || [0, 0])[0] + ' / ' + (st.o || [0, 0])[1];
    rows += '<div style="display:flex;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:2px solid #22222D;font-size:16px"><span class="sg">' + t + '</span><span style="color:#C8FF3E;text-align:right">' + r + '</span></div>'; });
  return '<div class="row" style="margin-top:0">' + ihPill(''' + U['pill'] + r''' + (d + 1)) + ihX() + '</div><h1 class="sg big">' + ''' + U['fh'] + r''' + '</h1>' + rows +
    '<div style="display:flex;justify-content:center;margin-top:10px">' + map(0, -1).replace('width="350" height="320"', 'style="width:100%;max-width:300px;height:auto;max-height:26dvh"') + '</div><p style="font-size:16px;text-align:center">' + ''' + U['star'] + r''' + '</p><div style="flex:1"></div><button class="cta sg" data-a="ihm" style="background:#C8FF3E;color:#0A0A0F">' + ''' + U['map'] + r''' + '</button>';
}
function viewIhAny(v) { return v === 'ihk' ? viewIhk() : v === 'ihr' ? viewIhr() : v === 'iho' ? viewIho() : v === 'ihf' ? viewIhf() : viewIh(); }
function ihClick(a, v) {
  if (a === 'ihd') { V.ihd = +v; V.view = 'ih'; V.goal = undefined; return true; }
  if (a === 'ihg') { V.view = 'story'; V.day = V.ihd; V.card = ihToy(V.ihd); V.w = {}; V.solo = true; V.goal = V.ihd; IHZ = { v: {}, n: 0 }; return true; }
  if (a === 'ihr' || a === 'ihz') { var L = ihRet(V.ihd), o = L.slice(); for (var i = o.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = o[i]; o[i] = o[j]; o[j] = t; } if (o.join() === L.join()) o.reverse(); V.rt = { order: o, pick: [], res: undefined, tries: a === 'ihz' ? V.rt.tries : 0 }; V.view = 'ihr'; return true; }
  if (a === 'ihp') { V.enter = false; var R = V.rt; if (R.res !== undefined || R.pick.length >= 4) return true; R.pick.push(+v); if (R.pick.length === 4) { var L2 = ihRet(V.ihd), ok = R.pick.join() === L2.join(); R.tries++; if (ok) { R.res = 1; ihBz(12); } else if (R.tries >= 2) { R.res = 2; R.pick = L2.slice(); ihBz([20, 40, 20]); } else { R.res = 0; ihBz([20, 40, 20]); } if (R.res) { var st = ihSt(V.ihd); st.r = Math.max(st.r || 0, R.res === 1 && R.tries === 1 ? 2 : 1); save(); } } return true; }
  if (a === 'ihx') { V.enter = false; var R2 = V.rt; if (R2.res === undefined) R2.pick.splice(+v, 1); return true; }
  if (a === 'iho') { V.oq = { list: ihRev(V.ihd), i: 0, pick: undefined, ok: 0 }; V.view = 'iho'; return true; }
  if (a === 'ihq') { V.enter = false; var O = V.oq; if (O.pick !== undefined) return true; O.pick = +v; var z = DAYS[O.list[O.i]].cards[ihQz(O.list[O.i])].qz; if (+v === z.a) O.ok++; ihBz(+v === z.a ? 12 : [20, 40, 20]); return true; }
  if (a === 'ihn') { var O2 = V.oq; if (O2.pick === undefined) return true; if (O2.i < O2.list.length - 1) { O2.i++; O2.pick = undefined; } else { ihSt(V.ihd).o = [O2.ok, O2.list.length]; save(); V.view = 'ih'; } return true; }
  if (a === 'ihb') { V.view = 'ih'; return true; }
  if (a === 'ihf') { ihSt(V.ihd).f = 1; save(); V.view = 'ihf'; return true; }
  if (a === 'ihm') { V.focus = V.ihd; V.view = 'home'; return true; }
  return false;
}
function viewPlay() {
  var list = DAYS.map(function (d, i) { if (i >= 33 || S.done.indexOf(i) < 0 || !ihGames(i).length) return ''; var n = ihDoneN(i), t = ihGames(i).length, all = n === t;
    return '<button class="day" data-a="ihd" data-v="' + i + '" style="background:' + (all ? '#16161F' : '#22222D') + ';color:#fff;min-height:64px;padding:10px 18px"><span class="n sg" style="font-size:26px;color:#C8FF3E">' + (i + 1) + '</span><span class="sg" style="font-size:17px;line-height:1.1">' + d.star + '<small style="color:' + (all ? '#C8FF3E' : '#B9B9C6') + '">' + (all ? '\u2713 ' : '') + n + ' / ' + t + '</small></span></button>'; }).join('');
  return '<div class="row" style="margin-top:0">' + ihPill(''' + U['pl'] + r''') + ihX() + '</div><h1 class="sg">' + ''' + U['ph'] + r''' + '</h1><p style="font-size:16px;color:#E4E4EC">' + ''' + U['pp'] + r''' + '</p>' + list;
}
'''
JS = JS.replace("'''" , "")
# vložiť kód pred obrazovky
rep("function viewStory() {", JS + "\nfunction viewStory() {")
# odstrániť starý viewPlay (zostane nový, definovaný neskôr, ale pre istotu premenujeme starý)
rep("function viewPlay() {\n  var list = DAYS.map(function (d, i) { return S.done.indexOf(i) >= 0 && d.cards[2] && d.cards[2].w", "function viewPlayOld() {\n  var list = DAYS.map(function (d, i) { return S.done.indexOf(i) >= 0 && d.cards[2] && d.cards[2].w")
# render: pozadie a prepínač
rep("v === 'hook' || v === 'home' || v === 'play' ? '#0A0A0F'", "v === 'hook' || v === 'home' || v === 'play' || v.indexOf('ih') === 0 ? '#0A0A0F'")
rep(": v === 'chs' ? viewChs() : viewStory())", ": v === 'chs' ? viewChs() : v.indexOf('ih') === 0 ? viewIhAny(v) : viewStory())")
# cieľ nad hračkou
rep("  if (!k.qz) return viewStory0();", "  if (!k.qz) return V.goal !== undefined && V.solo ? ihWrap(viewStory0()) : viewStory0();")
# klik: ihrisko akcie hneď na začiatku spracovania
rep("  if (a === 'bow') { S.bow = v; save(); }", "  if (a.indexOf('ih') === 0 && ihClick(a, v)) return render();\n  if (a === 'bow') { S.bow = v; save(); }")
# návrat z hračky v režime cieľa na ihrisko dňa
rep("else if (V.solo && (a === 'next' || a === 'home')) { V.view = 'play'; V.solo = false; V.w = {}; }", "else if (V.solo && (a === 'next' || a === 'home')) { V.view = V.goal !== undefined ? 'ih' : 'play'; V.solo = false; V.w = {}; V.goal = undefined; }")
rep("else if (a === 'play') { V.view = 'play'; V.solo = false; }", "else if (a === 'play') { V.view = 'play'; V.solo = false; V.goal = undefined; }")
# po dokončení dňa pozvánka na ihrisko
rep("if (fresh && GAIN[V.day]) { V.gain = V.day; V.view = 'gain'; V.enter = true; } else V.view = 'home'; }", "V.ihd = fresh ? V.day : undefined; if (fresh && GAIN[V.day]) { V.gain = V.day; V.view = 'gain'; V.enter = true; } else V.view = fresh && ihGames(V.day).length ? 'ihk' : 'home'; }")
rep("CAP.LocalNotifications ? 'ask' : 'home'; V.enter = true; }", "CAP.LocalNotifications ? 'ask' : V.ihd !== undefined && ihGames(V.ihd).length ? 'ihk' : 'home'; V.enter = true; }")
rep("if (S.rem) remind(); V.view = 'home'; }", "if (S.rem) remind(); V.view = V.ihd !== undefined && ihGames(V.ihd).length ? 'ihk' : 'home'; }")
# domov: tlačidlo Ihrisko počíta dni s ihriskom
rep("""'<button class="tog sg" data-a="play" style="margin-top:10px">Ihrisko · ' + S.done.filter(function (i) { return DAYS[i].cards[2] && DAYS[i].cards[2].w; }).length + (S.done.length === 1 ? ' hračka' : S.done.length < 5 ? ' hračky' : ' hračiek') + '</button>'""",
    """(function () { var np = S.done.filter(function (i) { return ihGames(i).length; }).length; return np ? '<button class="tog sg" data-a="play" style="margin-top:10px">Ihrisko · ' + np + (np === 1 ? """ + U['d1'] + """ : np < 5 ? """ + U['d2'] + """ : """ + U['d5'] + """) + '</button>' : ''; })()""")
# mapa: hviezda s hotovým ihriskom má prstenec
rep("""r="' + (i === lab ? 12 : 8) + '" fill="#C8FF3E"/></g>';""", """r="' + (i === lab ? 12 : 8) + '" fill="#C8FF3E"/>' + (typeof ihAll === 'function' && ihAll(i) ? '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + (i === lab ? 19 : 14) + '" fill="#C8FF3E" opacity=".18"/><circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + (i === lab ? 26 : 20) + '" fill="#C8FF3E" opacity=".08"/>' : '') + '</g>';""")
rep('>elektrónov<br>na stene</div>', '>elektrónov na<br>stene</div>')
for k, e, d in (('elektrónov na', 'electrons on', 'Elektronen an'), ('stene', 'the wall', 'der Wand')):
    inc.add(k); tr['en'][k] = e; tr['de'][k] = d
open('index.html', 'w').write(s)
json.dump({'include': sorted(inc), 'en': tr['en'], 'de': tr['de']}, open('tr/ihrisko.json', 'w'), ensure_ascii=False, indent=0)
print('ihrisko ok', len(inc))
