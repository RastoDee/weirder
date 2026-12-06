import json,glob,importlib.util,sys
sys.path.insert(0,'/tmp/h')
import t5 as t3
sel=json.load(open('/tmp/sel.json')); cur={u:u for u in sel}
for f in sorted(glob.glob('/home/claude/cesta/fix/fx*.py')):
    if f.endswith('fxh5.py'): continue
    s2=importlib.util.spec_from_file_location('m',f); m=importlib.util.module_from_spec(s2); s2.loader.exec_module(m)
    for k,s,en,de in m.F: cur[k]=s
cur0=dict(cur); out={}; order=[]; miss=[]
for p,sk,en,de in t3.T5:
    c=[k for k,t in cur.items() if t.startswith(p) or cur0[k].startswith(p)]
    if len(set(cur0[k] for k in c))>1: c=[k for k in c if cur[k]==p or cur0[k]==p] or c
    if not c: miss.append(p); continue
    for k in c:
        o=out.get(k,[cur[k],None,None])
        if sk: o[0]=sk
        if en: o[1]=en
        if de: o[2]=de
        out[k]=o; cur[k]=o[0]
        if k not in order: order.append(k)
r=lambda x:'None' if x is None else json.dumps(x,ensure_ascii=False)
L=['# Opravy podľa posudku v10 (build 30): Bell, kľúč, stály prúd, fotoefekt, spresnenia.','F = [']
for k in order:
    s,en,de=out[k]; L.append('    (%s, %s, %s, %s),'%(json.dumps(k,ensure_ascii=False),json.dumps(s,ensure_ascii=False),r(en),r(de)))
L.append(']'); open('/home/claude/cesta/fix/fxh5.py','w',encoding='utf8').write('\n'.join(L)+'\n'); print(len(order),'MISS',miss)
