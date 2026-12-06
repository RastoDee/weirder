import re
s = open('index.base.html').read()
def cut(a, b, new, incl_b=False):
    global s
    i = s.index(a); j = s.index(b, i)
    s = s[:i] + new + s[j + (len(b) if incl_b else 0):]
# 1 css
s = s.replace('@keyframes pop{', '''.pn{background:#0A0A0F;border-radius:24px;padding:10px;color:#fff}.pn svg{width:100%;height:auto;display:block;max-height:30dvh}
.say{font-size:16px;line-height:1.38;min-height:66px;margin-top:10px}
.ops{display:grid;gap:8px;margin-top:8px}.ops button{min-height:50px;border-radius:16px;border:3px solid #fff;font-size:14px;padding:4px 6px;line-height:1.1}
.ops button[aria-pressed=true]{background:#fff;color:#0A0A0F}
.two{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.bar{display:grid;grid-template-columns:86px 1fr 52px;gap:8px;align-items:center;font-size:14px;margin-top:6px}.bar div{height:16px;border-radius:9px;background:rgba(10,10,15,.45);overflow:hidden}.bar i{display:block;height:100%;border-radius:9px;transition:width .3s}.bar b{text-align:right}
.ghostb{display:block;width:100%;min-height:52px;margin-top:22px;font-size:15px;color:#B9B9C6;text-decoration:underline}
.wk{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:#C8FF3E;margin:22px 0 0}
@keyframes toX{to{transform:translateX(var(--tx))}}@keyframes gone{to{opacity:0}}@keyframes show{to{opacity:1}}
@keyframes spin{to{transform:rotate(450deg)}}@keyframes vib{from{transform:scaleY(1)}to{transform:scaleY(-1)}}@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(.8)}}
@keyframes pop{''', 1)
# 2 mapa
cut('var STARS = ', '// ---------- dni', '''function starPos(i) { var a = i * 2.39996, r = 20 + 132 * Math.sqrt((i + .5) / 34); return [175 + r * Math.cos(a) * 1.12, 160 + r * Math.sin(a)]; }
function map(lit, fresh) {
  var s = '', isLit = function (i) { return fresh >= 0 ? i < lit : S.done.indexOf(i) >= 0; }, lab = fresh >= 0 ? fresh : Math.max.apply(null, S.done.filter(function (d) { return d < 33; }).concat([-1]));
  DAYS.forEach(function (d, i) { if (i > 32 || !isLit(i)) return; (d.links || []).forEach(function (l) { if (isLit(l - 1)) { var a = starPos(i), b = starPos(l - 1); s += '<path d="M' + a[0].toFixed(1) + ' ' + a[1].toFixed(1) + 'L' + b[0].toFixed(1) + ' ' + b[1].toFixed(1) + '" stroke="#C8FF3E" stroke-width="' + (i === fresh ? 3.5 : 2) + '" stroke-linecap="round" opacity="' + (i === fresh ? 1 : .45) + '"/>'; } }); });
  for (var i = 0; i < 33; i++) { var p = starPos(i);
    if (isLit(i)) s += '<g' + (i === fresh ? ' class="pop" style="transform-origin:' + p[0].toFixed(0) + 'px ' + p[1].toFixed(0) + 'px"' : '') + '><circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + (i === lab ? 12 : 8) + '" fill="#C8FF3E"/></g>';
    else s += '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="3.5" fill="#77778C" style="animation:tw ' + (2 + i % 3) + 's ease-in-out infinite"/>'; }
  if (lab >= 0) { var q = starPos(lab), tx = Math.min(280, Math.max(70, q[0])); s += '<rect x="' + (tx - 66) + '" y="' + (q[1] > 250 ? q[1] - 42 : q[1] + 18) + '" width="132" height="24" rx="12" fill="#0A0A0F" opacity=".85"/><text x="' + tx + '" y="' + (q[1] > 250 ? q[1] - 25 : q[1] + 35) + '" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="15" fill="#fff">' + DAYS[lab].star + '</text>'; }
  return '<svg role="img" aria-label="Mapa spojení" viewBox="0 0 350 320" width="350" height="320" fill="none">' + s + '</svg>';
}
''')
s = s.replace("{ c: 'k', k: 'Spojenie', h: 'Prvá hviezda na tvojej mape', p: 'Fotón. Všetko, čo príde ďalej, sa na ňu napojí: Slnko, farby, mačka v krabici aj čierne diery.', map: 1 }", "{ c: 'k', k: 'Spojenie', h: 'Prvá hviezda na tvojej mape', p: 'Fotón. Všetko, čo príde ďalej, sa na ňu napojí: Slnko, farby, mačka v krabici aj čierne diery.', map: true }")
# 3 hračky a dni
s = s.replace('// ---------- obrazovky', open('widgets.js').read() + '\n' + open('art.js').read() + '\n' + open('days.js').read() + '\n// ---------- obrazovky', 1)
# 4 odomykanie
cut('function unlocked(i) {', '\n', '''function unlocked(i) { if (location.hash === '#vsetko' || S.all) return true; if (i === 0) return true; if (i === 33) return S.done.filter(function (d) { return d < 33; }).length >= 33; if (S.done.indexOf(i - 1) < 0) return false; return S.day0 !== null && dnum(new Date()) - S.day0 >= i; }''')
# 5 domov
cut('function viewHome() {', 'function viewStory() {', '''var WEEKS = ['Týždeň 1 · Svetlo a prvé čudá', 'Týždeň 2 · Pravidlá, čo znejú ako podvod', 'Týždeň 3 · Prázdno, antihmota a tvoj mobil', 'Týždeň 4 · Kvantové stroje, čas a hviezdy', 'Týždeň 5 · Okraj mapy'];
function viewHome() {
  var lit = S.done.filter(function (d) { return d < 33; }).length, next = -1; for (var i = 0; i < DAYS.length; i++) if (S.done.indexOf(i) < 0) { next = i; break; }
  var list = DAYS.map(function (d, i) {
    var dn = S.done.indexOf(i) >= 0, un = unlocked(i), cur = i === next && un, sec = !!d.secret;
    var bg = dn ? '#16161F' : cur ? (sec ? '#D4AF6A' : '#C8FF3E') : 'transparent', fg = cur ? '#0A0A0F' : '#fff';
    return (i % 7 === 0 && i < 33 ? '<div class="wk sg">' + WEEKS[i / 7] + '</div>' : sec ? '<div class="wk sg" style="color:#D4AF6A">Za mapou</div>' : '') +
      '<button class="day" id="d' + i + '" data-a="day" data-v="' + i + '" ' + (un ? '' : 'disabled') + ' style="background:' + bg + ';color:' + fg + ';' + (!dn && !cur ? 'border:3px dashed #55556A;color:#B9B9C6' : '') + '"><span class="n sg">' + (sec ? '+1' : i + 1) + '</span><span class="sg" style="font-size:18px;line-height:1.1">' + (un || dn ? d.q : sec ? 'Tajná zastávka' : 'Zamknuté') + '<small>' + (dn ? 'hotovo · ' + d.star : cur ? 'dnešná zastávka · 2 minúty' : un ? 'otvorené' : sec ? 'otvorí sa po 33 dňoch' : (S.done.indexOf(i - 1) >= 0 ? 'otvorí sa zajtra' : 'najprv deň ' + i)) + '</small></span></button>';
  }).join('');
  return '<div class="row" style="margin-top:0"><div><div class="logo sg">kvantová cesta<i>.</i></div><div style="font-size:13px;font-weight:600;color:#B9B9C6">ty a ' + esc(S.name) + '</div></div><div class="pill sg" style="background:#FF5CA8;color:#0A0A0F;transform:rotate(3deg);font-size:14px">' + lit + ' / 33</div></div>' +
    '<div style="display:flex;justify-content:center;margin:6px 0 0">' + map(0, -1).replace('width="350" height="320"', 'style="width:100%;max-width:350px;height:auto;max-height:34dvh"') + '</div>' + (next >= 0 && unlocked(next) ? '<button class="cta sg" data-a="day" data-v="' + next + '" style="background:' + (DAYS[next].secret ? '#D4AF6A' : '#C8FF3E') + ';color:#0A0A0F;margin-top:8px">' + (DAYS[next].secret ? 'Otvoriť tajnú zastávku' : 'Pokračovať: deň ' + (next + 1)) + '</button>' : next >= 0 ? '<div class="sg" style="text-align:center;font-size:16px;color:#B9B9C6;margin-top:10px">Na dnes hotovo. Ďalšia zastávka zajtra.</div>' : '<div class="sg" style="text-align:center;font-size:16px;color:#C8FF3E;margin-top:10px">Celá cesta je za tebou.</div>') + list + '<button class="ghostb sg" data-a="all" aria-pressed="' + !!S.all + '">' + (S.all ? 'Všetky dni sú otvorené · zamknúť späť' : 'Otvoriť všetky dni naraz (na skúšanie)') + '</button>';
}
''')
# 6 príbeh
s = s.replace("var body = k.w ? (k.w === 'dim' ? wDim() : k.w === 'photo' ? wPhoto() : wSlit()) : k.map ? '<div class=\"art\">' + map(k.map, k.map - 1) + '</div>'",
              "var body = k.w ? (W[k.w] ? W[k.w].html(V.w) : k.w === 'dim' ? wDim() : k.w === 'photo' ? wPhoto() : wSlit()) : k.map ? '<div class=\"art\">' + map(V.day + 1, V.day) + '</div>'")
