p='/home/claude/game/site/game.js';s=open(p).read()
def R(a,b,n=1):
    global s
    c=s.count(a);assert c>=1,('THIẾU',a[:110])
    if n and c!=n:print('chú ý',c,a[:70])
    s=s.replace(a,b)
R("// ---------- hỗ trợ ngắm:",open('/home/claude/game/moi_hang.js').read()+"// ---------- hỗ trợ ngắm:")
# máy quay
R("if(y<hAt(x,z)+.32||","if(y<hAt(x,z)+.32||hangI>=0&&y>GW.ceilAt(x,z)-.4||")
R("const gh=hAt(cam.position.x,cam.position.z)+.28;if(cam.position.y<gh)cam.position.y=gh;","const gh=hAt(cam.position.x,cam.position.z)+.28;if(cam.position.y<gh)cam.position.y=gh;if(hangI>=0){const c=GW.ceilAt(cam.position.x,cam.position.z)-.35;if(cam.position.y>c)cam.position.y=Math.max(gh-.1,c)}")
R("+(pl.car?cl(hyp(CAR.vx,CAR.vz)*.5,0,16):mv.run?4:0)","+(pl.car?cl(hyp(CAR.vx,CAR.vz)*.5,0,16):pl.van?cl(hyp(pl.v.x,pl.v.z)*.45,0,13):mv.run?4:0)")
# đi lại
R("const deep=h<-1.15&&pl.p.y<-.75;","const deep=!pl.van&&h<-1.15&&pl.p.y<-.75;")
R(" if(pl.swim){let vy=0;"," if(pl.van)vanDi(dt,wxv,wzv,il2,jump,down);else if(pl.swim){let vy=0;")
R("if(pl.p.y<=h2+(pl.gnd&&pl.v.y<=0?.35:0)){","if(pl.van){pl.gnd=false;pl.swim=false}else if(pl.p.y<=h2+(pl.gnd&&pl.v.y<=0?.35:0)){")
R("const ai=pl.aim>0||pl.scanning||tb.aim;if(ai){","const ai=(pl.aim>0||pl.scanning||tb.aim)&&!(pl.van&&v>3);if(ai){")
# dáng đứng trên ván
R(" H.hips.rotation.z=lp(H.hips.rotation.z,0,k);if(!pl.gnd){"," H.hips.rotation.z=lp(H.hips.rotation.z,0,k);if(pl.van){const q=cl(v/16),b=Math.sin(t*2.1)*.04;set(H.lL.a,.34,0,.42+q*.2);set(H.lR.a,-.34,0,.12+q*.1);set(H.lL.b,0,0,-.62-q*.35);set(H.lR.b,0,0,-.62-q*.35);set(H.aL.a,.95+b-(pl.vr||0),0,.15);set(H.aR.a,-.95+b-(pl.vr||0),0,.15);set(H.aL.b,0,0,.4);set(H.aR.b,0,0,.4);set(H.tor,(pl.vr||0)*.5,.5,-.12-q*.22);H.hips.position.y=.9-q*.1}else if(!pl.gnd){")
# xe
R("const c=CAR,ca=Math.cos(c.a)","if(sv.pin.xe0){iz=0;jump=0}const c=CAR,ca=Math.cos(c.a)")
R("carPose(1-Math.exp(-18*dt));tV.set(","hetPin('xe',Math.abs(c.sp)*dt,bo?1.7:wet?1.3:1);carPose(1-Math.exp(-18*dt));tV.set(")
R("function callCar(){if(pl.dead||ui)return;","function callCar(){if(pl.dead||ui)return;if(pl.van)xuongVan();if(hangI>=0){toast('Xe không vào được hang','Ra ngoài rồi gọi xe.');return}")
R("function carIn(){if(pl.mount)dismount();","function carIn(){if(pl.mount)dismount();if(pl.van)xuongVan();")
R("Space nhảy, E xuống xe. Xe lội được nước.'","Space nhảy, E xuống xe. Xe chạy pin mặt trời, dừng ngoài nắng để sạc.'")
# phím
R("if(k==='KeyV')callCar();","if(k==='KeyV')callCar();if(k==='KeyN')goiVan();")
R("KeyQ:()=>throwIt()}","KeyQ:()=>throwIt(),KeyR:()=>goiVan()}")
R("({car:callCar,","({van:goiVan,car:callCar,")
# môi trường, vòng lặp
R("function env(dt){","function env(dt){env0(dt);envHang()}\nfunction env0(dt){")
R("// ---------- vòng lặp\n","// ---------- vòng lặp\n")
R("move(dt);if(started)vitals(dt);","move(dt);buocHang(dt);sacPin(dt);if(started)vitals(dt);")
R("H.g.visible=!pl.dead","vanVe(dt);if(pl.van){H.g.quaternion.copy(VAN.quaternion);H.g.position.y+=.09}H.g.visible=!pl.dead")
R("water.visible=true;","water.visible=hangI!==2;")
R("H=hero();roverModel();","H=hero();roverModel();xeTamPin();vanModel();cuaHang();")
R("pl.p.y=Math.max(pl.p.y,hAt(pl.p.x,pl.p.z));","pl.p.y=Math.max(pl.p.y,hAt(pl.p.x,pl.p.z));hangI=-1;")
R("fxHud();$('hud').classList.toggle('car',!!pl.car);","fxHud();pinHud();$('hud').classList.toggle('car',!!pl.car);")
R("$('wn').textContent=WX[wx.k].n;$('ln').textContent=","$('wn').textContent=hangI>=0?'Trong hang':WX[wx.k].n;$('ln').textContent=hangI>=0?HANG[hangI][0]:")
R("scT=0;if(scE)scE.scn=0;scE=null;$('scn').style.opacity=0;return}","scT=0;if(scE)scE.scn=0;scE=null;$('scn').style.opacity=0;return}vong(dt);")
R("GT.forEach((g,i)=>{const on=","GT.forEach((g,i)=>{const on=",1)
R("function fxList(){const W=WX[wx.k],L=[],a=","function fxList(){const W=hangI>=0?{}:WX[wx.k],L=[],a=")
R(" let fo=null;for(const e of NEAR)if(!e.dead&&(e.g&&e.g.foe>0"," if(pl.car||pl.van){const k=pl.car?'xe':'van';if(sacI)a('sac','Đang sạc nắng','#ffd24a',sv.pin[k]/100,sacI>.6?'Nắng mạnh':sacI>.25?'Nắng yếu':'Rất ít nắng','Đứng yên tới khi đủ pin.',1);else if(sv.pin[k+'0'])a('pin','Hết pin','#ff7a4a',sv.pin[k]/100,'','Dừng hẳn để tấm pin nạp điện.')}let fo=null;for(const e of NEAR)if(!e.dead&&(e.g&&e.g.foe>0")
R("const nextEv=()=>{const k=wx.nx;if(","const nextEv=()=>{const k=wx.nx;if(hangI>=0||")
R("function teleport(i){const L=","function teleport(i){if(pl.van)xuongVan();const L=")
R("window.G={CAR,","window.G={get hangI(){return hangI},LOI,goiVan,vanDi,sacPin,kySinh,think,CTR,vong,nangLuong,EN,GR,CAR,")
R("const d=hyp(x-pl.p.x,z-pl.p.z);thunder(d);","const d=hyp(x-pl.p.x,z-pl.p.z);if(hangI>=0){U.flash.value=0;return}thunder(d);")
R("if(W.bolt&&started)","if(W.bolt&&started&&hangI<0)")
R("function tornado(dt){","function tornado(dt){if(hangI>=0)return;")
# bụi cây xào xạc khi đi qua
R("if(mv.run)puff(x,h+.06,z,.22)}","if(mv.run)puff(x,h+.06,z,.22);for(const e of FLN){if(e.s.tier>2||e.s.tier<1)continue;const d=hyp(e.x-x,e.z-z);if(d<.8+e.hh*.3){noise(.16,2600,.09,'bandpass');const c=e.s.m[1].leaf;for(let i=0;i<(mv.run?6:3);i++)vfx.add1(e.x+rr2(-.5,.5),e.y+rr2(.3,.9)*e.hh,e.z+rr2(-.5,.5),pl.v.x*.15+rr2(-.6,.6),rr2(.2,1.2),pl.v.z*.15+rr2(-.6,.6),1.1,.1,Array.isArray(c)?c[i%c.length]:'#8ab04a',2.4);break}}}")
open(p,'w').write(s)
h='/home/claude/game/site/play.html';t=open(h).read()
def H(a,b):
    global t
    assert a in t,a[:80];t=t.replace(a,b,1)
if 'id="rp"' not in t:
    H('<div id="ro"><label>Dưỡng khí','<div id="rp" style="display:none"><label id="rpl">Pin</label><u><s id="vp"></s></u></div><div id="ro"><label>Dưỡng khí')
    H('<span><kbd>Q</kbd>Ném đá</span></div>','<span><kbd>Q</kbd>Ném đá</span><span><kbd>R</kbd>Ván lướt</span></div>')
    H('<button data-a="car">Gọi xe</button>','<button data-a="car">Gọi xe</button><button data-a="van">Ván lướt</button>')
open(h,'w').write(t)
