import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
# Le couloir des sollicitations : ouverture, compte à rebours, déplacement, fin, record, fermeture.
# window.__JEU_S raccourcit la partie à 6 s pour le test.
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        for w,h,sky in [(1280,800,'light'),(1280,800,'dark'),(390,844,'light'),(360,640,'dark')]:
            pg=await b.new_page(viewport={'width':w,'height':h},has_touch=w<500)
            await pg.add_init_script(f"window.__JEU_S=6;try{{localStorage.setItem('refuge-ciel','{sky}')}}catch(e){{}}")
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(400)
            await pg.click('#jgo'); await pg.wait_for_timeout(300)
            op=await pg.is_visible('#jo'); foc=await pg.evaluate('document.activeElement.id')
            inert=await pg.evaluate("document.querySelector('main').inert")
            await pg.wait_for_timeout(2900)
            # déplacement au clavier puis au doigt / à la souris
            x0=await pg.evaluate("document.querySelector('#jalt').textContent")
            await pg.keyboard.down('ArrowLeft'); await pg.wait_for_timeout(500); await pg.keyboard.up('ArrowLeft')
            if w<500:
                await pg.touchscreen.tap(w-30,h-100)
            else:
                await pg.mouse.move(w*0.7,h*0.6)
            await pg.wait_for_timeout(1200)
            await pg.screenshot(path=f'{OUT}/jeu_{w}_{sky}.png')
            await pg.wait_for_timeout(4200)
            end=await pg.is_visible('#jend'); res=await pg.text_content('#jres'); verd=await pg.text_content('#jverd'); st=await pg.text_content('#jstats'); rec=await pg.text_content('#jrec')
            foc2=await pg.evaluate('document.activeElement.id')
            saved=await pg.evaluate("localStorage.getItem('refuge-jeu')")
            # débordement de la carte de fin
            ov=await pg.evaluate("(()=>{const c=document.querySelector('.jcard').getBoundingClientRect();return c.right>innerWidth+1||c.left<-1})()")
            await pg.screenshot(path=f'{OUT}/jeu_fin_{w}_{sky}.png')
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
            closed=await pg.is_hidden('#jo'); foc3=await pg.evaluate('document.activeElement.id'); best=await pg.text_content('#jbest')
            inert2=await pg.evaluate("document.querySelector('main').inert")
            ok=op and foc=='jclose' and inert and end and foc2=='jagain' and saved and closed and foc3=='jgo' and not inert2 and not ov and res.endswith(' m')
            print(f"{w}x{h} {sky}: open {op} focus {foc} | {x0} -> {res} | {verd} | {st} | {rec} | saved {saved} | closed {closed} focus {foc3} | {best}", 'OK' if ok else 'ECHEC')
            await pg.close()
        print('errors',errs); await b.close()
asyncio.run(main())
