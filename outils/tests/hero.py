import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
VP=[(1280,800),(1440,900),(1280,660),(1024,700),(720,900),(390,844),(390,700),(360,640)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        for w,h in VP:
            pg=await b.new_page(viewport={'width':w,'height':h})
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(500)
            # worst case: longest joke
            if await pg.is_visible('#k-blague'): await pg.click('#k-blague')
            r=await pg.evaluate("""()=>{const q=s=>document.querySelector(s).getBoundingClientRect();return {go:q('#go').bottom,dock:q('.dock').bottom,card:q('.motcard').bottom,cardTop:q('.motcard').top,state:q('.state').top,scene:q('#scene').height,sw:document.documentElement.scrollWidth}}""")
            ok=r['dock']<=h and r['card']<=r['state']
            print(f"{w}x{h}",'dock',round(r['dock']),'scene',round(r['scene']),'card',round(r['cardTop']),'-',round(r['card']),'state',round(r['state']),'sw',r['sw'],'OK' if ok else '<<< CHECK')
            await pg.screenshot(path=f'{OUT}/hero_{w}x{h}.png')
        print('errors',errs); await b.close()
asyncio.run(main())
