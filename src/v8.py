# Úpravy hračiek a kresieb podľa posudku v8: neúplná stopa pri štrbinách, štyri výsledky teleportácie,
# Bellova hračka s lokalitou, Groverova kresba s ôsmimi stĺpcami a čiarou priemeru, cieľ ihriska 3. dňa.
import json
s = open('index.html').read()
def rep(a, b):
    global s
    assert s.count(a) >= 1, a[:80]; s = s.replace(a, b, 1)
inc, tr = set(), {'en': {}, 'de': {}}
def q(x):
    inc.add(x[0].strip()); tr['en'][x[0].strip()] = x[1].strip(); tr['de'][x[0].strip()] = x[2].strip()
    return "'" + x[0].replace("\\", "\\\\").replace("'", "\\'") + "'"

# --- 3. deň: tri stavy stopy (žiadna, neúplná, jasná)
L0 = q(("Stopu nenechá žiadny", "No electron leaves a trace", "Kein Elektron hinterlässt eine Spur"))
L1 = q(("Stopu nechá každý druhý", "Every second one leaves a trace", "Jedes zweite hinterlässt eine Spur"))
L2 = q(("Stopu nechá každý", "Every one leaves a trace", "Jedes hinterlässt eine Spur"))
rep("""'<button class="tog sg" data-a="watch" aria-pressed="' + !!V.w.sw + '">' + (V.w.sw ? 'Sleduješ, kadiaľ letia' : 'Sleduj, kadiaľ letia') + '</button>'""",
    """'<button class="tog sg" data-a="watch" aria-pressed="' + !!V.w.sw + '">' + [""" + L0 + ", " + L1 + ", " + L2 + """][V.w.sw || 0] + '</button>'""")
rep("else if (a === 'watch') { V.w.sw = !V.w.sw; V.w.sd = []; }", "else if (a === 'watch') { V.w.sw = ((V.w.sw || 0) + 1) % 3; V.w.sd = []; }")
rep("V.w.sd.push([slitSample(V.w.sw), Math.random(), V.w.sw ? 1 : 0])", "V.w.sd.push([slitSample(V.w.sw === 2 || (V.w.sw === 1 && Math.random() < .5)), Math.random(), V.w.sw || 0])")
rep("x.fillStyle = p[2] ? '#FF5CA8' : '#C8FF3E';", "x.fillStyle = ['#C8FF3E', '#FFD23E', '#FF5CA8'][p[2] ? +p[2] : 0];")
H1 = q(("Stopu nechá asi každý druhý elektrón. Strieľaj ďalej.", "About every second electron leaves a trace. Keep firing.", "Etwa jedes zweite Elektron hinterlässt eine Spur. Schieß weiter."))
H2 = q(("Pásiky sú slabšie, ale nezmizli. Kreslia ich elektróny, ktoré stopu nenechali.", "The stripes are weaker but have not vanished. The electrons that left no trace draw them.", "Die Streifen sind schwächer, aber nicht verschwunden. Die Elektronen ohne Spur zeichnen sie."))
rep("t.textContent = n === 0 ? ", "t.textContent = V.w.sw === 1 && n > 0 ? (n < 120 ? " + H1 + " : " + H2 + ") : n === 0 ? ")
G3 = q(("Nastav, aby stopu nechal každý elektrón, a vystreľ aspoň 80 elektrónov.", "Make every electron leave a trace and fire at least 80 electrons.", "Stell ein, dass jedes Elektron eine Spur hinterlässt, und schieß mindestens 80 Elektronen."))
rep("'Zapni sledovanie ciest a vystreľ aspoň 80 elektrónov.', function (s, z) { return s.sw && (s.sd || []).length >= 80; }",
    G3 + ", function (s, z) { return s.sw === 2 && (s.sd || []).length >= 80; }")

