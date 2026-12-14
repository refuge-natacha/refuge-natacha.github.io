import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
# Le cairn du jour (remplace le couteau suisse). Les cailloux du tas tremblent en continu :
# on force donc les clics (Playwright attend sinon qu'ils soient immobiles).
BOX="""(()=>{const sv=document.querySelector('#cairnsvg').getBoundingClientRect();
 const r=[...document.querySelectorAll('.stone path')].map(p=>p.getBoundingClientRect());
 return {out:r.filter(b=>b.left<sv.left-2||b.right>sv.right+2).length,
  pileR:Math.max(0,...[...document.querySelectorAll('.stone.pile path')].map(p=>p.getBoundingClientRect().right)),
  cairnL:Math.min(9999,...[...document.querySelectorAll('.stone:not(.pile) path')].map(p=>p.getBoundingClientRect().left))}})()"""
async def place_all(pg,ids,wait=700):
    for i in ids:
        await pg.click(f'.stone[data-i="{i}"]',force=True); await pg.wait_for_timeout(wait)
def check(cond,label,bad):
    if not cond: bad.append(label)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]; bad=[]
        ctx=await b.new_context(viewport={'width':1280,'height':800})
        pg=await ctx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(500)
        t1=await pg.text_content('#catitle'); print('1 fresh:',t1,'|',await pg.text_content('#cacount'),'| sub link:',await pg.text_content('#tocut'))
        check(t1=='6 cailloux dans le tas','1',bad)
        await pg.click('#tocut'); await pg.wait_for_timeout(900)
        top=await pg.evaluate("Math.round(document.querySelector('.cairn').getBoundingClientRect().top)"); print('2 link scrolls, cairn top:',top); check(abs(top)<4,'2',bad)
        await pg.click('#caedit'); await pg.fill('#cain-0','relance Durand'); await pg.fill('#cain-3',"l'imprimante, encore")
        labels=await pg.eval_on_selector_all('.stone text','e=>e.map(x=>x.textContent)'); print('3 labels:',labels)
        check('relance Durand' in labels and "l'imprimante, encore" in labels,'3',bad)
        await (await pg.query_selector('.cairn')).screenshot(path=f'{OUT}/ca_edit.png')
        await pg.reload(); await pg.wait_for_timeout(400)
        l0=await pg.eval_on_selector('.stone[data-i="0"] text','e=>e.textContent'); print('4 after reload label0:',l0); check(l0=='relance Durand','4',bad)
        await pg.click('#m-3')
        await pg.evaluate("document.querySelector('.cairn').scrollIntoView()")
        await place_all(pg,[3,0,5,1])
        geo=await pg.evaluate(BOX); print('   geometry while building:',geo); check(geo['out']==0 and geo['pileR']<geo['cairnL'],'geo-w',bad)
        await place_all(pg,[4,2],560)
        m=await pg.text_content('#camsg'); m2=await pg.text_content('#camsg2'); print('5 msg:',m,'|',m2); check('Bien posé' in m and 'trois minutes' in m,'5',bad)
        await pg.wait_for_timeout(1900)
        big=await pg.text_content('#big'); go=await pg.text_content('#go'); print('6 pause started:',big,'| scrollY',await pg.evaluate('scrollY'),'| go:',go); check(go.strip()=='Arrêter','6',bad)
        await pg.click('#go'); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('.cairn').scrollIntoView()")
        if await pg.is_visible('#carecapbtn'): await pg.click('#carecapbtn')
        rc=await pg.text_content('#carecap'); print('7 recap:',rc,'| month:',await pg.text_content('#camonth')); check('relance Durand' in rc,'7',bad)
        await (await pg.query_selector('.cairn')).screenshot(path=f'{OUT}/ca_done.png')
        await pg.reload(); await pg.wait_for_timeout(400)
        up=await pg.evaluate("document.querySelector('#camarm').classList.contains('up')")
        print('8 reload same day:',await pg.text_content('#camsg'),'| title',await pg.text_content('#catitle'),'| reset visible',await pg.is_visible('#careset'),'| marmot',up)
        check(await pg.text_content('#catitle')=='Cairn monté.' and up,'8',bad)
        await pg.evaluate("document.querySelector('.cairn').scrollIntoView()")
        await pg.click('#careset'); await pg.wait_for_timeout(900)
        st=await pg.evaluate("JSON.parse(localStorage.getItem('refuge-cairn'))")
        print('9 after reset:',await pg.text_content('#catitle'),'| log kept:',st['log'],'| month count',st['n']); check(st['n']==6 and len(st['log'])==6 and st['c']==[],'9',bad)
        # une pause après la remise à zéro (le soleil de la pause ne doit pas planter)
        await pg.evaluate('scrollTo(0,0)'); await pg.click('#go'); await pg.wait_for_timeout(1500); await pg.click('#go'); await pg.wait_for_timeout(200)
        print('9b pause after reset, errors so far:',len(errs)); check(not errs,'9b',bad)
        await pg.evaluate("document.querySelector('.cairn').scrollIntoView()")
        # clavier : Tab jusqu'à un caillou, Entrée le pose
        await pg.focus('.stone[data-i="5"]'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(800)
        foc=await pg.evaluate("document.activeElement.classList.contains('stone')")
        n=await pg.evaluate("JSON.parse(localStorage.getItem('refuge-cairn')).c.length"); print('10 keyboard place:',n,'| focus moved to next stone',foc); check(n==1 and foc,'10',bad)
        # mode aperçu : rien n'est enregistré
        await pg.goto(f'file://{INDEX}#jour-2027-03-03'); await pg.wait_for_timeout(400)
        await pg.evaluate("document.querySelector('.cairn').scrollIntoView()")
        await pg.click('.stone[data-i="1"]',force=True); await pg.wait_for_timeout(700)
        d=await pg.evaluate("JSON.parse(localStorage.getItem('refuge-cairn')).d"); print('11 preview saved?',d); check(d!='2027-03-03','11',bad)
        # téléphone : disposition verticale, tout reste dans le dessin
        for w,h,sky in [(390,844,'light'),(360,640,'dark')]:
            ph=await b.new_page(viewport={'width':w,'height':h},has_touch=True,is_mobile=True); ph.on('pageerror',lambda e:errs.append(str(e)))
            await ph.add_init_script(f"try{{localStorage.setItem('refuge-ciel','{sky}')}}catch(e){{}}")
            await ph.goto(f'file://{INDEX}'); await ph.wait_for_timeout(500)
            cls=await ph.get_attribute('#cairnsvg','class'); sub=await ph.evaluate("document.querySelector('#sub').getBoundingClientRect().height")
            await ph.evaluate("document.querySelector('.cairn').scrollIntoView()")
            await (await ph.query_selector('.cairn')).screenshot(path=f'{OUT}/ca_phone0_{w}_{sky}.png')
            await ph.click('#caedit'); await ph.fill('#cain-2','dossier Martin')
            await place_all(ph,[0,1,2])
            geo=await ph.evaluate(BOX)
            print(f'12 phone {w}: layout {cls} | cacount: {await ph.text_content("#cacount")} | sub line height {sub} | out of drawing {geo["out"]}')
            check(cls=='n' and geo['out']==0 and sub<30,'12-'+str(w),bad)
            await (await ph.query_selector('.cairn')).screenshot(path=f'{OUT}/ca_phone_{w}_{sky}.png')
            await place_all(ph,[3,4,5])
            await ph.wait_for_timeout(1900)
            geo=await ph.evaluate(BOX); print('   full cairn out of drawing:',geo['out']); check(geo['out']==0,'12b',bad)
            await ph.close()
        print('ECHEC '+' '.join(bad) if bad else 'tout bon')
        print('errors',errs); await b.close()
asyncio.run(main())
