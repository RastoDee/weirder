import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'; TOOLS=ROOT+'/tools'; WORK=_o.environ.get('WEIRDER_WORK', ROOT+'/_work')
import asyncio, os
LG=os.environ.get("LG","sk")
import json
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport=dict(width=390,height=844))
        errs=[]; await pg.add_init_script("try{localStorage.setItem('weirder-lang','%s')}catch(e){}"%LG); wide=[]; pg.on("pageerror",lambda e:errs.append(str(e)[:200]))
        await pg.goto("file://"+os.environ.get("PAGE",SRC+"/weirder.html")+"#vsetko"); await pg.wait_for_timeout(900)
        await pg.evaluate("V.intro=2;render()"); await pg.wait_for_timeout(150); await pg.fill("#nm","Luna"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/tmp/"+LG+"_h0.png",full_page=True)
        over=[]; nd=await pg.evaluate("DAYS.length")
        for d in range(nd):
            await pg.click(f'#d{d}'); await pg.wait_for_timeout(150)
            nc=await pg.evaluate("DAYS[V.day].cards.length")
            for c in range(nc):
                isw=await pg.evaluate("!!DAYS[V.day].cards[V.card].w")
                if isw:
                    for rnd in range(3):
                        n=await pg.locator('main [data-a^="w:"]').count()
                        for i in range(n):
                            loc=pg.locator('main [data-a^="w:"]').nth(i)
                            if await loc.count() and await loc.is_enabled():
                                try: await loc.click(timeout=1500)
                                except Exception as e: errs.append(f"d{d+1} click {i}: {str(e)[:80]}")
                            n2=await pg.locator('main [data-a^="w:"]').count()
                            if i>=n2-1: break
                        if await pg.locator('#rg').count():
                            await pg.evaluate(f"(function(){{var r=document.getElementById('rg');r.value={[10,95,55][rnd]};r.oninput&&r.oninput();}})()")
                    if await pg.locator('#cv').count() and d==13:
                        for xy in [(100,300),(250,340),(180,380)]: await pg.mouse.click(*xy)
                    await pg.wait_for_timeout(450)
                h=await pg.evaluate("document.documentElement.scrollHeight")
                if h>846: over.append((d+1,c+1,h))
                w=await pg.evaluate("(function(){var o=[];document.querySelectorAll('main button,main .pill,main h1,main h2,main p,main div').forEach(function(e){if(e.scrollWidth>e.clientWidth+2&&e.clientWidth>0&&getComputedStyle(e).overflow!=='visible')o.push(e.className+':'+e.textContent.slice(0,30));var r=e.getBoundingClientRect();if(r.right>392&&e.children.length===0)o.push('R:'+e.textContent.slice(0,30));});return o.slice(0,3);})()")
                if w: wide.append((d+1,c+1,w))
                if c in (1,2) or d<3: await pg.screenshot(path=f"/tmp/{LG}_x{d+1:02d}_{c}.png")
                if await pg.locator('[data-a=qz]').count():
                    await pg.locator('[data-a=qz]').nth((d+c+int(os.environ.get("OFF","0")))%3).click(); await pg.wait_for_timeout(450)
                    hq=await pg.evaluate('document.documentElement.scrollHeight')
                    if hq>846: over.append((d+1,c+1,'qz',hq))
                    if d<3: await pg.screenshot(path=f'/tmp/{LG}_q{d+1}_{c}.png')
                await pg.click('[data-a=next]'); await pg.wait_for_timeout(120)
            if await pg.locator('[data-a=gnext]').count():
                await pg.wait_for_timeout(500); hh=await pg.evaluate('document.documentElement.scrollHeight'); await pg.screenshot(path=f'/tmp/{LG}_gain{d+1:02d}.png')
                if hh>846: over.append((d+1,'gain',hh))
                await pg.click('[data-a=gnext]'); await pg.wait_for_timeout(150)
            if await pg.evaluate("V.view==='ihk'"):
                hk=await pg.evaluate('document.documentElement.scrollHeight')
                if hk>846: over.append((d+1,'ihk',hk))
                await pg.click('main [data-a=home]'); await pg.wait_for_timeout(150)
        await pg.screenshot(path="/tmp/"+LG+"_h1.png")
        print("days",nd,"overflow",over); print("wide",wide[:30]); print("errors",errs[:12], len(errs)); await b.close()
asyncio.run(m())
