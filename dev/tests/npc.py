import os,sys,json,base64;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8793','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    errs=[];pg=await b.new_page(viewport={'width':900,'height':600});pg.on('pageerror',lambda e:errs.append(str(e)+' @ '+(e.stack or '').split('\n')[1][:150]))
    await pg.goto('http://localhost:8793/index.html?test#play',timeout=90000);await asyncio.sleep(14);await pg.evaluate('__t.setDay(.4)')
    print('npcs',await pg.evaluate('__t.npcs'))
    for id,d,h in [('pip',1.8,.7),('moss',2.8,.9),('nib',1.3,.45)]:
      u=await pg.evaluate(f"__t.snapNPC('{id}',{d},{h},.5)");open(f'np_{id}.jpg','wb').write(base64.b64decode(u.split(',')[1]))
    for id in ['pip','moss','nib']:
      print(id,'placed',await pg.evaluate(f"__t.toNPC('{id}',1.7)"));await pg.evaluate('__t.cam(4.5,.2)');await asyncio.sleep(2)
      pr=await pg.evaluate("document.getElementById('prompt').hidden?'':document.getElementById('prompt').textContent")
      await pg.keyboard.press('KeyE');await asyncio.sleep(2.5);b1=await pg.evaluate('__t.bub');await pg.screenshot(path=f'np_talk_{id}.jpg',type='jpeg',quality=85)
      lines=[b1['text']]
      for k in range(8):
        await pg.keyboard.press('KeyE');await asyncio.sleep(.25);await pg.keyboard.press('KeyE');await asyncio.sleep(.3);bb=await pg.evaluate('__t.bub')
        if not bb['open']:break
        lines.append(bb['text'])
      print(' prompt:',pr,'| first:',b1['name'],'|',' / '.join(lines),'| closed',not (await pg.evaluate('__t.bub'))['open'],'act',(await pg.evaluate('__t.act'))['kind'])
    # second visit gives a different (non-intro) line
    await pg.evaluate("__t.toNPC('pip',1.7)");await asyncio.sleep(1.5);await pg.keyboard.press('KeyE');await asyncio.sleep(3);print('pip again:',(await pg.evaluate('__t.bub'))['text'])
    await pg.keyboard.press('Escape');await asyncio.sleep(.5)
    # waving makes them react; night puts them to sleep
    await pg.keyboard.press('Digit1');await asyncio.sleep(1);print('after wave',await pg.evaluate('__t.npcs'))
    await pg.evaluate('__t.setDay(.92)');await asyncio.sleep(12);print('night',await pg.evaluate('__t.npcs'))
    for id,d,h in [('moss',2.8,.9),('nib',1.3,.45),('pip',1.8,.7)]:
      u=await pg.evaluate(f"__t.snapNPC('{id}',{d},{h},.5)");open(f'np_{id}_night.jpg','wb').write(base64.b64decode(u.split(',')[1]))
    print('\n'.join(errs) or 'no errors');await b.close()
try: asyncio.run(main())
finally: srv.kill()
