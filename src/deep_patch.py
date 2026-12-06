import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_data as D
s = open('index.html').read()
def rep(a, b):
    global s
    assert s.count(a) >= 1, a[:70]; s = s.replace(a, b, 1)
inc, tr = set(), {'en': {}, 'de': {}}
def t(x):
    inc.add(x[0]); tr['en'][x[0]] = x[1]; tr['de'][x[0]] = x[2]
    return json.dumps(x[0], ensure_ascii=False).replace('"', "'") if "'" not in x[0] else json.dumps(x[0], ensure_ascii=False)
def q(x):  # js string literal v apostrofoch (aby ho prekladový krok našiel rovnako ako ostatné)
    inc.add(x[0]); tr['en'][x[0]] = x[1]; tr['de'][x[0]] = x[2]
    return "'" + x[0].replace("\\", "\\\\").replace("'", "\\'") + "'"
js = []
for d, cards in D.DAYS.items():
    out = []
    for c in cards:
        if isinstance(c, tuple): out.append('o[%d]' % c[1]); continue
        f = ["c: '%s'" % c['c'], 'k: ' + q(c['k']), 'h: ' + q(c['h'])]
        if 'p' in c: f.append('p: ' + q(c['p']))
        if c.get('big'): f.append('big: 1')
        if c.get('end'): f.append('end: 1')
        if c.get('map'): f.append('map: 1')
        if 'art' in c: f.append("art: function () { return svg(ART2.%s(), '', 'flo'); }" % c['art'])
        if 'o' in c:
            z = ['o: [' + ', '.join(q(x) for x in c['o']) + ']']
            if 'a' in c: z.append('a: %d' % c['a']); z.append('w: [' + ', '.join(q(x) for x in c['w']) + ']')
            else: z.append('r: ' + q(c['r']))
            f.append('qz: { ' + ', '.join(z) + ' }')
        out.append('{ ' + ', '.join(f) + ' }')
    js.append('(function () { var o = DAYS[%d].cards; DAYS[%d].cards = [\n  %s\n]; })();' % (d, d, ',\n  '.join(out)))

import deep_a, deep_b, deep_c
T3 = lambda sk, en, de: (sk, en, de)
RS = [T3('Tip máš. Odpoveď príde o pár kariet.', 'Guess locked in. The answer comes a few cards from now.', 'Tipp gespeichert. Die Antwort kommt in ein paar Karten.'),
      T3('Uvidíme. Zapamätaj si, čo ti napadlo ako prvé.', 'We will see. Remember what came to mind first.', 'Mal sehen. Merk dir, was dir zuerst eingefallen ist.'),
      T3('Zaznamenané. Poďme zistiť, ako je to naozaj.', 'Noted. Let us find out how it really is.', 'Notiert. Finden wir heraus, wie es wirklich ist.')]
PALS = ["{ x: 40, y: 30, acc: 'gl' }", "{ x: 40, y: 30 }", "{ x: 40, y: 30, acc: 'cr' }", "{ x: 40, y: 30, eyes: 'j' }"]
import re as _re
A3 = set(_re.findall(r'^  (d\d+[abhl]): function', open('art3.js', encoding='utf8').read(), _re.M))
def artjs(a, n, key=None):
    if key in A3: return "art: function () { return svg(ART3.%s(), '', 'flo'); }" % key
    if a is None: return "art: function () { return svg(pal(me(%s)), '', 'flo'); }" % PALS[n % len(PALS)]
    if a.startswith('A.'): return "art: function () { return A.%s(); }" % a[2:]
    return "art: function () { return svg(ART2.%s(), '', 'flo'); }" % a
def card(c, k, h, p=None, art=None, extra=''):
    f = ["c: '%s'" % c, 'k: ' + q(k), 'h: ' + q(h)]
    if p is not None: f.append('p: ' + q(p))
    if art: f.append(art)
    if extra: f.append(extra)
    return '{ ' + ', '.join(f) + ' }'