s = s.replace("if (w === 'dim') runDim(); if (w === 'slit') drawSlit(); }", "if (w === 'dim') runDim(); if (w === 'slit') drawSlit(); if (W[w] && W[w].run) W[w].run(V.w); }")
s = s.replace("if (v === 'story') { var w =", "if (v === 'home' && V.focus !== undefined) { var fe = document.getElementById('d' + V.focus); V.focus = undefined; if (fe) { fe.scrollIntoView({ block: 'center' }); return; } }\n  if (v === 'story') { var w =")
s = s.replace("window.scrollTo(0, 0);\n}", "window.scrollTo(0, 0);\n}", 1)
# poradie: scrollTo pred focusom
s = s.replace("  if (v === 'home' && V.focus !== undefined)", "  window.scrollTo(0, 0);\n  if (v === 'home' && V.focus !== undefined)", 1)
i = s.index("if (W[w] && W[w].run) W[w].run(V.w); }"); j = s.index("window.scrollTo(0, 0);", i); s = s[:j] + s[j + len("window.scrollTo(0, 0);"):]
# 7 kliky
s = s.replace("else if (a === 'home') V.view = 'home';", "else if (a.indexOf('w:') === 0) { var cw = W[DAYS[V.day].cards[V.card].w]; if (cw && cw.act) cw.act(a.slice(2), v, V.w); }\n  else if (a === 'home') { V.view = 'home'; V.focus = V.day; }")
s = s.replace("else if (a === 'home') {", "else if (a === 'all') { S.all = !S.all; save(); }\n  else if (a === 'home') {")
s = s.replace("else if (a === 'prev') V.card = Math.max(0, V.card - 1);", "else if (a === 'prev') { V.card = Math.max(0, V.card - 1); V.w = {}; }")
s = s.replace("if (V.card < DAYS[V.day].cards.length - 1) V.card++; else {", "V.w = {}; if (V.card < DAYS[V.day].cards.length - 1) V.card++; else { V.focus = V.day + 1;")
# farba tajnej zastávky
s = s.replace("'<h1 class=\"sg' + (k.big ? ' big' : '') + '\">'", "'<h1 class=\"sg' + (k.big ? ' big' : '') + '\"' + (d.secret ? ' style=\"color:#D4AF6A\"' : '') + '>'")
s = s.replace("33 dní. Každý deň jedna vec, ktorá ti zmení pohľad na svet.", "33 dní. Každý deň jedna vec, ktorá ti zmení pohľad na svet.")

