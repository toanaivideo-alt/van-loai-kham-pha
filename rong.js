// Khuôn dựng rồng. rongtq: rồng Trung Hoa mình dài uốn sóng, sừng nai, râu, bờm lửa, bốn chân vuốt. rongcanh: rồng có cánh, bay hoặc đi trên đất.
PER.rongtq=TAU/1.5;PER.rongcanh=TAU/2.2;
const vuotR=(g,c,s,n=4)=>{for(let i=0;i<n;i++){const a=(i-(n-1)/2)*.5;g.add(loft([[0,0,0],[.09*s*cos(a),.02*s,.1*s*sin(a)],[.17*s*cos(a),-.05*s,.17*s*sin(a)]],[.035*s,.028*s,.003*s],{c,n:8,m:6,rough:.25}))}};
// đầu rồng: nhìn theo +x, k là cỡ
function dauRong(o,k,A){const h=grp(),dd={c:o.c,c2:o.c2,c3:o.c3,pat:'mottle',rough:.42},ho=o.ho??.32;
 h.add(loft([[-.62*k,0,0],[-.2*k,.12*k,0],[.22*k,.13*k,0],[.62*k,.02*k,0],[1.05*k,.0,0],[1.32*k,.03*k,0]],[[.34*k,.34*k],[.44*k,.47*k],[.38*k,.42*k],[.24*k,.27*k],[.2*k,.24*k],[.1*k,.15*k]],{...dd,n:44,m:26,cap:.08}));
 h.add(ball(mat(o.c,{r:.4}),[1.2*k,.13*k,0],[.17*k,.13*k,.22*k]));both(s=>h.add(ball(mat('#140a08',{r:.4}),[1.31*k,.14*k,s*.11*k],[.04*k,.045*k,.04*k])));
 const ham=grp([-.02*k,-.16*k,0]);h.add(ham);ham.rotation.z=-ho;ham.add(loft([[0,-.02*k,0],[.45*k,-.07*k,0],[.88*k,-.05*k,0],[1.16*k,.02*k,0]],[[.15*k,.36*k],[.12*k,.27*k],[.09*k,.2*k],[.04*k,.09*k]],{c:o.c2||o.c,n:24,m:18,rough:.45}));
 ham.add(loft([[.12*k,.07*k,0],[.6*k,.04*k,0],[1.02*k,.1*k,0]],[[.035*k,.19*k],[.035*k,.15*k],[.015*k,.05*k]],{c:'#c2343a',n:14,m:10,rough:.3}));
 const r=[];for(let i=0;i<8;i++)for(const s of[1,-1]){const u=i/7;r.push({p:[(.38+u*.8)*k,(-.12+.03*u)*k,s*(.25-.12*u*u)*k],q:qUp(V(.1,-1,0)),s:[.028*k,(i===5?.24:.12)*k,.028*k]})}h.add(inst(CONE,mat('#fff6e0',{r:.25}),r));const r2=[];for(let i=0;i<7;i++)for(const s of[1,-1]){const u=i/6;r2.push({p:[(.3+u*.78)*k,(.0+.03*u)*k,s*(.22-.13*u*u)*k],q:qUp(V(.1,1,0)),s:[.024*k,(i===5?.19:.1)*k,.024*k]})}ham.add(inst(CONE,mat('#fff6e0',{r:.25}),r2));
 both(s=>{const m=o.mat||'#ffd21a';h.add(ball(mat('#140806',{r:.4}),[.36*k,.25*k,s*.27*k],[.17*k,.14*k,.12*k]),ball(mat(m,{r:.05,em:m,ei:.9}),[.38*k,.25*k,s*.31*k],[.125*k,.1*k,.1*k]),ball(mat('#050303',{r:.05}),[.41*k,.25*k,s*.385*k],[.028*k,.088*k,.04*k]));
  h.add(loft([[.02*k,.36*k,s*.3*k],[.34*k,.4*k,s*.36*k],[.66*k,.22*k,s*.24*k]],[.07*k,.09*k,.03*k],{c:o.may||o.c,n:14,m:9,rough:.4}));
  // sừng
  const sg=o.sg||'#e8d4a0';if(o.nai){const g0=[[-.18*k,.38*k,s*.2*k],[-.5*k,.85*k,s*.36*k],[-.95*k,1.15*k,s*.46*k],[-1.35*k,1.5*k,s*.4*k]];h.add(loft(g0,[.085*k,.07*k,.05*k,.008*k],{c:sg,c3:'#8a6a3a',pat:'ring',ps:1.2,n:26,m:10,rough:.45}),loft([[-.52*k,.87*k,s*.37*k],[-.42*k,1.2*k,s*.5*k],[-.5*k,1.48*k,s*.56*k]],[.05*k,.035*k,.006*k],{c:sg,n:12,m:8,rough:.45}),loft([[-.92*k,1.13*k,s*.46*k],[-.82*k,1.42*k,s*.62*k]],[.04*k,.006*k],{c:sg,n:10,m:7,rough:.45}))}
  else for(let i=0;i<(o.nsg||2);i++){const q=1-i*.3;h.add(loft([[(-.2-i*.1)*k,(.34-i*.12)*k,s*(.22+i*.12)*k],[(-.62-i*.1)*k,(.62-i*.22)*k*1,s*(.36+i*.16)*k],[(-1.15*q-.1)*k,(.78-i*.34)*k,s*(.4+i*.22)*k]],[.1*k*q,.07*k*q,.006*k],{c:sg,c3:'#4a3420',pat:'ring',ps:1.4,n:20,m:10,rough:.4}))}
  // tai và vây má
  h.add(sheet((u,v)=>{const a=lerp3(-.75,.75,v),l=(.55+.12*cos(v*PI*6))*k*u;return[(-.28-cos(a)*l/k)*k,(.05+sin(a)*l/k*1.1)*k,s*(.34*k+.34*l)]},(u,v)=>mix(C(o.c),C(o.mao||o.c3),u*.9),6,14,vm({side:DS,rough:.5})));
  if(o.rau)A.push(living(h,t=>tube([[1.16*k,.02*k,s*.18*k],[1.45*k,.12*k,s*.42*k],[1.35*k,.0+.1*k*sin(t*1.5+s),s*.8*k],[.85*k,(-.18+.14*sin(t*1.5+1))*k,s*(1.12+.08*sin(t*1.5))*k],[.2*k,(-.1+.2*sin(t*1.5+2.2))*k,s*1.2*k]],.036*k,.006*k,o.rau,{n:30,m:6}),1))});
 if(o.rau)for(let i=0;i<7;i++)ham.add(loft([[(.5+i*.08)*k,-.12*k,(i%3-1)*.07*k],[(.42+i*.06)*k,-.42*k,(i%3-1)*.12*k],[(.25+i*.06)*k,-.72*k,(i%3-1)*.1*k]],[.05*k,.04*k,.004*k],{c:o.mao||o.rau,n:10,m:6,rough:.7}));
 return{h,ham,ho}}
