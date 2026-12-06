import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'; TOOLS=ROOT+'/tools'; WORK=_o.environ.get('WEIRDER_WORK', ROOT+'/_work')
import asyncio, os
LG=os.environ.get("LG","sk")
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport=dict(width=390,height=844)); errs=[]; await pg.add_init_script("try{localStorage.setItem('weirder-lang','%s')}catch(e){}"%LG); pg.on("pageerror",lambda e:errs.append(str(e)[:200]))
        await pg.goto("file://"+os.environ.get("PAGE",SRC+"/weirder.html")+""); await pg.wait_for_timeout(600)
        await pg.evaluate("V.intro=2;render()"); await pg.wait_for_timeout(150); await pg.fill("#nm","Luna"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(200)
        await pg.evaluate("S.done=Array.from({length:33},(_,i)=>i);save();render()"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/tmp/"+LG+"_g_home.png")
        seen={}; over=[]
        async def solve(tag):
            ty=await pg.evaluate("V.ch.tasks[V.ch.i].type")
            for step in range(12):
                if await pg.evaluate("!!V.ch.v"): break
                n=await pg.locator('main [data-a^="t:"]:not([disabled])').count()
                if ty=='order':
                    for i in range(n):
                        l=pg.locator('main [data-a="t:o"][aria-pressed=false]').first
                        if await l.count(): await l.click()
                elif n: await pg.locator('main [data-a^="t:"]:not([disabled])').nth(step % n).click()
                if await pg.locator('[data-a=chk]').count(): await pg.click('[data-a=chk]')
                await pg.wait_for_timeout(120)
            await pg.wait_for_timeout(500)
            h=await pg.evaluate("document.documentElement.scrollHeight")
            if h>846: over.append((ty,h))
            if ty not in seen: seen[ty]=1; await pg.screenshot(path="/tmp/"+LG+f"_g_{ty}.png")
            return ty
        await pg.click('[data-a=chd]'); await pg.wait_for_timeout(300)
        for i in range(5):
            await solve('d'); await pg.click('[data-a=chn]'); await pg.wait_for_timeout(250)
        await pg.screenshot(path="/tmp/"+LG+"_g_sum.png"); print("daily:", await pg.evaluate("JSON.stringify(S.daily)"))
        await pg.click('[data-a=chi]'); await pg.wait_for_timeout(300)
        for i in range(60):
            await solve('i')
            if len(seen)>=8 and i>25: break
            await pg.click('[data-a=chn]'); await pg.wait_for_timeout(150)
        print("types seen",sorted(seen), "overflow",over, "xp", await pg.evaluate("S.xp"), "errors",errs)
        await b.close()
asyncio.run(m())
