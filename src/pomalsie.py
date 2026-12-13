# -*- coding: utf-8 -*-
# Tlačidlo „Pomalšie“ a okno „Ešte raz, pomalšie“ (Rastovo Y 13. 12. 2026).
# Tlačidlo je hore vedľa krížika (výška karty sa nemení), len na kartách z pomalsie_texty.P.
# Okno sa vysunie zdola, posúva sa, nemá limit výšky karty. Zatvára sa krížikom, ťuknutím mimo, tlačidlom dole.
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pomalsie_texty import P
s = open('index.html').read()
def rep(a, b, start=0):
    global s
    i = s.find(a, start); assert i >= 0, a[:80]; s = s[:i] + b + s[i + len(a):]
inc, tr = set(), {'en': {}, 'de': {}}
def q(x):
    assert len(x) == 3 and all(t.strip() for t in x), ('chýba jazyk', x)
    inc.add(x[0].strip()); tr['en'][x[0].strip()] = x[1].strip(); tr['de'][x[0].strip()] = x[2].strip()
    return "'" + x[0].strip().replace("\\", "\\\\").replace("'", "\\'") + "'"

items = []
for (d, c), x in sorted(P.items()):
    assert 1 <= d <= 33 and 1 <= c <= 11, (d, c)
    assert 3 <= len(x['kroky']) <= 5, ('3 až 5 krokov', d, c)
    items.append("'%d:%d': { h: %s, s: [%s], z: %s }" % (d - 1, c - 1, q(x['h']), ', '.join(q(k) for k in x['kroky']), q(x['zivot'])))

L_BTN = q(('Pomalšie', 'Slower', 'Langsamer'))
L_TOP = q(('Ešte raz, pomalšie', 'Once more, slowly', 'Noch einmal, langsamer'))
L_LIFE = q(('Zo života', 'In real life', 'Aus dem Alltag'))
L_OK = q(('Rozumiem, späť na kartu', 'Got it, back to the card', 'Verstanden, zurück zur Karte'))
L_X = q(('Zavrieť', 'Close', 'Schließen'))

CSS = """
.slow{display:inline-flex;align-items:center;gap:5px;height:40px;padding:0 11px 0 8px;border-radius:999px;border:2px solid currentColor;font-size:14px;margin-left:auto;margin-right:2px;white-space:nowrap;flex:none}
.slow svg{flex:none}
.shade{position:fixed;inset:0;background:rgba(10,10,15,.55);z-index:20;animation:fadein .2s ease-out both}
.sheet{position:fixed;left:0;right:0;bottom:0;box-sizing:border-box;max-width:430px;margin:0 auto;max-height:88dvh;overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;background:#fff;color:#0A0A0F;border-radius:28px 28px 0 0;padding:10px 22px calc(22px + env(safe-area-inset-bottom));z-index:21;animation:sheetup .28s ease-out both}
.sheet .grab{width:44px;height:5px;border-radius:9px;background:#0A0A0F;opacity:.2;margin:0 auto 14px}
.sheet h2{margin:12px 0 0;font-size:28px;line-height:1.05;letter-spacing:-.02em}
.sheet ol{list-style:none;padding:0;margin:16px 0 0}
.sheet li{display:grid;grid-template-columns:38px 1fr;gap:12px;font-size:18px;line-height:1.4;font-weight:600;margin-top:14px}
.sheet li b{width:38px;height:38px;border-radius:99px;background:#C8FF3E;border:3px solid #0A0A0F;display:flex;align-items:center;justify-content:center;font-size:18px}
.life{margin-top:20px;background:#F1EEE6;border-radius:20px;padding:14px 16px;font-size:17px;line-height:1.4;font-weight:600}
.life span{display:block;font-size:12px;letter-spacing:.1em;text-transform:uppercase;opacity:.6;margin-bottom:4px}
@keyframes sheetup{from{transform:translateY(100%)}to{transform:translateY(0)}}
@keyframes fadein{from{opacity:0}to{opacity:1}}
"""
XSVG = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>'
JS = r"""
var SLOW = { """ + ',\n  '.join(items) + r""" };
function slowBtn() { if (V.view !== 'story' || !SLOW[V.day + ':' + V.card]) return '';
  return '<button class="slow sg" data-a="slow"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 3-6.2"/><path d="M4 4v4h4"/></svg>' + """ + L_BTN + r""" + '</button>'; }
function slowSheet(v) { var x = SLOW[V.day + ':' + V.card]; if (v !== 'story' || !V.slow || !x) return '';
  return '<div class="shade" data-a="slowx"></div><div class="sheet" role="dialog" aria-modal="true"><div class="grab"></div>' +
    '<button class="x" data-a="slowx" aria-label="' + """ + L_X + r""" + '" style="position:absolute;right:18px;top:16px">""" + XSVG + r"""</button>' +
    '<div class="pill sg" style="background:#0A0A0F;color:#C8FF3E;font-size:13px;transform:rotate(-2deg)">' + """ + L_TOP + r""" + '</div>' +
    '<h2 class="sg">' + x.h + '</h2><ol>' + x.s.map(function (t, i) { return '<li><b class="sg">' + (i + 1) + '</b><div>' + t + '</div></li>'; }).join('') + '</ol>' +
    '<div class="life"><span class="sg">' + """ + L_LIFE + r""" + '</span>' + x.z + '</div><div style="height:14px"></div>' +
    '<button class="cta sg" data-a="slowx" style="background:#0A0A0F;color:#C8FF3E">' + """ + L_OK + r""" + '</button></div>'; }
"""
rep('</style>', CSS + '</style>')
i = s.index('function viewStory0() {'); j = s.index('\nfunction', i + 10)
rep("' + k.k + '</span><button class=\"x\" data-a=\"home\"", "' + k.k + '</span>' + slowBtn() + '<button class=\"x\" data-a=\"home\"", i)
assert s.index('slowBtn()') < j + 20
rep("+ '</main>'; V.enter = false;", "+ '</main>' + slowSheet(v); V.enter = false;")
rep("function render() {", JS + "function render() {")
rep("  if (a.indexOf('w:') !== 0 && a !== 'bow'", "  if (a === 'slow' || a === 'slowx') { V.slow = a === 'slow'; V.enter = false; var sy = window.scrollY; render(); window.scrollTo(0, sy); return; }\n  V.slow = false;\n  if (a.indexOf('w:') !== 0 && a !== 'bow'")
open('index.html', 'w').write(s)
json.dump({'include': sorted(inc), 'en': tr['en'], 'de': tr['de']}, open('tr/pomalsie.json', 'w'), ensure_ascii=False, indent=0)
print('pomalsie ok', len(items))