def rep(a, c, cnt=1):
    global s
    assert a in s, a[:60]
    s = s.replace(a, c, cnt)
# --- séria dní
rep("if (S.done.indexOf(V.day) < 0) { S.done.push(V.day); save(); }", "if (S.done.indexOf(V.day) < 0) { S.done.push(V.day); S.log = S.log || {}; S.log[V.day] = dnum(new Date()); save(); }")
rep("// ---------- obrazovky", """function streak() { var L = S.log || {}, set = {}, t = dnum(new Date()), n = 0; Object.keys(L).forEach(function (k) { set[L[k]] = 1; }); if (!set[t] && !set[t - 1]) return 0; for (var d = set[t] ? t : t - 1; set[d]; d--) n++; return n; }
function share(d, n) { return d.cards[1].h + '. ' + d.cards[1].p.split('. ')[0].replace(/<[^>]+>/g, '') + '. (kvantová cesta, deň ' + n + ')'; }
function viewPlay() {
  var list = DAYS.map(function (d, i) { return S.done.indexOf(i) >= 0 && d.cards[2] && d.cards[2].w ? '<button class="day" data-a="toy" data-v="' + i + '" style="background:#16161F;color:#fff;min-height:64px;padding:10px 18px"><span class="n sg" style="font-size:26px;color:#C8FF3E">' + (i + 1) + '</span><span class="sg" style="font-size:17px;line-height:1.1">' + d.cards[2].h + '</span></button>' : ''; }).join('');
  return '<div class="row" style="margin-top:0"><span class="pill sg" style="background:#C8FF3E;color:#0A0A0F;transform:rotate(-3deg)">Ihrisko</span><button class="x" data-a="home" aria-label="Späť"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div><h1 class="sg">Hraj sa, ako dlho chceš</h1><p style="font-size:16px;color:#E4E4EC">Všetky hračky zo zastávok, ktoré máš za sebou. Bez textu okolo.</p>' + list;
}
// ---------- obrazovky""")
rep("""<div style="font-size:13px;font-weight:600;color:#B9B9C6">ty a ' + esc(S.name) + '</div></div><div class="pill sg" style="background:#FF5CA8;color:#0A0A0F;transform:rotate(3deg);font-size:14px">' + lit + ' / 33</div></div>' +""",
    """<div style="font-size:13px;font-weight:600;color:#B9B9C6">ty a ' + esc(S.name) + (streak() > 1 ? ' · ' + streak() + (streak() < 5 ? ' dni' : ' dní') + ' v kuse' : '') + '</div></div><div class="pill sg" style="background:#FF5CA8;color:#0A0A0F;transform:rotate(3deg);font-size:14px">' + lit + ' / 33</div></div>' +""")
