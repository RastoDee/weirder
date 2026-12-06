import json,glob,importlib.util,sys
sys.path.insert(0,'/tmp/h')
import importlib; import sk; importlib.reload(sk); T=sk.T
B=json.load(open('/tmp/h/tr/all.json'))
# key -> translation via the old fxh1 order (need.json was built from it)
sp=importlib.util.spec_from_file_location('o','/tmp/h/fxh1_keys.py'); o=importlib.util.module_from_spec(sp); sp.loader.exec_module(o)
KT={k:B[str(i)] for i,k in enumerate(o.KEYS)}
sel=json.load(open('/tmp/sel.json')); cur={u:u for u in sel}
for f in sorted(glob.glob('fix/fx*.py')):
    if f.endswith('fxh1.py'): continue
    s2=importlib.util.spec_from_file_location('m',f); m=importlib.util.module_from_spec(s2); s2.loader.exec_module(m)
    for k,s,en,de in m.F: cur[k]=s
out=[]; seen=set()
for p,new in T:
    if new is None: continue
    c=[k for k,t in cur.items() if t.startswith(p)]
    if len(set(cur[k] for k in c))>1: c=[k for k in c if cur[k]==p]
    assert c,p
    for k in c:
        cur[k]=new
        if k not in seen: seen.add(k); out.append(k)
out=[(k,cur[k]) for k in out]
L=['# Opravy podľa posudku v7 (build 26): stopa o ceste, mačka, sedadlá, energia fotónu, mikrovlny, Hawking ako obrázok.','F = [']
r=lambda x:'None' if x is None else json.dumps(x,ensure_ascii=False)
miss=0
for k,new in out:
    en,de=KT.get(k,(None,None)); miss+=en is None
    L.append('    (%s, %s, %s, %s),'%(json.dumps(k,ensure_ascii=False),json.dumps(new,ensure_ascii=False),r(en),r(de)))
L.append(']'); open('fix/fxh1.py','w',encoding='utf8').write('\n'.join(L)+'\n'); print(len(out),'bez prekladu',miss)
