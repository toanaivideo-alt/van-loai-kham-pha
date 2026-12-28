import sys;sys.path.insert(0,'/home/claude/game')
from choi import *
def f(pg):
    pg.evaluate("document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.sv.T=.42;G.pl.bat=1e9;tick(3);G.cy.y=.7;tick(5);G.open('map')");pg.wait_for_timeout(500);pg.screenshot(path='/tmp/p/m0.png')
    pg.set_viewport_size({'width':844,'height':390});pg.evaluate("G.open(null);G.open('map')");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/p/m1.png')
    a=Image.open('/tmp/p/m0.png').convert('RGB');b=Image.open('/tmp/p/m1.png').convert('RGB');o=Image.new('RGB',(1280,1110));o.paste(a,(0,0));o.paste(b,(0,720));o.save('/tmp/p/r.jpg')
run(f,1280,720)
