// ---------- động tác kiểu lính trinh sát: súng luôn được hai tay ôm đúng chỗ, tựa vai khi ngắm, chéo ngực khi chạy; chân bước theo hướng đi, quỳ gối, nhảy co chân, chùng gối khi tiếp đất
const dV=()=>new THREE.Vector3(),dA=dV(),dB=dV(),dC=dV(),dD=dV(),dE=dV(),dF=dV(),dK=dV(),dN=dV(),dT=dV(),dU=dV(),dq1=new THREE.Quaternion(),dq2=new THREE.Quaternion(),dq3=new THREE.Quaternion(),dq4=new THREE.Quaternion(),dqS=new THREE.Quaternion(),dqN=new THREE.Quaternion(),dM1=new THREE.Matrix4(),dM2=new THREE.Matrix4(),dE1=new THREE.Euler(),DAG=1.17*2.9/1.8,DAS=2.9/1.8;
// khung bàn tay lúc nghỉ, dùng để đặt bàn tay đúng hướng
function daX(N){if(N.X)return N.X;const hd=N.hd,P=n=>{const p=hd.piv[hd.bone.indexOf(n)];return new THREE.Vector3(p[0],p[1],p[2])},o={};for(const s of['R','L']){const H0=P('Hand'+s),f=P('Middle1'+s).sub(H0).normalize(),k=P('Index1'+s).sub(P('Pinky1'+s));k.addScaledVector(f,-k.dot(f)).normalize();const n=f.clone().cross(k),X={W:H0,Fi:new THREE.Matrix4().makeBasis(f,k,n).transpose(),f,k,n,truc:s==='R'?k.clone():k.clone().negate(),ng:{}},pal=s==='R'?k.clone().cross(f):f.clone().cross(k);for(const t of['Thumb','Index','Middle','Ring','Pinky'])X.ng[t]=[1,2,3].map(j=>hd.bone.indexOf(t+j+s));const t=P('Thumb2'+s).sub(P('Thumb1'+s)).normalize();X.tcai=t.clone().cross(pal).normalize();const r=f=>hd.bone.map((b,i)=>f.test(b)?i:-1).filter(i=>i>=0),q='(Index|Middle|Ring|Pinky|Thumb)\\d';X.tay=r(new RegExp('^((UpperArm|LowerArm|Hand)'+s+'|'+q+s+')$'));X.cang=r(new RegExp('^((LowerArm|Hand)'+s+'|'+q+s+')$'));X.ban=r(new RegExp('^(Hand'+s+'|'+q+s+')$'));X.u=hd.bone.indexOf('UpperArm'+s);X.l=hd.bone.indexOf('LowerArm'+s);X.h=hd.bone.indexOf('Hand'+s);X.v=hd.bone.indexOf('Shoulder'+s);X.vai=r(new RegExp('^((Shoulder|UpperArm|LowerArm|Hand)'+s+'|'+q+s+')$'));o[s]=X}
 const c=(f)=>hd.bone.map((b,i)=>f(b)?i:-1).filter(i=>i>=0);o.tren=c(b=>!/Leg|Foot|Hips/.test(b));o.het=c(()=>1);o.dau=c(b=>/^Head/.test(b));o.co=c(b=>/^(Head|Neck)/.test(b));for(const s of['L','R']){o['d'+s]=c(b=>new RegExp('^(UpperLeg|LowerLeg|Foot)'+s).test(b));o['c'+s]=c(b=>new RegExp('^(LowerLeg|Foot)'+s).test(b));o['f'+s]=c(b=>new RegExp('^Foot'+s).test(b))}return N.X=o}
