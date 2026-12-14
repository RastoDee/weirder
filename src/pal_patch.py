import re
s = open('index.html').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) >= 1, a[:70]
    s = s.replace(a, b, n) if n else s.replace(a, b)
# 1 postavička
rep("function me(extra) { return Object.assign({ fur: '#FFFFFF', bow: S.bow, acc: '' }, extra); }", r"""function me(extra) { return Object.assign({ fur: '#FFFFFF', bow: S.bow, acc: '' }, extra); }
var GAIN = { 0: ['rays', '{m} svieti.', 'Máte za sebou fotóny. Odteraz má lúče.'], 7: ['cloud', '{m} sa rozmazáva.', 'Po neurčitosti už nemá ostrý okraj. Miesto aj rýchlosť naraz presne nemá nič.'], 9: ['twin', '{m} má dvojča.', 'Máte za sebou previazanie. Odteraz sú dve a vždy sa tvária naopak.'], 14: ['ring', '{m} má antičasticu.', 'Po dni o antihmote okolo nej krúži ružová antičastica. Stretnúť sa nesmú.'], 21: ['arrow', '{m} má šípku.', 'Po qubite ukazuje smer. Šípka určuje šance, nie výsledok.'], 32: ['stars', '{m} má hviezdny prach.', 'Mapa je celá. Prešli ste ju spolu od displeja po okraj vesmíru.'] };
function evo() { var e = ''; Object.keys(GAIN).forEach(function (k) { if (S.done && S.done.indexOf(+k) >= 0) e += GAIN[k][0] + ' '; }); return e; }
function mood() { var L = S.log || {}, t = dnum(new Date()), last = -1; Object.keys(L).forEach(function (k) { if (L[k] > last) last = L[k]; }); return last === t ? 'j' : last >= 0 && t - last >= 2 ? 'z' : 'o'; }
// vlna cez časticu z oboch strán, do strán slabne: častica je zároveň vlna (14. 12. 2026, namiesto chvostíka)
var WAVE = (function () { var r = ''; [[48, -1], [172, 1]].forEach(function (q) { for (var k = 0; k <= 80; k++) { var t = k / 80, a = 20 * Math.exp(-Math.pow(1.3 * t, 2)); r += (k ? 'L' : 'M') + (q[0] + q[1] * t * 60).toFixed(1) + ' ' + (112 - a * Math.sin(2 * Math.PI * t * 2) * q[1]).toFixed(1); } }); return r; })();
function pal(o) {
  o = Object.assign({ x: 0, y: 0, s: 1, eyes: 'o', op: 1, fur: '#FFFFFF', bow: null, acc: '', st: K, full: 0, ev: '' }, o);
  var inv = o.st !== K, col = inv ? K : (o.bow || '#C8FF3E'), hl = inv ? K : '#fff';
  var e = o.eyes === 'o' ? '<circle cx="86" cy="104" r="11" fill="' + o.st + '" stroke="none"/><circle cx="134" cy="104" r="11" fill="' + o.st + '" stroke="none"/><circle cx="90" cy="100" r="4" fill="' + hl + '" stroke="none"/><circle cx="138" cy="100" r="4" fill="' + hl + '" stroke="none"/>'
    : o.eyes === 'j' ? '<path d="M75 108q11-14 22 0M123 108q11-14 22 0" fill="none"/>' : '<path d="M75 104q11 10 22 0M123 104q11 10 22 0" fill="none"/>';
  var m = o.eyes === 'j' ? '<path d="M94 124q16 22 32 0z" fill="' + o.st + '" stroke-width="3"/>' : o.eyes === 'z' ? '<path d="M103 130h14" stroke-width="5"/>' : '<path d="M99 126q11 10 22 0" fill="none" stroke-width="5"/>';
  var a = o.acc === 'gl' ? '<circle cx="86" cy="104" r="19" fill="none" stroke-width="5"/><circle cx="134" cy="104" r="19" fill="none" stroke-width="5"/><path d="M105 104h10" stroke-width="5"/>'
    : o.acc === 'cr' ? '<path d="M82 52l8-26 12 16 8-20 8 20 12-16 8 26z" fill="#FFD23E"/>' : '';
  var x = '', y = '', ev = o.full ? (o.ev || evo()) : '';
  if (ev.indexOf('cloud') >= 0) x += '<circle cx="110" cy="112" r="80" fill="' + col + '" stroke="none" opacity=".2"/><circle cx="110" cy="112" r="95" fill="' + col + '" stroke="none" opacity=".1"/>';
  if (ev.indexOf('rays') >= 0) for (var i = 0; i < 8; i++) { var t = i * Math.PI / 4 + .39; x += '<path d="M' + (110 + 76 * Math.cos(t)).toFixed(0) + ' ' + (112 + 76 * Math.sin(t)).toFixed(0) + 'L' + (110 + 92 * Math.cos(t)).toFixed(0) + ' ' + (112 + 92 * Math.sin(t)).toFixed(0) + '" stroke="#FFD23E" stroke-width="7"/>'; }
  if (ev.indexOf('stars') >= 0) [[30, 44], [190, 34], [196, 170], [22, 176]].forEach(function (p) { x += '<path d="M' + p[0] + ' ' + p[1] + 'l4 9 9 4-9 4-4 9-4-9-9-4 9-4z" fill="#fff" stroke="none"/>'; });
  if (ev.indexOf('ring') >= 0) y += '<ellipse cx="110" cy="112" rx="96" ry="28" fill="none" stroke="#fff" stroke-width="5" transform="rotate(-20 110 112)"/><circle cx="200" cy="80" r="9" fill="#FF5CA8" stroke-width="4"/>';
  if (ev.indexOf('arrow') >= 0) y += '<path d="M110 44V14M110 14l-11 13M110 14l11 13" stroke="#fff" stroke-width="7" fill="none" transform="rotate(30 110 112)"/>';
  if (ev.indexOf('twin') >= 0) y += '<path d="M160 160l22 22" stroke="#fff" stroke-width="4" stroke-dasharray="2 9"/><circle cx="194" cy="194" r="19" fill="#FF5CA8" stroke-width="5"/><circle cx="188" cy="191" r="3.5" fill="' + K + '" stroke="none"/><circle cx="200" cy="191" r="3.5" fill="' + K + '" stroke="none"/>';
  if (o.eyes === 'z') y += '<text x="168" y="56" font-family="Space Grotesk,sans-serif" font-weight="700" font-size="26" fill="#fff" stroke="none">z</text><text x="188" y="38" font-family="Space Grotesk,sans-serif" font-weight="700" font-size="18" fill="#fff" stroke="none">z</text>';
  return '<g transform="translate(' + o.x + ' ' + o.y + ') scale(' + o.s + ')" opacity="' + o.op + '" stroke="' + o.st + '" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">' + x +
    '<path d="' + WAVE + '" fill="none" stroke-width="14"/><path d="' + WAVE + '" fill="none" stroke="' + col + '" stroke-width="6"/>' +
    '<circle cx="110" cy="112" r="64" fill="' + col + '"/><path d="M70 84q10-24 34-28" fill="none" stroke="' + hl + '" stroke-width="7" opacity=".7"/>' +
    '<circle cx="68" cy="126" r="9" fill="#FF8FC3" stroke="none" opacity=".8"/><circle cx="152" cy="126" r="9" fill="#FF8FC3" stroke="none" opacity=".8"/>' + e + m + a + y + '</g>';
}""")
# 2 kde je spoločník, tam častica
PAL = {0, 1, 2, 3, 6, 9, 10, 11, 12, 13, 14, 17, 18, 19, 20, 22, 23}; FULL = {0, 1, 11, 12, 13, 14, 23}  # D10 hracka: 2 macky (6,7) nahradene kompasom
cnt = [-1]
def f(m):
    cnt[0] += 1; i = cnt[0]
    if i not in PAL: return m.group(0)
    return 'pal(me({ full: 1, ' if i in FULL else 'pal(me({ '
