// ---------- pomôcky pre hračky ----------
var TX = 'font-family="Space Grotesk, sans-serif" font-weight="700"';
function panel(inner, label, vb) { return '<div class="pn"><svg role="img" aria-label="' + label + '" viewBox="' + (vb || '0 0 320 190') + '" fill="none">' + inner + '</svg></div>'; }
function bigrow(n, l) { return '<div class="row" style="margin-top:8px"><div class="sg big2">' + n + '</div><div class="sg" style="font-size:15px;line-height:1.15;text-align:right">' + l + '</div></div>'; }
function tog(a, label, pressed, primary, v) { return '<button class="tog sg" data-a="w:' + a + '"' + (v !== undefined ? ' data-v="' + v + '"' : '') + (pressed === null ? '' : ' aria-pressed="' + !!pressed + '"') + (primary ? ' style="background:#C8FF3E;border-color:#C8FF3E;color:#0A0A0F"' : '') + '>' + label + '</button>'; }
function opts(a, labels, cur) { return '<div class="ops" style="grid-template-columns:repeat(' + Math.min(labels.length, labels.length === 4 ? 2 : 3) + ',1fr)">' + labels.map(function (l, i) { return '<button class="sg" data-a="w:' + a + '" data-v="' + i + '" aria-pressed="' + (i === cur) + '">' + l + '</button>'; }).join('') + '</div>'; }
function say(t) { return '<p class="say">' + t + '</p>'; }
function txt(x, y, t, size, fill, anchor) { return '<text x="' + x + '" y="' + y + '" ' + TX + ' font-size="' + (size || 12) + '" fill="' + (fill || '#fff') + '" text-anchor="' + (anchor || 'middle') + '">' + t + '</text>'; }
function wav(x, y, len, col, w) { var d = 'M' + x + ' ' + y; for (var i = 0; i < Math.round(len / 14); i++) d += 'q3.500-9 7 0t7 0'; return '<path d="' + d + '" stroke="' + col + '" stroke-width="' + (w || 4) + '" stroke-linecap="round"/>'; }
// posuvníková hračka: fn(v) -> {svg, say, big:[n,l]}
function SL(label, init, fn, vb) {
  return { html: function (s) { return '<div id="wp"></div><label for="rg" class="sg" style="display:block;margin-top:8px;font-size:15px">' + label + '</label><input id="rg" type="range" min="0" max="100" value="' + (s.v === undefined ? init : s.v) + '"><div id="wx"></div>'; },
    run: function (s) { var rg = document.getElementById('rg'); function u() { var v = +rg.value; s.v = v; var r = fn(v, s); document.getElementById('wp').innerHTML = panel(r.svg, r.label || label, vb); document.getElementById('wx').innerHTML = (r.big ? bigrow(r.big[0], r.big[1]) : '') + say(r.say); } rg.oninput = u; u(); } };
}
var W = {};
// 4 mačka v krabici
W.box = { html: function (s) {
  var n = s.n || 0, a = s.a || 0, art = !s.last ? '<g stroke="#fff" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"><path d="M92 84h136v84a10 10 0 0 1-10 10H102a10 10 0 0 1-10-10z" fill="#C8FF3E" stroke="#0A0A0F"/><path d="M82 62h156v26H82z" fill="#C8FF3E" stroke="#0A0A0F"/></g>' + txt(160, 152, '?', 56, '#0A0A0F')
    : '<g class="pop" style="transform-origin:160px 95px">' + (s.last === 'a' ? cat(me({ x: 72, y: 6, s: .8 })) : cat(me({ x: 72, y: 6, s: .8, eyes: 'c', op: .3, st: '#fff', fur: '#0A0A0F' }))) + '</g>';
  return panel(art, 'Krabica s mačkou') + bigrow(n, 'otvorení<br>živá ' + a + ' · mŕtva ' + (n - a)) + tog('open', n ? 'Zavri a otvor znova' : 'Otvor krabicu', null, 1) +
    say(n < 1 ? 'Ťukni. Výsledok jedného otvorenia sa vopred nedá zistiť.' : n < 10 ? (s.last === 'a' ? 'Živá.' : 'Mŕtva.') + ' Otváraj ďalej, aspoň desaťkrát.' : 'Jednotlivo čistá náhoda. Spolu sa to blíži k pol na pol. Kvantovka nepovie, čo vyjde. Povie presne, ako často.');
}, act: function (a, v, s) { s.n = (s.n || 0) + 1; var al = Math.random() < .5; if (al) s.a = (s.a || 0) + 1; s.last = al ? 'a' : 'd'; } };
// 5 poschodia
var JMP = [['3 → 2', '#FF5A4D', 'červená', 250, 110], ['4 → 2', '#3EE0D0', 'tyrkysová', 120, 76], ['5 → 2', '#8C7CFF', 'modrofialová', 70, 54]];
W.levels = { html: function (s) {
  var seen = s.seen || [], cur = s.cur, g = '';
  [[2, 150], [3, 110], [4, 76], [5, 54]].forEach(function (l) { g += '<path d="M40 ' + l[1] + 'h150" stroke="#fff" stroke-width="3" stroke-linecap="round"/>' + txt(26, l[1] + 4, l[0], 12, '#B9B9C6'); });
  if (cur !== undefined) { var j = JMP[cur]; g += '<path d="M115 ' + j[4] + 'V144" stroke="' + j[1] + '" stroke-width="4" stroke-dasharray="2 8" stroke-linecap="round"/><circle cx="115" cy="' + j[4] + '" r="8" fill="#fff"><animate attributeName="cy" values="' + j[4] + ';' + j[4] + ';150" keyTimes="0;.4;1" dur=".9s" fill="freeze"/></circle>' + '<g opacity="0">' + wav(120, 140, 84, j[1], 5) + '<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.8;1" begin=".9s" dur="1.1s" fill="freeze"/><animateTransform attributeName="transform" type="translate" from="0 0" to="90 22" begin=".9s" dur="1.1s" fill="freeze"/></g>'; } else g += '<circle cx="115" cy="54" r="8" fill="#fff"/>';
  g += '<rect x="20" y="166" width="280" height="18" rx="5" fill="#16161F"/>'; seen.forEach(function (i) { g += '<rect x="' + (20 + JMP[i][3]) + '" y="166" width="5" height="18" fill="' + JMP[i][1] + '"' + (i === cur ? ' opacity="0"><animate attributeName="opacity" from="0" to="1" begin="1.8s" dur=".3s" fill="freeze"/></rect>' : '/>'); });
  return panel(g, 'Poschodia elektrónu vo vodíku a jeho čiary') + '<div class="sg" style="font-size:15px;margin-top:10px">Nechaj elektrón spadnúť</div>' + opts('j', JMP.map(function (j) { return j[0]; }), cur) +
    say(seen.length === 0 ? 'Vyber, z ktorého poschodia spadne na druhé. Sleduj farbu fotónu.' : seen.length < 3 ? 'Skok ' + JMP[cur][0] + ' dá vždy presne ' + JMP[cur][2] + ' svetlo. Nikdy inú farbu. Skús ostatné.' : 'Tri čiary dole sú čiarový kód vodíka. Podľa takýchto kódov vieme, z čoho sú hviezdy, hoci sme pri nich nikdy neboli.');
}, act: function (a, v, s) { s.cur = +v; s.seen = s.seen || []; if (s.seen.indexOf(+v) < 0) s.seen.push(+v); } };
// 6 oblak
W.cloud = { html: function (s) { var n = (s.d || []).length; return '<canvas id="cv" width="700" height="400" aria-label="Miesta, kde sa elektrón našiel"></canvas>' + bigrow(n, 'pozretí') + '<div class="two">' + tog('one', 'Pozri sa raz', null) + tog('many', 'Pozri sa 200×', null, 1) + '</div>' +
    say(n === 0 ? 'Zakaždým, keď sa pozrieš, nájdeš elektrón na jednom mieste. Kde, sa vopred nedá vedieť.' : n < 150 ? 'Zatiaľ to vyzerá náhodne. Pozri sa veľakrát.' : 'Toto je atóm: nie dráha, ale oblak šancí. Kde je hustý, tam elektrón nájdeš často. Ďaleko od jadra skoro nikdy.'); },
  run: function (s) { var cv = document.getElementById('cv'); if (!cv) return; var x = cv.getContext('2d'), D = s.d || [], from = Math.min(s.sh || 0, D.length), t0 = 0;
    // nové pozretia sa objavujú postupne, každé najprv zablikne
    function f(t) { if (!t0) t0 = t; var a = (t - t0) / 1000, n = Math.min(D.length, from + Math.floor(a / 1.6 * Math.max(1, D.length - from)));
      x.fillStyle = '#0A0A0F'; x.fillRect(0, 0, 700, 400); x.fillStyle = '#C8FF3E'; x.globalAlpha = .75;
      for (var i = 0; i < n; i++) { x.beginPath(); x.arc(350 + D[i][0], 200 + D[i][1], 4, 0, 7); x.fill(); }
      x.globalAlpha = 1; if (a < 1.9) for (i = Math.max(from, n - 6); i < n; i++) { x.strokeStyle = '#fff'; x.lineWidth = 2; x.beginPath(); x.arc(350 + D[i][0], 200 + D[i][1], 10, 0, 7); x.stroke(); }
      x.fillStyle = '#FF5CA8'; x.beginPath(); x.arc(350, 200, 9, 0, 7); x.fill();
      if (n < D.length || a < 2.2) raf = requestAnimationFrame(f); else s.sh = D.length; }
    stopAnim(); raf = requestAnimationFrame(f); },
  act: function (a, v, s) { s.d = s.d || []; for (var i = 0; i < (a === 'one' ? 1 : 200); i++) { var r = -(Math.log(Math.random()) + Math.log(Math.random()) + Math.log(Math.random())) * 26, t = Math.random() * 6.283; if (r < 195) s.d.push([r * Math.cos(t) * 1.6, r * Math.sin(t)]); } } };
