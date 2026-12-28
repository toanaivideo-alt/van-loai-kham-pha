import sys;from lam import *
from scipy.spatial import cKDTree
# tính: d dữ, n nhát, h hiền, t tò mò
CA=dict(
Anglerfish=dict(p=dict(Teeth='#f4ead0',Fins='#c9b48a',Main='#5a2118',Light='#8ffcff',_Light='#93402c'),iris='#ffd23a',t='d',m=0),
ArmoredCatfish=dict(p=dict(_Light='#6b5a48',_Main='#33302f'),iris='#d9a13a',t='h',rau=1,dom=('#b99a6a',.60,3.4)),
Betta=dict(p=dict(Main='#1f49c8',Fins='#e0202c'),iris='#43c7e8',t='d',tip='#7b2bd0'),
BlackLionFish=dict(p=dict(Dark='#2a2224',Main='#1a181b',Light='#f0ece4'),iris='#e23b2e',t='d',m=1),
Blobfish=dict(p=dict(Main='#eaa3a0',Light='#c97f86'),iris='#7a4a3a',t='h',buon=1),
BlueGoldfish=dict(p={'Fins':'#2b57e0','Material.016':'#d8e6ff','Main':'#3a63d8','Light':'#8fc0ff'},iris='#ffc93a',t='t',tip='#a8c8ff'),
BlueTang=dict(p=dict(Dark='#16182c',Fins='#ffd21f',Main='#1c5cff'),iris='#ffb02e',t='t'),
ButterflyFish=dict(p=dict(Dark='#f3efe2',Light='#ffc21a',Main='#fbf7ea'),iris='#2a2622',t='n',danmat='#1b1a1e'),
CardinalFish=dict(p=dict(Fins='#d93a2b',Main='#b02224',Light='#fbeadb'),iris='#ffd34d',t='n',tip='#ffb08a'),
Clownfish=dict(p=dict(Main='#ff6a14',Dark='#1a1718',Light='#fffaf0'),iris='#ff9d2b',t='t'),
CoralGrouper=dict(p=dict(Main='#e6361c',Fins='#ff8a4a'),iris='#ffcf3a',t='d',dom=('#5fd4ff',.70,4.2),tip='#3f8be0'),
Cowfish=dict(p=dict(Dark='#e2b11c',Main='#ffd42e',Light='#fff1a8'),iris='#4fb7d8',t='h',dom=('#5ac8e8',.72,4.4)),
Flatfish=dict(p=dict(Light='#ecd9bd',Teeth='#f7efda',Main='#7d2417',Fins='#5c1a12'),iris='#ffb52e',t='d',m=0),
FlowerHorn=dict(p=dict(Main='#e3364b',Fins='#ffb45a',Dark='#4a5a86'),iris='#ff5a2a',t='t',dom=('#6fe0ff',.72,4.6),tip='#6fe0ff'),
GoblinShark=dict(p=dict(Dark='#5d5a66',Main='#b58f98',Light='#e6c9c9'),iris='#d9dfe6',t='d'),
Goldfish=dict(p={'Fins':'#ffc06a','Material.016':'#ffe9c4','Main':'#ff8a1a','Light':'#fff0c8'},iris='#ffd34d',t='t',tip='#fff1dc'),
Humphead=dict(p=dict(Dark='#1d5a62',Fins='#2fa08f',Main='#2f8f7a'),iris='#ffb52e',t='h',dom=('#8fe6c0',.66,3.8),tip='#a7e45a'),
Lionfish=dict(p=dict(Fins='#e7b98a',Main='#c4331c',Light='#fff2e4'),iris='#ffb52e',t='d',tip='#c4331c'),
MandarinFish=dict(p=dict(Main='#ff7a14',Light='#12b5c9',Dark='#1b48d6'),iris='#e23b2e',t='t'),
MoorishIdol=dict(p=dict(Main='#fff0a0',Dark='#17161b'),iris='#ffb52e',t='t'),
ParrotFish=dict(p=dict(Fins='#19b6f0',Light='#ff5f93',Main='#14bfa0',Teeth='#f3f6ec'),iris='#ff9d2b',t='t',tip='#ff8ac0'),
Piranha=dict(p=dict(Main='#4a5672',Light='#e2411f',Fins='#c2b48e',Teeth='#fbf6e6'),iris='#e8261c',t='d',m=0,tip='#4a5672',lap=1),
Puffer=dict(p=dict(Pufferfish_Main='#d8b95a',Pufferfish_Light='#fff6dc',Black='#2b2118'),iris='#3fb6a8',t='n',m=0,dom=('#7a5a22',.64,3.2)),
RedSnapper=dict(p=dict(Fins='#ff9a7a',Main='#e0303a',Light='#ffd9cc'),iris='#ff5a2a',t='t',tip='#ffd2b8'),
RoyalGramma=dict(p=dict(Light='#ffd21f',Main='#9a25c9',Fins='#6a1aa0'),iris='#ffd34d',t='n',tip='#e6a0ff'),
Sunfish=dict(p=dict(Main='#a9b3b8',Dark='#5d6b74'),iris='#3a4650',t='h',dom=('#dfe6e4',.60,2.4)),
Swordfish=dict(p=dict(Light='#eef3f4',Main='#3f6ea0',Dark='#1d2f52'),iris='#e9eef2',t='d',lap=1),
Tang=dict(p=dict(Dark='#1b1d2b',Main='#2f7dff',Light2='#f4f8fb',Light='#ffc21a'),iris='#ff9d2b',t='t'),
Tetra=dict(p=dict(Fins='#d8e4e2',Light='#ff2a2a',Main='#8aa0a0'),iris='#2fd0ff',t='n',soc='#19e0ff'),
Tuna=dict(p=dict(Dark='#c9d3d8',Main='#dfe7ea',Top='#1d4a86',Fins='#ffd02e'),iris='#20262c',t='d',lap=1),
Turbot=dict(p=dict(Fins='#8f7c4a',Main='#74683c',Teeth='#f4ecd2'),iris='#ffb52e',t='d',m=0,dom=('#3f3a22',.60,3.8)),
YellowTang=dict(p=dict(Main='#ffd91f',Fins='#ffb800'),iris='#3a2a16',t='t'),
ZebraClownFish=dict(p=dict(Main='#1b191c',Light='#fffaf0'),iris='#ff9d2b',t='t'),
Koi=dict(p=dict(Main='#ee3512',Fins='#ffb27a',Light='#fff6ea',Dark='#1c1b22'),iris='#e8a02a',t='h',rau=1,tip='#fff0e0',koi=1))
def bang(m,p):
    r=[]
    for n in m.mats:
        k=[q for q in sorted(p,key=len,reverse=True) if n==q or n.endswith(q)];r.append(hexl(p[k[0]]) if k else m.matc[m.mats.index(n)])
    return np.array(r)
