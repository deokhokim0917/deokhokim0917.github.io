import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8792','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    errs=[];pg=await b.new_page(viewport={'width':900,'height':600});pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and errs.append(m.text[:400]))
    await pg.goto('http://localhost:8792/index.html?test#play',timeout=90000);await asyncio.sleep(14)
    await pg.keyboard.down('KeyS');await asyncio.sleep(5);await pg.keyboard.up('KeyS');await pg.evaluate('__t.cam(4,.55)');await asyncio.sleep(2.5);await pg.screenshot(path='fx2_0.jpg',type='jpeg',quality=85)
    await pg.evaluate('__t.toRover()');await asyncio.sleep(1);await pg.keyboard.press('KeyE');await pg.keyboard.down('KeyW');await pg.keyboard.down('KeyA');await asyncio.sleep(10);await pg.keyboard.up('KeyA');await pg.keyboard.up('KeyW');await asyncio.sleep(3)
    await pg.evaluate('__t.cam(8,.6)');await asyncio.sleep(2.5);await pg.screenshot(path='fx2_1.jpg',type='jpeg',quality=85);await pg.keyboard.press('KeyE');await asyncio.sleep(1)
    print('shore',await pg.evaluate('__t.shore()'));await pg.evaluate('__t.cam(5,.25)');await asyncio.sleep(5);await pg.screenshot(path='fx2_2.jpg',type='jpeg',quality=85)
    print('\n'.join(errs[:6]) or 'no errors');await b.close()
try: asyncio.run(main())
finally: srv.kill()