// 7 poschodia sa plnia
var EL = ['vodík', 'hélium', 'lítium', 'berýlium', 'bór', 'uhlík', 'dusík', 'kyslík', 'fluór', 'neón', 'sodík', 'horčík', 'hliník', 'kremík', 'fosfor', 'síra', 'chlór', 'argón'];
W.shells = { html: function (s) {
  var n = s.n || 1, g = '<circle cx="24" cy="134" r="17" fill="#FF5CA8"/>' + txt(24, 139, '+' + n, 13, '#0A0A0F'), caps = [2, 8, 8, 10], ys = [182, 134, 86, 38], left = n;
  caps.forEach(function (c, k) { var m = Math.min(c, left), y = ys[k], x0 = 186 - (c * 25 - 3) / 2, up = k === 3; left -= m; g += '<path d="M' + (up ? 60 : 64) + ' ' + (y + 2) + 'H' + (up ? 312 : 308) + '" stroke="' + (up ? '#8A8AA0' : '#fff') + '" stroke-width="3" stroke-linecap="round"' + (up ? ' stroke-dasharray="1 7"' : '') + '/>'; if (k < 2) g += txt(56, y + 6, k + 1, 12, '#B9B9C6', 'end'); for (var i = 0; i < c; i++) { var x = x0 + i * 25; g += '<rect x="' + x.toFixed(1) + '" y="' + (y - 22) + '" width="22" height="22" rx="5" fill="#16161F" stroke="#55556A" stroke-width="1.5"' + (up ? ' opacity=".6"' : '') + '/>'; if (i < m) g += '<circle cx="' + (x + 11).toFixed(1) + '" cy="' + (y - 11) + '" r="6" fill="' + (m === c ? '#C8FF3E' : '#fff') + '"/>'; } });
  g += '<path d="M54 40V88" stroke="#B9B9C6" stroke-width="1.5"/><path d="M54 40h4M54 88h4" stroke="#B9B9C6" stroke-width="1.5"/>' + txt(46, 68, 3, 12, '#B9B9C6', 'end');
  var full = n === 2 || n === 10 || n === 18, lone = n === 3 || n === 11;
  return panel(g, 'Atóm s ' + n + ' elektrónmi') + bigrow(n, EL[n - 1]) + '<div class="two">' + tog('reset', 'Od začiatku', null) + tog('add', n < 18 ? 'Pridaj elektrón' : 'Plno', null, 1) + '</div>' +
    say(full ? 'Poschodie je plné. Taký atóm nič nepotrebuje a s nikým sa nespája. Je to vzácny plyn.' : lone ? 'Ďalší sa dnu nezmestil, musel o poschodie vyššie. Je tam sám a ľahko sa odtrhne. Preto tento kov prudko reaguje.' : 'Na každom poschodí je miesto len pre určitý počet. Dva rovnaké elektróny na tom istom mieste byť nemôžu. S každým elektrónom pribudne aj protón v jadre.');
}, act: function (a, v, s) { s.n = a === 'reset' ? 1 : Math.min(18, (s.n || 1) + 1); } };
// 8 neurčitosť
function bell(cx, base, w, h, col) { var d = 'M' + (cx - 3 * w) + ' ' + base; for (var i = -30; i <= 30; i++) { var x = cx + i / 10 * w; d += 'L' + x.toFixed(1) + ' ' + (base - h * Math.exp(-i * i / 100 * 2)).toFixed(1); } return '<path d="' + d + 'Z" fill="' + col + '"/>'; }
W.blur = SL('Ako presne chceš vedieť, kde je', 50, function (v) {
  var a = 70 - v * .62, cy = 95, xs = 150, xw = 300, S = Math.min(83, a / 2 + 150 * 4.3 / a), g = '', r = 7;
  function rnd() { r = (r * 9301 + 49297) % 233280; return r / 233280; }
  for (var i = 0; i < 7; i++) g += '<path d="M14 ' + (cy - 33 + i * 11) + 'H' + (xs - 8) + '" stroke="#77778C" stroke-width="2" stroke-dasharray="6 6"/>';
  g += '<path d="M' + (xs + 4) + ' ' + (cy - a / 2).toFixed(1) + 'L' + xw + ' ' + (cy - S).toFixed(1) + 'V' + (cy + S).toFixed(1) + 'L' + (xs + 4) + ' ' + (cy + a / 2).toFixed(1) + 'z" fill="#FF5CA8" opacity=".35"/>';
  for (var k = 0; k < 46; k++) { var u = (rnd() + rnd() + rnd() - 1.5) / 1.5; g += '<circle cx="' + (xw - 4 - rnd() * 6).toFixed(1) + '" cy="' + (cy + u * S).toFixed(1) + '" r="3" fill="#FF5CA8"/>'; }
  var h = (86 - a / 2).toFixed(1);
  g += '<rect x="' + (xs - 4) + '" y="9" width="8" height="' + h + '" rx="2" fill="#fff"/><rect x="' + (xs - 4) + '" y="' + (cy + a / 2).toFixed(1) + '" width="8" height="' + h + '" rx="2" fill="#fff"/>';
  g += '<path d="M' + (xw + 4) + ' 9V181" stroke="#fff" stroke-width="3"/><path d="M' + (xs + 12) + ' ' + (cy - a / 2).toFixed(1) + 'v' + a.toFixed(1) + '" stroke="#C8FF3E" stroke-width="3"/>';
  g += txt(xs + 18, 186, 'KDE JE', 11, '#C8FF3E', 'start') + txt(xw - 4, 14, 'AKO RÝCHLO LETÍ', 11, '#FF5CA8', 'end');
  return { svg: g,
    say: v > 75 ? 'Miesto poznáš skoro presne. Rýchlosť sa rozliala, môže byť takmer hocijaká.' : v < 25 ? 'Rýchlosť poznáš skoro presne. Zato elektrón môže byť skoro kdekoľvek.' : 'Obe naraz ostré nikdy nebudú. Nie je to slabým prístrojom. Elektrón obe vlastnosti naraz presne nemá.' };
});
// 9 tunel: častice naozaj letia na stenu, väčšina sa odrazí, pár sa objaví za ňou; v pozadí vlna, ktorá v stene slabne
W.throw = { html: function (s) {
  var t = s.t === undefined ? 1 : s.t, h = s.h || [], n = h.filter(Boolean).length;
  return '<canvas id="cv" width="700" height="420" aria-label="Sto častíc pred stenou"></canvas>' + '<div class="sg" style="font-size:15px;margin-top:10px">Hrúbka steny · šance sú ilustračné</div>' + opts('t', ['tenká', 'stredná', 'hrubá'], t) + tog('go', 'Hoď 100 častíc', null, 1) +
    say(!h.length ? 'Žiadna z nich nemá dosť energie, aby stenu preletela. Hoď ich aj tak.' : n === 0 ? 'Tentoraz žiadna. Šanca je malá, ale nikdy nulová. Hoď znova.' : 'Zelené sa ocitli za stenou, hoci na ňu nemali. Čím hrubšia stena, tým prudšie šanca padá. V Slnku takto prejde jedno jadro z obrovského množstva, a stačí to.');
}, run: function (s) { var cv = document.getElementById('cv'); if (!cv) return; var x = cv.getContext('2d'), t = s.t === undefined ? 1 : s.t, h = s.h || [], WW = [18, 40, 72][t], X0 = 372 - WW / 2, X1 = X0 + WW, t0 = 0, P = [], i, sy = cv.parentNode.querySelector('.say'), shown = !h.length, cnt = 0;
    var sd = 11; function rn() { sd = (sd * 9301 + 49297) % 233280; return sd / 233280; } for (i = 0; i < 100; i++) P.push({ y: 50 + rn() * 300, d: rn() * 2.6, h: h[i], gx: 24 + i % 10 * 30, gy: 72 + Math.floor(i / 10) * 30, e: 460 + rn() * 120 });
    if (h.length && sy) sy.style.visibility = 'hidden';
    function f(tm) { if (!t0) t0 = tm; var a = (tm - t0) / 1000, k, ph = a * 5; x.fillStyle = '#0A0A0F'; x.fillRect(0, 0, 700, 420);
      // vlna: pred stenou plná, v stene slabne, za stenou malá
      var A = 22, Af = A * Math.exp(-WW / [12, 16, 19][t] * 1.2); x.strokeStyle = 'rgba(140,124,255,.55)'; x.lineWidth = 3; x.beginPath();
      for (k = 0; k <= 700; k += 4) { var amp = k < X0 ? A : k > X1 ? Af : A * Math.exp(-(k - X0) / WW * Math.log(A / Af)); var yy = 390 + amp * Math.sin(k / 22 - ph); k ? x.lineTo(k, yy) : x.moveTo(k, yy); } x.stroke();
      x.fillStyle = '#fff'; x.fillRect(X0, 24, WW, 340);
      cnt = 0;
      P.forEach(function (p) { var px, py = p.y, col = '#55556A', r = 7, al = 1;
        if (!h.length) { px = p.gx; py = p.gy; col = '#33333F'; }
        else { var u = a - p.d; if (u < 0) { px = p.gx * .4 - 10; py = p.gy; col = '#33333F'; al = 0; }
          else { px = u * 520; if (px < X0 - r) { col = '#B9B9C6'; } else if (p.h) { px = X1 + r + (u - (X0 - r) / 520) * 260; col = '#C8FF3E'; if (px > p.e) px = p.e; cnt++; } else { px = (X0 - r) - (u * 520 - (X0 - r)) * .8; col = '#77778C'; al = Math.max(0, px / X0); } } }
        if (al <= 0) return; x.globalAlpha = al; x.fillStyle = col; x.beginPath(); x.arc(px, py, r, 0, 7); x.fill(); x.globalAlpha = 1; });
      x.font = '700 76px Space Grotesk, sans-serif'; x.textAlign = 'right'; x.fillStyle = '#C8FF3E'; x.fillText(cnt, 680, 92); x.font = '700 22px Space Grotesk, sans-serif'; x.fillStyle = '#B9B9C6'; x.fillText('za stenou', 680, 122);
      if (!shown && a > 3.6) { shown = true; if (sy) sy.style.visibility = ''; }
      raf = requestAnimationFrame(f); }
    stopAnim(); raf = requestAnimationFrame(f); },
  act: function (a, v, s) { if (a === 't') s.t = +v; var p = [.22, .07, .01][s.t === undefined ? 1 : s.t]; s.h = []; for (var i = 0; i < 100; i++) s.h.push(Math.random() < p); } };
