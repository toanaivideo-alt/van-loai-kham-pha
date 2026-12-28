import sys;from dep import *
G='goc/glb/';O='moi/glb/'
def bo(m,*names):m.keep(~np.isin(m.FM,[m.mats.index(n) for n in names]))
def cau(m,c,r,mau,mat,bone,n=14,k=8,mesh=0,keep=1.,mau2=None):
    P=[];F=[]
    for i in range(k+1):
        a=i/k*np.pi
        for h in range(n):t=h/n*2*np.pi;P.append((np.sin(a)*np.cos(t),np.cos(a),np.sin(a)*np.sin(t)))
    for i in range(k):
        for h in range(n):
            a,b=i*n+h,i*n+(h+1)%n;d,e=a+n,b+n
            if i>0:F.append((a,b,d))
            if i<k-1:F.append((b,e,d))
    P=np.array(P);r=c_(r);C=mix(mau if mau2 is None else mau2,mau,sm(-.6,.6,P[:,1])) if mau2 is not None else c_(mau)*(.7+.45*sm(-.5,1,P[:,1]))[:,None]
    m.them(P*r+c_(c),F,C,mat,bone,mesh,keep,N=U(P/r))
def non(m,b,d,dai,r,mau,mat,bone,n=6,det=1.,cong=0,up=(0,1,0),mesh=0,doan=1,mau2=None,W=None):
    d=U(d);x=U(np.cross(up,d));y=np.cross(d,x);P=[];C=[];F=[]
    for k in range(doan+1):
        f=k/doan
        if k==doan:P.append(c_(b)+d*dai-y*cong*dai);C.append(mau if mau2 is None else mau2);break
        for h in range(n):t=h/n*2*np.pi;rr=r*(1-f);P.append(c_(b)+d*dai*f-y*cong*dai*f*f+x*np.cos(t)*rr*det+y*np.sin(t)*rr);C.append(c_(mau)*(.75+.25*f))
    for k in range(doan):
        for h in range(n):
            a,b_=k*n+h,k*n+(h+1)%n
            if k==doan-1:F.append((a,b_,doan*n))
            else:F+=[(a,b_,a+n),(b_,b_+n,a+n)]
    if W is not None:W=np.repeat(c_(W)[None],len(P),0)
    m.them(P,F,np.array(C),mat,bone,mesh,W=W)
def vuot(m,_,ff,fb,mat,k=1.):
    """móng nhọn ở đầu mỗi bàn chân"""
    for bone,z in((ff,.0),(fb,.0)):
        w=m.P[(m.bw(bone)>.5)&(m.P[:,1]<.16*k)]
        if not len(w):continue
        xm,xM=w[:,0].min(),w[:,0].max();zM=w[:,2].max();cx=(xm+xM)/2;hw=(xM-xm)/2
        for t in(-.62,-.21,.21,.62):non(m,(cx+hw*t,.052*k,zM-(.03+.055*abs(t))*k),(t*.25,-.45,1),.075*k,.021*k,hexl('#24201f'),mat,bone,5)
def chop(m,c,r,nhin,len_,mat,bone,mesh=0):
    """điểm sáng trên mắt, tách riêng vật liệu"""
    z=U(nhin);x=U(np.cross(len_,z));y=np.cross(z,x);R=np.stack([x,y,z],1);r=np.broadcast_to(c_(r),(3,))
    for gx,gy,gr in((.30,.36,.17),(-.30,-.30,.075)):
        u=U([gx,gy,.95]);a=U(np.cross([0,1,0],u));b=np.cross(u,a);k=9;pp=np.array([u*1.03]+[U(u+(a*np.cos(t)+b*np.sin(t))*gr)*1.02 for t in np.arange(k)/k*2*np.pi])*r
        m.them(pp@R.T+c_(c),[(0,1+i,1+(i+1)%k) for i in range(k)],A(1,1,1),mat,bone,mesh,.5,N=np.repeat((R@u)[None],k+1,0))
def mausac(m,C):
    from scipy.spatial import cKDTree
    T=cKDTree(m.P);return lambda p:C[T.query(p)[1]]
