import sys,os;sys.path.insert(0,'/home/claude/game')
from choi import *
def f(pg):
    J=pg.evaluate;c=pg.context.new_cdp_session(pg);F={}
    def t(ty): c.send('Input.dispatchTouchEvent',{'type':ty,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in F.items()]})
    def dn(i,x,y): F[i]=(x,y);c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y,'id':i}]})
    def mv(i,x,y,n=6):
        a,b=F[i]
        for k in range(1,n+1): F[i]=(a+(x-a)*k/n,b+(y-b)*k/n);t('touchMove')
    def up(i): a=F.pop(i);c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[{'x':a[0],'y':a[1],'id':i}]})
    J("G.DT.doc=1;document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.sv.T=.42;G.setWx('quang',9999);G.pl.bat=1e9;tick(3)")
    J("()=>{G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.2,-120);G.nearby();tick(20);G.hud(.12)}");pg.wait_for_timeout(300)
    S=lambda:J("({x:+G.pl.p.x.toFixed(2),z:+G.pl.p.z.toFixed(2),yaw:+G.cy.y.toFixed(3),p:+G.cy.p.toFixed(3),vx:+(G.joy.vx||0).toFixed(2),vy:+(G.joy.vy||0).toFixed(2),run:G.tb.run,fire:G.tb.fire,jump:G.tb.jump,scan:G.tb.scan,khoa:G.DT.khoa,mo:G.DT.mo,P:G.DT.P.size,gn:G.sv.gn,d:G.cy.d,ui:(document.querySelector('.pn.on')||{}).id,y:+G.pl.p.y.toFixed(2)})")
    B=lambda k:J("k=>{const r=document.querySelector(k).getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]}",k)
    j=B('#dtJ');print('đầu',S())
    dn(1,*j);mv(1,j[0],j[1]-35);J("tick(40)");print('đẩy vừa',S());mv(1,j[0],j[1]-60);J("tick(40)");print('đẩy hết',S())
    b=B('.dtb.to');dn(2,*b);J("tick(10)");print('bắn+chạy',S());mv(2,b[0]-60,b[1]-10);J("tick(5)");print('bắn kéo xoay',S());up(2);J("tick(2)");print('thả bắn',S())
    n=B('.dtb.t1');dn(3,*n);J("tick(6)");print('nhảy',S());up(3);J("tick(40)")
    mv(1,j[0]+40,j[1]);J("tick(40)");print('sang phải',S());mv(1,j[0],j[1]-130);up(1);J("tick(20)");print('khóa chạy',S());dn(1,*j);up(1);J("tick(20)");print('dừng',S())
    dn(4,560,130);mv(4,480,130);up(4);print('kéo nhìn',S())
    dn(4,480,120);dn(5,540,120);mv(5,600,120,12);print('mở hai ngón',S());up(4);up(5);J("tick(3)")
    dn(4,400,120);dn(5,600,120);mv(5,460,120,12);print('chụm',S());up(4);up(5)
    for i in range(3):
        dn(4,440,120);dn(5,500,120);mv(5,640,120,14);up(4);up(5);print(' mở tiếp',S()['d'],S()['gn'])
    J("G.gnDoi(3);G.cy.d=6;tick(3)")
    dn(6,*B('.dtb.n4'));up(6);pg.wait_for_timeout(350);J("G.hud(.12)");print('Thêm',S());q=J("()=>{const b=[...document.querySelectorAll('#dtM [data-dtm]')].find(b=>/Phản/.test(b.textContent)).getBoundingClientRect();return[b.left+b.width/2,b.top+b.height/2]}");dn(6,*q);up(6);J("tick(5);G.hud(.12)");print('phản lực',J("[G.pl.pb,G.DT.mo,document.querySelector('#dtC .t1').innerText]"))
    dn(3,*B('.dtb.t1'));J("tick(60)");print('bay',S());up(3)
    dn(6,*B('#mmw'));up(6);pg.wait_for_timeout(200);print('bản đồ',S()['ui'],J("document.querySelector('.pn.on')&&document.querySelector('.pn.on').id"));dn(6,*B('.pn.on .x'));up(6);pg.wait_for_timeout(200);print('đóng',S()['ui'])
    for k in ['#rt .dtt:nth-of-type(1)','#rt .dtt:nth-of-type(2)']:
        dn(6,*B(k));up(6);pg.wait_for_timeout(200);print(k,S()['ui']);J("G.open(null)")
    # khóa ngắm
    e=J("""()=>{G.goiPL&&G.pl.pb&&G.goiPL();G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.2,-120);G.nearby();tick(20);const e=G.NEAR&&G.NEAR.find(e=>!e.dead&&!e.s.st&&e.s.g>.6&&!(e.s.hab==='khi')&&Math.hypot(e.x-G.pl.p.x,e.z-G.pl.p.z)<40&&Math.hypot(e.x-G.pl.p.x,e.z-G.pl.p.z)>8&&Math.abs(e.y-G.pl.p.y)<5);if(!e)return null;G.cy.y=Math.atan2(-(e.x-G.pl.p.x),-(e.z-G.pl.p.z));G.cy.p=.16;tick(40);G.cam.updateMatrixWorld();const v=new THREE.Vector3(e.x,e.y+e.s.g*.5,e.z).project(G.cam);return[(v.x*.5+.5)*innerWidth,(-v.y*.5+.5)*innerHeight,e.s.n]}""");print('con',e)
    if e and 0<e[0]<844 and 0<e[1]<390: dn(7,e[0],e[1]);up(7);print('khóa',J("[G.atL,G.AT&&G.AT.s&&G.AT.s.n]"))
    J("()=>{G.sv.thu.r_vanlong=1;G.sv.thuX.r_vanlong=45*81;G.goiThu('r_vanlong');tick(200);G.hud(.12)}")
    h=B('.dtb.t1');dn(3,h[0],h[1]-20);J("tick(60)");print('thú lên',S()['y'],S()['jump'],J("G.tb.xuong"));mv(3,h[0],h[1]+20);J("tick(40)");print('thú xuống',S()['y'],S()['jump'],J("G.tb.xuong"));up(3);print('thả',S()['jump'],J("G.tb.xuong"))
    dn(3,*B('.dtb.t2'));up(3);J("tick(3);G.hud(.12)");print('chiêu',J("document.querySelector('.dtb.t2').className+document.querySelector('.dtb.t2 em').innerText"))
    dn(6,*B('.dtb.n4'));up(6);pg.wait_for_timeout(350);print('mở Thêm',S()['mo'],J("document.querySelector('#dtM').innerText.replace(/\\n/g,' | ')"));J('G.dtThem(0);G.hud(.12)')
    dn(1,*j);mv(1,j[0],j[1]-40);dn(6,*B('#ac'));up(6);J("tick(5)");print('xuống thú',J("!!G.pl.mount"),J("document.getElementById('to').innerText"))
    dn(6,*B('#rt .dtt:nth-of-type(1)'));up(6);print('túi khi giữ cần',S()['ui']);J('G.open(null)');dn(6,*B('#nv b'));up(6);print('nv khi giữ cần',J("document.getElementById('hud').className"));up(1)
    a=J("document.getElementById('ac').style.display+'|'+document.getElementById('ac').innerText");print('nút cam',a)
    dn(1,*j);mv(1,j[0],j[1]-50);dn(2,*B('.dtb.to'));J("G.open('bag');G.hud(.12)");print('mở bảng khi đang giữ',S());F.clear();c.send('Input.dispatchTouchEvent',{'type':'touchCancel','touchPoints':[]});J("G.open(null);tick(10);G.hud(.12)");print('sau',S())
run(f,844,390,has_touch=True,is_mobile=True,device_scale_factor=1)