// 10 previazané
W.pair = { html: function (s) {
  var up = s.up, n = s.n || 0;
  function dial(cx, dir, op) {
    var d = '<circle cx="' + cx + '" cy="88" r="58" fill="#16161F" stroke="#55556A" stroke-width="3" opacity="' + op + '"/><path d="M' + (cx - 74) + ' 120V54" stroke="#77778C" stroke-width="3"/><path d="M' + (cx - 80) + ' 62l6 -10 6 10z" fill="#77778C"/>';
    if (!dir) return d + txt(cx, 98, '?', 30, '#fff');
    var y1 = dir > 0 ? 130 : 46, y2 = dir > 0 ? 46 : 130, t = dir > 0 ? -1 : 1;
    return d + '<path d="M' + cx + ' ' + y1 + 'V' + (y2 - t * 14) + '" stroke="#C8FF3E" stroke-width="7" stroke-linecap="round"/><path d="M' + (cx - 14) + ' ' + (y2 - t * 14) + 'L' + cx + ' ' + y2 + 'L' + (cx + 14) + ' ' + (y2 - t * 14) + 'z" fill="#C8FF3E"/><circle cx="' + cx + '" cy="88" r="6" fill="#fff"/>';
  }
  var g = n ? '<g class="pop" style="transform-origin:168px 88px">' + dial(88, up ? 1 : -1, 1) + dial(248, up ? -1 : 1, 1) + '</g>' + txt(88, 176, up ? 'bdie' : 'spí', 16) + txt(248, 176, up ? 'spí' : 'bdie', 16)
    : dial(88, 0, .5) + dial(248, 0, .5);
  return panel(g + wav(146, 20, 28, '#FF5CA8', 4), 'Dve previazané mačky') + bigrow(n, 'pozretí,<br>zakaždým naopak') + tog('look', 'Pozri sa na svoju', null, 1) +
    say(n < 3 ? 'Tvoja je vľavo, druhá je na opačnom konci sveta. Pozri sa niekoľkokrát.' : 'Či tvoja spí, je čistá náhoda. Neovládaš to ty ani nikto iný. A predsa je druhá vždy naopak, nech je akokoľvek ďaleko.');
}, act: function (a, v, s) { s.up = Math.random() < .5; s.n = (s.n || 0) + 1; } };
// 11 Bellov test (Merminova verzia)
W.bell = { html: function (s) {
  var p = s.p || [0, 0, 1], same = 0; for (var i = 0; i < 3; i++) for (var j = 0; j < 3; j++) if (i !== j && p[i] === p[j]) same++;
  var pc = Math.round(same / 6 * 100), col = ['#FF5A4D', '#3EE08A'];
  var bars = '<div class="bar"><span class="sg">Tvoj plán</span><div><i style="width:' + pc + '%;background:#fff"></i></div><b class="sg">' + pc + ' %</b></div><div class="bar"><span class="sg">Príroda</span><div><i style="width:25%;background:#C8FF3E"></i></div><b class="sg">25 %</b></div>';
  return '<p style="font-size:15px;margin:0 0 10px">Dve častice, každá má tri prepínače. Pri rovnakom prepínači bliknú vždy rovnako. Daj im vopred plán: akou farbou bliknú pri ktorom prepínači.</p>' +
    '<div class="ops" style="grid-template-columns:repeat(3,1fr)">' + p.map(function (c, i) { return '<button class="sg" data-a="w:flip" data-v="' + i + '" style="background:' + col[c] + ';color:#0A0A0F;border-color:#0A0A0F">' + (i + 1) + ': ' + ['červená', 'zelená'][c] + '</button>'; }).join('') + '</div>' +
    '<div class="sg" style="font-size:15px;margin:14px 0 6px">Ako často bliknú rovnako pri rôznych prepínačoch</div>' + bars +
    say(pc === 100 ? 'Všetko jednou farbou: zhoda 100 %. Skutočné častice dávajú 25 %. Skús farby zmiešať.' : 'Nižšie než 33 % sa žiadnym plánom nedostaneš. Skutočné častice dávajú 25 %. Vopred dohodnutý plán teda nemajú.');
}, act: function (a, v, s) { s.p = (s.p || [0, 0, 1]).slice(); s.p[+v] = 1 - s.p[+v]; } };
// 12 priblíženie
var ZM = [['Ty', '1,7 metra', function () { return cat(me({ x: 72, y: 6, s: .8 })); }],
  ['Bunka', 'stotina milimetra', function () { return '<path d="M70 95q0-70 90-66 96 4 90 70-6 62-96 60-84-2-84-64z" fill="#6B4BFF" stroke="#fff" stroke-width="4"/><circle cx="170" cy="92" r="26" fill="#FF5CA8"/><circle cx="118" cy="70" r="7" fill="#C8FF3E"/><circle cx="212" cy="120" r="7" fill="#C8FF3E"/><circle cx="126" cy="126" r="5" fill="#C8FF3E"/>'; }],
  ['Molekula vody', 'tri desaťmilióntiny milimetra', function () { return '<circle cx="160" cy="84" r="46" fill="#FF5A4D"/><circle cx="104" cy="132" r="28" fill="#fff"/><circle cx="216" cy="132" r="28" fill="#fff"/>' + txt(160, 92, 'O', 26, '#0A0A0F') + txt(104, 140, 'H', 20, '#0A0A0F') + txt(216, 140, 'H', 20, '#0A0A0F'); }],
  ['Atóm', 'desaťmilióntina milimetra', function () { return '<circle cx="160" cy="95" r="80" fill="#C8FF3E" opacity=".12"/><circle cx="160" cy="95" r="52" fill="#C8FF3E" opacity=".2"/><circle cx="160" cy="95" r="26" fill="#C8FF3E" opacity=".35"/><circle cx="160" cy="95" r="4" fill="#FF5CA8"/>'; }],
  ['Jadro', 'stotisíckrát menšie než atóm', function () { var g = ''; [[146, 82, 1], [172, 80, 0], [160, 104, 1], [136, 104, 0], [184, 104, 0], [158, 62, 0], [148, 124, 1], [176, 124, 1]].forEach(function (b) { g += '<circle cx="' + b[0] + '" cy="' + b[1] + '" r="15" fill="' + (b[2] ? '#FF5CA8' : '#fff') + '" stroke="#0A0A0F" stroke-width="3"/>'; }); return g + txt(60, 100, 'protóny', 12, '#FF8FC3') + txt(262, 100, 'neutróny', 12); }],
  ['Protón', 'tri kvarky', function () { return '<circle cx="160" cy="95" r="82" stroke="#FF5CA8" stroke-width="3" stroke-dasharray="3 9"/>' + wav(128, 70, 62, '#B9B9C6', 3) + '<path d="M124 76l30 54M196 76l-30 54" stroke="#B9B9C6" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/><circle cx="120" cy="66" r="22" fill="#C8FF3E"/><circle cx="200" cy="66" r="22" fill="#C8FF3E"/><circle cx="160" cy="138" r="22" fill="#fff"/>' + txt(120, 73, 'u', 22, '#0A0A0F') + txt(200, 73, 'u', 22, '#0A0A0F') + txt(160, 145, 'd', 22, '#0A0A0F'); }]];
W.zoom = { html: function (s) { var i = s.i || 0, z = ZM[i], pv = s.pv;
  // plynulé priblíženie: predošlý obrázok sa zväčší a zmizne, nový vyrastie zo stredu
  function zg(inner, f, t, b, op) { return '<g transform="translate(160 95)"' + (op ? ' opacity="0"' : '') + '><g><animateTransform attributeName="transform" type="scale" from="' + f + '" to="' + t + '" begin="' + b + 's" dur=".8s" calcMode="spline" keyTimes="0;1" keySplines=".5 0 .5 1" fill="freeze"/><g transform="translate(-160 -95)">' + inner + '</g></g>' + (op ? '<animate attributeName="opacity" from="0" to="1" begin="' + b + 's" dur=".3s" fill="freeze"/>' : '<animate attributeName="opacity" from="1" to="0" begin=".4s" dur=".4s" fill="freeze"/>') + '</g>'; }
  var pic = pv !== undefined && pv === (i + 5) % 6 && i > 0 ? zg(ZM[pv][2](), 1, 9, 0, 0) + zg(z[2](), .04, 1, .45, 1) : '<g class="pop" style="transform-origin:160px 95px">' + z[2]() + '</g>';
  return panel(pic, z[0]) + bigrow('<span style="font-size:40px">' + z[0] + '</span>', z[1]) + tog('in', i < 5 ? 'Priblíž' : 'Od začiatku', null, 1) +
    say(i < 5 ? 'Krok ' + (i + 1) + ' zo 6. Každé priblíženie je skok o niekoľko núl.' : 'Hlbšie sa zatiaľ nikto nedostal. Kvarky u a d a elektrón: z týchto troch je všetko, čoho sa kedy kto dotkol.'); },
  act: function (a, v, s) { s.pv = s.i || 0; s.i = ((s.i || 0) + 1) % 6; } };
// 13 sily
var FQ = [['Jablko padá zo stromu', 0, 'Gravitácia. Ťahá všetko so všetkým.'], ['Magnetka drží na chladničke', 1, 'Elektromagnetická sila. Malá magnetka ňou pretlačí celú Zem.'], ['Ruka ti neprejde cez stôl', 1, 'Elektromagnetická. Elektróny ruky a stola sa odpudzujú.'], ['Jadro atómu drží pokope', 2, 'Silná sila. Lepí protóny, ktoré by sa inak rozleteli.'], ['V Slnku sa protón mení na neutrón', 3, 'Slabá sila. Jediná, čo mení jeden druh častice na iný.']];
var FN = ['gravitácia', 'elektromagnetická', 'silná', 'slabá'];
W.forces = { html: function (s) { var i = s.i || 0, ok = s.ok || 0, done = i >= FQ.length;
  return '<div class="pn" style="padding:22px 16px;text-align:center"><div class="sg" style="font-size:13px;color:#B9B9C6;letter-spacing:.1em">' + (done ? 'HOTOVO' : (i + 1) + ' / ' + FQ.length) + '</div><div class="sg" style="font-size:26px;line-height:1.1;margin-top:8px;color:#fff">' + (done ? ok + ' z ' + FQ.length + ' správne' : FQ[i][0]) + '</div></div>' +
    '<div class="sg" style="font-size:15px;margin-top:12px">Ktorá sila to robí?</div>' + (done ? tog('again', 'Ešte raz', null, 1) : opts('f', FN, -1)) + say(s.fb || 'Štyri sily, viac ich nepoznáme. Všetko, čo sa kedy stalo, zariadila jedna z nich.'); },
  act: function (a, v, s) { if (a === 'again') { s.i = 0; s.ok = 0; s.fb = ''; return; } var q = FQ[s.i || 0], r = +v === q[1]; if (r) s.ok = (s.ok || 0) + 1; s.fb = (r ? 'Áno. ' : 'Nie. ') + q[2]; s.i = (s.i || 0) + 1; } };
// 14 pole
W.field = { html: function (s) { return '<canvas id="cv" width="700" height="420" aria-label="Pole, ktoré sa vlní po ťuknutí" style="touch-action:manipulation"></canvas>' + '<div id="wx">' + bigrow(0, 'častíc') + '</div>' + say('Ťukaj do tmavého poľa. Každé zachvenie je jedna častica. Všetky sú rovnaké, lebo pole je len jedno.'); },
  run: function (s) { var cv = document.getElementById('cv'); if (!cv) return; var x = cv.getContext('2d'); s.r = s.r || [];
    cv.onpointerdown = function (e) { var b = cv.getBoundingClientRect(); s.r.push([(e.clientX - b.left) / b.width * 700, (e.clientY - b.top) / b.height * 420, performance.now()]); document.getElementById('wx').innerHTML = bigrow(s.r.length, 'častíc'); };
    function f(t) { x.fillStyle = '#0A0A0F'; x.fillRect(0, 0, 700, 420); x.fillStyle = '#26263A'; for (var i = 0; i < 14; i++) for (var j = 0; j < 9; j++) { var px = 25 + i * 50, py = 20 + j * 48, dy = 0; s.r.forEach(function (r) { var d = Math.hypot(px - r[0], py - r[1]), a = (t - r[2]) / 1000; dy += Math.sin(d / 18 - a * 6) * 14 * Math.exp(-d / 110) * Math.max(.25, Math.exp(-a / 3)); }); x.fillStyle = Math.abs(dy) > 2 ? '#C8FF3E' : '#33334A'; x.beginPath(); x.arc(px, py + dy, 4 + Math.min(4, Math.abs(dy) / 3), 0, 7); x.fill(); } raf = requestAnimationFrame(f); }
    stopAnim(); raf = requestAnimationFrame(f); } };