def huou():
    m=Mau(G+'thu/Deer.glb');bo(m,'Eye_Black','Eye_White');ears=lambda s:(s.bw(*[f'Ear{i}.{k}' for i in(2,3,4) for k in'LR'])[s.F].mean(1)>.4)|(s.FM==s.mats.index('Hooves'))
    P=m.P
    for s,k in((1,'L'),(-1,'R')):   # nhút nhát: tai to hơn
        w=np.clip(m.bw(*[f'Ear{i}.{k}' for i in(1,2,3,4)]),0,1)*sm(.16,.26,s*P[:,0]);b=m.bp['Ear1.'+k];q=b+(P-b)*A(1.16,1.22,1.12);m.P=P=P+(q-P)*w[:,None]
    m.min_(1,.3,-.31,goc=60,sac=ears(m));m.chia(8200,goc=75);m.min_(3,goc=80,sac=ears(m))
    P=m.P;N=m.vn();ao=m.loang(m.ao(.14),1);L=m.loang(m.matv('Main_Light'),3);hv=m.matv('Hooves');x,y,z=P.T
    head=m.bw('Head');ear=m.bw(*[f'Ear{i}.{k}' for i in(1,2,3,4) for k in'LR']);tail=m.bw('Tail1','Tail2','Tail3');f=fbm(P*A(8,8,3))
    lung,suon,kem,den=hexl('#6e3a20'),hexl('#b9703c'),hexl('#f7ead2'),hexl('#241b1a')
    t=np.clip(sm(-.2,.9,N[:,1])*.8+(f-.5)*.6+.15*sm(2.0,2.7,y)*(z<1.2),0,1);C=mix(suon,lung,sm(.2,1.0,t))
    under=np.clip(L*1.05+sm(.05,-.75,N[:,1])*(y>1.5)*(1-head)*.85+(f-.5)*.3,0,1);C=mix(C,kem,sm(.22,.8,under))
    ch=sm(1.75,1.0,y);C=mix(C,hexl('#7d4a2c'),ch*sm(-.3,.7,N[:,2])*.75);C=mix(C,hexl('#3b2620'),sm(.42,.16,y)*.75)       # cẳng chân đậm dần
    mong=sm(.4,.9,hv)*(y<1);C=mix(C,den,mong)
    rump=sm(-1.0,-1.42,z)*sm(-.05,-.75,N[:,2])*sm(1.75,2.05,y);C=mix(C,kem,rump*.95);C=mix(C,lung*.7,tail*sm(.0,.6,N[:,1])*.8);C=mix(C,kem,tail*sm(.0,-.5,N[:,1]))
    # đầu: trán sẫm, quanh mắt sáng, mõm đen, cằm trắng
    C=mix(C,lung*.85,head*sm(.35,.85,N[:,1])*sm(3.75,3.95,y)*.7);C=mix(C,kem,head*sm(3.68,3.58,y)*sm(1.95,2.2,z)*.95);C=mix(C,hexl('#d9a878'),head*sm(2.15,2.4,z)*.35)
    mz=head*sm(2.52,2.63,z)*sm(3.58,3.64,y);C=mix(C,den,mz);C=mix(C,kem,head*sm(2.56,2.50,z)*sm(2.40,2.46,z)*.55)
    for s in(1,-1):d=np.linalg.norm((P-A(s*.255,3.913,2.08))*A(1,1.15,.9),axis=1);C=mix(C,kem,sm(.24,.13,d)*.8*head)
    inn=ear*L;C=mix(C,hexl('#e9b9a0'),inn*.55);C=mix(C,lung*.55,ear*(1-L)*sm(.42,.62,np.abs(x))*.7)
    C=np.clip(C*(.45+.55*sm(.1,.95,ao))[:,None]*(1+(f-.5)*.14)[:,None],0,1);cs=mausac(m,C);mau=lambda b,n,w:np.stack([cs(b)[0]*.9,np.minimum(cs(b)[0]*1.3+.01,1)])
    m.long_(lambda p,n,W:m.bw('Tail1','Tail2','Tail3',W=W)*(p[:,2]<-1.3),lambda p,n:np.c_[n[:,0]*.35,-.75+0*p[:,0],-.7+0*p[:,0]],.26,.05,40,mau,'Main_Light',nang=.3,cach=.045,seed=3,doan=2)
    m.long_(lambda p,n,W:sm(.55,.9,n[:,2])*(p[:,1]>1.75)*(p[:,1]<2.75)*(np.abs(p[:,0])<.26)*(p[:,2]>.9),lambda p,n:np.c_[p[:,0]*.4,-1+0*p[:,0],-.1+0*p[:,0]],.24,.045,44,mau,'Main_Light',nang=.22,cach=.075,seed=4,doan=2)
    m.long_(lambda p,n,W:m.bw(*[f'Ear{i}.{k}' for i in(1,2) for k in'LR'],W=W)*sm(.2,.6,n[:,2])*(np.abs(p[:,0])<.42)*(np.abs(p[:,0])>.24),lambda p,n:np.c_[np.sign(p[:,0]),.55+0*p[:,0],.25+0*p[:,0]],  .13,.018,16,lambda b,n,w:np.stack([kem*.85,kem]),'Main_Light',nang=.3,cach=.035,seed=6,doan=2)
    m.long_(lambda p,n,W:m.bw('Head',W=W)*(p[:,1]>4.0)*(np.abs(p[:,0])<.1)*(p[:,2]<2.05),lambda p,n:np.c_[p[:,0],.35+0*p[:,0],-1+0*p[:,0]],.17,.034,14,mau,'Main',nang=.35,cach=.03,seed=9,doan=2)
    for s in(1,-1):
        c=A(s*.212,3.915,2.085);g=A(s*.80,.02,.58);up=A(0,1,-.12)
        m.mat_(c,.098,g,up,'Eye_Black','Head','#6b3a1c',ban=.98,con=.55,glint=0);chop(m,c,.098,g,up,'Eye_White','Head')
        m.mi(c,.098,g,up,'Main_Dark','Head',cs((c+g*.1)[None])[0]*.8,tren=.70,duoi=-.86,nghieng=-.08*s,day=1.10,mep=hexl('#17100e'))
        R=U(np.cross(up,U(g)))
        for i,a in enumerate((-.75,-.45,-.15,.15)):   # lông mi
            z_=U(g);b=c+.107*(R*(-s)*a+np.cross(z_,R)*.70*np.sqrt(1)+z_*np.sqrt(max(1-a*a-.49,.02)));non(m,b,R*(-s)*a*1.2+np.cross(z_,R)*.55+z_*.7,.055,.010,hexl('#17100e'),'Eye_Black','Head',4)
        m.net([(s*.095,3.602,2.64),(s*.108,3.60,2.60),(s*.13,3.60,2.52),(s*.155,3.615,2.40)],.007,hexl('#3a201a'),'Eye_Black')
        cau(m,(s*.058,3.705,2.722),(.022,.017,.014),hexl('#070505'),'Hooves','Head',8,5)
    m.ghi(O+'thu/Deer.glb',C,goc=62,sac=ears,gocsac=40)
