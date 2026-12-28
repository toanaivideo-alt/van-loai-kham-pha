import sys,json;sys.path.insert(0,'/home/claude/game')
from choi import *
def f(pg):
    J=pg.evaluate
    J("document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.2,-120);tick(90);G.hud(.2);G.veNhiem();G.veNhiem()")
    print(J("()=>{const e=document.querySelectorAll('#nv [data-nvl]');return [...e].map(b=>b.dataset.nvl+'='+b.innerText).join(' ; ')}"))
    for k in J("()=>[...document.querySelectorAll('#nv [data-nvl]')].map(b=>b.dataset.nvl)"):
        print(k,'=>',J("k=>{G.sv.nvl=k;tick(40);G.hud(.2);G.veNhiem();return document.getElementById('nv').innerText.replace(/\\n+/g,' | ').slice(0,900)}",k))
run(f,1400,800)
