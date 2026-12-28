import sys;from thu import *
KL=dict(
Apatosaurus=dict(p={'Material':'#ecdcb2','Brown':'#5d8a86'},e=(.50,10.72,22.35,.40),iris='#8a5a1e',t='h',main='Brown',bung=['Material'],van=('#3c625f',.55),vay=(.55,'#3c625f','#9fd0c0')),
Parasaurolophus=dict(p=dict(LightYellow='#f6e8bd',Green='#3f9560',LightGreen='#b7d98a',Red='#f0641f'),e=(0,5.44,3.72,.170),iris='#d98a1e',t='n',main='Green',bung=['LightYellow','LightGreen'],van=('#1f5f45',.75),vay=(.17,'#1f5f45','#f0a13a')),
Stegosaurus=dict(p=dict(LightBrown='#ecd2a0',DarkBrown='#8d6038',Brown='#c9471f'),e=(0,4.10,6.85,.27),iris='#d9a13a',t='h',main='DarkBrown',bung=['LightBrown'],van=('#5a3a22',.6)),
Triceratops=dict(p=dict(LightBrown='#ead7ae',Purple='#6c7f97',Brown='#f3e8cb'),e=(0,6.42,6.62,.36),iris='#e0831e',t='d',main='Purple',bung=['LightBrown'],van=('#46566c',.6)),
Velociraptor=dict(p=dict(LightBrown='#f2d9a8',Brown='#b05a30',Black='#1d1817'),e=(0,5.16,4.18,.185),iris='#ffc21a',t='d',main='Brown',bung=['LightBrown'],van=('#5a2a1a',.85),lv=1))
def kl(ten,dich=9800):
    q=KL[ten];m=Mau(G+f'khunglong/{ten}.glb');S=m.size;hz=m.bp['Head'];mn=q['main']
    if ten=='Triceratops':w=np.clip(m.bw('Shoulders','Neck','FrontLeg.L','FrontLeg.R'),0,1)*sm(3,5,m.P[:,1]);m.P[:,0]*=1+.10*w
    cg=[i for i,n in enumerate(m.mats) if n=='Black' or (ten=='Triceratops' and n=='Brown')];cung=lambda s:np.isin(s.FM,cg);tam=lambda s:np.isin(s.FM,[m.mats.index('Brown')] if ten=='Stegosaurus' else [])
    sac=lambda s:cung(s)|tam(s)
    m.min_(1,.25,-.26,goc=60,sac=sac(m));m.chia(dich,goc=72,sac=sac);m.min_(3,goc=74,sac=sac(m))
    P=m.P;N=m.vn();ao=m.loang(m.ao(.12,32),1);x,y,z=P.T;k=S/31.;f=fbm(P*A(.9,.9,.5)/k);g=noise(P*3.1/k);head=m.bw('Head');C=trondeu(m,bang(m,q['p']),1.8,2);L=np.clip(m.loang(m.matv(*q['bung']),2),0,1)
    t=np.clip(sm(-.25,.9,N[:,1])*.85+(f-.5)*.7,0,1);C=C*(1-.42*sm(.2,.95,t)*(1-L))[:,None];C=mix(C,np.minimum(C*1.45+.05,1),sm(-.1,-.85,N[:,1])*.5)
    s_=np.sin(z*(1.75/k)+(f-.5)*5+np.abs(x)*.35/k);h,st=q['van'];thanchinh=np.clip(m.loang(m.matv(mn),1),0,1)
    if ten in('Apatosaurus','Triceratops','Stegosaurus'):van=sm(.54,.62,noise(P*.62/k+13))*sm(-.4,.3,N[:,1])
    else:van=sm(.30,.72,s_)*sm(-.45,.25,N[:,1])
    C=mix(C,hexl(h),van*st*thanchinh*(1-head*.8));C=C*(1-.14*(g>.62)*(1-L))[:,None];C=C*(1-.35*sm(.12*y.max(),0,y))[:,None]
    if ten=='Stegosaurus':
        pl=m.matv('Brown')>.6;d=cKDTree(P[m.matv('DarkBrown')>.5]).query(P)[0];tt=sm(.0,1.9,d)*pl;C=np.where(pl[:,None],mix(hexl('#8a3418'),mix(hexl('#f0702a'),hexl('#ffd27a'),sm(.5,1,tt)),sm(0,.6,tt))*(.86+.2*noise(P*2.2))[:,None],C)
        gai=(z<-12.6)&(d>.25);C=mix(C,hexl('#f3e8cb'),gai*.9)
    if ten=='Parasaurolophus':
        cr=m.matv('Red');C=mix(C,mix(hexl('#f0641f'),hexl('#ffe08a'),sm(.25,.75,np.sin(z*7.5)*.5+.5)),sm(.4,.9,cr));C=mix(C,hexl('#2c5fa8'),sm(.4,.9,cr)*sm(2.75,2.2,z)*.8)
    if ten=='Triceratops':
        fr=head*sm(6.4,5.6,z)*sm(6.3,7.0,y);C=mix(C,hexl('#d9622e'),fr*sm(.52,.60,noise(np.abs(P)*1.35+3))*.9);C=mix(C,hexl('#8fa3ba'),fr*.25);sg=m.matv('Brown')>.6;db=cKDTree(P[~sg]).query(P)[0];C=np.where(sg[:,None],mix(hexl('#f6ecd2'),hexl('#4a3f35'),sm(.45,1.0,db/max(db.max(),1e-6))),C);bk=head*sm(8.0,8.7,z)*sm(6.2,5.4,y);C=mix(C,hexl('#3b3a3c'),bk*.8)
    if ten=='Velociraptor':C=mix(C,hexl('#1f6a74'),head*sm(5.35,5.6,y)*.8);C=mix(C,hexl('#1d1817'),m.matv('Black')>.6)
    C=np.clip(C*(.45+.55*sm(.1,.95,ao))[:,None],0,1);cs=mausac(m,C);bv=m.bvh();R=lambda o,d:(lambda h:None if h[0] is None else (np.array(h[0]),np.array(h[1]),h[2]))(bv.ray_cast(Vector(o),Vector(d)))
    if 'vay' in q:
        H0,c0,c1=q['vay'];zs=np.arange(hz[2]*.9,P[:,2].min()*.93,-S*.026)
        for i,zz in enumerate(zs):
            r=R((0,30,zz),(0,-1,0))
            if r is None:continue
            wv=m.W[m.F[r[2]]].mean(0);H_=H0*(.55+.75*np.exp(-((zz)/(.22*S))**2));nn=U(r[1]+A(0,.6,-.55));non(m,r[0]-r[1]*H_*.15,nn,H_,H_*.55,hexl(c0),mn,None,6,det=.38,up=(1,0,0),doan=2,mau2=hexl(c1),W=wv)
    if q.get('lv'):
        lon=lambda loc,hg,d,r_,n,sd,a,b,**kk:m.long_(loc,hg,d,r_,n,lambda b_,n_,w_:np.stack([hexl(a),hexl(b)]),mn,seed=sd,doan=2,**kk)
        ct=lambda p,v:0*p[:,0]+v
        lon(lambda p,n,W:m.bw('Head','Neck',W=W)*sm(.3,.8,n[:,1])*(p[:,2]<4.15),lambda p,n:np.c_[p[:,0]*.4,ct(p,.25),ct(p,-1)],.62,.075,46,3,'#1f6a74','#3fd0c0',nang=.45,cach=.09,cong=.12)
        lon(lambda p,n,W:m.bw('FrontUpLeg.L','FrontUpLeg.R','FrontLowLeg.L','FrontLowLeg.R',W=W)*sm(.2,-.4,n[:,2]),lambda p,n:np.c_[np.sign(p[:,0])*.35,ct(p,-.55),ct(p,-1)],.75,.085,44,5,'#7a3a20','#2f9fa8',nang=.22,cach=.10,cong=.1)
        lon(lambda p,n,W:(p[:,2]<-5.9)*1.,lambda p,n:np.c_[n[:,0]*.5,n[:,1]*.5,ct(p,-1)],.95,.085,44,7,'#7a3a20','#2f9fa8',nang=.25,cach=.12,cong=.1)
        lon(lambda p,n,W:sm(.75,.95,n[:,1])*(p[:,2]<2.4)*(p[:,2]>-4)*(np.abs(p[:,0])<.3),lambda p,n:np.c_[p[:,0]*.4,ct(p,.1),ct(p,-1)],.42,.07,40,9,'#5a2a1a','#c9793f',nang=.35,cach=.14,cong=.12)
    if ten=='Triceratops':
        rim=P[(head>.5)&(z<6.2)&(y>5.6)];ce=A(0,6.3,5.2);an=np.arctan2(rim[:,0],rim[:,1]-ce[1]);rr=np.hypot(rim[:,0],rim[:,1]-ce[1])
        for a0 in np.linspace(-1.75,1.75,15):
            w=np.abs(an-a0)<.10
            if w.any():p=rim[w][np.argmax(rr[w])];d=U(A(p[0],p[1]-ce[1],-.35));non(m,p-d*.18,d,.62,.24,hexl('#8b98a8'),mn,'Head',6,doan=2,mau2=hexl('#f3e8cb'),det=.7)
    _,ye,ze,rr=q['e'];r=R((S,ye,ze),(-1,0,0));xe=r[0][0]
    ban,con,tren,ng=dict(d=(.84,.40,.42,.32),n=(1.0,.60,.99,0),h=(.92,.50,.55,-.06))[q['t']]
    for s in(1,-1):
        c=A(s*(xe-rr*.40),ye,ze);g_=A(s*.80,.05,.60);m.mat_(c,rr,g_,(0,1,-.1),mn,'Head',q['iris'],ban=ban,con=con,khe=.45 if q['t']=='d' else 0,trang='#efe3bb',n=18)
        if tren<.98:lc=cs(A(s*xe,ye+rr,ze-rr)[None])[0]*.75;m.mi(c,rr,g_,(0,1,-.1),mn,'Head',lc,tren=tren,duoi=-.80,nghieng=ng*s,day=1.12,mep=hexl('#14110d'),n=14)
        else:lc=cs(A(s*xe,ye+rr,ze-rr)[None])[0]*.75;m.mi(c,rr,g_,(0,1,-.1),mn,'Head',lc,tren=.86,duoi=-.9,nghieng=0,day=1.10,mep=hexl('#14110d'),n=14)
        zt=P[head>.5][:,2].max();Lh=zt-hz[2];pt=[];mx=lambda zz:(lambda a,b:(a[0][1],b[0][1]) if a and b else None)(R((s*.01*S*.3,hz[1]-.2*S,zz),(0,1,0)),R((s*.01*S*.3,30,zz),(0,-1,0)))
        for k_ in np.linspace(.04,.62 if ten!='Triceratops' else .5,7):
            zz=zt-k_*Lh;h_=mx(zz)
            if h_:pt.append((s*S*.3,h_[0]+(min(h_[1],hz[1]+.05*S)-h_[0])*(.30 if ten!='Parasaurolophus' else .28),zz))
        if len(pt)>2:m.net(pt,.0014*S if ten!='Apatosaurus' else .0012*S,hexl('#1c1512'),mn,noi=.0016,m=14,tia=(-s,0,0))
        zz=zt-.10*Lh;h_=mx(zz)
        if h_:
            r=R((s*S,h_[0]+(h_[1]-h_[0])*.62,zz),(-s,0,0))
            if r:cau(m,r[0],A(.0035,.0032,.0050)*S*(1 if ten!='Apatosaurus' else .6),hexl('#120d0b'),mn,'Head',8,5)
    if m.dem()>21900 and dich>4000:return kl(ten,dich-(m.dem()-21600)/DAY)
    m.ghi(O+f'khunglong/{ten}.glb',C,goc=64,sac=sac,gocsac=32)
