import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
# Planche des pantins d'étirement : pour chaque exercice, repos / position 1 / position 2.
# Utilise window.__figsvg(k,i) exposé par la page (i = -1 pour le repos).
KS=['nuque','menton','yeux','machoire','epaules','poitrine','dos','flanc','sommet','poignets','mains']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        for sky in ['light','dark']:
            pg=await b.new_page(viewport={'width':840,'height':2000})
            await pg.add_init_script(f"try{{localStorage.setItem('refuge-ciel','{sky}')}}catch(e){{}}")
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(400)
            await pg.evaluate("""ks=>{const d=document.createElement('div');d.id='figtest';
              d.style.cssText='position:fixed;inset:0;z-index:999;background:var(--bg);display:grid;grid-template-columns:repeat(3,260px);gap:8px;padding:8px;align-content:start';
              d.innerHTML=ks.flatMap(k=>[-1,0,1].map(i=>`<div class="card" style="padding:6px">${window.__figsvg(k,i)}</div>`)).join('');
              document.body.appendChild(d)}""",KS)
            await pg.wait_for_timeout(150)
            await (await pg.query_selector('#figtest')).screenshot(path=f'{OUT}/figs{"" if sky=="light" else "_nuit"}.png')
            await pg.close()
        print('errors',errs); await b.close()
asyncio.run(main())
