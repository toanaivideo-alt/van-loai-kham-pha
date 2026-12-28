import sys,os;sys.path.insert(0,'/home/claude/game')
from choi import *
def f(pg):
    J=pg.evaluate;K=[]
    J("document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.sv.T=.40;G.setWx('quang',9999);G.pl.bat=1e9;document.getElementById('hud').style.display='none';tick(3);G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.1,-120);G.nearby();tick(10);G.gnDoi(1);tick(30)");pg.wait_for_timeout(2500)
    def s(n,js,t=20,p=.05):
        J("()=>{for(const k in G.K)G.K[k]=0;G.tb.aim=G.tb.fire=0;G.pl.cui=0}");J("p=>{G.cy.p=p}",p);J(js);J("n=>tick(n,.025)",t);shot(pg,f'/tmp/p/f{n}.png');K.append(f'/tmp/p/f{n}.png')
    s(0,"1",30);s(1,"G.GMN.nghi=9",50);s(2,"G.K.KeyW=1",32);s(3,"G.K.KeyW=1;G.K.ShiftLeft=1",47)
    s(4,"G.tb.aim=1");s(5,"G.tb.fire=1",9);s(6,"G.pl.cui=1",50);s(7,"G.pl.cui=1",40,.75);s(8,"G.pl.cui=1;G.tb.aim=1",40)
    s(9,"G.K.Space=1;tick(3,.025);G.K.Space=0",9);s(10,"1",9);s(11,"G.pl.am=1;G.sv.inv.tme=9",18)
    ghep(K,'/tmp/p/r.jpg',3,620)
run(f,960,540)
