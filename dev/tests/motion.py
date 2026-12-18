import os,sys,json,math;SITE=os.environ.get('SITE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')));OUT=os.environ.get('OUT','/tmp/shots');os.makedirs(OUT,exist_ok=True);os.chdir(OUT)
import asyncio,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8794','-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    errs=[];pg=await b.new_page(viewport={'width':900,'height':600});pg.on('pageerror',lambda e:errs.append(str(e)+' @ '+(e.stack or '').split('\n')[1][:150]))
    await pg.goto('http://localhost:8794/index.html?test#play',timeout=90000);await asyncio.sleep(14);await pg.evaluate('__t.setDay(.4)')
    MO=lambda:pg.evaluate('__t.mo')
    await pg.evaluate('__t.tp(1,0)');await pg.evaluate('__t.cam(5,.3)');await asyncio.sleep(1.5)
    # turn on the spot: press D from standstill
    await pg.keyboard.down('KeyD');seen=[]
    for i in range(6):
      await asyncio.sleep(.15);seen.append(await MO())
    await pg.keyboard.up('KeyD');print('turn from standstill:',[(m['spd'],m['yr'],m['clip']) for m in seen])
    await asyncio.sleep(1)
    # walk forward, then reverse
    await pg.keyboard.down('KeyW');await asyncio.sleep(2.5);print('walking',await MO());await pg.keyboard.up('KeyW');await pg.keyboard.down('KeyS');rev=[]
    for i in range(10):
      await asyncio.sleep(.15);rev.append(await MO())
    print('reverse:',[(m['spd'],m['yr'],m['clip']) for m in rev])
    await pg.keyboard.up('KeyS');stop=[]
    for i in range(4):
      await asyncio.sleep(.1);stop.append(await MO())
    print('stop lean:',[(m['spd'],m['accP']) for m in stop])
    # idle life
    print('open spot',await pg.evaluate('__t.openSpot()'));await pg.evaluate('__t.cam(3.6,.12)');await pg.evaluate('__t.turn(2.5)');await asyncio.sleep(2.5)
    for k in ['wrist','stretch','look']:
      await pg.evaluate(f"__t.beat('{k}')")
      for i in range(30):
        await asyncio.sleep(.25);m=await MO()
        if m['beat']==k and (k!='look' or abs(m['hy'])>.15) and (k=='look' or m['dbg']['st']>0):
          if (await pg.evaluate('window.__model.bt'))>(.9 if k!='look' else .6):break
      await pg.screenshot(path=f'mo_{k}.jpg',type='jpeg',quality=85);print('beat',k,m['beat'],m['hy'])
    # jetpack and hard landing
    await pg.evaluate('__t.turn(-1.2)');await pg.keyboard.down('Space');await asyncio.sleep(7);print('jet',await MO());await pg.screenshot(path='mo_jet.jpg',type='jpeg',quality=85);await pg.keyboard.up('Space')
    land=[]
    for i in range(30):
      await asyncio.sleep(.1);m=await pg.evaluate('({g:__t.ground,sq:+(window.__model.sqT||0).toFixed(2),s:+(window.__model.sq||0).toFixed(2)})');land.append(m)
      if m['sq']>0:break
    print('landing',land[-1])
    # slope feet
    print('slope',await pg.evaluate('__t.toSlope()'));await pg.evaluate('__t.cam(3.2,.08)');await asyncio.sleep(2);print('ik',await MO());await pg.screenshot(path='mo_slope.jpg',type='jpeg',quality=85)
    # head look at a bug
    print('bug',await pg.evaluate("__t.toBug('monarch',2.2)"));await pg.evaluate('__t.turn(.9)');await pg.evaluate('__t.cam(4,.2)');await asyncio.sleep(2.5);print('look',await MO());await pg.screenshot(path='mo_look.jpg',type='jpeg',quality=85)
    print('\n'.join(errs) or 'no errors');await b.close()
try: asyncio.run(main())
finally: srv.kill()
