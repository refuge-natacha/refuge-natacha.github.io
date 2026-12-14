import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
# Le paysage se laisse toucher : drapeau, soleil/lune, refuge, étoile filante la nuit.
BUB="(()=>{const b=document.querySelector('.sbub');const r=b.getBoundingClientRect();return [b.classList.contains('on'),b.textContent,Math.round(r.left),Math.round(r.right),document.documentElement.scrollWidth]})()"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        for w,h,sky in [(1280,800,'light'),(1280,800,'dark'),(390,844,'light'),(360,640,'dark')]:
            pg=await b.new_page(viewport={'width':w,'height':h})
            await pg.add_init_script(f"try{{localStorage.setItem('refuge-ciel','{sky}')}}catch(e){{}}")
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(500)
            res=[]
            def chk(name,r):
                ok=r[0] and len(r[1])>5 and r[2]>=0 and r[3]<=w and r[4]<=w
                res.append(f"{name}:{'ok' if ok else 'ECHEC'}")
                return r[1]
            free=await pg.evaluate("(()=>{const r=document.querySelector('#flag .fhit').getBoundingClientRect();const e=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return !!(e&&e.closest('#flag'))})()")
            t1=''
            if free:
                await pg.click('#flag'); await pg.wait_for_timeout(350)
                t1=chk('drapeau',await pg.evaluate(BUB))
                wave=await pg.evaluate("document.querySelector('#flag').classList.contains('wave')")
                if not wave: res.append('vague:ECHEC')
            else: res.append('drapeau:sous le bandeau')
            if w>500:
                await pg.screenshot(path=f'{OUT}/bonus_{w}_{sky}.png')
            # soleil ou lune : on clique là où le disque est réellement visible
            pt=await pg.evaluate("(()=>{const r=document.querySelector('#sundisc').getBoundingClientRect();for(let dy=0;dy<r.height;dy+=4)for(let dx=0;dx<r.width;dx+=4){const x=r.left+dx,y=r.top+dy;const e=document.elementFromPoint(x,y);if(e&&e.closest('#sun'))return [x,y]}return null})()")
            if pt:
                await pg.mouse.click(pt[0],pt[1]); await pg.wait_for_timeout(350); t2=chk('astre',await pg.evaluate(BUB))
            else: res.append('astre:caché')
            vis=await pg.evaluate("(()=>{const r=document.querySelector('#cabin').getBoundingClientRect();return r.right>0&&r.left<innerWidth})()")
            if vis:
                await pg.click('#cabin'); await pg.wait_for_timeout(350); chk('refuge',await pg.evaluate(BUB))
                n=await pg.evaluate("document.querySelectorAll('#smoke .puff').length"); res.append(f'fumée:{n}')
            if sky=='dark':
                pt=await pg.evaluate("(()=>{for(let y=10;y<200;y+=6)for(let x=10;x<innerWidth;x+=12){const e=document.elementFromPoint(x,y);if(e&&(e.id==='lift'||e.closest('#stars')))return [x,y]}return null})()")
                if pt:
                    await pg.mouse.click(pt[0],pt[1]); await pg.wait_for_timeout(250)
                    n=await pg.evaluate("document.querySelectorAll('#stars .shoot').length"); chk('étoile',await pg.evaluate(BUB)); res.append(f'filante:{n}')
                    if w>500: await pg.screenshot(path=f'{OUT}/bonus_etoile_{w}.png')
                else: res.append('ciel:introuvable ECHEC')
            # les boutons du haut restent cliquables
            await pg.click('#night'); await pg.wait_for_timeout(200)
            print(f"{w}x{h} {sky}:",' '.join(res),'|',t1)
            await pg.close()
        print('errors',errs); await b.close()
asyncio.run(main())
