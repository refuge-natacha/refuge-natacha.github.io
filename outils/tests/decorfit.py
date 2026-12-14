import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
DATES=['2026-12-08','2026-12-24','2027-02-03','2027-07-04','2027-10-02']
JS="""()=>{const r=s=>{const b=document.querySelector(s).getBoundingClientRect();return [Math.round(b.top),Math.round(b.height),Math.round(b.bottom)]};return {post:r('#post'),dock:r('.dock'),go:r('#go')}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        for w,h in [(360,640),(390,844),(1280,720)]:
            res=set()
            for d in DATES:
                for sky in ['light','dark']:
                    pg=await b.new_page(viewport={'width':w,'height':h}); pg.on('pageerror',lambda e:errs.append(str(e)))
                    await pg.add_init_script(f"try{{localStorage.setItem('refuge-ciel','{sky}')}}catch(e){{}}")
                    await pg.goto(f'file://{INDEX}#jour-{d}'); await pg.wait_for_timeout(300)
                    r=await pg.evaluate(JS); res.add((tuple(r['post']),tuple(r['dock'])))
                    if r['dock'][2]>h: print('OVERFLOW',w,h,d,sky,r)
                    await pg.click('#go'); await pg.wait_for_timeout(300); await pg.click('#go')
                    await pg.close()
            print(f'{w}x{h}','distinct post/dock layouts across dates:',len(res),sorted(res)[:3])
        # real today (no preview) records carnet; preview does not
        pg=await b.new_page(viewport={'width':1280,'height':720})
        await pg.goto(f'file://{INDEX}#jour-2027-07-04'); await pg.wait_for_timeout(300)
        print('preview cimes:',await pg.evaluate("localStorage.getItem('refuge-cimes')"))
        await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(300)
        print('real cimes:',await pg.evaluate("localStorage.getItem('refuge-cimes')"),'pk:',await pg.text_content('#post .pk'))
        print('errors',errs); await b.close()
asyncio.run(main())
