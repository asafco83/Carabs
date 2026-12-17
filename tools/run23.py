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
    step(50);pg.screenshot(path=out+'/x_menu.png')
    pg.click('#howBtn');pg.wait_for_timeout(200);pg.screenshot(path=out+'/x_how.png');pg.click('#howClose')
    pg.click('#go');pg.wait_for_timeout(200);pg.keyboard.press('Enter')
    pg.evaluate("()=>{__g.addHeat(3,'Test');__g.G.time=999;__g.K.w=true}")
    for k in range(5):
        step(50);pg.evaluate("()=>{__g.G.health=100;__g.G.bust=0}")
        print(pg.evaluate("()=>__g.cops.map(c=>[Math.hypot(c.x-__g.player.x,c.z-__g.player.z).toFixed(0),Math.hypot(c.g.position.x-c.x,c.g.position.z-c.z).toFixed(2),c.g.visible].join('/')).join('  ')"))
    pg.screenshot(path=out+'/x_chase.png')
    pg.evaluate("()=>{const c=__g.cops.sort((a,b)=>Math.hypot(a.x-__g.player.x,a.z-__g.player.z)-Math.hypot(b.x-__g.player.x,b.z-__g.player.z))[0],cam=__g.camera;cam.position.set(c.x+7,3,c.z+7);cam.lookAt(c.x,1,c.z);__g.render()}");pg.screenshot(path=out+'/x_cop.png')
    print('\n'.join(e for e in errs if 'GPU stall' not in e and 'Failed to load' not in e)[:1200])
    b.close()
srv.shutdown()