# ---- loài nhỏ
def frog():
    m=Mau(G+'khac/Frog.glb');bo(m,'Red','Black');m.min_(1,.4,-.42,goc=80);m.chia(4000,goc=85);m.min_(2,goc=85);P=m.P;N=m.vn();ao=m.loang(m.ao(.12,32),1);x,y,z=P.T;f=fbm(P*6);C=trondeu(m,bang(m,dict(Green='#5fc02c',Yellow='#fff3cf')),1.6,2);chan=np.clip(m.bw('FrontFoot.L','FrontFoot.R','BackFoot.L','BackFoot.R'),0,1);than=m.bw('Body','Torso','Hips','Shoulders','Neck','Head','Back')
    C=mix(C,hexl('#2f8a1c'),sm(.2,1,N[:,1]+(f-.5)*.8)*.55*than);C=mix(C,hexl('#fff3cf'),sm(-.15,-.7,N[:,1])*than*.9);C=mix(C,hexl('#2f6fd8'),sm(.35,.9,np.abs(N[:,0]))*than*sm(.95,.6,y)*sm(-.2,.1,N[:,1]+.2)*(z<.6)*.75);C=mix(C,hexl('#ff7a1e'),chan);C=mix(C,hexl('#cdef6a'),sm(.66,.72,noise(P*7+4))*than*sm(.2,.6,N[:,1])*.8)
    C=np.clip(C*(.5+.5*sm(.1,.95,ao))[:,None],0,1);cs=mausac(m,C)
    for s in(1,-1):
        c=A(s*.355,1.285,1.05);g=A(s*.80,.12,.55);m.mat_(c,.172,g,(0,1,0),'Red','Head','#e8261c',ban=1.0,con=.62,khe=.42,trang='#7a1410',n=18,glint=0);chop(m,c,.172,g,(0,1,0),'Black','Head');lc=cs(A(s*.4,1.45,.95)[None])[0]*.8;m.mi(c,.172,g,(0,1,0),'Green','Head',lc,tren=.62,duoi=-.80,nghieng=0,day=1.10,mep=hexl('#e8c23a'),n=12)
    zt=z.max()
    for s in(1,-1):m.net([(s*k,.98+.05*(k/.5)**2-.02,1.75-.9*k*k*2.4) for k in np.linspace(.02,.50,7)],.0060,hexl('#1f4a12'),'Green',noi=.0022,m=13)
    m.ghi(O+'khac/Frog.glb',C,goc=70)
