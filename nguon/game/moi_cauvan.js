// ---------- cầu ván ra tàu thám hiểm: ván gỗ lát ngang có vân, dầm đỡ, cột bọc sắt, tay vịn và dây chão
let vgT0=null,satCau=null;function vanGo(){if(vgT0)return vgT0;const W=512,cv=document.createElement('canvas');cv.width=cv.height=W;const c=cv.getContext('2d'),im=c.createImageData(W,W),cb=document.createElement('canvas');cb.width=cb.height=W;const c2=cb.getContext('2d'),ib=c2.createImageData(W,W),D=im.data,B=ib.data,n=(x,y,s)=>GW.ns(x+s*37,y+s*19);
 for(let y=0;y<W;y++)for(let x=0;x<W;x++){const h=y>>7,v=(y&127)/127,u=x/W,mx=Math.min(u,1-u)*8,k=Math.min(1,mx);let yy=v*7+(n(u*3,v*2,h)-.5)*3*k;// vân uốn quanh mắt gỗ
  const ex=.25+.5*((h*.37+.13)%1),ey=.3+.4*((h*.61)%1),dx=(u-ex)*9,dy=(v-ey)*2.2,r=Math.sqrt(dx*dx+dy*dy),mat0=Math.exp(-r*r*7);yy+=1.6*Math.exp(-r*r*2.2)*Math.sign(dy||1);
  const van=.5+.5*Math.sin(yy*11+n(u*5,v*9,h+4)*3),soi=n(u*14*k,v*90,h+9),nut=n(u*4*k+2,v*26,h+13),L=.62+.2*van+.26*(soi-.5)-.42*Math.max(0,nut-.74)*4*.6-.5*mat0,b=.55+.3*van+.35*(soi-.5)-Math.max(0,nut-.72)*2.6-.4*mat0,i=(y*W+x)*4;
  const q=cl(L,.12,1.05);D[i]=Math.min(255,214*q+18*van);D[i+1]=Math.min(255,176*q+10*van);D[i+2]=Math.min(255,138*q);D[i+3]=255;B[i]=B[i+1]=B[i+2]=255*cl(b);B[i+3]=255}
 c.putImageData(im,0,0);c2.putImageData(ib,0,0);const t=new THREE.CanvasTexture(cv),b=new THREE.CanvasTexture(cb);for(const q of[t,b]){q.wrapS=q.wrapT=THREE.RepeatWrapping;q.anisotropy=8}t.encoding=THREE.sRGBEncoding;return vgT0=new THREE.MeshStandardMaterial({map:t,bumpMap:b,bumpScale:.02,roughness:.86,metalness:0,vertexColors:true})}
// gom các thanh vát cạnh vào một lưới; thanh nằm dọc trục x của hệ riêng (m)
function boThanh(){const P=[],N=[],U=[],K=[],q=new THREE.Color();return{n:0,them(m,dai,rong,day,mau,bo=.018){const w=rong/2,h=day/2,L=dai/2,S=[[-w+bo,h],[w-bo,h],[w,h-bo],[w,-h+bo],[w-bo,-h],[-w+bo,-h],[-w,-h+bo],[-w,h-bo]],nm=new THREE.Matrix3().getNormalMatrix(m),i0=this.n++,u0=GW.hs(i0,7),v0=(i0%4)*.25+.01,vs=.23;q.set(mau).convertSRGBToLinear().multiplyScalar(.82+.34*GW.hs(i0,3));const d=(x,z,y,nx,ny,nz,u,v)=>{tV.set(x,y,z).applyMatrix4(m);P.push(tV.x,tV.y,tV.z);tV.set(nx,ny,nz).applyMatrix3(nm).normalize();N.push(tV.x,tV.y,tV.z);U.push(u,v);K.push(q.r,q.g,q.b)};
  for(let i=0;i<8;i++){const a=S[i],b=S[(i+1)&7],nz=a[1]-b[1],ny=b[0]-a[0],l=hyp(nz,ny);const ua=u0,ub=u0+dai/3.4,va=v0+vs*(i/8*2%1),vb=va+vs*Math.min(1,hyp(a[0]-b[0],a[1]-b[1])/.42);const A=[-L,a[0],a[1],ua,va],B=[L,a[0],a[1],ub,va],C1=[L,b[0],b[1],ub,vb],D=[-L,b[0],b[1],ua,vb];for(const e of[A,D,B,B,D,C1])d(e[0],e[1],e[2],0,ny/l,-nz/l,e[3],e[4])}
  for(const s of[1,-1])for(let i=1;i<7;i++){const T=s>0?[0,i+1,i]:[0,i,i+1];for(const j of T)d(s*L,S[j][0],S[j][1],s,0,0,u0+S[j][1],v0+S[j][0]*.4)}},
  luoi(mt){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setAttribute('color',new THREE.Float32BufferAttribute(K,3));const m=new THREE.Mesh(g,mt);m.castShadow=m.receiveShadow=true;return m}}}
