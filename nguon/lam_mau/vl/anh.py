import sys,json,http.server,threading,functools,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    B='goc'
    def translate_path(s,p):
        if p.startswith('/glb/') or p.startswith('/js/'):p='/'+H.B+p
        return super().translate_path(p)
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/home/claude/vl'));threading.Thread(target=sv.serve_forever,daemon=True).start()
M={'nu':('nu/Adventurer','y',1.7),'soi':('thu/Wolf','y',1.0),'huou':('thu/Deer','y',1.5),'koi':('ca/Koi','max',1.0),'trex':('khunglong/Trex','y',2.2)}
def run(b,jobs,w=700,h=560):
    """jobs: (khóa, kieu, [args chụp])"""
    out=[];H.B=b
    with sync_playwright() as p:
        br=p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);pg=br.new_page(viewport={'width':w,'height':h})
        pg.on('pageerror',lambda e:print('LỖI',str(e)[:400]));pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type=='error' else None)
        pg.goto(f'http://127.0.0.1:{sv.server_address[1]}/xem.html?b={b}&w={w}&h={h}');pg.wait_for_function('window.xong',timeout=60000)
        for k,kieu,L in jobs:
            path,by,size=M[k];i=pg.evaluate(f"nap('{path}','{by}',{size},{kieu})");print(b,k,i['tam'],i['luoi'],len(i['dt']))
            for a in L:pg.evaluate('a=>chup(...a)',list(a));out.append(Image.open(io.BytesIO(pg.locator('#c').screenshot())).convert('RGB'))
        br.close()
    return out
def ghep(ims,cot,path,nhan=None):
    w,h=ims[0].size;R=-(-len(ims)//cot);o=Image.new('RGB',(w*cot,h*R))
    for i,m in enumerate(ims):o.paste(m,(i%cot*w,i//cot*h))
    o.save(path,quality=90)
GOC={'nu':[('dung',.1,.5,.08,3.9,.86),('dung',.1,.35,.05,1.25,1.5)],'soi':[('Idle',.1,.75,.12,3.4,.5),('Idle',.1,.6,.08,1.5,.82,.0,.55)],'huou':[('Idle',.1,.75,.1,4.4,.75),('Idle',.1,.6,.05,1.6,1.25,0,.45)],'koi':[('Swimming_Normal',.1,1.15,.35,2.5,.25),('Swimming_Normal',.1,.6,.2,1.3,.25,0,.3)],'trex':[('Idle',.1,.8,.08,7.5,1.15),('Idle',.1,.7,.05,2.8,1.75,0,1.1)]}
if __name__=='__main__':
    b=sys.argv[1];ks=sys.argv[2].split(',') if len(sys.argv)>2 else list(M)
    ghep(run(b,[(k,0,GOC[k]) for k in ks]),2 if len(ks)<3 else 4,f'/tmp/{b}.jpg')
