import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8774','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page(viewport={'width':1100,'height':700})
    errs=[];pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)))
    await pg.goto('http://localhost:8774/index.html#play');await asyncio.sleep(12)
    for i,name in enumerate(['Research Lab','Circuits Classroom','Club Workshop','Advising Office']):
      await pg.evaluate(f"()=>{{document.getElementById('bplaces').click();const b=[...document.querySelectorAll('#places button')].find(x=>x.textContent.startsWith('{name}'));b.click()}}")
      for k in range(110):
        await asyncio.sleep(2)
        if not await pg.evaluate("()=>document.getElementById('exitb').hidden"):break
      await asyncio.sleep(6);await pg.keyboard.press('Escape');await asyncio.sleep(3)
      await pg.screenshot(path=f'rm_{i}.jpg',type='jpeg',quality=75)
      print(name,'inside:',not await pg.evaluate("()=>document.getElementById('exitb').hidden"))
    print('\n'.join(errs) or 'no errors')
    await b.close()
try: asyncio.run(main())
finally: srv.kill()
