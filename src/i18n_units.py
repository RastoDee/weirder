import re, json
from i18n_extract import scan, DIA
INCLUDE = set('''Dotkni sa toho|Spojenie|Zajtra|Dve cesty naraz|Zavri a otvor znova|Otvor krabicu|Skok|Pozri sa raz|Pozri sa 200×|fosfor|Plno|KDE JE|za stenou|bdie|Pozri sa na svoju|Ty|Bunka|stotina milimetra|Molekula vody|Jadro|tri kvarky|Krok|HOTOVO|z|Nie.|Pusti ich k sebe|vstup|Tranzistor|Odznova|je|Teplota|magnet|keramika|voda|alkohol|ALICA|BOB|krok|Na stole|Tvoja hlava|rozdiel|polomer|horizontu|ako Slnko|ako hora|ako auto|zlomok sekundy|Zlato|elektrina|magnetizmus|nikto nevie|Strom vetiev sveta|vetiev|sveta|Po|Mnoho svetov|Bohmov|Kolaps|tvoj mobil|Oblak|Tunel|Previazanie|Bellov test|Stavebnica|Pole|Vlnka na poli|Antihmota|Podpis molekuly|Teleport|Horizont|Hviezdny prach|Nikto pri tom nebol|Struny|Zahraj na strunu|Koniec cesty|Narodenie ako kolaps|molekula vody|bunka|zrnko piesku|Zem|Slnko|mikrovlny|röntgen|gama|tvoje telo|povrch Slnka|jadro Slnka|vznik Slnka|koniec dinosaurov|tunelovanie|poschodia energie|relativita|spin jadier|previazanie|antihmota|tranzistor|kvarky|Einstein dostal Nobelovu cenu za relativitu|Poradie|Je to|Pravda|Pravda.|Uber|Tipni si|Stena je|tvoj tip|Nastav|Pusti svetlo|pokus|Skontroluj|Za mapou|dni|v kuse|Hotovo na dnes|1,7 metra|×, 1 padla|10|rokov|3 miliardy rokov|13,8 miliardy rokov|1 miliarda rokov|Existuje naozaj, alebo len vo filmoch?|Existuje antihmota naozaj?|100 rokov|Nikto nikdy nevidel kvark osamote.|Presne tak.|. Bolo to na|. dni cesty.|, tvoj tip bol|A uniklo.|. pokus.|hotovo ·|Ihrisko ·|kvantová cesta'''.split('|'))
SPLIT = re.compile(r'(<[^>]*>|^[^<>]*>|<[^>]*$)')
ATTR = re.compile(r'(aria-label|placeholder)="([^"]*)')
def dec(raw):
    return re.sub(r'\\(u[0-9a-fA-F]{4}|.)', lambda m: {'n':'\n','t':'\t'}.get(m.group(1), chr(int(m.group(1)[1:],16)) if m.group(1)[0]=='u' and len(m.group(1))==5 else m.group(1)), raw)
def parts(s):
    """rozdelí dekódovaný literál na [(kind, text)], kind: 'tag' | 'txt'"""
    out=[]
    for seg in SPLIT.split(s):
        if seg=='' : continue
        if SPLIT.fullmatch(seg) or ATTR.search(seg): out.append(('tag',seg))
        else: out.append(('txt',seg))
    return out
def core(t):
    m=re.match(r'^(\s*)(.*?)(\s*)$',t,re.S); return m.group(1),m.group(2),m.group(3)
def collect(js):
    L=scan(js); lits=[]; units={}
    for a,b,q,raw in L:
        s=dec(raw); ps=parts(s); us=[]; hasdia=False
        for k,t in ps:
            if k=='txt':
                pre,c,post=core(t)
                if re.search(r'[A-Za-zÀ-ž]{1,}',c): us.append(c); hasdia |= bool(DIA.search(c))
            else:
                for m in ATTR.finditer(t):
                    c=m.group(2).strip()
                    if re.search(r'[A-Za-zÀ-ž]{2,}',c): us.append(c); hasdia |= bool(DIA.search(c))
        sel=[u for u in us if DIA.search(u) or u in INCLUDE or (hasdia and re.search(r'[A-Za-zÀ-ž]{2,}',u))]
        if sel:
            lits.append((a,b,s))
            for u in sel: units.setdefault(u,0); units[u]+=1
    return lits, list(units)
if __name__=='__main__':
    js=open('/tmp/app.js').read(); lits,units=collect(js)
    print('literály',len(lits),'jednotky',len(units),'znakov',sum(len(u) for u in units))
    json.dump(units,open('units.json','w'),ensure_ascii=False,indent=0)
    with open('units.txt','w') as f:
        for i,u in enumerate(units): f.write(f'{i}\t{u}\n')
