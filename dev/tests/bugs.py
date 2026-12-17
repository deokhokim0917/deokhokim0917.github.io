import os,sys,json;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8798','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    errs=[];pg=await b.new_page(viewport={'width':900,'height':600});pg.on('pageerror',lambda e:errs.append(str(e)+' @ '+(e.stack or '').split('\n')[1][:160]));pg.on('console',lambda m:m.type in('error','warning') and errs.append(m.type+': '+m.text[:300]))
    await pg.goto('http://localhost:8798/index.html?test#play',timeout=90000);await asyncio.sleep(14)
    await pg.evaluate('__t.setDay(.35)');await asyncio.sleep(1);print('bugs',json.dumps(await pg.evaluate('__t.bugs')))
    async def catch(id,shot):
      h=await pg.evaluate(f"__t.toBug('{id}')");await pg.evaluate('__t.cam(4,.3)');await asyncio.sleep(1.2);nr=await pg.evaluate('__t.near')
      pr=await pg.evaluate("document.getElementById('prompt').hidden?'':document.getElementById('prompt').textContent")
      await pg.keyboard.down('KeyF');await asyncio.sleep(.8);r=await pg.evaluate('__t.net')
      if shot:await pg.screenshot(path=f'bg_{id}_ready.jpg',type='jpeg',quality=85)
      await pg.keyboard.up('KeyF')
      for k in range(30):
        await asyncio.sleep(.2);n=await pg.evaluate('__t.net')
        if n['act']=='bug' or (n['st'] is None and k>4):break
      await asyncio.sleep(.6)
      if shot:await pg.evaluate("document.getElementById('catch').hidden=true");await pg.screenshot(path=f'bg_{id}_hold.jpg',type='jpeg',quality=85)
      for k in range(20):
        await asyncio.sleep(.3)
        if not await pg.evaluate("document.getElementById('catch').hidden"):break
      name=await pg.evaluate("document.getElementById('ccName').textContent");meta=await pg.evaluate("document.getElementById('ccMeta').textContent")
      await pg.keyboard.press('KeyE');await asyncio.sleep(.6)
      print(id,'start',nr,'prompt:',pr,'| ready',r,'| caught:',name,meta,'| after',await pg.evaluate('__t.net'))
      await pg.evaluate("document.getElementById('ccName').textContent=''")
    for id in ['monarch','beetle','dragon','lady']:await catch(id,id in('monarch','beetle'))
    # running at a dragonfly scares it off
    await pg.evaluate("__t.toBug('dragon',4)");await asyncio.sleep(.5);before=await pg.evaluate('__t.near')
    await pg.keyboard.down('ShiftLeft');await pg.keyboard.down('KeyW')
    for i in range(5):
      await asyncio.sleep(.3);print('  running speed %.1f'%await pg.evaluate('__t.spd'),'nearest bug',await pg.evaluate('__t.near'))
    await pg.keyboard.up('KeyW');await pg.keyboard.up('ShiftLeft');await asyncio.sleep(3)
    print('run at dragonfly: before',before)
    await pg.evaluate('__t.setDay(.92)');await asyncio.sleep(1.5);await catch('glow',True)
    await pg.keyboard.press('KeyC');await asyncio.sleep(.8);await pg.click('.jr-tabs button[data-t=bugs]');await asyncio.sleep(.5);await pg.screenshot(path='bg_journal.jpg',type='jpeg',quality=85)
    print('journal',await pg.evaluate('__t.jr'),await pg.evaluate('__t.jrText()'))
    await pg.keyboard.press('Escape');await asyncio.sleep(.4);print('closed',not await pg.evaluate('__t.jr'))
    print('\n'.join(errs) or 'no errors');await b.close()
try: asyncio.run(main())
finally: srv.kill()
