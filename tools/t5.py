import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'; TOOLS=ROOT+'/tools'; WORK=_o.environ.get('WEIRDER_WORK', ROOT+'/_work')
import asyncio, os, json, sys
from playwright.async_api import async_playwright
LGS=sys.argv[1:] or ['sk','en','de']
async def run(p,LG):
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=await b.new_page(viewport=dict(width=390,height=844))
    await pg.add_init_script("try{localStorage.setItem('weirder-lang','%s')}catch(e){}"%LG)
    await pg.goto("file://"+SRC+"/weirder.html#vsetko"); await pg.wait_for_timeout(900)
    await pg.evaluate("V.intro=2;render()"); await pg.wait_for_timeout(150); await pg.fill("#nm","Luna"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(300)
    nd=await pg.evaluate("DAYS.length"); over=[]
    for d in range(nd):
        await pg.evaluate(f"V.view='story';V.day={d};V.card=0;V.w={{}};V.solo=false;render()"); await pg.wait_for_timeout(60)
        nc=await pg.evaluate("DAYS[V.day].cards.length")
        for c in range(nc):
            if await pg.evaluate(f"!!DAYS[V.day].cards[{c}].w"): continue
            await pg.evaluate(f"V.card={c};render()"); await pg.wait_for_timeout(40)
            h=await pg.evaluate("document.documentElement.scrollHeight")
            if h>846: over.append((d+1,c+1,h))
            nq=await pg.locator('[data-a=qz]').count()
            if nq:
                for k in range(nq):
                    await pg.evaluate(f"V.qa={{}};V.card={c};render()"); await pg.wait_for_timeout(30)
                    try:
                        await pg.locator('[data-a=qz]').nth(k).click(timeout=800); await pg.wait_for_timeout(60)
                        h=await pg.evaluate("document.documentElement.scrollHeight")
                        if h>846: over.append((d+1,c+1,'q%d'%k,h))
                    except Exception as e: pass
    await b.close(); return over
async def m():
    async with async_playwright() as p:
        for LG in LGS: print(LG, await run(p,LG), flush=True)
asyncio.run(m())
