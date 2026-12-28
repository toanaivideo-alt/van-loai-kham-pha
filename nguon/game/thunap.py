# ghi lại mã của mọi cách vẽ trong trò chơi vào site/bonap.js để dịch sẵn lúc tải. Chạy lại sau mỗi lần đổi vật liệu: python3 thunap.py
import sys,json;sys.path.insert(0,'/home/claude/game')
import choi,time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
    pg=b.new_context(viewport={'width':640,'height':400},device_scale_factor=1.25).new_page();pg.set_default_timeout(400000)
    pg.on('pageerror',lambda e:print('ERR',str(e)[:300],flush=True));pg.route('**/fonts.g*/**',lambda r:r.abort());pg.route('**/bonap.js*',lambda r:r.fulfill(status=200,content_type='text/javascript',body='var BONAP=null;'))
    pg.add_init_script("""window.requestAnimationFrame=f=>1;window.tick=(n,dt)=>{for(let i=0;i<n;i++)G.step(dt||.033)};window.NP=new Map();window.SD=new Map();const u0=WebGL2RenderingContext.prototype.useProgram;WebGL2RenderingContext.prototype.useProgram=function(p){if(p&&window.DAU&&p._k)SD.set(p._k,(SD.get(p._k)||0)|window.DAU);return u0.call(this,p)};const o=WebGL2RenderingContext.prototype.linkProgram;WebGL2RenderingContext.prototype.linkProgram=function(p){const S=this.getAttachedShaders(p);let v='',f='';for(const s of S)if(this.getShaderParameter(s,this.SHADER_TYPE)===this.VERTEX_SHADER)v=this.getShaderSource(s);else f=this.getShaderSource(s);const k=v+'\\u0001'+f;p._k=k;if(!NP.has(k))NP.set(k,1);if(window.DAU)SD.set(k,(SD.get(k)||0)|window.DAU);return o.call(this,p)};
     for(const k of['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced'])WebGL2RenderingContext.prototype[k]=()=>{};""")
    pg.goto(f'http://127.0.0.1:{choi.sv.server_address[1]}/play.html');pg.wait_for_function("document.getElementById('go').disabled===false",polling=300);J=pg.evaluate
    J("G.start();G.sv.nhan=1;G.sv.T=.42;G.setWx('quang',9999);G.Q.dpr=.85;G.resize();tick(3)")
    ve="for(let i=0;i<3;i++){G.step(.016);G.post.render(G.sc,G.cam)}"
    def moi(n):print(n,J("()=>{%s;return NP.size}"%ve),flush=True)
    moi('dau')
    for k in range(6):
        J("k=>{const L=GW.LAND[k];const x=L.x+50,z=L.z+20;G.pl.p.set(x,GW.hAt(x,z)+.3,z);G.nearby();tick(10)}",k);pg.wait_for_timeout(1500);moi('vung%d'%k)
    for T,w in((.95,'quang'),(.42,'mua'),(.42,'baotuyet'),(.42,'giong'),(.6,'bui'),(.95,'cucquang'),(.42,'baotu'),(.95,'saobang'),(.42,'cauvong')):
        J("([T,w])=>{G.sv.T=T;try{G.setWx(w,99)}catch(e){}tick(40)}",[T,w]);moi(w)
    J("G.setWx('quang',9999);G.sv.T=.42")
    for x,z,n in((1700,0,'bien'),(5600,-2262,'sondoong'),(5740,-2275,'sd2'),(2380,-560,'cay'),(1540,-470,'cau'),(82,1741,'ben'),(20,2440,'daorong'),(20,2745,'longnui'),(-411,-1190,'chanfan'),(-498,-1470,'dinhfan'),(0,40,'trai')):
        J("([x,z])=>{G.pl.p.set(x,GW.hAt(x,z)+.4,z);G.nearby();tick(20);if(n==='daorong'){G.batKhien();tick(20)}if(n==='trai'){G.sv.rg.on=0}}".replace('[x,z]','[x,z,n]'),[x,z,n]);pg.wait_for_timeout(1500);moi(n)
    for k in range(6):
        J("k=>{const c=GW.CAV[k];if(!c)return;G.pl.p.set(c.x+10,GW.hAt(c.x+10,c.z)+.4,c.z);G.nearby();tick(20)}",k);pg.wait_for_timeout(800);moi('hang%d'%k)
    J("""()=>{const d=GW.DAO;G.pl.p.set(d.x,GW.hAt(d.x,d.z)+.4,d.z);G.nearby();tick(20)}""");pg.wait_for_timeout(1200);moi('dao')
    for t in('trong tau','xe','van','bay','lan'):
        try:
            J({"trong tau":"G.diToi('tau');tick(130)","xe":"G.pl.p.set(10,GW.hAt(10,60)+.2,60);G.callCar&&G.callCar();tick(60);G.carIn&&G.carIn();tick(30)","van":"G.carOut&&G.carOut();tick(20);G.goiVan&&G.goiVan();tick(40)","bay":"G.goiPhi('bay');tick(60);G.vaoPhi('bay');tick(30)","lan":"G.roiPhi&&G.roiPhi();G.goiPhi('lan');tick(30)"}[t])
        except Exception as e:print(t,str(e)[:90])
        moi(t)
    J("G.pl.p.set(0,GW.hAt(0,40)+.3,40);G.nearby();tick(5)")
    n=J("S.length");DA=set();ca=J("()=>{window.KH=new Set();window.KHOA=M=>{let k='';M.traverse(o=>{for(const m of[].concat(o.material||[]))k+=m.customProgramCacheKey()+(m.transparent?'T':'')+'|'});return k};return 0}")
    for a in range(0,n,24):
        r=J("""async([a,b])=>{const L=[];for(let i=a;i<b;i++)if(!G.MS[i]&&!S[i].dt)L.push(i);L.forEach(i=>G.want(i));const t=performance.now();while(L.some(i=>G.MS[i]&&!G.MS[i].D)&&performance.now()-t<25000)await new Promise(r=>setTimeout(r,30));
          const K=[],M=new THREE.Matrix4();let v=0;for(let i=a;i<b;i++){const m=G.MS[i];if(!m||!m.D)continue;const q=KHOA(m.M);window.KC=window.KC||{};KC[q]=(KC[q]||0)+1;if(KC[q]>5||S[i].plant&&KC[q]>1)continue;KH.add(q);K.push(q);G.hi(i);G.step(.016);M.makeTranslation(G.pl.p.x,G.pl.p.y+1,G.pl.p.z);m.M.set(0,M,.1,.1,0,0);m.M.done(1);G.post.render(G.sc,G.cam);const t1=performance.now();while(m.H&&!m.H.M&&performance.now()-t1<15000)await new Promise(r=>setTimeout(r,30));if(m.H&&m.H.M){const q2='H'+KHOA(m.H.M);if(!KH.has(q2)){KH.add(q2);K.push(q2);G.step(.016);if(m.H&&m.H.M){m.H.M.set(0,M,.1,.1,0,0);m.H.M.done(1);G.post.render(G.sc,G.cam)}}}}
          for(const i of L)try{G.freeS(i)}catch(e){}return K}""",[a,min(n,a+24)])
        if r:print(a,r,J('NP.size'),flush=True)
    for i in range(25):
        J("i=>{window.zNG=G.NG_();G.sv.ng=i;G.taiNguoi()}",i)
        for q in range(60):
            pg.wait_for_timeout(100)
            if J("G.NG_()!==zNG&&!!G.NG_()"):break
        J("()=>{G.pl.p.set(0,GW.hAt(0,40)+.3,40);G.pl.mount=null;G.nearby();G.sv.kl.mac=1;G.sv.kl.giap=1;tick(4)}");moi('nv%d'%i)
    # hình xem trước trong bảng loài
    for i in J("()=>{const o={};S.forEach((s,i)=>{const k=[s.plant,s.hab,!!s.mau,s.r].join();o[k]=o[k]??i});return Object.values(o).slice(0,14)}"):
        J("i=>{G.pvw&&G.pvw(i,0);return 0}",i);pg.wait_for_timeout(700);J("()=>{try{G.pvs(.3,2)}catch(e){}}")
    print('bang',J('NP.size'));J("G.open(null)")
    TRC=set(J("[...NP.keys()]"))
    # sáu tầng Địa Tâm và chuyến lái xuống
    if J("!!GW.DTK"):
        for k in range(1,7):
            J("k=>{window.DAU=1<<k}",k)
            J("k=>{G.pl.phi=null;G.sv.dt.tau=1;G.sv.dt.sau=6;G.denKhu1(k);tick(30)}",k);pg.wait_for_timeout(2500);J("tick(20)");moi('tầng %d'%k)
        J("()=>{window.DAU=128;G.roiBen(1);for(let i=0;i<40;i++)G.giengBuoc(1/60);G.post.render(G.DTC2_().S,G.DTC2_().K);let n=0;while(G.DTR_()&&n++<9000){G.DTR_().hp=100;G.giengBuoc(1/20)}}");moi('giếng')
        J("window.DAU=0;G.lenMat();tick(150)")
        for a in range(0,n,24):
            r=J("""async([a,b])=>{const L=[];for(let i=a;i<b;i++)if(!G.MS[i]&&S[i].dt)L.push(i);L.forEach(i=>G.want(i));const t=performance.now();while(L.some(i=>G.MS[i]&&!G.MS[i].D)&&performance.now()-t<25000)await new Promise(r=>setTimeout(r,30));
              const K=[],M=new THREE.Matrix4();let v=0;for(let i=a;i<b;i++){const m=G.MS[i];if(!m||!m.D||!S[i].dt)continue;const q=KHOA(m.M);window.KC=window.KC||{};window.DAU=1<<(S[i].khu||1);KC[S[i].khu+q]=(KC[S[i].khu+q]||0)+1;if(KC[S[i].khu+q]>3||S[i].plant&&KC[S[i].khu+q]>1)continue;KH.add(q);K.push(q);G.hi(i);G.step(.016);M.makeTranslation(G.pl.p.x,G.pl.p.y+1,G.pl.p.z);m.M.set(0,M,.1,.1,0,0);m.M.done(1);G.post.render(G.sc,G.cam);const t1=performance.now();while(m.H&&!m.H.M&&performance.now()-t1<15000)await new Promise(r=>setTimeout(r,30));if(m.H&&m.H.M){const q2='H'+KHOA(m.H.M);if(!KH.has(q2)){KH.add(q2);K.push(q2);G.step(.016);if(m.H&&m.H.M){m.H.M.set(0,M,.1,.1,0,0);m.H.M.done(1);G.post.render(G.sc,G.cam)}}}}
              window.DAU=0;for(const i of L)try{G.freeS(i)}catch(e){}return K}""",[a,min(n,a+24)])
            if r:print(a,r,J('NP.size'),flush=True)
    print('thêm cho Địa Tâm',J('NP.size')-len(TRC));L=J("[...NP.keys()]");l=[];D={};P=[];MD=dict(J('[...SD.entries()]'))
    def ma(t):
        o=[]
        for x in t.split('\n'):
            if x not in D:D[x]=len(l);l.append(x)
            o.append(D[x])
        return o
    for k in sorted(L,key=lambda k:-len(k)):
        v,f=k.split('\x01');P.append([ma(v),ma(f)]+([] if k in TRC else [MD.get(k,0) or 254]))
    t='var BONAP='+json.dumps({'l':l,'p':P},ensure_ascii=False,separators=(',',':'))+';';open('/home/claude/game/site/bonap.js','w').write(t);import gzip;import collections;print('mặt nạ',collections.Counter(q[2] for q in P if len(q)>2),{b:sum(1 for q in P if len(q)>2 and q[2]>>b&1) for b in range(1,8)});print('cách vẽ',len(P),'cỡ',len(t)//1024,'KB, nén',len(gzip.compress(t.encode()))//1024);b.close()