const bomLua=(g,A,f,o,n,co)=>{for(let i=0;i<n;i++){const a=i*2.4,s0=co*(.75+.5*rnd()),c=i%3?o.mao:o.mao2||o.mao;const L=loft([[0,0,0],[-.45*s0,.12*s0,0],[-1.05*s0,-.05*s0,0]],[[.05*s0,.16*s0],[.04*s0,.13*s0],[.004,.006]],{c,c2:c,n:12,m:7,rough:.7});L.userData.a=a;const q=grp();q.add(L);g.add(q);A.push(t=>f(q,i,n,a,t))}};
B.rongtq=o=>{const g=new THREE.Group(),A=[],L=o.dai||10.5,R0=o.R||.36,om=1.5,env=u=>smooth(0,.2,u);
 const pt=(u,t)=>{const w=MV===1?1:.72,x=(.5-u)*L*.8,q=u*9.2-t*om,y=(.62*sin(q)*env(u)+.5*smooth(.2,0,u))*w+.28*sin(u*3.1),z=.78*cos(u*6.6-t*om+.7)*env(u)*w;return[x,y,z]};
 const bk=u=>R0*(u<.06?lerp3(.66,.7,u/.06):u<.36?lerp3(.7,1,smooth(.06,.36,u)):Math.max(.07,1-Math.pow((u-.36)/.64,1.35)*.94)),Rf=Array.from({length:31},(_,i)=>{const r=bk(i/30);return[r,r*.94]});
 A.push(living(g,t=>loft(Array.from({length:40},(_,i)=>pt(i/39,t)),Rf,{c:o.c,c2:o.c2,c3:o.c3,pat:'vay',vay:L/(R0*.46),rough:.36,metal:o.kim,n:210,m:20,cap:.01}),1));
 // vây lưng như ngọn lửa
 A.push(living(g,t=>{const cv=new THREE.CatmullRomCurve3(Array.from({length:36},(_,i)=>V(...pt(i/35,t))));return sheet((u,v)=>{const k=.05+u*.93,p=cv.getPoint(k),r=bk(k),h=R0*(.95+.35*Math.abs(sin(u*62)))*Math.pow(sin(PI*clamp(u*.94+.05)),.5)*(1-.45*u);return[p.x-v*h*.85,p.y+r*.82+v*h,p.z+.05*sin(u*40-t*om*2)*v]},(u,v)=>mix(C(o.mao),C(o.mao2||'#ffe08a'),v*v),120,4,vm({side:DS,em:o.lua?o.mao:'#000',ei:o.lua?.35:0,rough:.55}))},1));
 // chân
 const khung=(u,t)=>{const a=V(...pt(u-.012,t)),b=V(...pt(u+.012,t)),T=a.sub(b).normalize(),Z=V().crossVectors(T,V(0,1,0)).normalize(),Y=V().crossVectors(Z,T);return[V(...pt(u,t)),new THREE.Matrix4().makeBasis(T,Y,Z)]};
 [.25,.6].forEach((u,i)=>both(s=>{const q=grp(),l=R0*(i?2.5:2.7),r=R0*.34;q.add(loft([[0,0,0],[-.25*l,-.3*l,s*.32*l],[.12*l,-.62*l,s*.42*l],[.2*l,-.86*l,s*.42*l]],[r*1.35,r,r*.62,r*.5],{c:o.c,c2:o.c2,c3:o.c3,pat:'vay',vay:9,n:22,m:12,rough:.4}));const f=grp([.2*l,-.88*l,s*.42*l]);vuotR(f,o.vuot||'#f4e6c0',R0*2.1);q.add(f);for(let j=0;j<4;j++)q.add(loft([[-.2*l,-.32*l,s*.32*l],[(-.5-j*.07)*l,(-.18+j*.1)*l,s*.42*l]],[r*.5,.004],{c:o.mao,n:8,m:6}));g.add(q);A.push(t=>{const[p,m]=khung(u,t);q.quaternion.setFromRotationMatrix(m);q.position.copy(p).add(V(0,-bk(u)*.35,0));q.rotateZ((MV===1?-.75:-.15)+.22*sin(t*om+i*2+s))})}));
 const k=R0*(o.dau||1.75),D=dauRong({...o,nai:1,rau:o.rau||o.mao2||'#ffe08a'},k,A),h=D.h;g.add(h);
 bomLua(h,A,(q,i,n,a,t)=>{const b=i/n*TAU;q.position.set(-.35*k,.02*k+cos(b)*.36*k,sin(b)*.4*k);q.rotation.set(-b+PI/2*0,0,0);q.rotation.set(0,sin(b)*.55,cos(b)*-.55+.12*sin(t*om*2+i))},o,15,k*.95);
 // túm lông đuôi
 const du=grp();g.add(du);for(let i=0;i<9;i++){const a=(i/8-.5)*2.3;du.add(loft([[0,0,0],[-.7*R0*2,sin(a)*.6*R0*2,(i%3-1)*.14],[-1.5*R0*2,sin(a)*1.15*R0*2,(i%3-1)*.2]],[[.05,.07],[.06,.1],[.003,.004]],{c:i%2?o.mao:o.mao2||'#ffe08a',n:12,m:6,rough:.65}))}
 if(o.ngoc){const n=grp();n.add(ball(glowMat(o.ngoc,1.8),[0,0,0],R0*.62));for(let i=0;i<5;i++)n.add(loft([[0,0,0],[-R0*.9,cos(i*1.26)*R0*.7,sin(i*1.26)*R0*.7],[-R0*2,cos(i*1.26)*R0*.5,sin(i*1.26)*R0*.5]],[R0*.3,R0*.18,.004],{c:o.ngoc,n:10,m:6,mat:vm({em:o.ngoc,ei:.8})}));g.add(n);A.push(t=>{const a=pt(0,t);n.position.set(a[0]+k*2.3,a[1]+.25*k+.1*sin(t*om),a[2]+.35*k*sin(t*om+1))})}
 A.push(t=>{const a=V(...pt(0,t)),b=V(...pt(.04,t)),d=a.clone().sub(b).normalize();h.position.copy(a).addScaledVector(d,k*.35);h.quaternion.setFromUnitVectors(V(1,0,0),V(d.x,d.y*.45,d.z*.7).normalize());D.ham.rotation.z=-D.ho-(MV===2?.35*sin(PI*clamp(t)):.08*sin(t*om));const c=V(...pt(1,t)),e=V(...pt(.97,t));du.position.copy(c);du.quaternion.setFromUnitVectors(V(-1,0,0),c.sub(e).normalize())});
 g.userData.float=1;g.userData.anim=t=>A.forEach(f=>f(t));return g};
