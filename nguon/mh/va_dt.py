# vá Địa Tâm: luôn chép lại bản gốc trong luu_truocdt rồi áp các sửa đổi
import shutil,re,os
DTAM=os.environ.get('DTAM','1')!='0'   # DTAM=0: chỉ lấy phần làm đẹp sinh vật, không mở Địa Tâm
G='/home/claude/game/';B='/home/claude/mh/luu_truocdt/'
def ed(f,L):
    s=open(B+f.split('/')[-1]).read()
    if not DTAM:
        if 'world' in f:
            k=[i for i,q in enumerate(L) if q[0].startswith('uRx:{value:D.rx||1}}')][0];L=L[k:]
        elif re.search('data6|data8|flora',f):L=[]
    for a,b,*n in L:
        n=n[0] if n else 1
        assert s.count(a)==n,(f,s.count(a),a[:100]);s=s.replace(a,b)
    open(G+f,'w').write(s)
DT=r'''// ---------- Địa Tâm, khu 1: Rừng Đồng Xanh. Sảnh ngầm rộng, có sông đồng, cột đá nối trần, hố tàu ở phía tây
const DTX=CX+2960,DTZ=-2960,DTB={x:DTX-185,z:DTZ-140,r:24,y:9},DTC=[[-52,158,20],[128,-104,24],[186,112,17],[-236,48,18],[36,-236,17],[236,-22,15],[-96,-262,15],[72,232,16]],
dtSong=u=>60*Math.sin(u*.014)+20*Math.sin(u*.041+1)+34,
dtD=(x,z)=>{const u=x-DTX,v=z-DTZ,r=Math.hypot(u,v),f=Math.atan2(v,u);let d=r-(334+44*Math.sin(f*3+1)+28*Math.sin(f*5+2.2))+(ns(x*.03+3,z*.03)-.5)*38+(ns(x*.11,z*.11+6)-.5)*9;const nz=(ns(x*.09+8,z*.09)-.5)*11+(ns(x*.27,z*.27)-.5)*4;for(const[a,b,R]of DTC)d=Math.max(d,R-Math.hypot(u-a,v-b)+nz);return d},
dtBen=(x,z)=>Math.hypot(x-DTB.x,z-DTB.z),
dtY=(x,z)=>{const u=x-DTX,v=z-DTZ,n=fb(x*.011+7,z*.011),n2=fb(x*.045+2,z*.045,3),n3=ns(x*.16,z*.16);let y=2+n*24+n2*4+(n3-.5)*.8;const q=y*.42+n2*1.6;y=lp(y,(Math.floor(q)+sm(.55,.95,q-Math.floor(q)))/.42-2.4,.45);const c=Math.abs(v-dtSong(u));y=lp(1.1+n2*.9,y,sm(9,46,c+(n2-.5)*14));y=lp(-2.7-n2*1.6,y,sm(4.5,11,c+(n2-.5)*5));const b=dtBen(x,z);y=lp(DTB.y+(n2-.5)*.5,y,sm(34,66,b));y=lp(DTB.y-6,y,sm(DTB.r-2.4,DTB.r+.4,b));return y},
dtH=(x,z,d)=>{const n=fb(x*.0085+11,z*.0085+4),n1=ns(x*.045+3,z*.045+7),n2=ns(x*.15,z*.15+4);if(d>=0)return 15-d*2.4;const u=cl(-d/88),v=Math.sqrt(1-(1-u)*(1-u));let y=lp(12,62+62*n,Math.pow(v,.85))+(n1-.5)*20*v+(n2-.5)*5*v;return y+70*sm(DTB.r+7,DTB.r-1,dtBen(x,z))};
CAV.push({k:7,x:DTX,z:DTZ,R:432,ch:[],tn:[],cua:[],ho:[]});
'''+open('/home/claude/mh/dt_tang.txt').read()
SHD=r'''
vec3 kF=vec3(0.);float kD=0.;vec4 oF(vec3 p){vec3 i=floor(p-.5);float a=9.,b=9.;vec3 C=vec3(0.),H=vec3(0.);for(int k=0;k<8;k++){vec3 c=i+vec3(k&1,k>>1&1,k>>2&1);vec3 q=fract(c*vec3(.1031,.103,.0973));q+=dot(q,q.yxz+33.33);q=fract((q.xxy+q.yxx)*q.zyx);vec3 o=c+.5+(q-.5)*.8;float d=distance(p,o);if(d<a){b=a;a=d;C=o;H=q;}else if(d<b)b=d;}kF=normalize(H-.5);return vec4(dot(p-C,kF),b-a,H.x,a);}vec3 kimE(vec3 r,float ro){float y=r.y;vec3 c=mix(uKh*.75,uKt*1.35,smoothstep(-.05,.95,y));c=mix(c,(uKh+uKt)*vec3(.34,.24,.15),smoothstep(.08,-.55,y));float a=atan(r.z,r.x),b=smoothstep(.34,.0,abs(fract(a*1.114+y*.55)-.5))*smoothstep(-.05,.22,y)*smoothstep(1.,.45,y),b2=smoothstep(.1,.0,abs(fract(a*.637+.3-y*.4)-.5))*smoothstep(-.3,.1,y)*smoothstep(.7,.2,y);return c+uKh*(b*2.1+b2*2.6)*(1.-ro*.9);}
'''
ed('site/world.js',[
 ("const caveAt=(x,z)=>{",DT+"const caveAt=(x,z)=>{"),
 ("if(k===6)return sdo(x,z).d;","if(k===6)return sdo(x,z).d;if(k===7)return DTK.k>1?dtD2(DTK.k,x,z):dtD(x,z);"),
 ("if(k===6)return sdY(x,z)+sm(-7,8,d)*56;","if(k===6)return sdY(x,z)+sm(-7,8,d)*56;if(k===7)return(DTK.k>1?dtY2(DTK.k,x,z):dtY(x,z))+sm(9,18,d)*64;"),
 ("let m=1e9;for(const h of c.ch)","let m=1e9,lo=1e9;for(const h of c.ch)"),
 ("m=Math.min(m,Math.hypot(x+wv-A.x-dx*t,z-wv-A.z-dz*t)-w)}return m+(ns(x*.09+k*5,z*.09)-.5)*9+(ns(x*.28,z*.28+k)-.5)*3}","const g=Math.hypot(x+wv-A.x-dx*t,z-wv-A.z-dz*t);m=Math.min(m,g-w);const t2=cl(((x+wv-A.x)*dx+(z-wv-A.z)*dz)/(dx*dx+dz*dz));lo=Math.min(lo,Math.hypot(x+wv-A.x-dx*t2,z-wv-A.z-dz*t2))}return Math.min(m+(ns(x*.09+k*5,z*.09)-.5)*9+(ns(x*.28,z*.28+k)-.5)*3,lo-5.6+(ns(x*.17+k*3,z*.17)-.5)*2.4)}"),
 ("y=lp(y,4.2,sm(15,8,Math.hypot(x-e.x,z-e.z)))","y=lp(y,4.2,sm(27,18,Math.hypot(x-e.x,z-e.z)))"),
 ("return y+sm(-3.5,8,d)*52};","return y+sm(7,15,d)*52};"),
 (":d<0?4.6+Math.min(25,2.6+Math.pow(-d,.86)*1.12)",":hangTran(x,z,d,d<0?4.6+Math.min(25,2.6+Math.pow(-d,.86)*1.12)"),
 ("*Math.min(2,-d*.2):7.2-d*1.5;","*Math.min(2,-d*.2):7.2),hangTran=(x,z,d,y)=>{if(d<-7)return y;const t=cl((1-d)/8),b=hAt(x,z)-3;return d>2.5?b:b+(Math.max(y,b+11)-b)*Math.pow(1-(1-t)*(1-t),.75)};"),
 ("ceilH=(k,x,z,d)=>k===6?sdH(x,z,d):","dtTran=(x,z,d,y)=>{if(d<-9)return y;const t=cl((1.5-d)/10.5),f=Math.pow(1-(1-t)*(1-t),.75),b=hAt(x,z)-3-Math.max(0,d-1.5)*.6;return d>3?b:b+(Math.max(y,b+14)-b)*f},ceilH=(k,x,z,d)=>k===6?sdH(x,z,d):k===7?dtTran(x,z,d,DTK.k>1?dtH2(DTK.k,x,z,d):dtH(x,z,d)):"),
 ("const m=cl(ns(x*.11,z*.11)*1.3-.15),q=CC[cv];","const m=cl(ns(x*.11,z*.11)*1.3-.15),q=CC[cv];if(cv===7){dtMau(X,z,k);continue}"),
 (":i*CS-HALF<-2040&&j*CS-HALF<-2040?[.3,.28,.24]:",":i*CS-HALF<-2040&&j*CS-HALF<-2040?[.3,.28,.24]:i*CS-HALF>2480&&j*CS-HALF<-2480?[.15,.125,.1]:"),
 (":LM[k]===8?[.075,.068,.066]:",":i*CS-HALF>2480&&j*CS-HALF<-2480?[.05,.2,.17]:LM[k]===8?[.075,.068,.066]:"),
 ("Object.assign(GW,{gyTruoc,","Object.assign(GW,{DTK,dtNap,DTX,DTZ,DTB,DTC,dtSong,dtBen,gyTruoc,"),
 # nước trong Địa Tâm: suối đồng màu ngọc
 ("vec3 deep=mix(vec3(.11,.27,.25),vec3(.015,.075,.12),smoothstep(0.,10.,dp))","vec3 deep=(vP.x>10400.&&vP.z<-2480.?mix(uDa,uDb,smoothstep(0.,5.,dp)):mix(vec3(.11,.27,.25),vec3(.015,.075,.12),smoothstep(0.,10.,dp)))"),
 ("fragmentShader:`uniform sampler2D uH;uniform float uT,uFD;","fragmentShader:`uniform sampler2D uH;uniform vec3 uDa,uDb;uniform float uT,uFD;"),("uniforms:{uH:{value:GW.ht},uT:U.t,","uniforms:{uDa:GW.DTN[0],uDb:GW.DTN[1],uH:{value:GW.ht},uT:U.t,"),("GW.water=scene=>{","GW.DTN=[{value:new THREE.Vector3(.1,.52,.46)},{value:new THREE.Vector3(.01,.2,.24)}];GW.water=scene=>{"),
 ("const D0=new Map();GW.dao=","const D0=new Map();GW.dtVe=(ren,[i0,i1,j0,j1])=>{D0.clear();if(GW.ht){const wd=i1-i0+1,hg=j1-j0+1,a=new Float32Array(wd*hg),b=new Uint8Array(wd*hg*4);for(let j=0;j<hg;j++)for(let i=0;i<wd;i++){const k=(j0+j)*HN+i0+i;a[j*wd+i]=HM[k];for(let c=0;c<4;c++)b[(j*wd+i)*4+c]=CM[k*4+c]}const S1=new THREE.DataTexture(a,wd,hg,THREE.RedFormat,THREE.FloatType),S2=new THREE.DataTexture(b,wd,hg,THREE.RGBAFormat),p=new THREE.Vector2(i0,j0);S1.minFilter=S1.magFilter=S2.minFilter=S2.magFilter=THREE.NearestFilter;try{ren.copyTextureToTexture(p,S1,GW.ht);for(const t of GW.cts)ren.copyTextureToTexture(p,S2,t)}catch(e){GW.ht.needsUpdate=true}S1.dispose();S2.dispose()}for(const c of ch)if(Math.abs(c.x-DTX)<510&&Math.abs(c.z-DTZ)<510){c.v=(c.v||0)+1;for(const q in c.m){scene.remove(c.m[q]);c.m[q].geometry.dispose();delete c.m[q]}c.cur=0}tK=null};GW.dao="),
 # hố trên mặt đất
 ("['b',5,60,-60,135]];","['b',5,60,-60,135],['h',2,120,150,104]];"),
 ("y=lp(e.y+(n2-.5)*(e.t==='n'?.6:2.4),y,sm(e.r*.92,e.r*1.45,d));","y=lp(e.y+(n2-.5)*(e.t==='n'?.6:e.t==='h'?1.2:2.4),y,sm(e.r*.92,e.r*1.45,d));if(e.t==='h'){y+=6.5*Math.exp(-((d-HOR-9)**2)/90)*(.75+.5*n1)+3*sm(.55,.8,n2)*sm(HOR+4,HOR+12,d)*sm(HOR+44,HOR+20,d);y=lp(e.y-7,y,sm(HOR-1.5,HOR+2.5,d+(n2-.5)*3))}"),
 ("const SITE=[];{const o={},P=","const HOR=58,SITE=[];{const o={},P="),
 ("Object.assign(GW,{DTX,","Object.assign(GW,{HOR,DTX,") if 0 else ("ruR,KL,","ruR,HOR,KL,"),
 # ---- vật liệu kim loại
 ("uRx:{value:D.rx||1}};","uRx:{value:D.rx||1},uKim:{value:D.kim?1:0},uKc:{value:new THREE.Color(D.kim?D.kim.s:'#000000').convertSRGBToLinear()},uKp:{value:new THREE.Color(D.kim?D.kim.g||'#2f8a72':'#000000').convertSRGBToLinear()},uKq:{value:new THREE.Vector3(...(D.kim&&D.kim.q||[8,.5,1]))},uKq2:{value:D.kim&&D.kim.ch||0},uKg:{value:new THREE.Vector3(D.kim&&D.kim.n||0,D.kim&&D.kim.op||0,D.kim&&D.kim.tr||0)},uKv:{value:new THREE.Vector4(...(D.kim&&D.kim.v||[0,0,0,1]))},uKh:U.hor,uKt:U.top};"),
 ("float sH;uniform int uLop;","float sH;uniform float uKim;uniform float uKq2;uniform vec4 uKv;uniform vec3 uKg,uKc,uKp,uKq,uKh,uKt;float kK=0.,kO=1.;"+SHD.strip()+"uniform int uLop;"),
 ("uLop==7?26.:9.;","uLop==7?26.:uLop==10?uKq.x:9.;"),
 (" else if(uLop==8){vec3 v=oV(q*F);h=(1."," else if(uLop==10&&uKg.x>.5){vec4 v=oF(q*F*vec3(1.,1.12,1.12)+.12*n3(q*3.));id=v.z;h=.5+v.x*.3;kO=1.;kK=(1.-smoothstep(.0,.035,v.y))*ro*.4;rg=.07;}\\n else if(uLop==10){vec3 w=q*uKq.x*.5;float v1=abs(n3(w*1.25+.9*n3(w*2.3)+3.)-.5),n1=n3(q*vec3(uKq.x*1.6,uKq.x*3.2,uKq.x*3.2)+n3(q*uKq.x)),mk=smoothstep(.42,.66,n3(q*2.3+2.));float ra=smoothstep(.03,.0,v1)*mk;h=.5+.34*n1-.22*ra+.05*n3(q*vec3(30.,150.,150.));id=.42+.2*n1;kK=smoothstep(.016,.0,v1)*mk*ro;kO=.72+.28*n1;rg=mix(.42,.22,h);if(uKv.x>0.){vec3 g=q+.012*(n3(q*uKv.x*.6)-.5);vec3 va=oV(g*uKv.x*vec3(.9,1.,1.)),vb=oV(g*uKv.x*2.1+7.);float ea=smoothstep(.0,.24,va.y)*(1.12-.5*va.x),eb=smoothstep(.0,.28,vb.y)*(1.1-.45*vb.x),cd=smoothstep(.35,.62,n3(q*1.7+4.)),e=mix(ea,eb,cd*.8);float o2=1.-smoothstep(.35,.8,px*uKv.x*1.3);h=mix(.62,e*.92+.08*n1,o2);id=mix(.5,mix(va.z,vb.z,cd),o2);kO=mix(.8,.35+.75*smoothstep(.0,.6,e),o2);kK=(1.-smoothstep(.0,.10,mix(va.y,vb.y,cd)))*mk*ro*o2*uKv.y;rg=mix(.55,.24,h)+.12*step(.75,id);}}\\n else if(uLop==8){vec3 v=oV(q*F);h=(1."),
 ("}diffuseColor.rgb=bc*'+(D.move?(","}'+(D.kim?'if(uKg.x<.5&&vU.x<.001&&vC4.a<.12){float pa=smoothstep(.5,.78,n3(vO*5.+3.)*.62+(1.-min(kO,lh<0.?1.:lh*1.25))*.45+.18*smoothstep(.3,-.6,vP4.w))*uKq.y;bc=mix(bc,uKp,pa);kO*=1.-.55*pa;}':'')+'diffuseColor.rgb=bc*'+(D.move?("),
 ("+vec3(.2,1.,.8)*max(0.,vHit)*.5","'+(D.kim?'+uKc*kK*uKq.z*(1.1+.9*sin(uTm*'+(D.tho?D.tho[1].toFixed(2):'1.6')+'+vO.x*3.))':'')+'+vec3(.2,1.,.8)*max(0.,vHit)*.5"),
 ("uniform float uXa;\\n'+LF+'","uniform float uXa;\\n'+(D.kim?'uniform float uTm;\\n':'')+LF+'"),
 ("+'if(lRg>=0.)roughnessFactor=lRg;","+(D.kim?'roughnessFactor=.34;':'')+'if(lRg>=0.)roughnessFactor=lRg;"),
 ("s.fragmentShader=s.fragmentShader.replace('#include <fog_fragment>'","s.fragmentShader=s.fragmentShader.replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\\n'+(D.kim?'metalnessFactor=vU.x>.001||vC4.a>.12||uKg.x>.5?0.:.62;':'')).replace('#include <fog_fragment>'"),
 ("{float fz=pow(1.-abs(dot(normalize(normal),normalize(vViewPosition))),3.5);","'+(D.kim?'if(lid<.5&&vC4.a<.5){float la=vU.x>.001?.55:1.;vec3 nK=inverseTransformDirection(normalize(normal),viewMatrix),vK=inverseTransformDirection(normalize(vViewPosition),viewMatrix);float nv=max(dot(nK,vK),0.),fK=pow(1.-nv,5.);vec3 sK=mix(diffuseColor.rgb*2.1+.015,vec3(.9),fK*.7);if(uKg.x<.5)gl_FragColor.rgb=gl_FragColor.rgb*mix(1.,.6,la)+sK*kimE(reflect(-vK,nK),roughnessFactor)*kO*vCS*la;else{vec3 B=diffuseColor.rgb,q0=vO*uKq.x*vec3(1.,1.12,1.12);oF(q0+.12*n3(vO*3.));nK=normalize(nK+kF*.42);nv=max(dot(nK,vK),0.);fK=pow(1.-nv,5.);vec4 g2=oF(q0*1.7-vK*.55+3.);vec3 k2=kF;vec4 g3=oF(q0*.8-vK*1.1+9.);vec3 k3=kF;vec3 rf=refract(-vK,nK,.62),r2=refract(-vK,normalize(nK+k3*.9),.5);vec3 I=kimE(normalize(rf+k2*.75),.05)*.75+kimE(normalize(r2+k2*.4),.05)*.6;float mI=dot(I,vec3(.33));I*=.25+1.25*mI;I+=smoothstep(.09,.0,g2.y)*.35*(uKh+uKt)+smoothstep(.05,.0,g3.y)*.25*uKh;float cd=.35+.65*nv;vec3 T=B*I*(1.5+.9*uKg.z)*mix(vec3(1.),B*1.6+.06,cd*.8);if(uKg.y>0.){vec3 op=.5+.5*cos(6.283*(vec3(0.,.33,.67)+nv*1.35+n3(vO*4.5)*1.7+dot(nK,vec3(.3,.5,.2))*.8));T=mix(T,op*op*(.35+.9*I),uKg.y*.62);sK=mix(sK,op,.4*uKg.y);}float fg=.06+.94*fK;vec3 rfl=kimE(reflect(-vK,nK),.02);gl_FragColor.rgb=gl_FragColor.rgb*.16+(T+rfl*fg*1.1+vec3(1.)*pow(max(0.,rfl.g-.7),2.)*.5)*vCS*la+uKc*kK*uKq.z*.32*la;}}':'')+'{float fz=pow(1.-abs(dot(normalize(normal),normalize(vViewPosition))),3.5);"),
 ("m.customProgramCacheKey=()=>'vat'+","m.customProgramCacheKey=()=>'vat'+(D.kim?'k'+(D.tho?D.tho[1].toFixed(2):''):'')+"),
 ("GW.vatMesh=(D,cap,rimU,shells)=>{","GW.vatMesh=(D,cap,rimU,shells)=>{if(D.kim==null)D.kim=S[D.i]&&S[D.i].kim||0;"),
])
ed('site/bake.js',[("function kieuDa(s){","function kieuDa(s){if(s.kim)return s.fl?null:[10,s.kim.a||.016];")])
ed('site/data6.js',[("['Hang Sơn Đoòng','#bff0dc','#1c2622']];","['Hang Sơn Đoòng','#bff0dc','#1c2622'],['Rừng Đồng Xanh','#5af0c8','#0c2a26']];")])
D8=open('/home/claude/mh/dt_data.txt').read()
ed('site/data8.js',[("addD16(T,id);","addD16(T,id);addD17(T,id);",1),("const addD16=(T,id)=>{",D8+"const addD16=(T,id)=>{")])
FLO=open('/home/claude/mh/dt_flora.txt').read()
ed('site/flora.js',[("const FL={};",FLO and "const FL={};")])
s=open(G+'site/flora.js').read().rstrip()+'\n'+(FLO if DTAM else '');open(G+'site/flora.js','w').write(s)
exec(open('/home/claude/mh/va_dt2.py').read())
import os
if DTAM:
    p=G+'site/data8.js';s=open(p).read();a='addD17(T,id);';assert s.count(a)==1;s=s.replace(a,a+'addTK(T,id);')
    b='const addD16=(T,id)=>{';s=s.replace(b,open('/home/claude/mh/dt_tk.txt').read()+b);open(p,'w').write(s)