def rat():
    m=Mau(G+'khac/Rat.glb');m.min_(1,.4,-.42,goc=80);m.chia(4000,goc=85);m.min_(2,goc=85);P=m.P
    for s,_ in((1,0),(-1,0)):   # nhát: tai to
        t_=(m.matv('Pink')>.5)&(P[:,1]>1.55)&(s*P[:,0]>.05)&(P[:,2]>.3)&(P[:,2]<1.6)
        if t_.any():b=P[t_][np.argmin(P[t_][:,1])];P[t_]=b+(P[t_]-b)*A(1.4,1.4,1.4)
    N=m.vn();ao=m.loang(m.ao(.10,32),1);x,y,z=P.T;f=fbm(P*A(9,9,4));C=trondeu(m,bang(m,dict(Grey='#8a6f5c',Pink='#f2aa9c')),2.0,1);g_=1-np.clip(m.matv('Pink'),0,1);C=C*(1-.40*sm(.1,1,N[:,1]+(f-.5)*.7)*g_)[:,None];C=mix(C,hexl('#f3e6d4'),sm(-.1,-.75,N[:,1])*g_*.9);du=m.bw(*[f'Tail{i}' for i in range(1,8)]);C=C*(1-.18*du*(np.sin(z*28)>.4))[:,None]
    C=np.clip(C*(.5+.5*sm(.1,.95,ao))[:,None]*(1+(f-.5)*.2)[:,None],0,1);cs=mausac(m,C);bv=m.bvh();mau=lambda b,n,w:np.stack([cs(b)[0]*.85,np.minimum(cs(b)[0]*1.4+.01,1)])
    for s in(1,-1):
        h=next(h for yy in(1.58,1.52,1.46,1.40) for h in[bv.ray_cast(Vector((s*3,yy,1.42)),Vector((-s,0,0)))] if h[0] is not None);p=np.array(h[0]);c=p-A(s*.035,0,0);g=A(s*.82,.10,.50);m.mat_(c,.098,g,(0,1,0),'Grey','Head','#3a1c14',ban=1.05,con=.70,n=14);m.mi(c,.098,g,(0,1,0),'Grey','Head',cs(p[None])[0]*.7,tren=.86,duoi=-.95,nghieng=0,day=1.1,mep=hexl('#17100e'),n=10)
        for a in(-.25,0,.25):non(m,(s*.09,1.33+a*.1,1.90),(s*1.0,a,-.12),.55,.0075,hexl('#efe6dc'),'Grey','Head',3)
        m.net([(s*.03,1.235,1.99),(s*.08,1.215,1.88),(s*.13,1.225,1.75)],.007,hexl('#2a1814'),'Grey',noi=.0012,m=9)
    m.long_(lambda p,n,W:sm(.1,.7,n[:,1])*(p[:,2]<.9)*(p[:,2]>-1.9)*(np.abs(p[:,0])<.5)*(m.FM==m.mats.index('Grey')),lambda p,n:np.c_[p[:,0]*.3,0*p[:,0]-.1,0*p[:,0]-1],.22,.045,34,mau,'Grey',nang=.35,cach=.12,cong=.12,doan=2,seed=3)
    m.ghi(O+'khac/Rat.glb',C,goc=70)