// 15 anihilácia
W.anni = { html: function (s) { var n = s.n || 0, go = s.go;
  var g = go ? '<circle cx="60" cy="95" r="20" fill="#4DA3FF" style="--tx:86px;animation:toX .5s ease-in forwards,gone .1s .5s forwards"/><circle cx="260" cy="95" r="20" fill="#FF5CA8" style="--tx:-86px;animation:toX .5s ease-in forwards,gone .1s .5s forwards"/><g style="opacity:0;animation:show .1s .5s forwards"><path d="M160 55v80M120 95h80M132 67l56 56M188 67l-56 56" stroke="#FFD23E" stroke-width="7" stroke-linecap="round" class="pop" style="animation-delay:.5s;transform-origin:160px 95px"/></g><g style="opacity:0;animation:show .1s .7s forwards"><g style="--tx:-90px;animation:toX .8s .7s ease-out forwards">' + wav(96, 95, 56, '#fff', 5) + '</g><g style="--tx:90px;animation:toX .8s .7s ease-out forwards">' + wav(168, 95, 56, '#fff', 5) + '</g></g>'
    : '<circle cx="60" cy="95" r="20" fill="#4DA3FF"/><circle cx="260" cy="95" r="20" fill="#FF5CA8"/>' + txt(60, 140, 'elektrón', 13) + txt(260, 140, 'pozitrón', 13);
  return panel(g, 'Elektrón a pozitrón') + bigrow(n, 'zábleskov') + tog('go', go ? 'Ešte raz' : 'Pusti ich k sebe', null, 1) +
    say(n === 0 ? 'Rovnako ťažké, s opačným nábojom. Čo sa stane, keď sa stretnú?' : 'Obe zmizli. Ostali dva fotóny, ktoré odleteli opačnými smermi. Presne tieto dvojice zachytáva prístroj PET v nemocnici a skladá z nich obraz tela.'); },
  act: function (a, v, s) { s.go = true; s.n = (s.n || 0) + 1; } };
// 16 prázdno medzi platňami
W.plates = SL('Vzdialenosť platní', 100, function (v) {
  var d = 24 + v * 1.5, x1 = 160 - d / 2, x2 = 160 + d / 2, g = '', k = Math.max(0, Math.floor(d / 28)), F = Math.round(Math.pow(174 / d, 4));
  function vb(inner, y, k2) { var du = (.5 + (k2 * 37 % 10) / 20).toFixed(2); return '<g>' + inner + '<animateTransform attributeName="transform" type="matrix" values="1 0 0 1 0 0;1 0 0 -1 0 ' + (2 * y) + ';1 0 0 1 0 0" dur="' + du + 's" repeatCount="indefinite"/></g>'; }
  for (var i = 0; i < 6; i++) { g += vb(wav(8, 28 + i * 27, Math.max(14, x1 - 22), '#8C7CFF', 3), 28 + i * 27, i) + vb(wav(x2 + 12, 28 + i * 27, Math.max(14, 300 - x2), '#8C7CFF', 3), 28 + i * 27, i + 3); }
  for (var j = 0; j < Math.min(k, 6); j++) g += vb(wav(x1 + 8, 40 + j * 22, d - 18, '#C8FF3E', 3), 40 + j * 22, j + 7);
  g += '<rect x="' + (x1 - 5) + '" y="10" width="8" height="170" rx="3" fill="#fff"/><rect x="' + (x2 - 3) + '" y="10" width="8" height="170" rx="3" fill="#fff"/>';
  return { svg: g, big: ['×' + F, 'sila, ktorá ich<br>tlačí k sebe'], say: v > 70 ? 'Aj úplné prázdno je plné chvenia polí. Medzi platne sa zmestia skoro všetky vlny, zvonku aj zvnútra je to vyrovnané.' : v > 25 ? 'Medzi platne sa už dlhé vlny nezmestia. Zvonku ich je viac než zvnútra a platne to tlačí k sebe.' : 'Zvnútra skoro nič, zvonku všetko. Prázdno tlačí platne k sebe. V laboratóriu to naozaj zmerali.' };
});
// 17 vypínač
W.gate = { html: function (s) { var on = s.on, n = s.n || 0, g = '<rect x="20" y="96" width="90" height="46" rx="8" fill="#fff"/><rect x="210" y="96" width="90" height="46" rx="8" fill="#fff"/><rect x="110" y="104" width="100" height="30" fill="' + (on ? '#C8FF3E' : '#33333F') + '"/><rect x="118" y="56" width="84" height="26" rx="6" fill="' + (on ? '#FF5CA8' : '#77778C') + '"/><path d="M160 20v36" stroke="' + (on ? '#FF5CA8' : '#77778C') + '" stroke-width="5" stroke-linecap="round"/>' + txt(65, 124, 'vstup', 13, '#0A0A0F') + txt(255, 124, 'výstup', 13, '#0A0A0F') + txt(160, 74, 'brána', 12, '#0A0A0F') + txt(160, 172, on ? 'prúd tečie = 1' : 'prúd netečie = 0', 15, on ? '#C8FF3E' : '#B9B9C6');
  if (on) for (var i = 0; i < 4; i++) g += '<circle cx="116" cy="119" r="5" fill="#0A0A0F" style="--tx:88px;animation:toX .7s linear infinite;animation-delay:' + (i * .17) + 's"/>';
  return panel(g, 'Tranzistor') + bigrow(n, 'prepnutí') + tog('sw', on ? 'Vypni bránu' : 'Zapni bránu', on, 1) +
    say(n < 4 ? 'Kremík medzi vstupom a výstupom prúd nevedie. Napätie na bráne v ňom otvorí cestu.' : 'Počet tvojich prepnutí: ' + n + '. ' + 'Čip v tvojom mobile má takýchto vypínačov miliardy a každý sa vie prepnúť až miliardykrát za sekundu. Z núl a jednotiek je táto appka.'); },
  act: function (a, v, s) { s.on = !s.on; s.n = (s.n || 0) + 1; } };
// 18 laser: fotón naozaj lieta medzi zrkadlami; pri nabitom atóme z neho vyletí presná kópia, lavína rastie pred očami
W.laser = { html: function (s) { var p = s.p || 0, pump = s.pump;
  return '<canvas id="cv" width="700" height="420" aria-label="Laser: atómy medzi dvoma zrkadlami"></canvas>' + bigrow(p, 'rovnakých<br>fotónov') + tog('step', !pump ? 'Nabi atómy energiou' : p === 0 ? 'Pusti jeden fotón' : p < 64 ? 'Ďalší prelet medzi zrkadlami' : 'Odznova', null, 1) +
    say(!pump ? 'Atómy sú na spodnom poschodí. Najprv im treba dodať energiu.' : p === 0 ? 'Nabité. Každý atóm je pripravený vypustiť fotón, stačí ho postrčiť.' : p === 1 ? 'Prvý fotón letí medzi zrkadlami. Keď preletí okolo atómu, ktorého elektrón je na vyššom poschodí, vyláka z neho svoju kópiu.' : p < 64 ? 'Fotón, čo letí okolo nabitého atómu, z neho vytiahne svoju presnú kópiu. Z ' + p / 2 + ' je ' + p + '.' : 'Lavína rovnakých fotónov, všetky rovnakým smerom a v rovnakom rytme. Preto lúč lasera dosvieti až na Mesiac.'); },
  run: function (s) { var cv = document.getElementById('cv'); if (!cv) return; var x = cv.getContext('2d'), p = s.p || 0, pump = s.pump, p0 = p > 1 ? p / 2 : 0, t0 = 0, L = 74, R = 626, AX = [], k;
    for (k = 0; k < 8; k++) AX.push([150 + k % 4 * 133, 150 + Math.floor(k / 4) * 120]);
    var used = p > 1 ? Math.log2(p) : 0, used0 = p0 > 1 ? Math.log2(p0) : 0;
    function lane(j, n) { return n <= 1 ? 210 : 70 + (j + .5) / n * 280; }
    function f(tm) { if (!t0) t0 = tm; var a = (tm - t0) / 1000, j;
      x.fillStyle = '#0A0A0F'; x.fillRect(0, 0, 700, 420);
      // zrkadlá: vľavo plné, vpravo priepustné
      x.fillStyle = '#fff'; x.fillRect(L - 22, 50, 14, 320); x.globalAlpha = .5; x.fillRect(R + 8, 50, 14, 320); x.globalAlpha = 1;
      // prvý prelet: zľava doprava za 1,3 s, potom fotóny ďalej kmitajú medzi zrkadlami spolu
      var pass = Math.min(1, a / 1.3), bx = p ? L + pass * (R - L) : -99, n = p;
      if (p > 1 && pass < 1) n = Math.round(p0 + p0 * Math.min(1, (bx - 150) / 400 + .001));
      if (p && pass >= 1) { var q = ((a - 1.3) / 1.3) % 2; bx = q < 1 ? R - q * (R - L) : L + (q - 1) * (R - L); }
      n = Math.max(p ? 1 : 0, Math.min(p, n));
      AX.forEach(function (c, i) { var lit = pump && !(p > 1 && i < (pass < 1 ? used0 + (used - used0) * Math.min(1, Math.max(0, (bx - c[0]) / 40 + 1)) : used));
        if (lit) { var gr = x.createRadialGradient(c[0], c[1], 0, c[0], c[1], 38); gr.addColorStop(0, 'rgba(200,255,62,.45)'); gr.addColorStop(1, 'rgba(200,255,62,0)'); x.fillStyle = gr; x.beginPath(); x.arc(c[0], c[1], 38, 0, 7); x.fill(); }
        x.fillStyle = lit ? '#C8FF3E' : '#33333F'; x.beginPath(); x.arc(c[0], c[1], 22, 0, 7); x.fill(); });
      // fotóny: krátke červené vlnky, všetky v rovnakom rytme
      var vis = Math.min(n, 32); x.strokeStyle = '#FF5A4D'; x.lineWidth = vis > 16 ? 3 : 5; x.lineCap = 'round';
      for (j = 0; j < vis; j++) { var y = lane(j, vis); x.beginPath(); for (var u = -60; u <= 0; u += 2) { var xx = bx + u, yy = y + 10 * Math.sin(u / 6 - a * 20); u === -60 ? x.moveTo(xx, yy) : x.lineTo(xx, yy); } x.stroke(); }
      if (p >= 64) { x.globalAlpha = .6 + .4 * Math.sin(a * 8); x.fillStyle = '#FF5A4D'; x.fillRect(R + 22, 180, 78, 60); x.globalAlpha = 1; }
      raf = requestAnimationFrame(f); }
    stopAnim(); raf = requestAnimationFrame(f); },
  act: function (a, v, s) { if (!s.pump) s.pump = true; else if (!s.p) s.p = 1; else if (s.p < 64) s.p *= 2; else { s.p = 0; s.pump = false; } } };
