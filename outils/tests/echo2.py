import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        for w,name,sky in [(1280,'d','light'),(390,'p','dark')]:
            pg=await b.new_page(viewport={'width':w,'height':900})
            await pg.add_init_script(f"try{{localStorage.setItem('refuge-ciel','{sky}')}}catch(e){{}}")
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(400)
            v=await pg.query_selector('.valley'); await v.scroll_into_view_if_needed()
            await v.screenshot(path=f'{OUT}/v_{name}_0.png')
            await pg.fill('#etext','Encore une réunion qui aurait pu être un mail'); await pg.click('#eshout')
            for t,lab in [(800,'1'),(900,'2'),(1300,'3'),(1000,'4'),(2000,'5')]:
                await pg.wait_for_timeout(t); await v.screenshot(path=f'{OUT}/v_{name}_{lab}.png')
            await pg.wait_for_timeout(3500); print(name,'final:',await pg.text_content('#edone'))
        print('errors',errs); await b.close()
asyncio.run(main())
