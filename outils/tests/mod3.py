import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        pg=await b.new_page(viewport={'width':1280,'height':800}); pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(600)
        print('stretches today:',await pg.eval_on_selector_all('#scards .card','e=>e.map(x=>x.dataset.k)'),'|',await pg.text_content('#schain'))
        await pg.evaluate("document.querySelector('.str').scrollIntoView()"); await pg.wait_for_timeout(400)
        await (await pg.query_selector('.str')).screenshot(path=f'{OUT}/m3_str.png')
        await pg.click('#schain'); await pg.wait_for_timeout(700)
        print('overlay:',await pg.is_visible('#sfocus'),'|',await pg.text_content('#sct'),'|',await pg.text_content('#stitle'),'|',await pg.text_content('#sstep'),'| t',await pg.text_content('#stime'),'| title',await pg.title())
        await pg.screenshot(path=f'{OUT}/m3_focus.png')
        await pg.click('#sskip'); await pg.wait_for_timeout(1000)
        print('after skip:',await pg.text_content('#sstep'),'pose',await pg.get_attribute('#sfig .fig','data-pose'))
        for i in range(30):
            if await pg.text_content('#stime')=='✓': break
            await pg.click('#sskip'); await pg.wait_for_timeout(150)
        print('end:',await pg.text_content('#sstep'),'| btn',await pg.text_content('#sstop'),'| title',await pg.title())
        await pg.keyboard.press('Escape'); print('closed:',await pg.is_hidden('#sfocus'),'focus',await pg.evaluate('document.activeElement.id'))
        # echo
        await pg.evaluate("document.querySelector('.echo').scrollIntoView()")
        await pg.fill('#etext','Encore une réunion qui aurait pu être un mail, Julien !')
        await pg.press('#etext','Enter'); await pg.wait_for_timeout(1500)
        print('echo btn:',await pg.text_content('#eshout'),'| e0 blur:',await pg.evaluate("getComputedStyle(document.querySelector('#e0')).filter"),'| e1',await pg.text_content('#e1'))
        await pg.wait_for_timeout(2000); print('e2',await pg.text_content('#e2'),'| e3',await pg.text_content('#e3'))
        await pg.wait_for_timeout(1800); print('bubble:',await pg.text_content('#mbub'))
        await pg.wait_for_timeout(3000)
        print('done:',await pg.text_content('#edone'),'| teams',await pg.is_visible('#eteams'),await pg.text_content('#etq'),'| count',await pg.text_content('#eavale'),'| btn',await pg.text_content('#eshout'))
        await (await pg.query_selector('.echo')).screenshot(path=f'{OUT}/m3_echo.png')
        # punctuation edge
        await pg.fill('#etext','Ça suffit !'); await pg.press('#etext','Enter'); await pg.wait_for_timeout(3400); print('punct e3:',await pg.text_content('#e3'))
        # phone
        ph=await b.new_page(viewport={'width':390,'height':844}); ph.on('pageerror',lambda e:errs.append(str(e)))
        await ph.goto(f'file://{INDEX}'); await ph.wait_for_timeout(500)
        await ph.click('#scards .card button'); await ph.wait_for_timeout(600)
        await ph.screenshot(path=f'{OUT}/m3_focus_phone.png'); await ph.click('#sstop')
        print('errors',errs); await b.close()
asyncio.run(main())
