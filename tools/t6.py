import os as _o; ROOT=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); SRC=ROOT+'/src'; TOOLS=ROOT+'/tools'; WORK=_o.environ.get('WEIRDER_WORK', ROOT+'/_work')
import asyncio, sys, json
from playwright.async_api import async_playwright
LGS=sys.argv[1:] or ['sk','en','de']
WIN={0:{'dim':5},1:{'pc':3},2:{'sw':2,'sd':[[0,0,2]]*80},3:[{'st':0,'v':0},{'st':4,'v':100}],4:{'seen':[0,1,2]},5:{'d':[[0,0]]*200},6:{'n':10},7:{'v':97},8:{'t':2,'h':[False]*100},9:{'n':6},
 10:[{'p':[0,0,0]},{'p':[1,0,0]},{'p':[1,1,0]},{'p':[1,1,1]}],11:{'i':5},12:'FQ',13:{'r':[[0,0,0]]*5},14:{'n':3},15:{'v':2},16:{'n':4},17:{'p':64,'pump':True},18:[{'st':1},{'st':2}],19:{'v':95},
 20:{'ok':{'0':1,'1':1,'2':1}},21:{'v':100,'c1':20,'c0':0},22:[{'i':4}],23:[{'i':1},{'i':2},{'i':3}],24:{'v':0},25:[{'i':0},{'i':1},{'i':2}],26:[{'i':5}],27:{'v':100},28:'GAL',29:[{'i':4}],30:[{'m':0},{'m':1},{'m':2},{'m':3}],31:[{'n':10}],32:[{'i':0},{'i':1},{'i':2},{'i':3}]}
async def run(p,LG):
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=await b.new_page(viewport=dict(width=390,height=844)); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)[:200]))
    await pg.add_init_script("try{localStorage.setItem('weirder-lang','%s')}catch(e){}"%LG)
    await pg.goto("file://"+SRC+"/weirder.html#vsetko"); await pg.wait_for_timeout(900)
    await pg.evaluate("V.intro=2;render()"); await pg.wait_for_timeout(150); await pg.fill("#nm","Luna"); await pg.click('[data-a=start]'); await pg.wait_for_timeout(300)
    await pg.evaluate("S.done=Array.from({length:33},(_,i)=>i);save()")
    H=lambda: pg.evaluate("document.documentElement.scrollHeight")
    over=[]; bad=[]; info=[]
    for d in range(33):
        g=await pg.evaluate(f"ihGames({d}).join('')"); ret=await pg.evaluate(f"ihRet({d}).length"); rev=await pg.evaluate(f"ihRev({d}).join(',')")
        info.append((d+1,g,ret,rev))
        await pg.evaluate(f"V.ihd={d};V.view='ih';render()"); await pg.wait_for_timeout(40)
        if await H()>846: over.append((d+1,'hub',await H()))
        # goal
        await pg.evaluate(f"V.view='story';V.day={d};V.card=ihToy({d});V.w={{}};V.solo=true;V.goal={d};IHZ={{v:{{}},n:0}};render()"); await pg.wait_for_timeout(120)
        if await H()>846: over.append((d+1,'goal',await H()))
        hasgl=await pg.evaluate("!!document.getElementById('gl')")
        w=WIN[d]
        if w=='FQ': w=await pg.evaluate("({i:FQ.length, ok:FQ.length})")
        if w=='GAL': w={'v':[v for v in range(101) if abs(round(90*(1+v/10)**.5)-220)<=15][0]}
        if d==24: w={'v':[v for v in range(101)][0]}
        steps = w if isinstance(w,list) else [w]
        for st in steps:
            await pg.evaluate(f"Object.assign(V.w,{json.dumps(st)});ihCheck()")
        ok=await pg.evaluate(f"!!ihSt({d}).g")
        if not ok or not hasgl: bad.append((d+1,'goal',ok,hasgl))
        if await H()>846: over.append((d+1,'goal-ok',await H()))
        # retell
        if ret==4:
            await pg.evaluate("V.view='ih';render()"); await pg.click('[data-a=ihr]'); await pg.wait_for_timeout(80)
            if await H()>846: over.append((d+1,'ret0',await H()))
            order=await pg.evaluate(f"ihRet({d})")
            wrong=order[::-1]
            for ci in wrong: await pg.click(f'[data-a=ihp][data-v="{ci}"]'); await pg.wait_for_timeout(30)
            if await H()>846: over.append((d+1,'retbad',await H()))
            await pg.click('[data-a=ihz]'); await pg.wait_for_timeout(50)
            for ci in order: await pg.click(f'[data-a=ihp][data-v="{ci}"]'); await pg.wait_for_timeout(30)
            if await H()>846: over.append((d+1,'retok',await H()))
            r=await pg.evaluate(f"ihSt({d}).r")
            if r!=1: bad.append((d+1,'ret',r))
        if rev:
            await pg.evaluate("V.view='ih';render()"); await pg.click('[data-a=iho]'); await pg.wait_for_timeout(80)
            n=len(rev.split(','))
            for k in range(n):
                if await H()>846: over.append((d+1,'rev%d'%k,await H()))
                await pg.click('[data-a=ihq][data-v="0"]'); await pg.wait_for_timeout(40)
                if await H()>846: over.append((d+1,'rev%da'%k,await H()))
                await pg.click('[data-a=ihn]'); await pg.wait_for_timeout(40)
        alld=await pg.evaluate(f"ihAll({d})")
        if not alld: bad.append((d+1,'notall',await pg.evaluate(f"JSON.stringify(ihSt({d}))")))
        await pg.evaluate(f"V.ihd={d};V.view='ih';render()")
        if await H()>846: over.append((d+1,'hubdone',await H()))
        await pg.click('[data-a=ihf]'); await pg.wait_for_timeout(60)
        if await H()>846: over.append((d+1,'fin',await H()))
        await pg.evaluate(f"V.ihd={d};V.view='ihk';render()")
        if await H()>846: over.append((d+1,'ihk',await H()))
    await pg.evaluate("V.view='play';render()"); hp=await H()
    await pg.evaluate("V.view='home';render()"); btn=await pg.evaluate("(document.querySelector('[data-a=play]')||{}).innerText")
    await pg.screenshot(path=f'/tmp/ih_home_{LG}.png')
    await b.close(); return info,over,bad,errs,hp,btn
async def m():
    async with async_playwright() as p:
        for LG in LGS:
            info,over,bad,errs,hp,btn=await run(p,LG)
            if LG==LGS[0]: print(info)
            print(LG,'over',over); print(LG,'bad',bad); print(LG,'errs',errs[:5],'play h',hp,'btn',btn, flush=True)
asyncio.run(m())
