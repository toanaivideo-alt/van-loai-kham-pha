import sys;sys.path.insert(0,'/home/claude/game')
from choi import *
def f(pg):
    J=pg.evaluate
    J("G.DT.doc=1;document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.sv.T=.42;G.setWx('quang',9999);G.pl.bat=1e9;tick(3);G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.2,-120);G.nearby();tick(30);G.hud(.12);G.aimHud();G.veNhiem()");pg.wait_for_timeout(3000);J("tick(6);G.miniMap()")
    print(J("[document.querySelector('canvas').width,document.querySelector('canvas').height,innerWidth,innerHeight,devicePixelRatio]"))
    shot(pg,'/tmp/p/q.png')
run(f,844,390,has_touch=True,is_mobile=True,device_scale_factor=3)
