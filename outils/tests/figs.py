import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1280,'height':800})
        await pg.add_init_script("try{localStorage.setItem('refuge-ciel','light')}catch(e){}")
        need={'dos','yeux','poignets','nuque','epaules','poitrine'};got={}
        for d in range(1,40):
            await pg.goto(f'file://{INDEX}#jour-2027-01-{d:02d}' if d<=31 else f'file://{INDEX}#jour-2027-02-{d-31:02d}'); await pg.wait_for_timeout(250)
            ks=await pg.eval_on_selector_all('#scards .card','e=>e.map(x=>x.dataset.k)')
            for i,k in enumerate(ks):
                if k in need and k not in got:
                    el=(await pg.query_selector_all('#scards .card .fig'))[i]
                    await pg.evaluate("e=>{e.closest('.card').classList.remove('on');e.style.transition='none';e.querySelectorAll('*').forEach(x=>x.style.transition='none')}",el)
                    for pose in ['0','1']:
                        await pg.evaluate("([e,p])=>e.setAttribute('data-pose',p)",[el,pose]); await pg.wait_for_timeout(80)
                        await el.screenshot(path=f'{OUT}/fig_{k}_{pose}.png')
                    got[k]=1
            if len(got)==6: break
        ims=[]
        for k in ['nuque','epaules','poitrine','dos','yeux','poignets']:
            ims.append([Image.open(f'{OUT}/fig_{k}_{p}.png') for p in '01'])
        w,h=ims[0][0].size; sheet=Image.new('RGB',(w*4,h*3),'white')
        for i,(a,c) in enumerate(ims):
            r,cc=divmod(i,2); sheet.paste(a,(cc*2*w,r*h)); sheet.paste(c,(cc*2*w+w,r*h))
        sheet.save(f'{OUT}/figs.png'); print('got',list(got)); await b.close()
asyncio.run(main())