// 19 magnetická rezonancia: maličké magnety (ako na kartách) najprv mieria hocikam, magnet prístroja ich natočí, rádiové vlny ich naklonia, krúžia a signál doznieva
W.mri = { html: function (s) { var st = s.st || 0;
  return '<canvas id="cv" width="700" height="420" aria-label="Jadrá vodíka ako malé magnetky"></canvas>' + tog('st', ['Zapni veľký magnet', 'Pošli rádiový impulz', 'Odznova'][st], null, 1) +
    say(['Jadrá vodíka vo vode tvojho tela sú malé magnetky. Bežne mieria hocikam.', 'V silnom magnete sa ich o trošku viac otočí po smere poľa. Teraz ich treba rozkrútiť.', 'Impulz ich sklopil a teraz krúžia. Pritom vysielajú slabý signál, ružová vlna dole. Z toho, ako rýchlo doznieva, prístroj spozná druh tkaniva.'][st]); },
  run: function (s) { var cv = document.getElementById('cv'); if (!cv) return; var x = cv.getContext('2d'), st = s.st || 0, t0 = 0, M = [], i, sd = 5, TR = [];
    function rn() { sd = (sd * 9301 + 49297) % 233280; return sd / 233280; }
    for (i = 0; i < 15; i++) M.push({ x: 110 + i % 5 * 120, y: 70 + Math.floor(i / 5) * 100, a0: rn() * 6.283, al: i % 3 !== 1, w: rn() * 6.283 });
    function bar(cx, cy, dx, dy) { var L = 32, nx = -dy, ny = dx, k, hw = 15; for (k = 0; k < 2; k++) { var sx = k ? -1 : 1; x.fillStyle = k ? '#4DA3FF' : '#FF5A4D'; x.beginPath(); x.moveTo(cx + nx * hw, cy + ny * hw); x.lineTo(cx + sx * dx * L + nx * hw, cy + sx * dy * L + ny * hw); x.lineTo(cx + sx * dx * L - nx * hw, cy + sx * dy * L - ny * hw); x.lineTo(cx - nx * hw, cy - ny * hw); x.closePath(); x.fill(); } }
    function f(tm) { if (!t0) t0 = tm; var a = (tm - t0) / 1000, P = 6, c = st === 2 ? a % P : 0, tilt = st === 2 ? 1.45 * Math.exp(-Math.max(0, c - .4) / 1.3) * Math.min(1, c / .4) : 0, sig = 0;
      x.fillStyle = '#0A0A0F'; x.fillRect(0, 0, 700, 420);
      if (st) { x.strokeStyle = '#26263A'; x.lineWidth = 3; for (i = 0; i < 8; i++) { x.beginPath(); x.moveTo(50 + i * 86, 20); x.lineTo(50 + i * 86, 320); x.stroke(); } }
      if (st === 2 && c < .9) { x.strokeStyle = '#FFD23E'; x.lineWidth = 5; x.beginPath(); for (var u = 0; u <= 120; u += 3) { var xx = -120 + c * 1000 + u, yy = 170 + 16 * Math.sin(u / 8); u ? x.lineTo(xx, yy) : x.moveTo(xx, yy); } x.stroke(); }
      M.forEach(function (m) { var dx, dy;
        if (!st) { var q = m.a0 + .15 * Math.sin(a * 1.3 + m.w); dx = Math.sin(q); dy = -Math.cos(q); }
        else { var e = Math.min(1, a / .8), up = m.al ? 0 : m.a0, th = st === 1 ? m.a0 + (up - m.a0) * (1 - Math.pow(1 - e, 3)) : up;
          if (st === 2 && m.al) { var ph = a * 9 + m.w * .2; dx = Math.sin(tilt) * Math.cos(ph); dy = -Math.cos(tilt); sig += Math.sin(tilt) * Math.cos(ph); }
          else { dx = Math.sin(th); dy = -Math.cos(th); } }
        bar(m.x, m.y, dx, dy); });
      // signál dole: ružová čiara, ktorá doznieva
      if (st === 2) { TR.push(sig / 10); if (TR.length > 160) TR.shift(); } else TR = [];
      x.strokeStyle = st === 2 ? '#FF5CA8' : '#33333F'; x.lineWidth = 4; x.beginPath(); if (!TR.length) { x.moveTo(30, 370); x.lineTo(670, 370); } else TR.forEach(function (v, k) { var xx = 30 + k * 4, yy = 370 - v * 40; k ? x.lineTo(xx, yy) : x.moveTo(xx, yy); }); x.stroke();
      raf = requestAnimationFrame(f); }
    stopAnim(); raf = requestAnimationFrame(f); },
  act: function (a, v, s) { s.st = ((s.st || 0) + 1) % 3; } };
// 20 supravodič
W.cold = SL('Teplota', 0, function (v, s) {
  var T = Math.round(20 - v * 2.16), sc = T <= -181, up = sc && !s.sc; s.sc = sc;
  var g = '<rect x="70" y="128" width="180" height="26" rx="6" fill="' + (sc ? '#8CD3FF' : '#77778C') + '"/><g' + (sc ? ' class="flo"' : '') + '><g><rect x="120" y="' + (sc ? 70 : 102) + '" width="80" height="26" rx="6" fill="#FF5CA8"/>' + txt(160, sc ? 88 : 120, 'magnet', 12, '#0A0A0F') + (up ? '<animateTransform attributeName="transform" type="translate" from="0 32" to="0 0" dur="1.2s" calcMode="spline" keyTimes="0;1" keySplines=".3 0 .2 1" fill="freeze"/>' : '') + '</g></g>' + txt(160, 146, 'keramika', 12, '#0A0A0F');
  if (sc) g += '<path d="M110 120q50-30 100 0M96 124q64-48 128 0" stroke="#C8FF3E" stroke-width="3" stroke-dasharray="3 8" stroke-linecap="round"' + (up ? ' opacity="0"><animate attributeName="opacity" from="0" to="1" begin=".6s" dur=".6s" fill="freeze"/></path>' : '/>');
  return { svg: g, big: [T + ' °C', sc ? 'odpor: nula' : 'odpor: bežný'], say: sc ? 'Pod −181 °C sa elektróny spoja do dvojíc a tečú bez odporu. Pole magnetu do keramiky nevnikne a magnet sa vznáša. Žiadny trik.' : T > -100 ? 'Keramika zatiaľ vedie prúd zle a magnet na nej leží. Chlaď ďalej.' : 'Stále nič. Zmena nepríde postupne, príde naraz.' };
});
// 21 podpis molekuly
var RS = [['voda', [[60, 20], [250, 70]]], ['alkohol', [[70, 62], [120, 30], [180, 44], [240, 70]]], ['odlakovač', [[50, 70], [110, 24], [150, 50], [215, 36]]]], RU = [1, 2, 0];
W.raman = { html: function (s) { var b = s.b, g = '', ok = s.ok || {}, n = Object.keys(ok).length;
  RS.forEach(function (r, i) { g += txt(8, 22 + i * 30, r[0], 11, '#B9B9C6', 'start'); r[1].forEach(function (p) { g += '<rect x="' + (70 + p[0] * .9) + '" y="' + (26 + i * 30 - p[1] * .3) + '" width="6" height="' + p[1] * .3 + '" rx="2" fill="#77778C"/>'; }); g += '<path d="M70 ' + (26 + i * 30) + 'h240" stroke="#33333F" stroke-width="2"/>'; });
  g += '<path d="M8 104h304" stroke="#55556A" stroke-width="2" stroke-dasharray="2 6"/>' + txt(8, 126, b === undefined ? 'vyber fľašu' : 'fľaša ' + 'ABC'[b], 12, '#C8FF3E', 'start');
  if (b !== undefined) { RS[RU[b]][1].forEach(function (p) { g += '<rect class="pop" x="' + (70 + p[0] * .9) + '" y="' + (180 - p[1]) + '" width="8" height="' + p[1] + '" rx="3" fill="#C8FF3E"/>'; }); } g += '<path d="M70 180h240" stroke="#fff" stroke-width="2"/>';
  return panel(g, 'Svetelné podpisy troch látok') + '<div class="sg" style="font-size:15px;margin-top:10px">Posvieť na fľašu</div>' + opts('b', ['A' + (ok[0] ? ' ✓' : ''), 'B' + (ok[1] ? ' ✓' : ''), 'C' + (ok[2] ? ' ✓' : '')], b) + (b === undefined ? '' : '<div class="sg" style="font-size:15px;margin-top:10px">Čo v nej je?</div>' + opts('g', RS.map(function (r) { return r[0]; }), -1)) +
    say(s.fb || (n === 3 ? '' : 'Hore sú známe podpisy. Dole uvidíš podpis neznámej fľaše. Vzory sú ilustračné, princíp je skutočný.')); },
  act: function (a, v, s) { if (a === 'b') { s.b = +v; s.fb = ''; return; } s.ok = s.ok || {}; if (+v === RU[s.b]) { s.ok[s.b] = 1; s.fb = Object.keys(s.ok).length === 3 ? 'Všetky tri. Ani jednu nebolo treba otvoriť. Takto sa kontrolujú tekutiny na letisku aj lieky pri výrobe.' : 'Sedí. Každá molekula kmitá vlastným rytmom a svetlo ho prezradí.'; } else s.fb = 'Nesedí. Porovnaj polohu čiar s podpismi hore.'; } };
// 22 qubit
W.qubit = { html: function (s) { return '<div id="wp"></div><label for="rg" class="sg" style="display:block;margin-top:8px;font-size:15px">Natoč qubit</label><input id="rg" type="range" min="0" max="100" value="' + (s.v === undefined ? 50 : s.v) + '"><div id="wx"></div>' + tog('m', 'Zmeraj 20×', null, 1) + '<div id="qs">' + say(!(s.c0 + s.c1) ? 'Bit je buď 0, alebo 1. Qubit môže mieriť kamkoľvek medzi. Pri meraní z neho aj tak vypadne len 0 alebo 1.' : 'Nula vyšla ' + s.c0 + '-krát, jednotka ' + s.c1 + (s.c0 >= 18 ? '-krát. Podarilo sa. Jedno meranie neovplyvníš, šancu áno. To isté robí kvantový počítač: pred meraním nastaví qubity tak, aby správna odpoveď vyšla takmer isto.' : '×. Smer šípky určuje šance, nie výsledok. Kvantový počítač šípky otáča tak, aby zlé odpovede vypadli zriedka.')) + '</div>'; },
  run: function (s) { var rg = document.getElementById('rg'); function u(ev) { var v = +rg.value; s.v = v; if (ev && (s.c0 || s.c1)) { s.c0 = 0; s.c1 = 0; document.getElementById('qs').innerHTML = say('Šípka je inde, šance sa zmenili. Zmeraj znova.'); } var th = v / 100 * Math.PI, p0 = Math.round(Math.pow(Math.cos(th / 2), 2) * 100);
    document.getElementById('wp').innerHTML = panel('<circle cx="160" cy="95" r="76" stroke="#55556A" stroke-width="3"/><ellipse cx="160" cy="95" rx="76" ry="20" stroke="#55556A" stroke-width="2" stroke-dasharray="3 7"/>' + txt(160, 14, '0', 16) + txt(160, 188, '1', 16) + '<path d="M160 95L' + (160 + 76 * Math.sin(th)).toFixed(1) + ' ' + (95 - 76 * Math.cos(th)).toFixed(1) + '" stroke="#C8FF3E" stroke-width="6" stroke-linecap="round"/><circle cx="' + (160 + 76 * Math.sin(th)).toFixed(1) + '" cy="' + (95 - 76 * Math.cos(th)).toFixed(1) + '" r="10" fill="#C8FF3E"/>', 'Qubit ako šípka v guli');
    document.getElementById('wx').innerHTML = bigrow(p0 + ' %', 'šanca, že<br>vyjde 0'); } rg.oninput = u; u(); },
  act: function (a, v, s) { var p = Math.pow(Math.cos((s.v === undefined ? 50 : s.v) / 100 * Math.PI / 2), 2); s.c0 = 0; s.c1 = 0; for (var i = 0; i < 20; i++) Math.random() < p ? s.c0++ : s.c1++; } };