s = re.sub(r'cat\(me\(\{ ', f, s); assert cnt[0] == 23, cnt
for a, b in [("'Tvoja mačka'", "'Tvoja častica'"), ("'Mačka s okuliarmi'", "'Častica s okuliarmi'"), ("'Mačka s korunkou'", "'Častica s korunkou'"), ("'Mačka so zavretými očami'", "'Častica so zavretými očami'"), ("'Rozmazaná bežiaca mačka'", "'Rozmazaná letiaca častica'"), ("'Mačka, ktorá ide s tebou'", "'Častica, ktorá ide s tebou'"), ("'Mačka na dvoch miestach naraz'", "'Častica na dvoch miestach naraz'"),
             ("Ide s tebou mačka. Ako sa volá?", "Toto je častica. Ide s tebou celú cestu. Ako sa volá?"), ('placeholder="napr. Kvarka"', 'placeholder="napr. Bodka"'), ("S.name = 'Kvarka'", "S.name = 'Bodka'"), ('aria-label="mašľa ', 'aria-label="farba '), ("width:48px;height:48px;border-radius:16px;border:3px solid #0A0A0F;background:' + b", "width:48px;height:48px;border-radius:99px;border:3px solid #0A0A0F;background:' + b")]:
    rep(a, b, 0)
