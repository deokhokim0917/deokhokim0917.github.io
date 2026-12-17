import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8790','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    errs=[];pg=await b.new_page(viewport={'width':900,'height':600});pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8790/index.html?test#play',timeout=90000);await asyncio.sleep(14)
    await pg.evaluate('__t.toRover()');await asyncio.sleep(2);await pg.keyboard.press('KeyE');await asyncio.sleep(1)
    await pg.keyboard.down('KeyW')
    for k in range(5):
      await asyncio.sleep(2);print('v',await pg.evaluate('__t.drv.v'))
    await pg.screenshot(path='dr_0.jpg',type='jpeg',quality=85)
    await pg.keyboard.down('KeyD');await asyncio.sleep(1.5);await pg.screenshot(path='dr_1.jpg',type='jpeg',quality=85);await pg.keyboard.up('KeyD')
    await pg.keyboard.up('KeyW');await pg.keyboard.down('KeyS');await asyncio.sleep(1);print('braking v',await pg.evaluate('__t.drv.v'));await pg.keyboard.up('KeyS')
    print(errs or 'no errors');await b.close()
try: asyncio.run(main())
finally: srv.kill()
