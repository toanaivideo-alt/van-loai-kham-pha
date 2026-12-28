import sys;sys.path.insert(0,'/home/claude/game')
from choi import *
def f(pg):
    J=pg.evaluate;K=[]
    J("document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.sv.T=.40;G.setWx('quang',9999);G.pl.bat=1e9;document.getElementById('hud').style.display='none';tick(3);G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.1,-120);G.nearby();tick(10)")
    r=J("""()=>{const C=G.CGN_();if(!C)return 'k';C.on=1;C.P=C.P||new Map();window.MK=(id,g,x,z,f,sp,e)=>({id,g,ten:'B'+id,xong:1,mau:'#fff',x,y:GW.hAt(x,z),z,tx:x,ty:GW.hAt(x,z),tz:z,vx:0,vy:0,vz:0,a:0,ta:0,f,sp,hp:100,mi:0,t:performance.now(),e,q:[]});let i=0;for(const[f,sp,g,e]of[[0,0,8,0],[1024,0,1,.1],[4|1024,0,5,0],[0,5,18,0],[2,5,3,0]]){const p=MK('p'+i,g,95+i*1.6,-122+i*.4,f,sp,e);if(f&2){p.y+=1;p.ty+=1;p.vy=3}C.P.set(p.id,p);i++}return Object.keys(G).filter(k=>/^cg/.test(k)).join()}""");print(r)
    J("()=>{for(const p of G.CGN_().P.values())G.cgTao&&G.cgTao(p)}");pg.wait_for_timeout(5000)
    J("()=>{for(let i=0;i<60;i++){for(const p of G.CGN_().P.values()){p.t=performance.now();p.x=p.tx;p.z=p.tz}G.step(.025)}}")
    print(J("[...G.CGN_().P.values()].map(p=>[!!p.N,p.N&&!!p.N.sung,p.d])"))
    print(J("""()=>{const p=[...G.CGN_().P.values()][1],s=p.N.sung;const o=[];s.traverse(m=>o.push([m.type,m.visible,m.layers.mask,m._nh||0,m.frustumCulled]));return JSON.stringify([s.visible,s.position.toArray(),s.scale.x,o.slice(0,8)])}"""))
    J("()=>{const c=G.cam;c.fov=40;c.position.set(98,GW.hAt(98,-121)+1.7,-115.5);c.lookAt(98,GW.hAt(98,-121)+.9,-121);c.updateProjectionMatrix();c.updateMatrixWorld();paint()}");pg.screenshot(path='/tmp/p/r.jpg',type='jpeg')
run(f,1200,600)
