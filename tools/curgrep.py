import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'; TOOLS=ROOT+'/tools'; WORK=_o.environ.get('WEIRDER_WORK', ROOT+'/_work')
import json,glob,importlib.util,sys,re
sel=json.load(open(TOOLS+'/sel.json')); cur={u:u for u in sel}
for f in sorted(glob.glob(SRC+'/fix/fx*.py')):
    s2=importlib.util.spec_from_file_location('m',f); m=importlib.util.module_from_spec(s2); s2.loader.exec_module(m)
    for k,s,en,de in m.F: cur[k]=s
pat=re.compile(sys.argv[1],re.I)
for k,v in cur.items():
    if pat.search(v): print(repr(v[:160]), '   <=', repr(k[:50]) if k!=v else '')
