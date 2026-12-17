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
    pg.route('**radio-browser.info/**',lambda r: r.abort())
    pg.route(lambda u: any(h in u for h in ['zeno.fm','nrjaudio','radioca.st','itworkscdn','radiojar','infomaniak','autopo.st','sawtelghad','peamux','melege']),lambda r: r.abort())
    pg.goto('http://127.0.0.1:8765/index.html?test')
    pg.wait_for_timeout(1500)
    def step(n,dt=1/30): pg.evaluate(f"()=>{{for(let i=0;i<{n};i++)__g.update({dt});__g.render()}}")
    print('\n'.join(e for e in errs if 'GPU stall' not in e and 'Failed to load' not in e)[:800])
    pg.screenshot(path=out+'/g_menu.png')
    pg.evaluate("()=>{__g.SAVE.level=1;__g.startLevel();__g.goIntro()}")
    print('patrols',pg.evaluate("()=>__g.traffic.filter(t=>t.patrol).length"))
    pg.evaluate("()=>{__g.addHeat(2,'Test');__g.G.time=999;__g.K.w=true}")
    for k in range(6):
        step(60);pg.evaluate("()=>{__g.G.health=100;__g.G.bust=0}")
        print(pg.evaluate("()=>({heat:__g.G.heat.toFixed(2),cops:__g.cops.length,rb:__g.RB.length,sp:__g.SPIKES.length,seen:__g.G.seen,hide:(__g.G.hideT||0).toFixed(1),mode:__g.G.mode,v:__g.player.vf.toFixed(0)})"))
    pg.evaluate("()=>{__g.K.w=false;__g.addHeat(3,'Test');__g.K.w=true}")
    for k in range(4):
        step(60);pg.evaluate("()=>{__g.G.health=100;__g.G.bust=0}")
        print(pg.evaluate("()=>({heat:__g.G.heat.toFixed(2),cops:__g.cops.length,rb:__g.RB.length,sp:__g.SPIKES.length,heli:__g.HELI.on,mode:__g.G.mode,flat:(__g.player.flat||0).toFixed(1)})"))
    pg.screenshot(path=out+'/w_chase.png')
    pg.evaluate("()=>{const r=__g.RB[0];if(r){const c=__g.camera;c.position.set(r.x+14,7,r.z+14);c.lookAt(r.x,1,r.z);__g.render()}}");pg.screenshot(path=out+'/w_rb.png')
    pg.evaluate("()=>{const p=__g.player,c=__g.camera;c.position.set(p.x+30,14,p.z+30);c.lookAt(p.x,12,p.z);__g.render()}");pg.screenshot(path=out+'/w_heli.png')
    # finish blocked while wanted
    pg.evaluate("()=>{__g.K.w=false;__g.G.crewIdx=__g.crew.length;const p=__g.player;p.x=__g.finish.x;p.z=__g.finish.z;p.vx=p.vz=0}");step(3)
    print('blocked?',pg.evaluate("()=>[__g.G.mode,__g.G.blockT>0]"))
    pg.evaluate("()=>{__g.G.heat=0}");step(3);print('after clean',pg.evaluate("()=>__g.G.mode"))
    print('\n'.join(e for e in errs if 'GPU stall' not in e and 'Failed to load' not in e)[:1200])
    b.close()
srv.shutdown()
