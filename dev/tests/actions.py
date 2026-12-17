import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8795','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    errs=[];pg=await b.new_page(viewport={'width':900,'height':600});pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
    await pg.goto('http://localhost:8795/index.html?test#play',timeout=90000);await asyncio.sleep(14)
    K=lambda c:pg.keyboard.press(c)
    # emote
    await pg.evaluate('__t.site(0)');await asyncio.sleep(1);await K('Digit1');await asyncio.sleep(1.5);print('emote',await pg.evaluate('JSON.stringify(__t.act)'))
    await pg.screenshot(path='ac_wave.jpg',type='jpeg',quality=85)
    # porch sit
    await pg.keyboard.down('KeyS');await asyncio.sleep(.4);await pg.keyboard.up('KeyS');await asyncio.sleep(.5)
    await pg.evaluate('__t.toSeat(0)');await asyncio.sleep(1);print('porch prompt',await pg.evaluate('__t.act.prompt'));await K('KeyE');await asyncio.sleep(3);await pg.evaluate('__t.cam(4.5,.3)');await asyncio.sleep(2);await pg.screenshot(path='ac_porch.jpg',type='jpeg',quality=85)
    print('porch',await pg.evaluate('__t.act.kind'));await K('KeyE');await asyncio.sleep(1)
    # sleep
    d0=await pg.evaluate('__t.day');await pg.evaluate('__t.enterHome()');await asyncio.sleep(5);await pg.evaluate('__t.inTo(-4.15,2.4)');await asyncio.sleep(2)
    print('bed prompt',await pg.evaluate('__t.act.prompt'));await K('KeyE');await asyncio.sleep(4);await pg.screenshot(path='ac_bed.jpg',type='jpeg',quality=85)
    for k in range(40):
      await asyncio.sleep(1.5);a=await pg.evaluate('JSON.stringify({k:__t.act.kind,day:__t.day,toast:__t.toast})')
      if '"k":null' in a: break
    print('sleep end',a,'day before',d0)
    await pg.screenshot(path='ac_wake.jpg',type='jpeg',quality=85)
    print('\n'.join(errs) or 'no errors');await b.close()
try: asyncio.run(main())
finally: srv.kill()
