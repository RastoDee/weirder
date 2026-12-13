import re, json, os, sys
from i18n_extract import scan, DIA
import i18n_units as U
U.INCLUDE |= {'napr. Kvarka', 'napr. Bodka', 'Bodka', 'farba', 'Zajtra', '{m} svieti.', 'weirder', 'Jas', 'Zmeraj 20×', 'Farba = sila'}
STORE = os.environ.get('STORE') == '1'
if os.path.exists('tr/deep.json'): U.INCLUDE |= set(json.load(open('tr/deep.json'))['include'])
for _f in ('tr/ihrisko.json', 'tr/v8.json', 'tr/pomalsie.json'):
    if os.path.exists(_f): U.INCLUDE |= set(json.load(open(_f))['include'])
html = open('index.html').read()
pre, rest = html.split('<script>', 1); js, post = rest.split('</script>', 1)

def rep(a, b, cnt=1):
    global js
    assert js.count(a) >= 1, a[:60]
    js = js.replace(a, b) if cnt == 0 else js.replace(a, b, cnt)
# --- úpravy zdroja pred prekladom
rep("toLocaleString('sk')", "toLocaleString(LANG)")
rep("b.toFixed(1).replace('.', ',')", "DEC(b.toFixed(1))")
rep("c[0].toLowerCase()", "(LANG === 'de' ? c[0] : c[0].toLowerCase())")
rep("""    '<button class="cta sg" data-a="start" style="background:#C8FF3E;color:#0A0A0F;margin-top:18px">Začať cestu</button>';""",
    """    '<button class="cta sg" data-a="start" style="background:#C8FF3E;color:#0A0A0F;margin-top:18px">Začať cestu</button>' + langRow();""")
tail = """(S.all ? 'Všetky dni sú otvorené · zamknúť späť' : 'Otvoriť všetky dni naraz (na skúšanie)') + '</button>';"""
i = js.index(tail); j = js.rfind("'<button", 0, i)
if STORE:
    js = js[:j] + "langRow() + resetBtn();" + js[i + len(tail):]
else:
    js = js[:i] + tail[:-1] + " + langRow() + resetBtn();" + js[i + len(tail):]
rep("  else if (a === 'all') {", "  else if (a === 'reset') { try { localStorage.removeItem(KEY); } catch (e) {} var go = function () { location.reload(); }; try { if (typeof CAP !== 'undefined' && CAP.LocalNotifications) CAP.LocalNotifications.cancel({ notifications: [{ id: 1 }, { id: 2 }] }).catch(function () {}); if (typeof CAP !== 'undefined' && CAP.Preferences) { CAP.Preferences.remove({ key: KEY }).then(go, go); setTimeout(go, 800); return; } } catch (e) {} go(); return; }\n  else if (a === 'lang') { try { localStorage.setItem('weirder-lang', v); } catch (e) {} try { sessionStorage.setItem('wd-i', V.intro || 0); } catch (e) {} try { location.hash = v; } catch (e) {} location.reload(); return; }\n  else if (a === 'all') {")
rep("function viewStart() {", """function resetBtn() { return S.all ? '<button class="tog sg" data-a="reset" style="margin-top:10px;opacity:.7">Reset</button>' : ''; }
function langRow() { return '<div style="display:flex;gap:8px;justify-content:center;margin-top:14px">' + ['sk', 'en', 'de'].map(function (l) { return '<button data-a="lang" data-v="' + l + '" aria-pressed="' + (LANG === l) + '" class="sg" style="min-width:56px;height:40px;border-radius:99px;border:2px solid currentColor;font-size:13px;' + (LANG === l ? 'background:#C8FF3E;color:#0A0A0F;border-color:#C8FF3E' : 'opacity:.75') + '">' + l.toUpperCase() + '</button>'; }).join('') + '</div>'; }
function viewStart() {""")

# --- preklady
v1 = json.load(open('units_v1.json'))
TR = {'en': {}, 'de': {}, 'sk': {}}
for lang in ('en', 'de'):
    for f in (lang + '1.tsv', lang + '2.tsv'):
        for line in open('tr/' + f, encoding='utf-8').read().split('\n'):
            if not line.strip(): continue
            k, t = line.split('\t', 1); TR[lang][v1[int(k)]] = t
