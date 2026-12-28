// ---------- góc nhìn thứ nhất: người chơi tự chọn. Tay lấy từ chính nhân vật đang mặc, súng dựng riêng, mọi cử động là lò xo và nhịp bước
if(sv.gn==null)sv.gn=3;
const GMN={k:0,e:null,M:null,sung:null,s:0,ng:0,ph:0,bc:0,st0:0,by:0,bv:0,yq:0,pq:0,yv:0,pv:0,gx:0,gv:0,gp:0,gpv:0,gr:0,nem:0,an:0,doi:0,am:0,W:{},ti:0,hx:0},gnS=.42;
const gnDuoc=()=>!pl.dead&&!HG&&!KET&&(!pl.phi)&&started&&!(CCA&&CCA.ph==='ca'),gn1=()=>sv.gn===1&&gnDuoc()&&!!GMN.M;
function gnDoi(v){if(pl.phi==='giap'&&RBT){sv.gpn=v||(sv.gpn===3?1:3);if(sv.gpn===3)gp1Ra(RBT);else{RBT.v1=0;RBT.p1=cam.position.clone()}}else{const m=v||(sv.gn===1?3:1);if(m===sv.gn)return;sv.gn=m;if(m===3){cy.cd=.9;cy.d=Math.max(cy.d,4.4)}GMN.e=null}const q=pl.phi==='giap'?sv.gpn:sv.gn;tone(q===1?520:700,q===1?760:480,.09,.08);feed(q===1?'Góc nhìn thứ nhất':'Góc nhìn thứ ba',null,'#8fe8ff');if(pl.phi&&pl.phi!=='giap'&&q===1)feed('Đang ở trong tàu nên vẫn nhìn từ ngoài, rời tàu sẽ đổi',null,'#ffd27a');pl.tt=null;pl.bk=0;gnNut();save()}
const gnNut=()=>{const q=sv.gn===1;document.querySelectorAll('[data-gn]').forEach(b=>{const on=+b.dataset.gn===(q?1:3);b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});const b=$('gnM');if(b)b.textContent=q?'Đổi sang góc nhìn thứ ba':'Đổi sang góc nhìn thứ nhất'};
// ---- hai cánh tay tách từ lưới nhân vật, có bộ xương riêng
function gnTay(){const N=NG;if(!N||GMN.N===N)return;if(GMN.M){GMN.g.remove(GMN.M);GMN.M.geometry.dispose();GMN.M.skeleton.boneTexture.dispose()}if(GMN.bong){GMN.N&&GMN.N.g.remove(GMN.bong);GMN.bong.skeleton.boneTexture.dispose()}
 GMN.N=N;GMN.an1=null;const G=N.M.geometry,hd=N.hd,nb=hd.nb,I=G.index.array,J=G.attributes.skinIndex.array,W=G.attributes.skinWeight.array,la=new Uint8Array(nb),re=/^(UpperArm|LowerArm|Hand|Index|Middle|Ring|Pinky|Thumb)/;hd.bone.forEach((b,i)=>{if(re.test(b))la[i]=1});
 const V=G.attributes.position.count,o=new Uint8Array(V);for(let i=0;i<V;i++){let s=0,t=0;for(let k=0;k<4;k++){const w=W[i*4+k];t+=w;if(la[J[i*4+k]])s+=w}o[i]=s>t*.42?1:0}
 const L=[];for(let i=0;i<hd.nI0;i+=3)if(o[I[i]]&&o[I[i+1]]&&o[I[i+2]])L.push(I[i],I[i+1],I[i+2]);
 const g=new THREE.BufferGeometry();for(const k in G.attributes)g.setAttribute(k,G.attributes[k]);g.setIndex(new THREE.BufferAttribute(new Uint32Array(L),1));
 const xuong=(geo,mt)=>{const bs=[];for(let i=0;i<nb;i++)bs.push(new THREE.Bone());const M=new THREE.SkinnedMesh(geo,mt),sk=new THREE.Skeleton(bs,bs.map(()=>new THREE.Matrix4())),z=Math.max(4,Math.pow(2,Math.ceil(Math.log2(Math.sqrt(nb*4)))));sk.boneMatrices=new Float32Array(z*z*4);sk.boneTexture=new THREE.DataTexture(sk.boneMatrices,z,z,THREE.RGBAFormat,THREE.FloatType);sk.boneTextureSize=z;sk.update=function(){this.boneTexture.needsUpdate=true};M.bindMode='detached';M.bind(sk,new THREE.Matrix4());M.frustumCulled=false;M.userData.dong=1;return M};
 if(!GMN.g){GMN.g=new THREE.Group();GMN.g.userData.dong=1;GMN.g.visible=false;sc.add(GMN.g);GMN.sung=gnSung();GMN.g.add(GMN.sung.g);GMN.may=gnMay();GMN.g.add(GMN.may);GMN.qua=new THREE.Mesh(new THREE.SphereGeometry(.034,18,12),new THREE.MeshStandardMaterial({color:C('#d8482a'),roughness:.4}));GMN.qua.userData.dong=1;GMN.qua.visible=false;GMN.g.add(GMN.qua)}
 const M=GMN.M=xuong(g,Array.isArray(N.M.material)?N.M.material[0]:N.M.material);M.scale.setScalar(k1g);M.position.set(-gnMat[0]*k1g,-gnMat[1]*k1g,0);GMN.g.add(M);
 // cái bóng đầy đủ đầu và tay của chính mình
 const b=GMN.bong=xuong(G,gnBongM);b.castShadow=true;b.visible=false;N.g.add(b);
 // khung bàn tay lúc nghỉ
 const P=n=>{const p=hd.piv[hd.bone.indexOf(n)];return new THREE.Vector3(p[0],p[1],p[2])};GMN.X={};for(const s of['R','L']){const H0=P('Hand'+s),f=P('Middle1'+s).sub(H0).normalize(),k=P('Index1'+s).sub(P('Pinky1'+s));k.addScaledVector(f,-k.dot(f)).normalize();const n=f.clone().cross(k),X={S:P('UpperArm'+s),E:P('LowerArm'+s),W:H0,Fi:new THREE.Matrix4().makeBasis(f,k,n).transpose(),f,k,n,truc:s==='R'?k.clone():k.clone().negate(),lh:P('Middle1'+s).distanceTo(H0)*k1g,iS:hd.bone.indexOf('UpperArm'+s),iE:hd.bone.indexOf('LowerArm'+s),iW:hd.bone.indexOf('Hand'+s),ng:{}};const pal=s==='R'?k.clone().cross(f):f.clone().cross(k);for(const t of['Thumb','Index','Middle','Ring','Pinky'])X.ng[t]=[1,2,3].map(j=>hd.bone.indexOf(t+j+s));{const t=P('Thumb2'+s).sub(P('Thumb1'+s)).normalize();X.tcai=t.clone().cross(pal).normalize()}GMN.X[s]=X}
 hd.bone.forEach((b,i)=>{if(!la[i])gnO(M.skeleton.boneMatrices,i,null)})}
