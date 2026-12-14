import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        ctx=await b.new_context(viewport={'width':1280,'height':800})
        pg=await ctx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(500)
        print('1 fresh:',await pg.text_content('#ktitle'),'|',await pg.text_content('#kcount'),'| sub link:',await pg.text_content('#tocut'))
        await pg.click('#tocut'); await pg.wait_for_timeout(900)
        print('2 link scrolls, knife top:',await pg.evaluate("Math.round(document.querySelector('.knife').getBoundingClientRect().top)"))
        await pg.click('#kedit'); await pg.fill('#kin-0','relance Durand'); await pg.fill('#kin-3',"l'imprimante, encore")
        print('3 labels:',await pg.eval_on_selector_all('.blade text','e=>e.map(x=>x.textContent)'))
        await (await pg.query_selector('.knife')).screenshot(path=f'{OUT}/k2_edit.png')
        await pg.reload(); await pg.wait_for_timeout(400)
        print('4 after reload label0:',await pg.eval_on_selector('.blade[data-i="0"] text','e=>e.textContent'))
        await pg.click('#m-3')
        await pg.evaluate("document.querySelector('.knife').scrollIntoView()")
        for i in range(6):
            await pg.click(f'.blade[data-i="{i}"] .steel',force=True); await pg.wait_for_timeout(550)
        print('5 msg:',await pg.text_content('#kmsg'),'|',await pg.text_content('#kmsg2'))
        await pg.wait_for_timeout(1900)
        print('6 pause started:',await pg.text_content('#big'),'| scrollY',await pg.evaluate('scrollY'),'| go:',await pg.text_content('#go'))
        await pg.click('#go'); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('.knife').scrollIntoView()")
        await pg.click('#krecapbtn') if await pg.is_visible('#krecapbtn') else None
        print('7 recap:',await pg.text_content('#krecap'))
        await (await pg.query_selector('.knife')).screenshot(path=f'{OUT}/k2_done.png')
        await pg.reload(); await pg.wait_for_timeout(400)
        print('8 reload same day:',await pg.text_content('#kmsg'),'| title',await pg.text_content('#ktitle'),'| reset visible',await pg.is_visible('#kreset'))
        await pg.evaluate("document.querySelector('.knife').scrollIntoView()")
        await pg.click('#kreset'); await pg.wait_for_timeout(700)
        print('9 after reset:',await pg.text_content('#ktitle'),'| log kept:',await pg.evaluate("JSON.parse(localStorage.getItem('refuge-couteau')).log"))
        # preview mode does not save
        await pg.goto(f'file://{INDEX}#jour-2027-03-03'); await pg.wait_for_timeout(400)
        await pg.evaluate("document.querySelector('.knife').scrollIntoView()")
        await pg.click('.blade[data-i="1"] .steel',force=True); await pg.wait_for_timeout(600)
        print('10 preview saved?',await pg.evaluate("JSON.parse(localStorage.getItem('refuge-couteau')).d"))
        # phone
        ph=await b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True); ph.on('pageerror',lambda e:errs.append(str(e)))
        await ph.goto(f'file://{INDEX}'); await ph.wait_for_timeout(500)
        print('11 phone kcount:',await ph.text_content('#kcount'),'| tocut fits one line:',await ph.evaluate("document.querySelector('#sub').getBoundingClientRect().height"))
        await ph.evaluate("document.querySelector('.knife').scrollIntoView()")
        await ph.click('#kedit'); await ph.fill('#kin-2','dossier Martin')
        print('12 phone chip2:',await ph.text_content('#kchips button[data-i="2"]'))
        await (await ph.query_selector('.knife')).screenshot(path=f'{OUT}/k2_phone.png')
        print('errors',errs); await b.close()
asyncio.run(main())