# --- ihrisko: tlačidlo na domove
rep("""'<div class="sg" style="text-align:center;font-size:16px;color:#C8FF3E;margin-top:10px">Celá cesta je za tebou.</div>') +""",
    """'<div class="sg" style="text-align:center;font-size:16px;color:#C8FF3E;margin-top:10px">Celá cesta je za tebou.</div>') + (S.done.length ? '<button class="tog sg" data-a="play" style="margin-top:10px">Ihrisko · ' + S.done.filter(function (i) { return DAYS[i].cards[2] && DAYS[i].cards[2].w; }).length + (S.done.length === 1 ? ' hračka' : S.done.length < 5 ? ' hračky' : ' hračiek') + '</button>' : '') +""")
# --- príbeh: sólo režim, zdieľanie
rep("""return '<div class="bars" style="color:' + col[1] + '">'""", """var solo = V.solo, shareBtn = k.end && !d.secret && !solo ? (V.copied && V.copied !== 'ok' ? '<p style="font-size:15px;user-select:all;-webkit-user-select:all;border:2px dashed currentColor;border-radius:16px;padding:10px 12px">' + esc(V.copied) + '</p>' : '<button class="ghostb sg" data-a="share" style="margin-top:6px;color:inherit">' + (V.copied === 'ok' ? 'Skopírované. Vlož to do správy.' : 'Skopíruj dnešný fakt a pošli ho ďalej') + '</button>') : '';
  return '<div class="bars" style="color:' + col[1] + (solo ? ';visibility:hidden' : '') + '">'""")
rep("""'<div class="nav">' + '<button class="back" data-a="prev" aria-label="Späť" ' + (V.card === 0 ? 'style="visibility:hidden"' : '') + '>""", """shareBtn + '<div class="nav"' + (solo ? ' style="grid-template-columns:1fr"' : '') + '>' + '<button class="back" data-a="prev" aria-label="Späť" ' + (solo ? 'style="display:none"' : V.card === 0 ? 'style="visibility:hidden"' : '') + '>""")
rep("""(last ? 'Hotovo na dnes' : k.w ? 'Mám to, ďalej' : 'Ďalej')""", """(solo ? 'Späť na ihrisko' : last ? 'Hotovo na dnes' : k.w ? 'Mám to, ďalej' : 'Ďalej')""")
# --- render
rep("""var bg = v === 'start' ? '#6B4BFF' : v === 'home' ? '#0A0A0F' : C[DAYS[V.day].cards[V.card].c];""", """var bg = v === 'start' ? '#6B4BFF' : v === 'home' || v === 'play' ? '#0A0A0F' : C[DAYS[V.day].cards[V.card].c];""")
rep("""app.innerHTML = '<main>' + (v === 'start' ? viewStart() : v === 'home' ? viewHome() : viewStory()) + '</main>';""", """app.innerHTML = '<main' + (V.enter ? ' class="enter"' : '') + '>' + (v === 'start' ? viewStart() : v === 'home' ? viewHome() : v === 'play' ? viewPlay() : viewStory()) + '</main>'; V.enter = false;""")
# --- kliky
rep("""if (a === 'bow') { S.bow = v; save(); }""", """if (a.indexOf('w:') !== 0 && a !== 'bow' && a !== 'share' && a !== 'fire' && a !== 'pc' && a !== 'pm' && a !== 'watch' && a !== 'all') V.enter = true;
  if (a.indexOf('w:') === 0 || a === 'fire') { try { if (navigator.vibrate) navigator.vibrate(8); } catch (e) {} }
  if (a === 'bow') { S.bow = v; save(); }
  else if (a === 'play') { V.view = 'play'; V.solo = false; }
  else if (a === 'toy') { V.view = 'story'; V.day = +v; V.card = 2; V.w = {}; V.solo = true; }
  else if (a === 'share') { var stx = share(DAYS[V.day], V.day + 1); try { navigator.clipboard.writeText(stx).then(function () { V.copied = 'ok'; render(); }, function () { V.copied = stx; render(); }); } catch (e) { V.copied = stx; render(); } return; }
  else if (V.solo && (a === 'next' || a === 'home')) { V.view = 'play'; V.solo = false; V.w = {}; }""")