ALL = {}; ALL.update(deep_a.D); ALL.update(deep_b.D); ALL.update(deep_c.D)
for d in sorted(ALL):
    x = ALL[d]; out = ['o[0]']
    out.append(card('k', D.K_TIP, x['tip'][0], extra='qz: { o: [' + ', '.join(q(o) for o in x['tip'][1]) + '], r: ' + q(RS[d % 3]) + ' }'))
    out.append('o[1]')
    for i, w in enumerate(x['why']): out.append(card('v' if i == 0 else 'k', D.K_WHY, w[0], w[1], artjs(w[2], d + i, 'd%d%s' % (d + 1, 'ab'[i]))))
    out.append(card('p', D.K_HOW, x['how'][0], x['how'][1], artjs(x['how'][2], d + 2, 'd%dh' % (d + 1))))
    out.append('o[2]')
    out.append(card('k', D.K_LIFE, x['life'][0], x['life'][1], artjs(x['life'][2], d + 3, 'd%dl' % (d + 1))))
    ck = x['chk']
    out.append(card('v', D.K_CHK, ck[0], extra='qz: { o: [' + ', '.join(q(o) for o in ck[1]) + '], a: %d, w: [' % ck[2] + ', '.join(q(o) for o in ck[3]) + '] }'))
    out.append(card('k', D.K_SUM, x['sum'], extra='p: o[3].p, map: 1'))
    out.append('o[4]')
    js.append('(function () { var o = DAYS[%d].cards; DAYS[%d].cards = [\n  %s\n]; })();' % (d, d, ',\n  '.join(out)))