# 3 otvorenie, zisk, pripomienka
rep("function viewStart() {", r"""var MARK = '<path d="M92 188C118 300 136 344 160 344C200 344 216 222 252 222C288 222 304 344 344 344C368 344 386 300 412 188" fill="none" stroke="#FFFFFF" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/><circle cx="446" cy="340" r="27" fill="#C8FF3E"/>';
function viewSplash() { return '<div data-a="intro" data-v="1" style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px"><svg class="pop" width="150" height="150" viewBox="0 0 512 512" role="img" aria-label="weirder">' + MARK + '</svg><div class="sg pop" style="font-size:54px;letter-spacing:-.03em;animation-delay:.2s">weirder<span style="color:#C8FF3E">.</span></div><div class="sg pop" style="font-size:30px;line-height:1.08;letter-spacing:-.02em;color:#C8FF3E;text-align:center;margin-top:26px;padding:0 6px;animation-delay:.5s">Vesmír je zvláštnejší, než si myslíš.</div><div class="pop" style="font-size:15px;font-weight:700;opacity:.9;margin-top:14px;animation-delay:.8s">weirder = zvláštnejší</div></div>'; }
function viewHook() { var g = ''; for (var i = 0; i < 46; i++) g += '<circle cx="' + (20 + i * 37 % 262) + '" cy="' + (18 + i * 53 % 136) + '" r="' + (3 + i % 4) + '" fill="#C8FF3E" opacity="' + (.35 + i % 5 * .15) + '"/>';
  return '<div style="display:flex;justify-content:space-between;align-items:center"><span class="pill sg" style="background:#FF5CA8;color:#0A0A0F;transform:rotate(-3deg)">Počkaj, čože?</span>' + langRow().replace('justify-content:center;margin-top:14px', 'margin:0') + '</div><h1 class="sg big" style="color:#C8FF3E">Tvoje telo je z hviezd. A ničoho sa v skutočnosti nedotýka.</h1><p>Znie to ako vtip. Je to kvantová fyzika a merania to potvrdzujú. Stačia 2 minúty denne a uvidíš to.</p><div class="art"><svg width="300" height="170" viewBox="0 0 300 170" role="img" aria-label="Svetlo zložené z bodiek" class="flo">' + g + '</svg></div><button class="cta sg" data-a="intro" data-v="2" style="background:#C8FF3E;color:#0A0A0F">Ukáž mi to</button>'; }
function viewGain() { var gn = GAIN[V.gain]; return '<div><span class="pill sg" style="background:#0A0A0F;color:#C8FF3E;transform:rotate(-3deg)">Deň ' + (V.gain + 1) + ' hotový</span></div><h1 class="sg big">' + gn[1].replace('{m}', esc(S.name)) + '</h1><p style="font-weight:600">' + gn[2] + '</p><div class="art"><div style="background:#0A0A0F;border-radius:36px;width:100%;display:flex;justify-content:center;padding:14px 0"><svg class="pop" width="240" height="240" viewBox="-14 -6 248 248" role="img" aria-label="' + esc(S.name) + '">' + pal(me({ full: 1, eyes: 'j' })) + '</svg></div></div><button class="cta sg" data-a="gnext" style="background:#0A0A0F;color:#C8FF3E">Ďalej</button>'; }
function viewAsk() { return '<div><span class="pill sg" style="background:#0A0A0F;color:#C8FF3E;transform:rotate(-3deg)">Zajtra</span></div><h1 class="sg">' + DAYS[1].q + '</h1><p style="font-weight:600">Mám ti dať vedieť, keď sa zastávka otvorí? Najviac jedna správa denne.</p><div class="art"><svg width="200" height="200" viewBox="-14 -6 248 248" aria-hidden="true" class="flo">' + pal(me({ full: 1 })) + '</svg></div><button class="cta sg" data-a="remy" style="background:#0A0A0F;color:#C8FF3E">Áno, pripomeň mi</button><button class="tog sg" data-a="remn" style="border-color:#0A0A0F;color:#0A0A0F">Teraz nie</button>'; }
function viewStart() {""")
rep("v = !S.started ? 'start' : V.view;", "v; if (V.intro === undefined) { try { V.intro = +sessionStorage.getItem('wd-i') || 0; sessionStorage.removeItem('wd-i'); } catch (e) { V.intro = 0; } } v = !S.started ? (V.intro === 2 ? 'start' : V.intro === 1 ? 'hook' : 'splash') : V.view;\n  if (v === 'splash' && !V.spl) { V.spl = 1; setTimeout(function () { if (!S.started && !V.intro) { V.intro = 1; V.enter = true; render(); } }, 3600); }")
rep("var bg = v === 'start' ? '#6B4BFF' : v === 'home'", "var bg = v === 'start' || v === 'splash' ? '#6B4BFF' : v === 'gain' || v === 'ask' ? ['#C8FF3E', '#0A0A0F'] : v === 'hook' || v === 'home'")
rep("(v === 'start' ? viewStart() : v === 'home'", "(v === 'start' ? viewStart() : v === 'splash' ? viewSplash() : v === 'hook' ? viewHook() : v === 'gain' ? viewGain() : v === 'ask' ? viewAsk() : v === 'home'")
rep("if (S.done.indexOf(V.day) < 0) { S.done.push(V.day); S.log = S.log || {}; S.log[V.day] = dnum(new Date()); save(); } V.view = 'home'; } }",
    "var fresh = S.done.indexOf(V.day) < 0; if (fresh) { S.done.push(V.day); S.log = S.log || {}; S.log[V.day] = dnum(new Date()); save(); } if (fresh && GAIN[V.day]) { V.gain = V.day; V.view = 'gain'; V.enter = true; } else V.view = 'home'; } }")
