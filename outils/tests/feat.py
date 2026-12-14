import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        for w,h,name,sch in [(1280,900,'fd','light'),(390,844,'fp','light'),(1280,900,'fn','dark')]:
            pg=await b.new_page(viewport={'width':w,'height':h},color_scheme=sch)
            pg.on('pageerror',lambda e:errs.append(name+': '+str(e)))
            pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
            await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(600)
            print(name,'peak:',await pg.text_content('#peakName'),await pg.text_content('#peakAlt'),'scrollW',await pg.evaluate('document.documentElement.scrollWidth'))
            await (await pg.query_selector('#scene')).screenshot(path=f'{OUT}/{name}_scene.png')
            k=await pg.query_selector('.knife'); await k.scroll_into_view_if_needed()
            await k.screenshot(path=f'{OUT}/{name}_knife0.png')
            if name=='fd':
                labels=await pg.eval_on_selector_all('.blade text','e=>e.map(x=>x.textContent)'); print('labels',labels)
                for i in range(6):
                    await pg.click(f'.blade[data-i="{i}"] .steel',force=True); await pg.wait_for_timeout(550)
                print('title:',await pg.text_content('#ktitle'))
                await pg.wait_for_timeout(3000)
                print('msg:',await pg.text_content('#kmsg'),'|',await pg.text_content('#kmsg2'))
                await k.screenshot(path=f'{OUT}/{name}_knife1.png')
                await pg.evaluate('scrollTo(0,0)'); await pg.click('#go'); await pg.wait_for_timeout(300); await pg.click('#go'); await pg.click('#signBtn'); await pg.wait_for_timeout(1200)
                print('sign visible:',await pg.is_visible('#sign'),'time:',await pg.text_content('#signTime'))
                await pg.screenshot(path=f'{OUT}/sign.png')
                await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200); print('sign after esc hidden:',await pg.is_hidden('#sign'))
                await pg.click('#kreset'); await pg.wait_for_timeout(800); print('after reset:',await pg.text_content('#ktitle'))
                await pg.evaluate('scrollTo(0,0)'); await pg.click('#post'); await pg.wait_for_timeout(300)
                print('carnet:',await pg.text_content('#cstats'))
                await pg.screenshot(path=f'{OUT}/carnet.png')
                await pg.click('#cclose')
        print('errors',errs); await b.close()
asyncio.run(main())
