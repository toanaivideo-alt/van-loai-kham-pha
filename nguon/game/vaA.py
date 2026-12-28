p='/home/claude/game/site/game.js';s=open('/home/claude/game/goc_site/game.js').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    assert c>=1,('THIẾU',a[:110])
    if n and c!=n:print('chú ý',c,a[:70])
    s=s.replace(a,b)
# ---- lưu trữ, vị trí
R("if(sv.mv!==2){sv.pos=null;sv.plant=[];sv.gate={}}","if(sv.mv!==3){sv.pos=null;sv.plant=[];sv.car=null;if(sv.mv!==2)sv.gate={}}")
R("sv.mv=2;","sv.mv=3;sv.pin=sv.pin||{xe:100,van:100};sv.hang=sv.hang||{};")
# ---- nơi sống
R("['cachepda','piraha'].includes(s.id)?'ho'","s.ho||['cachepda','piraha'].includes(s.id)?'ho'")
R("s.tree=pl&&s.g>=3.4","if(s.vua){s.agg=false;s.def=true;s.hp=1500}s.fS=new Set(s.food.map(f=>IX.get(f)));s.tree=pl&&s.g>=3.4")
# ---- thợ nướng dự phòng
R("try{d=bakeSpecies(j.i,j.opt)}catch(e){console.warn(e)}const c=JC[j.key];delete JC[j.key];c&&c(d);pump()},8)","const xong=d=>{const c=JC[j.key];delete JC[j.key];c&&c(d);pump()};if(S[j.i].mau){napMau(S[j.i].mau.f).then(()=>xong(bakeMau(j.i,j.opt))).catch(e=>{console.warn(e);xong(null)});return}try{d=bakeSpecies(j.i,j.opt)}catch(e){console.warn(e)}xong(d)},8)")
# ---- đặt chỗ
R("const y=hAt(x,z);if(hyp(x,z)>1135||hyp(x,z)<44&&s.agg)return false;","const y=hAt(x,z),cv=GW.caveAt(x,z);if(s.hang!=null){if(cv!==s.hang||y<.4)return false;return GW.caveD(cv,x,z)<-2.6-s.g*.55&&nAt(x,z)[1]>.66&&!GW.CAV[cv].cua.some(e=>hyp(e.x-x,e.z-z)<9)}if(cv>=0||hyp(x,z)>GW.RM-14||hyp(x,z)<44&&s.agg)return false;for(const m of GW.MOU)if(hyp(m.x-x,m.z-z)<(s.tree?20:11))return false;")
R("const CTR=s=>{const A=LD[s.w];","const CTR=s=>{const A=LD[s.w],K=GW.ZK;if(s.hang!=null){const c=GW.CAV[s.hang];return[c.x,c.z,168]}if(s.vua===7)return[A.x,A.z,120];if(s.vua){const c=s.w===3?300:170;return[A.x+A.ux*c*K,A.z+A.uz*c*K,110]}if(/^(baolong|tanlong|tamgiaclong|kiemlong|loilong|maolong)$/.test(s.id))return[A.x+A.ux*150*K,A.z+A.uz*150*K,230*K];")
R("s.hab==='mat'?470:430]","s.hab==='mat'?470*K:430*K]")
R("(A.z+B2.z)/2,400]","(A.z+B2.z)/2,400*K]")
R("if(s.fl)continue;const Lc=CTR(s)","if(s.fl||s.chu)continue;const Lc=CTR(s)")
R("const n=Math.round(s.b>=0?(s.tree?80:90):","const n=Math.round((s.hang!=null?.42:1.75)*(s.b>=0?(s.tree?80:90):")
R(":s.hab==='khi'?(s.g>5?18:40):130);",":s.hab==='khi'?(s.g>5?18:40):130));")
R("ng=hd>=10?4:hd>=4?5:hd>1?7:8;","ng=s.vua?1:s.hang!=null?(hd>=10?2:hd>=4?3:s.g>1.7?3:4):hd>=10?6:hd>=4?8:hd>1?10:11;")
R("s.b!=null||s.hab==='ho'?700:160","s.b!=null||s.hab==='ho'||s.hang!=null?700:160")
R(" sv.plant.forEach(q=>{const s=S[q[0]]"," kySinh();sv.plant.forEach(q=>{const s=S[q[0]]")
R("function populate(){","""// loài ký sinh: chỉ sống trên đúng vật chủ của nó
function kySinh(){for(const s of S){if(!s.chu)continue;const hs=s.chu.map(c=>IX.get(c)).filter(i=>i!=null);if(s.st){const H=[];for(const i of hs)H.push(...SPE[i]);H.sort((a,b)=>GW.hs(a.x*7|0,a.z*7|0)-GW.hs(b.x*7|0,b.z*7|0));let n=0;for(const h of H){if(n>70)break;const a=R()*TAU,len=/tamgui|tohong/.test(s.id),r=h.s.tree?trR(h)*(len?.9:1.2)+(len?.1:rr2(1,3)):rr2(.8,2),x=h.x+Math.cos(a)*r,z=h.z+Math.sin(a)*r;if(!h.s.plant&&nAt(x,z)[1]<.7)continue;const e=mkE(s,x,z,null);e.hst=h;e.hy=len?h.s.g*rr2(.16,.3):0;e.y=homeY(e);n++}}
  else{const G=GR.filter(g=>hs.includes(g.s.i)&&!g.ks);for(const h of G){if(R()<.35)continue;const n=Math.min(h.m.length*2,s.herd,s.hab==='khi'?3:5),g={s,x:h.x,z:h.z,tx:h.x,tz:h.z,hx:h.x,hz:h.z,t:0,al:0,m:[],ks:1};GR.push(g);for(let k=0;k<n;k++){const c=h.m[R()*h.m.length|0],e=mkE(s,c.x,c.z,g);e.hst=c;g.m.push(e)}}}}}
function populate(){""")
R("const homeY=e=>{const s=e.s,h=hAt(e.x,e.z);return ","const homeY=e=>{const s=e.s,h=hAt(e.x,e.z);if(e.hy)return h+e.hy;if(s.hang!=null&&s.hab==='khi')return Math.min(GW.ceilAt(e.x,e.z)-1.4,h+rr2(2,7));return ")
R("const e={s,x,z,y:0,","const e={s,x,z,y:0,no:rr2(.12,.95),")
# ---- thảm thực vật, đá
R("if(rd>1165||rd<(t>1?46:t?26:20))continue;","if(rd>GW.RM+30||rd<(t>1?46:t?26:20))continue;")
R("for(const G of LD)if(hyp(x-G.gx,z-G.gz)<(t>1?17:9))ok=0;","for(const G of LD)if(hyp(x-G.gx,z-G.gz)<(t>1?17:9))ok=0;if(ok)for(const m of GW.MOU){const dx=x-m.x,dz=z-m.z;if(hyp(dx,dz)<(t>1?19:8))ok=0}")
R("r=Math.sqrt(R())*410;","r=Math.sqrt(R())*410*GW.ZK;")
R("hyp(x,z)>1120||","hyp(x,z)>GW.RM-40||")
R("k.x=L.x+rr2(-90,90)","k.x=L.x+rr2(-140,140)")
# ---- giới hạn đi lại
R("if(hyp(x,z)>1140)return true;","if(x*x+z*z>GW.RM*GW.RM-3e4){const c=GW.caveAt(x,z);if(c<0){if(hyp(x,z)>GW.RM-8)return true}else return GW.caveD(c,x,z)>-1.6-s.g*.3||s.hab!=='khi'&&h<.25}")
R("if(R0>1140){nx*=1140/R0;nz*=1140/R0}","")
R("const nr=hyp(pl.p.x,pl.p.z);if(nr>1145){pl.p.x*=1145/nr;pl.p.z*=1145/nr}","const nr=hyp(pl.p.x,pl.p.z);if(hangI>=0)vachHang();")
R("hyp(sv.pos[0],sv.pos[2])<1135)","!GW.out(sv.pos[0],sv.pos[2]))")
# ---- hệ sinh thái
i=s.index(" // săn mồi đúng theo chuỗi thức ăn");j=s.index(" const pd=hyp(cx-pl.p.x,cz-pl.p.z)")
s=s[:i]+""" // no, đói: chỉ đi săn hoặc đi ăn khi đói; no rồi thì nằm nghỉ
 let no=0;for(const e of al){e.no=Math.max(0,e.no-dt/(s.r==='AT'?260:190));no+=e.no}no=g.no=no/al.length;const thit=s.r==='AT'||s.r==='TA'&&s.prey.length>0,co=s.r==='TV'||s.r==='TA',calm2=g.al<=0&&!(g.foe>0)&&!g.bait;if(g.bait>0)g.bait-=dt;
 if(calm2&&no<.5&&!g.hunt&&!g.feast&&!g.graze&&(g.hg=(g.hg??rr2(1,12))-dt)<0){g.hg=rr2(5,11);
  if(thit||s.r==='PH'){let b=null,bd=s.r==='PH'?1:1e9;for(const e of NEAR){if(e.gone||e.s===s||e.hst||e.s.st)continue;const d=hyp(e.x-cx,e.z-cz);if(e.dead){if(!e.rs&&d<60&&d*.7<bd&&hop(s,e.s)&&!(e.eaten>4)){bd=s.r==='PH'?1e9:d*.7;b=e}}else if(s.r!=='PH'&&d<62&&d<bd&&!e.tame&&laMoi(s,e.s,al.length)){bd=d;b=e}}if(b)b.dead?g.feast={e:b,t:24}:(g.hunt={e:b,t:15+s.g},voice(al[0]))}
  if(co&&!g.hunt&&!g.feast){let b=null,bd=75;for(const L of[PLV,FLN])for(const e of L){if(e.cut||e.hv||e.fall!=null||e.grow<.5)continue;const f=s.fS.has(e.s.i),d=hyp(e.x-cx,e.z-cz)*(f?1:1.8)+(f?0:22);if(d<bd&&(f||e.s.fl&&e.s.tier<2)){bd=d;b=e}}if(b){g.graze={e:b,t:34};g.tx=b.x;g.tz=b.z;g.t=30;g.rest=false}else if(s.hab==='dat'||s.hab==='bo')for(const e of al)if(R()<.7&&!(e.eat>0)){e.eat=rr2(4,8);e.no+=.4}}}
 if(g.graze){g.graze.t-=dt;if(g.graze.t<0||no>.86||!calm2||g.graze.e.cut){g.graze=null;g.t=Math.min(g.t,3)}else{g.tx=g.graze.e.x;g.tz=g.graze.e.z;g.t=Math.max(g.t,2)}}
 if(g.feast){g.feast.t-=dt;const e=g.feast.e;if(g.feast.t<0||e.gone||!e.dead||e.rs||no>.92||g.al>0){g.feast=null;if(no>.7){g.rest=true;g.t=rr2(25,45);g.tx=cx;g.tz=cz}}}
 if(g.hunt){g.hunt.t-=dt;const e=g.hunt.e;if(e.dead||e.gone||g.hunt.t<0||g.al>0){g.hunt=null;g.hg=rr2(9,18)}else{if(e.g)alarm(e.g,cx,cz,2);for(const a of al)if(hyp(a.x-e.x,a.z-e.z)<.9+s.g*.45+e.s.g*.3&&Math.abs(a.y-e.y)<2.5+s.g){a.lun=1;kill(e,false);g.hunt=null;g.feast={e,t:26};voice(a);if(pdist(a)<75)feed(`<b>${sv.seen[s.id]?s.n:'Thú săn'}</b> bắt được ${sv.seen[e.s.id]?e.s.n:'con mồi'}`,s.i);break}}}
"""+s[j:]
R("function think(g,dt){const s=g.s,","""// cùng môi trường sống thì mới gặp nhau được
const hop=(a,b)=>a.hang===b.hang&&(a.hab===b.hab||a.hab==='khi'&&b.hab!=='nuoc'||a.hab==='bo'||b.hab==='bo'),laMoi=(a,b,n)=>{if(b.st||b.vua||b.plant||!hop(a,b))return false;if(a.prey.includes(b.i))return b.g<a.g*3;if(a.r!=='AT'||a.g<.4)return false;return(b.r==='TV'||b.r==='TA'&&b.d<2)&&b.g<a.g*(n>2?1.35:1.05)&&b.g>a.g*.13},stt=e=>e.dead?'đã chết':e.tame?'theo bạn':e.hst?'đang bám vật chủ':e.eat>0?'đang ăn':e.g&&e.g.foe>0?'đang đuổi bạn':e.g&&e.g.hunt?'đang săn':e.g&&e.g.al>0?'đang chạy trốn':e.g&&e.g.graze?'đi tìm cây ăn':e.no<.35?'đói':e.no>.78?'no bụng':'';
function think(g,dt){if(g.ks){const h=g.m.find(e=>!e.dead);if(h){g.cx=h.x;g.cz=h.z}return}const s=g.s,""")
R("if(s.agg&&!g.foe&&g.al<=0&&","if(s.agg&&no<.56&&!g.hunt&&!g.feast&&!g.foe&&g.al<=0&&")
R("Bắn cảnh cáo, leo cao hoặc đốt lửa trại.","Nó đang đói. Bắn cảnh cáo, leo cao hoặc đốt lửa trại.")
# act
R("e.hit*=Math.exp(-6*dt);if(e.dead){","e.hit*=Math.exp(-6*dt);e.ew=lp(e.ew||0,e.eat>0&&!e.dead?1:0,1-Math.exp(-5*dt));if(e.hst&&!e.dead&&!e.tame&&!e.trap){bam(e,dt);return}if(e.dead){")
R("if(e.eat>0){e.eat-=dt;v=0;tx=e.x;tz=e.z}","if(e.eat>0){e.eat-=dt;v=0;tx=e.x;tz=e.z;if(e.fx!=null){const d=angD(e.a,Math.atan2(e.fz-e.z,e.fx-e.x));e.a+=cl(d,-1.8*dt,1.8*dt);if(near&&R()<dt*2.2)vfx.add1(e.x+Math.cos(e.a)*s.g*.42,e.y+.15+s.g*.05,e.z+Math.sin(e.a)*s.g*.42,rr2(-.5,.5),rr2(.4,1.1),rr2(-.5,.5),.6,.09,e.fm?'#a8322a':'#8ac04a',4)}if(e.eat<=0)e.fx=null}")
R("tz=q.z+e.oz*(g.m.length>2?2.5:0);ty=q.y;v=s.rn*.97}","tz=q.z+e.oz*(g.m.length>2?2.5:0);ty=q.y;v=s.rn*1.07}\n else if(g.feast){const q=g.feast.e,rr=.5+s.g*.42+q.s.g*.3,ph=i/g.m.length*TAU+q.ph*6;tx=q.x+Math.cos(ph)*rr;tz=q.z+Math.sin(ph)*rr;ty=q.y+.3;const d=hyp(q.x-e.x,q.z-e.z);v=d>rr+.4?(d>9?s.rn*.6:s.wk*1.5):0;if(d<rr+.7&&e.no<.95){e.eat=rr2(5,8);e.no=Math.min(1,e.no+.6);e.fx=q.x;e.fz=q.z;e.fm=1;q.eaten=(q.eaten||0)+.35*Math.max(1,s.g/q.s.g)}}")
R("const d=hyp(tx-e.x,tz-e.z);v=e.st==='di'||d>slot*2.4+7?","const d=hyp(tx-e.x,tz-e.z);if(g.graze&&e.no<.9){const q=g.graze.e,D=hyp(q.x-e.x,q.z-e.z);if(D<1.4+s.g*.6+(q.r||0)+slot*.5&&Math.abs(q.y-e.y)<6+s.g){e.eat=rr2(4,8);e.no=Math.min(1,e.no+.45);e.fx=q.x;e.fz=q.z;e.fm=0;if(q.pk!=null||q.s.plant){q.pk=Math.min(1,(q.pk||0)+.12);if(q.fl)flDirty=1}}}v=e.st==='di'||g.graze||d>slot*2.4+7?")
R("e.y=Math.max(lp(e.y,y,1-Math.exp(-1.3*dt)),h+.35+s.g*.25);","e.y=Math.max(lp(e.y,y,1-Math.exp(-1.3*dt)),h+.35+s.g*.25);if(s.hang!=null)e.y=Math.min(e.y,GW.ceilAt(e.x,e.z)-.9);")
R("const D=MS[s.i]&&MS[s.i].D;const mw=cl(e.sp/(s.wk*.75)),st=D&&D.stride?D.stride*e.sc:0;","const D=MS[s.i]&&MS[s.i].D,gal=D&&D.xt&&D.xt[2]>=0?sm(1.6,2.6,e.sp/s.wk):0;e.gl=lp(e.gl||0,gal,1-Math.exp(-5*dt));const mw=cl(e.sp/(s.wk*.75)),st=D&&D.stride?lp(D.stride,(D.stride2||D.stride)*1.15,e.gl)*e.sc:0;if(s.vua)vuaBuoc(e,dt);")
R("function respawn(e){","""// loài ký sinh bám theo vật chủ; vật chủ chết thì tìm con khác
function bam(e,dt){let h=e.hst;const s=e.s;if(h.dead||h.gone){e.tk=(e.tk||rr2(1,5))-dt;if(e.tk<0){e.tk=4;const c=NEAR.filter(q=>!q.dead&&!q.gone&&s.chu.includes(q.s.id)&&hyp(q.x-e.x,q.z-e.z)<90);if(c.length)e.hst=c[R()*c.length|0]}const y=Math.max(hAt(e.x,e.z),s.hab==='nuoc'?-9:0)+(s.hab==='khi'?1.2+Math.sin(U.t.value+e.ph*9)*.3:0);if(s.hab!=='nuoc')e.y=lp(e.y,y,.05);e.w=s.hab==='khi'?1:0;e.mp+=dt*4;e.ph+=dt*.2;return}
 const D=MS[h.s.i]&&MS[h.s.i].D,k=h.sc,B=D?backY(D)*k:h.s.g*.35,ca=Math.cos(h.a),sa=Math.sin(h.a);let al2=e.ox*h.s.g*.2,la=e.oz*h.s.g*.05,y=h.y+(D&&D.float?h.s.g*.05:B);const bay=s.hab==='khi'&&(h.g&&h.g.al>0||Math.sin(U.t.value*.23+e.ph*40)>.35);if(s.hab==='nuoc'){y=h.y-h.s.g*.1;la=e.oz*h.s.g*.07}
 if(bay){const t=U.t.value*(1.1+e.ph)+e.ph*60,r=h.s.g*.4+.8;al2=Math.cos(t)*r;la=Math.sin(t)*r;y+=.7+Math.sin(t*1.7)*.4}const X=h.x+ca*al2-sa*la,Z=h.z+sa*al2+ca*la,q=1-Math.exp(-(bay?3:16)*dt),px=e.x,pz=e.z;e.x=lp(e.x,X,q);e.z=lp(e.z,Z,q);e.y=lp(e.y,y,q);if(bay){if(hyp(e.x-px,e.z-pz)>1e-3)e.a+=angD(e.a,Math.atan2(e.z-pz,e.x-px))*.12}else e.a+=angD(e.a,h.a+(e.ox>0?.4:-.5)+Math.sin(U.t.value*.4+e.ph*20)*.5)*.05;e.pi=bay?0:h.pi;e.ro=0;e.w=bay||s.hab==='nuoc'?1:.12;e.mp+=dt*(bay?(KB(s)==='bird'?3.4:11):s.hab==='nuoc'?1.2:.4);e.ph+=dt*.2;h.no=Math.max(0,h.no-dt*.0006)}
function respawn(e){if(e.hst){if(e.dt>60)Object.assign(e,{dead:0,gone:0,got:0,hp:e.s.hp,ro:0,dt:0});return}""")
R("Object.assign(e,{dead:0,gone:0,","Object.assign(e,{dead:0,eaten:0,no:rr2(.3,.8),gone:0,")
R("[e.x,e.z]=m?[m.x,m.z]:p;","[e.x,e.z]=m?[m.x,m.z]:p;if(e.g){e.g.hunt=e.g.feast=e.g.graze=null}")
# ---- hiển thị
R("{cap:S[i].plant?(S[i].tree?5200:3400):4600}","{cap:S[i].plant?(S[i].tree?6500:4400):touch?5200:7900,q:.62,il:.26}")
R("||hiN>7)return;","||hiN>9)return;")
R("{cap:15000,q:.95,il:.55}","{cap:S[i].plant?16000:27000,q:.95,il:.55}")
R("GW.vatMesh(D,6,rimU,9)","GW.vatMesh(D,6,rimU,0)")
R("const visR=s=>(s.tree||s.g>5?250:","const visR=s=>(s.vua?460:s.tree||s.g>5?250:")
R("if(e.eat>0&&s.hab==='dat')pz-=","const xt=m.D.xt;if(e.eat>0&&s.hab==='dat'&&!(xt&&xt[0]>=0))pz-=")
R("if(e.lun>0){const q=Math.sin(Math.min(1,e.lun)*PI);","if(e.lun>0&&!(xt&&xt[1]>=0)){const q=Math.sin(Math.min(1,e.lun)*PI);")
s=s.replace("let y=e.y,ex=0,yw=-e.a,pz=e.pi;if(e.lun>0&&!(xt","let y=e.y,ex=0,yw=-e.a,pz=e.pi;const xt=m.D.xt;if(e.lun>0&&!(xt").replace("pz+=q*.18}const xt=m.D.xt;if(e.eat>0","pz+=q*.18}if(e.eat>0")
R("M.set(n,tM,e.ph,s.plant?e.pk||0:e.mp,e.w,","const zz=!xt||e.dead?e.w:e.lun>0&&xt[1]>=0?2.001+.998*(1-cl(e.lun)):e.ew>.02&&xt[0]>=0?1.002+e.ew*.997:e.gl>.02?3.001+e.gl*.998:Math.min(1,e.w);M.set(n,tM,e.ph,s.plant?e.pk||0:e.mp,zz,")
R("if(e.lun>0)e.lun-=dt*2.6;","if(e.lun>0)e.lun-=dt*(D&&D.xt?1.5:2.6);")
R("if(hyp((g.cx??g.x)-px,(g.cz??g.z)-pz)>215)continue;","const xa=g.s.g>6?2.1:1;if(g.ks){const h=g.m[0].hst;if(h){g.cx=h.x;g.cz=h.z;if(hyp(g.m[0].x-h.x,g.m[0].z-h.z)>30)for(const e of g.m){e.x=e.hst.x;e.z=e.hst.z;e.y=e.hst.y}}}if(hyp((g.cx??g.x)-px,(g.cz??g.z)-pz)>215*xa)continue;")
R("if(d<185)NEAR.push(e);","if(d<185*xa)NEAR.push(e);")
R("<small>${Math.round(d)} m</small>`","<small>${Math.round(d)} m${AT.tree?'':(x=>x?', '+x:'')(stt(AT))}</small>`")
# ---- bản đồ
R("const MW=2480;function mapBase(){const n=1240,","const MW=GW.WS*.957,MN=1536,mHN=GW.HN;function mapBase(){const n=MN,")
R("if(rr>1238)continue;","const cv=GW.caveAt(X,Z);if(cv<0&&rr>GW.RM+90)continue;const cd=cv<0?0:GW.caveD(cv,X,Z);if(cv>=0&&cd>1.5)continue;")
R("a=cl(Math.round((X+1296)/3),1,865-2),b=cl(Math.round((Z+1296)/3),1,865-2),k0=b*865+a","a=cl(Math.round((X+GW.HALF)/3),1,mHN-2),b=cl(Math.round((Z+GW.HALF)/3),1,mHN-2),k0=b*mHN+a")
R("(GW.HM[k0-865]-GW.HM[k0+865])","(GW.HM[k0-mHN]-GW.HM[k0+mHN])")
R("D[q+3]=255*sm(1238,1205,rr)","D[q+3]=cv>=0?255:255*sm(GW.RM+88,GW.RM+45,rr);if(cv>=0&&cd>-1.6){D[q]=D[q+1]=D[q+2]=22}")
R("s=k*MW/1240;","s=k*MW/MN;")
R("-(pl.p.x/MW+.5)*1240,-(pl.p.z/MW+.5)*1240","-(pl.p.x/MW+.5)*MN,-(pl.p.z/MW+.5)*MN")
R("if(baseMap)x.drawImage(baseMap,0,0,n,n);","if(baseMap)x.drawImage(baseMap,0,0,n,n);for(const c of GW.CAV)if(!GW.MOU.some(m=>m.k===c.k&&sv.hang[m.k+'_'+m.i]))x.clearRect((c.x-180)/MW*n+n/2,(c.z-180)/MW*n+n/2,360/MW*n,360/MW*n);")
R("transform:translate(-50%,-50%) rotate(${pl.a+PI/2}rad)\"></span>`;","transform:translate(-50%,-50%) rotate(${pl.a+PI/2}rad)\"></span>`;for(const m of GW.MOU)if(sv.hang[m.k+'_'+m.i])h+=`<span class=\"mcar\" style=\"left:${P(m.x,m.z)[0]}%;top:${P(m.x,m.z)[1]}%\">${HANG[m.k][0]}</span>`;")
R("if(!pl.car)P(CAR.x,CAR.z,ICO.car,1);","if(!pl.car&&hangI<0)P(CAR.x,CAR.z,ICO.car,1);for(const m of GW.MOU)if(sv.hang[m.k+'_'+m.i])P(m.x,m.z,ICO.hang);if(hangI>=0)for(const q of LOI)if(q.k===hangI)P(q.x,q.z,x=>ICO.dot(x,'#fff6c8',5),1);")
R("const ICO={","const ICO={hang:x=>{x.fillStyle='#120c18';x.strokeStyle='#ffd9a0';x.lineWidth=2;x.beginPath();x.arc(0,1,6.5,PI,0);x.lineTo(6.5,6);x.lineTo(-6.5,6);x.closePath();x.fill();x.stroke()},")
# ---- ảnh nhỏ
i=s.index("const thumb=i=>{");j=s.index("let toT=0;const toast")
s=s[:i]+"const thumb=i=>`background-image:url(tn${i/100|0}.webp);background-size:1000% 1000%;background-position:${i%10/9*100}% ${(i%100/10|0)/9*100}%`;\n"+s[j:]
R("['Trên lưng gió',","['Thợ dò hang','Giữ Q để nghe tiếng vọng, tìm một cửa hang rồi bước vào.',()=>sv.c.hang>0],['Lướt theo nắng','Gọi ván lướt bằng N. Hết pin thì dừng lại cho pin mặt trời sạc.',()=>sv.c.van>0],['Trên lưng gió',")
R("const wh={khi:'Bay trên cao',","const wh=s.hang!=null?HANG[s.hang][0]:s.chu?'Bám trên vật chủ':{khi:'Bay trên cao',")
R("dat:s.plant?'Mọc trên mặt đất':'Trên mặt đất'}[s.hab];","dat:s.plant?'Mọc trên mặt đất':'Trên mặt đất'}[s.hab];")
open(p,'w').write(s)
