import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8797','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    errs=[];pg=await b.new_page(viewport={'width':900,'height':600});pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
    await pg.goto('http://localhost:8797/index.html?test#play',timeout=90000);await asyncio.sleep(14)
    print('shore',await pg.evaluate('__t.fishSpot()'));await pg.evaluate('__t.cam(5,.35)');await asyncio.sleep(2)
    print('prompt',await pg.evaluate('__t.act.prompt'))
    await pg.keyboard.press('KeyF')
    for k in range(30):
      await asyncio.sleep(1);f=await pg.evaluate('__t.fish')
      if f and f['st']=='wait':break
    await pg.screenshot(path='fi_wait.jpg',type='jpeg',quality=85);print('wait',f)
    await pg.evaluate('__t.forceBite()')
    for k in range(20):
      await asyncio.sleep(.3);f=await pg.evaluate('__t.fish')
      if f and f['st']=='bite':break
    print('bite',f,await pg.evaluate('__t.act.prompt'));await pg.keyboard.press('KeyF')
    for k in range(40):
      await asyncio.sleep(1);f=await pg.evaluate('__t.fish')
      if f and f['st']=='show' and not await pg.evaluate("document.getElementById('catch').hidden"):break
    await asyncio.sleep(1);await pg.screenshot(path='fi_card.jpg',type='jpeg',quality=85);print('show',f)
    await pg.evaluate("document.getElementById('catch').hidden=true;__t.cam(3.6,.15)");await asyncio.sleep(2);await pg.screenshot(path='fi_hold.jpg',type='jpeg',quality=85)
    await pg.keyboard.press('KeyE');await asyncio.sleep(1.5);print('after',await pg.evaluate('__t.fish'),await pg.evaluate('__t.pocket'))
    print('\n'.join(errs) or 'no errors');await b.close()
try: asyncio.run(main())
finally: srv.kill()