// 23 teleportácia
var TS = ['Alica má mačku v presnom kvantovom stave. Chce ho dostať k Bobovi.', 'Najprv si rozdelia previazaný pár. Jedna polovica ostane Alici, druhá Bobovi.', 'Alica zmeria mačku spolu so svojou polovicou páru. Pôvodný stav tým zanikne.', 'Výsledok merania sú dva obyčajné bity. Pošle ich Bobovi správou. Tá letí najviac rýchlosťou svetla.', 'Bob podľa nich upraví svoju polovicu. Má presne ten stav, aký mala Alica. Hmota neletela a kópia nevznikla.'];
W.tele = { html: function (s) { var i = s.i || 0, g = '<rect x="10" y="20" width="120" height="150" rx="14" stroke="#55556A" stroke-width="3"/><rect x="190" y="20" width="120" height="150" rx="14" stroke="#55556A" stroke-width="3"/>' + txt(70, 14, 'ALICA', 12, '#B9B9C6') + txt(250, 14, 'BOB', 12, '#B9B9C6');
  g += i < 2 ? cat(me({ x: 26, y: 26, s: .4, bow: '#FF5CA8' })) : '<g transform="translate(26 26) scale(.4)" stroke="#77778C" stroke-width="6" stroke-dasharray="6 14" stroke-linecap="round"><path d="M50 72 56 24l34 28q20-6 40 0l34-28 6 48q16 26 8 54-12 36-68 36t-68-36q-8-28 8-54z"/></g>';
  if (i >= 1 && i < 4) g += '<circle cx="70" cy="136" r="12" fill="' + (i >= 2 ? '#77778C' : '#8C7CFF') + '"/><circle cx="250" cy="136" r="12" fill="#8C7CFF"/>' + (i < 2 ? wav(86, 136, 148, '#8C7CFF', 3) : '');
  if (i === 3) g += '<g><animateTransform attributeName="transform" type="translate" values="-66 0;-66 0;66 0" keyTimes="0;.25;1" dur="1.6s" calcMode="spline" keySplines="0 0 1 1;.4 0 .3 1" fill="freeze"/><path d="M136 60h44m-10-8 10 8-10 8" stroke="#C8FF3E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' + txt(160, 48, '0 1', 14, '#C8FF3E') + '</g>';
  if (i === 4) g += '<g class="pop" style="transform-origin:250px 80px">' + cat(me({ x: 206, y: 26, s: .4, bow: '#FF5CA8' })) + '</g>';
  return panel(g, 'Teleportácia stavu od Alice k Bobovi') + bigrow((i + 1) + ' / 5', 'krok') + tog('n', i < 4 ? 'Ďalší krok' : 'Odznova', null, 1) + say(TS[i]); },
  act: function (a, v, s) { s.i = ((s.i || 0) + 1) % 5; } };
// 24 čas
var CK = [['Na stole', '0', 'Toto sú tvoje základné hodiny. Všetko ostatné porovnáš s nimi.'], ['Tvoja hlava', '+16', 'bilióntin sekundy za deň. Hlava je ďalej od Zeme než nohy, čas jej plynie o chlp rýchlejšie. Zmerateľné to je už pri rozdiele pár centimetrov.'], ['Mount Everest', '+83', 'miliardtín sekundy za deň. Čím vyššie, tým slabšia gravitácia a rýchlejší čas.'], ['Družica GPS', '+38', 'milióntin sekundy za deň. Výška ju zrýchli o 45, rýchlosť letu spomalí o 7. Bez tejto opravy by ti navigácia ušla o kilometre denne.']];
W.clocks = { html: function (s) { var i = s.i || 0, c = CK[i];
  return '<canvas id="cv" width="700" height="420" aria-label="Dvoje hodín"></canvas>' + bigrow(c[1], i ? c[2].split('.')[0] : 'rozdiel') + opts('c', CK.map(function (k) { return k[0]; }), i) + say(i ? c[2].substring(c[2].indexOf('.') + 2) : c[2]); },
  run: function (s) { var cv = document.getElementById('cv'); if (!cv) return; var x = cv.getContext('2d'), i = s.i || 0, c = CK[i], G = [0, .004, .012, .03][i], t0 = 0, DAY = 1.2, LOOP = 12;
    function face(cx, a, col, ghost) { var cy = 190, r = 120, k; x.lineWidth = 8; x.strokeStyle = col; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.stroke();
      for (k = 0; k < 12; k++) { var q = k / 12 * 6.283; x.lineWidth = 4; x.strokeStyle = '#55556A'; x.beginPath(); x.moveTo(cx + Math.sin(q) * (r - 18), cy - Math.cos(q) * (r - 18)); x.lineTo(cx + Math.sin(q) * (r - 8), cy - Math.cos(q) * (r - 8)); x.stroke(); }
      if (ghost !== undefined && a - ghost > .002) { x.fillStyle = 'rgba(200,255,62,.35)'; x.beginPath(); x.moveTo(cx, cy); x.arc(cx, cy, r - 24, ghost * 6.283 - 1.5708, a * 6.283 - 1.5708); x.closePath(); x.fill();
        x.lineWidth = 6; x.strokeStyle = 'rgba(255,255,255,.45)'; x.beginPath(); x.moveTo(cx, cy); x.lineTo(cx + Math.sin(ghost * 6.283) * (r - 26), cy - Math.cos(ghost * 6.283) * (r - 26)); x.stroke(); }
      x.lineWidth = 9; x.lineCap = 'round'; x.strokeStyle = col; x.beginPath(); x.moveTo(cx, cy); x.lineTo(cx + Math.sin(a * 6.283) * (r - 26), cy - Math.cos(a * 6.283) * (r - 26)); x.stroke();
      x.fillStyle = '#fff'; x.beginPath(); x.arc(cx, cy, 9, 0, 7); x.fill(); }
    function f(tm) { if (!t0) t0 = tm; var d = ((tm - t0) / 1000 / DAY) % LOOP, base = d, ah = d + G * d;
      x.fillStyle = '#0A0A0F'; x.fillRect(0, 0, 700, 420);
      face(180, base, '#fff'); face(520, ah, '#C8FF3E', i ? base : undefined);
      x.textAlign = 'center'; x.font = '700 26px Space Grotesk, sans-serif'; x.fillStyle = '#fff'; x.fillText('stôl', 180, 350); x.fillStyle = '#C8FF3E'; x.fillText(c[0].toLowerCase(), 520, 350);
      x.font = '700 22px Space Grotesk, sans-serif'; x.fillStyle = '#B9B9C6'; x.fillText('deň' + ' ' + (Math.floor(d) + 1), 350, 40);
      if (i) x.fillText('rozdiel je zväčšený', 520, 392);
      raf = requestAnimationFrame(f); }
    stopAnim(); raf = requestAnimationFrame(f); },
  act: function (a, v, s) { s.i = +v; } };
// 25 čierna diera: skutočná dráha svetla
function ray(b) { var u = 1 / 30, du = Math.sqrt(Math.max(0, 1 / (b * b) - u * u * (1 - u))), ph = Math.asin(b / 30), pts = [], h = .01, cap = false;
  for (var k = 0; k < 4000; k++) { var r = 1 / u; pts.push([-r * Math.cos(ph), -r * Math.sin(ph)]); du += (-u + 1.5 * u * u) * h; u += du * h; ph += h; if (u > 1) { cap = true; break; } if (u < 1 / 30) break; } return { pts: pts, cap: cap, turns: ph }; }
W.bh = SL('Ako blízko mieriš', 100, function (v) {
  var b = 1.6 + v * .064, r = ray(b), d = '', S = 10.5;
  r.pts.forEach(function (p, i) { if (i % 6 === 0) { var X = 200 + p[0] * S, Y = 95 + p[1] * S; if (X > -40 && X < 360 && Y > -40 && Y < 230) d += (d ? 'L' : 'M') + X.toFixed(1) + ' ' + Y.toFixed(1); } });
  var nseg = d.split('L').length, dur = Math.max(1.2, nseg / 45).toFixed(2);
  return { svg: '<circle cx="200" cy="95" r="' + 1.5 * S + '" stroke="#55556A" stroke-width="2" stroke-dasharray="3 6"/><circle cx="200" cy="95" r="' + S + '" fill="#000" stroke="#FF5CA8" stroke-width="3"/><path d="' + d + '" stroke="#C8FF3E" stroke-width="3" stroke-opacity=".6" stroke-linecap="round" stroke-linejoin="round"/>'
      + [5, 4, 3, 2, 1, 0].map(function (k) { return '<circle r="' + (k ? 5 - k * .6 : 6) + '" fill="' + (k ? '#C8FF3E' : '#fff') + '" opacity="' + (1 - k * .15).toFixed(2) + '"><animateMotion dur="' + dur + 's" begin="' + (k * .05).toFixed(2) + 's" repeatCount="indefinite" path="' + d + '"/></circle>'; }).join(''),
    big: [b.toFixed(1).replace('.', ',') + '×', 'polomer<br>horizontu'], say: r.cap ? 'Svetlo prekročilo hranicu a už sa nevráti. Nie preto, že by ho niečo držalo. Všetky cesty odtiaľ vedú dnu.' : r.turns > 4.2 ? 'Tesne. Svetlo čiernu dieru skoro obehlo a až potom uniklo. Kúsok bližšie a je preč.' : 'Dráha svetla sa ohla, ale uniklo. Posúvaj bližšie.' };
});
// 26 vyparovanie
var HK = [['ako Slnko', 46, '10<sup>67</sup> rokov', 'Vesmír má zatiaľ asi 10<sup>10</sup> rokov. Veľká čierna diera je chladnejšia než prázdny vesmír okolo, takže teraz skôr rastie.'], ['ako hora', 22, '3 miliardy rokov', 'Čierna diera s hmotnosťou sto miliónov ton by bola menšia než atóm. A žiarila by čoraz silnejšie.'], ['ako auto', 8, 'zlomok sekundy', 'Menej než milióntina sekundy. Čím menšia, tým je horúcejšia a tým rýchlejšie mizne. Posledný okamih je záblesk.']];
W.hawk = { html: function (s) { var i = s.i || 0, h = HK[i], g = '<circle cx="160" cy="95" r="' + h[1] + '" fill="#000" stroke="#FF5CA8" stroke-width="3"' + (i === 2 ? '><animate attributeName="r" values="' + h[1] + ';' + (h[1] * .5) + ';0;0" keyTimes="0;.6;.78;1" dur="3.4s" repeatCount="indefinite"/></circle><circle cx="160" cy="95" r="4" fill="#fff" opacity="0"><animate attributeName="r" values="2;2;60;60" keyTimes="0;.78;.92;1" dur="3.4s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;.77;.8;.92;1" dur="3.4s" repeatCount="indefinite"/></circle>' : '/>');
  g += i === 2 ? '<g><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.76;.78;1" dur="3.4s" repeatCount="indefinite"/>' : '<g>';
  for (var k = 0; k < [3, 8, 16][i]; k++) { var t = k / [3, 8, 16][i] * 6.283; g += '<circle cx="' + (160 + (h[1] + 6) * Math.cos(t)).toFixed(1) + '" cy="' + (95 + (h[1] + 6) * Math.sin(t)).toFixed(1) + '" r="4" fill="#C8FF3E" style="--dx:' + Math.round(60 * Math.cos(t)) + 'px;--dy:' + Math.round(60 * Math.sin(t)) + 'px;animation:fly ' + [3, 1.6, .7][i] + 's ease-out infinite;animation-delay:' + (k * .1) + 's"/>'; }
  g += '</g>';
  return panel(g, 'Čierna diera, z ktorej uniká žiarenie') + bigrow('<span style="font-size:34px">' + h[2] + '</span>', 'kým sa<br>vyparí') + '<div class="sg" style="font-size:15px;margin-top:8px">Hmotnosť čiernej diery</div>' + opts('h', HK.map(function (k) { return k[0]; }), i) + say(h[3]); },
  act: function (a, v, s) { s.i = +v; } };