def koi():
    m=Mau(G+'ca/Koi.glb');bo(m,'Eyes');fi=m.mats.index('Koi_Fins');vay=lambda s:s.FM==fi
    than=lambda s:s.FM!=fi
    m.min_(1,.35,-.3,goc=75,sac=vay(m));m.chia(len(m.F)+1100,goc=80,mask=than);m.min_(3,goc=85,sac=vay(m));m.chia(2850,goc=80,al=.25)
    P=m.P;N=m.vn();ao=m.loang(m.ao(.10),1);x,y,z=P.T;v=m.matv('Koi_Fins');vf=v>.99;R=m.loang(m.matv('Koi_Main'),2);D=m.loang(m.matv('Koi_Dark'),2);f=fbm(P*1.9+3)
    do,cam,trang,den=hexl('#d8240f'),hexl('#ff6a1c'),hexl('#fff6ea'),hexl('#1c1b22')
    C=mix(trang,hexl('#ffd9b8'),sm(-.1,.8,N[:,1])*.35);k=sm(.40,.56,R+(f-.5)*.55+.10*sm(0,.8,N[:,1]));C=mix(C,mix(cam,do,sm(.3,.8,f+N[:,1]*.25)),k)
    C=mix(C,den,sm(.42,.60,D+(noise(P*2.6+11)-.5)*.6)*.95);C=mix(C,den,sm(.74,.80,noise(P*2.9+31))*sm(.1,.6,N[:,1])*(z<.5)*.85)
    vay_=.5+.5*np.sin((np.arctan2(y-.05,-z+1.5))*46);sc=(np.abs(np.sin(z*7.5+np.floor(y*5)*np.pi/2)));C=C*(1-.10*(sc>.8)*(~vf)*(z<.4))[:,None]
    C=mix(C,trang,sm(-.45,-.9,N[:,1])*(~vf)*.7)
    d=np.maximum(np.hypot(y-.05,(z+.6)*.6)-.75,0);t=sm(.05,1.7,d);tia=.5+.5*np.sin(np.arctan2(y+.02,-(z+1.2))*30);FC=mix(hexl('#ff8a3c'),hexl('#fff0d8'),sm(.1,.75,t));FC=mix(FC,hexl('#ff5a1f'),sm(.80,1,t)*.65)*(.80+.24*tia)[:,None]
    for s in(1,-1):C=mix(C,hexl('#ff9c86'),np.exp(-(((P-A(s*.62,-.12,1.45))/A(.22,.15,.22))**2).sum(1))*.75)     # má hồng
    C=np.where(vf[:,None],FC,mix(C,FC,sm(.3,1,v)*.6));C=np.clip(C*(.55+.45*sm(.1,.95,ao))[:,None],0,1);cs=mausac(m,C)
    b1={'Main1':1}
    for s in(1,-1):
        c=A(s*.955,.435,1.0);g=A(s*.82,.06,.57);m.mat_(c,(.365,.385,.365),g,(0,1,0),'Eyes','Main1','#e8a02a',ban=.86,con=.52,vien=.12)
        m.mi(c,(.365,.385,.365),g,(0,1,0),'Koi_Main','Main1',cs(A(s*.8,1.0,.9)[None])[0]*.9,tren=.70,duoi=-.99,nghieng=0,day=1.05,mep=hexl('#5a130a'))
        m.net([(s*.96,.75,.42),(s*1.12,.35,.20),(s*1.05,-.1,.20),(s*.72,-.55,.42)],.032,hexl('#7a2214'),'Koi_Dark')          # nắp mang
        cau(m,(s*.24,.33,1.62),(.05,.035,.04),hexl('#5b1a12'),'Koi_Dark','Main1',8,5)
        non(m,(s*.36,-.28,1.66),(s*.75,-.75,.25),.42,.045,hexl('#ff9a5a'),'Koi_Main','Main1',6,cong=.25,doan=3,mau2=trang)      # râu
        m.net([(0,-.20,1.86),(s*.18,-.17,1.80),(s*.34,-.13,1.70),(s*.44,-.05,1.60)],.030,hexl('#7a2214'),'Koi_Dark')
    m.ghi(O+'ca/Koi.glb',C,goc=66,sac=vay,gocsac=60)