def snake():
    m=Mau(G+'khac/Snake.glb');bo(m,'Yellow');dr=m.mats.index('DarkRed');rang=[m.mats.index('Teeth')];cung=lambda s:np.isin(s.FM,rang);m.min_(1,.3,-.3,goc=70);m.chia(3500,goc=78,mask=lambda s:~cung(s));m.min_(2,goc=80,sac=cung(m));P=m.P;N=m.vn();ao=m.loang(m.ao(.10,32),1);x,y,z=P.T;f=fbm(P*4)
    C=trondeu(m,bang(m,dict(DarkGreen='#3f9e4a',LightGreen='#f3eaa8',Red='#d8354a',Teeth='#fff8e4',Purple='#4a2350',DarkRed='#7a1f14')),1.8,1);g=np.clip(m.loang(m.matv('DarkGreen'),1),0,1);C=mix(C,hexl('#1d5f34'),g*sm(.58,.66,noise(P*4.6+7))*sm(.4,-.3,N[:,2])*.9);C=mix(C,hexl('#f0c93a'),g*sm(.70,.76,noise(P*6.3+21))*.85);C=C*(1-.16*(np.abs(np.sin(y*34)*np.sin((x+z)*30))>.55)*g)[:,None]
    C=np.clip(C*(.5+.5*sm(.1,.95,ao))[:,None],0,1);cs=mausac(m,C);hb=[b for b in m.bn if b=='Mouth'][0]
    w=m.W[cKDTree(P).query(A(.4,2.76,.55))[1]];bone={k:w[i] for k,i in m.B.items() if w[i]>.01}
    for s in(1,-1):
        c=A(s*.375,2.76,.64);gz=A(s*.72,.02,.68);m.mat_(c,.158,gz,(0,1,0),'Yellow',bone,'#ffcf2a',ban=1.0,con=.60,khe=.36,trang='#ffe58a',n=16);m.mi(c,.158,gz,(0,1,0),'DarkGreen',bone,cs(A(s*.3,2.95,.5)[None])[0]*.75,tren=.40,duoi=-.88,nghieng=.34*s,day=1.12,mep=hexl('#12100c'),n=12)
    m.ghi(O+'khac/Snake.glb',C,goc=66,sac=cung,gocsac=30)
