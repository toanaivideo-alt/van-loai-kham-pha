import sys,os;sys.path.insert(0,'/home/claude/game')
from choi import *
A,Bb=map(int,os.environ.get('R','0,14').split(','))
def f(pg):
    J=pg.evaluate;K=[]
    J("document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.sv.T=.40;G.setWx('quang',9999);G.pl.bat=1e9;G.sv.gn=3;document.getElementById('hud').style.display='none';tick(3)")
    J("""()=>{window.xem=(go,ds)=>{const p=G.pl.p,a=G.pl.a+go,c=G.cam;c.fov=34;c.near=.1;c.position.set(p.x+Math.cos(a)*ds,p.y+1.5,p.z+Math.sin(a)*ds);c.lookAt(p.x,p.y+.98,p.z);c.updateProjectionMatrix();c.updateMatrixWorld();paint()};G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.1,-120);G.cy.y=.6;G.nearby();tick(20)}""")
    for n in (eval(os.environ['LS']) if 'LS' in os.environ else range(A,Bb)):
        J("n=>{G.sv.ng=n;window.N0=G.NG_();G.taiNguoi()}",n)
        try: pg.wait_for_function("G.NG_()!==window.N0",polling=150,timeout=9000)
        except Exception: print('không tải',n);continue
        J("G.pl.held=null;tick(6);G.DH_&&0;tick(40,.025)")
        J("()=>{window.__l=1;tick(30,.025)}")
        for i,g in enumerate((2.5,-.5)):
            J("g=>xem(g,3.3)",g);pg.screenshot(path=f'/tmp/p/n_{n}{i}.png');K.append(f'/tmp/p/n_{n}{i}.png')
    ghep(K,'/tmp/p/r.jpg',4 if len(K)<9 else 8,460 if len(K)<9 else 230)
run(f,400,500)
