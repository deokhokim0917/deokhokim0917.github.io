import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8791','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    errs=[];pg=await b.new_page(viewport={'width':900,'height':600});pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8791/index.html?test#play',timeout=90000);await asyncio.sleep(14)
    print('rock h',await pg.evaluate('__t.roverRock()'));await pg.evaluate('__t.cam(6,.2)');await asyncio.sleep(2)
    await pg.keyboard.down('KeyW');shot=0
    for k in range(26):
      await asyncio.sleep(1.5);st=await pg.evaluate('__t.rv');print(st)
      if shot<3 and any(abs(float(x))>.08 for x in st['off'].split(',')):
        await pg.evaluate('__t.cam(5,.05)');await pg.screenshot(path=f'cl_{shot}.jpg',type='jpeg',quality=85);shot+=1
    await pg.keyboard.up('KeyW');print(errs or 'no errors');await b.close()
try: asyncio.run(main())
finally: srv.kill()
