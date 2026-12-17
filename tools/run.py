import sys, threading, http.server, functools, os
from playwright.sync_api import sync_playwright
ROOT='/home/claude/carabs'
H=functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
H.log_message=lambda *a: None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8765),H)
threading.Thread(target=srv.serve_forever,daemon=True).start()
three=open('/home/claude/test/node_modules/three/build/three.min.js','rb').read()
out='/home/claude/test/shots'; os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1280,'height':760})
    errs=[]
    pg.on('console',lambda m: errs.append(m.type+': '+m.text) if m.type in('error','warning') else None)
    pg.on('pageerror',lambda e: errs.append('PAGEERR: '+str(e)))
    pg.route('**/three.min.js',lambda r: r.fulfill(body=three,content_type='application/javascript'))
    pg.route('**/examples/js/**',lambda r: r.fulfill(body=open('/home/claude/test/node_modules/three/examples/js/'+r.request.url.split('/examples/js/')[1],'rb').read(),content_type='application/javascript'))
    pg.route('**fonts.g*/**',lambda r: r.abort())
    pg.goto('http://127.0.0.1:8765/index.html?test')
    pg.wait_for_timeout(1500)
    def step(n,dt=1/30): pg.evaluate(f"()=>{{for(let i=0;i<{n};i++)__g.update({dt});__g.render()}}")
    step(2); pg.screenshot(path=out+'/0_menu.png')
    pg.evaluate("()=>localStorage.clear()")
    pg.evaluate("()=>__g.startLevel()")
    step(3); pg.screenshot(path=out+'/1_start.png')
    pg.evaluate("()=>{__g.K.w=true}")
    step(60); pg.screenshot(path=out+'/2_drive.png')
    print(pg.evaluate("()=>({x:__g.player.x,z:__g.player.z,vf:__g.player.vf,h:__g.player.h,time:__g.G.time,hp:__g.G.health})"))
    # drift
    pg.evaluate("()=>{__g.K[' ']=true;__g.K.a=true}")
    step(15); pg.screenshot(path=out+'/3_drift.png')
    pg.evaluate("()=>{__g.K[' ']=false;__g.K.a=false}")
    # teleport next to crew 0 and drive through
    for i in range(3):
        pg.evaluate("()=>{const c=__g.crew[__g.G.crewIdx],p=__g.player;p.x=c.x;p.z=c.z-3;p.h=0;p.vx=0;p.vz=5}")
        step(30)
    print('crewIdx',pg.evaluate("()=>__g.G.crewIdx"), 'time', pg.evaluate("()=>__g.G.time"))
    pg.screenshot(path=out+'/4_crew.png')
    # heat & cops
    pg.evaluate("()=>{__g.G.heat=3}")
    step(150)
    print('cops',pg.evaluate("()=>__g.cops.length"), 'heat',pg.evaluate("()=>__g.G.heat"),'mode',pg.evaluate("()=>__g.G.mode"))
    pg.screenshot(path=out+'/5_cops.png')
    # finish: pick remaining crew then go to finish
    pg.evaluate("()=>{__g.G.heat=0;__g.G.health=80;__g.G.time=40}")
    for i in range(3):
        pg.evaluate("()=>{const c=__g.crew[__g.G.crewIdx];if(!c)return;const p=__g.player;p.x=c.x;p.z=c.z-3;p.h=0;p.vx=0;p.vz=5}")
        step(30)
    pg.evaluate("()=>{__g.G.time=40;__g.G.health=80;__g.G.bust=0}")
    pg.evaluate("()=>{const f=__g.finish,p=__g.player;p.x=f.x;p.z=f.z;p.vx=p.vz=0}")
    step(2)
    print('mode',pg.evaluate("()=>__g.G.mode"),'crewIdx',pg.evaluate("()=>__g.G.crewIdx"))
    pg.screenshot(path=out+'/6_win.png')
    pg.evaluate("()=>__g.renderGarage('over')")
    pg.screenshot(path=out+'/7_garage.png')
    print('\n'.join(errs[:20]))
    b.close()
srv.shutdown()
