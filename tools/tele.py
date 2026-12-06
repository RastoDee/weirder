import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'; TOOLS=ROOT+'/tools'; WORK=_o.environ.get('WEIRDER_WORK', ROOT+'/_work')
import asyncio
from playwright.async_api import async_playwright
from PIL import Image
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport=dict(width=390,height=844))
        pg.on('pageerror',lambda e:print('ERR',e))
        await pg.add_init_script("try{localStorage.setItem('weirder-lang','sk')}catch(e){}")
        await pg.goto("file://"+SRC+"/weirder.html#vsetko"); await pg.wait_for_timeout(900)
        await pg.evaluate("V.intro=2;render()"); await pg.wait_for_timeout(150); await pg.fill("#nm","Luna"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(300)
        ims=[]
        for i in range(5):
            await pg.evaluate(f"V.view='story';V.day=22;V.card=6;V.w={{i:{i},b:{1 if i==4 else 0}}};V.solo=false;render()"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'/tmp/sheet/t{i}.png',clip=dict(x=0,y=120,width=390,height=520)); ims.append(Image.open(f'/tmp/sheet/t{i}.png'))
        await pg.evaluate("V.view='story';V.day=21;V.card=6;V.w={v:20};V.solo=false;render()"); await pg.wait_for_timeout(500)
        await pg.screenshot(path='/tmp/sheet/t5.png',clip=dict(x=0,y=120,width=390,height=520)); ims.append(Image.open('/tmp/sheet/t5.png'))
        S=Image.new('RGB',(390*6,520)); [S.paste(im,(i*390,0)) for i,im in enumerate(ims)]; S.save('/tmp/sheet/tele.png')
        await b.close()
asyncio.run(m())
