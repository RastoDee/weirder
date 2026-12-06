import re, os
s = open('/tmp/store_src.html').read()
def rep(a, b):
    global s
    assert a in s, a[:70]; s = s.replace(a, b, 1)
# fonty lokálne
ff = ''
for fam, name, ws in (('Inter', 'inter', (500, 600)), ('Space Grotesk', 'space-grotesk', (600, 700))):
    for w in ws:
        for sub, ur in (('latin-ext', 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF'), ('latin', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD')):
            ff += "@font-face{font-family:'%s';font-style:normal;font-weight:%d;font-display:swap;src:url(fonts/%s-%s-%d-normal.woff2) format('woff2');unicode-range:%s}\n" % (fam, w, name, sub, w, ur)
s, n = re.subn(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>', '<style>\n' + ff + '</style>', s); assert n == 1
rep('<meta name="viewport" content="width=device-width, initial-scale=1">', '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, user-scalable=no">')
rep('main{flex:1;display:flex;flex-direction:column;padding:18px 20px 18px}', 'main{flex:1;display:flex;flex-direction:column;padding:calc(18px + env(safe-area-inset-top)) calc(20px + env(safe-area-inset-right)) calc(18px + env(safe-area-inset-bottom)) calc(20px + env(safe-area-inset-left))}\nhtml,body{overscroll-behavior:none;-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent;-webkit-touch-callout:none}input{-webkit-user-select:text;user-select:text}')
# natívne mostíky (s návratom na webové správanie, ak plugin chýba)
rep('var LCUR = LTAB[LANG];', """var CAP = (window.Capacitor && window.Capacitor.Plugins) || {};
function buzz(p) { try { if (CAP.Haptics) { CAP.Haptics.impact({ style: typeof p === 'number' ? 'LIGHT' : 'HEAVY' }); return; } if (navigator.vibrate) navigator.vibrate(p); } catch (e) {} }
function nshare(t) { try { if (CAP.Share) { CAP.Share.share({ text: t }).catch(function () {}); return true; } } catch (e) {} return false; }
function remind() { try { var N = CAP.LocalNotifications; if (!N) return; var nm = S.name || 'weirder.', T = { sk: [nm + ' má novú otázku. Dve minúty.', nm + ' zaspala. Zobudí ju jedna zastávka.'], en: [nm + ' has a new question. Two minutes.', nm + ' fell asleep. One stop wakes it up.'], de: [nm + ' hat eine neue Frage. Zwei Minuten.', nm + ' ist eingeschlafen. Ein Stopp reicht zum Aufwecken.'] }[LANG]; N.requestPermissions().then(function (r) { if (!r || r.display !== 'granted') return; var at = function (d) { var x = new Date(); x.setDate(x.getDate() + d); x.setHours(18, 0, 0, 0); return x; }; return N.cancel({ notifications: [{ id: 1 }, { id: 2 }] }).catch(function () {}).then(function () { return N.schedule({ notifications: [{ id: 1, title: 'weirder.', body: T[0], schedule: { at: at(1) } }, { id: 2, title: 'weirder.', body: T[1], schedule: { at: at(3) } }] }); }); }).catch(function () {}); } catch (e) {} }
var LCUR = LTAB[LANG];""")
rep("function save() { mem = S; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }", "function save() { mem = S; var j = JSON.stringify(S); try { localStorage.setItem(KEY, j); } catch (e) {} try { if (CAP.Preferences) CAP.Preferences.set({ key: KEY, value: j }); } catch (e) {} }")
s, n = re.subn(r'if \(navigator\.vibrate\) navigator\.vibrate\(8\)', 'buzz(8)', s); assert n == 1
rep("try { if (navigator.vibrate) navigator.vibrate(vd.ok ? 12 : [20, 40, 20]); } catch (e) {}", "buzz(vd.ok ? 12 : [20, 40, 20]);")
rep("S.log[V.day] = dnum(new Date()); save(); }", "S.log[V.day] = dnum(new Date()); save(); if (V.day < 32 && S.rem) remind(); }")
s, n = re.subn(r"(sq\(c3\.res\);) try \{ navigator\.clipboard", r"\1 if (nshare(stx2)) return; try { navigator.clipboard", s); assert n == 1
s, n = re.subn(r"(var stx = share\(DAYS\[V\.day\], V\.day \+ 1\);) try \{", r"\1 if (nshare(stx)) return; try {", s); assert n == 1
# obnova stavu z natívneho úložiska, ak web úložisko systém vymazal
i = s.rindex('render();\n</script>')
s = s[:i] + """render();
try { if (CAP.Preferences) CAP.Preferences.get({ key: KEY }).then(function (r) { if (!r || !r.value) return; var o = JSON.parse(r.value); if (o && (o.done || []).length > (S.done || []).length) { S = o; save(); render(); } }).catch(function () {}); } catch (e) {}
""" + s[i + len('render();\n'):]
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'www', 'index.html'), 'w').write(s)
js = s.split('<script>')[1].split('</script>')[0]; open('/tmp/store.js', 'w').write(js); print('ok', len(s))
