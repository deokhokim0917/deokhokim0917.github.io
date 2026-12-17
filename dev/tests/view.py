import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8771','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page(viewport={'width':1100,'height':700})
    errs=[];pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)));pg.on('console',lambda m:m.type=='error' and errs.append('ERR '+m.text[:200]))
    await pg.goto('http://localhost:8771/index.html#play');await asyncio.sleep(16)
    await pg.screenshot(path='vw_0.jpg',type='jpeg',quality=78)
    await pg.keyboard.press('KeyV');await asyncio.sleep(6)
    await pg.screenshot(path='vw_1.jpg',type='jpeg',quality=78)
    await pg.keyboard.press('KeyE');await asyncio.sleep(10);await pg.keyboard.press('Escape');await asyncio.sleep(4)
    await pg.screenshot(path='vw_2.jpg',type='jpeg',quality=78)
    await pg.keyboard.press('KeyV');await asyncio.sleep(5)
    await pg.screenshot(path='vw_3.jpg',type='jpeg',quality=78)
    print('\n'.join(errs) or 'no errors')
    await b.close()
try: asyncio.run(main())
finally: srv.kill()