// hướng hiện tại của một xương; xoay cả chuỗi để xương đó về đúng hướng q
const daQ=(i,q)=>{const B=NG.B,o=i*12;dM1.set(B[o],B[o+3],B[o+6],0,B[o+1],B[o+4],B[o+7],0,B[o+2],B[o+5],B[o+8],0,0,0,0,1);return q.setFromRotationMatrix(dM1)};
function daDat(L,i,q,w){if(w<.01)return;daQ(i,dq3).invert();dq3.premultiply(q);if(dq3.w<0)dq3.set(-dq3.x,-dq3.y,-dq3.z,-dq3.w);if(w<1)dq3.slerp(dq4.set(0,0,0,1),1-w);yKh(i,i,dU);yXoay(L,dU,dq3)}
// một tay: cổ tay tới P, bàn tay theo f k, nắm c; w là mức theo
function daTay(s,P,f,k,c,ci,ct,ex,w){const X=NG.X[s];if(w<.01)return;const z=s==='R'?1:-1;
 // vai đưa theo khi với xa
 yKh(X.u,X.u,dA);dB.copy(P).sub(dA);const xa=dB.length();{const g=cl((xa-.68)/.3)*w;if(g>.01){dC.copy(dB).normalize();yKh(X.v,X.v,dD);dE.copy(dA).sub(dD).normalize();dF.copy(dE).addScaledVector(dC,.55).normalize();dq1.setFromUnitVectors(dE,dF);dq1.slerp(dq2.set(0,0,0,1),1-g);yXoay(X.vai,dD,dq1)}}
 dN.set(-.30,-1,z*ex);haiKhop(X.tay,X.cang,X.u,X.l,X.h,P,dN,w);
 dF.copy(f).normalize();dK.copy(k).addScaledVector(dF,-dK.copy(k).dot(dF));dK.copy(k);dK.addScaledVector(dF,-dK.dot(dF)).normalize();dN.copy(dF).cross(dK);const Q=dqN.setFromRotationMatrix(dM2.makeBasis(dF,dK,dN).multiply(X.Fi));
 // cẳng tay xoay theo bàn tay để cổ tay khỏi vặn
 yKh(X.l,X.l,dA);yKh(X.h,X.h,dB);dC.copy(dB).sub(dA).normalize();daQ(X.h,dq1).invert();dq1.premultiply(Q);let g=2*Math.atan2(dq1.x*dC.x+dq1.y*dC.y+dq1.z*dC.z,dq1.w);if(g>PI)g-=TAU;if(g<-PI)g+=TAU;dq2.setFromAxisAngle(dC,cl(g,-2.2,2.2)*.55*w);yXoay(X.cang,dA,dq2);
 daDat(X.ban,X.h,Q,w);daNgon(s,c,ci,ct,w)}
