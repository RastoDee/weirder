import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'; TOOLS=ROOT+'/tools'; WORK=_o.environ.get('WEIRDER_WORK', ROOT+'/_work')
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image
LG=sys.argv[1]; days=[int(x) for x in sys.argv[2:]]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport=dict(width=390,height=844))
        pg.on('pageerror',lambda e:print('ERR',e))
        await pg.add_init_script("try{localStorage.setItem('weirder-lang','%s')}catch(e){}"%LG)
        await pg.goto("file://"+SRC+"/weirder.html#vsetko"); await pg.wait_for_timeout(900)
        await pg.evaluate("V.intro=2;render()"); await pg.wait_for_timeout(150); await pg.fill("#nm","Luna"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(300)
        for d in days:
            n=await pg.evaluate(f"DAYS[{d-1}].cards.length"); ims=[]
            for c in range(n):
                await pg.evaluate(f"V.view='story';V.day={d-1};V.card={c};V.w={{}};V.solo=false;render()"); await pg.wait_for_timeout(250)
                f=f'/tmp/sheet/c{d}_{c}.png'; await pg.screenshot(path=f); ims.append(Image.open(f))
            cols=6; rows=(n+cols-1)//cols; W,H=390,844
            S=Image.new('RGB',(cols*W,rows*H),'white')
            for i,im in enumerate(ims): S.paste(im,((i%cols)*W,(i//cols)*H))
            S=S.resize((cols*W*6//10,rows*H*6//10)); S.save(f'/tmp/sheet/d{d}_{LG}.png')
        await b.close()
asyncio.run(m())
