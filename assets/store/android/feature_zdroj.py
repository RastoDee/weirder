import asyncio,sys,base64
from playwright.async_api import async_playwright
R='/tmp/weirder'
T={'sk':('Vesmír je zvláštnejší,','než si myslíš.','Kvantová fyzika, 5 minút denne'),
   'en':('The universe is weirder','than you think.','Quantum physics, 5 min a day'),
   'de':('Das Universum ist seltsamer,','als du denkst.','Quantenphysik, 5 Min. täglich')}
F=lambda n:"data:font/woff2;base64,"+base64.b64encode(open(R+"/www/fonts/"+n,"rb").read()).decode()
icon=base64.b64encode(open(R+'/assets/icon-only.png','rb').read()).decode()
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=await b.new_page(viewport=dict(width=1024,height=500))
    for lg,(a,c,s) in T.items():
      html=f"""<html><head><base href="file://{R}/www/"><style>
      @font-face{{font-family:SG;src:url({F('space-grotesk-latin-ext-700-normal.woff2')})}}
      @font-face{{font-family:SG;src:url({F('space-grotesk-latin-700-normal.woff2')})}}
      @font-face{{font-family:IN;src:url({F('inter-latin-ext-500-normal.woff2')})}}
      @font-face{{font-family:IN;src:url({F('inter-latin-500-normal.woff2')})}}
      body{{margin:0;width:1024px;height:500px;background:#0B0A0F;display:flex;align-items:center;font-family:SG}}
      img{{width:250px;height:250px;border-radius:56px;margin:0 56px 0 72px}}
      .l{{color:#fff;font-size:30px;margin-bottom:22px;font-weight:700;letter-spacing:-.5px}}
      h1{{margin:0;color:#fff;font-size:43px;line-height:1.08;letter-spacing:-1px}} h1 span{{color:#C8FF3D}}
      p{{font-family:IN;color:#cfcfd6;font-size:24px;margin:22px 0 0}}</style></head><body>
      <img src="data:image/png;base64,{icon}"><div><div class=l>weirder.</div><h1>{a}<br><span>{c}</span></h1><p>{s}</p></div></body></html>"""
      await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
      await pg.screenshot(path=f'OUT/feature_{lg}.png')
    await b.close()
asyncio.run(m())
