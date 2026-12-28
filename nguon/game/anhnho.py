# dựng lại ảnh nhỏ của loài: python3 anhnho.py "biểu thức JS chọn loài s"  (ghi vào site/tnN.webp)
import sys,re,io,base64;sys.path.insert(0,'/home/claude/game')
import choi
from playwright.sync_api import sync_playwright
from PIL import Image
h=open('/home/claude/game/site/play.html').read();sc=[x for x in re.findall(r'<script src="([^"]+)"',h) if x not in('game.js',)]
open('/home/claude/game/site/_tn.html','w').write('<!doctype html><body><canvas id="c"></canvas>'+''.join(f'<script src="{s}"></script>' for s in sc)+'''<script>
const W=320,H=240,r=new THREE.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,alpha:true,preserveDrawingBuffer:true});r.setSize(W,H,false);r.outputEncoding=THREE.sRGBEncoding;r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=1.15;const rimU={value:new THREE.Color(.25,.22,.18)};
window.ve=async i=>{const s=S[i];if(s.mau)await napMau(s.mau.f);const o={cap:9000,q:.7,il:.3};const D=s.mau?bakeMau(i,o):bakeSpecies(i,s.fl?{lod:0}:o);if(window.daLoai)D.da=daLoai(s);const sc=new THREE.Scene();sc.fog=new THREE.FogExp2(0,0);const M=GW.vatMesh(D,1,rimU,0),m=new THREE.Matrix4();M.set(0,m,.1,.1,0,0);M.done(1);sc.add(M);const l=new THREE.DirectionalLight(0xfff0d8,2.8);l.position.set(3,6,4);sc.add(l,new THREE.HemisphereLight(0xcfe0ff,0x7a6a50,1));
 const b=new THREE.Box3(),v=new THREE.Vector3(),P=D.P||D.pos;for(let k=0;k<D.V*3;k+=3)b.expandByPoint(v.set(P[k],P[k+1],P[k+2]));const c0=b.getCenter(new THREE.Vector3()),z=b.getSize(new THREE.Vector3());const c=new THREE.PerspectiveCamera(26,W/H,.02,400),a=s.fl?.6:.85;const cw=Math.abs(Math.sin(a))*z.x+Math.abs(Math.cos(a))*z.z,R=Math.max(z.y*1.12,cw/1.33*1.1,.05)/2/Math.tan(13*Math.PI/180)+Math.max(z.x,z.z)*.42;c.position.set(c0.x+Math.cos(a)*R,c0.y+R*.2,c0.z+Math.sin(a)*R);c.lookAt(c0);c.updateMatrixWorld();if(U.cam&&U.cam.value.copy)U.cam.value.copy(c.position);U.t.value=2;r.setClearColor(0,0);r.clear();r.render(sc,c);M.free&&M.free();return document.getElementById('c').toDataURL('image/png')};
</script>''')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':400,'height':300});pg.on('pageerror',lambda e:print('ERR',str(e)[:300],flush=True))
    pg.goto(f'http://127.0.0.1:{choi.sv.server_address[1]}/_tn.html');pg.evaluate("()=>{try{U.t}catch(e){window.U=GW.U}}");L=pg.evaluate(f"S.map((s,i)=>i).filter(i=>{{const s=S[i];return {sys.argv[1]}}})");print(len(L),flush=True);A={};loi=[]
    for i in L:
        try:d=pg.evaluate(f"ve({i})")
        except Exception as e:loi.append((i,str(e)[:80]));continue
        t=i//100
        if t not in A:
            try:A[t]=Image.open(f'/home/claude/game/site/tn{t}.webp').convert('RGBA')
            except Exception:A[t]=Image.new('RGBA',(1600,1200),(0,0,0,0))
        im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA').resize((160,120),Image.LANCZOS);A[t].paste(im,(i%10*160,i%100//10*120))
    for t in A:A[t].save(f'/home/claude/game/site/tn{t}.webp',quality=84,method=6)
    print('xong',sorted(A),loi[:5],len(loi));b.close()