// 27 hviezdna kuchyňa
var FU = [['H', 'Vodík', 'Vznikol krátko po veľkom tresku. Je v každej molekule vody v tebe.', 22], ['He', 'Hélium', 'Hviezda spája vodík na hélium. Z toho má energiu, ktorou svieti.', 30], ['C', 'Uhlík', 'Tri héliá dajú uhlík. Je základom všetkého živého.', 38], ['O', 'Kyslík', 'Uhlík a hélium dajú kyslík. Práve ho dýchaš.', 44], ['Fe', 'Železo', 'Tu sa hviezda zastaví. Spájaním železa už energiu nezíska a zrúti sa. Železo máš v krvi.', 54], ['Au', 'Zlato', 'Vzniká až pri výbuchoch a zrážkach mŕtvych hviezd. Preto je ho tak málo.', 60]];
W.fuse = { html: function (s) { var i = s.i || 0, f = FU[i], nu = '<circle cx="160" cy="95" r="' + f[3] + '" fill="' + (i === 5 ? '#FFD23E' : '#C8FF3E') + '"/>' + txt(160, 95 + f[3] * .28, f[0], f[3] * .8, '#0A0A0F'), pic;
  // dve jadrá predošlého prvku do seba narazia, zablýska sa a vznikne ťažší prvok; zlato prichádza po výbuchu
  if (i > 0 && s.go) { var IN = [0, ['H', 'H', 'H', 'H'], ['He', 'He', 'He'], ['C', 'He'], ['', '']][i] || [], fly = function (lb, k, n) { var r = lb === 'H' ? 15 : lb === 'He' ? 20 : lb === 'C' ? 26 : 22, an = k / n * 6.283 + .4, x0 = 160 + 120 * Math.cos(an), y0 = 95 + 70 * Math.sin(an); return '<g><circle cx="' + x0.toFixed(1) + '" cy="' + y0.toFixed(1) + '" r="' + r + '" fill="#C8FF3E"/>' + (lb ? txt(x0.toFixed(1), (y0 + r * .3).toFixed(1), lb, r * .8, '#0A0A0F') : '') + '<animateTransform attributeName="transform" type="translate" from="0 0" to="' + (160 - x0).toFixed(1) + ' ' + (95 - y0).toFixed(1) + '" dur=".55s" calcMode="spline" keyTimes="0;1" keySplines=".6 0 1 1" fill="freeze"/><animate attributeName="opacity" values="1;1;0" keyTimes="0;.9;1" dur=".6s" fill="freeze"/></g>'; };
    pic = (i === 5 ? '<circle cx="160" cy="95" r="10" fill="#FF5A4D" opacity="0"><animate attributeName="r" from="10" to="140" dur=".7s" fill="freeze"/><animate attributeName="opacity" values="0;1;0" dur=".7s" fill="freeze"/></circle>' : IN.map(function (lb, k) { return fly(lb, k, IN.length); }).join(''))
      + '<circle cx="160" cy="95" r="6" fill="#fff" opacity="0"><animate attributeName="r" from="6" to="70" begin=".55s" dur=".35s" fill="freeze"/><animate attributeName="opacity" values="0;1;0" begin=".55s" dur=".35s" fill="freeze"/></circle>'
      + '<g transform="translate(160 95)" opacity="0"><animate attributeName="opacity" from="0" to="1" begin=".6s" dur=".1s" fill="freeze"/><g><animateTransform attributeName="transform" type="scale" from=".2" to="1" begin=".6s" dur=".35s" fill="freeze"/><g transform="translate(-160 -95)">' + nu + '</g></g></g>'; }
  else pic = '<g class="pop" style="transform-origin:160px 95px">' + nu + '</g>';
  return panel(pic, f[1]) + bigrow('<span style="font-size:40px">' + f[1] + '</span>', (i + 1) + ' / 6') + tog('n', i < 5 ? (i === 4 ? 'Nechaj hviezdu vybuchnúť' : 'Spoj na ťažší prvok') : 'Odznova', null, 1) + say(f[2]); },
  act: function (a, v, s) { s.i = ((s.i || 0) + 1) % 6; s.go = 1; } };
// 28 pretočenie vesmíru
var RW = [[0, '13,8 miliardy rokov', 'Dnes. Galaxie sú ďaleko od seba a vzďaľujú sa.'], [25, '9 miliárd rokov', 'Vzniká Slnko a Zem. Vesmír je menší a hustejší.'], [50, '1 miliarda rokov', 'Prvé galaxie. Všetko je natlačené oveľa bližšie.'], [75, '200 miliónov rokov', 'Rozsvecujú sa prvé hviezdy. Predtým bola tma.'], [97, '380-tisíc rokov', 'Ďalej nevidno. Vesmír bol žeravá nepriehľadná hmla. Jej svetlo letí k nám dodnes zo všetkých smerov ako slabé mikrovlny.']];
W.rewind = SL('Pretoč čas dozadu', 0, function (v) {
  // okno je stále rovnako veľký kúsok vesmíru: galaxie sa k sebe len približujú a okno sa zapĺňa hustejšie, žiadny stred
  var k = Math.exp(-Math.min(v, 75) * .017), W0 = 320 * k, H0 = 190 * k, st = RW[0];
  var warm = Math.max(0, Math.min(1, (v - 60) / 15)), fade = Math.max(0, Math.min(1, (93 - v) / 2)), fog = Math.max(0, Math.min(1, (v - 94.5) / 2.5));
  var col = 'rgb(255,' + Math.round(255 - warm * 45) + ',' + Math.round(255 - warm * 193) + ')', rad = (v >= 75 ? 1.6 : 4.6 * Math.sqrt(k) * (1 - warm * .35)).toFixed(2);
  var g = '<rect x="0" y="0" width="320" height="190" rx="14" fill="#0A0A0F"/>';
  if (fade > 0) {
    var nx = Math.ceil((160 / W0) + .5), ny = Math.ceil((95 / H0) + .5);
    for (var tx = -nx; tx <= nx; tx++) for (var ty = -ny; ty <= ny; ty++) {
      var sd = ((tx + 50) * 7919 + (ty + 50) * 104729) % 233280;
      for (var i = 0; i < 40; i++) {
        sd = (sd * 9301 + 49297) % 233280; var px = ((i % 8) + sd / 233280) / 8;
        sd = (sd * 9301 + 49297) % 233280; var py = ((i >> 3) + sd / 233280) / 5;
        var x = 160 + (tx - .5 + px) * W0, y = 95 + (ty - .5 + py) * H0;
        if (x > -3 && x < 323 && y > -3 && y < 193) g += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + rad + '" fill="' + col + '"/>';
      }
    }
    if (fade < 1) g = g.replace('<circle', '<g opacity="' + fade.toFixed(2) + '"><circle') + '</g>';
  }
  if (fog > 0) g += '<defs><filter id="rwfog" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 .62  0 0 0 0 .25  0 0 0 1.6 -.35"/></filter></defs><g opacity="' + fog.toFixed(2) + '"><rect x="0" y="0" width="320" height="190" rx="14" fill="#E8662A"/><rect x="0" y="0" width="320" height="190" rx="14" filter="url(#rwfog)"/></g>';
  RW.forEach(function (x) { if (v >= x[0]) st = x; });
  return { svg: g, big: ['<span style="font-size:30px">' + st[1] + '</span>', 'vek<br>vesmíru'], say: st[2] };
});
// 29 váženie galaxie: hviezdy letia nameranou rýchlosťou; bez neviditeľnej hmoty odletia, pri ~5× drží, pri priveľa padajú dnu
var GX = (function () { var L = [], r0, i; for (i = 0; i < 230; i++) { r0 = .07 + .83 * Math.sqrt((i + .5) / 230); L.push([r0, i * 2.39996 + (i % 2) * 3.1416 + Math.log(r0) * 2.2, (i * 37 % 10) / 10]); } return L; })();
function gxM(r, N) { var a = .12, c = .12, gn = 1 - c * Math.atan(1 / c); return r * r * r / Math.pow(r * r + a * a, 1.5) + N * (r >= 1 ? 1 : (r - c * Math.atan(r / c)) / gn); }
function gxN(s) { return Math.round((s.v === undefined ? 0 : s.v) / 10); }
W.galaxy = { html: function (s) { return '<canvas id="cv" width="700" height="420" aria-label="Galaxia, ktorej hviezdy obiehajú okolo stredu"></canvas><label for="rg" class="sg" style="display:block;margin-top:8px;font-size:15px">Pridaj neviditeľnú hmotu</label><input id="rg" type="range" min="0" max="100" step="10" value="' + (s.v === undefined ? 0 : s.v) + '"><div id="wx"></div>'; },
  run: function (s) { var cv = document.getElementById('cv'), rg = document.getElementById('rg'); if (!cv || !rg) return; var x = cv.getContext('2d'), N = gxN(s), P = [], T = 0, last = 0, age = 0, TI = .3, LOOP = 6;
    function vo(r) { return Math.sqrt(gxM(r, 5) / r); }
    function reset() { P = GX.map(function (g) { var r = g[0], th = g[1] + vo(r) / r * T, v = vo(r); return [r * Math.cos(th), r * Math.sin(th), -v * Math.sin(th), v * Math.cos(th), g[2]]; }); age = 0; }
    function txt() { document.getElementById('wx').innerHTML = bigrow(N + '×', 'viac neviditeľnej hmoty<br>než viditeľnej') + say(N === 0 ? 'Takto by to dopadlo, keby v galaxii bolo len to, čo vidíme. Hviezdy na okraji letia prirýchlo a gravitácia ich neudrží. Pridávaj neviditeľnú hmotu, kým galaxia nebude držať pokope.' : N < 4 ? 'Stále málo. Hviezdy z okraja ešte odlietajú.' : N <= 6 ? 'Drží. Neviditeľnej hmoty treba asi päťkrát viac než viditeľnej. Toľko jej vychádza aj astronómom v skutočných galaxiách. Je to temná hmota: nesvieti a nikto nevie, z čoho je.' : 'Priveľa. Hviezdy by pri tejto rýchlosti padali dovnútra.'); }
    rg.oninput = function () { s.v = +rg.value; var n = gxN(s); if (n !== N) { N = n; reset(); } txt(); };
    function f(t) { var dt = last ? Math.min(.05, (t - last) / 1000) : 0; last = t; var h = dt * TI, k, m = Math.ceil(h / .004);
      for (k = 0; k < m; k++) { var d = h / m; P.forEach(function (p) { var r = Math.hypot(p[0], p[1]); if (r > 3) return; var A = -gxM(r, N) / (r * r * r + 1e-6); p[2] += A * p[0] * d; p[3] += A * p[1] * d; p[0] += p[2] * d; p[1] += p[3] * d; }); }
      T += h; age += dt; if (age > LOOP) reset();
      var fade = Math.min(1, age / .5, Math.max(0, (LOOP - age) / .5)), cx = 350, cy = 210, S = 330, Y = .55;
      x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.fillStyle = '#0A0A0F'; x.fillRect(0, 0, 700, 420);
      if (N > 0) { x.setTransform(1, 0, 0, Y, 0, cy * (1 - Y)); var gr = x.createRadialGradient(cx, cy, 0, cx, cy, S * 1.15); gr.addColorStop(0, 'rgba(140,124,255,' + (.07 * N).toFixed(2) + ')'); gr.addColorStop(.6, 'rgba(140,124,255,' + (.045 * N).toFixed(2) + ')'); gr.addColorStop(1, 'rgba(140,124,255,0)'); x.fillStyle = gr; x.fillRect(0, -cy, 700, 420 / Y + cy); x.setTransform(1, 0, 0, 1, 0, 0); }
      var cg = x.createRadialGradient(cx, cy, 0, cx, cy, 46); cg.addColorStop(0, 'rgba(255,240,200,.9)'); cg.addColorStop(1, 'rgba(255,240,200,0)'); x.fillStyle = cg; x.beginPath(); x.ellipse(cx, cy, 46, 46 * Y, 0, 0, 7); x.fill();
      x.globalAlpha = fade; x.lineCap = 'round';
      P.forEach(function (p) { var px = cx + p[0] * S, py = cy + p[1] * S * Y; if (px < -20 || px > 720 || py < -20 || py > 440) return; x.strokeStyle = p[4] > .75 ? '#FFE7A8' : p[4] > .5 ? '#CFE3FF' : '#fff'; x.lineWidth = p[4] > .85 ? 6 : 4; x.beginPath(); x.moveTo(px - p[2] * S * .012, py - p[3] * S * Y * .012); x.lineTo(px, py); x.stroke(); });
      x.globalAlpha = 1; raf = requestAnimationFrame(f); }
    reset(); txt(); stopAnim(); raf = requestAnimationFrame(f); } };
