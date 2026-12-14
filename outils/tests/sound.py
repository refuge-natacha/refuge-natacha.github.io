import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        for w,h in [(1440,900),(1280,720),(1024,600),(768,1024),(700,900),(390,844),(360,640)]:
            pg=await b.new_page(viewport={'width':w,'height':h}); pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.add_init_script("try{localStorage.setItem('refuge-ciel','light')}catch(e){}")
            await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(400)
            grp=await pg.is_visible('.sndgrp'); btn=await pg.is_visible('#snd')
            d=await pg.evaluate("()=>{const r=document.querySelector('.dock').getBoundingClientRect(),g=document.querySelector('.dsub').getBoundingClientRect();return [Math.round(r.bottom),Math.round(g.height)]}")
            line=f"{w}x{h} segmented:{grp} menu-button:{btn} dock bottom {d[0]} (<= {h}: {d[0]<=h}) dsub height {d[1]}"
            if grp:
                await pg.click('.sopt[data-s="ruisseau"]'); a=await pg.get_attribute('.sopt[data-s="ruisseau"]','aria-checked')
                line+=f" | pick ruisseau -> {a}"
                if w==1280: await (await pg.query_selector('.dock')).screenshot(path=f'{OUT}/snd_desk.png')
            if btn:
                await pg.click('#snd'); op=await pg.is_visible('#sndpop'); foc=await pg.evaluate('document.activeElement.dataset.s')
                if w==390: await pg.screenshot(path=f'{OUT}/snd_phone.png')
                await pg.keyboard.press('ArrowDown'); await pg.keyboard.press('Enter')
                after=await pg.text_content('#snd'); closed=await pg.is_hidden('#sndpop')
                await pg.click('#snd'); await pg.mouse.click(10,400); outside=await pg.is_hidden('#sndpop')
                await pg.click('#snd'); await pg.keyboard.press('Escape'); esc=await pg.is_hidden('#sndpop'); f2=await pg.evaluate('document.activeElement.id')
                line+=f" | menu opens {op}, focus on {foc}, keyboard pick -> '{after.strip()}', closes {closed}, outside-click closes {outside}, Esc closes {esc}, focus back {f2}"
            await pg.reload(); await pg.wait_for_timeout(300)
            rem=await pg.evaluate('document.querySelector(".popt[aria-checked=true]").dataset.s')
            line+=f" | remembered: {rem}"
            print(line); await pg.close()
        print('errors',errs); await b.close()
asyncio.run(main())