def trex():
    m=Mau(G+'khunglong/Trex.glb');ly=m.mats.index('LightYellow');bk=m.mats.index('Black');rd=m.mats.index('Red');cung=lambda s:np.isin(s.FM,[ly,bk]);mem=lambda s:~np.isin(s.FM,[ly,bk,rd])
    P=m.P;w=np.clip(m.bw('Shoulders','Neck'),0,1)*sm(9,12,P[:,1]);P[:,0]*=1+.12*w
    w=m.bw('Head')*sm(13.4,14.3,P[:,1]);P[:,0]*=1+.10*w
    m.min_(1,.25,-.26,goc=60,sac=cung(m));m.chia(7800,goc=72,mask=mem,sac=cung);m.min_(3,goc=74,sac=cung(m))
    P=m.P;N=m.vn();ao=m.loang(m.ao(.13),1);x,y,z=P.T;L=m.loang(m.matv('LightGreen'),3);r=m.matv('LightYellow');k=m.matv('Black');h=m.matv('Red');f=fbm(P*A(.9,.9,.5));g=noise(P*3.1)
    lung,suon,bung=hexl('#2f4129'),hexl('#73803f'),hexl('#e9d9a6');t=np.clip(sm(-.25,.9,N[:,1])*.85+(f-.5)*.7,0,1);C=mix(suon,lung,sm(.2,.95,t))
    head=m.bw('Head');under=np.clip(L*1.0+sm(-.1,-.8,N[:,1])*.75*(y>5)+(f-.5)*.35,0,1);C=mix(C,bung,sm(.25,.8,under))
    s_=np.sin(z*1.75+(f-.5)*5+np.abs(x)*.35);van=sm(.35,.72,s_)*sm(-.45,.25,N[:,1])*(1-head*.85)*sm(5.0,7.5,y);C=mix(C,hexl('#26301f'),van*.8)      # vằn lưng
    C=mix(C,hexl('#b4512c'),head*sm(14.1,14.7,y)*.55);C=C*(1-.16*(g>.62)*(1-under))[:,None];C=mix(C,hexl('#33402a'),sm(3.0,.6,y)*.55)
    C=mix(C,hexl('#f6ecd2'),sm(.4,.9,r));C=mix(C,hexl('#c9485a'),sm(.4,.9,h));C=mix(C,hexl('#26211e'),sm(.4,.9,k))
    C=np.clip(C*(.45+.55*sm(.1,.95,ao))[:,None],0,1);C=np.where((r>.6)[:,None],np.maximum(C,hexl('#c9b98f')),C);cs=mausac(m,C);bv=m.bvh()
    from mathutils import Vector
    zs=np.arange(9.6,-15.2,-.92)          # vảy sống lưng: hàng giữa to, hai hàng bên nhỏ
    for i,zz in enumerate(zs):
        for xx,ti in((0,1.),(.62,.55),(-.62,.55)):
            if xx and (i%2 or zz<-9):continue
            q=bv.ray_cast(Vector((xx*max(.35,1-abs(zz-1)/16),30,zz)),Vector((0,-1,0)))
            if q[0] is None:continue
            wv=m.W[m.F[q[2]]].mean(0);H=(.55+.62*np.exp(-((zz-1.5)/6)**2))*ti;nn=U(np.array(q[1])+A(0,.6,-.55));non(m,np.array(q[0])-np.array(q[1])*.14,nn,H,.40*ti+.10,hexl('#5b3a26'),'Green',None,6,det=.42,cong=.0,up=(1,0,0),doan=2,mau2=hexl('#e08a3c'),W=wv)
    for s in(1,-1):
        c=A(s*1.20,14.36,11.0);e=A(s*.78,.04,.62);m.mat_(c,.50,e,(0,1,-.1),'Black','Head','#f0a21a',ban=.86,con=.52,khe=.42,trang='#e9cf7a')
        m.mi(c,.50,e,(0,1,-.1),'Green','Head',cs(A(s*1.4,14.6,10.4)[None])[0]*.8,tren=.36,duoi=-.62,nghieng=.36*s,day=1.12,mep=hexl('#14110d'))
        for i,(yy,zz,L_) in enumerate(((14.86,11.15,.62),(14.98,10.45,.72),(14.75,11.75,.42))):non(m,(s*(1.12-.05*i),yy-.12,zz),(s*.55,.75,-.35),L_,.27,hexl('#5b3a26'),'Green','Head',6,doan=2,mau2=hexl('#e08a3c'))   # gờ sừng trên mắt
        cau(m,(s*.62,14.02,13.75),(.13,.09,.16),hexl('#14110d'),'Black','Head',8,5)
    m.ghi(O+'khunglong/Trex.glb',C,goc=64,sac=cung,gocsac=30,giu=('LightYellow','Red'))
