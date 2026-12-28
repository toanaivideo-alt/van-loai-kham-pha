import sys,os;sys.path.insert(0,'/home/claude/game')
from choi import *
T=os.environ.get('T','1')=='1'
def f(pg):
    J=pg.evaluate;K=[]
    J("G.DT&&(G.DT.doc=1);document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.sv.T=.42;G.setWx('quang',9999);G.pl.bat=1e9;tick(3)")
    J("()=>{G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.2,-120);G.nearby();tick(20)}")
    for i,k in enumerate(['r_vanlong','ck_voi']):
        J("k=>{const m=G.pl.mount;m&&G.goiThu(m.s.id);tick(60);G.sv.thu[k]=1;G.sv.thuX[k]=45*81;G.goiThu(k);tick(200)}",k)
        J("()=>{G.nearby();tick(30);G.hud(.12);G.aimHud();G.veNhiem()}");pg.wait_for_timeout(2000);J("tick(10)")
        print(k,J("[G.cy.d,G.cy.p,G.pl.mount&&G.pl.mount.s.g,G.cam.position.distanceTo(G.pl.p)]"))
        shot(pg,f'/tmp/p/z{i}.png');K.append(f'/tmp/p/z{i}.png')
    ghep(K,'/tmp/p/r.jpg',2,844)
if T: run(f,844,390,has_touch=True,is_mobile=True,device_scale_factor=2)
else: run(f,1280,720)
