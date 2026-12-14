import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
JS="""()=>{const r=s=>{const b=document.querySelector(s).getBoundingClientRect();return [Math.round(b.top),Math.round(b.height)]};return {go:r('#go'),dock:r('.dock'),post:r('#post'),card:r('.motcard'),big:r('#big')}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        for w,h in [(1280,720),(768,1024),(390,844),(375,667),(360,640)]:
            for sky in ['light','dark']:
                pg=await b.new_page(viewport={'width':w,'height':h})
                await pg.add_init_script(f"try{{localStorage.setItem('refuge-ciel','{sky}')}}catch(e){{}}")
                pg.on('pageerror',lambda e:errs.append(str(e)))
                await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(400)
                a=await pg.evaluate(JS)
                await pg.click('#m-5'); m=await pg.evaluate(JS)
                await pg.click('#go'); await pg.wait_for_timeout(1300); r=await pg.evaluate(JS)
                await pg.click('#go'); await pg.wait_for_timeout(400); e=await pg.evaluate(JS)
                same=all(a[k]==m[k]==r[k]==e[k] for k in ['go','dock','post','card'])
                print(f"{w}x{h} {sky}", 'stable' if same else f'MOVES idle{a["go"]} mode{m["go"]} run{r["go"]} end{e["go"]} post {a["post"]} {e["post"]}', 'go bottom',a['go'][0]+a['go'][1],'<=',h)
                if sky=='dark' and w in (390,1280): await pg.screenshot(path=f'{OUT}/final_{w}_{sky}.png',full_page=True)
                await pg.close()
        print('errors',errs); await b.close()
asyncio.run(main())