ART = r"""
var KO = 'stroke="#0A0A0F" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"';
var ART2 = {
  rain: function () { var g = '<path d="M20 60q30-24 60 0t60 0" fill="none" stroke="#0A0A0F" stroke-width="16" stroke-linecap="round"/><path d="M20 60q30-24 60 0t60 0" fill="none" stroke="#4DA3FF" stroke-width="8" stroke-linecap="round"/>'; for (var i = 0; i < 14; i++) g += '<path d="M' + (170 + i % 5 * 26) + ' ' + (30 + Math.floor(i / 5) * 62 + i % 2 * 18) + 'q-9 16 0 22q9-6 0-22z" fill="#C8FF3E" ' + KO + '/>'; return g + '<path d="M20 200h260" stroke="#0A0A0F" stroke-width="5" stroke-linecap="round" opacity=".4"/>'; },
  half: function () { var g = ''; for (var i = 0; i < 12; i++) g += '<circle cx="' + (34 + i % 6 * 46) + '" cy="' + (48 + Math.floor(i / 6) * 46) + '" r="15" fill="#C8FF3E" ' + KO + '/>'; for (var j = 0; j < 3; j++) g += '<circle cx="' + (80 + j * 70) + '" cy="182" r="15" fill="#C8FF3E" ' + KO + '/>'; return g + '<path d="M20 132h260" stroke="#0A0A0F" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>'; },
  click: function () { var g = '<rect x="30" y="40" width="240" height="150" rx="22" fill="#16161F" ' + KO + '/><path d="M50 150h200" stroke="#77778C" stroke-width="4" stroke-linecap="round"/>'; [70, 96, 150, 172, 228].forEach(function (x) { g += '<path d="M' + x + ' 150v-70" stroke="#C8FF3E" stroke-width="7" stroke-linecap="round"/><circle cx="' + x + '" cy="74" r="7" fill="#C8FF3E"/>'; }); return g; },
  noise: function () { var g = '<rect x="92" y="14" width="116" height="212" rx="20" fill="#16161F" ' + KO + '/>'; for (var i = 0; i < 70; i++) g += '<circle cx="' + (104 + i * 37 % 92) + '" cy="' + (30 + i * 53 % 180) + '" r="' + (1.5 + i % 3) + '" fill="#fff" opacity="' + (.25 + i % 4 * .2) + '"/>'; return g; },
  ladder: function () { return [['#FF5A4D', 46, 14, 40], ['#FFD23E', 112, 18, 80], ['#4DA3FF', 182, 23, 124], ['#B18CFF', 254, 28, 168]].map(function (d) { return '<rect x="' + (d[1] - 14) + '" y="' + (214 - d[3]) + '" width="28" height="' + d[3] + '" rx="8" fill="' + d[0] + '" ' + KO + '/><circle cx="' + d[1] + '" cy="' + (196 - d[3]) + '" r="' + d[2] + '" fill="' + d[0] + '" ' + KO + '/>'; }).join(''); },
  stone: function () { var g = '<rect x="150" y="24" width="124" height="190" rx="10" fill="#BFE6FF" ' + KO + '/><path d="M212 24v190M150 119h124" stroke="#0A0A0F" stroke-width="5"/>'; for (var i = 0; i < 6; i++) g += '<circle cx="' + (30 + i % 3 * 38) + '" cy="' + (50 + Math.floor(i / 3) * 40) + '" r="11" fill="#fff" ' + KO + '/>'; return g + '<path d="M40 178l22-14 26 6 10 22-16 18-30-4z" fill="#77778C" ' + KO + '/><path d="M240 150l-14 12 10 10-12 14M240 150l12 16-8 12" fill="none" stroke="#0A0A0F" stroke-width="4" stroke-linecap="round"/>'; },
  metal: function () { return '<rect x="20" y="168" width="260" height="46" rx="12" fill="#B9B9C6" ' + KO + '/><path d="M40 30l56 132M70 30l56 132" stroke="#FF5A4D" stroke-width="9" stroke-linecap="round"/><path d="M196 30l40 132" stroke="#B18CFF" stroke-width="9" stroke-linecap="round"/><circle cx="262" cy="108" r="13" fill="#C8FF3E" ' + KO + '/><path d="M242 150l14-28" stroke="#0A0A0F" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round"/>'; },
  cloud: function () { return '<path d="M60 120q-34 0-34-30t36-30q10-34 50-34t52 30q60-6 62 32t-40 32z" fill="#fff" ' + KO + '/><path d="M90 10v36M130 4v30" stroke="#FFD23E" stroke-width="9" stroke-linecap="round"/><path d="M190 6v212M222 16v202" stroke="#B18CFF" stroke-width="9" stroke-linecap="round"/><path d="M178 204l12 16 12-16M210 204l12 16 12-16" fill="none" stroke="#B18CFF" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'; },
  water: function () { var g = '<path d="M150 14v62M150 104v32M150 164v62" stroke="#0A0A0F" stroke-width="16" stroke-linecap="round"/><path d="M150 14v62M150 104v32M150 164v62" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'; [22, 46, 70].forEach(function (r) { g += '<path d="M' + (60 + r) + ' ' + (120 - r) + 'a' + r + ' ' + r + ' 0 0 1 0 ' + (2 * r) + '" fill="none" stroke="#4DA3FF" stroke-width="6" stroke-linecap="round" transform="translate(-60 0)"/>'; }); [20, 44, 68, 92].forEach(function (r) { g += '<path d="M150 ' + (90 - r) + 'a' + r + ' ' + r + ' 0 0 1 0 ' + (2 * r) + '" fill="none" stroke="#C8FF3E" stroke-width="5" stroke-linecap="round" opacity=".9"/><path d="M150 ' + (150 - r) + 'a' + r + ' ' + r + ' 0 0 1 0 ' + (2 * r) + '" fill="none" stroke="#C8FF3E" stroke-width="5" stroke-linecap="round" opacity=".9"/>'; }); return g; },
  dotwave: function () { return '<path d="M16 120q22-56 44 0t44 0 44 0 44 0" fill="none" stroke="#0A0A0F" stroke-width="15" stroke-linecap="round"/><path d="M16 120q22-56 44 0t44 0 44 0 44 0" fill="none" stroke="#C8FF3E" stroke-width="7" stroke-linecap="round"/><path d="M270 20v200" stroke="#0A0A0F" stroke-width="14" stroke-linecap="round"/><path d="M270 20v200" stroke="#fff" stroke-width="6" stroke-linecap="round"/><circle cx="244" cy="120" r="16" fill="#C8FF3E" ' + KO + '/>'; },
  eye: function () { return '<circle cx="30" cy="120" r="14" fill="#C8FF3E" ' + KO + '/><path d="M50 112q70-70 190-40" fill="none" stroke="#C8FF3E" stroke-width="7" stroke-linecap="round"/><path d="M50 128q70 70 190 40" fill="none" stroke="#C8FF3E" stroke-width="7" stroke-linecap="round" stroke-dasharray="2 14" opacity=".6"/><rect x="118" y="34" width="60" height="40" rx="10" fill="#FF5CA8" ' + KO + '/><circle cx="148" cy="54" r="10" fill="#fff" ' + KO + '/><path d="M250 30v180" stroke="#0A0A0F" stroke-width="14" stroke-linecap="round"/><path d="M250 30v180" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'; },
  film: function () { var g = '<rect x="24" y="20" width="252" height="200" rx="20" fill="#16161F" ' + KO + '/>'; for (var i = 0; i < 90; i++) { var col = i % 5, x = 54 + col * 48 + (i * 7 % 13) - 6, y = 36 + i * 29 % 168; g += '<circle cx="' + x + '" cy="' + y + '" r="3.2" fill="#C8FF3E" opacity="' + (.5 + i % 3 * .25) + '"/>'; } return g; },
  bubble: function () { return '<circle cx="150" cy="120" r="92" fill="#fff" opacity=".12"/><circle cx="150" cy="120" r="92" fill="none" stroke="#0A0A0F" stroke-width="16"/><circle cx="150" cy="120" r="96" fill="none" stroke="#FF5CA8" stroke-width="5"/><circle cx="150" cy="120" r="91" fill="none" stroke="#FFD23E" stroke-width="5"/><circle cx="150" cy="120" r="86" fill="none" stroke="#C8FF3E" stroke-width="5"/><circle cx="150" cy="120" r="81" fill="none" stroke="#4DA3FF" stroke-width="5"/><path d="M98 84q18-30 50-34" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".8"/>'; }
};
"""
VIEW = r"""
function qzKey() { return V.day + ':' + V.card; }
function qzBlock() { if (V.view !== 'story') return false; var c = DAYS[V.day].cards[V.card]; return !!(c && c.qz && (V.qa || {})[qzKey()] === undefined); }
function viewStory() {
  var d = DAYS[V.day], k = d.cards[V.card];
  if (V.card === 0 && V.qa) Object.keys(V.qa).forEach(function (x) { if (x.indexOf(V.day + ':') === 0) delete V.qa[x]; });
  if (!k.qz) return viewStory0();
  var col = C[k.c], z = k.qz, pick = (V.qa || {})[qzKey()], done = pick !== undefined, chk = z.a !== undefined, dark = k.c === 'l' || k.c === 'p';
  var opts = z.o.map(function (t, i) {
    var st = 'border:3px solid currentColor;';
    if (done && chk && i === z.a) st = 'border:3px solid #0A0A0F;background:#C8FF3E;color:#0A0A0F;';
    else if (done && i === pick) st = chk ? 'border:3px solid #0A0A0F;background:#FF5CA8;color:#0A0A0F;' : 'border:3px solid #0A0A0F;background:#fff;color:#0A0A0F;';
    else if (done) st += 'opacity:.45;';
    return '<button class="sg" data-a="qz" data-v="' + i + '" style="display:block;width:100%;text-align:left;border-radius:20px;padding:14px 16px;font-size:17px;line-height:1.2;margin-top:10px;' + st + '">' + t + '</button>';
  }).join('');
  var fb = done ? '<p class="pop" style="font-size:16px">' + (chk ? z.w[pick] : z.r) + '</p>' : '';
  return '<div class="bars" style="color:' + col[1] + '">' + d.cards.map(function (_, i) { return '<i class="' + (i <= V.card ? 'on' : '') + '"></i>'; }).join('') + '</div>' +
    '<div class="row"><span class="pill sg" style="background:' + (dark ? '#0A0A0F' : '#C8FF3E') + ';color:' + (dark ? '#fff' : '#0A0A0F') + ';transform:rotate(-3deg)">' + k.k + '</span><button class="x" data-a="home" aria-label="Zavrieť"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div>' +
    '<h1 class="sg" style="font-size:clamp(26px,7.6vw,32px);line-height:1.05">' + k.h + '</h1><div style="margin-top:8px">' + opts + '</div>' + fb + '<div style="flex:1"></div>' +
    '<div class="nav"><button class="back" data-a="prev" aria-label="Späť"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button>' +
    '<button class="cta sg" data-a="next" style="background:' + (dark ? '#0A0A0F' : '#C8FF3E') + ';color:' + (dark ? '#C8FF3E' : '#0A0A0F') + (done ? '' : ';opacity:.35') + '">Ďalej</button></div>';
}
"""
js.append("DAYS[12].cards[2].art = function () { return svg(ART3.d13w(), '', 'flo'); }; DAYS[23].cards[2].art = function () { return svg(ART3.d24w(), '', 'flo'); }; DAYS[2].cards[3].art = function () { return svg(ART3.d3a(), '', ''); }; DAYS[2].cards[8].art = function () { return svg(ART3.d3l(), '', 'flo'); };")
rep("function viewStory() {", ART + open('art3.js', encoding='utf8').read() + '\n' + '\n'.join(js) + VIEW + "function viewStory0() {")
rep("  else if (a === 'next') { V.w = {};", "  else if (a === 'next' && qzBlock()) { return; }\n  else if (a === 'qz') { var qc = DAYS[V.day].cards[V.card]; V.qa = V.qa || {}; if (!qc.qz || (qc.qz.a !== undefined && V.qa[qzKey()] !== undefined)) return; V.qa[qzKey()] = +v; if (typeof buzz === 'function') buzz(qc.qz.a === undefined || +v === qc.qz.a ? 12 : [20, 40, 20]); }\n  else if (a === 'next') { V.w = {};")
open('index.html', 'w').write(s)
json.dump({'include': sorted(inc), 'en': tr['en'], 'de': tr['de']}, open('tr/deep.json', 'w'), ensure_ascii=False, indent=0)
print('deep ok', len(inc))
