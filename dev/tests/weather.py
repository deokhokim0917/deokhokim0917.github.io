import os,sys,json;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8795','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
    errs=[];pg=await b.new_page(viewport={'width':900,'height':600});pg.on('pageerror',lambda e:errs.append(str(e)+' @ '+(e.stack or '').split('\n')[1][:150]))
    await pg.goto('http://localhost:8795/index.html?test#play',timeout=90000);await asyncio.sleep(14)
    W=lambda:pg.evaluate('__t.wea')
    await pg.evaluate('__t.setDay(.4)');await pg.evaluate('__t.tp(2,7)');await pg.evaluate('__t.cam(7,.22)');await asyncio.sleep(2)
    print('start',await W());await pg.screenshot(path='w_clear.jpg',type='jpeg',quality=85)
    await pg.click('#bsnd');await asyncio.sleep(1);print('ambience on',await pg.evaluate('__t.amb'))
    for st in ['cloudy','rain','storm']:
      await pg.evaluate(f"__t.weather('{st}')");await asyncio.sleep(2.5)
      if st=='storm':await pg.evaluate('__t.boltNow()');await asyncio.sleep(.25)
      print(st,await W());await pg.screenshot(path=f'w_{st}.jpg',type='jpeg',quality=85)
    await pg.evaluate("__t.weather('clear')");await pg.evaluate('__t.rainbowNow()');await asyncio.sleep(3);print('rainbow',await W());await pg.screenshot(path='w_rainbow.jpg',type='jpeg',quality=85)
    await pg.evaluate('__t.setDay(.95)');await asyncio.sleep(1);await pg.evaluate('__t.fpv(.55)')
    await pg.evaluate('__t.meteorShower()');await asyncio.sleep(.5);await pg.screenshot(path='w_meteor.jpg',type='jpeg',quality=85)
    print('wish',await pg.evaluate('__t.wishNow()'),await pg.evaluate("document.getElementById('toast').textContent"),await W())
    shards0=await pg.evaluate("__t.inv")
    await pg.evaluate('__t.fpv(0)');await pg.evaluate('__t.setDay(.2695)')
    for i in range(40):
      await asyncio.sleep(.5)
      if 'came true' in await pg.evaluate("document.getElementById('toast').textContent"):break
    print('morning toast:',await pg.evaluate("document.getElementById('toast').textContent"))
    print('\n'.join(errs) or 'no errors');await b.close()
try: asyncio.run(main())
finally: srv.kill()
