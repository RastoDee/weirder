import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'; TOOLS=ROOT+'/tools'; WORK=_o.environ.get('WEIRDER_WORK', ROOT+'/_work')
import asyncio, sys, json
from playwright.async_api import async_playwright
LG=sys.argv[1]; D0,D1=int(sys.argv[2]),int(sys.argv[3])
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport=dict(width=390,height=844))
        await pg.add_init_script("try{localStorage.setItem('weirder-lang','%s')}catch(e){}"%LG)
        await pg.goto("file://"+SRC+"/weirder.html#vsetko"); await pg.wait_for_timeout(900)
        await pg.evaluate("V.intro=2;render()"); await pg.wait_for_timeout(150); await pg.fill("#nm","Luna"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(300)
        out=[]
        for d in range(D0-1,D1):
            n=await pg.evaluate(f"DAYS[{d}].cards.length")
            out.append(f"\n######## DEŇ {d+1}: "+await pg.evaluate(f"DAYS[{d}].t||DAYS[{d}].title||''"))
            for c in range(n):
                await pg.evaluate(f"V.view='story';V.day={d};V.card={c};V.w={{}};V.solo=false;render()"); await pg.wait_for_timeout(60)
                t=await pg.evaluate("(()=>{var r=document.querySelector('#app')||document.body;return [...r.querySelectorAll('h1,h2,h3,p,button,.sg,.say,label,text')].map(e=>e.textContent.trim()).filter(x=>x&&x!=='Ďalej').join(' | ')})()")
                card=await pg.evaluate(f"JSON.stringify(DAYS[{d}].cards[{c}],function(k,v){{return typeof v==='function'?undefined:v}})")
                out.append(f"--- K{c+1}: {t}\n    RAW: {card[:1500]}")
        (_o.makedirs(WORK,exist_ok=True), open(f'{WORK}/dump_{LG}_{D0}_{D1}.txt','w'))[1].write('\n'.join(out))
        await b.close()
asyncio.run(m())
