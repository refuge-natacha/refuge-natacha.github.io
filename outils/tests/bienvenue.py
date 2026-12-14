import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
# Mot d'accueil : visible à la première visite seulement, se ferme (bouton, Échap), ne revient pas.
# Les autres tests ne le voient pas (navigator.webdriver) ; ici on se fait passer pour un vrai navigateur.
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        for w,h,sky,how in [(390,844,'light','bouton'),(360,640,'dark','echap'),(1280,800,'light','bouton'),(1280,800,'dark','echap')]:
            ctx=await b.new_context(viewport={'width':w,'height':h})
            await ctx.add_init_script(f"Object.defineProperty(navigator,'webdriver',{{get:()=>false}});try{{localStorage.setItem('refuge-ciel','{sky}')}}catch(e){{}}")
            pg=await ctx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(1100)
            vis=await pg.is_visible('#bienv'); foc=await pg.evaluate('document.activeElement.id'); inert=await pg.evaluate("document.querySelector('main').inert")
            fits=await pg.evaluate("(()=>{const r=document.querySelector('.bcard').getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=innerHeight})()")
            await pg.screenshot(path=f'{OUT}/bienvenue_{w}_{sky}.png')
            if how=='bouton': await pg.click('#bgo')
            else: await pg.keyboard.press('Escape')
            await pg.wait_for_timeout(200)
            gone=await pg.is_hidden('#bienv'); inert2=await pg.evaluate("document.querySelector('main').inert"); saved=await pg.evaluate("localStorage.getItem('refuge-bienvenue')")
            await pg.reload(); await pg.wait_for_timeout(600); again=await pg.is_visible('#bienv')
            ok=vis and foc=='bgo' and inert and gone and not inert2 and saved and not again
            print(f"{w}x{h} {sky}: visible {vis} focus {foc} tient à l'écran {fits} | fermé ({how}) {gone} | gardé {saved} | revient {'oui' if again else 'non'}",'OK' if ok else 'ECHEC')
            await ctx.close()
        print('errors',errs); await b.close()
asyncio.run(main())
