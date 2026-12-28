import sys;sys.path.insert(0,'/home/claude/game')
from choi import *
def f(pg):
    J=pg.evaluate
    J("document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.sv.T=.42;G.setWx('quang',9999);G.pl.bat=1e9;tick(3);G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.2,-120);G.nearby();tick(20);G.hud(.12);G.aimHud();G.veNhiem();G.miniMap()");pg.wait_for_timeout(500);J("tick(3);G.miniMap()")
    print(J("[document.documentElement.className,!!document.querySelector('.dtb'),document.getElementById('mn').innerText,document.getElementById('to').parentNode.id]"));shot(pg,'/tmp/p/r.jpg' if 0 else '/tmp/p/z.png')
    x=J("[G.pl.p.x,G.pl.p.z]");pg.keyboard.down('w');J("tick(40)");pg.keyboard.up('w');print(x,J("[G.pl.p.x,G.pl.p.z]"))
    ghep(['/tmp/p/z.png'],'/tmp/p/r.jpg',1,1280)
run(f,1280,720)
