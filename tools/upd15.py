import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'; TOOLS=ROOT+'/tools'; WORK=_o.environ.get('WEIRDER_WORK', ROOT+'/_work')
# Použitie: python3 upd15.py upd.py  -> v t15.py nahradí n-tice podľa prefixu (U = {prefix: (sk|None, en|None, de|None)}), A = [nové n-tice na koniec]
import sys, importlib.util, json
sys.path.insert(0,TOOLS)
import t15
sp=importlib.util.spec_from_file_location('u',sys.argv[1]); u=importlib.util.module_from_spec(sp); sp.loader.exec_module(u)
U=getattr(u,'U',{}); A=getattr(u,'A',[])
T=list(t15.T15); hit=set()
for i,(p,sk,en,de) in enumerate(T):
    if p in U:
        a,b,c=U[p]; T[i]=(p, a if a is not None else sk, b if b is not None else en, c if c is not None else de); hit.add(p)
miss=[p for p in U if p not in hit]
T+=list(A)
r=lambda x: 'None' if x is None else json.dumps(x,ensure_ascii=False)
L=['# Kolo 3: Claudove opravy dní 12-33 podľa pravidiel z dní 1-11.','# (prefix aktuálneho SK, nové SK, EN, DE)','T15 = [']
for p,sk,en,de in T: L.append(' (%s,\n  %s,\n  %s,\n  %s),'%(r(p),r(sk),r(en),r(de)))
L.append(']'); open(TOOLS+'/t15.py','w').write('\n'.join(L)+'\n'); print(len(T),'entries; upd miss',miss)
