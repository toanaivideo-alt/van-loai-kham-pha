import sys,io,http.server,threading,functools,time;from playwright.sync_api import sync_playwright;from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/home/claude/vl/moi'));threading.Thread(target=sv.serve_forever,daemon=True).start()
def mo(p,w=960,h=560,**k):
    br=p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);c=br.new_context(viewport={'width':w,'height':h},**k);pg=c.new_page();pg.set_default_timeout(90000)
    pg.on('pageerror',lambda e:print('LỖI',str(e)[:600]));pg.on('console',lambda m:print(m.type,m.text[:500]) if m.type in('error','warning') and 'GPU stall' not in m.text else None)
    def th(r):
        u=r.request.url
        if 'three@0.180.0' in u:r.fulfill(path='/home/claude/vl/node_modules/three/'+u.split('three@0.180.0/')[1],content_type='text/javascript')
        else:r.abort()
    pg.route('**/*jsdelivr*/**',th);pg.route('**/fonts.g*/**',lambda r:r.abort());pg.add_init_script('window.__dung=1');t=time.time();pg.goto(f'http://127.0.0.1:{sv.server_address[1]}/index.html');pg.wait_for_function("!document.getElementById('vao').disabled||/Không tải/.test(document.getElementById('vao').textContent)");print('tải xong',round(time.time()-t,1),pg.inner_text('#vao'));return br,pg
def chay(pg,n=6,dt=.04):pg.evaluate(f'()=>{{for(let i=0;i<{n};i++)__test.mot({dt})}}')
def anh(pg):return Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
