import sys,os;sys.path.insert(0,'/home/claude/game')
from choi import *
T=os.environ.get('T')=='1'
W,H=(844,390) if T else (1920,890)
CK="""()=>{const p=document.querySelector('.pn.on');if(!p)return 'KHÔNG MỞ';const L=[...p.querySelectorAll('button,label,input,select,textarea,h2,h3,p')].filter(e=>{const r=e.getBoundingClientRect();if(r.width<2||r.height<2)return 0;let q=e;while(q&&q!==p){const s=getComputedStyle(q);if(s.display==='none'||s.visibility==='hidden'||+s.opacity<.05)return 0;q=q.parentElement}return !e.closest('#mo,#bd,svg')});const o=[];for(const e of L){const r=e.getBoundingClientRect();if(/BUTTON|LABEL/.test(e.tagName)&&r.height>150)o.push('CAO '+(e.id||e.className||e.textContent.slice(0,18))+' '+Math.round(r.height))}for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j];if(a.contains(b)||b.contains(a)||a.matches('.x')||b.matches('.x'))continue;const x=a.getBoundingClientRect(),y=b.getBoundingClientRect(),w=Math.min(x.right,y.right)-Math.max(x.left,y.left),h=Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top);if(w>4&&h>4)o.push((a.id||a.className||a.tagName)+':'+a.textContent.slice(0,14)+' × '+(b.id||b.className||b.tagName)+':'+b.textContent.slice(0,14)+' '+Math.round(w)+'x'+Math.round(h))}return o.slice(0,6).join('; ')||'sạch'}"""
def f(pg):
    J=pg.evaluate;K=[]
    if T:J("G.DT.doc=1")
    J("document.getElementById('go').onclick();tick(3);G.sv.nhan=1;tick(3);G.sv.inv={q3:3,q5:2,da:5}");pg.wait_for_timeout(1200)
    for q in (os.environ.get('Q') or 'help,map,bag,book,thu,nv,ban,xay').split(','):
        try:J("q=>{G.open(null);G.open(q)}",q)
        except Exception as e:print(q,'lỗi',str(e)[:90]);continue
        pg.wait_for_timeout(450);r=J(CK);print(q,'|',r)
        if r!='KHÔNG MỞ':pg.screenshot(path=f'/tmp/p/k_{q}.png');K.append(f'/tmp/p/k_{q}.png')
        if q=='help':
            J("document.getElementById('mlC').scrollIntoView({block:'center'})");pg.wait_for_timeout(200);pg.screenshot(path='/tmp/p/k_h2.png');K.append('/tmp/p/k_h2.png')
    ghep(K,'/tmp/p/r.jpg',2,900)
run(f,W,H,**(dict(has_touch=True,is_mobile=True,device_scale_factor=2) if T else {}))
