import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8781','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    errs=[];pg=await b.new_page(viewport={'width':900,'height':700});pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)));pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and errs.append(m.text[:200]))
    await pg.goto('http://localhost:8781/index.html?test#play',timeout=90000);await asyncio.sleep(15)
    st=[]
    async def shot(n):
      await pg.screenshot(path=f'md_{n}.jpg',type='jpeg',quality=88);st.append(n+':'+str(await pg.evaluate('__t.mdl')))
    await pg.keyboard.down('KeyS');await asyncio.sleep(2.5);await pg.keyboard.up('KeyS');await pg.keyboard.down('KeyW');await asyncio.sleep(.25);await pg.keyboard.up('KeyW')
    await pg.evaluate('__t.cam(4.4,.18)');await asyncio.sleep(3);await shot('idle')
    await pg.evaluate('__t.ra.idleT=6.2');await asyncio.sleep(2.5);await shot('wave')
    await pg.keyboard.down('KeyD');await asyncio.sleep(1.2);await shot('walk')
    await pg.keyboard.down('ShiftLeft');await asyncio.sleep(1.2);await shot('run');await pg.keyboard.up('ShiftLeft');await pg.keyboard.up('KeyD')
    await asyncio.sleep(1.5);await pg.keyboard.press('Space');await asyncio.sleep(.3);await shot('jump')
    await asyncio.sleep(2.5);await pg.keyboard.down('Space');await asyncio.sleep(.8);await pg.keyboard.up('Space');await asyncio.sleep(.1);await pg.keyboard.down('Space');await asyncio.sleep(.6);await shot('jet');await pg.keyboard.up('Space')
    await asyncio.sleep(3);await pg.evaluate('__t.cam(2.6,.08)');await asyncio.sleep(2.5);await shot('close')
    print(st);print('\n'.join(errs[:8]) or 'no errors')
    await b.close()
try: asyncio.run(main())
finally: srv.kill()