rep("""else if (a === 'day') { V.view = 'story'; V.day = +v; V.card = 0; V.w = {}; }""", """else if (a === 'day') { V.view = 'story'; V.day = +v; V.card = 0; V.w = {}; V.solo = false; V.copied = ''; }""")
rep("@keyframes pop{", "@keyframes rise{from{transform:translateY(16px);opacity:0}to{transform:none;opacity:1}}\nmain.enter>*{animation:rise .34s ease-out both}main.enter>*:nth-child(2){animation-delay:.04s}main.enter>*:nth-child(3){animation-delay:.08s}main.enter>*:nth-child(4){animation-delay:.12s}main.enter>*:nth-child(n+5){animation-delay:.16s}\n@keyframes pop{")

# ===== výzvy =====
rep("// ---------- obrazovky", open('gen.build.js').read() + "\n// ---------- obrazovky")
rep("@keyframes rise{", """.bd{position:relative;width:100%;aspect-ratio:5/4;background:#0A0A0F;border-radius:24px;overflow:hidden}
.bd>i{position:absolute;background:#C8FF3E;border-radius:4px;box-shadow:0 0 12px 1px #C8FF3E;animation:show .2s both;opacity:0}
.bg{position:absolute;inset:0;display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(4,1fr)}.bg>div{display:flex;align-items:center;justify-content:center}
.tl{width:66%;aspect-ratio:1;border-radius:12px;display:flex;align-items:center;justify-content:center;position:relative}.dotc{width:6px;height:6px;border-radius:9px;background:#2B2B38}
.ordl{display:flex;flex-direction:column;gap:8px;margin-top:10px}.ordl button{display:flex;align-items:center;gap:12px;min-height:52px;border-radius:18px;border:3px solid #fff;padding:6px 14px;font-size:16px;text-align:left;line-height:1.1}
.ordl button span{flex:none;width:30px;height:30px;border-radius:99px;border:2px solid currentColor;display:flex;align-items:center;justify-content:center;font-size:15px}.ordl button span:empty{display:none}
.ordl button[aria-pressed=true]{background:#fff;color:#0A0A0F}
.fb{border-radius:22px;padding:14px 16px;color:#0A0A0F;font-size:22px;margin-top:12px}.fb span{display:block;font-family:Inter,system-ui,sans-serif;font-weight:600;font-size:15px;line-height:1.35;margin-top:4px}
.dfc{display:flex;gap:4px}.dfc i{width:9px;height:9px;border-radius:9px;border:2px solid currentColor;opacity:.6}.dfc i.on{background:currentColor;opacity:1}
@keyframes rise{""")
# domov: karta výzvy
rep("""(S.done.length ? '<button class="tog sg" data-a="play\"""", """(avail().length >= 2 && (S.done.length >= 3 || S.all) ? (function () { var td = S.daily && S.daily.d === dnum(new Date()); return '<button class="day" data-a="chd" style="background:#FF5CA8;color:#0A0A0F;margin-top:12px"><span class="n sg" style="width:auto;font-size:30px">' + (td ? S.daily.res.filter(Boolean).length + '/' + S.daily.res.length : '5') + '</span><span class="sg" style="font-size:18px;line-height:1.1">Výzva dňa<small>' + (td ? 'dnes hotovo · zajtra nová' : 'úlohy, ktoré sa skladajú samy · úroveň ' + level()) + '</small></span></button><button class="tog sg" data-a="chi" style="margin-top:8px">Nekonečný režim</button>'; })() : '') + (S.done.length ? '<button class="tog sg" data-a="play\"""")
rep("""var bg = v === 'start' ? '#6B4BFF' : v === 'home' || v === 'play' ? '#0A0A0F' : C[DAYS[V.day].cards[V.card].c];""", """var bg = v === 'start' ? '#6B4BFF' : v === 'home' || v === 'play' ? '#0A0A0F' : v === 'ch' ? C.v : v === 'chs' ? C.l : C[DAYS[V.day].cards[V.card].c];""")
rep("""app.style.background = v === 'story' ? bg[0] : bg; app.style.color = v === 'story' ? bg[1] : '#fff';""", """var arr = typeof bg !== 'string'; app.style.background = arr ? bg[0] : bg; app.style.color = arr ? bg[1] : '#fff';""")
rep("""v === 'play' ? viewPlay() : viewStory()) + '</main>'; V.enter = false;""", """v === 'play' ? viewPlay() : v === 'ch' ? viewCh() : v === 'chs' ? viewChs() : viewStory()) + '</main>'; V.enter = false;
  if (v === 'ch') { var ct = V.ch.tasks[V.ch.i]; if (ct.run) ct.run(V.ch.s); return; }""")
