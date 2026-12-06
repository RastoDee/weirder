import glob, importlib.util, os
import builtins, json
_C = builtins.__dict__.setdefault('_KCACHE', {})
def _F(fp):
    k = (fp, os.path.getmtime(fp))
    if k not in _C:
        sp = importlib.util.spec_from_file_location('fxo', fp); md = importlib.util.module_from_spec(sp); sp.loader.exec_module(md); _C[k] = md.F
    return _C[k]
def _sel():
    k = ('sel', os.path.getmtime('/tmp/sel.json'))
    if k not in _C: _C[k] = json.load(open('/tmp/sel.json'))
    return _C[k]
def loader(upto):
    cur = {}
    for fp in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'fx*.py'))):
        if os.path.basename(fp) >= upto: break
        for o, s, e, d in _F(fp): cur[o] = s
    def K(prefix):
        m = [o for o, s in cur.items() if s.startswith(prefix)]
        if len(m) == 1: return m[0]
        ex = [o for o, t in cur.items() if t == prefix]
        if len(ex) == 1: return ex[0]
        assert not m, (prefix, len(m))
        sel = [u for u in _sel() if u.startswith(prefix)]
        if prefix in sel: return prefix
        assert len(sel) == 1, (prefix, len(sel))
        return sel[0]
    return K
