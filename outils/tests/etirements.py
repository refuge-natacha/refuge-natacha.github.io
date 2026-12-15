import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio, datetime
from playwright.async_api import async_playwright
# Pantins d'étirement : chaque exercice, en séance guidée (ordinateur et téléphone, jour et nuit).
NEED=['nuque','menton','yeux','machoire','epaules','poitrine','dos','flanc','sommet','poignets','mains']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]; bad=[]
        for w,h,sky in [(1280,800,'light'),(390,844,'dark')]:
            pg=await b.new_page(viewport={'width':w,'height':h})
            await pg.add_init_script(f"try{{localStorage.setItem('refuge-ciel','{sky}')}}catch(e){{}}")
            pg.on('pageerror',lambda e:errs.append(str(e)))
            done=set()
            for d in range(0,150):
                if len(done)==len(NEED): break
                day=(datetime.date(2027,1,1)+datetime.timedelta(days=d)).isoformat()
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
                    tm=await pg.text_content('#stime'); rep=await pg.evaluate("document.querySelector('#stime').classList.contains('rep')")
                    if rep and tm!='1 / 5': bad.append(k+' répétitions'); print('  répétition affichée :',tm)
                    await pg.screenshot(path=f'{OUT}/et_{k}_{w}_{sky}.png')
                    await pg.click('#sskip'); await pg.wait_for_timeout(1500)
                    pose2=await pg.get_attribute('#sfig .fig','data-pose'); b2=await pg.eval_on_selector('#sfig .fig','e=>e.innerHTML')
                    await pg.click('#sstop'); await pg.wait_for_timeout(200)
                    empty=await pg.eval_on_selector('#sfig','e=>e.innerHTML===""')
                    ok=card>200 and len(a)>200 and 'NaN' not in a+a2+b2 and a!=a2 and empty
                    print(f'{w} {sky} {k}: card {card} | figure {len(a)} car. | bouge {a!=a2} | poses {pose}->{pose2} | vidée à la fermeture {empty}','OK' if ok else 'ECHEC')
                    if not ok: bad.append(k)
            if len(done)<len(NEED): bad.append('exercices manquants'); print('manquants',set(NEED)-done)
            await pg.close()
        # enchaînement : annonce « Ensuite », compteur du mois, aperçu sans enregistrement
        pg=await b.new_page(viewport={'width':1280,'height':800}); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(400)
        ks=await pg.eval_on_selector_all('#scards .card','e=>e.map(x=>x.dataset.k)')
        grp=await pg.evaluate("ks=>ks.map(k=>({nuque:'h',menton:'h',yeux:'h',machoire:'h',poignets:'m',mains:'m'})[k]||'b')",ks)
        print('aujourd hui :',ks,grp); 
        if grp[0]!='b' or grp[1]!='h' or len(set(ks))!=3: bad.append('choix du jour')
        await pg.click('#schain'); await pg.wait_for_timeout(300)
        NSTEP={'nuque':2,'menton':10,'yeux':2,'machoire':10,'epaules':10,'poitrine':10,'dos':2,'flanc':2,'sommet':2,'poignets':4,'mains':10}
        for i in range(NSTEP[ks[0]]-1):
            await pg.click('#sskip'); await pg.wait_for_timeout(120)
        nx=''
        for i in range(90):
            nx=await pg.text_content('#snext')
            if nx: break
            await pg.wait_for_timeout(200)
        print('annonce avant la fin du 1er :',nx,'| encore au 1er :',await pg.text_content('#sct'))
        for i in range(40):
            if await pg.text_content('#stime')=='✓': break
            await pg.click('#sskip'); await pg.wait_for_timeout(120)
        nx2=await pg.text_content('#snext'); month=await pg.text_content('#smonth')
        print('annonce :',nx,'| fin :',nx2,'| section :',month)
        if not nx.startswith('Ensuite'): bad.append('ensuite')
        if not month.startswith('3 étirements'): bad.append('compteur')
        await pg.keyboard.press('Escape')
        await pg.goto(f'file://{INDEX}#jour-2027-03-03'); await pg.wait_for_timeout(400)
        await pg.click('#scards .card button')
        for i in range(12):
            if await pg.text_content('#stime')=='✓': break
            await pg.click('#sskip'); await pg.wait_for_timeout(100)
        st=await pg.evaluate("localStorage.getItem('refuge-etir')"); print('après aperçu :',st)
        if '"n":3' not in st: bad.append('apercu')
        await pg.close()
        print('ECHEC '+' '.join(bad) if bad else 'tout bon')
        print('errors',errs); await b.close()
asyncio.run(main())