rep("""  if (a === 'bow') { S.bow = v; save(); }
  else if (a === 'play')""", """  if (a.indexOf('t:') === 0 || a === 'chk') { V.enter = false; var ch = V.ch, tk = ch.tasks[ch.i]; if (ch.v) return; if (a !== 'chk' && tk.act) tk.act(a.slice(2), v, ch.s); var vd = tk.done(ch.s, a === 'chk'); if (vd) { ch.v = vd; ch.res.push(vd.ok ? 1 : 0); if (vd.ok) { var gn = Math.round(tk.d * 10 * (vd.part || 1)); ch.gain += gn; S.xp = (S.xp || 0) + gn; } if (ch.mode === 'inf') { ch.run = vd.ok ? ch.run + 1 : 0; ch.best = Math.max(ch.best, ch.run); ch.d = Math.max(1, Math.min(5, ch.d + (vd.ok ? 1 : -1))); } save(); try { if (navigator.vibrate) navigator.vibrate(vd.ok ? 12 : [20, 40, 20]); } catch (e) {} } return render(); }
  if (a === 'chd') { var tdn = dnum(new Date()); if (S.daily && S.daily.d === tdn) { V.ch = { mode: 'daily', res: S.daily.res, gain: S.daily.gain, name: S.daily.name }; V.view = 'chs'; } else { V.ch = buildDaily(); V.ch.gain = 0; V.view = V.ch.tasks.length ? 'ch' : 'home'; } V.copied = ''; return render(); }
  if (a === 'chi') { V.ch = { mode: 'inf', tasks: [], i: 0, res: [], s: {}, v: null, d: Math.min(3, level()), run: 0, best: 0, gain: 0, last: '' }; var ft = nextInf(V.ch); if (ft) { V.ch.tasks = [ft]; V.view = 'ch'; } V.copied = ''; return render(); }
  if (a === 'chn') { var c2 = V.ch; c2.v = null; c2.s = {}; if (c2.mode === 'inf') { var nt = nextInf(c2); if (nt) c2.tasks = [nt]; else V.view = 'chs'; } else if (c2.i < c2.tasks.length - 1) c2.i++; else { S.daily = { d: dnum(new Date()), res: c2.res, gain: c2.gain, name: c2.name }; S.log = S.log || {}; S.log['c' + S.daily.d] = S.daily.d; save(); V.view = 'chs'; } return render(); }
  if (a === 'chshare') { var c3 = V.ch, stx2 = 'kvantová cesta · ' + (c3.mode === 'inf' ? 'nekonečno' : 'výzva dňa') + ' ' + c3.res.filter(Boolean).length + '/' + c3.res.length + ' ' + sq(c3.res); try { navigator.clipboard.writeText(stx2).then(function () { V.copied = 'ok'; render(); }, function () { V.copied = stx2; render(); }); } catch (e) { V.copied = stx2; render(); } return; }
  if (a === 'home' && V.view === 'ch' && V.ch.mode === 'inf' && V.ch.res.length) { V.view = 'chs'; V.copied = ''; return render(); }
  if (a === 'bow') { S.bow = v; save(); }
  else if (a === 'play')""")
open('index.html', 'w').write(s)
js = s.split('<script>')[1].split('</script>')[0]
open('/tmp/app.js', 'w').write(js)
print('ok', len(s))