def nu():
    m=Mau(G+'nu/Adventurer.glb');ct2=lambda:m.P[m.F].mean(1)[:,1];M=m.mats.index;ct=m.P[m.F].mean(1);bo_=(m.FM==M('Brown'))|((m.FM==M('Hair_Brown'))&(ct[:,2]>.135)&(ct[:,1]<1.722)&(ct[:,1]>1.69));m.keep(~bo_)
    ti=lambda n:[i for i,k in enumerate(m.nodes) if m.j['nodes'][k]['name'].endswith(n)][0];HD=ti('Head');BD=ti('Body');LG=ti('Legs')
    tay=[b for b in m.bn if b[:4] in('Inde','Midd','Ring','Pink','Thum','Hand')];khong=lambda s:(s.bw(*tay)[s.F].mean(1)<.35)
    cung=lambda s:np.isin(s.FM,[M('Gold')])
    P=m.P;hd=(m.bw('Head')>.5);mui=hd&(np.abs(P[:,0])<.024)&(P[:,1]>1.625)&(P[:,1]<1.70)&(P[:,2]>.150);P[mui,2]=.150+(P[mui,2]-.150)*.66;P[mui,1]+=.006*sm(1.66,1.63,P[mui,1])
    m.chia(12400,goc=78,mask=khong,sac=cung);m.min_(2,.4,-.42,goc=70,sac=cung(m))
    Gx,dg,_=m.lap();da_=np.clip(m.matv('Skin'),0,1)*(m.bw('Head')>.6)*(m.matv('Skin')>.99);tai=np.abs(m.P[:,0])>.082
    for _i in range(3):m.P+=((Gx@m.P)/dg[:,None]-m.P)*(.5*da_*~tai)[:,None]
    P=m.P;N=m.vn();x,y,z=P.T;mv=m.matv;vai=np.clip(mv('LightGreen'),0,1);quan=mv('Brown_02','Brown2')
    # nếp áo: gợn nhẹ quanh nách, eo, khuỷu
    nep=lambda p:np.sin(p[...,1]*95+p[...,0]*38+4*noise(p*14))*.6+(noise(p*A(26,60,26))-.5);g=nep(P);amp=(vai>.99)*np.isin(np.arange(len(P)),np.unique(m.F[np.isin(m.FT,[BD,LG])]));m.P=P=P+N*(g*.0030*amp)[:,None]
    N=m.vn();ao=m.loang(m.ao(.07,48),1);f=fbm(P*A(18,18,18))
    pal={'Green':'#4d5e39','LightGreen':'#7f9150','Gold':'#e2a93a','Skin':'#eeb48c','White':'#f3ead8','Brown_02':'#a86f3c','Brown2':'#5f3a22','Hair_Brown':'#6b3c1f','Brown':'#3a2013'}
    W_=np.zeros(len(P));C=np.zeros((len(m.F),3,3))
    for k,n in enumerate(m.mats):
        i=m.FM==k
        if i.any():C[i]=hexl(pal[n])
    legs=(m.FT==LG)&(m.FM==M('LightGreen'));C[legs]=hexl('#b7955f');C[(m.FT==LG)&(m.FM==M('Brown_02'))&(ct2()>.6)]=hexl('#b08c5a')                                    # quần short kaki
    v=m.F;yy=y[v];CC=C*(1+.10*g[v]*(m.FM==M('LightGreen'))[:,None])[...,None]
    CC*=(.88+.16*sm(-.6,.9,N[:,1])[v])[...,None];boot=np.isin(m.FM,[M('Brown_02'),M('Brown2')]);CC[boot]*=(.72+.28*sm(.0,.12,yy[boot]))[...,None]
    d=m.FM==M('Skin');Ps=P[v]      # má hồng, mũi hồng, khuỷu, đầu ngón
    for s in(1,-1):b=np.exp(-(((Ps-A(s*.052,1.648,.135))/A(.021,.015,.03))**2).sum(-1));CC=np.where((d[:,None]&(yy>1.55))[...,None],mix(CC,hexl('#e9806c'),b*.50),CC)
    b=np.exp(-(((Ps-A(0,1.645,.178))/A(.013,.012,.02))**2).sum(-1));CC=np.where(d[:,None,None],mix(CC,hexl('#e88a70'),b*.40),CC);kn=np.exp(-(((np.abs(Ps)-A(.095,.49,.1))/A(.05,.045,.09))**2).sum(-1));CC=np.where(d[:,None,None],mix(CC,hexl('#dd8f70'),kn*.45),CC)
    aov=.40+.60*sm(.08,.92,ao);aov=np.where(m.bw('Head')>.5,1.,aov);CC=np.clip(CC*aov[v][...,None],0,1);hr=hexl(pal['Hair_Brown'])
    toc=lambda b,n,w:np.stack([hr*.75,hexl('#8a4f2a')])
    hai=lambda p,n,W:(m.FM==M('Hair_Brown'))*1.
    P=m.P
    # tóc: lớp lọn chải từ ngôi lệch ra sau, mái, tóc mai
    def chai(p,n):
        s=np.sign(p[:,0]-.022);t=sm(.02,-.05,p[:,2]);return np.c_[s*(.75*(1-t)-.35*t),-.55-.25*t,-1.0*(1-t)-.15*t]
    m.long_(lambda p,n,W:hai(p,n,W)*(p[:,1]>1.645),chai,.066,.0140,170,toc,'Hair_Brown',HD,nang=.20,cach=.0112,cong=.42,dep=.34,doan=3,seed=2)
    def lon(pts,r,seg=6,c0=None,c1=None):   # lọn to cong theo đường
        pts=c_(pts);t=np.linspace(0,len(pts)-1,seg+1);i=np.minimum(t.astype(int),len(pts)-2);u=(t-i)[:,None];Kk=lambda k:pts[np.clip(k,0,len(pts)-1)];q=.5*(2*Kk(i)+(Kk(i+1)-Kk(i-1))*u+(2*Kk(i-1)-5*Kk(i)+4*Kk(i+1)-Kk(i+2))*u*u+(3*Kk(i)-Kk(i-1)-3*Kk(i+1)+Kk(i+2))*u**3)
        T=U(np.gradient(q,axis=0));PP=[];CCx=[];F=[];nk=7
        for k in range(seg+1):
            fr=k/seg;a=U(np.cross(T[k],[0,.3,1]));b_=np.cross(T[k],a);rr=r*(np.sin(np.pi*min(.22+fr*.80,1))**.8+.02)
            for h in range(nk):t_=h/nk*2*np.pi;PP.append(q[k]+a*np.cos(t_)*rr+b_*np.sin(t_)*rr*.55);CCx.append(mix(hr*.8 if c0 is None else c0,hexl('#8a4f2a') if c1 is None else c1,.25+.5*fr+.22*np.sin(t_*2)))
        for k in range(seg):
            for h in range(nk):a_,b2=k*nk+h,k*nk+(h+1)%nk;F+=[(a_,b2,a_+nk),(b2,b2+nk,a_+nk)]
        PP=np.array(PP);F=np.array(F);fc=PP[F].mean(1);ax=np.repeat(q,nk,0);gg=np.cross(PP[F[:,1]]-PP[F[:,0]],PP[F[:,2]]-PP[F[:,0]]);fl=(gg*(fc-ax[F].mean(1))).sum(1)<0;F[fl]=F[fl][:,::-1];m.them(PP,F,np.array(CCx),'Hair_Brown','Head',HD)
    for a in([(.022,1.812,.118),(-.02,1.806,.158),(-.062,1.768,.160),(-.090,1.715,.128)],[(.022,1.808,.125),(-.005,1.790,.170),(-.040,1.752,.172),(-.070,1.722,.158)],[(.024,1.815,.10),(.058,1.798,.140),(.086,1.756,.130),(.098,1.700,.100)],[(.024,1.808,.122),(.046,1.786,.158),(.070,1.750,.155),(.088,1.712,.132)],[(.022,1.810,.122),(.014,1.788,.166),(-.012,1.754,.176),(-.034,1.738,.168)],[(.0,1.818,.09),(-.055,1.806,.115),(-.092,1.762,.108),(-.104,1.700,.082)]):lon(a,.0165)
    for s in(1,-1):lon([(s*.096,1.735,.098),(s*.106,1.690,.098),(s*.100,1.645,.100),(s*.088,1.612,.098)],.0105)
    for a,r in(([(0,1.765,-.052),(0,1.775,-.105),(.004,1.715,-.150),(-.004,1.640,-.140),(.006,1.575,-.165)],.030),([(.012,1.765,-.055),(.030,1.765,-.108),(.034,1.700,-.138),(.024,1.630,-.128),(.036,1.590,-.150)],.020),([(-.012,1.765,-.055),(-.030,1.765,-.108),(-.034,1.700,-.138),(-.026,1.625,-.128),(-.040,1.585,-.146)],.020),([(0,1.77,-.055),(0,1.79,-.112),(.002,1.735,-.170),(0,1.665,-.168),(-.012,1.61,-.185)],.020)):lon(a,r,9)
    cau(m,(0,1.767,-.074),(.023,.023,.014),hexl('#c8502c'),'Hair_Brown','Head',12,6,HD,.5)          # dây buộc tóc
    da=hexl(pal['Skin'])
    for s in(1,-1):
        c=A(s*.0425,1.684,.1335);g=A(s*.19,.03,1);up=A(0,1,0)
        m.mat_(c,(.0245,.0235,.0235),g,up,'Skin','Head','#3f9a72',HD,ban=.70,con=.34,vien=.10)
        m.mi(c,(.0245,.0235,.0235),g,up,'Skin','Head',da*.92,HD,tren=.60,duoi=-.90,nghieng=.13*s,day=1.11,mep=hexl('#22120b'))
        for k,(a,b) in enumerate(((.90,.50),(.74,.68))):                                    # lông mi đuôi mắt
            non(m,c+A(s*a*.0265,b*.0255,.0235*np.sqrt(max(1-a*a-b*b,.03))+.001),(s*1.0,.55,.55),.0075,.0020,hexl('#22120b'),'Brown','Head',4,mesh=HD)
        m.net([(s*.017,1.7135,.17),(s*.034,1.7205,.168),(s*.052,1.7195,.16),(s*.068,1.710,.15)],.0036,hexl('#3a2013'),'Hair_Brown',HD,noi=.0016)
    cau(m,(0,1.6440,.1600),(.0125,.0090,.0095),da*.88,'Skin','Head',12,7,HD)
    m.net([(-.022,1.6105,.16),(-.009,1.6108,.17),(0,1.6098,.17),(.009,1.6108,.17),(.022,1.6105,.16)],.0034,hexl('#d2756a'),'Skin',HD,noi=.0012,m=17)
    m.net([(-.018,1.6048,.16),(-.009,1.6030,.17),(0,1.6024,.17),(.009,1.6030,.17),(.018,1.6048,.16)],.0040,hexl('#e58f80'),'Skin',HD,noi=.0012,m=15)
    m.net([(-.0255,1.6118,.16),(-.012,1.6072,.17),(0,1.6062,.17),(.012,1.6072,.17),(.0255,1.6118,.16)],.0011,hexl('#5a1f1a'),'Skin',HD,noi=.0022,m=15)
    # áo: nẹp giữa, túi ngực có nắp và cúc
    se=hexl('#5c6b38');m.net([(0,y_,.2) for y_ in np.linspace(1.42,1.13,8)],.0075,se,'LightGreen',BD,noi=.0022,m=22,tia=(0,0,-1))
    for y_ in(1.39,1.335,1.28,1.225,1.17):
        from mathutils import Vector
        q=m.bvh().ray_cast(Vector((0,y_,.5)),Vector((0,0,-1)))
        if q[0]:cau(m,np.array(q[0])+A(0,0,.004),(.0052,.0052,.003),hexl('#e2a93a'),'Gold','Chest' if y_>1.3 else 'Torso',8,4,BD)
    for s in(1,-1):
        m.net([(s*.045,1.348,.2),(s*.075,1.345,.2),(s*.103,1.35,.18)],.0105,se,'LightGreen',BD,noi=.0022,m=9,tia=(0,0,-1))
        q=m.bvh().ray_cast(Vector((s*.075,1.341,.5)),Vector((0,0,-1)));cau(m,np.array(q[0])+A(0,0,.0055),(.0045,.0045,.003),hexl('#e2a93a'),'Gold','Chest',8,4,BD)
    m.ghi(O+'nu/Adventurer.glb',CC,goc=52,sac=cung,gocsac=28,giu=(),phap=lambda s,cn:np.where(((s.FM==M('Skin'))&(s.FT==HD))[:,None,None],U(cn+A(0,.50,.10)*(s.P[s.F][...,1]>1.53)[...,None]),cn))
