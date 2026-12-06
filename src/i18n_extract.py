import re, json, sys
def scan(js):
    """vráti zoznam (start, end, quote, raw) reťazcových literálov"""
    out=[]; i=0; n=len(js); prev=''
    while i<n:
        c=js[i]
        if c=='/' and js[i+1:i+2]=='/':
            j=js.find('\n',i); i=n if j<0 else j; continue
        if c=='/' and js[i+1:i+2]=='*':
            j=js.find('*/',i+2); i=n if j<0 else j+2; continue
        if c in '\'"':
            j=i+1
            while j<n and js[j]!=c:
                j+= 2 if js[j]=='\\' else 1
            out.append((i,j+1,c,js[i+1:j])); i=j+1; prev='s'; continue
        if c=='/' and (prev in '(,=:[!&|?{};\n' or prev=='' or js[max(0,i-7):i].rstrip().endswith('return')):
            j=i+1; incl=False
            while j<n:
                if js[j]=='\\': j+=2; continue
                if js[j]=='[': incl=True
                elif js[j]==']': incl=False
                elif js[j]=='/' and not incl: break
                j+=1
            i=j+1; prev='r'; continue
        if not c.isspace(): prev=c
        i+=1
    return out
DIA=re.compile(r'[áäčďéíľĺňóôŕšťúýžÁČĎÉÍĽŇÓŠŤÚÝŽ„“]')
def strip(t): return re.sub(r'<[^>]*>','',t)
if __name__=='__main__':
    js=open('/tmp/app.js').read(); L=scan(js)
    cand=[]; rest=[]
    for a,b,q,raw in L:
        st=strip(raw)
        if DIA.search(st): cand.append(raw)
        elif re.search(r'[A-Za-z]{3,}',st) and not re.search(r'[:;={}#()\\]|px|^\s*[a-z0-9_:\-.]+\s*$|^[A-Za-z0-9+/=_-]+$',st): rest.append(raw)
    uc=list(dict.fromkeys(cand)); ur=list(dict.fromkeys(rest))
    print('literals',len(L),'cand',len(cand),'unique',len(uc),'chars',sum(len(x) for x in uc))
    print('rest unique',len(ur))
    json.dump(uc,open('/tmp/cand.json','w'),ensure_ascii=False,indent=0)
    for r in ur: print('  R|',r[:110])
