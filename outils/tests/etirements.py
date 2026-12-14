import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
# Pantins d'étirement : chaque exercice, en séance guidée (ordinateur et téléphone, jour et nuit).
NEED=['nuque','epaules','poitrine','dos','yeux','poignets']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]; bad=[]
        for w,h,sky in [(1280,800,'light'),(390,844,'dark')]:
            pg=await b.new_page(viewport={'width':w,'height':h})
            await pg.add_init_script(f"try{{localStorage.setItem('refuge-ciel','{sky}')}}catch(e){{}}")
            pg.on('pageerror',lambda e:errs.append(str(e)))
            done=set()
            for d in range(1,60):
                if len(done)==6: break
                day=f'2027-01-{d:02d}' if d<=31 else f'2027-02-{d-31:02d}'
                await pg.goto(f'file://{INDEX}#jour-{day}'); await pg.wait_for_timeout(250)
                ks=await pg.eval_on_selector_all('#scards .card','e=>e.map(x=>x.dataset.k)')
                for i,k in enumerate(ks):
                    if k in done: continue
                    done.add(k)
                    card=await pg.eval_on_selector_all('#scards .card .fig','(e,i)=>e[i].innerHTML.length',i)
                    btn=(await pg.query_selector_all('#scards .card button'))[i]
                    await btn.click(); await pg.wait_for_timeout(1500)
                    a=await pg.eval_on_selector('#sfig .fig','e=>e.innerHTML')
                    await pg.wait_for_timeout(400)
                    a2=await pg.eval_on_selector('#sfig .fig','e=>e.innerHTML')
                    pose=await pg.get_attribute('#sfig .fig','data-pose')
                    await pg.screenshot(path=f'{OUT}/et_{k}_{w}_{sky}.png')
                    await pg.click('#sskip'); await pg.wait_for_timeout(1500)
                    pose2=await pg.get_attribute('#sfig .fig','data-pose'); b2=await pg.eval_on_selector('#sfig .fig','e=>e.innerHTML')
                    await pg.click('#sstop'); await pg.wait_for_timeout(200)
                    empty=await pg.eval_on_selector('#sfig','e=>e.innerHTML===""')
                    ok=card>200 and len(a)>200 and 'NaN' not in a+a2+b2 and a!=a2 and empty
                    print(f'{w} {sky} {k}: card {card} | figure {len(a)} car. | bouge {a!=a2} | poses {pose}->{pose2} | vidée à la fermeture {empty}','OK' if ok else 'ECHEC')
                    if not ok: bad.append(k)
            if len(done)<6: bad.append('exercices manquants'); print('manquants',set(NEED)-done)
            await pg.close()
        print('ECHEC '+' '.join(bad) if bad else 'tout bon')
        print('errors',errs); await b.close()
asyncio.run(main())