OV = json.load(open('tr/overrides.json'))
if os.path.exists('tr/deep.json'):
    DP = json.load(open('tr/deep.json'))
    for lang in ('en', 'de'): OV[lang].update(DP[lang])
for _f in ('tr/ihrisko.json', 'tr/v8.json', 'tr/pomalsie.json'):
    if os.path.exists(_f):
        IP = json.load(open(_f))
        for lang in ('en', 'de'): OV[lang].update(IP[lang])
for lang in OV:
    for k, t in OV[lang].items(): TR[lang][k] = t
# SEL first: the fix files read /tmp/sel.json through fix/_k.py (a fresh machine has none yet)
lits, units = U.collect(js); SEL = set(units)
json.dump(sorted(SEL), open('/tmp/sel.json', 'w'), ensure_ascii=False, indent=0)
FIXK = []
import glob, importlib.util
for fp in sorted(glob.glob('fix/fx*.py')):
    sp = importlib.util.spec_from_file_location('fx', fp); md = importlib.util.module_from_spec(sp); sp.loader.exec_module(md)
    for old, sk, en, de in md.F:
        FIXK.append(old); TR['sk'][old] = sk
        if en is not None: TR['en'][old] = en
        if de is not None: TR['de'][old] = de

def apply(s, lang, miss):
    out = []
    for kind, t in U.parts(s):
        if kind == 'txt':
            p, c, q = U.core(t)
            if c in SEL:
                if lang != 'sk' and c not in TR[lang]: miss.add(c)
                c = TR[lang].get(c, c)
            out.append(p + c + q)
        else:
            def f(m):
                c = m.group(2); cs = c.strip()
                if cs in SEL:
                    if lang != 'sk' and cs not in TR[lang]: miss.add(cs)
                    return m.group(1) + '="' + c.replace(cs, TR[lang].get(cs, cs))
                return m.group(0)
            out.append(U.ATTR.sub(f, t))
    return ''.join(out)

for k in FIXK:
    if k not in SEL: print('  FIX-NOT-FOUND', repr(k[:90]))
spans = {(a, b) for a, b, s in lits}
L = scan(js); table = {'sk': [], 'en': [], 'de': []}; idx = {}; miss = set(); keys = []
res = []; last = 0
for a, b, q, raw in L:
    if (a, b) not in spans: continue
    s = U.dec(raw)
    pv = js[:a].rstrip()[-1:]; nx = js[b:].lstrip()[:1]
    if pv in '{,' and nx == ':' : keys.append(s); continue
    if s not in idx:
        idx[s] = len(table['sk'])
        for lang in table: table[lang].append(apply(s, lang, miss))
    res.append(js[last:a]); res.append('_(%d)' % idx[s]); last = b
res.append(js[last:]); js = ''.join(res)
print('literály', len(idx), 'chýba', len(miss), 'kľúče', keys[:5])
for m in sorted(miss): print('  MISS', repr(m))
head = "var LTAB = " + json.dumps(table, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + """;
var LANG = (function () { var ok = { sk: 1, en: 1, de: 1 }, h = (location.hash || '').slice(1), s = null; try { s = localStorage.getItem('weirder-lang'); } catch (e) {} if (ok[h]) return h; if (ok[s]) return s; var n = (navigator.language || 'en').slice(0, 2).toLowerCase(); return n === 'cs' ? 'sk' : ok[n] ? n : 'en'; })();
var LCUR = LTAB[LANG]; function _(i) { return LCUR[i]; }
function DEC(x) { return LANG === 'en' ? String(x) : String(x).replace('.', ','); }
try { document.documentElement.lang = LANG; } catch (e) {}
"""
pre = pre.replace('<title>kvantová cesta</title>', '<title>weirder.</title>')
out = pre + '<script>' + head + js + '</script>' + post
open('weirder.html', 'w').write(out); open('/tmp/app.js', 'w').write(head + js)
print('ok', len(out))