def spider():
    m=Mau(G+'khac/Spider.glb');P=m.P;m.min_(1,.35,-.35,goc=70);m.chia(3500,goc=75,mask=lambda s:s.bw('Abdomen','Thorax','Head','Body')[s.F].mean(1)>.5);m.min_(2,goc=78);P=m.P;N=m.vn();ao=m.loang(m.ao(.08,28),1);x,y,z=P.T;f=fbm(P*5);C=trondeu(m,bang(m,{'Material':'#3a2a26','Material.001':'#c81a14'}),2.2,1);mat_=np.clip(m.matv('Material.001'),0,1);ch=1-np.clip(m.bw('Abdomen','Thorax','Head','Body'),0,1)
    kh=P[np.maximum(0,0)]*0;Js=np.array([m.bp[b] for b in m.bn if ('Leg2' in b or 'Leg3' in b)]);d=cKDTree(Js).query(P)[0];C=mix(C,hexl('#f0762a'),ch*sm(.26,.12,d)*.95);ab=np.clip(m.bw('Abdomen'),0,1);ac=P[ab>.6].mean(0);C=mix(C,hexl('#e8a02a'),ab*sm(.62,.68,noise(np.abs(P-ac*A(0,1,1))*2.6+5))*sm(-.1,.5,N[:,1])*.9);C=mix(C,hexl('#c9341c'),ab*np.exp(-(((np.abs(x)-.0)/.12)**2))*sm(.6,.95,N[:,1])*.8);C=mix(C,C*1.7+.02,(1-ch)*(1-mat_)*sm(.2,.9,N[:,1])*.4);C=mix(C,hexl('#ff5a3c'),mat_*sm(.1,.8,N[:,1])*.7)
    C=np.clip(C*(.5+.5*sm(.1,.95,ao))[:,None],0,1);cs=mausac(m,C);mau=lambda b,n,w:np.stack([cs(b)[0]*.8,np.minimum(cs(b)[0]*1.7+.02,1)])
    m.long_(lambda p,n,W:m.bw('Abdomen',W=W)*sm(-.4,.1,n[:,1]),lambda p,n:np.c_[n[:,0]*.4,0*p[:,0]+.1,0*p[:,0]-1],.28,.035,70,mau,'Material',nang=.5,cach=.13,cong=.15,doan=2,seed=3);m.long_(lambda p,n,W:ch[m.F].mean(1)*(p[:,1]>.35),lambda p,n:np.c_[n[:,0]*.4,0*p[:,0]-1,0*p[:,0]],.16,.018,60,mau,'Material',nang=.5,cach=.14,cong=.1,doan=2,seed=5)
    # điểm sáng trên từng mắt
    i=m.mats.index('Material.001');F=m.F[m.FM==i];v,iv=np.unique(F,return_inverse=True);iv=iv.reshape(-1,3);_,lb=connected_components(coo_matrix((np.ones(len(iv)*2),(np.r_[iv[:,0],iv[:,1]],np.r_[iv[:,1],iv[:,2]])),shape=(len(v),len(v))),directed=False)
    for c in range(lb.max()+1):
        q=P[v[lb==c]];ce=q.mean(0);r=np.ptp(q,axis=0).max()/2
        if r>.03:p=ce+U(A(ce[0]*.3,.65,1))*r*.93;cau(m,p,(r*.26,r*.22,r*.16),A(1,1,1),'Material.001','Head',7,4,0,.5);u=ce+U(A(0,.0,1))*r*.90
    m.ghi(O+'khac/Spider.glb',C,goc=66)
