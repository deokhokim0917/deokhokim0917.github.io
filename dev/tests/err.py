import os,sys;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8787','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)+' '+(e.stack or '')[:400]));pg.on('console',lambda m:m.type in ('error','warning') and 'GPU stall' not in m.text and errs.append(m.text[:600]))
    await pg.goto('http://localhost:8787/index.html?test#play',timeout=90000);await asyncio.sleep(12);print('\n'.join(errs) or 'none')
    await b.close()
try: asyncio.run(main())
finally: srv.kill()
