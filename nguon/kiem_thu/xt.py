import sys;sys.path.insert(0,'/home/claude/game')
from choi import *
# đi hết các trạng thái ở cả hai góc nhìn, tìm số hỏng và đo thời gian bước
def f(pg):
    J=pg.evaluate
    J("document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.sv.T=.42;G.setWx('quang',9999);G.pl.bat=1e9;tick(3);G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.1,-120);G.nearby();tick(20)")
    J("""()=>{window.kt=n=>{const N=G.NG_(),B=N.B;for(const v of B)if(!isFinite(v))return n+' XƯƠNG HỎNG';const p=N.sung.position;if(!isFinite(p.x+p.y+p.z))return n+' SÚNG HỎNG';if(N.vai)for(const v of N.vai.P)if(!isFinite(v))return n+' VẢI HỎNG';return ''}}""")
    for ng in (0,8,3):
        J("n=>{window.N0=G.NG_();G.sv.ng=n;G.taiNguoi()}",ng)
        if ng: pg.wait_for_function("G.NG_()!==window.N0",polling=200,timeout=9000)
        for gn in (3,1):
            r=J("""(gn)=>{const o=[];G.gnDoi(gn);const K=G.K,ra=(n,f,t=25)=>{for(const k in K)K[k]=0;G.tb.aim=G.tb.fire=G.tb.scan=0;G.pl.cui=0;try{f()}catch(e){o.push(n+' '+e.message)}for(let i=0;i<t;i++){G.pl.hp=100;G.step(.033)}o.push(kt(n))};
            ra('đứng',()=>{});ra('chạy',()=>{K.KeyW=K.ShiftLeft=1});ra('ngắm lùi',()=>{K.KeyS=1;G.tb.aim=1});ra('ngồi bắn',()=>{G.pl.cui=1;G.tb.fire=1});ra('nhảy',()=>{K.Space=1},12);ra('rơi',()=>{},30);ra('quét',()=>{G.tb.scan=1});ra('ném',()=>{G.sv.inv.da=3;G.throwIt&&G.throwIt();G.GMN.nem=.5});ra('ăn',()=>{G.GMN.an=1.1});ra('đạn',()=>{G.pl.am=1;G.sv.inv.tme=5});
            ra('thú',()=>{G.sv.thu.nguanau=1;G.goiThu('nguanau')},90);ra('thú chạy bắn',()=>{K.KeyW=1;G.tb.fire=1},40);ra('xuống',()=>{const m=G.pl.mount;m&&G.goiThu('nguanau')},50);ra('ván',()=>{G.sv.van=1;G.goiVan()},50);ra('hết ván',()=>{G.goiVan()},30);ra('xe',()=>{const c=G.CAR;G.KVT.o=null;G.pl.p.set(c.x+2,c.y+.2,c.z);G.carIn()},30);ra('hết xe',()=>{G.carOut()},20);
            const t0=performance.now();ra('đo',()=>{},60);const dt=(performance.now()-t0)/60;G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.1,-120);return o.filter(Boolean).join('; ')+' | bước '+dt.toFixed(1)+' ms'}""",gn);print(ng,gn,r)
run(f,960,540)