def bee():
    m=Mau(G+'khac/Bee.glb');bo(m,'Eyes');m.min_(1,.3,-.3,goc=80);m.chia(3600,goc=85);m.min_(1,goc=85);P=m.P;N=m.vn();ao=m.loang(m.ao(.10,32),1);x,y,z=P.T;f=fbm(P*8);C=trondeu(m,bang(m,dict(Main_2='#2a1f1c',Main='#ffc21f',Wings='#bfeeff',Tongue='#f0607a',Teeth='#fffdf5')),2.4,1);w=np.clip(m.matv('Wings'),0,1);C=mix(C,hexl('#ff9d12'),sm(.1,-.9,N[:,1])*np.clip(m.matv('Main'),0,1)*.6);C=mix(C,hexl('#5fb7e8'),w*sm(.62,1.4,np.abs(x))*.6);C=mix(C,hexl('#ffffff'),w*(np.abs(np.sin(np.arctan2(z,np.abs(x)-.6)*9))<.16)*.7)
    for s in(1,-1):C=mix(C,hexl('#ff7a6a'),np.exp(-(((P-A(s*.46,.50,.62))/A(.13,.09,.2))**2).sum(1))*.65)
    C=np.clip(C*(.55+.45*sm(.1,.95,ao))[:,None],0,1);cs=mausac(m,C);w_=m.W[cKDTree(P).query(A(.5,.83,.45))[1]];bone={k:w_[i] for k,i in m.B.items() if w_[i]>.01}
    for s in(1,-1):
        c=A(s*.50,.83,.46);g=A(s*.62,.04,.78);m.mat_(c,(.215,.285,.215),g,(0,1,0),'Eyes',bone,'#4a2f8a',ban=1.12,con=.80,n=20);m.mi(c,(.215,.285,.215),g,(0,1,0),'Main',bone,hexl('#e8a010'),tren=.86,duoi=-.95,nghieng=0,day=1.05,mep=hexl('#3a2410'),n=12)
    mau=lambda b,n,wq:np.stack([cs(b)[0]*.9,np.minimum(cs(b)[0]*1.35+.02,1)]);m.long_(lambda p,n,W:(m.FM==m.mats.index('Main'))*sm(.2,.7,n[:,1])*(p[:,1]>1.2)+(m.FM==m.mats.index('Main'))*(n[:,2]<-.3),lambda p,n:np.c_[p[:,0],0*p[:,0]-.3,0*p[:,0]-1],.15,.045,60,mau,'Main',nang=.5,cach=.09,cong=.2,doan=2,seed=3)
    m.ghi(O+'khac/Bee.glb',C,goc=70)
