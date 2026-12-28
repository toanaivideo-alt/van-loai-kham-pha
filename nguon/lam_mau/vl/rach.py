import sys,glob,json;from anh import *
JS='''async([p,n])=>{const T=await import('./node_modules/three/build/three.module.js');const ng=/^n(u|am)\\//.test(p);const g=await(ng?core_.loadNguoi(p):core_.load(p)),m=core_.spawn(g,{size:1,by:'max'});const ms=[];m.root.traverse(o=>{if(o.isSkinnedMesh)ms.push(o)});
let seed=5;const rd=()=>{seed=seed*16807%2147483647;return seed/2147483647};const E=[];const v=new T.Vector3(),w=new T.Vector3();
m.mixer.stopAllAction();m.root.updateMatrixWorld(true);
for(const o of ms){const ix=o.geometry.index.array,q=o.geometry.attributes.position,nt=ix.length/3,k=Math.min(nt,n);o.geometry.computeBoundingBox();const S=o.geometry.boundingBox.getSize(v).length();for(let i=0;i<k;i++){const t=k===nt?i:(rd()*nt|0);for(const[a,b]of[[0,1],[1,2]]){const i0=ix[t*3+a],i1=ix[t*3+b];v.fromBufferAttribute(q,i0);w.fromBufferAttribute(q,i1);const d=v.distanceTo(w);if(d>S*.004)E.push([o,i0,i1,d])}}}
const goc=new Map();const out={};let mx=0,ten='',bad=0;
const L=(e)=>{e[0].getVertexPosition(e[1],v);e[0].getVertexPosition(e[2],w);return v.distanceTo(w)};
for(const[k,a]of Object.entries(m.act)){m.mixer.stopAllAction();a.reset().play();m.mixer.setTime(0);let mk=0;for(const f of[.02,.3,.6,.95]){m.mixer.setTime(f*a.getClip().duration);m.root.updateMatrixWorld(true);for(const o of ms)o.skeleton.update();for(const e of E){const r=L(e)/e[3];if(!isFinite(r))bad++;if(r>mk)mk=r}}out[k]=+mk.toFixed(2);if(mk>mx){mx=mk;ten=k}}
return{n:Object.keys(m.act).length,mx,ten,bad,out,ten_dt:Object.keys(m.act)}}'''
def chay(b,L,n):
    H.B=b;R={}
    with sync_playwright() as p:
        br=p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);pg=br.new_page()
        pg.goto(f'http://127.0.0.1:{sv.server_address[1]}/xem.html?b={b}&w=64&h=64');pg.wait_for_function('window.xong',timeout=60000);pg.evaluate(f"async()=>{{window.core_=await import('./{b}/js/core.js')}}")
        for k in L:R[k]=pg.evaluate(JS,[k,n])
        br.close()
    return R
if __name__=='__main__':
    L=sys.argv[1:] or sorted(f[8:-4] for g in('thu','khunglong','khac','ca','nam','nu') for f in glob.glob(f'goc/glb/{g}/*.glb'));A_=chay('goc',L,1500);B_=chay('moi',L,1500);xau=[]
    for k in L:
        a,b=A_[k],B_[k];tl=max(b['out'][q]/max(a['out'][q],1.2) for q in b['out']);ok=a['ten_dt']==b['ten_dt'] and not b['bad'] and (b['mx']<3 or tl<1.6)
        print(k,'động tác',a['n'],b['n'],f"giãn lớn nhất gốc {a['mx']:.2f} mới {b['mx']:.2f} ({b['ten']}) tỉ lệ {tl:.2f}",'ĐẠT' if ok else '<<<')
        if not ok:xau.append(k)
    print('CẦN XEM:',xau)
