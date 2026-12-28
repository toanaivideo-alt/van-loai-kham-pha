from anh import *
import anh,glob,os
from PIL import ImageDraw,ImageFont
def nhom(b,g,path,goc=(.8,.12),cot=6,w=360,h=300,dt=None,t=.1,ten=None,kieu=0,canh=None):
    L=ten or sorted(os.path.basename(f)[:-4] for f in glob.glob(f'{b}/glb/{g}/*.glb'));jobs=[]
    for n in L:
        k=g+'/'+n;ng=g in('nam','nu');anh.M[k]=(k,'y' if ng else 'max',1.7 if ng else 1.6)
        a=dt or('dung' if ng else None);jobs.append((k,kieu,a,ng))
    out=[]
    with sync_playwright() as p:
        br=p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);pg=br.new_page(viewport={'width':w,'height':h});H.B=b
        pg.on('pageerror',lambda e:print('LỖI',str(e)[:300]))
        pg.goto(f'http://127.0.0.1:{sv.server_address[1]}/xem.html?b={b}&w={w}&h={h}');pg.wait_for_function('window.xong',timeout=60000)
        for (k,ki,a,ng),n in zip(jobs,L):
            path_,by,size=anh.M[k];i=pg.evaluate(f"nap('{path_}','{by}',{size},{ki})");D=i['dt']
            A=a if a in D else next((x for x in D if a and x.lower().endswith(a.lower())),None) or next((x for x in D if any(q in x for q in('Idle','Swimming_Normal','Flying','Swim'))),D[0])
            if ng:v=canh or (goc[0],goc[1],4.2,.85);pg.evaluate('a=>chup(...a)',[A,t,*v])
            else:
                pg.evaluate('a=>chup(...a)',[A,t,goc[0],goc[1],3.9,.45]) if not canh else pg.evaluate('a=>chup(...a)',[A,t,*canh])
            im=Image.open(io.BytesIO(pg.locator('#c').screenshot())).convert('RGB');ImageDraw.Draw(im).text((6,4),f'{n} {int(i["tam"])}',fill='#102a26',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15));out.append(im)
        br.close()
    ghep(out,cot,path)
if __name__=='__main__':
    nhom('goc','ca','/tmp/g_ca.jpg',cot=7,w=340,h=280);nhom('goc','thu','/tmp/g_thu.jpg',cot=4,w=520,h=400);nhom('goc','khunglong','/tmp/g_kl.jpg',cot=3,w=520,h=400);nhom('goc','khac','/tmp/g_kh.jpg',cot=3,w=520,h=400);nhom('goc','nam','/tmp/g_nam.jpg',(.45,.05),cot=6,w=340,h=520);nhom('goc','nu','/tmp/g_nu.jpg',(.45,.05),cot=5,w=340,h=520)
