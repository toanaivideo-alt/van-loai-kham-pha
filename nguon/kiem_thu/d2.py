import sys,os;sys.path.insert(0,'/home/claude/game')
from choi import *
W,H=map(int,os.environ.get('WH','844x390').split('x'));NM=os.environ.get('ST','di,ngam,cuoi,xe,giap,cau,nha,gn1').split(',')
ST={
'di':"()=>{G.sv.inv.q3=4;G.toast&&G.toast('Đã nhặt Quyết Thảm','Dùng để chế tạo mồi và thuốc.');G.feed&&(G.feed('Nhận Thịt Hươu',null,'#fff'),G.feed('Mục tiêu mới gần đây',null,'#fff'))}",
'ngam':"()=>{G.toa&&0;G.tb.aim=1;G.tick&&0;G.pl.hp=20;G.sv.hr=1}",
'cuoi':"()=>{G.tb.aim=0;G.pl.hp=100;G.sv.thu.r_vanlong=1;G.sv.thuX.r_vanlong=45*30;G.goiThu('r_vanlong');tick(80)}",
'cuoi2':"()=>{G.sv.thu.ck_voi=1;G.sv.thuX.ck_voi=45*25;G.goiThu('ck_voi');tick(80)}",
'xuong':"()=>{G.open(null);const m=G.pl.mount;m&&G.goiThu(m.s.id);tick(60)}",
'xe':"()=>{const m=G.pl.mount;m&&G.goiThu(m.s.id);tick(20);const c=G.CAR;G.KVT.o=null;G.pl.p.set(c.x+2,c.y+.2,c.z);tick(2);G.carIn()}",
'giap':"()=>{G.pl.car&&G.carOut();tick(5);G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.2,-120);G.sv.gp.co=1;G.sv.gp.hs=0;G.gpGoi(1);tick(40)}",
'cau':"""()=>{G.pl.phi&&G.gpGoi(1);tick(10);let q;for(let i=0;i<4000&&!q;i++){const a=i*2.4,r=80+Math.sqrt(i)*16,x=Math.cos(a)*r,z=Math.sin(a)*r;if(GW.hAt(x,z)<.35||GW.hAt(x,z)>3)continue;for(let k=0;k<8;k++){const b=k/8*6.283;if(GW.hAt(x+Math.cos(b)*8,z+Math.sin(b)*8)<-1.6){q=[x,z,b];break}}}const[x,z,b]=q;G.KVT.o=null;G.pl.p.set(x,GW.hAt(x,z)+.1,z);G.pl.v.set(0,0,0);G.cy.y=-b-Math.PI/2;G.cy.p=.2;G.nearby();tick(30);G.cauBat(G.cauCho());tick(60)}""",
'nha':"()=>{try{G.cauDung()}catch(e){}tick(10);G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.2,-120);tick(3);G.xdBatDau(1);tick(4)}",
'gn1':"()=>{try{G.xdThoi&&G.xdThoi()}catch(e){}G.dtBo().to;const b=G.dtBo()[1].t2;b&&b.ten==='Thôi'&&b.c();G.gnDoi(1);tick(20)}",
'boi':"()=>{G.gnDoi(3);G.KVT.o=null;for(let r=40;r<900;r+=10){let ok=0;for(let a=0;a<6.28;a+=.3){const x=Math.cos(a)*r,z=Math.sin(a)*r;if(GW.hAt(x,z)<-4){G.pl.p.set(x,-.6,z);ok=1;break}}if(ok)break}tick(20)}",
'pb':"()=>{G.sv.pb=1;G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.2,-120);tick(5);G.goiPL&&G.goiPL();tick(8)}",
'chet':"()=>{G.hurt&&G.hurt(999,'thử');tick(20)}",
}
for q in ['bag','map','book','thu','nv','ban','help','xay','nhan']:ST['p_'+q]="()=>{G.open('%s')}"%q
ST['het']="()=>{G.dtThem(0)}";ST['menu']="()=>{G.open(null);document.getElementById('mn').click()}";ST['them']="()=>{G.open(null);G.dtThem(1)}";ST['nvmo']="()=>{G.dtThem(0);document.getElementById('nv').click()}";ST['nang']="()=>{G.open(null);const b=document.getElementById('nangB');b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}"
CK="""()=>{const Q=['#mmw','#tl','#nv','#fx','#dtG>*','#rt>.dtt','#mnl.on','#an .cot button','#an .nangds','#dtJ','.dtb','#vt','#ac','#loi','#nkt','#nvm','#sau','#cauP','#dhQ','#dtM.on','#rdo','#ltd','#hg','#p1','.pn.on'];const L=[];for(const q of Q)for(const e of document.querySelectorAll(q)){const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden'||+s.opacity<.05)continue;let p=e,h=0;while(p=p.parentElement)if(getComputedStyle(p).display==='none'||+getComputedStyle(p).opacity<.05)h=1;if(h)continue;let r=e.getBoundingClientRect();if(r.width<3||r.height<3)continue;L.push([q+(e.dataset.k||'')+(e.id&&q[0]!='#'?e.id:''),r,e])}const o=[];for(let i=0;i<L.length;i++){const a=L[i][1];if(a.left<-1||a.top<-1||a.right>innerWidth+1||a.bottom>innerHeight+1)o.push(L[i][0]+' ra ngoài '+[a.left,a.top,a.right,a.bottom].map(Math.round));for(let j=i+1;j<L.length;j++){const b=L[j][1];if(L[i][2].contains(L[j][2])||L[j][2].contains(L[i][2]))continue;const x=Math.min(a.right,b.right)-Math.max(a.left,b.left),y=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);if(x>3&&y>3){if(/dtb/.test(L[i][0])&&/dtb/.test(L[j][0])){const d=Math.hypot(a.left+a.width/2-b.left-b.width/2,a.top+a.height/2-b.top-b.height/2);if(d>=(a.width+b.width)/2)continue}o.push(L[i][0]+' × '+L[j][0]+' '+Math.round(x)+'x'+Math.round(y))}}}return o.join('; ')}"""
def f(pg):
    J=pg.evaluate;K=[]
    if 'ld' in NM: pg.screenshot(path='/tmp/p/y_ld.png');K.append('/tmp/p/y_ld.png');NM.remove('ld')
    J("G.DT.doc=1;G.dtCoNut();document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.sv.T=.42;G.setWx('quang',9999);G.pl.bat=1e9;tick(3)")
    J("()=>{G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.2,-120);G.nearby();tick(20)}")
    for n in NM:
        J("()=>{G.pl.bat=1e9;G.pl.food=G.pl.food||80}")
        try: J(ST[n]);
        except Exception as e: print(n,'LỖI',str(e)[:200])
        J("()=>{tick(6);G.hud(.12);G.aimHud();G.veNhiem();G.miniMap&&G.miniMap()}");pg.wait_for_timeout(300);shot(pg,f'/tmp/p/y_{n}.png');K.append(f'/tmp/p/y_{n}.png');print(n,'|',J(CK))
    ghep(K,'/tmp/p/r.jpg',3 if W<H else 2,W if W>H else 480)
run(f,W,H,has_touch=True,is_mobile=True,device_scale_factor=2 if W<1000 else 1)
