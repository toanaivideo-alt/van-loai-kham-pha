import sys,os;sys.path.insert(0,'/home/claude/game')
from choi import *
from PIL import Image
GO=float(os.environ.get('GO','.9'));DS=float(os.environ.get('DS','3.4'));NM=os.environ.get('ST','dung,di,chay,rut,ngam,ngamdi,ngoi,ngoidi,nhay,ngamngoi').split(',');NF=int(os.environ.get('NF','4'));NV=os.environ.get('NV','')
ST={'dung':('',0),'di':('KeyW',40),'chay':('KeyW',40),'rut':('KeyW ShiftLeft',50),'ngam':('A',30),'ngamdi':('A KeyW',40),'ngamngang':('A KeyD',40),'ngamlui':('A KeyS',40),'ngoi':('C',30),'ngoidi':('C KeyW',40),'nhay':('J',1),'chaynhay':('KeyW ShiftLeft J',1),'ngamngoi':('A C',30),'ban':('A F',20),'chayban':('KeyW F',30),'cuoi':('M',90),'cuoiban':('M A F',90),'van':('V9 KeyW',50),'nga':('J',14),'boi':('B',30),'quet':('Q',30),'nem':('N',2),'an':('E',4),'doidan':('D9',5),'nhat':('G9',3),'dungsung':('F0',40)}
def f(pg):
    J=pg.evaluate;K=[]
    J("document.getElementById('go').onclick();tick(3);G.sv.nhan=1;G.sv.T=.40;G.setWx('quang',9999);G.pl.bat=1e9;G.sv.gn=3;"+("G.sv.ng=%s;G.taiNguoi();"%os.environ['NG0'] if 'NG0' in os.environ else '')+"document.getElementById('hud').style.display='none';tick(3)")
    J("""(nv)=>{window.dat0=()=>{for(const k in G.K)G.K[k]=0;G.tb.aim=G.tb.fire=G.tb.scan=0;G.pl.cui=0;G.pl.aim=0;G.KVT.o=null;G.pl.p.set(90,GW.hAt(90,-120)+.1,-120);G.pl.v.set(0,0,0);G.cy.y=.6;G.cy.p=.05;G.pl.a=-.6-Math.PI/2;G.pl.gnd=true;tick(25,.03)};
      window.xem=(go,ds)=>{const p=G.pl.p,a=G.pl.a+go,c=G.cam;c.fov=36;c.near=.1;c.position.set(p.x+Math.cos(a)*ds,p.y+1.25,p.z+Math.sin(a)*ds);c.lookAt(p.x,p.y+.95,p.z);c.updateProjectionMatrix();c.updateMatrixWorld();G.nearby&&0;paint()}}""",NV)
    J("dat0()");pg.wait_for_timeout(5000)
    for n in NM:
        J("dat0()");ks,k=ST[n]
        def giu(js='' ):
            for q in ks.split():
                if q=='A':J("G.tb.aim=1")
                elif q=='C':J("G.pl.cui=1")
                elif q=='F':J("G.tb.fire=1")
                elif q=='F0':J("G.tb.fire=1;tick(3);G.tb.fire=0")
                elif q=='Q':J('G.tb.scan=1')
                elif q=='N':J('G.GMN.nem=.5')
                elif q=='E':J('G.GMN.an=1.1')
                elif q=='D9':J('G.pl.am=(G.pl.am||0)?0:1;G.sv.inv.tme=30')
                elif q=='G9':J('G.pl.grab=.6')
                elif q=='B':J("()=>{let r=0;for(let i=0;i<4000&&!r;i++){const a=i*2.4,d=80+Math.sqrt(i)*16,x=Math.cos(a)*d,z=Math.sin(a)*d;if(GW.hAt(x,z)<-4){G.KVT.o=null;G.pl.p.set(x,-.6,z);r=1}}}")
                elif q=='M':J("()=>{G.sv.thu.nguanau=1;G.pl.mount||G.goiThu('nguanau');tick(80)}")
                elif q=='V9':J('G.pl.mount&&G.goiThu("nguanau");tick(40);G.sv.van=1;G.goiVan()')
                elif q!='J':J("q=>{G.K[q]=1}",q)
        giu()
        if n in('chaynhay',):J("tick(40,.025)")
        if 'J' in ks.split():J("G.K.Space=1;tick(2,.025);G.K.Space=0")
        else:J("k=>tick(k,.025)",k)
        for i in range(NF):
            J("([g,d])=>xem(g,d)",[GO,DS]);pg.screenshot(path=f'/tmp/p/m_{n}{i}.png');K.append(f'/tmp/p/m_{n}{i}.png');J("k=>tick(k,.025)",(7 if 'J' in ks.split() else 5 if 'KeyW' in ks or 'KeyD' in ks or 'KeyS' in ks else 3 if 'F' in ks.split() else 14))
        J("for(const k in G.K)G.K[k]=0")
    ghep(K,'/tmp/p/r.jpg',NF*(2 if len(NM)>5 else 1),230 if len(NM)>5 else 330)
run(f,460,560)