def soi():
    m=Mau(G+'thu/Wolf.glb');bo(m,'Eyes_Black');ears=lambda s:(s.bw(*[f'Ear{i}.{k}' for i in(2,3,4) for k in'LR'])[s.F].mean(1)>.4)
    P=m.P
    # tính cách: vai dày, cổ to, gáy cao
    w=np.clip(m.bw('FrontShoulder.L','FrontShoulder.R','Torso3','Neck1')+.6*m.bw('Neck2','Torso2'),0,1)*sm(1.1,1.7,P[:,1]);P[:,0]*=1+.13*w;P[:,1]+=.07*w*sm(1.7,2.1,P[:,1])
    m.min_(1,.3,-.31,goc=60,sac=ears(m));m.chia(5800,goc=75,sac=None);m.min_(3,goc=80,sac=ears(m));m.min_(1,.35,-.2,goc=85,sac=ears(m))
    P=m.P;N=m.vn();ao=m.loang(m.ao(.16),1);L=m.loang(m.matv('Main_Light'),3);nose=m.matv('Nose');x,y,z=P.T
    head=m.bw('Head');ear=m.bw(*[f'Ear{i}.{k}' for i in(1,2,3,4) for k in'LR']);tail=m.bw(*[f'Tail{i}' for i in range(1,9)]);leg=m.bw('FrontLowerLeg.L','FrontLowerLeg.R','BackLowerLeg.L','BackLowerLeg.R','BackUpperLeg.L','BackUpperLeg.R','FF.L','FF.R','FFB.L','FFB.R','FrontUpperLeg.L','FrontUpperLeg.R')
    lung,xam,kem,den=hexl('#4b4743'),hexl('#8a847b'),hexl('#e6dccb'),hexl('#1d1d21')
    f=fbm(P*A(9,9,3.2));t=np.clip(sm(-.35,.75,N[:,1])*.75+sm(1.45,2.1,y)*.5+(f-.5)*.7,0,1)*(1-leg*.8)
    C=mix(xam,lung,sm(.25,1.05,t));under=np.clip(sm(.15,-.75,N[:,1])*(1-head*.6)*.75+L*.95+(f-.5)*.35,0,1);C=mix(C,kem,sm(.25,.8,under))
    C=mix(C,mix(xam,kem,.55),leg*sm(1.2,.3,y)*.8);C=mix(C,lung,sm(.12,.0,y)*.55)                       # bàn chân đậm
    mz=head*sm(2.18,2.36,z);C=mix(C,hexl('#5b5752'),mz*sm(.45,.95,N[:,1])*.8);C=mix(C,kem*1.03,mz*sm(.15,-.4,N[:,1])*.9)   # sống mũi, mõm
    C=mix(C,hexl('#55524f'),head*sm(.02,.75,N[:,1])*sm(2.12,2.3,y)*.75);C=mix(C,hexl('#8b867f'),head*sm(2.02,2.2,y)*(1-sm(2.3,2.45,z))*.55)
    C=mix(C,den,sm(.35,.8,nose));C=mix(C,den,ear*sm(2.44,2.66,y)*.75);inn=ear*sm(.3,.75,N[:,2])*L;C=mix(C,hexl('#c39a88'),inn*.7)
    C=mix(C,den,tail*sm(-2.45,-2.85,z)*.85);C=C*(.42+.58*sm(.1,.95,ao))[:,None]*(1+(f-.5)*.16)[:,None];C=np.clip(C,0,1)
    from scipy.spatial import cKDTree
    T=cKDTree(P);cs=lambda p:C[T.query(p)[1]]
    mau=lambda b,n,w:np.stack([cs(b)[0]*.86,np.minimum(cs(b)[0]*1.45+.012,1)])
    nk=lambda W:m.bw('Neck1','Neck2','Neck3',W=W);t3=lambda W:m.bw('Torso3','FrontShoulder.L','FrontShoulder.R',W=W)
    # bờm cổ và ngực
    m.long_(lambda p,n,W:(nk(W)+.55*t3(W)*sm(.75,1.15,p[:,2])*sm(1.35,1.6,p[:,1])+.35*m.bw('Head',W=W)*sm(1.98,1.85,p[:,2]))*(p[:,2]<1.95)*(p[:,1]>1.3),lambda p,n:np.c_[p[:,0]*.35,-.42-.5*sm(1.95,1.5,p[:,1]),-1+.55*sm(1.8,1.45,p[:,1])],lambda b:.29+.08*(b[1]>2.0),.052,165,mau,'Main',nang=.30,cach=.06,cong=.16,seed=3,doan=2)
    # sống lưng
    m.long_(lambda p,n,W:sm(.75,.95,n[:,1])*(np.abs(p[:,0])<.16)*(p[:,2]<1.0)*(p[:,2]>-.75),lambda p,n:np.c_[p[:,0]*.5,0*p[:,0]-.1,-1+0*p[:,0]],.32,.045,36,mau,'Main',nang=.22,cach=.07,seed=5,doan=2)
    # má
    m.long_(lambda p,n,W:m.bw('Head',W=W)*(p[:,2]>1.72)*(p[:,2]<1.98)*(np.abs(p[:,0])>.17)*(p[:,1]<2.2)*(p[:,1]>1.88),lambda p,n:np.c_[np.sign(p[:,0])*.45,-.55+0*p[:,0],-1+0*p[:,0]],.25,.042,34,mau,'Main_Light',nang=.32,cach=.045,seed=8,doan=2)
    # đuôi xù
    m.long_(lambda p,n,W:m.bw(*[f'Tail{i}' for i in range(2,9)],W=W)*(p[:,2]<-1.0),lambda p,n:np.c_[n[:,0]*.25,n[:,1]*.25-.12,-1+0*p[:,0]],lambda b:.42 if b[2]>-2.5 else .30,.058,120,mau,'Main',nang=.34,cach=.065,cong=.2,seed=11,doan=2)
    # bụng, khuỷu, đùi
    m.long_(lambda p,n,W:sm(-.35,-.8,n[:,1])*(p[:,1]>1.15)*(p[:,1]<1.75)*(p[:,2]>-.8)*(p[:,2]<.75),lambda p,n:np.c_[0*p[:,0],-.35+0*p[:,0],-1+0*p[:,0]],.22,.045,26,mau,'Main_Light',nang=.22,cach=.08,seed=13,doan=2)
    m.long_(lambda p,n,W:m.bw('BackLeg.L','BackLeg.R','BackShoulder.L','BackShoulder.R',W=W)*sm(-.3,-.75,n[:,2])*(p[:,1]>1.05)*(p[:,1]<1.75),lambda p,n:np.c_[0*p[:,0],-1+0*p[:,0],-.35+0*p[:,0]],.24,.045,26,mau,'Main',nang=.25,cach=.08,seed=17,doan=2)
    for s in(1,-1):
        c=A(s*.205,2.243,2.075);g=A(s*.62,.06,.80);up=A(0,1,-.15)
        m.mat_(c,.088,g,up,'Eyes_Black','Head','#e79a1c',ban=.74,con=.33,ks=-s if 0 else 1)
        m.mi(c,.088,g,up,'Main','Head',cs(c[None])[0]*.62,tren=.34,duoi=-.80,nghieng=.34*s,ben=1,day=1.13,mep=hexl('#0c0c0e'))
        vuot(m,A(s*.327,.0,.0),'FF.'+'RL'[s>0],'FFB.'+'RL'[s>0],'Nose')
        m.net([(s*.095,1.987,2.45),(s*.120,1.983,2.40),(s*.165,1.975,2.30),(s*.215,1.985,2.14),(s*.235,2.02,2.04)],.0085,hexl('#1a1718'),'Nose')
    cau(m,(0,2.085,2.535),(.078,.058,.050),hexl('#17161a'),'Nose','Head')
    for s in(1,-1):cau(m,(s*.034,2.075,2.575),(.016,.013,.011),hexl('#050506'),'Nose','Head',8,5)
    m.ghi(O+'thu/Wolf.glb',C,goc=62,sac=ears,gocsac=45,giu=('Nose',))
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]()
