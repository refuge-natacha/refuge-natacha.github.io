import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        for w,h in [(390,844),(375,667),(360,640),(700,900)]:
            for sky in ['light','dark']:
                pg=await b.new_page(viewport={'width':w,'height':h})
                await pg.add_init_script(f"try{{localStorage.setItem('refuge-ciel','{sky}')}}catch(e){{}}")
                pg.on('pageerror',lambda e:errs.append(str(e)))
                await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(500)
                if sky=='light': await pg.screenshot(path=f'{OUT}/tz_{w}_{sky}.png')
                rects=set();over=0;fs=[]
                await pg.click('#mteaser'); await pg.wait_for_timeout(200)
                if sky=='light' and w==390: await pg.screenshot(path=f'{OUT}/tz_{w}_sheet.png')
                for k,N in [('mot',75),('blague',56),('citation',36)]:
                    await pg.click(f'#k-{k}')
                    for i in range(N):
                        if k=='blague' and await pg.is_visible('#reveal'): await pg.click('#reveal')
                        r=await pg.evaluate("()=>{const m=document.querySelector('#mbody'),c=document.querySelector('.motcard').getBoundingClientRect();return [m.scrollHeight,m.clientHeight,parseFloat(m.style.fontSize),Math.round(c.height),Math.round(c.top)]}")
                        rects.add((r[3],r[4]));fs.append(r[2])
                        if r[0]>r[1]+1: over+=1
                        await pg.click('#next')
                await pg.keyboard.press('Escape'); await pg.wait_for_timeout(100)
                closed=await pg.evaluate("!document.querySelector('.motcard').classList.contains('open')")
                tz=set()
                for i in range(30):
                    await pg.click('#mteaser'); await pg.click('#next'); await pg.click('#mclose')
                    tz.add(tuple(await pg.evaluate("()=>{const r=document.querySelector('#mteaser').getBoundingClientRect(),q=document.querySelector('#post').getBoundingClientRect(),d=document.querySelector('.dock').getBoundingClientRect();return [Math.round(r.top),Math.round(r.height),Math.round(q.top),Math.round(d.top)]}")))
                focus=await pg.evaluate('document.activeElement.id')
                await pg.click('#go'); await pg.wait_for_timeout(600); hid=await pg.evaluate("getComputedStyle(document.querySelector('#mteaser')).visibility")
                print(f"{w}x{h} {sky}: sheet rects {rects} overflow {over} font {min(fs)}-{max(fs)} | esc closes {closed} | teaser/post/dock positions {tz} | focus back {focus} | teaser during pause {hid}")
                await pg.close()
        print('errors',errs); await b.close()
asyncio.run(main())