# --- 23. deň: teleportácia so štyrmi výsledkami
T3a = q(("Výsledok merania sú dva obyčajné bity, jedna zo štyroch možností. Pošle ich Bobovi správou. Tá letí najviac rýchlosťou svetla.", "The result of the measurement is two ordinary bits, one of four possibilities. She sends them to Bob in a message. It travels at most at the speed of light.", "Das Messergebnis sind zwei gewöhnliche Bits, eine von vier Möglichkeiten. Sie schickt sie Bob als Nachricht. Die fliegt höchstens mit Lichtgeschwindigkeit."))
T4a = q(("Bity 0 0: Bob svoju polovicu nechá tak, ako je. Pri iných bitoch by ju upravil. Jeho polovica má teraz presne ten stav, aký mala mačka u Alice. Hmota neletela a kópia nevznikla.", "Bits 0 0: Bob leaves his half as it is. With other bits he would adjust it. His half now has exactly the state the cat had at Alice's. No matter travelled and no copy was made.", "Bits 0 0: Bob lässt seine Hälfte, wie sie ist. Bei anderen Bits würde er sie anpassen. Seine Hälfte hat jetzt genau den Zustand der Katze bei Alice. Keine Materie reiste, keine Kopie entstand."))
T4b = q(("Bob podľa bitov upraví svoju polovicu jedným z troch známych spôsobov. Pri bitoch 0 0 by ju nechal tak. Jeho polovica má teraz presne ten stav, aký mala mačka u Alice. Hmota neletela a kópia nevznikla.", "Following the bits, Bob adjusts his half in one of three known ways. With bits 0 0 he would leave it. His half now has exactly the state the cat had at Alice's. No matter travelled and no copy was made.", "Nach den Bits passt Bob seine Hälfte auf eine von drei bekannten Arten an. Bei 0 0 ließe er sie so. Seine Hälfte hat jetzt genau den Zustand der Katze bei Alice. Keine Materie reiste, keine Kopie entstand."))
rep("txt(160, 48, '0 1', 14, '#C8FF3E')", "txt(160, 48, ['0 0', '0 1', '1 0', '1 1'][s.b || 0], 14, '#C8FF3E')")
rep("tog('n', i < 4 ? 'Ďalší krok' : 'Odznova', null, 1) + say(TS[i]); },", "tog('n', i < 4 ? 'Ďalší krok' : 'Odznova', null, 1) + say(i === 3 ? " + T3a + " : i === 4 ? (s.b ? " + T4b + " : " + T4a + ") : TS[i]); },")
rep("act: function (a, v, s) { s.i = ((s.i || 0) + 1) % 5; } };\n", "act: function (a, v, s) { s.i = ((s.i || 0) + 1) % 5; if (s.i === 3) s.b = Math.floor(Math.random() * 4); } };\n")