const k1g=1.8/2.9,gnMat=[.2,2.73],gnBongM=new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false,fog:false,skinning:true});
// ghi ma trận xương: quay q quanh khớp p rồi dời khớp tới c (đơn vị của mẫu); null là thu về một điểm
const gnR=new THREE.Matrix4();function gnO(O,i,q,p,c){const a=i*16;if(!q){for(let k=0;k<16;k++)O[a+k]=0;O[a+15]=1;if(p){O[a+12]=p.x;O[a+13]=p.y;O[a+14]=p.z}return}const e=gnR.makeRotationFromQuaternion(q).elements;for(let k=0;k<12;k++)O[a+k]=e[k];O[a+12]=c.x-(e[0]*p.x+e[4]*p.y+e[8]*p.z);O[a+13]=c.y-(e[1]*p.x+e[5]*p.y+e[9]*p.z);O[a+14]=c.z-(e[2]*p.x+e[6]*p.y+e[10]*p.z);O[a+15]=1}
const gv=()=>new THREE.Vector3(),gA=gv(),gB=gv(),gC=gv(),gD=gv(),gE=gv(),gF=gv(),gK=gv(),gN=gv(),gQ=new THREE.Quaternion(),gQ2=new THREE.Quaternion(),gQ3=new THREE.Quaternion(),gQ4=new THREE.Quaternion(),gM4=new THREE.Matrix4();
// đặt một tay: h={p,f,k,c,ci,ct}: cổ tay, hướng bàn tay, phía ngón cái, độ nắm. Mét, gốc ở mắt, x tới trước, y lên, z sang phải
function gnDatTay(s,h){const X=GMN.X[s],O=GMN.M.skeleton.boneMatrices,z=s==='R'?1:-1,piv=GMN.N.hd.piv,S=gA.set(gnMat[0]+(.03+.10*cl(h.p.x*1.6))/k1g,X.S.y-(.02)/k1g,X.S.z),T=gB.set(h.p.x/k1g+gnMat[0],h.p.y/k1g+gnMat[1],h.p.z/k1g),a=X.S.distanceTo(X.E),b=X.E.distanceTo(X.W),dv=gC.copy(T).sub(S);let d=dv.length();if(d>(a+b)*.995){S.addScaledVector(dv,(d-(a+b)*.995)/d);dv.copy(T).sub(S);d=dv.length()}d=Math.max(d,Math.abs(a-b)+.05);dv.normalize();
 const ca=cl((a*a+d*d-b*b)/(2*a*d),-1,1),cuc=gD.set(-.25,-1,z*(h.ex??.55));cuc.addScaledVector(dv,-cuc.dot(dv)).normalize();const E=gE.copy(S).addScaledVector(dv,a*ca).addScaledVector(cuc,a*Math.sqrt(1-ca*ca));
 // cẳng tay xoay theo bàn tay để cổ tay không bị vặn
 const f=gF.copy(h.f).normalize(),k=gK.copy(h.k);k.addScaledVector(f,-k.dot(f)).normalize();gN.copy(f).cross(k);const Qh=gQ.setFromRotationMatrix(gM4.makeBasis(f,k,gN).multiply(X.Fi)),l=gN.copy(T).sub(E).normalize(),Ql=gQ2.setFromUnitVectors(gC.copy(X.W).sub(X.E).normalize(),l);
 gQ3.copy(Ql).invert();gQ3.premultiply(Qh);const t=gQ3.x*l.x+gQ3.y*l.y+gQ3.z*l.z;let g=2*Math.atan2(t,gQ3.w);if(g>PI)g-=TAU;if(g<-PI)g+=TAU;gQ4.setFromAxisAngle(l,g*.62);Ql.premultiply(gQ4);
 gQ3.setFromUnitVectors(gC.copy(X.E).sub(X.S).normalize(),gD.copy(E).sub(S).normalize());gQ4.setFromAxisAngle(gD,g*.2);gQ3.premultiply(gQ4);
 gnO(O,X.iS,gQ3,X.S,S);gnO(O,X.iE,Ql,X.E,E);gnO(O,X.iW,Qh,X.W,T);
 for(const t in X.ng){const L=X.ng[t],cai=t==='Thumb',c=cai?h.ct??h.c:t==='Index'?h.ci??h.c:h.c+(t==='Pinky'?.08:0),bc=cai?[.35,.55,.6]:[1.15,1.45,.9];let g=0,pr=X.W,pc=T,qp=Qh;for(let j=0;j<3;j++){const i=L[j];if(i<0)continue;const p=piv[i],R0=gA.set(p[0],p[1],p[2]),c1=j%2?gC:gD;c1.copy(R0).sub(pr).applyQuaternion(qp).add(pc);g+=c*bc[j];const q=j%2?gQ2:gQ3;q.setFromAxisAngle(cai?X.tcai:X.truc,g).premultiply(Qh);gnO(O,i,q,R0,c1);pr=GMN['r'+(j%2)]||(GMN['r'+(j%2)]=gv());pr.copy(R0);pc=c1;qp=q}}}