def wasp():
    m=Mau(G+'khac/Wasp.glb');i=m.mats.index('Black');F=m.F;v=np.arange(len(m.P));fb=F[m.FM==i];_,lb=connected_components(coo_matrix((np.ones(len(fb)*2),(np.r_[fb[:,0],fb[:,1]],np.r_[fb[:,1],fb[:,2]])),shape=(len(v),len(v))),directed=False);used=np.unique(fb);eye=[]
    for c in np.unique(lb[used]):
        q=m.P[used[lb[used]==c]];sz=np.ptp(q,axis=0);ce=(q.min(0)+q.max(0))/2
        if .25<sz.max()<.8 and sz.min()>.5*sz.max() and ce[1]>2.4:eye.append((ce,sz/2,c))
    print('mắt ong',[(e[0].round(2),e[1].round(2)) for e in eye]);bm=np.isin(lb,[e[2] for e in eye]);m.keep(~(bm[m.F].all(1)&(m.FM==i)));m.min_(1,.35,-.35,goc=75);m.chia(3700,goc=80);m.min_(1,goc=80);P=m.P;N=m.vn();ao=m.loang(m.ao(.08,28),1);x,y,z=P.T;f=fbm(P*8);C=trondeu(m,bang(m,dict(Black='#211a1a',Orange='#ff6a14',Yellow='#ffc81f',LightBlue='#cfeefa')),2.4,1);w=np.clip(m.matv('LightBlue'),0,1);C=mix(C,hexl('#7fc4e0'),w*sm(3.0,4.0,y)*.6);C=mix(C,hexl('#ffffff'),w*(np.abs(np.sin(z*16+y*5))<.14)*.7);C=mix(C,hexl('#e8860f'),np.clip(m.matv('Yellow'),0,1)*sm(.1,-.8,N[:,1])*.6);C=C*(1+(f-.5)*.2)[:,None];C=np.clip(C*(.5+.5*sm(.1,.95,ao))[:,None],0,1);cs=mausac(m,C)
    for ce,r,_ in eye:
        s=np.sign(ce[2]);g=A(.72,-.02,s*.70);R=r.max()*1.04;m.mat_(ce,R,g,(0,1,0),'Black','Head','#c2301a',ban=1.05,con=.56,trang='#3a1410',n=16);m.mi(ce,R,g,(0,1,0),'Black','Head',hexl('#2a1f1c'),tren=.42,duoi=-.9,nghieng=-.32*s,day=1.10,mep=hexl('#0c0a0a'),n=12)
    mau=lambda b,n,wq:np.stack([hexl('#6b4a1a'),hexl('#ffe08a')]);m.long_(lambda p,n,W:m.bw('Thorax','Neck',W=W)*1.,lambda p,n:n*.5+np.c_[0*p[:,0]-.6,0*p[:,0]-.6,0*p[:,0]],.17,.030,60,mau,'Yellow',nang=.55,cach=.07,cong=.2,doan=2,seed=3)
    m.ghi(O+'khac/Wasp.glb',C,goc=68)
if __name__=='__main__':
    for k in sys.argv[1:] or list(KL)+['frog','rat','snake','spider','bee','wasp']:
        try:kl(k) if k in KL else globals()[k]()
        except Exception as e:
            import traceback;print('LỖI',k,repr(e));traceback.print_exc(limit=-3)