# --- 22. deň: Groverova kresba
ART = r'''
ART3.d22g = function () { var g = '', rows = [[40, [32, 32, 32, 32, 32, 32, 32, 32], 8], [96, [32, 32, 32, 32, 32, -32, 32, 32], 72], [236, [16, 16, 16, 16, 16, 80, 16, 16], 206]];
  rows.forEach(function (r, k) { var y = r[0]; g += li('M40 ' + y + 'h256', S3, 3) + tx(18, y - 6, String(k + 1), 26, k === 2 ? G3 : W3);
    r[1].forEach(function (a, i) { var x = 44 + i * 31; g += re(x, a > 0 ? y - a : y, 24, Math.abs(a), i === 5 && k ? P3 : G3, 4); });
    g += li('M40 ' + r[2] + 'h256', Y3, 4, '8 8'); }); return g; };
DAYS[21].cards[4].art = function () { return svg(ART3.d22g(), '', 'flo'); };
W.box = SL(''' + q(('Čo posielaš na štrbiny', 'What you send at the slits', 'Was du auf die Spalte schickst')) + r''', 0, function (v, s) {
  var st = Math.min(4, Math.round(v / 25)); s.st = st; var V = [1, .9, 0, 0, 0][st];
  var nm = [''' + q(('elektrón', 'electron', 'Elektron')) + r''', ''' + q(('obria čiastočka, bez vzduchu', 'giant particle, no air', 'Riesenteilchen, ohne Luft')) + r''', ''' + q(('obria čiastočka vo vzduchu', 'giant particle in air', 'Riesenteilchen in Luft')) + r''', ''' + q(('zrnko prachu', 'speck of dust', 'Staubkorn')) + r''', ''' + q(('mačka', 'cat', 'Katze')) + r'''];
  var sy = [''' + q(('Elektrón cestou nikde nenechá stopu. Bodky sa hromadia do pásikov.', 'The electron leaves no trace anywhere on the way. The dots pile up into stripes.', 'Das Elektron hinterlässt unterwegs keine Spur. Die Punkte häufen sich zu Streifen.')) + r''',
    ''' + q(('Obria čiastočka. Vzduch je odčerpaný, nemá kde nechať stopu, a pásiky ostanú.', 'A giant particle. The air is pumped out, it has nowhere to leave a trace, and the stripes stay.', 'Ein Riesenteilchen. Die Luft ist abgepumpt, es kann nirgends eine Spur hinterlassen, und die Streifen bleiben.')) + r''',
    ''' + q(('Tá istá obria čiastočka vo vzduchu. Narazí do čiastočiek vzduchu, nechá v nich stopu a pásiky zmiznú.', 'The same giant particle in air. It bumps into bits of air, leaves a trace in them, and the stripes vanish.', 'Dasselbe Riesenteilchen in Luft. Es stößt an Luftteilchen, hinterlässt darin eine Spur, und die Streifen verschwinden.')) + r''',
    ''' + q(('Zrnko prachu neustále naráža do vzduchu aj do svetla okolo. Stopy nechá hneď a pásiky nevzniknú.', 'A speck of dust keeps bumping into the air and light around it. It leaves traces at once, and no stripes form.', 'Ein Staubkorn stößt ständig an Luft und Licht ringsum. Es hinterlässt sofort Spuren, und es entstehen keine Streifen.')) + r''',
    ''' + q(('Mačka dýcha, hreje a hýbe sa. Stopy v okolí zanecháva neustále, preto sa obe možnosti pri nej nikdy neprejavia.', 'A cat breathes, gives off warmth and moves. It leaves traces around it all the time, so both possibilities never show for it.', 'Eine Katze atmet, gibt Wärme ab und bewegt sich. Sie hinterlässt ständig Spuren, darum zeigen sich bei ihr nie beide Möglichkeiten.')) + r'''];
  var sd = 7 + st * 101, R = function () { sd = (sd * 16807) % 2147483647; return sd / 2147483647; };
  var g = '<rect x="16" y="32" width="288" height="128" rx="10" fill="#15151E"/>';
  for (var n = 0, k = 0; n < 260 && k < 20000; k++) { var x = R() * 2 - 1, I = Math.exp(-x * x / .35) * (1 + V * Math.cos(18 * x)) / 2; if (R() < I) { g += '<circle cx="' + (160 + x * 136).toFixed(1) + '" cy="' + (40 + R() * 112).toFixed(1) + '" r="2.4" fill="#FF5CA8"/>'; n++; } }
  g += txt(160, 20, nm[st], 15) + txt(160, 182, V > .5 ? ''' + q(('pásiky: áno', 'stripes: yes', 'Streifen: ja')) + r''' : ''' + q(('pásiky: nie', 'stripes: no', 'Streifen: nein')) + r''', 13, V > .5 ? '#C8FF3E' : '#B9B9C6');
  return { svg: g, say: sy[st], label: ''' + q(('Stena, na ktorú dopadajú bodky', 'Wall the dots land on', 'Wand, auf der die Punkte landen')) + r''' };
});
// 22. deň: 20 meraní jedno po druhom; magnet pri každom na okamih skočí na 0 alebo 1 a bodka pribudne na kôpku
W.qubit.act = (function (a0) { return function (a, v, s) { a0(a, v, s); var q = [], i; for (i = 0; i < s.c0; i++) q.push(0); for (i = 0; i < s.c1; i++) q.push(1); for (i = q.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = q[i]; q[i] = q[j]; q[j] = t; } s.seq = q; s.fresh = 1; }; })(W.qubit.act);
W.qubit.run = (function (r0) { return function (s) { r0(s); if (!s.fresh || !s.seq) return; s.fresh = 0; var seq = s.seq, t0 = 0, qs = document.getElementById('qs'), NS = 'http://www.w3.org/2000/svg', sv = document.querySelector('#wp svg'); if (!sv) return; var mg = sv.querySelector('g[transform^="rotate"]'), base = mg ? mg.getAttribute('transform') : '', done = -1, n0 = 0, n1 = 0;
  if (qs) qs.style.visibility = 'hidden';
  function f(t) { if (!t0) t0 = t; var k = Math.floor((t - t0) / 150), ph = (t - t0) % 150;
    if (k > done && k < seq.length) { done = k; var b = seq[k], c = document.createElementNS(NS, 'circle'), m = b ? n1++ : n0++; c.setAttribute('cx', 18 + m % 5 * 11); c.setAttribute('cy', (b ? 150 : 30) + Math.floor(m / 5) * 11 * (b ? 1 : 1)); c.setAttribute('r', 4.5); c.setAttribute('fill', b ? '#4DA3FF' : '#FF5A4D'); sv.appendChild(c); }
    if (mg) mg.setAttribute('transform', k < seq.length && ph < 90 ? 'rotate(' + (seq[k] ? 180 : 0) + ' 160 95)' : base);
    if (k < seq.length + 2) raf = requestAnimationFrame(f); else { if (mg) mg.setAttribute('transform', base); if (qs) qs.style.visibility = ''; } }
  stopAnim(); raf = requestAnimationFrame(f); }; })(W.qubit.run);
// 4. deň: bodky dopadajú jedna po druhej, pásiky (alebo dve kôpky) vznikajú pred očami
W.box.run = (function (r0) { return function (s) { r0(s); var first = null, t0 = 0;
  function f(t) { var wp = document.getElementById('wp'); if (!wp) return; var C = wp.querySelectorAll('circle[fill="#FF5CA8"]'), i;
    if (C[0] !== first) { first = C[0]; t0 = t; }
    var n = Math.floor((t - t0) / 3600 * C.length * 1.0);
    for (i = 0; i < C.length; i++) C[i].style.opacity = i < n ? 1 : 0;
    var lb = wp.querySelectorAll('text'); if (lb.length) lb[lb.length - 1].style.opacity = n >= C.length * .7 ? 1 : 0;
    raf = requestAnimationFrame(f); }
  stopAnim(); raf = requestAnimationFrame(f); }; })(W.box.run);
W.blur = SL(''' + q(('Ako presne chceš vedieť, kde je', 'How precisely you want to know where it is', 'Wie genau du wissen willst, wo es ist')) + r''', 50, function (v) {
  var L = Math.pow(10, 1 - 2 * v / 100), dv = 360 / L, w = 24 + (1 - v / 100) * 236, cx = 160, g = '', r = 11;
  function rnd() { r = (r * 9301 + 49297) % 233280; return r / 233280; }
  function gs() { return (rnd() + rnd() + rnd() + rnd() - 2) / .58; }
  g += '<rect x="' + (cx - w / 2 - 6).toFixed(1) + '" y="14" width="6" height="74" rx="2" fill="#fff"/><rect x="' + (cx + w / 2).toFixed(1) + '" y="14" width="6" height="74" rx="2" fill="#fff"/>';
  for (var k = 0; k < 60; k++) g += '<circle cx="' + (cx + (rnd() - .5) * w * .9).toFixed(1) + '" cy="' + (22 + rnd() * 58).toFixed(1) + '" r="2.4" fill="#C8FF3E" opacity=".8"/>';
  if (v > 90) g += txt(cx, 104, ''' + q(('veľká ako atóm', 'the size of an atom', 'so groß wie ein Atom')) + r''', 11, '#C8FF3E');
  g += txt(16, 128, ''' + q(('Zmeraná rýchlosť (km za sekundu):', 'Measured speed (km per second):', 'Gemessene Geschwindigkeit (km pro Sekunde):')) + r''', 12, '#B9B9C6', 'start');
  for (var i = 0; i < 6; i++) { var sp = Math.abs(gs()) * dv * .8, n = sp >= 100 ? Math.round(sp / 10) * 10 : Math.max(1, Math.round(sp)), t = String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' '), x0 = 16 + i % 3 * 98, y0 = 140 + Math.floor(i / 3) * 24;
    g += '<rect x="' + x0 + '" y="' + y0 + '" width="90" height="20" rx="10" fill="#FF5CA8" opacity=".25"/>' + txt(x0 + 45, y0 + 14, t, 13, '#FF5CA8'); }
  return { svg: g, label: ''' + q(('Elektrón v krabici', 'Electron in a box', 'Elektron in einer Kiste')) + r''',
    say: v > 75 ? ''' + q(('Krabica je malá ako atóm: miesto vieš presne. Rýchlosť však zakaždým vyjde iná, aj tisíce kilometrov za sekundu.', 'The box is as small as an atom: you know the place exactly. But the speed comes out different every time, even thousands of kilometres per second.', 'Die Kiste ist so klein wie ein Atom: Den Ort kennst du genau. Aber die Geschwindigkeit fällt jedes Mal anders aus, sogar Tausende Kilometer pro Sekunde.')) + r''' : v < 25 ? ''' + q(('Krabica je veľká: miesto vieš len nepresne. Zmerané rýchlosti sú malé a podobné.', 'The box is big: you know the place only roughly. The measured speeds are small and similar.', 'Die Kiste ist groß: Den Ort kennst du nur ungefähr. Die gemessenen Geschwindigkeiten sind klein und ähnlich.')) + r''' : ''' + q(('Zmenšuj krabicu a sleduj zmerané rýchlosti. Čím presnejšie miesto, tým viac sa rýchlosti líšia.', 'Shrink the box and watch the measured speeds. The more exact the place, the more the speeds differ.', 'Mach die Kiste kleiner und schau auf die gemessenen Geschwindigkeiten. Je genauer der Ort, desto mehr unterscheiden sie sich.')) + r''' };
});
// 8. deň: elektróny v krabici naozaj lietajú; čím menšia krabica, tým divokejšie, a zmerané rýchlosti sa stále menia
W.blur.run = (function (r0) { return function (s) { r0(s); var D = [], last = 0, tc = 0;
  function f(t) { var wp = document.getElementById('wp'); if (!wp) return; var v = s.v === undefined ? 50 : s.v, Lb = Math.pow(10, 1 - 2 * v / 100), dv = 360 / Lb, w = 24 + (1 - v / 100) * 236, x0 = 160 - w / 2 + 3, x1 = 160 + w / 2 - 3, m = Math.min(7, .35 * Math.sqrt(dv)), i;
    var C = wp.querySelectorAll('circle[r="2.4"]');
    for (i = 0; i < C.length; i++) { var d = D[i]; if (!d) { d = D[i] = { x: +C[i].getAttribute('cx'), y: +C[i].getAttribute('cy'), a: Math.random() * 6.283, g: .3 + Math.random() } }
      var sp = m * d.g, vx = Math.cos(d.a) * sp, vy = Math.sin(d.a) * sp; d.x += vx; d.y += vy;
      if (d.x < x0) { d.x = x0 + (x0 - d.x); d.a = Math.PI - d.a; } if (d.x > x1) { d.x = x1 - (d.x - x1); d.a = Math.PI - d.a; }
      if (d.x < x0 || d.x > x1) d.x = x0 + Math.random() * (x1 - x0);
      if (d.y < 22) { d.y = 44 - d.y; d.a = -d.a; } if (d.y > 80) { d.y = 160 - d.y; d.a = -d.a; }
      C[i].setAttribute('cx', d.x.toFixed(1)); C[i].setAttribute('cy', d.y.toFixed(1)); }
    if (t - tc > 1400) { tc = t; var T = wp.querySelectorAll('text[fill="#FF5CA8"]');
      for (i = 0; i < T.length; i++) { var gs = (Math.random() + Math.random() + Math.random() + Math.random() - 2) / .58, q = Math.abs(gs) * dv * .8, n = q >= 100 ? Math.round(q / 10) * 10 : Math.max(1, Math.round(q)); T[i].textContent = String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' '); } }
    raf = requestAnimationFrame(f); }
  stopAnim(); raf = requestAnimationFrame(f); }; })(W.blur.run);
W.pair = { html: function (s) {
  var up = s.up, n = s.n || 0;
  function mag(cx, dir, op) {
    var d = '<circle cx="' + cx + '" cy="88" r="58" fill="#16161F" stroke="#55556A" stroke-width="3" opacity="' + op + '"/>';
    if (!dir) return d + txt(cx, 99, '?', 32, '#fff');
    var a = dir > 0 ? '#FF5A4D' : '#4DA3FF', b = dir > 0 ? '#4DA3FF' : '#FF5A4D';
    return d + '<rect x="' + (cx - 14) + '" y="42" width="28" height="46" rx="5" fill="' + a + '" stroke="#0A0A0F" stroke-width="4"/><rect x="' + (cx - 14) + '" y="88" width="28" height="46" rx="5" fill="' + b + '" stroke="#0A0A0F" stroke-width="4"/>';
  }
  var H = ''' + q(('hore', 'up', 'oben')) + r''', Z = ''' + q(('dole', 'down', 'unten')) + r''';
  function spin(cx, inner, k) { return '<g>' + inner + '<animateTransform attributeName="transform" type="rotate" from="' + (k * 900) + ' ' + cx + ' 88" to="0 ' + cx + ' 88" dur="1s" calcMode="spline" keyTimes="0;1" keySplines=".2 .7 .3 1" fill="freeze"/></g>'; }
  var g = n ? spin(88, mag(88, up ? 1 : -1, 1), -1) + spin(248, mag(248, up ? -1 : 1, 1), 1) + '<g opacity="0">' + txt(88, 176, up ? H : Z, 16) + txt(248, 176, up ? Z : H, 16) + '<animate attributeName="opacity" from="0" to="1" begin=".95s" dur=".2s" fill="freeze"/></g>'
    : mag(88, 0, .5) + mag(248, 0, .5);
  return panel(g + wav(146, 20, 28, '#FF5CA8', 4), ''' + q(('Dve previazané častice', 'Two entangled particles', 'Zwei verschränkte Teilchen')) + r''') + bigrow(n, ''' + q(('meraní,', 'measurements,', 'Messungen,')) + r''' + '<br>' + ''' + q(('zakaždým opačne', 'always opposite', 'immer umgekehrt')) + r''') + tog('look', ''' + q(('Zmeraj svoju', 'Measure yours', 'Miss deins')) + r''', null, 1) +
    say(n < 3 ? ''' + q(('Dve previazané častice ako dva maličké magnety. Červený koniec je sever. Tvoja je vľavo, druhá na druhom konci sveta. Zmeraj svoju niekoľkokrát.', 'Two entangled particles, like two tiny magnets. The red end is north. Yours is on the left, the other on the other side of the world. Measure yours a few times.', 'Zwei verschränkte Teilchen wie zwei winzige Magnete. Das rote Ende ist Nord. Deins ist links, das andere am anderen Ende der Welt. Miss deins ein paar Mal.')) + r''' : ''' + q(('Kam ukáže tvoja, je čistá náhoda. Neovládaš to ty ani nikto iný. A predsa tá druhá ukáže vždy opačne, nech je akokoľvek ďaleko.', 'Where yours points is pure chance. Neither you nor anyone else controls it. And yet the other always points the opposite way, however far away it is.', 'Wohin deins zeigt, ist reiner Zufall. Weder du noch sonst wer steuert es. Und doch zeigt das andere immer umgekehrt, egal wie weit weg es ist.')) + r''');
}, act: function (a, v, s) { s.up = Math.random() < .5; s.n = (s.n || 0) + 1; } };
W.bell = { html: function (s) {
  var p = s.p || [0, 0, 1], same = 0; for (var i = 0; i < 3; i++) for (var j = 0; j < 3; j++) if (i !== j && p[i] === p[j]) same++;
  var pc = Math.round(same / 6 * 100), col = ['#FF5A4D', '#4DA3FF'], A = [''' + q(('hore', 'up', 'oben')) + r''', ''' + q(('dole', 'down', 'unten')) + r'''];
  var bars = '<div class="bar"><span class="sg">' + ''' + q(('Tvoj plán', 'Your plan', 'Dein Plan')) + r''' + '</span><div><i style="width:' + pc + '%;background:#fff"></i></div><b class="sg">' + pc + ' %</b></div><div class="bar"><span class="sg">' + ''' + q(('Príroda', 'Nature', 'Natur')) + r''' + '</span><div><i style="width:25%;background:#C8FF3E"></i></div><b class="sg">25 %</b></div>';
  return '<p style="font-size:15px;margin:0 0 10px">' + ''' + q(('Dve častice, každá dostane jedno z troch tlačidiel. Pri rovnakom tlačidle odpovedia vždy opačne. Daj prvej plán: čo odpovie na ktoré tlačidlo. Dvojča má plán opačný.', 'Two particles, each gets one of three buttons. With the same button they always answer opposite. Give the first a plan: what it answers for which button. Its twin has the opposite plan.', 'Zwei Teilchen, jedes bekommt einen von drei Knöpfen. Beim selben Knopf antworten sie immer umgekehrt. Gib dem ersten einen Plan: was es bei welchem Knopf antwortet. Sein Zwilling hat den umgekehrten Plan.')) + r''' + '</p>' +
    '<div class="ops" style="grid-template-columns:repeat(3,1fr)">' + p.map(function (c, i) { return '<button class="sg" data-a="w:flip" data-v="' + i + '" style="background:' + col[c] + ';color:#0A0A0F;border-color:#0A0A0F">' + (i + 1) + ': ' + A[c] + '</button>'; }).join('') + '</div>' +
    '<div class="sg" style="font-size:15px;margin:14px 0 6px">' + ''' + q(('Ako často odpovedia opačne pri rôznych tlačidlách', 'How often they answer opposite with different buttons', 'Wie oft sie bei verschiedenen Knöpfen umgekehrt antworten')) + r''' + '</div>' + bars +
    say(pc === 100 ? ''' + q(('Všetko rovnako: opačne vždy, 100 %. Skutočné častice dávajú 25 %. Skús odpovede zmiešať.', 'All the same: always opposite, 100 %. Real particles give 25 %. Try mixing the answers.', 'Alles gleich: immer umgekehrt, 100 %. Echte Teilchen liefern 25 %. Misch die Antworten.')) + r''' : ''' + q(('Pod 33 % sa žiadnym plánom nedostaneš. Skutočné častice dávajú 25 %. Hotový plán teda nemajú.', 'No plan gets you below 33 %. Real particles give 25 %. So they carry no ready plan.', 'Mit keinem Plan kommst du unter 33 %. Echte Teilchen liefern 25 %. Einen fertigen Plan haben sie also nicht.')) + r''');
}, act: function (a, v, s) { s.p = (s.p || [0, 0, 1]).slice(); s.p[+v] = 1 - s.p[+v]; } };
DAYS[3].cards.forEach(function (c) { if (c.w === 'box') c.h = ''' + q(('Pošli na štrbiny čoraz väčšie veci', 'Send bigger and bigger things at the slits', 'Schick immer größere Dinge auf die Spalte')) + r'''; });
DAYS[18].cards[DAYS[18].cards.length - 1].p = ''' + q(('Magnet visí vo vzduchu, hoci ho nič nedrží.', 'A magnet hangs in the air though nothing holds it.', 'Ein Magnet hängt in der Luft, obwohl ihn nichts hält.')) + r''';
'''
# --- kolo 3: qubit kreslený ako maličký magnet z 10. dňa (22. deň, ihrisko, 23. deň namiesto mačky)
import re as _re
ARW = r"""'<path d="M160 95L' + (160 + 76 * Math.sin(th)).toFixed(1) + ' ' + (95 - 76 * Math.cos(th)).toFixed(1) + '" stroke="#C8FF3E" stroke-width="6" stroke-linecap="round"/><circle cx="' + (160 + 76 * Math.sin(th)).toFixed(1) + '" cy="' + (95 - 76 * Math.cos(th)).toFixed(1) + '" r="10" fill="#C8FF3E"/>'"""
MAG = r"""'<g transform="rotate(' + (th * 57.2958).toFixed(1) + ' 160 95)"><rect x="147" y="33" width="26" height="62" rx="6" fill="#FF5A4D" stroke="#0A0A0F" stroke-width="4"/><rect x="147" y="95" width="26" height="62" rx="6" fill="#4DA3FF" stroke="#0A0A0F" stroke-width="4"/></g>'"""
assert s.count(ARW) >= 1, 'ARW'
s = s.replace(ARW, MAG)
QM = r"""function qmag(cx, cy, k) { var a = '<g transform="rotate(35 ' + cx + ' ' + cy + ')">'; if (k) return a + '<rect x="' + (cx - 13) + '" y="' + (cy - 36) + '" width="26" height="72" rx="6" fill="none" stroke="#77778C" stroke-width="4" stroke-dasharray="6 8"/></g>'; return a + '<rect x="' + (cx - 13) + '" y="' + (cy - 36) + '" width="26" height="36" rx="6" fill="#FF5A4D" stroke="#0A0A0F" stroke-width="4"/><rect x="' + (cx - 13) + '" y="' + cy + '" width="26" height="36" rx="6" fill="#4DA3FF" stroke="#0A0A0F" stroke-width="4"/></g>'; }
"""
rep("W.tele = { html:", QM + "W.tele = { html:")
s, _n = _re.subn(r"g \+= i < 2 \? cat\(me\(\{ x: 26, y: 26, s: \.4, bow: '#FF5CA8' \}\)\) : '<g transform=\"translate\(26 26\) scale\(\.4\)\"[^;]*;", "g += qmag(70, 74, i >= 2);", s)
assert _n == 1, 'tele cat'
rep("cat(me({ x: 206, y: 26, s: .4, bow: '#FF5CA8' }))", "qmag(250, 74, 0)")
# --- kolo 3: nové kresby úvodných kariet (15. banán namiesto mačiek, 23. magnet namiesto mačky, 28. vzďaľujúce sa galaxie)
ART += r'''
DAYS[14].cards[2].art = function () { return svg('<path d="M40 128Q112 236 252 96Q240 88 228 98Q128 166 58 116Z" fill="#FFD23E" stroke="#0A0A0F" stroke-width="5" stroke-linejoin="round"/><path d="M250 98l14 -18M40 128l-9 6" stroke="#6B5A2A" stroke-width="9" stroke-linecap="round"/>' + li('M140 146L192 80', Y3, 5, '2 11') + sp(138, 150, 14, W3) + ci(206, 60, 26, R3) + tx(206, 72, '+', 36, N3), ''' + q(('Banán vystrelí pozitrón', 'A banana fires a positron', 'Eine Banane schießt ein Positron ab')) + r'''); };
DAYS[22].cards[2].art = function () { function m(x, y, k) { var g = '<g transform="rotate(35 ' + x + ' ' + y + ')">'; return k ? g + '<rect x="' + (x - 17) + '" y="' + (y - 48) + '" width="34" height="96" rx="8" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="6 12"/></g>' : g + re(x - 17, y - 48, 34, 48, R3, 8) + re(x - 17, y, 34, 48, B3, 8) + '</g>'; } return svg(m(76, 146, 1) + m(224, 146, 0) + li('M76 74q74 -66 148 0', G3, 6, '3 12'), ''' + q(('Nastavenie zmizlo tu a objavilo sa tam', 'The setting vanished here and appeared there', 'Die Einstellung verschwand hier und erschien dort')) + r'''); };
DAYS[27].cards[2].art = function () { var g = ci(24, 92, 14, B3), cs = ['#8C7CFF', '#4DA3FF', '#C8FF3E', '#FFD23E', '#FF9A3E', '#FF5A4D'];
  [[88, 1.15, 18], [172, .85, 34], [244, .6, 50]].forEach(function (p) { g += gx(p[0], 80, p[1], W3) + ar(p[0] - 14, 128, p[0] - 14 + p[2], 128, G3, 6); });
  for (var i = 0; i < 6; i++) g += '<rect x="' + (30 + i * 40) + '" y="160" width="40" height="36" fill="' + cs[i] + '"/>';
  return svg(g + '<rect x="30" y="160" width="240" height="36" rx="4" fill="none" stroke="#0A0A0F" stroke-width="5"/>' + li('M128 160v36M184 160v36M224 160v36', N3, 6) + ar(80, 220, 170, 220, W3, 5), ''' + q(('Čím ďalej galaxia, tým rýchlejšie sa vzďaľuje', 'The farther a galaxy, the faster it moves away', 'Je ferner eine Galaxie, desto schneller entfernt sie sich')) + r'''); };
'''
rep("function ihToy(d) {", ART + "\nfunction ihToy(d) {")
open('index.html', 'w').write(s)
json.dump({'include': sorted(inc), 'en': tr['en'], 'de': tr['de']}, open('tr/v8.json', 'w'), ensure_ascii=False, indent=0)
print('v8 ok', len(inc))