def trondeu(m,B,mu=2.2,it=1):
    Wk=np.stack([m.matv(n) for n in m.mats],1);Wk=np.clip(m.loang(Wk,it),0,1)**mu;Wk/=np.maximum(Wk.sum(1,keepdims=True),1e-9);return Wk@B
def catuoi(ten,dich=2700):
    q=CA[ten];m=Mau(G+f'ca/{ten}.glb');ei=m.mats.index('Eyes');v=m.P[np.unique(m.F[m.FM==ei])];v=v[v[:,0]>0];c0=(v.min(0)+v.max(0))/2;r0=(v.max(0)-v.min(0))/2;bo(m,'Eyes');S=m.size
    sh=m.mongm();fv=np.unique(m.F[sh]);rang=[i for i,n in enumerate(m.mats) if 'Teeth' in n];cung=lambda s:np.isin(s.FM,rang)
    lk=np.zeros(len(m.P),bool);u,fe,c_n,h1,h2=m.edges();lk[u[c_n!=2].ravel()]=1        # giữ hốc mắt và mép vây
    P0=m.P.copy();m.min_(1,.35,-.3,goc=80);m.P[lk]=P0[lk];m.chia(dich,goc=82,al=.5,mask=lambda s:~cung(s));m.min_(2,goc=85,sac=cung)
    sh=m.mongm();vf=np.zeros(len(m.P),bool);vf[np.unique(m.F[sh])]=1;vb=np.zeros(len(m.P),bool);vb[np.unique(m.F[~sh])]=1;Tb=cKDTree(m.P[vb]);dd_,ii=Tb.query(m.P);Nb=m.vn()[vb][ii];ce_=c0*A(1,1,1);gm=np.minimum(np.linalg.norm((m.P-ce_)/r0,axis=1),np.linalg.norm((m.P-ce_*A(-1,1,1))/r0,axis=1))<2.2;e_=vf&~vb&~gm;lun=.020*S*sm(.055*S,.012*S,dd_)*e_;m.P-=Nb*lun[:,None]      # cắm chân vây vào thân
    sh=m.mongm()|sh;m.haimat(sh);fv=np.zeros(len(m.P),bool);fv[np.unique(m.F[np.r_[sh,np.ones(len(m.F)-len(sh),bool)]])]=1
    fins=m.matv(*[n for n in m.mats if 'Fins' in n]) if any('Fins' in n for n in m.mats) else np.zeros(len(m.P));P=m.P;N=m.vn();ao=m.loang(m.ao(.09,28),1);x,y,z=P.T
    than=~fv&(fins<.5);va=np.clip(m.loang((~than).astype(float),1),0,1);T=cKDTree(P[than]);d=T.query(P)[0]/S;t=sm(.0,.20,d)
    B=bang(m,q['p']);C=trondeu(m,B);f=fbm(P*(1.6*5.5/S)+3)
    if q.get('koi'):
        do,cam,trang,den=hexl('#d8240f'),hexl('#ff6a1c'),hexl('#fff6ea'),hexl('#1c1b22');R=m.loang(m.matv('Koi_Main'),2);D=m.loang(m.matv('Koi_Dark'),2);k=sm(.40,.56,R+(f-.5)*.55);Cb=mix(mix(trang,hexl('#ffd9b8'),.1),mix(cam,do,sm(.3,.8,f)),k);Cb=mix(Cb,den,sm(.42,.6,D+(noise(P*2.6+11)-.5)*.6)*.95);C=mix(Cb,C,va)
    if q.get('dom'):
        h,ng,fr=q['dom'];C=mix(C,hexl(h),sm(ng,ng+.07,noise(P*fr*5.5/S+17))*(~fv)*.85)
    if q.get('soc'):C=mix(C,hexl(q['soc']),np.exp(-((y-(c0[1]+.05*S*0))/(.028*S))**2)*(~fv)*(z<c0[2])*.95)
    nb=than.astype(float);C=C*(1-.30*sm(.25,1,N[:,1])*nb)[:,None];C=mix(C,np.minimum(C*1.5+.06,1),sm(-.15,-.9,N[:,1])*nb*.65)
    vay=np.abs(np.sin(z*46/S+np.floor(y*30/S)*np.pi/2));C=C*(1-.10*(vay>.82)*nb*(z<c0[2]-r0[2]))[:,None]
    tia=.5+.5*np.sin(np.arctan2(y,-(z+S*.15))*34);tp=hexl(q['tip']) if 'tip' in q else np.minimum(C*1.45+.08,1);C=mix(C,mix(C*.86,tp,t*.75)*(.80+.26*tia)[:,None],va)
    if 'Light' in m.mats:C=np.where((m.matv('Light')>.4)[:,None],hexl('#a8ffff'),C)
    for s in(1,-1):
        if q['t'] in'nth':C=mix(C,hexl('#ff8a7a'),np.exp(-(((P-A(s*c0[0]*.72,c0[1]-r0[1]*1.5,c0[2]+r0[2]*1.1))/(S*A(.05,.032,.05)))**2).sum(1))*.45*nb*sm(.04,.25,C.mean(1)))
        if q.get('danmat'):C=mix(C,hexl(q['danmat']),sm(.030*S,.020*S,np.abs(z-c0[2]))*nb*.95)
    C=np.clip(C*(.55+.45*sm(.1,.95,ao))[:,None],0,1);cs=mausac(m,C);main=[n for n in m.mats if n.endswith('Main')][0]
    bone='Main1';t_=q['t'];ban,con,tren,ng=dict(d=(.74,.32,.42,.30),n=(1.02,.66,.99,0),h=(.88,.50,.55,-.06),t=(.92,.54,.78,0))[t_];eb=r0.copy();eb[0]=max(eb[0],eb[1]*.85);cc=c0.copy()-A(eb[0]-r0[0],0,0)*.6;lo=False;cc=c0+A(.10*r0[0],.0,.03) if lo else cc;eb=eb*(1.13 if lo else 1)
    ir=q['iris']
    for s in(1,-1):
        c=cc*A(s,1,1);g=A(s*.82,.05,.57);m.mat_(c,eb*1.015,g,(0,1,0),'Eyes',bone,ir,ban=ban,con=con,vien=.12,n=16)
        if tren<.98:lc=cs((c+A(s*.3,1.1,-.5)*eb)[None])[0]*.8;m.mi(c,eb*1.015,g,(0,1,0),main,bone,lc,tren=tren,duoi=-.99,nghieng=ng*s,day=1.05,mep=lc*.35,n=12)
    dd=lambda h,k=.3:np.maximum(hexl(h)*k,.004)
    # miệng, nắp mang, lỗ mũi: dò mặt da bằng tia
    from mathutils import Vector
    bv=m.bvh();zf=lambda xx,yy:(lambda h:h[0][2] if h[0] is not None else None)(bv.ray_cast(Vector((xx,yy,S*2)),Vector((0,0,-1))))
    ys=np.linspace(c0[1]-1.6*r0[1],c0[1]+r0[1],40);zz=[(zf(0,a) if zf(0,a) is not None else -9e9) for a in ys];it=int(np.argmax(zz));yt=ys[it];zt=zz[it];toi=np.clip(cs(A(0,yt,zt)[None])[0]*.22,.003,.2)
    if q.get('m',1):
        ym=yt-.018*S;w_=0
        for a in np.linspace(.01,.2,20)*S:
            h=zf(a,ym)
            if h is not None and h>zt-.10*S:w_=a
        w_=max(min(w_*.85,.085*S),.02*S);sg=-1 if (t_=='d' or q.get('buon')) else 1;pt=[(a*w_,ym+sg*.022*S*abs(a)**2-(0 if sg>0 else -.006*S),zt+.02*S) for a in np.linspace(-1,1,9)];m.net(pt,.0045*S,toi,main,noi=.0026,m=15,tia=(0,0,-1))
        for s in(1,-1):
            h=zf(s*.032*S,yt+.05*S)
            if h is not None and h>zt-.14*S:cau(m,(s*.032*S,yt+.05*S,h),(.0065*S,.005*S,.004*S),toi,main,bone,7,4)
    zg=c0[2]-r0[2]*1.75
    for s in(1,-1):m.net([(s*S,c0[1]+r0[1]*(1.0-2.4*a),zg-.030*S*np.sin(a*np.pi)) for a in np.linspace(0,1,6)],.0042*S,np.clip(cs(A(s*c0[0],c0[1]-.3*r0[1],zg)[None])[0]*.30,.002,.3),main,noi=.0022,m=11,tia=(-s,0,0))
    if q.get('rau'):
        for s in(1,-1):
            h=zf(s*.055*S,yt-.03*S)
            if h is not None:non(m,(s*.055*S,yt-.03*S,h-.01*S),(s*.8,-.65,.25),.075*S,.0075*S,cs(A(s*.055*S,yt-.03*S,h)[None])[0]*.9,main,bone,5,cong=.25,doan=3)
    return m,C,cung