rep("  else if (a === 'all') {", "  else if (a === 'tap7') { var tn = Date.now(); V.tp = (V.tp && tn - V.tl < 1500 ? V.tp : 0) + 1; V.tl = tn; if (V.tp < 7) return; V.tp = 0; S.all = !S.all; save(); }\n  else if (a === 'intro') { V.intro = +v; V.enter = true; }\n  else if (a === 'gnext') { V.view = V.gain === 0 && !S.remAsked && typeof remind === 'function' && typeof CAP !== 'undefined' && CAP.LocalNotifications ? 'ask' : 'home'; V.enter = true; }\n  else if (a === 'remy' || a === 'remn') { S.remAsked = true; S.rem = a === 'remy'; save(); if (S.rem) remind(); V.view = 'home'; }\n  else if (a === 'all') {")
# 4 domov: portrét s náladou
rep("""return '<div class="row" style="margin-top:0"><div><div class="logo sg">kvantová cesta<i>.</i></div>""", """return '<div class="row" style="margin-top:0"><div style="display:flex;align-items:center;gap:8px"><svg width="58" height="58" viewBox="-14 -6 248 248" aria-hidden="true">' + pal(me({ full: 1, eyes: mood() })) + '</svg><div><div class="logo sg" data-a="tap7">kvantová cesta<i>.</i></div>""")
i = s.index("""<svg width="58" height="58" viewBox="-14 -6 248 248\""""); j = s.index("</div></div><div class=\"pill sg\"", i)
s = s[:j] + "</div></div></div><div class=\"pill sg\"" + s[j + len("</div></div><div class=\"pill sg\""):]
# 14. 12. 2026 (Rasto): testerská verzia „weirder. beta“: 7 ťukov na postavičku na domovskej obrazovke otvorí všetkých 33 dní
# a nič iné (S.beta). cursor:pointer: na iPhone (WebKit) inak ťuk na nie-tlačidlo nemusí dôjsť do document. Rastov režim (7 ťukov na nápis weirder., S.all) ostáva, ako je. Pri zapnutí je za nápisom „beta“.
rep("function unlocked(i) { if (location.hash === '#vsetko' || S.all) return true;", "function unlocked(i) { if (location.hash === '#vsetko' || S.all) return true; if (S.beta && i < 33) return true;")
rep(".logo{font-size:22px;letter-spacing:-.02em}", ".logo{font-size:22px;letter-spacing:-.02em}.row > div > svg[aria-hidden],.logo[data-a=\"tap7\"]{cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent}body.beta .logo[data-a=\"tap7\"]::after{content:\" beta\";color:#FF5CA8;font-size:15px}")
rep("function render() {", "function render() { document.body.classList.toggle('beta', !!S.beta);")
rep("var el = ev.target.closest('[data-a]'); if (!el) return;", "var pm = ev.target.closest('.row > div > svg[aria-hidden]'); if (pm && !ev.target.closest('[data-a]')) { var bn = Date.now(); V.bp = (V.bp && bn - V.bl < 1500 ? V.bp : 0) + 1; V.bl = bn; if (V.bp < 7) return; V.bp = 0; S.beta = !S.beta; save(); render(); return; } var el = ev.target.closest('[data-a]'); if (!el) return;")
open('index.html', 'w').write(s)
js = s.split('<script>')[1].split('</script>')[0]; open('/tmp/app.js', 'w').write(js); print('pal ok')