// 30 spájanie síl
var UN = [['Päť síl, ako ich poznali pred dvesto rokmi.', ''], ['Elektrina a magnetizmus sú jedna sila. Spojené v roku 1865, potvrdené.', '#C8FF3E'], ['Pribudla slabá sila. Navrhnuté v 60. rokoch, potvrdené v CERN-e v roku 1983.', '#C8FF3E'], ['So silnou silou to možno ide tiež. Je to hypotéza, dôkaz chýba.', '#FFD23E'], ['Gravitácia odoláva. Nikto zatiaľ nevie, ako ju s ostatnými spojiť.', '#FF5CA8']];
W.unify = { html: function (s) { var i = s.i || 0, names = ['elektrina', 'magnetizmus', 'slabá sila', 'silná sila', 'gravitácia'], g = '';
  names.forEach(function (n, k) { var inn = k <= i && i > 0, col = !inn ? '#33333F' : k === 4 ? '#FF5CA8' : k === 3 ? '#FFD23E' : '#C8FF3E', nw = inn && (k === i || (i === 1 && k === 0)); g += '<rect x="20" y="' + (10 + k * 35) + '" width="150" height="28" rx="14" fill="' + col + '"' + (k === 4 && i === 4 ? ' stroke="#fff" stroke-width="2" stroke-dasharray="4 5" fill-opacity=".25"' : '') + (nw ? '><animate attributeName="fill" from="#33333F" to="' + col + '" begin=".5s" dur=".4s" fill="freeze"/><animate attributeName="width" values="150;160;150" begin=".5s" dur=".4s"/></rect>' : '/>') + txt(95, 29 + k * 35, n, 13, inn && !(k === 4) ? '#0A0A0F' : '#fff'); });
  if (i > 0) g += '<path d="M180 24h30v' + (Math.min(i, 2) * 35) + 'h-30" stroke="#C8FF3E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"' + (i <= 2 ? ' pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" from="1" to="0" dur=".6s" fill="freeze"/></path>' : '/>') + (i >= 3 ? '<path d="M210 94v35h-30" stroke="#FFD23E" stroke-width="4" stroke-dasharray="4 7" stroke-linecap="round" stroke-linejoin="round"/>' : '') + '<path d="M0 0" stroke="' + UN[Math.min(i, 3)][1] + '" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' + txt(262, 30 + Math.min(i, 3) * 17, ['', 'potvrdené', 'potvrdené', 'hypotéza', 'hypotéza'][i], 13, UN[Math.min(i, 3)][1]);
  if (i === 4) g += txt(262, 172, 'nikto nevie', 13, '#FF5CA8');
  return panel(g, 'Sily a ich spájanie') + tog('n', i < 4 ? 'Spoj ďalšiu' : 'Odznova', null, 1) + say(UN[i][0]); },
  act: function (a, v, s) { s.i = ((s.i || 0) + 1) % 5; } };
// 31 struna
W.string = { html: function (s) { var m = (s.m || 0) + 1, d = 'M30 95'; for (var i = 1; i <= 60; i++) d += 'L' + (30 + i * 260 / 60).toFixed(1) + ' ' + (95 - 52 * Math.sin(m * Math.PI * i / 60)).toFixed(1);
  return panel('<path d="M30 95h260" stroke="#33333F" stroke-width="2"/><path d="' + d + '" stroke="#C8FF3E" stroke-width="5" stroke-linecap="round" style="transform-origin:160px 95px;animation:vib ' + (.9 / m).toFixed(2) + 's ease-in-out infinite alternate"/><rect x="22" y="60" width="8" height="70" rx="3" fill="#fff"/><rect x="290" y="60" width="8" height="70" rx="3" fill="#fff"/>', 'Kmitajúca struna') + bigrow(m, 'tón struny<br><span style="color:#C8FF3E">' + ['elektrón', 'kvark', 'fotón', 'gravitón'][m - 1] + '</span>') + opts('m', ['1', '2', '3', '4'], m - 1) + say(['Struna kmitá najjednoduchším spôsobom. V teórii strún by každý tón bol iná častica: tento napríklad elektrón. Vyskúšaj ďalšie tóny.', 'Tá istá struna, iný tón. Toto by bol napríklad kvark.', 'Ďalší tón, ďalšia častica: napríklad fotón, kúsok svetla.', 'A jeden z tónov by bol gravitón, kúsok gravitačnej vlny. Ktorý tón patrí ktorej častici, je tu len na ukážku. Skutočné struny by boli také malé, že ich dnes nevieme overiť žiadnym pokusom.'][m - 1]); },
  act: function (a, v, s) { s.m = +v; } };
// 32 strom vetiev
W.tree = { html: function (s) { var n = s.n || 0, g = '', dep = Math.min(n, 6);
  var grow = n > 0 && n <= 6;
  // nové vetvy vyrastú z koncov starých, bodky (verzie teba) sa objavia až na ich konci
  (function br(x, y, w, d) { if (d >= dep) { g += '<circle cx="' + x + '" cy="' + y + '" r="3" fill="#C8FF3E"' + (grow ? ' opacity="0"><animate attributeName="opacity" from="0" to="1" begin=".55s" dur=".2s" fill="freeze"/></circle>' : n > 6 ? '><animate attributeName="r" values="3;5;3" dur=".5s"/></circle>' : '/>'); return; } var ny = y + 26, nl = grow && d === dep - 1, ln = function (x2) { return '<path d="M' + x + ' ' + y + 'L' + x2 + ' ' + ny + '" stroke="#fff" stroke-width="' + Math.max(1, 3 - d * .4) + '" stroke-linecap="round" opacity="' + (1 - d * .1) + '"' + (nl ? ' pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" from="1" to="0" dur=".55s" fill="freeze"/></path>' : '/>'); }; g += ln(x - w) + ln(x + w); br(x - w, ny, w / 2, d + 1); br(x + w, ny, w / 2, d + 1); })(160, 14, 76, 0);
  return panel(g, 'Strom vetiev sveta') + bigrow(Math.pow(2, n).toLocaleString('sk'), 'vetiev<br>sveta') + tog('o', n < 20 ? 'Otvor ďalšiu krabicu' : 'Odznova', null, 1) + say(n === 0 ? 'Podľa tohto výkladu mačka nie je živá alebo mŕtva. Svet sa rozdelí: v jednej vetve ju nájdeš živú, v druhej mŕtvu.' : n < 10 ? 'Každé otvorenie počet vetiev zdvojnásobí. V každej je jedna verzia teba s iným výsledkom.' : 'Po ' + n + ' krabiciach. A meraní je vo vesmíre nespočetne. Vetvy sa navzájom nevidia, preto to zatiaľ nikto nevie overiť.'); },
  act: function (a, v, s) { s.n = (s.n || 0) >= 20 ? 0 : (s.n || 0) + 1; } };
// 33 výklady
var IP = [['Kodanský', 'Teória o tom mlčí. Počíta len, čo nameriaš.', 'Nevieme, čo presne je meranie.'], ['Mnoho svetov', 'Nastanú všetky výsledky, každý vo svojej vetve.', 'Nespočetne veľa vetiev sveta.'], ['Bohmov', 'Častica mala polohu celý čas, len sme ju nepoznali.', 'Vplyvy, ktoré pôsobia okamžite na diaľku.'], ['Kolaps', 'Vlnová funkcia sa naozaj zrúti sama od seba.', 'Nový fyzikálny dej, ktorý zatiaľ nikto nepotvrdil.']];
W.interp = { html: function (s) { var i = s.i === undefined ? -1 : s.i, p = IP[i];
  return '<div class="sg" style="font-size:15px">Vyber si výklad</div>' + opts('i', IP.map(function (k) { return k[0]; }), i) + (p ? '<div class="pn pop" style="padding:16px 18px;margin-top:12px"><div class="sg" style="font-size:12px;letter-spacing:.1em;color:#C8FF3E">ČO SA DEJE PRI MERANÍ</div><div style="font-size:17px;font-weight:600;line-height:1.3;color:#fff;margin-top:4px">' + p[1] + '</div><div class="sg" style="font-size:12px;letter-spacing:.1em;color:#FF8FC3;margin-top:14px">ČO ŤA TO STOJÍ</div><div style="font-size:17px;font-weight:600;line-height:1.3;color:#fff;margin-top:4px">' + p[2] + '</div></div>' : '') +
    say(p ? 'Prvé tri dávajú pre každý pokus rovnaké čísla, meraním ich nerozlíšiš. Štvrtý predpovedá nepatrné odchýlky. Hľadajú sa, zatiaľ sa nenašli.' : 'Rovnice kvantovky fungujú. Spor je o to, čo hovoria o svete. Každý výklad niečo vysvetlí a niečím za to zaplatí.'); },
  act: function (a, v, s) { s.i = +v; } };
