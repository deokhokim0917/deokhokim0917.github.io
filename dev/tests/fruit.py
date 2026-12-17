import os,sys,json;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8796','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    errs=[];pg=await b.new_page(viewport={'width':900,'height':600});pg.on('pageerror',lambda e:errs.append(str(e)+' @ '+(e.stack or '').split('\n')[1][:150]))
    await pg.goto('http://localhost:8796/index.html?test#play',timeout=90000);await asyncio.sleep(14)
    async def until(js,sec=15):
      for i in range(int(sec*5)):
        if await pg.evaluate(js):return True
        await asyncio.sleep(.2)
      return False
    P=lambda:pg.evaluate("document.getElementById('prompt').hidden?'':document.getElementById('prompt').textContent")
    T=lambda:pg.evaluate("document.getElementById('toast').textContent")
    print('tree',await pg.evaluate('__t.toTree()'));await pg.evaluate('__t.cam(5,.25)');await asyncio.sleep(1.5);print('prompt',await P())
    await pg.screenshot(path='fr_before.jpg',type='jpeg',quality=85)
    await pg.keyboard.press('KeyE');await asyncio.sleep(.6);await pg.screenshot(path='fr_shake.jpg',type='jpeg',quality=85);print('act',await pg.evaluate('__t.act'),'falling',await pg.evaluate('__t.falling'))
    for k in range(20):
      await asyncio.sleep(.5)
      if await pg.evaluate('__t.falling')==0:break
    print('landed nearby',await pg.evaluate('__t.nearFruit()'),'prompt',await P());await pg.screenshot(path='fr_ground.jpg',type='jpeg',quality=85)
    await until("!__t.act.kind")
    for k in range(6):
      if await pg.evaluate('__t.nearFruit()')==0:break
      print('  walk to fruit',await pg.evaluate('__t.toFruit()'));await asyncio.sleep(.8)
      await pg.keyboard.press('KeyE');await until("__t.act.kind==='pick'",3);await until("!__t.act.kind");print('  ',await T())
    print('inv',await pg.evaluate('__t.inv'),'left nearby',await pg.evaluate('__t.nearFruit()'))
    tk=(await pg.evaluate('__t.toTree()'));print('next tree',tk)
    await pg.evaluate('__t.toTreeK(6)');await asyncio.sleep(1);print('empty tree prompt',await P())
    await pg.keyboard.press('KeyE');await until("document.getElementById('toast').textContent.startsWith('Nothing')",8);print('shake again toast:',await T())
    await pg.keyboard.press('KeyI');await asyncio.sleep(.6);await pg.click('.pk-s:not(.e)');await asyncio.sleep(.3);print('pockets',await pg.evaluate('__t.pkText()'))
    await pg.screenshot(path='fr_pockets.jpg',type='jpeg',quality=85)
    f0=await pg.evaluate('__t.fuel');await pg.click('#pkEat');await asyncio.sleep(.9);await pg.screenshot(path='fr_eat.jpg',type='jpeg',quality=85);await until('__t.boost>0',15)
    print('eat: toast',await T(),'boost',await pg.evaluate('__t.boost'),'fuel',f0,'->',await pg.evaluate('__t.fuel'),'inv',await pg.evaluate('__t.inv'))
    await pg.keyboard.press('KeyI');await asyncio.sleep(.5);await pg.click('.pk-s:not(.e)');await pg.click('#pkDrop');await asyncio.sleep(.3);await pg.keyboard.press('Escape');await asyncio.sleep(.6)
    print('dropped: inv',await pg.evaluate('__t.inv'),'prompt',await P())
    print('\n'.join(errs) or 'no errors');await b.close()
try: asyncio.run(main())
finally: srv.kill()
