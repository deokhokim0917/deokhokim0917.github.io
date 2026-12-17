import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8788','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page(viewport={'width':900,'height':600});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8788/index.html?test#play',timeout=90000);await asyncio.sleep(14)
    await pg.add_style_tag(content='#ui .btns,#brand,#lockhint,#help,#prompt,.lab,#card{display:none!important}')
    shots=[]
    for i in range(5):
      await pg.evaluate(f'__t.site({i})');await asyncio.sleep(4.5);await pg.screenshot(path=f'au_{i}.jpg',type='jpeg',quality=82)
    for i in range(0):
      await pg.evaluate(f'__t.tp({i},9);__t.cam(7,.25)');await asyncio.sleep(4.5);await pg.screenshot(path=f'au_{5+i}.jpg',type='jpeg',quality=82)
    print(errs or 'ok');await b.close()
try: asyncio.run(main())
finally: srv.kill()