// ---- súng xung: thân vát, ray, ống ngắm chấm sáng, pin năng lượng đổi màu theo loại đạn
function gnSung(){const g=new THREE.Group(),VL=gpMat(),n=PI/2,mau=['','#39434c','#c9ced2'],T=gpGop([
 [gpK([[-.135,-.018],[-.120,.034],[.150,.036],[.205,.022],[.205,-.026],[.120,-.034],[-.020,-.032]],.046,.007),'s'],
 [gpK([[-.105,.030],[-.095,.046],[.125,.046],[.150,.032]],.030,.004),'d'],
 [gpK([[.020,-.030],[.030,-.052],[.112,-.052],[.122,-.032]],.040,.005),'d'],
 [gpK([[-.268,-.040],[-.262,.020],[-.236,.026],[-.130,.022],[-.130,-.004],[-.205,-.016],[-.236,-.052]],.032,.007),'d'],
 [gpK([[-.272,-.066],[-.272,.026],[-.256,.026],[-.256,-.066]],.040,.006),'d'],
 [gpK([[-.066,-.028],[-.018,-.028],[-.034,-.120],[-.040,-.128],[-.086,-.124],[-.088,-.116]],.032,.009),'d'],
 [new THREE.TorusGeometry(.026,.0034,8,22,PI*1.02),'t',[.004,-.030,0],[0,0,PI]],[gpK([[.000,-.030],[.007,-.030],[.004,-.052],[-.003,-.050]],.007,.002),'t'],
 [gpK([[.142,-.028],[.176,-.028],[.170,-.098],[.162,-.106],[.150,-.106],[.143,-.098]],.028,.008),'d'],
 [gpT(.0205,.150,26),'t',[.272,.002,0],[0,0,n]],[gpT(.0265,.020,26),'d',[.212,.002,0],[0,0,n]],...[0,1,2,3].map(i=>[new THREE.TorusGeometry(.0225,.0032,8,26),'d',[.240+i*.022,.002,0],[0,n,0]]),[gpT(.0255,.034,26,.022),'d',[.350,.002,0],[0,0,-n]],[gpT(.0125,.012,20),'d',[.366,.002,0],[0,0,n]],
 [gpK([[.120,.030],[.128,.042],[.250,.034],[.250,.026]],.016,.003),'s'],
 [gpK([[-.060,.046],[-.056,.056],[.012,.056],[.016,.046]],.026,.003),'d'],[gpK([[-.090,-.006],[-.082,.010],[-.010,.010],[-.016,-.006]],.049,.002),'p'],...[0,1,2,3,4].map(i=>[gpH(.004,.014,.0485,.001),'d',[.060+i*.012,.012,0]]),...[1,-1].flatMap(s=>[[gpT(.0045,.003,14),'t',[-.100,.004,s*.0235],[n,0,0]],[gpT(.0045,.003,14),'t',[.135,.012,s*.0235],[n,0,0]]]),
 [gpT(.005,.020,12),'t',[-.120,.036,.020],[n,0,0]]],mau);
 for(const m in T){const o=new THREE.Mesh(T[m],VL[m]);o.userData.dong=1;o.frustumCulled=false;g.add(o)}
 const sg=new THREE.MeshBasicMaterial({color:C('#5af0ff'),toneMapped:false}),pin=grp([.071,-.058,0]),L=(geo,p,r=[0,0,0],q=g)=>{const o=mesh(geo,sg,p,1,r);o.userData.dong=1;o.castShadow=false;o.frustumCulled=false;q.add(o);return o};
 {const D=gpGop([[gpK([[-.034,.006],[.034,.006],[.040,-.078],[.034,-.086],[-.022,-.086],[-.028,-.078]],.028,.006),'d'],[gpH(.050,.006,.031,.002),'t',[.006,-.076,0]],[gpH(.056,.006,.031,.002),'t',[.002,-.012,0]]],mau);for(const m in D){const o=new THREE.Mesh(D[m],VL[m]);o.userData.dong=1;o.frustumCulled=false;pin.add(o)}L(gpH(.026,.046,.0300,.003),[.004,-.044,0],[0,0,.07],pin)}g.add(pin);
 for(const s of[1,-1]){L(gpH(.105,.0045,.002,.0006),[.075,.024,s*.0232]);L(gpH(.028,.0045,.002,.0006),[-.045,.002,s*.0250])}L(new THREE.TorusGeometry(.0225,.0016,8,28),[.330,.002,0],[0,n,0]);
 // ống ngắm: khung vuông bo góc, kính trong, chấm sáng
 const kh=new THREE.Shape();kh.moveTo(-.021,0);kh.lineTo(.021,0);kh.lineTo(.021,.028);kh.quadraticCurveTo(.021,.036,.013,.036);kh.lineTo(-.013,.036);kh.quadraticCurveTo(-.021,.036,-.021,.028);kh.closePath();const h=new THREE.Path();h.moveTo(-.0185,.003);h.lineTo(-.0185,.027);h.quadraticCurveTo(-.0185,.0335,-.012,.0335);h.lineTo(.012,.0335);h.quadraticCurveTo(.0185,.0335,.0185,.027);h.lineTo(.0185,.003);h.closePath();kh.holes.push(h);
 const F=gpGop([[new THREE.ExtrudeGeometry(kh,{depth:.022,bevelEnabled:true,bevelThickness:.0012,bevelSize:.0012,bevelOffset:-.0012,bevelSegments:2,curveSegments:6}),'d',[-.040,.056,0],[0,n,0]]],mau);for(const m in F){const o=new THREE.Mesh(F[m],VL[m]);o.userData.dong=1;o.frustumCulled=false;g.add(o)}
 const kin=mesh(new THREE.PlaneGeometry(.036,.029),new THREE.MeshBasicMaterial({color:C('#7ad8ff'),transparent:true,opacity:.07,depthWrite:false,side:DS,fog:false}),[-.020,.0745,0],1,[0,-n,0]);kin.userData.dong=1;kin.frustumCulled=false;g.add(kin);
 const ch=mesh(new THREE.RingGeometry(.0052,.0060,36),new THREE.MeshBasicMaterial({color:C('#ff5a3a'),transparent:true,opacity:0,depthWrite:false,side:DS,toneMapped:false,fog:false}),[-.0195,.0745,0],1,[0,-n,0]),c2=mesh(new THREE.CircleGeometry(.0009,14),ch.material,[0,0,0]);ch.add(c2);ch.userData.dong=c2.userData.dong=1;ch.frustumCulled=c2.frustumCulled=false;g.add(ch);
 const lua=mesh(new THREE.PlaneGeometry(.15,.15),new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{k:{value:0},c:{value:C('#8ff4ff')},r:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform float k,r;uniform vec3 c;varying vec2 u;void main(){float d=length(u),a=atan(u.y,u.x)+r;float s=pow(abs(cos(a*2.5)),7.)*.7+.3;float v=smoothstep(s,0.,d)*1.2+smoothstep(.35,0.,d)*2.2;gl_FragColor=vec4(mix(c,vec3(1.),smoothstep(.5,0.,d))*v*k,v*k);}'}),[.385,.002,0],1,[0,-n,0]);lua.userData.dong=1;lua.frustumCulled=false;lua.visible=false;g.add(lua);
 return{g,sg,pin,ch,lua,ng:.0745}}
// ---- máy quét cầm tay: màn hình hiện vòng quét
function gnMay(){const g=new THREE.Group(),VL=gpMat(),D=gpGop([[gpH(.096,.150,.013,.005),'s'],[gpH(.040,.014,.020,.004),'d',[0,.080,0]],[gpT(.010,.010,20),'d',[0,.082,-.012],[PI/2,0,0]]],['','#2f3940','#c9ced2']);for(const m in D){const o=new THREE.Mesh(D[m],VL[m]);o.userData.dong=1;o.frustumCulled=false;g.add(o)}
 const s=mesh(new THREE.PlaneGeometry(.082,.128),new THREE.ShaderMaterial({uniforms:{t:U.t,k:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform float t,k;varying vec2 u;void main(){vec2 p=(u-.5)*vec2(1.,1.56);float r=length(p);vec3 c=vec3(.015,.07,.09);float a=atan(p.y,p.x),q=fract(a/6.2832-t*.45);c+=vec3(.1,.8,.9)*step(r,.40)*pow(q,5.)*.55;for(int i=1;i<4;i++)c+=vec3(.15,.75,.85)*smoothstep(.007,.0,abs(r-float(i)*.13))*.55;c+=vec3(.15,.75,.85)*smoothstep(.004,0.,min(abs(p.x),abs(p.y)))*step(r,.40)*.3;vec2 b=vec2(sin(t*.7)*.2,cos(t*.9)*.18);c+=vec3(.7,1.,.5)*smoothstep(.030,.006,length(p-b));float y=step(u.y,.07)*step(.03,u.y)*step(.08,u.x)*step(u.x,.08+.84*k);c+=vec3(.5,1.,.7)*y;gl_FragColor=vec4(c*1.25,1.);}'}),[0,0,.0075]);s.userData.dong=1;s.frustumCulled=false;g.add(s);g.s=s;g.userData.dong=1;g.visible=false;return g}
// ---- vị trí mắt trên đầu người thật (khi cưỡi, lái xe, đứng ván)
function gnDauThat(o){const N=NG,B=N.B,i=N.id('Head'),p=N.hd.piv[i],b=i*12,X=p[0]+.17,Y=p[1]+.17,Z=0;return o.set(B[b]*X+B[b+3]*Y+B[b+6]*Z+B[b+9],B[b+1]*X+B[b+4]*Y+B[b+7]*Z+B[b+10],B[b+2]*X+B[b+5]*Y+B[b+8]*Z+B[b+11]).multiplyScalar(k1g).applyQuaternion(N.g.quaternion).add(N.g.position).applyQuaternion(H.g.quaternion).add(H.g.position)}
// giấu đầu (và tay, khi đã có tay riêng) khỏi thân thật; bóng vẫn đủ
function gnGiau(on,tay){const N=NG;if(!N)return;if(GMN.bong){GMN.bong.visible=on;if(on){GMN.bong.skeleton.boneMatrices.set(N.sk.boneMatrices)}}N.M.castShadow=!on;for(const c of N.g.children)if(c!==N.M&&c!==GMN.bong&&c!==DAI.g&&c!==N.sung){if(on&&tay){if(c.visible){c.visible=false;c.userData.gn=1}}else if(c.userData.gn){c.visible=true;c.userData.gn=0}}if(!on)return;const O=N.sk.boneMatrices,id=N.id,co=id(tay?'Torso':'Chest'),p=N.hd.piv[id('Chest')],a=co*16,X=p[0]-(tay?.02:.12),Y=p[1]+(tay?.16:.12),q=gA.set(O[a]*X+O[a+4]*Y+O[a+12],O[a+1]*X+O[a+5]*Y+O[a+13],O[a+2]*X+O[a+6]*Y+O[a+14]);N.sung.visible=false;if(tay){const l=.20+.10*cl(cy.p)+.10*(GMN.chay||0)+.10*(cy.c||0);N.g.position.x-=l;GMN.bong.position.x=l/k1g}else GMN.bong.position.x=0;gnO(O,id('Head'),null,q);gnO(O,id('Neck'),null,q);if(tay)for(const i of GMN.lt||(GMN.lt=N.hd.bone.map((b,i)=>/^(Chest|Shoulder|UpperArm|LowerArm|Hand|Index|Middle|Ring|Pinky|Thumb)/.test(b)?i:-1).filter(i=>i>=0)))gnO(O,i,null,q)}
const gnLX=(o,k,v,c,d,dt)=>{o[v]+=(-c*o[k]-d*o[v])*dt;o[k]+=o[v]*dt};
// ---- máy quay
function gnCam(dt){const G=GMN,e=r=>1-Math.exp(-r*dt),P=pl.p,ngoi=!!(pl.mount||pl.car),van=!!pl.van,dg=ngoi||van,leo=!!SDg.leo,bo=pl.swim,v=hyp(pl.v.x,pl.v.z),ai=(tb.aim?1:0)*(pl.held||CCA?0:1),fx=-Math.sin(cy.y),fz=-Math.cos(cy.y),rx=-fz,rz=fx;cy.z=lp(cy.z||0,ai,e(13));G.qz=lp(G.qz||0,pl.scanning&&!ai?1:0,e(9));
 if(!dg&&!leo&&!pl.dead&&!ui)pl.a+=angD(pl.a,Math.atan2(fz,fx))*e(bo?9:22);
 // nhịp bước lấy từ quãng đường, tiếng chân rơi đúng lúc đầu hạ thấp nhất
 const st=pl.gnd&&!dg&&!bo?1:0,bn=mv.run?1.6:.95;if(pl.step<G.st0-.2)G.bc^=1;G.st0=pl.step;const ph=(G.bc+cl(pl.step/bn))*PI;G.ph=ph;const di=lp(G.di||0,st*cl(v/3.2),e(9)),ch=lp(G.chay||0,st&&mv.run&&v>6?1:0,e(7));G.di=di;G.chay=ch;const gi=1-cy.z*.82;
 // chạm đất: gối chùng xuống rồi bật lên
 if(pl.gnd&&G.roi<-2.5&&!dg&&!bo)G.bv-=Math.min(2.6,.35+(-G.roi)*.15);G.roi=pl.gnd?0:pl.v.y;if(!pl.gnd&&G.dat&&pl.v.y>4)G.bv-=.45;G.dat=pl.gnd;for(let i=0;i<2;i++)gnLX(G,'by','bv',150,17,Math.min(dt,.05)/2);G.by=cl(G.by,-.34,.10);
 let ex,ey,ez;const c=cuiOk()?1:0;cy.c=lp(cy.c||0,c,e(9));
 if(dg){gnDauThat(gB);if(!G.e||G.dg!==dg){if(ngoi&&!G.dg)cy.y=-(pl.mount?pl.mount.a:CAR.a)-PI/2;G.e=gB.clone().sub(P)}const k=pl.mount?e(9):e(26);gC.copy(gB).sub(P);G.e.x=lp(G.e.x,gC.x,e(30));G.e.z=lp(G.e.z,gC.z,e(30));G.e.y=lp(G.e.y,gC.y,k);ex=P.x+G.e.x+fx*.05;ey=P.y+G.e.y+.03;ez=P.z+G.e.z+fz*.05;G.yS=null}
 else{G.cq=lp(G.cq||0,c&&v<.4?1:0,e(8));const cao=lp(1.64,lp(1.04,.86,G.cq),cy.c);let y0=P.y;if(G.yS==null||Math.abs(G.yS-y0)>1.3||!pl.gnd)G.yS=y0;else G.yS=lp(G.yS,y0,e(15));y0=G.yS;const th=Math.sin(U.t.value*1.35)*.004*(1-di),nhun=(-Math.abs(Math.cos(ph))+.55)*(.026*di+.030*ch)*gi,lac=Math.sin(ph)*(.013*di+.012*ch)*gi,truoc=.09+.09*cl(cy.p)+.05*ch;ex=P.x+fx*truoc+rx*lac;ez=P.z+fz*truoc+rz*lac;ey=y0+cao+th+nhun+G.by*(bo?0:1)+(bo?-.02+Math.sin(U.t.value*1.7)*.03:0);if(camVat(ex,ey,ez)||hangI>=0&&GW.ceilAt(ex,ez)<ey+.1){ex=P.x+rx*lac*.3;ez=P.z+rz*lac*.3}G.e=null}
 G.dg=dg;if(!ngoi&&!(HAU&&HAU.trong))ey=Math.max(ey,hAt(ex,ez)+.34);if(hangI>=0)ey=Math.min(ey,GW.ceilAt(ex,ez)-.22);if(Math.abs(ey)<.10)ey=ey<0?-.10:.10;
 cam.position.set(ex,ey,ez);cy.cd=.95;shake*=Math.exp(-5*dt);
 // nghiêng đầu khi bước ngang, khi rẽ và theo nhịp chân; súng giật kéo nhẹ tầm mắt
 const ng=pl.v.x*rx+pl.v.z*rz,ro=lp(G.ro||0,cl(-ng*.0030,-.02,.02)*(dg?0:1)-(pl.mount?(pl.mount.tr||0)*.10:0)+(van?-(pl.vr||0)*.22:0),e(7));G.ro=ro;const sk=shake*.10;cam.rotation.order='YXZ';cam.rotation.set(-cy.p+(R()-.5)*sk+(Math.sin(ph*2)*.0016*di+Math.sin(ph*2+.4)*.0040*ch)*gi+G.gp*.10+cl(G.bv*.012,-.05,.05),cy.y+(R()-.5)*sk+Math.sin(ph)*.0022*ch*gi,(R()-.5)*sk*.4+ro+Math.sin(ph)*(.0022*di+.0045*ch)*gi);
 const F0=innerWidth<innerHeight?74:68,f=lp(lp(F0,44,cy.z),52,G.qz)+(pl.car?cl(hyp(CAR.vx,CAR.vz)*.4,0,12):van?cl(v*.4,0,12):pl.mount?((pl.mount.bay||pl.mount.s.hab==='khi')?hbxV*12:cl(pl.mount.sp*.35,0,7)):ch*7)*(1-cy.z);if(Math.abs(cam.fov-f)>.04){cam.fov=lp(cam.fov,f,e(10))}if(cam.near!==.085)cam.near=.085;cam.updateProjectionMatrix();cam.updateMatrixWorld();cam.matrixWorldInverse.copy(cam.matrixWorld).invert();U.cam.value.copy(cam.position);U.pl.value.copy(P);
 if(pl.car){const a=CAR.a;lamp.position.set(CAR.x+Math.cos(a)*1.9,CAR.y+1.2,CAR.z+Math.sin(a)*1.9);lamp.target.position.set(CAR.x+Math.cos(a)*16,CAR.y-.6,CAR.z+Math.sin(a)*16);lamp.distance=80;lamp.intensity*=3.2}else{const q=Math.cos(cy.p);lamp.distance=48;lamp.position.set(ex-rx*.25+fx*.15,ey+.25,ez-rz*.25+fz*.15);lamp.target.position.set(ex+fx*12*q,ey-Math.sin(cy.p)*12-.6,ez+fz*12*q);lamp.intensity*=.72*(1-.6*Math.min(1,U.fire.value.w*sm(14,4,hyp(U.fire.value.x-P.x,U.fire.value.z-P.z))))}
 gnGiau(true,!dg);gnVe(dt,{dg,leo,bo,v,ai,ph,di,ch,ngoi,van})}
// ---- bộ tư thế của hai tay
const gnH=()=>({p:gv(),f:gv(),k:gv(),c:0,ci:0,ct:0,ex:.55}),gnR1=gnH(),gnL1=gnH(),gnT1=gnH();
const gnD=(h,p,f,k,c,ci=c,ct=c,ex=.55)=>{h.p.set(...p);h.f.set(...f);h.k.set(...k);h.c=c;h.ci=ci;h.ct=ct;h.ex=ex;return h},gnTron=(a,b,w)=>{if(w<=0)return;a.p.lerp(b.p,w);a.f.lerp(b.f,w).normalize();a.k.lerp(b.k,w).normalize();a.c=lp(a.c,b.c,w);a.ci=lp(a.ci,b.ci,w);a.ct=lp(a.ct,b.ct,w);a.ex=lp(a.ex,b.ex,w)};
const gnG=new THREE.Matrix4(),gnGQ=new THREE.Quaternion(),gnGE=new THREE.Euler(),gnGP=gv(),gnMau=['#5af0ff','#a8ff5a','#ffa04a'];
function gnCo(f,h,q){f.set(...h).applyQuaternion(q);return f}
function gnVe(dt,o){const G=GMN,g=G.g,W=G.W,e=r=>1-Math.exp(-r*dt),t=U.t.value,ez=(k,v,r=9)=>W[k]=lp(W[k]||0,v,e(r)),S=G.sung,{di,ch,ph}=o,X=pl;
 const hien=!(OG.on&&OG.k>1.05);g.visible=hien;if(!hien)return;g.position.copy(cam.position);g.quaternion.copy(cam.quaternion).multiply(gQ.setFromAxisAngle(gA.set(0,1,0),PI/2));g.scale.setScalar(gnS);
 // tay trễ theo cú xoay
 const dy=G.y0==null?0:angD(G.y0,cy.y),dp=G.p0==null?0:cy.p-G.p0;G.y0=cy.y;G.p0=cy.p;const h2=Math.min(dt,.05)/2;G.yv+=cl(dy,-.2,.2)*5.2;G.pv+=cl(dp,-.2,.2)*5.2;for(let i=0;i<2;i++){gnLX(G,'yq','yv',130,18,h2);gnLX(G,'pq','pv',130,18,h2);gnLX(G,'gx','gv',260,24,h2);gnLX(G,'gp','gpv',210,20,h2)}G.yq=cl(G.yq,-.13,.13);G.pq=cl(G.pq,-.11,.11);
 // bắn: bật lùi, hất nòng, loé
 if(fire.u!==G.fu){G.fu=fire.u;if(X.am!==9){const m=X.am===2?2.4:X.am===1?1.25:1;G.gv-=1.35*m*(1-cy.z*.35);G.gpv+=2.1*m*(1-cy.z*.55);G.gr=rr2(-1,1)*.03*m;G.hx=1;S.lua.material.uniforms.r.value=R()*6;G.ng=22;G.doi=Math.min(G.doi,.3);if(G.s<.6)G.s=.75}}G.hx=Math.max(0,G.hx-dt*16);G.gr=lp(G.gr,0,e(11));
 const ban=tb.aim||tb.fire||X.aim>0;if(ban)G.ng=Math.max(G.ng,20);G.ng-=dt;const batan=o.bo||o.leo||X.held||X.scanning||CCA||o.van&&!ban||o.ngoi&&!ban||G.an>0||G.nem>0||X.grab>0&&!ban||HAU&&HAU.trong&&!ban;
 if(ban)G.nghi=0;else G.nghi=(G.nghi||0)+dt;if(!batan&&!o.dg)G.ng=Math.max(G.ng,1);if((X.am||0)!==G.am){G.am=X.am||0;G.doi=.95;G.ng=22}G.s=lp(G.s,(G.ng>0||G.doi>0)&&!batan?1:0,e(ban?20:11));if(G.s>.999)G.s=1;if(G.s<.002)G.s=0;const s=G.s,z=cy.z*s;
 if(G.doi>0)G.doi-=dt;const dd=G.doi>0?1-G.doi/.95:1,doi=G.doi>0?Math.sin(cl(dd/.18)*PI/2)*(1-sm(.80,1,dd)):0,thay=dd<.42?sm(.16,.40,dd):1-sm(.46,.72,dd);{const c=gnMau[dd<.42&&G.doi>0?G.am0||0:G.am];if(dd>=.42)G.am0=G.am;if(G.mc!==c){G.mc=c;S.sg.color.set(c);S.lua.material.uniforms.c.value.set(c)}}
 // vật chắn trước mặt: thu súng lại, không để nòng xuyên tường
 let gan=0;{const d=gB.set(0,0,-1).applyQuaternion(cam.quaternion),c=cam.position;for(const k of[.35,.55,.75,.92]){const x=c.x+d.x*k,y=c.y+d.y*k-.05,q=c.z+d.z*k;if(camVat(x,y,q)||camTau(x,y,q)||y<hAt(x,q)&&hangI<0){gan=cl((1.0-k)/.62);break}}}const wt=ez('tuong',gan,14),nh=ez('nhay',!X.gnd&&!o.bo&&!o.dg?1:0,7),chS=ch*(1-z)*(1-doi),lx=Math.sin(ph),ly=-Math.abs(Math.cos(ph))+.5;
 // ---- súng
 const bx=lx*(.015*di+.030*chS)*(1-z*.9),by=ly*(.014*di+.026*chS)*(1-z*.9)+Math.sin(t*1.35)*.0022*(1-z*.6)+cl(-G.by*.20,-.02,.05)-nh*cl(X.v.y*.006,-.05,.05);
 let gx=lp(.405,.235,z),gy=lp(-.138,-S.ng,z),gz=lp(lp(.050,.108,cl((cam.aspect-.45)/.9)),0,z);gx+=G.gx*.9-wt*.13;gy+=by-G.pq*.16*(1-z*.7)-wt*.05;gz+=bx+G.yq*.24*(1-z*.75);
 let rz=G.gp*.55-G.pq*.75*(1-z*.6)+wt*.62-chS*.10,ry=.055*(1-z)+G.yq*.9*(1-z*.7),rx=G.gr+G.yq*.5*(1-z)+lx*.035*di*(1-z)-.20*(1-z);
 // chạy: súng chéo trước ngực, đưa qua lại theo vai
 gx=lp(gx,.36,chS);gy=lp(gy,-.165+by,chS);gz=lp(gz,.055+lx*.045,chS);ry+=chS*(.95+lx*.10);rz+=chS*(.30+ly*.06);rx+=chS*(.22);
 // đổi đạn: nghiêng súng, tay trái thay pin
 gx-=doi*.03;gy+=doi*.035;gz-=doi*.02;rx-=doi*.62;rz+=doi*.30;ry+=doi*.16;
 // thôi bắn vài giây thì hạ súng, vẫn thấy đủ hai tay; ngồi thì súng kéo sát vào vai
 const quy=G.quy=lp(G.quy||0,!o.dg&&!o.bo&&!o.leo&&cuiOk()&&o.v<.4?1:0,e(8)),ngoi=cuiOk()&&!o.dg?1:0;{const h=ez('ha',G.nghi>3.2&&doi<.05&&ch<.2&&z<.05?1:0,3.4);gx-=h*.015;gy-=h*.030;gz-=h*.012;rz-=h*.10;ry+=h*.34;rx-=h*.16;const c=ez('ngoi1',ngoi,8)*(1-z);gy+=c*.012;gz-=c*.018;rx-=c*.10;ry+=c*.05;
  // nhảy: súng nảy lên khi bật, chúc xuống rồi dồn lại khi chạm đất
  const b=cl(X.v.y/8,-1,1)*nh*(1-z);rz+=b*.16;gy-=b*.018;rx+=nh*(1-z)*.07;gy+=cl(G.by,-.3,.1)*.22*(1-z*.6);rz+=cl(G.by,-.3,.1)*.9*(1-z*.7);
  // bước ngang: nghiêng theo
  const sg=ez('ngang',cl((X.v.x*-Math.cos(cy.y)*-1-X.v.z*Math.sin(cy.y))/6,-1,1),7)*(1-z*.7);rx+=sg*.10;gz-=sg*.010}
 // rút ra, cất đi
 const cat=1-s;gy-=cat*.34;gx-=cat*.05;rz-=cat*.85;ry-=cat*.25;
 const q=gnGQ.setFromEuler(gnGE.set(rx,ry,rz,'YZX')),p=gnGP.set(gx,gy,gz);S.g.visible=s>.02;S.g.position.copy(p);S.g.quaternion.copy(q);S.pin.position.set(.071,-.058-thay*.0-(G.doi>0?thay*.17:0),0);S.pin.visible=!(G.doi>0&&dd>.36&&dd<.48);S.ch.material.opacity=lp(0,.95,cl(z*1.6-.6));S.lua.visible=G.hx>.02;S.lua.material.uniforms.k.value=G.hx*(1-z*.55);S.lua.scale.setScalar((G.am===2?2:1)*(1.1-G.hx*.3));
 const T=(x,y,k,out)=>out.set(x,y,k).applyQuaternion(q).add(p);
 // ---- tay không: buông, vung khi chạy
 const R1=gnR1,L1=gnL1,Q=gnT1,vg=di*(1-ch),r2=(h,m)=>{const s=m*lx,z=m;gnD(h,[lp(.20+.05*s*vg,.27+.13*s,ch),lp(-.47+.03*Math.max(0,s)*vg,-.262+.075*s+.02*ly,ch),z*lp(.235,.150-.035*s,ch)],[lp(.45,.62,ch),lp(-.88,.66+.2*s,ch),z*lp(-.05,-.42,ch)],[lp(.86,-.55,ch),lp(.45,.72,ch),z*lp(-.30,-.35,ch)],lp(.38,.92,ch),lp(.32,.9,ch),lp(.3,.7,ch),lp(.5,.8,ch))};r2(R1,1);r2(L1,-1);
 if(nh>.01){const u=cl(-X.v.y*.05,-.3,.6);gnTron(R1,gnD(Q,[.34,-.30+u*.12,.27],[.80,.30,.35],[-.30,.75,-.55],.30),nh*(1-ch*.4));gnTron(L1,gnD(Q,[.36,-.28+u*.12,-.27],[.80,.30,-.35],[-.30,.75,.55],.30),nh*(1-ch*.4))}
 // bơi: vươn, quạt, thu
 const wb=ez('boi',o.bo?1:0,7);if(wb>.01){G.pb=(G.pb||0)+dt*(o.v>1?.62+o.v*.05:.42);const u=G.pb%1,m=o.v>1?1:.55,a=u<.34?sm(0,.34,u):1,b=u<.34?0:u<.74?sm(.34,.74,u):1-sm(.74,1,u),x=lp(.20,.52,a*(1-b*.55)),y=-.17-.10*b*m+.05*a,zz=.07+.36*b*m;for(const[h,s]of[[R1,1],[L1,-1]])gnTron(h,gnD(Q,[x,y,s*zz],[.95-.35*b,.10-.25*b,s*(.05+.55*b)],[.10,lp(-.1,.45,b),-s*.95],.10,.06,.05,.9),wb)}
 // leo dây: hai tay thay phiên nắm
 const wl=ez('leo',o.leo?1:0,9);if(wl>.01){const u=(SDg.leo&&SDg.leo.w||0)*2.6;for(const[h,s]of[[R1,1],[L1,-1]]){const k=Math.sin(u+(s>0?0:PI));gnTron(h,gnD(Q,[.30+.05*Math.max(0,Math.cos(u+(s>0?0:PI))),.02+.17*k,s*.035],[.35,.55,-s*.75],[-.25,.80,s*.10],.95,.95,.7),wl)}}
 // khiêng đá: hai tay đỡ dưới
 const wk=ez('khieng',X.held?1:0,8);if(wk>.01)for(const[h,s]of[[R1,1],[L1,-1]])gnTron(h,gnD(Q,[.36,-.33+by,s*.21],[.90,.35,-s*.25],[-.1,.15,s*.98],.28,.25,.1),wk);
 // cầm dây cương, tay lái, giữ thăng bằng: dùng tay thật của thân nên cất bộ tay này
 const wn=ez('ngoi',o.dg&&s<.05?1:0,12);
 // súng: hai bàn tay ôm báng và tay cầm trước
 if(s>.02){const k=cl(s*1.5);T(-.142,-.052,.018,Q.p);gnCo(Q.f,[.93,-.20,-.16],q);gnCo(Q.k,[.18,.97,.10],q);Q.c=.80;Q.ci=G.hx>.1||tb.fire?.62:.42;Q.ct=.55;Q.ex=lp(.62,.85,z);gnTron(R1,Q,k);
  const kt=G.doi>0?1-sm(.02,.14,dd)*(1-sm(.74,.92,dd)):1,f=k*kt;T(.088,-.078,-.030,Q.p);gnCo(Q.f,[.86,.06,.42],q);gnCo(Q.k,[-.10,.98,-.10],q);Q.c=.82;Q.ci=.80;Q.ct=.45;Q.ex=.45;gnTron(L1,Q,f);
  if(G.doi>0&&f<1){T(.018,-.135-thay*.17,-.040,Q.p);gnCo(Q.f,[.62,.62,.48],q);gnCo(Q.k,[-.70,.68,-.10],q);Q.c=.62;Q.ci=.58;Q.ct=.4;gnTron(L1,Q,k*(1-kt))}}
 // ngồi: tay trái chống xuống đất, tay phải giữ súng
 const wq0=quy*(G.doi>0?0:1)*(X.scanning||X.held||CCA?0:1);if(wq0>.01){const iq=gQ4.copy(g.quaternion).invert(),fx=-Math.sin(cy.y),fz=-Math.cos(cy.y),y0=san(X.p.x,X.p.z,X.p.y+.4);Q.p.set(X.p.x+fx*.40+fz*.34-cam.position.x,y0+.07-cam.position.y,X.p.z+fz*.40-fx*.34-cam.position.z).applyQuaternion(iq);Q.f.set(fx*.92+fz*.38,-.12,fz*.92-fx*.38).applyQuaternion(iq);Q.k.set(-fz*.8+fx*.3,.1,fx*.8+fz*.3).applyQuaternion(iq);Q.c=.10;Q.ci=.05;Q.ct=.06;Q.ex=.8;gnTron(L1,Q,wq0)}
 // máy quét ở tay trái
 const wq=ez('quet',X.scanning&&!o.dg?1:0,10);G.may.visible=wq>.05;if(wq>.01){const y=-.128-.30*(1-wq)+by*.6;gnTron(L1,gnD(Q,[.330,y-.105,-.128],[.20,.95,.10],[-.12,.05,-1],.52,.48,.35,.3),wq);G.may.position.set(.356,y,-.110+bx*.4);G.may.rotation.set(0,-PI/2+.30,0);G.may.rotateX(-.22);G.may.s.material.uniforms.k.value=scE?cl(scT/1.2):0;gnTron(R1,gnD(Q,[.31,-.30+by,.17],[.80,.45,-.30],[-.40,.82,-.2],.35,.05,.3),wq*.8)}
 // nhặt, hái, đào: vươn tay phải ra trước rồi thu về
 if(X.grab>0&&!(G.gb0>0)||X.grab>G.gb0+.05)G.gbT=X.grab;G.gb0=X.grab>0?X.grab:0;const ng=X.grab>0?Math.sin((1-X.grab/(G.gbT||.4))*PI):0,wg=ez('vo',ng,34);if(wg>.01&&!ban)gnTron(R1,gnD(Q,[.30+.24*wg,-.36+.17*wg,.13-.07*wg],[.92,-.10-.25*wg,-.22],[.15,.45,-.85],.12+.65*sm(.45,1,1-X.grab/(G.gbT||.4)),.10+.6*sm(.45,1,1-X.grab/(G.gbT||.4)),.25),cl(wg*1.6));
 // ném: vung ra sau vai rồi bật tới
 if(G.nem>0){G.nem-=dt;const u=1-cl(G.nem/.5),a=sm(0,.30,u),b=sm(.30,.52,u),w=sm(0,.12,u)*(1-sm(.72,1,u));gnTron(R1,gnD(Q,[lp(.10-.0*a,.52,b),lp(-.02,-.06,b)-.2*sm(.55,1,u),lp(.33,.04,b)],[lp(-.35,.95,b),lp(.92,.05,b),lp(.1,-.25,b)],[lp(-.6,.1,b),lp(-.1,.75,b),-.65],lp(.85,.15,b)),w)}
 // ăn: đưa lên miệng hai nhịp
 G.qua.visible=false;if(G.an>0){G.an-=dt;const u=1-cl(G.an/1.1),w=sm(0,.18,u)*(1-sm(.80,1,u)),c=.5-.5*Math.cos(u*TAU*2);gnTron(R1,gnD(Q,[lp(.32,.265,c),lp(-.27,-.150,c),lp(.13,.055,c)],[.05,.70,-.70],[-.92,.30,-.05],.62,.60,.5,.9),w);if(u>.1&&u<.78){G.qua.visible=true;G.qua.position.copy(R1.p).addScaledVector(R1.f,.085).addScaledVector(gA.copy(R1.k).cross(R1.f),.035);G.qua.scale.setScalar(u<.45?1:.72)}}
 // câu cá: tay phải nắm cần, tay trái quay dây
 const wc=ez('cau',CCA?1:0,9);if(wc>.01){const ke=CCA&&CCA.ph==='keo'?1:0,rg=ke?Math.sin(t*(CCA.vg?17:8))*.012:0,nm=CCA&&CCA.ph==='nem'?cl(CCA.t/.35):1;gnTron(R1,gnD(Q,[.36,lp(.10,-.20+.05*ke,nm)+rg,.13],[.80,.42,-.25],[-.42,.86,-.1],.9,.85,.6),wc);const a=ke&&!(CCA&&CCA.vg)?t*13:0;gnTron(L1,gnD(Q,[.34+Math.cos(a)*.03,-.215+Math.sin(a)*.03+rg,.02],[.72,.30,.62],[-.35,.93,.05],.75,.7,.5),wc)}
 G.M.visible=wn<.6;if(G.M.visible){if(wn>.01){R1.p.y-=wn*.35;L1.p.y-=wn*.35}const l=G.yq*.10*(1-s);R1.p.z+=l;L1.p.z+=l;gnDatTay('R',R1);gnDatTay('L',L1);G.M.skeleton.boneTexture.needsUpdate=true}
 if(CCA&&!o.dg){gA.copy(R1.p).addScaledVector(R1.f,.07).applyQuaternion(g.quaternion).add(cam.position).sub(X.p);CCA.tay=[gA.x,gA.y,gA.z]}
 if(o.dg)gnGiau2(s>.05)}
// lúc ngồi trên lưng thú hay xe mà rút súng thì tay thật nhường chỗ
function gnGiau2(on){if(!on)return;const N=NG,O=N.sk.boneMatrices,i0=N.id('Chest'),p=N.hd.piv[i0],a=i0*16,q=gA.set(O[a]*p[0]+O[a+4]*p[1]+O[a+12],O[a+1]*p[0]+O[a+5]*p[1]+O[a+13],O[a+2]*p[0]+O[a+6]*p[1]+O[a+14]);for(const i of(GMN.lt||[]))if(!/^Chest/.test(N.hd.bone[i]))gnO(O,i,null,q)}
function gnMuz(){const o=gA.set(.385,.002,0);GMN.g.updateMatrixWorld(true);GMN.sung.g.localToWorld(o);return VV(o.x,o.y,o.z).sub(cam.position).divideScalar(gnS).add(cam.position)}
// mỗi khung: vào hay ra góc nhìn thứ nhất
function gnBuoc(dt){if(NG&&sv.gn===1)gnTay();const on=gn1()&&!(OG.on&&OG.k>1.05);if(on){GMN.k=1;return true}if(GMN.k){GMN.k=0;GMN.e=null;GMN.yS=null;if(GMN.g)GMN.g.visible=false;gnGiau(false);if(!OG.on)cam.near=.16;cam.updateProjectionMatrix();cy.cd=.95}return false}
addEventListener('keydown',e=>{if(!started||e.repeat||/^(INPUT|TEXTAREA)$/.test(e.target.tagName)||pl.dead||ui)return;if(e.code==='Digit0'||e.code==='Numpad0'){e.preventDefault();gnDoi()}},true);
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-gn]');if(b){const v=+b.dataset.gn;if(started)gnDoi(v);else{sv.gn=v;gnNut();save()}}});
gnNut();
