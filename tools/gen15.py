import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'; TOOLS=ROOT+'/tools'; WORK=_o.environ.get('WEIRDER_WORK', ROOT+'/_work')
import json,glob,importlib.util,sys
sys.path.insert(0,TOOLS)
import t15 as t3
sel=json.load(open(TOOLS+'/sel.json')); cur={u:u for u in sel}
for f in sorted(glob.glob(SRC+'/fix/fx*.py')):
    if f.endswith('fxhf.py'): continue
    s2=importlib.util.spec_from_file_location('m',f); m=importlib.util.module_from_spec(s2); s2.loader.exec_module(m)
    for k,s,en,de in m.F: cur[k]=s
cur0=dict(cur); out={}; order=[]; miss=[]
for p,sk,en,de in t3.T15:
    if p.startswith('KEY:'): c=[p[4:]] if p[4:] in cur else []
    else:
        c=[k for k,t in cur.items() if t.startswith(p) or cur0[k].startswith(p)]
        if len(set(cur0[k] for k in c))>1: c=[k for k in c if cur[k]==p or cur0[k]==p] or c
        if len(c)>1: print('MULTI',len(c),p[:60])
    if not c: miss.append(p); continue
    for k in c:
        o=out.get(k,[cur[k],None,None])
        if sk: o[0]=sk
        if en: o[1]=en
        if de: o[2]=de
        out[k]=o; cur[k]=o[0]
        if k not in order: order.append(k)
r=lambda x:'None' if x is None else json.dumps(x,ensure_ascii=False)
L=['# Kolo 3: Claudove opravy dní 12-33.','F = [']
for k in order:
    s,en,de=out[k]; L.append('    (%s, %s, %s, %s),'%(json.dumps(k,ensure_ascii=False),json.dumps(s,ensure_ascii=False),r(en),r(de)))
L.append(']'); open(SRC+'/fix/fxhf.py','w',encoding='utf8').write('\n'.join(L)+'\n'); print(len(order),'MISS',miss)
