import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8771','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page(viewport={'width':1100,'height':700})
    errs=[];pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)))
    await pg.goto('http://localhost:8771/index.html?test#play');await asyncio.sleep(14)
    print('balls height above ground:',await pg.evaluate("()=>__t.balls()"))
    await pg.keyboard.down('Space');mx=0
    for i in range(40):
      await asyncio.sleep(.5);y=await pg.evaluate("()=>__t.y");mx=max(mx,y)
      if i==10:await pg.screenshot(path='gv_jet.jpg',type='jpeg',quality=75)
    await pg.keyboard.up('Space')
    for i in range(40):
      await asyncio.sleep(.5)
      if await pg.evaluate("()=>__t.g"):break
    print('max height',round(mx,2),'landed',await pg.evaluate("()=>__t.g"),'fuel',await pg.evaluate("()=>__t.fuel"))
    print('\n'.join(errs) or 'no errors')
    await b.close()
try: asyncio.run(main())
finally: srv.kill()