# sửa mặt đất theo từng nút lưới: đào hố có gờ đất, lấp lại, san nền nhà
_p=G+'site/world.js';_s=open(_p).read();_a=" const LON=new Map(),gopO=(L)=>{";assert _s.count(_a)==1
_s=_s.replace(_a,r""" GW.goc=k=>D0.has(k)?D0.get(k):HM[k];GW.gocMau=new Map();
 GW.vung=(X0,z,r)=>{const x=X0>4000?X0-CX:X0;return[Math.max(1,Math.floor((x-r+HALF)/CS)),Math.min(HN-2,Math.ceil((x+r+HALF)/CS)),Math.max(1,Math.floor((z-r+HALF)/CS)),Math.min(HN-2,Math.ceil((z+r+HALF)/CS)),x]};
 GW.nut=k=>[(k%HN)*CS-HALF,Math.floor(k/HN)*CS-HALF];GW.OCS=CS;
 // đặt cao độ mới cho một nút; m: 0 giữ màu, 1 đất tươi, 2 trả màu gốc, 3 chỉ bỏ cỏ
 GW.datNut=(k,h,m=0,f=1)=>{if(!D0.has(k))D0.set(k,HM[k]);if(!GW.gocMau.has(k))GW.gocMau.set(k,[CM[k*4],CM[k*4+1],CM[k*4+2],CM[k*4+3]]);HM[k]=h;const g=GW.gocMau.get(k);if(m===1){const q=PAL[LM[k]>5?0:LM[k]][2];const nau=[.36,.24,.145];for(let c=0;c<3;c++)CM[k*4+c]=lp(CM[k*4+c],(q[c]*.42+nau[c]*.58)*255*.78,f);CM[k*4+3]*=1-f}else if(m===2)for(let c=0;c<4;c++)CM[k*4+c]=g[c];else if(m===3)CM[k*4+3]=0};
 GW.vaDat=(ren,X0,z,r,[i0,i1,j0,j1])=>{if(GW.ht&&ren){const wd=i1-i0+1,hg=j1-j0+1,a=new Float32Array(wd*hg),b=new Uint8Array(wd*hg*4);for(let j=0;j<hg;j++)for(let i=0;i<wd;i++){const k=(j0+j)*HN+i0+i;a[j*wd+i]=HM[k];for(let c=0;c<4;c++)b[(j*wd+i)*4+c]=CM[k*4+c]}const S1=new THREE.DataTexture(a,wd,hg,THREE.RedFormat,THREE.FloatType),S2=new THREE.DataTexture(b,wd,hg,THREE.RGBAFormat),p=new THREE.Vector2(i0,j0);S1.minFilter=S1.magFilter=S2.minFilter=S2.magFilter=THREE.NearestFilter;try{ren.copyTextureToTexture(p,S1,GW.ht);for(const t of GW.cts)ren.copyTextureToTexture(p,S2,t)}catch(e){GW.ht.needsUpdate=true}S1.dispose();S2.dispose()}
  for(const c of ch){if(Math.abs(c.x-X0)>CC*CS/2+r+4||Math.abs(c.z-z)>CC*CS/2+r+4)continue;c.v=(c.v||0)+1;tK=null;for(const q in c.m){const v=c.m[q].visible||q==c.cur;scene.remove(c.m[q]);c.m[q].geometry.dispose();delete c.m[q];if(+q===c.cur&&v){c.m[q]=build(c.i,c.j,+q,c.of);scene.add(c.m[q])}}}};
 const LON=new Map(),gopO=(L)=>{""");open(_p,'w').write(_s)