def ca1(ten):
    d=3300
    for _ in range(6):
        m,C,cung=catuoi(ten,d)
        if m.dem()<=9400:break
        d-=int((m.dem()-9200)/DAY*.85)
    m.ghi(O+f'ca/{ten}.glb',C,goc=68,sac=cung,gocsac=30)
# cá lớn không có mắt sẵn: (tỉ lệ dọc thân, cao, cỡ mắt)
CL=dict(Shark=dict(p=dict(Bottom='#f2f5f3',Top='#4d7f9e'),e=(.135,.60,.017),iris='#1b2228',t='d',mg=(.045,.13,.24,-.02)),
Dolphin=dict(p=dict(Bottom='#f4f6f6',Top='#6d8fb0'),e=(.185,.47,.020),iris='#3a2a22',t='t',mg=(.02,.15,.34,.03)),
Whale=dict(p=dict(Top='#4c6fae',Bottom='#fbeecb'),e=(.25,.40,.021),iris='#2c4a7a',t='h',mg=(.03,.21,.46,.012)),
Manta_ray=dict(p=dict(Top='#2f5f9e',Bottom='#fbfbf6'),e=(.115,.55,.016),iris='#ffcf5a',t='h',mg=None,dom=('#cfe6ff',.70,3.0)),
Fish1=dict(p=dict(Bottom='#f4f8f2',Top='#ff9a6a',Fins='#ffe08a'),e=(.085,.58,.030),iris='#3a86c8',t='t',mg=(.004,.045,.42,.012)),
Fish2=dict(p=dict(Body='#2f55ff',Fins='#ffd84a',Front='#8fc9ff'),e=(.135,.62,.034),iris='#ffb52e',t='t',mg=(.004,.05,.42,.012)),
Fish3=dict(p=dict(Outline='#1b1719',Body='#ff6512',Stripes='#fffaf0'),e=(.105,.60,.036),iris='#ff9d2b',t='n',mg=(.004,.055,.40,.014)))
def ca2(ten):
    q=CL[ten];m=Mau(G+f'ca/{ten}.glb');S=m.size;zM,zm=m.P[:,2].max(),m.P[:,2].min();L=zM-zm;m.min_(1,.2,-.2,goc=60);m.chia(3300,goc=78);m.min_(3,goc=82);P=m.P;N=m.vn();ao=m.loang(m.ao(.08,30),1);x,y,z=P.T;C=trondeu(m,bang(m,q['p']),2.0,2 if ten in('Shark','Dolphin','Whale','Manta_ray') else 1);f=fbm(P*8/S)
    if q.get('dom'):h,ng,fr=q['dom'];C=mix(C,hexl(h),sm(ng,ng+.06,noise(P*fr*5.5/S+5))*sm(.3,.7,N[:,1])*.9)
    if ten=='Whale':C=mix(C,hexl('#cfe0f4'),sm(.70,.76,noise(P*22/S+9))*sm(0,.5,N[:,1])*.6);C=C*(1-.18*(np.sin(x*95/S)>.55)*sm(-.2,-.7,N[:,1])*(z>0))[:,None]
    C=C*(1-.34*sm(.2,1,N[:,1]))[:,None]*(1+(f-.5)*.18)[:,None];C=mix(C,np.minimum(C*1.4+.05,1),sm(-.1,-.9,N[:,1])*.5);C=np.clip(C*(.55+.45*sm(.1,.95,ao))[:,None],0,1);cs=mausac(m,C)
    from mathutils import Vector
    bv=m.bvh();R=lambda o,d:(lambda h:None if h[0] is None else np.array(h[0]))(bv.ray_cast(Vector(o),Vector(d)));mm=m.mats[0] if ten!='Fish3' else 'Body'
    def hai(zz,xx=0):
        a=R((xx,S,zz),(0,-1,0));b=R((xx,-S,zz),(0,1,0));return (b[1],a[1]) if a is not None and b is not None else None
    wbone=lambda p:m.W[cKDTree(P).query(p)[1]]
    f_,h_,r_=q['e'];ze=zM-f_*L;b,a=hai(ze);ye=b+(a-b)*h_;rr=r_*S;ban,con,tren,ng=dict(d=(1.0,.40,.50,.26),n=(1.0,.62,.99,0),h=(.92,.52,.55,-.05),t=(.95,.55,.80,0))[q['t']]
    if ten=='Manta_ray':
        ze=zM-f_*L*1.0
    for s in(1,-1):
        p=R((s*S,ye,ze),(-s,0,0))
        if p is None:print(ten,'không thấy chỗ đặt mắt');continue
        w=wbone(p);bo_={k:w[i] for k,i in m.B.items() if w[i]>.01};c=p-A(s*rr*.42,0,0);g=A(s*.88,.05,.46);m.mat_(c,rr,g,(0,1,0),mm,bo_,q['iris'],ban=ban,con=con,n=16)
        if tren<.98:lc=cs(p[None])[0]*.75;m.mi(c,rr,g,(0,1,0),mm,bo_,lc,tren=tren,duoi=-.95,nghieng=ng*s,day=1.10,mep=lc*.3,n=12)
        if q['mg']:
            z0,z1,hh,cg=q['mg'];pt=[]
            for k in np.linspace(0,1,7):
                zz=zM-(z0+(z1-z0)*k)*L;ha=hai(zz)
                if ha:pt.append((s*S,ha[0]+(ha[1]-ha[0])*hh+cg*L*k*k*.6,zz))
            if len(pt)>2:m.net(pt,.0032*S,np.clip(cs(p[None])[0]*.2,.003,.2),mm,noi=.0018,m=13,tia=(-s,0,0))
        if ten=='Shark':
            for k in range(4):zz=zM-(.215+.016*k)*L;ha=hai(zz);m.net([(s*S,ha[0]+(ha[1]-ha[0])*e_,zz-.004*L*np.sin(e_*3)) for e_ in np.linspace(.34,.66,5)],.0024*S,hexl('#20384a'),mm,noi=.0018,m=8,tia=(-s,0,0))
            for k in range(7):                       # răng
                zz=zM-(.055+.0095*k)*L;ha=hai(zz);p2=R((s*S,ha[0]+(ha[1]-ha[0])*.235,zz),(-s,0,0))
                if p2 is not None:non(m,p2+A(-s*.01,.03,0),(s*.12,-1,0),.0105*S,.0032*S,hexl('#fdfbf0'),mm,{k_:wbone(p2)[i] for k_,i in m.B.items()},4)
    m.ghi(O+f'ca/{ten}.glb',C,goc=66)
if __name__=='__main__':
    for k in sys.argv[1:] or list(CA)+list(CL):
        try:ca1(k) if k in CA else ca2(k)
        except Exception as e:
            import traceback;print('LỖI',k,repr(e));traceback.print_exc(limit=-2)
