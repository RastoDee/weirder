// ---------- generátor úloh ----------
function rng(seed) { var a = seed >>> 0; return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function pick(R, arr) { return arr[Math.floor(R() * arr.length)]; }
function shuf(R, arr) { var a = arr.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(R() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
function seen(day) { return S.all || location.hash === '#vsetko' || S.done.indexOf(day - 1) >= 0; }
// --- banky
var SCALES = [
  { day: 12, h: 'Zoraď od najmenšieho po najväčšie', it: ['jadro atómu', 'atóm', 'molekula vody', 'vírus', 'bunka', 'zrnko piesku', 'človek', 'Mount Everest', 'Zem', 'Slnko', 'Mliečna cesta'] },
  { day: 2, h: 'Zoraď fotóny od najslabšieho po najsilnejší', it: ['rádiové vlny', 'mikrovlny', 'infračervené', 'červené svetlo', 'zelené svetlo', 'modré svetlo', 'ultrafialové', 'röntgen', 'gama'] },
  { day: 5, h: 'Zoraď od najstaršieho objavu po najnovší', it: ['kvantá energie (1900)', 'fotón (1905)', 'Schrödingerova rovnica (1926)', 'mačka v krabici (1935)', 'tranzistor (1947)', 'laser (1960)', 'Bellov test (1964)', 'Hawkingovo žiarenie (1974)', 'Higgsov bozón (2012)', 'fotka čiernej diery (2019)'], hide: true },
  { day: 20, h: 'Zoraď od najchladnejšieho po najhorúcejšie', it: ['prázdny vesmír', 'tekutý dusík', 'ľad', 'tvoje telo', 'povrch Slnka', 'jadro Slnka'] },
  { day: 27, h: 'Zoraď od najdávnejšieho po najnovšie', it: ['veľký tresk', 'najstaršie svetlo vesmíru', 'prvé hviezdy', 'vznik Slnka', 'koniec dinosaurov', 'prví ľudia', 'prvý laser'] },
  { day: 13, h: 'Zoraď sily od najslabšej po najsilnejšiu', it: ['gravitácia', 'slabá sila', 'elektromagnetická', 'silná sila'] }];
var MATCH = [[9, 'Slnko svieti, hoci je na to primálo horúce', 'tunelovanie'], [5, 'Neónka svieti len jednou farbou', 'poschodia energie'], [7, 'Neprepadneš sa cez stoličku', 'pravidlo o dvojičkách'], [20, 'Magnet sa vznáša nad schladenou keramikou', 'supravodivosť'], [24, 'Navigácia v mobile potrebuje opravu času', 'relativita'], [18, 'Laserový lúč sa nerozplynie ani po kilometroch', 'kopírovanie fotónov'], [19, 'Lekár vidí mozog bez jediného rezu', 'spin jadier'], [21, 'Skener spozná tekutinu vo fľaši', 'chvenie molekúl'], [10, 'Dve častice ladia cez pol sveta', 'previazanie'], [3, 'Pruhy zmiznú, keď sleduješ, kadiaľ častica letí', 'meranie ruší superpozíciu'], [29, 'Galaxie sa točia prirýchlo a nerozletia sa', 'temná hmota'], [2, 'Na horách ťa spáli slnko, aj keď mrzneš', 'sila fotónu podľa farby'], [8, 'Elektrón nemá miesto aj rýchlosť naraz', 'neurčitosť'], [16, 'Dve platne v prázdne sa samy pritiahnu', 'chvenie prázdna'], [15, 'Banán občas vyžiari pozitrón', 'antihmota'], [17, 'Čip v mobile prepína prúd miliardy ráz za sekundu', 'tranzistor'], [26, 'Čierna diera pomaly stráca hmotu', 'Hawkingovo žiarenie'], [27, 'Zlata je vo vesmíre málo', 'zrážky mŕtvych hviezd'], [28, 'Zo všetkých smerov prichádzajú slabé mikrovlny', 'veľký tresk'], [14, 'Všetky elektróny sú úplne rovnaké', 'vlnky toho istého poľa'], [1, 'Stlmené svetlo dopadá po bodkách', 'fotóny'], [6, 'Elektrón v atóme nemá dráhu', 'oblak šancí'], [22, 'Šípka medzi 0 a 1', 'qubit'], [12, 'Protón sa skladá z troch menších častíc', 'kvarky']];
var MYTH = [[4, 'Schrödinger svojou mačkou kvantovku obhajoval', 0, 'Chcel ňou ukázať, aká absurdná mu pripadá.'], [6, 'Elektrón obieha jadro po dráhe ako planéta', 0, 'Je to oblak šancí, dráhu nemá.'], [11, 'Previazaním sa dá poslať správa rýchlejšie než svetlo', 0, 'Každý z dvojice vidí u seba len náhodu.'], [22, 'Kvantový počítač skúša všetky odpovede naraz', 0, 'Necháva zlé odpovede, aby sa navzájom vyrušili.'], [23, 'Pri teleportácii vznikne kópia', 0, 'Pôvodný stav pri tom zanikne.'], [13, 'Gravitácia je najslabšia zo štyroch síl', 1, 'Vyhráva len vo veľkom, lebo sa všetka sčíta.'], [2, 'Einstein dostal Nobelovu cenu za relativitu', 0, 'Dostal ju za vysvetlenie, ako svetlo vyráža elektróny.'], [1, 'Svetlo dopadá po jednotlivých fotónoch', 1, 'Pri bežnom jase ich je priveľa, aby ich oko rozlíšilo.'], [3, 'Pruhy zmiznú, len keď sa pozerá človek', 0, 'Stačí prístroj. Akákoľvek stopa o dráhe.'], [16, 'Vákuum je úplné nič', 0, 'Polia v ňom ostávajú a nikdy nie sú celkom pokojné.'], [15, 'Antihmota existuje len v teórii', 0, 'Lekári ju používajú pri vyšetrení PET.'], [24, 'Čas na družici plynie inak než na Zemi', 1, 'GPS predbieha o 38 milióntin sekundy denne.'], [26, 'Hawkingovo žiarenie už niekto zmeral', 0, 'Je to predpoveď. Je príliš slabé na dnešné prístroje.'], [27, 'Vodík vo vode je skoro taký starý ako vesmír', 1, 'Vznikol krátko po veľkom tresku.'], [29, 'Väčšinu vesmíru tvorí bežná hmota', 0, 'Len asi 5 percent. Zvyšok nepoznáme.'], [31, 'Teóriu strún potvrdili pokusy', 0, 'Zatiaľ ju nepotvrdil žiadny.'], [32, 'Mnoho svetov je nameraný fakt', 0, 'Je to výklad. Vetvy sa navzájom nevidia.'], [20, 'Supravodič má nulový odpor', 1, 'Prúd v ňom tečie roky bez straty.'], [18, 'Laser je len veľmi silná baterka', 0, 'Jeho fotóny sú presné kópie, baterka svieti náhodne.'], [19, 'Magnetická rezonancia používa röntgen', 0, 'Používa magnet a rádiové vlny.'], [9, 'Pri tunelovaní častica vyvŕta do steny dieru', 0, 'Stena ostane celá. Častica sa len s malou šancou ocitne za ňou.'], [8, 'Neurčitosť spôsobujú nepresné prístroje', 0, 'Je to vlastnosť prírody, nie meradiel.'], [12, 'Tvoje telo je z kvarkov u, d a elektrónov', 1, 'Tri druhy častíc na všetko, čo vidíš.'], [12, 'Kvark sa dá vytiahnuť z protónu a pozorovať osamote', 0, 'Nikto nikdy nevidel kvark osamote.'], [5, 'Každý prvok svieti vlastnými farbami', 1, 'Podľa nich vieme, z čoho sú hviezdy.'], [7, 'Dva rovnaké elektróny môžu byť v tom istom stave', 0, 'Nemôžu. Preto je hmota pevná.'], [2, 'Fotón modrého svetla je silnejší než červeného', 1, 'Farba je sila fotónu.'], [2, 'Viac červeného svetla vyrazí z kovu viac elektrónov', 0, 'Slabé fotóny sa nesčítajú, nevyrazia žiadny.'], [14, 'Každý elektrón vo vesmíre je rovnaký', 1, 'Sú to vlnky na tom istom poli.'], [15, 'Častica a antičastica sa pri stretnutí zmenia na žiarenie', 1, 'Zmiznú a odletia dva fotóny.'], [29, 'Vesmír sa rozpína čoraz pomalšie', 0, 'Rozpínanie sa zrýchľuje.'], [28, 'Najstaršie svetlo je z čias, keď mal vesmír 380-tisíc rokov', 1, 'Dnes prichádza ako slabé mikrovlny.'], [27, 'Železo v tvojej krvi vzniklo vo hviezdach', 1, 'Vo hviezdach, ktoré dávno vybuchli.'], [17, 'Tranzistor je vypínač riadený napätím', 1, 'V mobile ich máš miliardy.'], [25, 'Pri horizonte čiernej diery sa čas pre vzdialeného pozorovateľa zastaví', 1, 'Čím silnejšia gravitácia, tým pomalší čas.'], [30, 'Kvantovú teóriu gravitácie už máme hotovú', 0, 'Je to jedna z najväčších otvorených úloh fyziky.'], [10, 'Previazané častice majú jeden spoločný stav', 1, 'Preto ich výsledky spolu ladia.'], [4, 'Skutočná mačka môže byť v superpozícii celé hodiny', 0, 'Okolie ju prezradí skôr, než žmurkneš.']];
var RIDD = [[2, 'plné prvé poschodie a nič viac', 1], [10, 'plné prvé aj druhé poschodie', 1], [3, 'jediný elektrón na druhom poschodí', 2], [11, 'jediný elektrón na treťom poschodí', 2], [6, 'druhé poschodie zaplnené presne do polovice', 3], [9, 'o jeden elektrón menej než plné druhé poschodie', 3], [5, 'tri elektróny na druhom poschodí', 3], [12, 'dva elektróny na treťom poschodí', 4], [17, 'o jeden elektrón menej než plné tretie poschodie', 4], [14, 'tretie poschodie zaplnené presne do polovice', 5], [18, 'plné všetky tri poschodia', 2]];
// --- doska s lúčmi
// ---- simulátor: lineárna optika s komplexnými amplitúdami ----
var DX = [1, 0, -1, 0], DY = [0, -1, 0, 1];           // 0 vpravo, 1 hore, 2 vľavo, 3 dole
var REFL = { '/': [1, 0, 3, 2], '\\': [3, 2, 1, 0] };
var R2 = Math.SQRT1_2;
function simulate(b) {
  var ends = {}, segs = {};
  function add(map, key, re, im, extra) {
    var e = map[key] || (map[key] = Object.assign({ re: 0, im: 0 }, extra));
    e.re += re; e.im += im; if (extra && extra.depth < e.depth) e.depth = extra.depth;
  }
  var stack = [{ x: b.src.x, y: b.src.y, d: b.src.d, re: 1, im: 0, tag: '', depth: 0 }];
  while (stack.length) {
    var p = stack.pop();
    for (;;) {
      if (p.depth > 40) break;
      var nx = p.x + DX[p.d], ny = p.y + DY[p.d];
      add(segs, p.x + ',' + p.y + ',' + p.d + '|' + p.tag, p.re, p.im, { x: p.x, y: p.y, d: p.d, depth: p.depth });
      if (nx < 0 || ny < 0 || nx >= b.w || ny >= b.h) { add(ends, 'lost|' + p.x + ',' + p.y + ',' + p.d + '|' + p.tag, p.re, p.im, { kind: 'lost', x: p.x, y: p.y, d: p.d }); break; }
      var c = b.cells[nx + ',' + ny];
      p = { x: nx, y: ny, d: p.d, re: p.re, im: p.im, tag: p.tag, depth: p.depth + 1 };
      if (!c) continue;
      if (c.t === 'L') { add(ends, 'L' + c.id + '|' + p.d + '|' + p.tag, p.re, p.im, { kind: 'lamp', id: c.id }); break; }
      if (c.t === 'obs') { add(ends, 'obs|' + nx + ',' + ny + ',' + p.d + '|' + p.tag, p.re, p.im, { kind: 'abs' }); break; }
      if (c.t === 'cam') { p.tag += '#' + nx + ',' + ny; continue; }
      if (c.t === 'm') { p = Object.assign(p, { d: REFL[c.o][p.d], re: -p.im, im: p.re }); continue; }
      if (c.t === 's') {
        stack.push({ x: nx, y: ny, d: REFL[c.o][p.d], re: -p.im * R2, im: p.re * R2, tag: p.tag, depth: p.depth });
        p.re *= R2; p.im *= R2; continue;
      }
    }
  }
  var res = { lamps: {}, lost: 0, abs: 0, segs: [], exits: [] }, exm = {};
  Object.keys(ends).forEach(function (k) {
    var e = ends[k], pr = e.re * e.re + e.im * e.im;
    if (e.kind === 'lamp') res.lamps[e.id] = (res.lamps[e.id] || 0) + pr; else if (e.kind === 'abs') res.abs += pr; else { res.lost += pr; var ek = e.x + ',' + e.y + ',' + e.d; (exm[ek] || (exm[ek] = { x: e.x, y: e.y, d: e.d, p: 0 })).p += pr; }
  });
  var sg = {};
  Object.keys(segs).forEach(function (k) {
    var e = segs[k], key = e.x + ',' + e.y + ',' + e.d, s = sg[key] || (sg[key] = { x: e.x, y: e.y, d: e.d, p: 0, depth: e.depth });
    s.p += e.re * e.re + e.im * e.im; if (e.depth < s.depth) s.depth = e.depth;
  });
  Object.keys(sg).forEach(function (k) { if (sg[k].p > 0.004) res.segs.push(sg[k]); });
  Object.keys(exm).forEach(function (k) { res.exits.push(exm[k]); });
  return res;
}

var BP = { 'm/': { t: 'm', o: '/' }, 'm\\': { t: 'm', o: '\\' }, 's/': { t: 's', o: '/' }, 's\\': { t: 's', o: '\\' } };
function bSim(p, st) { var cells = {}; Object.keys(p.fixed).forEach(function (k) { cells[k] = p.fixed[k]; }); p.slots.forEach(function (k, i) { var c = BP[p.opts[st[i] || 0]]; if (c) cells[k] = c; }); return simulate({ w: 5, h: 4, src: p.src, cells: cells }); }
function bMatch(t, res) { var d = 0, ids = {}; Object.keys(t).forEach(function (k) { ids[k] = 1; }); Object.keys(res.lamps).forEach(function (k) { ids[k] = 1; }); Object.keys(ids).forEach(function (k) { d += Math.abs((res.lamps[k] || 0) - (t[k] || 0)); }); var tl = 0; Object.keys(t).forEach(function (k) { tl += t[k]; }); d += Math.abs(res.lost + res.abs - (1 - tl)); return Math.max(0, 1 - d / 2); }
function genBoard(d, R) {
  var opts = d <= 1 ? ['', 'm/', 'm\\'] : d === 2 ? ['', 'm/', 'm\\', 's/'] : ['', 'm/', 'm\\', 's/', 's\\'], K = [1, 2, 2, 3, 3][d - 1], NS = [1, 1, 2, 2, 3][d - 1], ND = [0, 1, 1, 1, 2][d - 1];
  for (var tr = 0; tr < 300; tr++) {
    var src = { x: 0, y: Math.floor(R() * 4), d: 0 }, cells = {}, placed = [], ok = true;
    cells[src.x + ',' + src.y] = { t: 'src' };
    for (var k = 0; k < K && ok; k++) {
      var r = simulate({ w: 5, h: 4, src: src, cells: cells }), cand = [];
      r.segs.forEach(function (s) { var nx = s.x + DX[s.d], ny = s.y + DY[s.d]; if (nx >= 0 && ny >= 0 && nx < 5 && ny < 4 && !cells[nx + ',' + ny] && s.p > .1) cand.push(nx + ',' + ny); });
      if (!cand.length) { ok = false; break; }
      var key = pick(R, cand), o = pick(R, opts.slice(1)); if (d >= 2 && k === 0 && R() < .7) o = pick(R, opts.filter(function (x) { return x[0] === 's'; }));
      cells[key] = BP[o]; placed.push([key, o]);
    }
    if (!ok) continue;
    var r2 = simulate({ w: 5, h: 4, src: src, cells: cells }), ex = r2.exits.filter(function (e) { return e.p >= .1; }).sort(function (a, b) { return b.p - a.p; }).slice(0, 3), ids = 'ABC', li = 0;
    ex.forEach(function (e) { var kk = e.x + ',' + e.y; if (!cells[kk]) cells[kk] = { t: 'L', id: ids[li++] }; });
    if (!li) continue;
    var fin = simulate({ w: 5, h: 4, src: src, cells: cells }), tsum = 0, target = {}; Object.keys(fin.lamps).forEach(function (id) { target[id] = Math.round(fin.lamps[id] * 1000) / 1000; tsum += fin.lamps[id]; });
    if (tsum < .7 || Object.keys(target).length < li) continue;
    var sl = shuf(R, placed).slice(0, NS), fixed = {}; Object.keys(cells).forEach(function (kk) { if (!sl.some(function (s) { return s[0] === kk; })) fixed[kk] = cells[kk]; });
    var empties = []; for (var x = 0; x < 5; x++) for (var y = 0; y < 4; y++) if (!cells[x + ',' + y]) empties.push(x + ',' + y);
    var slots = shuf(R, sl.map(function (s) { return s[0]; }).concat(shuf(R, empties).slice(0, ND)));
    var p = { src: src, fixed: fixed, slots: slots, opts: opts, target: target };
    if (bMatch(target, bSim(p, [])) > .995) continue;
    var n = opts.length, tot = Math.pow(n, slots.length), sols = 0; for (var c = 0; c < tot; c++) { var st = [], t = c; for (var j = 0; j < slots.length; j++) { st.push(t % n); t = Math.floor(t / n); } if (bMatch(target, bSim(p, st)) > .995) sols++; }
    if (sols < 1 || sols > Math.max(2, tot / 6)) continue;
    return p;
  }
  return null;
}
function tileStyle(c) { var st = function (ang, a, b) { return 'background:linear-gradient(' + ang + 'deg,transparent 43%,' + a + ' 43%,' + a + ' 57%,transparent 57%),' + b + ';'; };
  return c.t === 'm' ? st(c.o === '/' ? 135 : 45, '#0A0A0F', '#fff') : c.t === 's' ? st(c.o === '/' ? 135 : 45, '#fff', '#8C7CFF') : ''; }
function boardHTML(p, st, res, locked) {
  var g = '', beams = '';
  if (res) res.segs.forEach(function (s) { var x1 = (s.x + .5) / 5, y1 = (s.y + .5) / 4, nx = s.x + DX[s.d], ny = s.y + DY[s.d], out = nx < 0 || ny < 0 || nx > 4 || ny > 3, f = out ? .5 : 1, x2 = x1 + DX[s.d] * f / 5, y2 = y1 + DY[s.d] * f / 4, hz = s.d % 2 === 0;
    beams += '<i style="left:' + (hz ? Math.min(x1, x2) * 100 + '%' : 'calc(' + x1 * 100 + '% - 3px)') + ';top:' + (hz ? 'calc(' + y1 * 100 + '% - 3px)' : Math.min(y1, y2) * 100 + '%') + ';width:' + (hz ? Math.abs(x2 - x1) * 100 + '%' : '6px') + ';height:' + (hz ? '6px' : Math.abs(y2 - y1) * 100 + '%') + ';opacity:' + (.3 + .7 * s.p).toFixed(2) + ';animation-delay:' + (s.depth * .07).toFixed(2) + 's"></i>'; });
  for (var y = 0; y < 4; y++) for (var x = 0; x < 5; x++) { var k = x + ',' + y, c = p.fixed[k], si = p.slots.indexOf(k), inner = '<b class="dotc"></b>';
    if (c && c.t === 'src') inner = '<b class="tl" style="background:#C8FF3E;border-radius:99px;width:56%;height:56%"></b>';
    else if (c && c.t === 'L') { var pr = res ? Math.round((res.lamps[c.id] || 0) * 100) : null; inner = '<b class="tl sg" style="border-radius:99px;border:3px solid #C8FF3E;' + (pr ? 'background:#C8FF3E;color:#0A0A0F' : 'color:#fff') + ';font-size:' + (pr === null ? 15 : 12) + 'px">' + (pr === null ? c.id : pr + '%') + '</b>'; }
    else if (c) inner = '<b class="tl" style="' + tileStyle(c) + '"></b>';
    else if (si >= 0) { var pc = BP[p.opts[st[si] || 0]]; inner = '<button class="tl sg" data-a="t:slot" data-v="' + si + '"' + (locked ? ' disabled' : '') + ' aria-label="voľné miesto, ťukni a zmeň súčiastku" style="' + (pc ? tileStyle(pc) + 'outline:3px solid #FF5CA8;outline-offset:2px' : 'border:3px dashed #FF5CA8;color:#FF8FC3;font-size:18px') + '">' + (pc ? '' : '+') + '</button>'; }
    g += '<div>' + inner + '</div>'; }
  return '<div class="bd">' + beams + '<div class="bg">' + g + '</div></div>';
}
function pct(t) { return Object.keys(t).sort().map(function (k) { return k + ' ' + Math.round(t[k] * 100) + ' %'; }).join(' · '); }
function ttog(a, label, pressed, primary, v) { return tog(a, label, pressed, primary, v).replace('data-a="w:', 'data-a="t:'); }
// --- typy úloh: každá vracia {k,h,html,run,act,done(s,check),chk}
var TASK = {
  order: { day: 2, make: function (d, R) { var sc = pick(R, SCALES.filter(function (s) { return seen(s.day); })); if (!sc) return null; var n = Math.min(sc.it.length, d <= 1 ? 3 : d <= 3 ? 4 : 5), a0 = Math.floor(R() * (sc.it.length - n + 1)), idx = d >= 4 ? Array.from({ length: n }, function (_, i) { return a0 + i; }) : shuf(R, sc.it.map(function (_, i) { return i; })).slice(0, n).sort(function (a, b) { return a - b; }), items = shuf(R, idx);
    var lab = function (i) { return sc.hide ? sc.it[i].replace(/ \(\d+\)/, '') : sc.it[i]; };
    return { k: 'Poradie', h: sc.h, html: function (s) { var p = s.p || []; return '<div class="ordl">' + items.map(function (i) { var pos = p.indexOf(i); return '<button class="sg" data-a="t:o" data-v="' + i + '" aria-pressed="' + (pos >= 0) + '"><span>' + (pos >= 0 ? pos + 1 : '') + '</span>' + lab(i) + '</button>'; }).join('') + '</div>' + (p.length ? '<button class="ghostb sg" data-a="t:r" style="margin-top:6px;color:inherit">Odznova</button>' : '') + say('Ťukaj na položky v správnom poradí.'); },
      act: function (a, v, s) { s.p = s.p || []; if (a === 'r') s.p = []; else if (s.p.indexOf(+v) < 0) s.p.push(+v); },
      done: function (s) { var p = s.p || []; if (p.length < n) return null; var ok = p.every(function (v, i) { return v === idx[i]; }); return { ok: ok, msg: (ok ? 'Presne tak. ' : 'Správne poradie: ') + idx.map(function (i) { return sc.it[i]; }).join(' → ') + '.' }; } }; } },
  match: { day: 3, make: function (d, R) { var pool = MATCH.filter(function (m) { return seen(m[0]); }); if (pool.length < 4) return null; var q = pick(R, pool), n = d <= 2 ? 3 : 4, others = shuf(R, pool.filter(function (m) { return m[2] !== q[2]; })).slice(0, n - 1), op = shuf(R, [q].concat(others));
    return { k: 'Čo je za tým', h: q[1], html: function (s) { return '<div class="sg" style="font-size:15px;margin-top:6px">Ktorý jav to vysvetľuje?</div><div class="ordl">' + op.map(function (o, i) { return '<button class="sg" data-a="t:m" data-v="' + i + '" aria-pressed="' + (s.a === i) + '">' + o[2] + '</button>'; }).join('') + '</div>'; },
      act: function (a, v, s) { s.a = +v; }, done: function (s) { if (s.a === undefined) return null; var ok = op[s.a] === q; return { ok: ok, msg: (ok ? 'Áno: ' : 'Je to ') + q[2] + '. Bolo to na ' + q[0] + '. dni cesty.' }; } }; } },
  myth: { day: 2, make: function (d, R) { var pool = MYTH.filter(function (m) { return seen(m[0]); }); if (!pool.length) return null; var q = pick(R, pool);
    return { k: 'Pravda, alebo mýtus', h: q[1], html: function (s) { return '<div class="two" style="margin-top:14px">' + ttog('y', 'Pravda', s.a === 1, 0, 1) + ttog('n', 'Mýtus', s.a === 0, 0, 0) + '</div>'; },
      act: function (a, v, s) { s.a = +v; }, done: function (s) { if (s.a === undefined) return null; var ok = s.a === q[2]; return { ok: ok, msg: (q[2] ? 'Pravda. ' : 'Mýtus. ') + q[3] }; } }; } },
  shells: { day: 7, make: function (d, R) { var pool = RIDD.filter(function (r) { return r[2] <= d && r[2] >= d - 2; }); var q = pick(R, pool.length ? pool : RIDD);
    return { k: 'Postav atóm', h: 'Postav atóm, ktorý má ' + q[1], chk: true, html: function (s) { var n = s.n || 1, g = '<circle cx="160" cy="95" r="11" fill="#FF5CA8"/>', left = n; [2, 8, 8].forEach(function (c, k) { var m = Math.min(c, left), rad = [30, 56, 84][k]; left -= m; g += '<circle cx="160" cy="95" r="' + rad + '" stroke="#55556A" stroke-width="2"/>'; for (var i = 0; i < m; i++) { var t = i / c * 6.283 - 1.57; g += '<circle cx="' + (160 + rad * Math.cos(t)).toFixed(1) + '" cy="' + (95 + rad * Math.sin(t)).toFixed(1) + '" r="7" fill="#fff"/>'; } });
        return panel(g, 'Atóm s ' + n + ' elektrónmi') + '<div class="two" style="margin-top:10px">' + ttog('-', 'Uber', null) + ttog('+', 'Pridaj elektrón', null, 1) + '</div>'; },
      act: function (a, v, s) { s.n = Math.max(1, Math.min(18, (s.n || 1) + (a === '+' ? 1 : -1))); }, done: function (s, c) { if (!c) return null; var ok = (s.n || 1) === q[0]; return { ok: ok, msg: (ok ? 'Sedí. Je to ' : 'Hľadaný atóm má ' + q[0] + ' elektrónov a je to ') + EL[q[0] - 1] + '.' }; } }; } },
  tunnel: { day: 9, make: function (d, R) { var t = Math.floor(R() * 3), tol = [10, 8, 6, 5, 4][d - 1], P = [.22, .07, .01];
    return { k: 'Tipni si', h: 'Stena je ' + ['tenká', 'stredná', 'hrubá'][t] + '. Koľko zo 100 častíc sa ocitne za ňou?', chk: true, html: function (s) { var gv = s.g === undefined ? 30 : s.g; return '<div id="wx">' + bigrow(gv, 'tvoj tip') + '</div><input id="rg" type="range" min="0" max="60" value="' + gv + '" aria-label="Tvoj tip">' + say('Stačí trafiť na ±' + tol + '. Pri tenkej stene prechádza zhruba pätina, pri hrubej skoro nič.'); },
      run: function (s) { var rg = document.getElementById('rg'); if (!rg) return; rg.oninput = function () { s.g = +rg.value; document.getElementById('wx').innerHTML = bigrow(s.g, 'tvoj tip'); }; },
      done: function (s, c) { if (!c) return null; var n = 0; for (var i = 0; i < 100; i++) if (R() < P[t]) n++; var gv = s.g === undefined ? 30 : s.g, ok = Math.abs(gv - n) <= tol; return { ok: ok, msg: 'Prešlo ' + n + ', tvoj tip bol ' + gv + '. ' + (ok ? 'V rámci tolerancie.' : 'Priemer pre túto stenu je okolo ' + Math.round(P[t] * 100) + '.') }; } }; } },
  qubit: { day: 22, make: function (d, R) { var tg = pick(R, [10, 20, 25, 30, 40, 60, 70, 75, 80, 90]), tol = [14, 10, 7, 5, 3][d - 1];
    return { k: 'Nastav', h: 'Natoč qubit tak, aby 0 padala v ' + tg + ' % meraní', chk: true, html: function (s) { return '<div id="wp"></div><input id="rg" type="range" min="0" max="100" value="' + (s.v === undefined ? 50 : s.v) + '" aria-label="Natočenie qubitu">' + say('Hore je istá 0, dole istá 1, v strede pol na pol. Percentá sa neukazujú, odhadni to zo šípky. Tolerancia ±' + tol + '.'); },
      run: function (s) { var rg = document.getElementById('rg'); if (!rg) return; function u() { var v = +rg.value; s.v = v; var th = v / 100 * Math.PI; document.getElementById('wp').innerHTML = panel('<circle cx="160" cy="95" r="76" stroke="#55556A" stroke-width="3"/>' + txt(160, 14, '0', 16) + txt(160, 188, '1', 16) + '<path d="M160 95L' + (160 + 76 * Math.sin(th)).toFixed(1) + ' ' + (95 - 76 * Math.cos(th)).toFixed(1) + '" stroke="#C8FF3E" stroke-width="6" stroke-linecap="round"/><circle cx="' + (160 + 76 * Math.sin(th)).toFixed(1) + '" cy="' + (95 - 76 * Math.cos(th)).toFixed(1) + '" r="10" fill="#C8FF3E"/>', 'Qubit'); } rg.oninput = u; u(); },
      done: function (s, c) { if (!c) return null; var p0 = Math.round(Math.pow(Math.cos((s.v === undefined ? 50 : s.v) / 100 * Math.PI / 2), 2) * 100), ok = Math.abs(p0 - tg) <= tol; return { ok: ok, msg: 'Tvoja šípka dáva 0 v ' + p0 + ' % meraní. Cieľ bol ' + tg + ' %.' }; } }; } },
  bh: { day: 25, make: function (d, R) { var tg = [45, 60, 90, 120, 180][d - 1];
    function calc(v) { var b = 2.4 + v * .0056, r = ray(b); return { b: b, r: r, defl: (r.turns + Math.asin(b / 30) - Math.PI) * 57.296 }; }
    return { k: 'Nastav', h: 'Ohni svetlo aspoň o ' + tg + '° tak, aby čiernej diere ešte uniklo', chk: true, html: function (s) { return '<div id="wp"></div><input id="rg" type="range" min="0" max="1000" value="' + (s.v === undefined ? 900 : s.v) + '" aria-label="Ako blízko mieriš">' + say('Čím bližšie mieriš, tým viac sa dráha ohne. O kúsok priveľa a svetlo spadne dnu.'); },
      run: function (s) { var rg = document.getElementById('rg'); if (!rg) return; function u() { var v = +rg.value; s.v = v; var c = calc(v), dd = ''; c.r.pts.forEach(function (p, i) { if (i % 6 === 0) { var X = 200 + p[0] * 10.5, Y = 95 + p[1] * 10.5; if (X > -40 && X < 360 && Y > -40 && Y < 230) dd += (dd ? 'L' : 'M') + X.toFixed(1) + ' ' + Y.toFixed(1); } });
        document.getElementById('wp').innerHTML = panel('<circle cx="200" cy="95" r="10.5" fill="#000" stroke="#FF5CA8" stroke-width="3"/><path d="' + dd + '" stroke="#C8FF3E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>', 'Dráha svetla pri čiernej diere'); } rg.oninput = u; u(); },
      done: function (s, c) { if (!c) return null; var q = calc(s.v === undefined ? 900 : s.v), ok = !q.r.cap && q.defl >= tg; return { ok: ok, msg: q.r.cap ? 'Svetlo spadlo dnu. Hranica je pri 2,6-násobku polomeru horizontu.' : 'Dráha sa ohla o ' + Math.round(q.defl) + '°. ' + (ok ? 'A uniklo.' : 'Treba aspoň ' + tg + '°.') }; } }; } },
  board: { day: 3, make: function (d, R) { var p = genBoard(d, R); if (!p) return null;
    return { k: 'Lúče', h: 'Rozdeľ svetlo presne takto: ' + pct(p.target), chk: true, chkLabel: 'Pusti svetlo', html: function (s) { var st = s.st || [], tr = s.tr || 0; return boardHTML(p, st, s.res, s.over) + '<div class="row" style="margin-top:8px"><div class="sg" style="font-size:14px">' + (s.res ? 'Vyšlo: ' + (pct(s.res.lamps) || 'nič v lampách') : 'Ťukaj na ružové miesta') + '</div><div class="sg" style="font-size:14px">pokus ' + Math.min(3, tr + (s.over ? 0 : 1)) + ' / 3</div></div>' + say('Biela dlaždica je zrkadlo, otočí lúč o roh. Fialová je delič, polovicu pustí rovno a polovicu pošle nabok. Ďalším ťuknutím súčiastku preklopíš.'); },
      act: function (a, v, s) { s.st = s.st || []; s.st[+v] = ((s.st[+v] || 0) + 1) % p.opts.length; s.res = null; },
      done: function (s, c) { if (!c) return null; s.res = bSim(p, s.st || []); s.tr = (s.tr || 0) + 1; if (bMatch(p.target, s.res) > .995) { s.over = true; return { ok: true, part: s.tr === 1 ? 1 : .7, msg: 'Sedí na ' + s.tr + '. pokus.' }; } if (s.tr >= 3) { s.over = true; return { ok: false, msg: 'Tri pokusy sú preč. Cieľ bol ' + pct(p.target) + '.' }; } return null; } }; } }
};
function avail() { return Object.keys(TASK).filter(function (k) { return seen(TASK[k].day); }); }
function makeTask(type, d, R) { d = Math.max(1, Math.min(5, d)); var t = TASK[type].make(d, R); if (t) { t.type = type; t.d = d; } return t; }
function level() { return 1 + Math.floor(Math.sqrt((S.xp || 0) / 40)); }
function patt(B, seed) { var a = [[B - 1, B - 1, B, B, B + 1], [B + 1, B, B, B - 1, B - 1], [B, B - 1, B + 1, B - 1, B + 1]][seed % 3]; return { name: ['od ľahkej po ťažkú', 'od ťažkej po ľahkú', 'na preskáčku'][seed % 3], d: a.map(function (x) { return Math.max(1, Math.min(5, x)); }) }; }
function buildDaily() { var seed = dnum(new Date()), R = rng(seed * 7919 + 13), B = Math.min(4, level()), pt = patt(B, seed), av = avail(), tasks = [], last = '';
  pt.d.forEach(function (d, i) { for (var tr = 0; tr < 12; tr++) { var ty = pick(R, av.filter(function (x) { return x !== last || av.length < 2; })), t = makeTask(ty, d, rng(seed * 31 + i * 101 + tr)); if (t) { tasks.push(t); last = ty; return; } } });
  return { mode: 'daily', name: pt.name, tasks: tasks, i: 0, res: [], s: {}, v: null }; }
function nextInf(ch) { var av = avail(), R = rng(Math.floor(Math.random() * 1e9)); for (var tr = 0; tr < 12; tr++) { var ty = pick(R, av.filter(function (x) { return x !== ch.last || av.length < 2; })), t = makeTask(ty, ch.d, R); if (t) { ch.last = ty; return t; } } return null; }
function viewCh() { var ch = V.ch, t = ch.tasks[ch.i], inf = ch.mode === 'inf', dots = ''; for (var i = 1; i <= 5; i++) dots += '<i class="' + (i <= t.d ? 'on' : '') + '"></i>';
  var fb = ch.v ? '<div class="fb sg pop" style="background:' + (ch.v.ok ? '#C8FF3E' : '#FF5CA8') + '">' + (ch.v.ok ? 'Správne' : 'Vedľa') + '<span>' + ch.v.msg + '</span></div>' : '';
  return '<div class="row" style="margin-top:0"><span class="pill sg" style="background:#C8FF3E;color:#0A0A0F;transform:rotate(-3deg)">' + t.k + '</span><div style="display:flex;align-items:center;gap:10px"><span class="dfc" aria-label="Obťažnosť ' + t.d + ' z 5">' + dots + '</span><button class="x" data-a="home" aria-label="Zavrieť"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div></div>' +
    '<div class="sg" style="font-size:13px;color:#E4DEFF;margin-top:10px;letter-spacing:.06em">' + (inf ? 'NEKONEČNO · ÚLOHA ' + (ch.res.length + 1) + ' · SÉRIA ' + ch.run : 'VÝZVA DŇA · ' + (ch.i + 1) + ' / ' + ch.tasks.length) + '</div>' +
    '<h1 class="sg" style="margin-top:6px;font-size:clamp(24px,7.4vw,30px);line-height:1.05">' + t.h + '</h1><div style="margin-top:12px">' + t.html(ch.s) + '</div>' + fb + '<div style="flex:1;min-height:10px"></div>' +
    (ch.v ? '<button class="cta sg" data-a="chn" style="background:#0A0A0F;color:#C8FF3E">' + (!inf && ch.i === ch.tasks.length - 1 ? 'Výsledok' : 'Ďalšia úloha') + '</button>' : t.chk ? '<button class="cta sg" data-a="chk" style="background:#C8FF3E;color:#0A0A0F">' + (t.chkLabel || 'Skontroluj') + '</button>' : ''); }
function sq(res) { return res.map(function (r) { return r ? '🟩' : '⬛'; }).join(''); }
function viewChs() { var ch = V.ch, n = ch.res.filter(Boolean).length, inf = ch.mode === 'inf';
  return '<div><span class="pill sg" style="background:#0A0A0F;color:#C8FF3E;transform:rotate(-3deg)">' + (inf ? 'Nekonečno' : 'Výzva dňa') + '</span></div><div class="sg" style="font-size:112px;line-height:.85;letter-spacing:-.05em;margin-top:18px">' + n + '/' + ch.res.length + '</div>' +
    '<div style="display:flex;gap:8px;margin-top:16px;flex-wrap:wrap">' + ch.res.map(function (r) { return '<i style="width:38px;height:38px;border-radius:12px;background:' + (r ? '#0A0A0F' : 'transparent') + ';border:3px solid #0A0A0F"></i>'; }).join('') + '</div>' +
    '<p style="margin-top:18px">' + (inf ? 'Najdlhšia séria bez chyby: ' + ch.best + '. ' : 'Dnešná výzva išla ' + ch.name + '. ') + 'Získané body: ' + ch.gain + '. Úroveň ' + level() + '.</p><p style="font-size:15px">' + (inf ? 'Úlohy sa skladajú samy, žiadne dve kolá nie sú rovnaké.' : 'Zajtra je nová. Čím vyššia úroveň, tým ťažšie úlohy dostaneš.') + '</p>' +
    (V.copied ? '<p style="font-size:15px;user-select:all;-webkit-user-select:all;border:2px dashed #0A0A0F;border-radius:16px;padding:10px 12px">' + (V.copied === 'ok' ? 'Skopírované. Vlož to do správy.' : esc(V.copied)) + '</p>' : '') +
    '<div style="flex:1;min-height:14px"></div><button class="cta sg" data-a="chshare" style="background:#0A0A0F;color:#C8FF3E">Skopíruj výsledok</button><button class="tog sg" data-a="chi" style="border-color:#0A0A0F">Nekonečný režim</button><button class="ghostb sg" data-a="home" style="margin-top:4px;color:inherit">Domov</button>'; }
