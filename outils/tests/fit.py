import os
HERE=os.path.dirname(os.path.abspath(__file__))
INDEX=os.path.abspath(os.path.join(HERE,'..','..','index.html'))
OUT=os.path.join(HERE,'captures');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
VP=[(1440,900),(1280,720),(1024,600),(768,1024)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        for w,h in VP:
            pg=await b.new_page(viewport={'width':w,'height':h})
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(f'file://{INDEX}'); await pg.wait_for_timeout(500)
            over=0;sizes=[];n=0
            for k,N in [('mot',80),('blague',68),('citation',36)]:
                await pg.click(f'#k-{k}')
                for i in range(N):
                    if k=='blague' and await pg.is_visible('#reveal'): await pg.click('#reveal')
                    r=await pg.evaluate("()=>{const m=document.querySelector('#mbody');return [m.scrollHeight,m.clientHeight,parseFloat(m.style.fontSize)]}")
                    n+=1;sizes.append(r[2])
                    if r[0]>r[1]+1: over+=1
                    await pg.click('#next')
            d=await pg.evaluate("()=>{const q=s=>document.querySelector(s).getBoundingClientRect();return [Math.round(q('.dock').bottom),Math.round(q('.motcard').bottom),Math.round(q('.state').top)]}")
            print(f"{w}x{h}",'checked',n,'overflow',over,'font min/max',min(sizes),max(sizes),'dock bottom',d[0],'card bottom',d[1],'state top',d[2],'fits' if d[0]<=h and d[1]<d[2] else '<<<')
        print('errors',errs); await b.close()
asyncio.run(main())
