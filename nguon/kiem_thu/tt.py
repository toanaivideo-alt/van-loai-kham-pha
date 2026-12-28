import sys,json;sys.path.insert(0,'/home/claude/game')
from choi import *
def f(pg):
    J=pg.evaluate
    J("document.getElementById('go').onclick();tick(3);G.sv.nhan=1;tick(3)")
    print(J("Object.keys(G).join(' ')")[:3500])
    print(J("()=>{const S=G.S,o={};for(const s of S)o[s.w+(s.vua?' vua':'')]=(o[s.w+(s.vua?' vua':'')]||0)+1;return JSON.stringify([S.length,o])}"))
    J("G.open('nv')");print(J("document.querySelector('.pn.on').innerText.replace(/\\n+/g,' | ')")[:5200])
    J("G.open(null)");J("document.getElementById('nv').classList");print(J("document.getElementById('nv').innerText.replace(/\\n+/g,' | ')"))
    print(J("""()=>{const o=[];for(const b of [...document.querySelectorAll('#nv .tab button')].map((b,i)=>i)){const q=document.querySelectorAll('#nv .tab button')[b];if(!q)continue;const n=q.innerText;q.click();G.veNhiem();o.push(n+' => '+document.getElementById('nv').innerText.replace(/\\n+/g,' | ').slice(0,900))}return o.join('\\n')}"""))
    J("G.open('map')");print(J("document.querySelector('.pn.on').innerText.replace(/\\n+/g,' | ')")[:2500])
run(f,1400,800)
