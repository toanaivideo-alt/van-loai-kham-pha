import sys;sys.path.insert(0,'/home/claude/game')
from choi import *
def f(pg):
    J=pg.evaluate;J("document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.sv.T=.40;G.setWx('quang',9999);G.pl.bat=1e9;tick(3)")
    J("()=>{for(const e of G.NEAR_())e.gone=1;for(const k of ['cua1','cua2','cua3','cua4'])G.AC1.B[k].tat=0;G.pl.p.set(G.AC1.x,G.AC1.y+.3,G.AC1.z-95);tick(6)}")
    # đi như thật: phím W, chạy, nhảy lung tung; sau mỗi khung kiểm tra thân có lọt vào khối nào không
    J("""()=>{window.do1=(ten,o,P,vung,giay)=>{const out={ten,lan:0,sauMax:0,ra:0,n:0,roi:0,vd:[]};const pl=G.pl,ls=[];for(const[x,z,y]of P)for(let h=0;h<5;h++){pl.p.set(o.x+x,o.y+y+.05,o.z+z);pl.v.set(0,0,0);G.KVT.o=null;tick(1);G.K.KeyW=1;G.K.ShiftLeft=h%2;let a=Math.random()*6.28;out.n++;for(let i=0;i<giay*20;i++){if(i%17===0)a+=(Math.random()-.5)*2.2;G.cy.y=a;G.K.Space=(h===2&&i%16<2)||(h===3&&i%30<2)?1:0;pl.en=100;pl.hp=100;tick(1,.05);ls.push([pl.p.x-o.x,pl.p.z-o.z,pl.p.y-o.y].map(q=>q.toFixed(2)).join('/'));const l=G.kvLan(pl.p.x,pl.p.z,.30,pl.p.y+.55,pl.p.y+1.62);if(l>.05){out.lan++;if(l>out.sauMax){out.ls=ls.slice(-5).join(' ');out.sauMax=+l.toFixed(2);out.vd=[(pl.p.x-o.x).toFixed(1),(pl.p.z-o.z).toFixed(1),(pl.p.y-o.y).toFixed(1)]}}if(vung&&!vung(pl.p.x-o.x,pl.p.z-o.z,pl.p.y-o.y)){out.ra++;out.vd.push('ra',(pl.p.x-o.x).toFixed(1),(pl.p.z-o.z).toFixed(1),(pl.p.y-o.y).toFixed(1));break}if(pl.p.y<o.y-1.2&&!vung)out.roi++}}G.K.KeyW=G.K.Space=G.K.ShiftLeft=0;return JSON.stringify(out)}}""")
    A="G.AC1";M="G.MY1"
    J("()=>{G.pl.p.set(G.MY1.x,G.MY1.y+.3,G.MY1.z-50);tick(6);for(const e of G.NEAR_())e.gone=1;G.MY1.B.cua.tat=1}")
    print(J(f"do1('phòng ngai',{M},[[5.9,-20,.2],[0,-7,.2],[3,-1,.2]],null,5)"))
    print(J(f"do1('đền đỉnh',{M},[[0,-7,19.82],[0,-13,19.8],[0,2,19.8]],null,5)"))
    print(J(f"do1('chân tháp, thang, đầu rắn',{M},[[0,-38,.1],[8,-33,0],[-28,-14,0],[0,26,0],[28,6,0],[3.45,-34,3]],null,5)"))
    print(J(f"do1('sân bóng',{M},[[42,4,0],[36,-14,0],[42,-10,0]],null,5)"))
    print(J(f"do1('bia, bệ',{M},[[-20,-47,0],[-1.7,-42,.1],[14,-47,0]],null,5)"))
    J("()=>{const M=G.MY1;window.gi=(o)=>{let xa=0,n=0;for(let h=0;h<8;h++){G.KVT.o=null;G.pl.p.set(M.x-40+Math.cos(h)*(h%2?3:8.4),h%2?-2:4+h,M.z+30+Math.sin(h)*(h%2?3:8.4));G.pl.v.set(0,0,0);tick(1);G.K.KeyW=1;G.K.ShiftLeft=1;let a=Math.random()*6.28;for(let i=0;i<110;i++){if(i%17===0)a+=(Math.random()-.5)*2.4;G.cy.y=a;G.K.Space=i%40<2?1:0;G.pl.hp=100;tick(1,.05);n++;const d=Math.hypot(G.pl.p.x-M.x+40,G.pl.p.z-M.z-30);if(G.pl.p.y<M.y-.6&&d>9.8)xa=Math.max(xa,d)}}G.K.KeyW=G.K.Space=G.K.ShiftLeft=0;return[n,xa]}}");print('giếng: khung, xa nhất khi ở dưới miệng',J("gi()"))
run(f,500,300)