// ngón tay khép theo vật đang cầm
function daNgon(s,c,ci,ct,w){const X=NG.X[s],B=NG.B,hd=NG.hd,Qh=daQ(X.h,dqS);yKh(X.h,X.h,dT);for(const t in X.ng){const cai=t==='Thumb',e=lp(cai?.25:.30,cai?ct:t==='Index'?ci:c+(t==='Pinky'?.08:0),w),bc=cai?[.35,.55,.6]:[1.15,1.45,.9];let g=0;dA.copy(X.W);dB.copy(dT);dq1.copy(Qh);for(let j=0;j<3;j++){const i=X.ng[t][j];if(i<0)continue;const p=hd.piv[i];dC.set(p[0],p[1],p[2]);dD.copy(dC).sub(dA).applyQuaternion(dq1).add(dB);g+=e*bc[j];dq2.setFromAxisAngle(cai?X.tcai:X.truc,g).premultiply(Qh);const m=dM1.makeRotationFromQuaternion(dq2).elements,o=i*12;B[o]=m[0];B[o+1]=m[1];B[o+2]=m[2];B[o+3]=m[4];B[o+4]=m[5];B[o+5]=m[6];B[o+6]=m[8];B[o+7]=m[9];B[o+8]=m[10];B[o+9]=dD.x-(m[0]*dC.x+m[4]*dC.y+m[8]*dC.z);B[o+10]=dD.y-(m[1]*dC.x+m[5]*dC.y+m[9]*dC.z);B[o+11]=dD.z-(m[2]*dC.x+m[6]*dC.y+m[10]*dC.z);dA.copy(dC);dB.copy(dD);dq1.copy(dq2)}}}
// một chân: cổ chân tới T, gối hướng theo pole, bàn chân chúc xuống goc
function dgChan(s,T,px,py,pz,goc,w,ya){if(w<.01)return;const X=NG.X,id=NG.id,f=id('Foot'+s),u=id('UpperLeg'+s),l=id('LowerLeg'+s),q=daQ(f,new THREE.Quaternion());dN.set(px,py,pz);haiKhop(X['d'+s],X['c'+s],u,l,f,T,dN,w);if(goc==null)daDat(X['f'+s],f,q,w);else daDat(X['f'+s],f,dqN.setFromEuler(dE1.set(0,ya??(s==='R'?-.16:.16),goc,'YZX')),w)}
const daEz=(N,dt)=>(k,t,r=9)=>N.ua[k]=lp(N.ua[k]||0,t,1-Math.exp(-r*dt)),daLx=(o,k,t,K9,D9,dt)=>{const v=k+'_';let n=dt>.02?Math.ceil(dt/.016):1;const h=Math.min(dt,.08)/n;while(n--){o[v]=(o[v]||0)+(K9*(t-(o[k]??t))-D9*(o[v]||0))*h;o[k]=(o[k]??t)+o[v]*h}return o[k]};
// ---- thân dưới: hông xoay theo hướng đi khi vừa đi vừa ngắm
function dtacHong(dt,N,st){daX(N);const ez=daEz(N,dt),v=st.v;let g=0;N.lui=0;if(st.ai&&v>.6&&st.gnd){g=Math.atan2(st.vz,st.vx);if(Math.abs(g)>1.78){g-=Math.sign(g)*PI;N.lui=1}g=cl(g,-1.35,1.35)}const h=ez('dh',g,9);if(Math.abs(h)>.01){const i=N.id('Hips');khopXoay(N.X.het,i,0,-h,0);khopXoay(N.X.tren,N.id('Abdomen'),0,h*.88,0)}}
const daVan=new THREE.Vector3();
function dtacDang(dt,N,st){const X=daX(N),id=N.id,ez=daEz(N,dt),t=U.t.value,v=st.v,ai=ez('dai',st.ai?1:0,12),dat=st.gnd&&!st.khac,cu=ez('dcu',st.cui?1:0,8),qu=ez('dqu',st.cui&&v<.4&&dat?1:0,6.5),tr=ez('dtr',!st.gnd&&!st.khac?1:0,st.gnd?11:15),dg=ez('ddg',dat&&v<.5&&!st.cui?1:0,8),ab=id('Abdomen'),to=id('Torso'),hi=id('Hips');
 let ha=0;const e=st.e;
 // đứng khom vừa phải, lưng vẫn thẳng để giữ súng
 if(cu>.01)khopXoay(X.tren,ab,0,0,lp(.44,.12,qu)*cu);
 if(ai>.01){khopXoay(X.tren,ab,0,-.24,-.05,ai);khopXoay(X.tren,to,0,-.20,e*.42,ai)}
 // hơi thở, dồn trọng lượng: chuyển động nhỏ không bao giờ dừng
 {const th=Math.sin(t*1.9+N.lech),lac=Math.sin(t*.63+N.lech*2);khopXoay(X.tren,to,lac*.018*dg,0,th*.014);if(dg>.01)khopXoay(X.tren,ab,-lac*.02*dg,lac*.03*dg*(1-ai),0)}
 // tiếp đất: gập người rồi bật dậy
 const dp=cl(N.dap||0,0,.4);if(dp>.01)khopXoay(X.tren,ab,0,0,-dp*1.25);
 // chạy tăng tốc: vai và hông đánh ngược nhau, người đổ tới
 const ch=ez('dch',dat&&v>7.4?1:0,6),ph=st.ph*TAU,s=Math.sin(ph);if(ch>.01){khopXoay(X.tren,ab,s*.05,s*.10,-.10,ch);khopXoay(X.co,id('Neck'),0,-s*.09,.10,ch)}
 const F=n=>yKh(id(n),id(n),new THREE.Vector3()),H0=yKh(hi,hi,dT).clone();
 // thế ngắm: chân trước chân sau, gối chùng
 const tn=ai*dg;if(tn>.01){ha=.055*tn;const L=F('FootL'),R0=F('FootR'),m=(L.x+R0.x)/2;dgChan('L',dA.set(m+.26,L.y+ha*DAS,-.21).clone(),1,.2,-.25,null,tn);dgChan('R',dA.set(m-.24,R0.y+ha*DAS,.27).clone(),1,.2,.55,null,tn)}
 // ngồi bắn: gối phải chạm đất, mông tựa gót, thân nghiêng cho tay trái chống xuống
 if(qu>.01){khopXoay(X.tren,ab,-.34*qu,-.10*qu,0);const D9=Math.max(0,H0.y-.66)*qu;ha=Math.max(ha,D9/DAS);dgChan('L',dA.set(H0.x+.46,D9+.115,-.20).clone(),1,.8,-.10,0,qu);dgChan('R',dA.set(H0.x-.52,D9+.27,.20).clone(),.9,-.8,.30,-1.15,qu)}
 // lướt ván: đứng ngang người, hai chân bám ván, gối nhún theo tốc độ, tay dang giữ thăng bằng
 {const w=ez('dvan',st.van?1:0,9);N.vanW=w;if(w>.01){const q=cl(v/16),nh=Math.sin(t*3.1)*.035*q,r=st.vr||0,ya=-.95;khopXoay(X.het,hi,0,ya*w,0);khopXoay(X.tren,ab,r*.5*w,.28*w,(-.22-.24*q)*w);khopXoay(X.tren,to,0,.22*w,0);khopXoay(X.co,id('Neck'),0,.45*w,.24*w);const D9=(.26+.14*q+nh)*w;ha=D9/DAS;daVan.set(H0.x,D9,0);dgChan('L',dA.set(H0.x+.50,D9+.115,-.03).clone(),.58,.25,.80,0,w,-.75);dgChan('R',dA.set(H0.x-.52,D9+.115,.03).clone(),.58,.25,.80,0,w,-1.25)}}
 // trên không: gối trước co lên, chân sau duỗi, sắp chạm đất thì hai chân thả xuống đón
 if(tr>.01){const len=cl((st.vy+1.5)/7),xu=cl((-st.vy-1)/7),da=cl(v/7),b=N.nhTrai?1:0,A=b?'R':'L',C9=b?'L':'R',za=b?.19:-.19;khopXoay(X.tren,ab,0,0,(-.16*len-.10*da+.10*xu)*tr);
  dgChan(A,dA.set(H0.x+lp(.34,.24,xu)+.20*da*(1-xu),H0.y-lp(lp(.80,.68,1-len),1.22,xu),za).clone(),1,.5,za*.8,lp(-.30,-.05,xu),tr);dgChan(C9,dA.set(H0.x-lp(.16+.42*da,.10,xu),H0.y-lp(lp(1.24,.86,1-len),1.27,xu),-za).clone(),1,.1,-za*.8,lp(-.95,-.25,xu),tr)}else if(st.gnd)N.nhTrai=s>0?1:0;
 N.xH=ha;N.quy=qu;N.dY=ha*DAS}