// o: tâm hố x,z, hướng a, từ u0 (sát tàu) tới u1 (trên bờ), nửa rộng hw, mặt ván Y, chan(u)= độ sâu chân cột
function cauVan(o){const g=new THREE.Group(),{u0,u1,hw,Y}=o,go=boThanh(),sat=boThanh(),ax=Math.cos(o.a),az=Math.sin(o.a),W=(u,v)=>[o.x+ax*u-az*v,o.z+az*u+ax*v],E=new THREE.Euler(),Qn=new THREE.Quaternion(),M=new THREE.Matrix4(),n=(i,s)=>GW.hs(i,s);g.position.set(o.x,Y,o.z);g.rotation.y=-o.a;
 const dat=(bo,x,y,z,ry,rz,dai,rong,day,mau,rx=0,b)=>{E.set(rx,ry,rz,'YZX');M.compose(new THREE.Vector3(x,y,z),Qn.setFromEuler(E),tS.set(1,1,1));bo.them(M,dai,rong,day,mau,b)};
 // từ điểm A tới điểm B
 const noi=(bo,A,B,rong,day,mau)=>{const dx=B[0]-A[0],dy=B[1]-A[1],dz=B[2]-A[2],l=Math.hypot(dx,dy,dz);dat(bo,(A[0]+B[0])/2,(A[1]+B[1])/2,(A[2]+B[2])/2,Math.atan2(-dz,dx),Math.asin(dy/l),l,rong,day,mau)};
 const go1=o.go||['#b98a5c','#a87a50','#c49a6c','#94704e'],dam='#7c5a3e',kl=o.kl||'#5c5650';
 // ván lát ngang: thanh dài theo bề rộng cầu, xếp nối nhau theo chiều đi
 const rv=.36,kh=.028;let i=0;for(let u=u0+rv/2;u<u1;u+=rv+kh,i++){const l=hw*2+.12+(n(i,2)-.5)*.16;dat(go,u,-.045+(n(i,5)-.5)*.012,(n(i,8)-.5)*.05,PI/2+(n(i,4)-.5)*.012,0,l,rv,.09,go1[i&3]);for(const s of[1,-1])for(const k of[-.1,.1])dat(sat,u+k,.004,s*(hw-.42),0,0,.034,.034,.014,'#3c3834',0,.006)}
 // hai nẹp sắt giữ mép ván, dầm dọc và dầm ngang bên dưới
 const L0=u1-u0,um=(u0+u1)/2;for(const s of[1,-1]){dat(sat,um,.012,s*(hw-.05),0,0,L0,.1,.03,kl,0,.008);dat(go,um,-.24,s*(hw-.5),0,0,L0,.24,.3,dam);dat(go,um,-.115,s*(hw+.02),0,0,L0,.07,.16,dam)}dat(go,um,-.24,0,0,0,L0,.2,.3,dam);for(let u=u0+.5;u<u1;u+=2)dat(go,u,-.46,0,PI/2,0,hw*2+.3,.2,.18,dam);
 // cột tay vịn, đai sắt, tay vịn gỗ, hai đường dây chão võng nhẹ
 const nc=Math.max(3,Math.round(L0/2.7)),L=[],dy={c:'#b89a68',c3:'#7a6240',pat:'band',ps:9,n:12,m:6,rough:.9},den=[];for(const s of[1,-1]){for(let k=0;k<=nc;k++){const u=lp(u0+.16,u1-.16,k/nc),dau=k===0||k===nc,H=dau?1.62:1.12,z=s*(hw+.02);dat(go,u,H/2-.3,z,0,PI/2,H+.6,.17,.17,go1[(k+1)&3]);for(const y of[.09,.86])dat(sat,u,y,z,0,PI/2,.07,.195,.195,kl);if(dau){dat(sat,u,H+.03,z,0,PI/2,.07,.24,.24,kl);den.push([u,H+.28,z])}
   if(k<nc){const u2=lp(u0+.16,u1-.16,(k+1)/nc);dat(go,(u+u2)/2,1.1,z,0,0,u2-u+.02,.15,.085,go1[k&3]);for(const y of[.42,.76]){const P=[];for(let t=0;t<=6;t++){const f=t/6;P.push([lp(u,u2,f),y-.1*Math.sin(f*PI),z])}L.push(loft(P,[.026,.026],dy))}}}}
 // chống xiên từ vách hố lên đầu cầu
 if(o.vach)for(const s of[1,-1]){const z=s*(hw-.5),chan=d=>{for(let u=o.vach-3;u<o.vach+9;u+=.2)if(hAt(...W(u,z))>=Y-d)return u+.5;return o.vach+.9};noi(go,[chan(5.4),-5.4,z],[u0+1.1,-.42,z],.24,.24,dam);noi(go,[chan(2.9),-2.9,z],[lp(u0,o.vach,.62),-.42,z],.18,.18,dam);noi(sat,[u0+1.1,-.5,z],[u0+2.7,-1.75,-z],.05,.05,kl)}
 for(const u of o.cot||[])for(const s of[1,-1])dat(go,u,-2.2,s*(hw-.5),0,PI/2,3.6,.28,.28,dam);
 // tấm thép nối sang tàu, sơn vạch cảnh báo
 {const w=Math.min(1.5,hw-.4);dat(sat,u0-.62,.03,0,0,-.05,1.5,w*2,.05,'#3d3b38',0,.01);for(let k=0;k<Math.round(w*2/.3);k++)dat(sat,u0-1.27,.095,-w+.15+k*.3,0,-.05,.14,.27,.012,k&1?'#e8a82a':'#26241f',0,.004)}
 // bậc lên cầu ở phía bờ
 if(o.bac){for(let k=0;k<o.bac;k++){const y=-(k+1)*.24,u=u1+.2+k*.4;dat(go,u,y-.045,0,PI/2,0,hw*2-.2,.42,.09,go1[k&3]);for(const s of[1,-1])dat(go,u,y-.24,s*(hw-.4),0,0,.4,.16,.3,dam);for(let v=-hw+.9;v<=hw-.9;v+=1.1){const[x,z]=W(u,v);SAN.push({x,z,r:.8,y:Y+y})}}}
 g.add(go.luoi(vanGo()),sat.luoi(satCau||(satCau=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.42,metalness:.55}))));{const m=khoi(L,{c:'#ffffff'});m.castShadow=true;g.add(m)}
 // đèn bão: chụp kim loại, bầu kính phát sáng
 const gl=glowMat(o.den||'#ffb45a',2.4),mk=mat('#3a3632',{r:.45,m:.6});for(const[x,y,z]of den){g.add(ball(gl,[x,y,z],[.095,.13,.095]),mesh(new THREE.ConeGeometry(.17,.13,8),mk,[x,y+.2,z]),mesh(new THREE.CylinderGeometry(.12,.14,.06,8),mk,[x,y-.15,z]));for(let k=0;k<4;k++)g.add(mesh(new THREE.CylinderGeometry(.012,.012,.32,5),mk,[x+Math.cos(k*PI/2)*.12,y+.02,z+Math.sin(k*PI/2)*.12]))}
 // mặt đi được: chuỗi vòng tròn phủ khít bề rộng cầu, không nhô ra ngoài tay vịn quá một gang
 const rs=hw+.28,bu=Math.sqrt(rs*rs-hw*hw)*1.7;for(let u=u0+.35;u<u1+.3;u+=bu){const[x,z]=W(Math.min(u,u1-.2),0);SAN.push({x,z,r:rs,y:Y})}
 return g}
// dồn mọi mảnh của một mô hình về một cấp để gộp thành ít lần vẽ; giữ lại những nhánh còn chuyển động
function phang(g,giu){g.updateMatrixWorld(true);const I=new THREE.Matrix4().copy(g.matrixWorld).invert(),L=[],di=o=>{for(const c of o.children){if(giu.includes(c)||c.isInstancedMesh)continue;if(c.isMesh&&!c.children.length){if(o!==g)L.push(c)}else di(c)}};di(g);for(const m of L){m.matrix.multiplyMatrices(I,m.matrixWorld);m.matrix.decompose(m.position,m.quaternion,m.scale);m.parent.remove(m);g.add(m)}gopTinh(g,1);// chốt luôn bản gộp, bỏ hẳn mảnh rời
 for(const m of[...g.children])if(m._gop){for(const b of GOI)if(b.m===m){for(const e of b.L){e.o._go=null;const i=g.children.indexOf(e.o);if(i>=0)g.children.splice(i,1);e.o.parent=null}GOI.delete(b)}m.userData.dong=0;m._an=1}return g}
