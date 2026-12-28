import sys,http.server,threading,functools,time
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/home/claude/game/site'));threading.Thread(target=sv.serve_forever,daemon=True).start()
def run(fn,w=1000,h=560,ini=None,**k):
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':w,'height':h},**k);pg=c.new_page();pg.set_default_timeout(110000)
        pg.on('pageerror',lambda e:print('ERR',str(e)[:700],getattr(e,'stack','')[:900].replace(chr(10),' | ')));pg.on('console',lambda m:print(m.type,m.text[:900]) if m.type in('error','warning') and 'ReadPixels' not in m.text and 'ERR_FAILED' not in m.text and 'GPU stall' not in m.text else None)
        ini and pg.add_init_script(ini);pg.route('**/fonts.g*/**',lambda r:r.abort());pg.add_init_script("window.__raf=[];window.requestAnimationFrame=f=>{window.__raf.push(f);return 1};window.tick=(n,dt)=>{for(let i=0;i<n;i++)G.step(dt||.033)};window.paint=()=>{G.post.render(G.sc,G.cam)}")
        t=time.time();pg.goto(f'http://127.0.0.1:{sv.server_address[1]}/play.html?thu=1');pg.wait_for_function("document.getElementById('go').disabled===false||/Không/.test(document.getElementById('lt').textContent)",polling=300,timeout=60000);print('nạp',round(time.time()-t,1),pg.inner_text('#lt'))
        try: fn(pg)
        finally: b.close()
def shot(pg,path):
    pg.evaluate("paint()");pg.screenshot(path=path)
from PIL import Image
def den(pg,x,z,tx,tz,d=9,p=.1,T=.42,w=2200,y=None,wx='quang'):
    """đứng tại x,z nhìn về tx,tz"""
    pg.evaluate("""([x,z,tx,tz,d,p,T,y,wx])=>{G.sv.T=T;G.setWx(wx,999);G.pl.p.set(x,(y??GW.hAt(x,z))+.3,z);G.pl.v.set(0,0,0);const a=Math.atan2(tz-z,tx-x);G.cy.y=-a-Math.PI/2;G.pl.a=a;G.cy.p=p;G.cy.d=d;G.cy.cd=d;G.cam.position.copy(G.pl.p);G.nearby();tick(2);for(let i=0;i<14;i++)G.floraDraw(1)}""",[x,z,tx,tz,d,p,T,y,wx]);pg.wait_for_timeout(w)
    pg.evaluate("([y,x,z])=>{for(let i=0;i<40;i++){const t=G.sv.T;G.step(.033);G.sv.T=t;if(y!=null){G.pl.p.y=y;G.pl.v.y=0}}for(let i=0;i<8;i++)G.floraDraw(1)}",[y,x,z])
def ghep(fs,out,c=2,w=900):
    I=[Image.open(f).convert('RGB') for f in fs];h=int(w*I[0].height/I[0].width);o=Image.new('RGB',(w*c,h*((len(I)+c-1)//c)))
    for i,m in enumerate(I):o.paste(m.resize((w,h)),((i%c)*w,(i//c)*h))
    o.save(out,quality=86)
