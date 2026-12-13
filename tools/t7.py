# Okno „Ešte raz, pomalšie“: tlačidlo na kartách 4–6 (aj s ukážkovým textom na každej), výška karty, otvorenie a zatvorenie,
# preklady skutočných okien. python3 tools/t7.py sk en de  → koniec: errors [] 0
import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'
import asyncio, sys, json
from playwright.async_api import async_playwright
LGS=sys.argv[1:] or ['sk','en','de']
DUMMY="{h:'Test',s:['a '.repeat(40),'b '.repeat(40),'c '.repeat(40),'d '.repeat(40),'e '.repeat(40)],z:'z '.repeat(60)}"
async def run(p,LG,errs):
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=await b.new_page(viewport=dict(width=390,height=844)); pe=[]; pg.on("pageerror",lambda e:pe.append(str(e)[:200]))
    await pg.add_init_script("try{localStorage.setItem('weirder-lang','%s')}catch(e){}"%LG)
    await pg.goto("file://"+SRC+"/weirder.html#vsetko"); await pg.wait_for_timeout(900)
    await pg.evaluate("V.intro=2;render()"); await pg.wait_for_timeout(150); await pg.fill("#nm","Luna"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(300)
    real=await pg.evaluate("Object.keys(SLOW)")
    H=lambda: pg.evaluate("document.documentElement.scrollHeight")
    go=lambda d,c: pg.evaluate(f"V.view='story';V.day={d};V.card={c};V.w={{}};V.solo=false;V.slow=false;render()")
    # skutočné okná: preložené (v en/de iný text než sk), 3–5 krokov
    for k in real:
        d,c=map(int,k.split(':')); await go(d,c); await pg.wait_for_timeout(60)
        if await pg.locator('[data-a=slow]').count()!=1: errs.append((LG,k,'chýba tlačidlo'))
    # každá karta 4–6 s ukážkovým oknom: výška sa nezmení, riadok sa nezalomí, okno ide otvoriť a zavrieť
    for d in range(33):
        for c in (3,4,5):
            await pg.evaluate(f"delete SLOW['{d}:{c}']") if f"{d}:{c}" not in real else None
            await go(d,c); await pg.wait_for_timeout(30); h0=await H()
            if await pg.evaluate("!!DAYS[V.day].cards[V.card].qz"): continue
            await pg.evaluate(f"SLOW['{d}:{c}']=SLOW['{d}:{c}']||{DUMMY}"); await go(d,c); await pg.wait_for_timeout(30)
            h1=await H()
            if h1!=h0 and h1>846: errs.append((LG,d+1,c+1,'výška',h0,h1))
            row=await pg.evaluate("(()=>{var r=document.querySelector('main .row'),b=r.querySelector('.slow'),x=r.querySelector('.x');if(!b)return 'bez tlačidla';var bb=b.getBoundingClientRect(),xb=x.getBoundingClientRect(),pb=r.querySelector('.pill').getBoundingClientRect();return Math.abs((bb.top+bb.bottom)/2-(xb.top+xb.bottom)/2)<4&&bb.left>pb.right&&bb.height<46?'':'riadok '+[pb.right,bb.left,bb.height]})()")
            if row: errs.append((LG,d+1,c+1,row))
            if d==23 and c==4 or (d,c)==(0,3):
                await pg.click('[data-a=slow]'); await pg.wait_for_timeout(350)
                n=await pg.evaluate("document.querySelectorAll('.sheet li').length")
                if n!=5: errs.append((LG,d+1,c+1,'kroky',n))
                for how in ('.sheet .x','.shade','.sheet .cta'):
                    if not await pg.locator('.sheet').count(): await pg.click('[data-a=slow]'); await pg.wait_for_timeout(350)
                    if how=='.shade': await pg.mouse.click(200,40)
                    else: await pg.locator(how).scroll_into_view_if_needed(); await pg.click(how)
                    await pg.wait_for_timeout(100)
                    if await pg.locator('.sheet').count(): errs.append((LG,d+1,c+1,'nezavrie',how))
                    if (await pg.evaluate("[V.day,V.card]"))!=[d,c]: errs.append((LG,d+1,c+1,'posunulo kartu',how))
                await pg.click('[data-a=slow]'); await pg.wait_for_timeout(100); await pg.evaluate("document.querySelector('[data-a=next]').click()")
                await pg.wait_for_timeout(100)
                if await pg.locator('.sheet').count(): errs.append((LG,d+1,c+1,'okno ostalo po Ďalej'))
            if f"{d}:{c}" not in real: await pg.evaluate(f"delete SLOW['{d}:{c}']")
    errs+= [(LG,'js',e) for e in pe]
    print(LG,'okná',len(real)); await b.close()
async def m():
    errs=[]
    async with async_playwright() as p:
        for LG in LGS: await run(p,LG,errs)
    print('errors',errs[:20],len(errs))
asyncio.run(m())
