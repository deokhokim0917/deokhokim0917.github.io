import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8772','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    errs=[]
    pg=await b.new_page(viewport={'width':1280,'height':800});pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)))
    await pg.goto('http://localhost:8772/index.html?test');await asyncio.sleep(16)
    await pg.screenshot(path='tr_land.jpg',type='jpeg',quality=82)
    await pg.click('#tourL');await asyncio.sleep(9)
    await pg.screenshot(path='tr_0.jpg',type='jpeg',quality=80)
    st=[]
    for k in range(2):
      await pg.click('#tourNext');await asyncio.sleep(7)
      await pg.screenshot(path=f'tr_{k+1}.jpg',type='jpeg',quality=80)
    st.append(await pg.evaluate("document.getElementById('tourn').textContent"))
    st.append(await pg.evaluate("document.getElementById('card').className+' | '+(document.getElementById('card').querySelector('h3')||{}).textContent"))
    await pg.keyboard.press('KeyW');await asyncio.sleep(1)
    st.append('bar hidden after W: '+str(await pg.evaluate("document.getElementById('tourbar').hidden")))
    print(st)
    print('\n'.join(errs) or 'no errors')
    await b.close()
try: asyncio.run(main())
finally: srv.kill()
