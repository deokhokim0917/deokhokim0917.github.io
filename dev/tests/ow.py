import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8786','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    errs=[];pg=await b.new_page(viewport={'width':1000,'height':650});pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)));pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and errs.append(m.text[:300]))
    await pg.goto('http://localhost:8786/index.html?test#play',timeout=90000);await asyncio.sleep(15)
    await pg.evaluate('__t.toRover();__t.cam(7,.3)');await asyncio.sleep(4);await pg.screenshot(path='ow_0.jpg',type='jpeg',quality=85)
    print('near',await pg.evaluate('JSON.stringify(__t.drv)'), await pg.evaluate("document.getElementById('prompt').textContent"))
    await pg.keyboard.press('KeyE');await asyncio.sleep(1);await pg.keyboard.down('KeyW');await asyncio.sleep(4);print('driving',await pg.evaluate('JSON.stringify(__t.drv)'));await pg.screenshot(path='ow_1.jpg',type='jpeg',quality=85)
    await pg.keyboard.down('KeyA');await asyncio.sleep(2);await pg.keyboard.up('KeyA');await pg.keyboard.up('KeyW');await asyncio.sleep(1)
    await pg.keyboard.press('KeyE');await asyncio.sleep(1);print('exited',await pg.evaluate('JSON.stringify(__t.drv)'))
    await pg.keyboard.press('KeyM');await asyncio.sleep(5);await pg.screenshot(path='ow_2.jpg',type='jpeg',quality=85)
    labs=await pg.evaluate("[...document.querySelectorAll('.lab')].filter(e=>e.style.opacity=='1').map(e=>e.textContent)");print('map labels',labs)
    await pg.evaluate("[...document.querySelectorAll('.lab')].find(e=>e.textContent=='Lookout tower').click()");await asyncio.sleep(5);await pg.screenshot(path='ow_3.jpg',type='jpeg',quality=85)
    for i,(x,nm) in enumerate([(.27,'dawn'),(.72,'dusk'),(.9,'night')]):
      await pg.evaluate(f'__t.tp(0,14);__t.day({x});__t.cam(8,.25)');await asyncio.sleep(5);await pg.screenshot(path=f'ow_{4+i}.jpg',type='jpeg',quality=85)
    print('\n'.join(errs[:10]) or 'no errors')
    await b.close()
try: asyncio.run(main())
finally: srv.kill()
