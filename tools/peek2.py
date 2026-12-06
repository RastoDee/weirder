import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'; TOOLS=ROOT+'/tools'; WORK=_o.environ.get('WEIRDER_WORK', ROOT+'/_work')
import asyncio, sys
from playwright.async_api import async_playwright
LG=sys.argv[1]; pairs=[tuple(map(int,x.split('-'))) for x in sys.argv[2:]]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport=dict(width=390,height=844))
        await pg.add_init_script("try{localStorage.setItem('weirder-lang','%s')}catch(e){}"%LG)
        await pg.goto("file://"+SRC+"/weirder.html#vsetko"); await pg.wait_for_timeout(900)
        await pg.evaluate("V.intro=2;render()"); await pg.wait_for_timeout(150); await pg.fill("#nm","Luna"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(300)
        for d,c in pairs:
            await pg.evaluate(f"V.view='story';V.day={d-1};V.card={c-1};V.w={{}};V.solo=false;render()"); await pg.wait_for_timeout(80)
            h=await pg.evaluate("[document.documentElement.scrollHeight].concat([...document.querySelectorAll('h1,h2,h3,p')].map(e=>e.tagName+Math.round(e.getBoundingClientRect().height)))")
            t=await pg.evaluate("document.body.innerText")
            print(d,c,h,'|',t.replace('\n',' / ')[:900]); print()
        await b.close()
asyncio.run(m())
