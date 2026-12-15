import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
# Le cri de la vallée : la montagne répète le bon mot, l'entend de travers, la marmotte commente,
# le compteur avance, la voix ne parle que si un son est choisi, rien ne sort du cadre sur téléphone.
# speechSynthesis est remplacé par un espion (on ne peut pas écouter dans un test).
SPY="""window.__said=[];try{Object.defineProperty(window,'speechSynthesis',{configurable:true,value:{
  getVoices:()=>[{lang:'fr-FR',name:'Test'}],speak:u=>window.__said.push([u.text,+u.volume.toFixed(2),u.pitch]),cancel:()=>{}}})}catch(e){}"""
CASES=[("Encore une réunion qui aurait pu être un mail","mail","ail"),
       ("Le comité de direction a encore changé la priorité","priorité",None),
       ("Trois visios d'affilée sans pause","visios","bisons"),
       ("Qui a cassé l'imprimante","imprimante","menthe")]
async def shout(pg,t):
    await pg.fill('#etext',t); await pg.press('#etext','Enter')
    await pg.wait_for_timeout(1700); e1=await pg.text_content('#e1')
    await pg.wait_for_timeout(2300); e3=await pg.text_content('#e3')
    await pg.wait_for_timeout(2500); bub=await pg.text_content('#mbub')
    await pg.wait_for_function("!document.querySelector('#eshout').disabled",timeout=9000)
    return e1,e3,bub
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]; bad=[]
        def check(c,lab):
            if not c: bad.append(lab)
        pg=await b.new_page(viewport={'width':1280,'height':900})
        await pg.add_init_script(SPY); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(400)
        await pg.evaluate("document.querySelector('.echo').scrollIntoView()")
        # vide : rien ne se passe
        await pg.fill('#etext','   !!! '); await pg.press('#etext','Enter'); await pg.wait_for_timeout(300)
        check(await pg.text_content('#eshout')=='Crier dans la vallée' and await pg.text_content('#eavale')=='','vide')
        for i,(t,tw,hw) in enumerate(CASES):
            e1,e3,bub=await shout(pg,t)
            heard=e3.replace('…','').replace('?','').strip()
            ok=tw in e1 and '?' in e3 and heard and ('« '+heard+' »') in bub.replace(' ',' ') and (hw is None or heard==hw)
            print(f'{t} => e1 [{e1}] e3 [{e3}] | {bub}','OK' if ok else 'ECHEC'); check(ok,'cas'+str(i))
        cnt=await pg.text_content('#eavale'); print('compteur:',cnt); check(cnt.startswith('4 agacements'),'compteur')
        print('teams:',await pg.is_visible('#eteams'),await pg.text_content('#etq')); check(await pg.is_visible('#eteams'),'teams')
        said=await pg.evaluate('window.__said'); print('voix en silence:',said); check(said==[],'voix silence')
        # un son choisi : la montagne parle, de plus en plus bas, la dernière fois en question
        await pg.evaluate("document.querySelector('.sopt[data-s=\"vent\"]').click()"); await pg.wait_for_timeout(200)
        await shout(pg,'Encore une réunion qui aurait pu être un mail')
        said=await pg.evaluate('window.__said'); print('voix avec son:',said)
        check(len(said)==3 and said[0][0]=='mail' and said[2][0]=='ail ?' and said[0][1]>said[1][1] and said[2][2]>1,'voix son')
        await pg.evaluate("document.querySelector('.sopt[data-s=\"silence\"]').click()")
        # double envoi ignoré pendant que la vallée répond
        await pg.fill('#etext','premier'); await pg.press('#etext','Enter'); await pg.wait_for_timeout(200)
        dis=await pg.is_disabled('#eshout'); print('bouton bloqué pendant le cri:',dis); check(dis,'bloque')
        await pg.wait_for_function("!document.querySelector('#eshout').disabled",timeout=12000)
        await pg.close()
        # téléphone, nuit : rien ne sort du cadre, mot très long
        pg=await b.new_page(viewport={'width':360,'height':740},color_scheme='dark')
        await pg.add_init_script(SPY); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(400)
        await pg.evaluate("document.querySelector('.echo').scrollIntoView()")
        await pg.fill('#etext','Tout ça est anticonstitutionnellement déprimant et procrastinatoire'); await pg.press('#etext','Enter')
        outs=[]
        for ms in [1500,1100,1100]:
            await pg.wait_for_timeout(ms)
            outs+=await pg.evaluate("""()=>{const v=document.querySelector('.valley').getBoundingClientRect();
              return [1,2,3].map(i=>document.querySelector('#e'+i)).filter(e=>+getComputedStyle(e).opacity>.05).map(e=>{const r=e.getBoundingClientRect();
              return (r.left<v.left-1||r.right>v.right+1)?e.id+' '+e.textContent:null}).filter(Boolean)}""")
        await (await pg.query_selector('.valley')).screenshot(path=f'{OUT}/echo_phone.png')
        print('hors cadre:',outs); check(not outs,'cadre')
        await pg.wait_for_function("!document.querySelector('#eshout').disabled",timeout=12000)
        # aperçu d'un autre jour : le compteur n'avance pas
        st0=await pg.evaluate("localStorage.getItem('refuge-echo')")
        await pg.goto(f'file://{INDEX}#jour-2027-03-03'); await pg.wait_for_timeout(400)
        await shout(pg,'test aperçu')
        st=await pg.evaluate("localStorage.getItem('refuge-echo')"); print('aperçu, stockage avant/après:',st0,st); check(st==st0,'apercu')
        print('ECHEC '+' '.join(bad) if bad else 'tout bon')
        print('errors',errs); await b.close()
asyncio.run(main())
