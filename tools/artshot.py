import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'; TOOLS=ROOT+'/tools'; WORK=_o.environ.get('WEIRDER_WORK', ROOT+'/_work')
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image
LG=sys.argv[1]; pairs=[tuple(map(int,x.split('-'))) for x in sys.argv[2:]]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport=dict(width=390,height=844),device_scale_factor=1)
        pg.on('pageerror',lambda e:print('ERR',e))
        await pg.add_init_script("try{localStorage.setItem('weirder-lang','%s')}catch(e){}"%LG)
        await pg.goto("file://"+SRC+"/weirder.html#vsetko"); await pg.wait_for_timeout(900)
        await pg.evaluate("V.intro=2;render()"); await pg.wait_for_timeout(150); await pg.fill("#nm","Luna"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(300)
        ims=[]
        for d,c in pairs:
            await pg.evaluate(f"V.view='story';V.day={d-1};V.card={c-1};V.w={{}};V.solo=false;render()"); await pg.wait_for_timeout(250)
            els=await pg.query_selector_all('svg'); best=None;ba=0
            for e in els:
                bb=await e.bounding_box()
                if bb and bb['width']*bb['height']>ba: ba=bb['width']*bb['height']; best=e
            el=best
            f=f'/tmp/sheet/a{d}_{c}.png'; bb=await el.bounding_box(); await pg.screenshot(path=f,clip=dict(x=0,y=bb['y']-10,width=390,height=min(bb['height']+20,844-bb['y']+10))); ims.append(Image.open(f).convert('RGB'))
        W=max(i.width for i in ims); H=max(i.height for i in ims); cols=4; rows=(len(ims)+cols-1)//cols
        S=Image.new('RGB',(cols*W,rows*H),'gray')
        for i,im in enumerate(ims): S.paste(im,((i%cols)*W,(i//cols)*H))
        S.save('/tmp/sheet/arts.png'); print(S.size)
        await b.close()
asyncio.run(m())