// ---- thân trên: súng và hai tay. che: sung (hai tay), lung (đeo sau lưng), trai, phai (một tay)
const DAP={nghi:[.40,1.86,.09,.78,-.50,.10],di:[.40,1.89,.07,.82,-.36,.12],chay:[.37,1.99,.01,1.00,.42,.22],quy:[.44,1.96,.24,.12,.80,.10],rut:[.35,1.97,.02,1.12,.58,.30],cui:[.46,1.92,.09,.60,-.10,.10],len:[.40,2.04,.02,.92,.66,.22],roi:[.46,2.02,.09,.62,.22,.10],phai:[.20,1.56,.40,.10,-.95,.0]},DAL=[-.36,2.06,.12,PI-.35,-1.02,PI/2];
function dtacTay(dt,N,st){const X=daX(N),id=N.id,G=N.sung,ez=daEz(N,dt),t=U.t.value,D=N.D||(N.D={p:[0,1,2,3,4,5].map(i=>DAP.nghi[i]),v:[0,0,0,0,0,0],che:'lung',ct:1,P:new THREE.Vector3(),Q:new THREE.Quaternion(),P0:new THREE.Vector3(),Q0:new THREE.Quaternion(),hx:0,am:st.am,doi:0}),ai=N.ua.dai||0,v=st.v,ph=st.ph*TAU,s=Math.sin(ph),c2=Math.cos(ph*2),ic=id('Chest'),B=N.B;
 // đổi đạn, bắn
 if(st.am!==D.am){D.am=st.am;D.doi=.95}if(D.doi>0)D.doi-=dt;const dd=D.doi>0?1-D.doi/.95:1,doi=D.doi>0?Math.sin(cl(dd/.18)*PI/2)*(1-sm(.80,1,dd)):0,thay=dd<.42?sm(.16,.40,dd):1-sm(.46,.72,dd);
 if(st.fu!==D.fu){if(D.fu!=null){const m=st.am===2?2.2:1;D.rx_=(D.rx_||0)-1.9*m;D.rg_=(D.rg_||0)+3.0*m;D.rv_=(D.rv_||0)+1.5*m*(R()-.3);D.hx=1}D.fu=st.fu}daLx(D,'rx',0,300,22,dt);daLx(D,'rg',0,240,18,dt);daLx(D,'rv',0,200,16,dt);D.hx=Math.max(0,D.hx-dt*15);
 // thân đỡ cú giật
 if(Math.abs(D.rg)>.002)khopXoay(X.tren,id('Torso'),0,-D.rv*.3,D.rg*.30);
 // đầu: áp má vào báng khi ngắm, luôn nhìn về phía mục tiêu
 {const w=Math.max(ai,(N.quy||0)*.8)*(st.cuoi&&!st.ai?0:1);if(w>.01){const q=dqS.setFromEuler(dE1.set(.13*ai,-st.psi*ai,(st.e*.85-.05)*ai+D.rg*.12,'YZX')).clone();dq1.copy(q);daDat(X.co,id('Neck'),q,w*.55);daDat(X.dau,id('Head'),q,w)}}
 const che=st.che;if(che!==D.che){D.che=che;D.ct=0;D.P0.copy(D.P);D.Q0.copy(D.Q)}D.ct=Math.min(1,D.ct+dt/.30);
 // tư thế mang súng theo việc đang làm, đi qua lò xo nên có đà
 let T=che==='phai'?DAP.phai:!st.gnd&&!st.khac?(st.vy>-1?DAP.len:DAP.roi):st.cui?(N.quy>.5?DAP.quy:DAP.cui):v<.4?DAP.nghi:v<3.2?DAP.di:v<7.6?DAP.chay:DAP.rut;const nh=st.gnd?cl(v/7.5):0,sw=[.015*c2*nh,.045*c2*nh-(N.dap||0)*.35+Math.sin(t*1.9+N.lech)*.010,.055*s*nh,.10*s*nh,.07*c2*nh+.05*s*nh,.10*s*nh];const gy=st.gx||0;sw[2]+=cl(gy*.02,-.10,.10);sw[3]-=cl(gy*.05,-.25,.25);
 {let n=dt>.02?Math.ceil(dt/.016):1;const h=Math.min(dt,.08)/n;while(n--)for(let i=0;i<6;i++){D.v[i]+=(150*(T[i]+sw[i]-D.p[i])-17*D.v[i])*h;D.p[i]+=D.v[i]*h}}
 const Mc=dM2.set(B[ic*12],B[ic*12+3],B[ic*12+6],B[ic*12+9],B[ic*12+1],B[ic*12+4],B[ic*12+7],B[ic*12+10],B[ic*12+2],B[ic*12+5],B[ic*12+8],B[ic*12+11],0,0,0,1).clone(),Qc=daQ(ic,new THREE.Quaternion()),P=dB.clone(),Q=new THREE.Quaternion(),g=DAG;
 if(che==='lung'){const l=lungSung(N);P.set(l.p[0],l.p[1],l.p[2]);Q.setFromEuler(dE1.set(l.e[0],l.e[1],l.e[2],'YZX'));P.sub(dA.set(.055*g,0,0).applyQuaternion(Q))}
 else if(che==='trai'){// nằm gọn trong tay trái, đi theo bàn tay
  const L=X.L;daQ(L.h,dq1);const f=dF.copy(L.f).applyQuaternion(dq1),k=dK.copy(L.k).applyQuaternion(dq1);dN.copy(f).cross(k);Q.setFromRotationMatrix(dM1.makeBasis(f,k,dN));dA.set(.86,.06,.42).normalize();dC.set(-.10,.98,-.10);dC.addScaledVector(dA,-dC.dot(dA)).normalize();dN.copy(dA).cross(dC);Q.multiply(dq2.setFromRotationMatrix(dM1.makeBasis(dA,dC,dN)).invert());yKh(L.h,L.h,P);P.sub(dA.set(.088*g,-.078*g,-.030*g).applyQuaternion(Q));P.applyMatrix4(dM1.copy(Mc).invert());Q.premultiply(dq1.copy(Qc).invert())}
 else{const p=D.p;P.set(p[0],p[1],p[2]);Q.setFromEuler(dE1.set(p[5]-doi*.55,p[3]+doi*.1,p[4]+doi*.28,'YZX'))}
 if(D.ct<1){const w=D.ct*D.ct*(3-2*D.ct);P.lerpVectors(D.P0,P,w);P.x+=Math.sin(w*PI)*(che==='lung'||D.cu==='lung'?.10:0);P.y+=Math.sin(w*PI)*(che==='lung'||D.cu==='lung'?.16:0);dq1.copy(Q);Q.copy(D.Q0).slerp(dq1,w)}else D.cu=che;D.P.copy(P);D.Q.copy(Q);
 P.applyMatrix4(Mc);Q.premultiply(Qc);
 // tựa vai ngắm bắn
 const wa=ai*(che==='sung'?1:0)*(D.ct);if(wa>.005){const w=wa*wa*(3-2*wa),q=dqS.setFromEuler(dE1.set(-doi*.5+D.rv*.05,-st.psi+D.rv*.06,st.e+D.rg*.16+doi*.25+(nh*.012*c2),'YZX')).clone();yKh(X.R.u,X.R.u,dA);dA.x+=.05;dA.y+=.16-.05*nh*c2*.4;dA.z-=.13;if(st.mot||N.quy>.5){dA.x+=.18;dA.z+=.05}dA.add(dD.set(.262*g+D.rx*.55,.02*g,0).applyQuaternion(q));P.lerp(dA,w);Q.slerp(q,w)}
 G.position.copy(P);G.quaternion.copy(Q);G.scale.setScalar(g);G.visible=st.hien!==0;const S=N.sungO;if(S){const m=gnMau[dd<.42&&D.doi>0?D.am0||0:st.am||0];if(dd>=.42)D.am0=st.am||0;if(D.mau!==m){D.mau=m;S.sg.color.set(m);S.lua.material.uniforms.c.value.set(m)}S.lua.visible=D.hx>.02;if(S.lua.visible){S.lua.material.uniforms.k.value=D.hx;S.lua.material.uniforms.r.value=D.fu*7%6}S.pin.position.y=-.058-(D.doi>0?thay*.17:0);S.pin.visible=!(D.doi>0&&dd>.36&&dd<.48)}
 // hai bàn tay ôm súng
 const wR=ez('dwR',che==='sung'||che==='phai'?1:0,13),wL=ez('dwL',che==='sung'&&!st.mot&&!(N.quy>.35&&!(D.doi>0))?1:0,11),Y=(x,y,z,o)=>o.set(x*g,y*g,z*g).applyQuaternion(Q).add(P),h=(x,y,z,o)=>o.set(x,y,z).applyQuaternion(Q),a=new THREE.Vector3(),f=new THREE.Vector3(),k=new THREE.Vector3();
 if(wR>.01)daTay('R',Y(-.142,-.052,.018,a),h(.93,-.20,-.16,f),h(.18,.97,.10,k),.80,D.hx>.1?.66:st.ai?.46:.12,.55,lp(.28,.72,ai),wR);
 if(wL>.01){const kt=D.doi>0?1-sm(.02,.14,dd)*(1-sm(.74,.92,dd)):1;Y(.088,-.078,-.030,a);if(kt<1)a.lerp(Y(.018,-.135-thay*.17,-.040,dV()),1-kt);daTay('L',a,h(.86,.06,.42,f),h(-.10,.98,-.10,k),.82,.80,.45,.45,wL)}else if(che==='trai')daNgon('L',.80,.78,.45,1);
 // tay trái chống xuống đất, năm ngón xòe
 {const wc=ez('dch2',N.quy>.35&&che==='sung'&&!(D.doi>0)?1:0,10);if(wc>.01){yKh(X.L.u,X.L.u,dT);const y=N.dY+.135;daTay('L',a.set(dT.x+.16,y,dT.z-.22),f.set(.80,-.10,-.58),k.set(.55,.12,.82),.10,.05,.05,.5,wc)}}
 if(N.vanW>.02&&che==='lung'){const b=Math.sin(t*2.1)*.05,r=(st.vr||0)*.6;yKh(X.L.u,X.L.u,dT);daTay('L',a.set(dT.x+.60,dT.y-.12+b+r,dT.z-.22),f.set(.90,-.15,-.35),k.set(.35,.25,.90),.22,.12,.2,.5,N.vanW);yKh(X.R.u,X.R.u,dT);daTay('R',a.set(dT.x-.58,dT.y-.02-b-r,dT.z+.24),f.set(-.86,.05,.50),k.set(.45,.30,.82),.22,.12,.2,.5,N.vanW)}
 // máy quét cầm tay trái
 const wq=ez('dqu2',st.quet?1:0,10);if(wq>.02){if(!N.may){N.may=gnMay();N.may.scale.setScalar(DAS*1.12);G.parent.add(N.may)}dT.set(.68,2.24-.5*(1-wq),-.06).applyMatrix4(Mc);daTay('L',a.copy(dT).add(dA.set(-.06,-.17,-.03)),f.set(.20,.95,.10),k.set(-.12,.05,-1),.52,.48,.35,.4,wq);N.may.visible=true;N.may.position.copy(dT);N.may.rotation.set(0,-PI/2+.2,0);N.may.rotateX(-.35)}else if(N.may)N.may.visible=false;
 // ném: vung từ sau vai; ăn: đưa lên miệng
 daiBuoc(N);if(st.nem>0){const u=1-cl(st.nem/.5),A=sm(0,.30,u),b9=sm(.30,.52,u),w=sm(0,.12,u)*(1-sm(.72,1,u));khopXoay(X.tren,id('Abdomen'),0,-.45*A*(1-b9)+.40*b9*w,.10*A*(1-b9)-.16*b9*w);yKh(id('Head'),id('Head'),dC);daTay('R',a.set(dC.x+lp(-.30,.72,b9),dC.y+lp(.12,-.10,b9)-.5*sm(.55,1,u),dC.z+lp(.55,.10,b9)),f.set(lp(-.35,.95,b9),lp(.92,.05,b9),.1),k.set(lp(-.6,.1,b9),lp(-.1,.75,b9),-.65),lp(.85,.15,b9),lp(.8,.1,b9),.3,.9,w)}
 else if(st.an>0){const u=1-cl(st.an/1.1),w=sm(0,.18,u)*(1-sm(.80,1,u)),c=.5-.5*Math.cos(u*TAU*2);yKh(id('Head'),id('Head'),dC);daTay('R',a.set(dC.x+lp(.36,.235,c),dC.y+lp(-.36,-.03,c),dC.z+lp(.30,.10,c)),f.set(.05,.70,-.70),k.set(-.92,.30,-.05),.62,.60,.5,.9,w);khopXoay(X.dau,id('Head'),0,0,-.10*c*w)}}