// rồng có cánh. o.di: đi trên đất, cánh xếp
B.rongcanh=o=>{const g=new THREE.Group(),A=[],R=o.R||.44,L=o.L||1.9,cl2=o.coL||1.35,du=o.duoi||2.4,om=2.2,di=o.di,nh=t=>di?0:.1*sin(t*om+PI);
 const by=di?1.18*(o.cao||1):0,hx=L*.5,cph=di?.95:.5,Nk=t=>{const s=.06*sin(t*om);return[[hx-.2,by,0],[hx+cl2*.35,by+cl2*(.3+s)*cph*1.5,0],[hx+cl2*.62,by+cl2*(.72+s)*cph*1.35,0],[hx+cl2*1.02,by+cl2*(.86+s*1.3)*cph*1.3,0]]};
 const vq={c:o.c,c2:o.c2,c3:o.c3,pat:'vay',rough:.4};
 g.add(loft([[-hx-.25,by+.06,0],[-hx*.5,by+.05,0],[0,by,0],[hx*.6,by+.02,0],[hx+.1,by+.1,0]],[[R*.6,R*.56],[R*.88,R*.82],[R*1.02,R*.95],[R*1.05,R*1],[R*.6,R*.56]],{...vq,vay:L/(R*.36),n:60,m:26,cap:.06}));
 A.push(living(g,t=>loft(Nk(t),[[R*.72,R*.68],[R*.48,R*.45],[R*.38,R*.36],[R*.36,R*.34]],{...vq,vay:cl2/(R*.22),n:46,m:18,cap:.03}),1));
 const Td=t=>Array.from({length:9},(_,i)=>{const u=i/8;return[-hx+.32-u*(du+.42),by+(di?-.55*by*smooth(0,1,u)+.12*u*sin(t*om-u*2):.16*sin(t*om-u*2.6)*u),(di?.32:.2)*sin(t*om*(di?1:1)-u*3.2)*u]});
 A.push(living(g,t=>loft(Td(t),[[R*.72,R*.68],[R*.6,R*.56],[R*.37,R*.34],[R*.2,R*.18],[R*.06,R*.06]],{...vq,vay:du/(R*.26),n:70,m:16,cap:.02}),1));
 const md=grp();g.add(md);{const c=o.mang||o.c3;md.add(sheet((u,v)=>[-u*.62,(v-.5)*.02,(v-.5)*1.15*sin(PI*Math.pow(u,.6))*.75],(u,v)=>mix(C(o.c),C(c),u),8,8,vm({side:DS,rough:.5})));A.push(t=>{const P=Td(t),a=P[8],b=P[7];md.position.set(a[0]+.12,a[1],a[2]);md.rotation.set(PI/2*.0,Math.atan2(-(a[2]-b[2]),-(a[0]-b[0]))*-1,Math.atan2(b[1]-a[1],b[0]-a[0])*1)})}
 // gai sống lưng
 A.push(living(g,t=>{const N=Nk(t).slice().reverse(),T=Td(t),P=[...N.slice(0,3),[hx*.2,by+.02,0],[-hx*.6,by+.05,0],...T],cv=new THREE.CatmullRomCurve3(P.map(p=>V(...p))),rr0=[.36,.42,.55,1,.9,.6,.5,.42,.34,.26,.2,.14,.1,.06];return sheet((u,v)=>{const q=.03+u*.9,p=cv.getPoint(q),r=R*spl(rr0,q)*.88,h=R*(.62-.34*u)*Math.max(.12,Math.abs(sin(u*(o.gaiN||44)))**.8);return[p.x-v*h*.7,p.y+r+v*h,p.z]},(u,v)=>mix(C(o.c),C(o.gai||o.c3),v),150,2,vm({side:DS,rough:.5,em:o.nung||'#000',ei:o.nung?.35:0}))},1));
 // cánh màng, năm ngón
 const sai=o.sai||2.9;both(s=>{const M=vm({side:DS,rough:.55,em:o.nung||'#000',ei:o.nung?.12:0}),c0=C(o.mang||o.c3),c1=C(o.mang2||o.c2);
  const gap=t=>{if(di)return{a:1.05+.05*sin(t*om),x:.42};const f=sin(t*om);return{a:.62*f+.12,b:.55*sin(t*om-.9),x:1}};
  const dg=(u,t)=>{const q=gap(t),X=sai*q.x*u,ph=q.a+(di?0:(q.b||0)*u*.9);let y=0,z=0;const n=8;for(let i=0;i<n;i++){const w=(i+.5)/n*u,e=q.a+(di?-1.5*smooth(.35,.6,w):(q.b||0)*w*1.4-.25*w);y+=sin(e)*sai*(di?.62:1)*u/n;z+=cos(e)*sai*(di?.62:1)*u/n}return[y,z]};
  const mep=u=>di?.2-1.35*smooth(.1,1,u):.42*sin(PI*Math.min(1,u*1.25))-.5*u*u;
  A.push(living(g,t=>sheet((u,v)=>{const[y,z]=dg(u,t),du2=(di?1.25:1.5)*(1-.62*u)*(1-.16*Math.abs(sin(u*PI*4))),x=hx*.72+mep(u)-v*du2*(o.rongC||1);return[x,by+R*.62+y-(di?v*.5*(1-u*.4):.1*v*sin(t*om-1.4)+.1*sin(v*PI)*(1-u)),s*(R*.5+z)]},(u,v)=>{const k=Math.abs(sin(u*PI*4));return mix(mix(c0,c1,v*.55+.2*u),C(o.c),k<.1?.8:0).multiplyScalar(.8+.3*k)},di?20:34,8,M),1));
  A.push(living(g,t=>loft(Array.from({length:9},(_,i)=>{const u=i/8,[y,z]=dg(u,t);return[hx*.72+mep(u),by+R*.62+y+.01,s*(R*.5+z)]}),[R*.26,R*.17,R*.13,R*.09,R*.02],{c:o.c,c3:o.c3,pat:'mottle',n:34,m:9,rough:.45}),1));
  for(let f=1;f<4;f++)A.push(living(g,t=>loft([0,.35,.7,1].map(v=>{const u=.28+f*.21,[y,z]=dg(u,t),du2=(di?1.25:1.5)*(1-.62*u)*.96;return[hx*.72+mep(u)-v*du2*(o.rongC||1),by+R*.62+y+.012-(di?v*.5*(1-u*.4):.1*v*sin(t*om-1.4)+.1*sin(v*PI)*(1-u)),s*(R*.5+z)]}),[R*.09,R*.06,R*.04,.004],{c:o.c,n:12,m:6,rough:.5}),1))});
 // chân
 const ch=[[hx*.72,1,.82],[-hx*.72,0,1.12]];ch.forEach(([x,tr,w],i)=>both(s=>{const l=di?by-.02:R*1.9,r=R*.36*w;if(di){const pv=grp([x,by,s*R*.62]);pv.add(loft([[0,.12,0],[(tr?-.04:.1)*l,-.28*l,s*.06],[(tr?.06:-.12)*l,-.62*l,s*.05],[0,-.95*l,s*.04]],[[r*1.7,r*1.25],[r*1.35,r],[r*.72,r*.66],[r*.8,r*.7]],{...vq,vay:7,n:26,m:14}));const f=grp([.02,-.95*l,s*.04]);vuotR(f,o.vuot||'#e8dcc0',R*1.75);pv.add(f);pv.userData.leg={len:l,ph:(i?PI:0)+(s>0?0:PI),fr:!!tr};g.add(pv)}
  else{const q=grp([x,-R*.45,s*R*.5]);q.add(loft([[0,0,0],[-.35*l,-.38*l,s*.1],[-.12*l,-.72*l,s*.12],[-.4*l,-.98*l,s*.1]],[r*1.25,r*.95,r*.55,r*.4],{...vq,vay:6,n:18,m:11}));const f=grp([-.4*l,-.98*l,s*.1]);f.rotation.z=-1.1;vuotR(f,o.vuot||'#e8dcc0',R*1.4);q.add(f);g.add(q);A.push(t=>{q.rotation.z=-.5+.12*sin(t*om+i+s)})}}));
 const k=R*(o.dau||1.02),D=dauRong(o,k,A),h=D.h;g.add(h);if(o.vuongmien)for(let i=0;i<7;i++){const a=(i/6-.5)*2.2;h.add(loft([[-.25*k,.36*k*cos(a*.6),sin(a)*.4*k],[-.7*k,(.7+.35*cos(a))*k,sin(a)*.72*k],[-1.15*k,(1+.55*cos(a))*k,sin(a)*.86*k]],[.075*k,.05*k,.005*k],{c:o.vuongmien,n:14,m:8,rough:.3,metal:1}))}
 if(o.mao)bomLua(h,A,(q,i,n,a,t)=>{const b=i/n*TAU;q.position.set(-.35*k,cos(b)*.33*k,sin(b)*.36*k);q.rotation.set(0,sin(b)*.6,cos(b)*-.6+.1*sin(t*om+i))},{...o},10,k*.7);
 A.push(t=>{const N=Nk(t),a=N[3];h.position.set(a[0]+k*.3,a[1]+k*.06,0);h.rotation.set(0,di?.12*sin(t*om*.5):0,(di?-.12:-.2)+.05*sin(t*om));D.ham.rotation.z=-D.ho*.55-(MV===2?.45*sin(PI*clamp(t)):.05*sin(t*om))});
 g.position.y=0;g.userData.float=di?0:1;A.push(t=>{if(!di)g.children.forEach?0:0});if(di||1)g.userData.them={can:1};g.userData.anim=t=>A.forEach(f=>f(t));return g};