// khẩu súng thật cho nhân vật nhìn từ ngoài
function daSung(N){const dd=daiDeo(N);(N.r||N.g).add(dd.g);const o=gnSung();o.ch.visible=false;o.g.children.forEach(c=>{if(c.material&&c.material.opacity<.2)c.visible=false});o.g.traverse(m=>{if(m.isMesh){m.frustumCulled=false;m.castShadow=!!(m.material&&m.material.isMeshStandardMaterial)}});N.sungO=o;N.lech=R()*6;return o.g}
// trạng thái của chính người chơi
function daToi(c,v){const a=pl.a,ca=Math.cos(a),sa=Math.sin(a),fa=Math.atan2(-Math.cos(cy.y),-Math.sin(cy.y)),N=NG,t=U.t.value,khac=!!(pl.car||pl.mount||pl.van||pl.swim||pl.pb||pl.phi||pl.dead||SDg.leo),ngam=!pl.dead&&(pl.aim>0||tb.aim||tb.fire&&!ui)&&!pl.scanning,ax=(pl.v.x-(N.ax||0)),az=pl.v.z-(N.az||0);N.ax=pl.v.x;N.az=pl.v.z;if(GMN.nem>0&&!GMN.k)GMN.nem-=N.dt;if(GMN.an>0&&!GMN.k)GMN.an-=N.dt;
 const ban=pl.swim||pl.dead||SDg.leo||pl.held||CCA||pl.phi||HAU&&HAU.trong||DH&&DH.giu||c===10||(pl.car||pl.van||pl.mount||pl.pb)&&!ngam,che=ban?'lung':pl.scanning?'phai':pl.grab>0||GMN.nem>0||GMN.an>0?'trai':'sung';
 return{v,vx:pl.v.x*ca+pl.v.z*sa,vz:-pl.v.x*sa+pl.v.z*ca,vy:pl.v.y,gnd:pl.gnd||!(pl.air>.12),cui:cuiOk(),ai:ngam&&!pl.swim,psi:cl(angD(a,fa),-1.25,1.25),e:cl(-cy.p,-.9,.9),khac,cuoi:!!pl.mount,van:!!(pl.van&&!pl.pb),vr:pl.vr||0,mot:!!(pl.mount||pl.car||pl.van),che,am:pl.am||0,fu:fire.u||0,ph:N.ph[c===4?0:c]||0,quet:pl.scanning&&!khac,nem:GMN.nem,an:GMN.an,gx:-ax*sa+az*ca}}
