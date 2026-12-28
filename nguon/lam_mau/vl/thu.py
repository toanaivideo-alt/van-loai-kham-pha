import sys;from ca import *
from mathutils import Vector
DAU=dict(p1=0)
TH=dict(
Fox=dict(p=dict(Main='#e36a22',Main_Light='#fff2e0',Grey='#30262a',Black='#141215',Eyes='#141215'),mat=['Eyes'],iris='#e0941f',t='t',mui='Black',tai=1.12,cho=1),
Husky=dict(p={'Material':'#39404c','Material.001':'#f8f6f0','Material.006':'#17161a','Material.003':'#ffffff','Material.002':'#141215'},mat=['Material.002','Material.003'],iris='#6fc3f2',t='t',mui='Material.006',tai=1.05,cho=1,sang=['Material.001'],chinh='Material'),
ShibaInu=dict(p=dict(Main='#df8430',Main_Light='#fff5e6',Black='#17161a'),mat=['Eyes_Black','Eyes_White','Eyes_Pupil'],iris='#4a2a18',t='h',mui='Black',tai=1.0,cho=1),
Stag=dict(p={'Material.003':'#ecd8b2','Material':'#9c5c2a','Material.010':'#55331d','Material.001#4':'#2a201c'},mat=['Material.011'],iris='#5a3218',t='t',sang=['Material.003'],chinh='Material',mui='Material.001#4',mg='Material.001#4'),
Horse=dict(p=dict(Main='#98552b',Hair='#1f1817',Main_Dark='#5c321b',Muzzle='#35261f',Hooves='#38322f',Main_Light='#b67946'),mat=['Eye_Black','Eye_White'],iris='#4a2a18',t='t',mui='Muzzle',sang=[],chan='#3a2219'),
Horse_White=dict(p=dict(Main='#e9e5dc',Hair='#cdbfa8',Muzzle='#a08880',Hooves='#8b7a5c',Main_Light='#f8f6f0'),mat=['Eye_Black','Eye_White'],iris='#4a3a2c',t='h',mui='Muzzle',sang=[],chan='#b8b2aa'),
Donkey=dict(p=dict(Main_Light='#f3ede2',Main='#8b8682',Hair='#2b2627',Muzzle='#2a2423',Hooves='#2f2a28',Main_Dark='#3a3435'),mat=['Eye_Dark','Eye_White'],iris='#4a2f1c',t='h',mui='Muzzle',tai=1.10),
Bull=dict(p=dict(Main='#33271f',Muzzle='#6d5449',Hooves='#3a2f28',Main_Light='#7d6756',Horns='#e8dbb0'),mat=['Eye_Black','Eye_White'],iris='#7a3a18',t='d',mui='Muzzle',vai=.12,sang=[]),
Cow=dict(p=dict(Main='#ad5b28',Main_Light='#fcf2e0',Muzzle='#eba594',Hooves='#574430',Horns='#eadfb8'),mat=['Eye_Black','Eye_White'],iris='#4a2a18',t='h',mui='Muzzle'),
Alpaca=dict(p=dict(Main_Light='#e2c190',Main='#c08c52',Main_Dark='#4a3a34',Muzzle='#231d1e',Hooves='#2c2725',Eyes_Black='#141215'),mat=['Eyes_Black','Eyes_White'],iris='#3a2418',t='n',mui='Muzzle',sang=['Main_Light']),
)
def thu1(ten,dich):
    q=TH[ten];m=Mau(G+f'thu/{ten}.glb');S=m.size;K=S/5.55;ma=q['mat'];v=m.P[np.unique(m.F[m.FM==m.mats.index(ma[0])])];v=v[v[:,0]>.02*K]
    hz=m.bp['Head'];v=v[np.linalg.norm(v-np.median(v,0),axis=1)<.35*K];e0=v.min(0);e1=v.max(0);hh=(e1-e0)/2;eR=1.52*max(hh[1],hh[2]);ec=A(e1[0]-.6*eR,(e0[1]+e1[1])/2,(e0[2]+e1[2])/2);bo(m,*ma)
    taib=[b for b in m.bn if b.startswith('Ear')];chinh=q.get('chinh','Main');sang=q.get('sang',['Main_Light']);sac_m=[i for i,n in enumerate(m.mats) if n in('Horns','Hooves')]
    sac=lambda s:(s.bw(*taib)[s.F].mean(1)>.45 if taib else np.zeros(len(s.F),bool))|np.isin(s.FM,sac_m)
    P=m.P;cho=q.get('cho')
    if taib and q.get('tai',1)!=1:
        for sd in'LR':
            w=np.clip(m.bw(*[b for b in taib if b.endswith(sd)]),0,1);b=m.bp['Ear1.'+sd];g=b+(P-b)*q['tai'];s_=1 if sd=='L' else -1;w=w*sm(.0,.05*K,s_*P[:,0]);m.P=P=P+(g-P)*w[:,None]
    if q.get('vai'):w=np.clip(m.bw('FrontShoulder.L','FrontShoulder.R','Torso3','Neck1','Neck2'),0,1)*sm(.35,.6,P[:,1]/P[:,1].max());P[:,0]*=1+q['vai']*w;P[:,1]+=.035*S*w*sm(.6,.85,P[:,1]/P[:,1].max())*(1-m.bw('Neck2'))
    m.min_(1,.3,-.31,goc=60,sac=sac(m));m.chia(dich,goc=75);m.min_(3,goc=80,sac=sac(m))
    P=m.P
    if ten=='Alpaca':      # len bông
        n0=m.vn();len_=np.clip(m.loang(m.matv('Main','Main_Light'),2),0,1);P+=n0*((fbm(P*5.2)-.42)*.16*len_*(P[:,1]>1.2))[:,None]
    N=m.vn();ao=m.loang(m.ao(.15,32),1);x,y,z=P.T;H=y.max();f=fbm(P*A(9,9,3.2)/K);head=m.bw('Head');ear=m.bw(*taib) if taib else x*0;tail=m.bw(*[b for b in m.bn if b.startswith('Tail')]);leg=m.bw(*[b for b in m.bn if 'LowerLeg' in b or b.startswith('FF')])
    B=bang(m,q['p']);C=trondeu(m,B,1.6,2 if ten!='Cow' else 1);L=np.clip(m.loang(m.matv(*sang),2),0,1) if sang else x*0;hair=m.matv('Hair') if 'Hair' in m.mats else x*0;horn=m.matv('Horns') if 'Horns' in m.mats else x*0;hoof=m.matv('Hooves') if 'Hooves' in m.mats else x*0
    nor=(1-hair)*(1-horn)*(1-hoof);t=np.clip(sm(-.2,.95,N[:,1])*.85+(f-.5)*.6,0,1);C=C*(1-(.42 if ten!='Horse_White' else .12)*sm(.2,1,t)*nor*(1-L*.7)*(1-ear))[:,None]
    under=np.clip(sm(.0,-.8,N[:,1])*(1-head*.6)*nor*(1-leg),0,1);C=mix(C,np.minimum(C*1.6+.07,1),under*.55)
    if 'chan' in q:C=mix(C,hexl(q['chan']),leg*sm(.26*H,.12*H,y)*nor*.8)
    zt=P[head>.5][:,2].max();Lh=zt-hz[2];mz=head*sm(zt-.42*Lh,zt-.15*Lh,z)
    if ten=='Cow':
        n_=noise(P*1.05+40);vet=sm(.56,.60,n_+.10*sm(.2,-.8,N[:,1]))*(1-head)*(1-leg)*nor;C=mix(C,hexl('#fcf2e0')*(.8+.2*t)[:,None],vet)
    if ten=='Donkey':
        C=mix(C,hexl('#2b2627'),np.exp(-(np.abs(x)/(.055*K))**2)*sm(.6,.95,N[:,1])*nor*.85);C=mix(C,hexl('#2b2627'),np.exp(-((z-1.02)/.075)**2)*sm(.45*H,.62*H,y)*(1-head)*(1-m.bw('Neck3'))*(np.abs(x)<.62)*.75)
    if ten.startswith('Horse'):
        if ten=='Horse':
            C=mix(C,hexl('#fbf4ea'),sm(.085,.055,np.abs(x))*head*sm(.2,.6,N[:,2]+N[:,1]*.5)*(z<zt-.12*Lh)*(z>hz[2]+.1)*(1-hair)*.95)
            for a,b in((1,1),(-1,-1)):C=mix(C,hexl('#fbf4ea'),leg*sm(.17*H,.13*H,y)*(x*a>0)*((z>0) if b>0 else (z<0))*nor*(1-hoof))
        else:C=mix(C,hexl('#9d9a98'),sm(.52,.62,noise(P*5.2+8))*(1-head)*sm(.35*H,.55*H,y)*(1-hair)*.45)
        so=.5+.5*np.sin(P[:,1]*55+P[:,2]*20);C=C*(1-.30*hair*so)[:,None]
    if ten=='Fox':C=mix(C,hexl('#fff2e0'),m.loang(m.matv('Grey'),1)*sm(.95,1.25,y)*(1-ear)*.95);C=mix(C,hexl('#fff6ea'),tail*sm(-2.55,-2.85,z))
    if ten in('Husky','ShibaInu'):
        for s in(1,-1):C=mix(C,hexl('#fffaf0'),np.exp(-(((P-A(s*(ec[0]*.62),ec[1]+1.65*eR,ec[2]+.6*eR))/A(.06,.045,.09))**2).sum(1))*.95*head)
    if ten=='Stag':C=mix(C,hexl('#fbf1da'),sm(-1.1,-1.55,z)*sm(-.05,-.75,N[:,2])*sm(1.7,2.0,y)*.95);C=mix(C,hexl('#5b3a24'),L*sm(2.1,3.2,y)*(1-head)*sm(.3,.9,f)*.55)
    if ten=='Bull':C=mix(C,hexl('#a08872'),np.exp(-((z-(zt-.22*Lh))/(.10*Lh))**2)*head*.75);C=mix(C,hexl('#5a3f2c'),sm(.3,.9,f)*(1-head)*sm(.5,1,N[:,1])*.35)
    if horn.any():
        tiph=sm(.75,1.14,np.abs(x));C=mix(C,hexl('#3a2f26'),horn*tiph*.9);C=C*(1-.22*horn*(np.sin(np.abs(x)*42)>.3)*(1-tiph))[:,None]
    if taib:C=mix(C,hexl('#e0a897'),ear*sm(.35,.8,N[:,2])*(L if sang else .8)*.55)
    for s in(1,-1):   # vòng sáng mềm quanh mắt với thú hiền
        if ten in('Donkey','Horse','Cow','Stag','Alpaca'):C=mix(C,np.minimum(C*1.6+.08,1),sm(3.0*eR,1.5*eR,np.linalg.norm(P-ec*A(s,1,1),axis=1))*.55*head)
    C=np.clip(C*(.45+.55*sm(.1,.95,ao))[:,None]*(1+(f-.5)*.15)[:,None],0,1)
    if ten=='Horse_White' or ten=='Husky':C=np.clip(C,.0,.92)
    cs=mausac(m,C);mau=lambda b,n,w:np.stack([cs(b)[0]*.84,np.minimum(cs(b)[0]*1.4+.012,1)]);wd=lambda W,*n:m.bw(*[k for k in n if k in m.B],W=W);cot=lambda p,v:0*p[:,0]+v
    LL=lambda loc,h,d,r,n,mt,sd,**k:m.long_(loc,h,d*K,r*K,n,mau,mt,cach=k.pop('cach',.06)*K,seed=sd,doan=2,**k)
    neck=['Neck1','Neck2','Neck3'];tails=[b for b in m.bn if b.startswith('Tail')]
    if cho:
        dl=dict(Fox=.33,Husky=.24,ShibaInu=.20)[ten]
        LL(lambda p,n,W:(wd(W,*neck)+.4*wd(W,'Torso3'))*(p[:,2]<hz[2]+.05)*(p[:,1]>.45*H),lambda p,n:np.c_[p[:,0]*.35,cot(p,-.75),cot(p,-.7)],dl,.046,dict(Fox=80,Husky=105,ShibaInu=100)[ten],chinh,3,nang=.36,cong=.13)
        LL(lambda p,n,W:wd(W,'Head')*(p[:,2]<hz[2]+.12)*(p[:,2]>hz[2]-.2)*(np.abs(p[:,0])>.15*K)*(p[:,1]<ec[1]),lambda p,n:np.c_[np.sign(p[:,0])*.5,cot(p,-.5),cot(p,-1)],dl*.8,.040,34,sang[0],8,nang=.30,cach=.045)
        if ten=='Fox':hd=lambda p,n:np.c_[n[:,0]*.25,n[:,1]*.25,cot(p,-1)]
        else:
            tb=np.array([m.bp[b] for b in tails]);TT=cKDTree(tb);dv=np.gradient(tb,axis=0);hd=lambda p,n:U(dv[TT.query(p)[1]])+n*.25
        LL(lambda p,n,W:wd(W,*tails[1:]),hd,dict(Fox=.40,Husky=.30,ShibaInu=.22)[ten],.056,dict(Fox=120,Husky=95,ShibaInu=90)[ten],chinh,11,nang=.32,cach=.055)
        LL(lambda p,n,W:sm(-.35,-.8,n[:,1])*(p[:,1]>.35*H)*(np.abs(p[:,2])<.75*K),lambda p,n:np.c_[cot(p,0),cot(p,-.3),cot(p,-1)],.17,.042,24,sang[0],13,nang=.2,cach=.08)
        for s,c in((1,'L'),(-1,'R')):vuot(m,0,'FF.'+c,'FFB.'+c,q['mui'],K*1.05)
    if ten=='Stag':
        LL(lambda p,n,W:(wd(W,*neck)+.45*wd(W,'Torso3'))*(p[:,2]<hz[2]+.1)*(p[:,2]>.7)*(p[:,1]>1.9),lambda p,n:np.c_[p[:,0]*.3,cot(p,-1),cot(p,-.45)],.40,.052,130,'Material.003',3,nang=.33,cong=.14,cach=.062)
        LL(lambda p,n,W:wd(W,*tails)*(p[:,2]<-1.45),lambda p,n:np.c_[n[:,0]*.3,cot(p,-.8),cot(p,-.6)],.24,.045,30,'Material.003',5,nang=.3,cach=.045)
        pa=[i for i,n_ in enumerate(m.j['nodes']) if m.cung[0] in n_.get('children',[])][0];hw=m.wm[pa][:3,3]
        def sung(Pw,Nw):
            hc=hw;d=np.linalg.norm(Pw-hc,axis=1);d/=d.max();return mix(hexl('#4a3222'),hexl('#f1e2bd'),sm(.35,.95,d))*(.72+.4*noise(Pw*9))[:,None]
        m.mauc=sung
    if ten in('Horse','Horse_White','Donkey'):
        gm=lambda p,W:(m.FM==m.mats.index('Hair'))*1.;lua=ten=='Donkey'
        LL(lambda p,n,W:gm(p,W)*(p[:,2]>.2)*(p[:,2]<hz[2]+.18),(lambda p,n:np.c_[np.sign(p[:,0]+.001)*.25,cot(p,1.),cot(p,-.35)]) if lua else (lambda p,n:np.c_[cot(p,1.)*np.where(p[:,0]>-.03,1,.35),cot(p,-.9),cot(p,-.35)]),.24 if lua else .46,.040,60 if lua else 120,'Hair',3,nang=.75 if lua else .30,cong=.1 if lua else .30,cach=.035)
        LL(lambda p,n,W:gm(p,W)*(p[:,2]>hz[2]+.1),lambda p,n:np.c_[p[:,0]*.8,cot(p,-.35),cot(p,1)],.30,.036,22,'Hair',5,nang=.40,cong=.35,cach=.03)
        LL(lambda p,n,W:gm(p,W)*(p[:,2]<-1.),lambda p,n:np.c_[n[:,0]*.18,cot(p,-1),n[:,2]*.18-.06],.58 if not lua else .40,.048,80 if not lua else 46,'Hair',7,nang=.16,cong=.05,cach=.05)
    if ten in('Bull','Cow'):
        LL(lambda p,n,W:wd(W,'Head')*(p[:,1]>4.0)*(np.abs(p[:,0])<.30)*(p[:,2]>hz[2]-.25),lambda p,n:np.c_[p[:,0]*1.2,cot(p,-.3),cot(p,1)],.24,.040,36,chinh,3,nang=.40,cong=.35,cach=.045)
        tz=tails[-1];LL(lambda p,n,W:wd(W,tz)*(p[:,1]<np.percentile(m.P[m.bw(*tails)>.5][:,1],38)),lambda p,n:np.c_[n[:,0]*.2,cot(p,-1),n[:,2]*.2],.34,.040,40,chinh,5,nang=.2,cach=.03)
        if ten=='Bull':LL(lambda p,n,W:wd(W,'Neck1','Neck2','Torso3')*sm(.55,.9,n[:,1]),lambda p,n:np.c_[p[:,0]*.3,cot(p,-.1),cot(p,-1)],.20,.044,46,chinh,9,nang=.3,cach=.085)
    if ten=='Alpaca':
        LL(lambda p,n,W:wd(W,'Head')*(p[:,1]>4.86)*(np.abs(p[:,0])<.2)*(p[:,2]<2.1),lambda p,n:np.c_[p[:,0]*2,cot(p,.5),cot(p,.55)],.26,.055,46,'Main',3,nang=.55,cong=.4,cach=.05)
        LL(lambda p,n,W:(wd(W,*neck,'Torso3','Torso2','Torso','Back'))*(p[:,1]>1.75),lambda p,n:np.c_[n[:,0]*.4,cot(p,-1),cot(p,-.3)],.15,.055,110,'Main',5,nang=.6,cong=.25,cach=.13)
    # mắt, mí, miệng, mũi
    ban,con,tren,ng=dict(d=(.80,.34,.36,.30),n=(1.0,.60,.80,-.05),h=(.98,.55,.58,-.08),t=(.95,.46,.66,.02))[q['t']]
    if ten=='Husky':ban,con=.86,.30
    ow=ma[0];ew=ma[1] if len(ma)>1 else None
    for s in(1,-1):
        c=ec*A(s,1,1);g=A(s*.70,.04,.66);up=A(0,1,-.13);lc=cs((c+A(s*.6,.9,-.3)*eR)[None])[0]
        m.mat_(c,eR,g,up,ow,'Head',q['iris'],ban=ban,con=con,glint=0 if ew else 1,n=18)
        if ew:chop(m,c,eR,g,up,ew,'Head')
        m.mi(c,eR,g,up,chinh,'Head',np.maximum(lc*.75,.01),tren=tren,duoi=-.88,nghieng=ng*s,day=1.11,mep=hexl('#0e0b0b'),n=14)
        if len(ma)>2:                       # viền mắt dùng vật liệu con ngươi
            R_=U(np.cross(up,U(g)));u_=np.cross(U(g),R_)
            for a in(.86,.98):non(m,c+(R_*(s)*a+u_*.28+U(g)*.30)*eR*1.02,R_*s+u_*.5,.06*K,.013*K,hexl('#141012'),ma[2],'Head',4)
    bv=m.bvh();ray=lambda o,d:(lambda h:None if h[0] is None else np.array(h[0]))(bv.ray_cast(Vector(o),Vector(d)))
    def hai(zz,xx):
        a=ray((xx,hz[1]+S,zz),(0,-1,0));return None if a is None else (ray((xx,hz[1]-.35*S,zz),(0,1,0)),a)
    mm=q.get('mg',q['mui'])
    for s in(1,-1):
        pt=[]
        for k in np.linspace(.12,.50 if cho else .40,6):
            zz=zt-k*Lh;h=hai(zz,s*.02*K)
            if h and h[0] is not None and h[1][1]-h[0][1]<.34*S:pt.append((s*S*.3,h[0][1]+(h[1][1]-h[0][1])*(.27+.10*max(0,k-.30)),zz))
        if len(pt)>=3:m.net(pt,.0016*S,np.clip(cs(A(0,pt[1][1],pt[1][2])[None])[0]*.12,.003,.05),mm,noi=.0026,m=13,tia=(-s,0,0))
    if cho:
        h=hai(zt-.03*Lh,0);yy=h[0][1]+(h[1][1]-h[0][1])*.72 if h and h[0] is not None else hz[1];p=ray((0,yy,zt+S),(0,0,-1));p=p if p is not None else A(0,yy,zt)
        cau(m,p-A(0,-.004,.012)*K,A(.076,.056,.048)*K,hexl('#17161a'),q['mui'],'Head')
        for s in(1,-1):cau(m,p+A(s*.033,-.004,.030)*K,A(.015,.012,.010)*K,hexl('#040405'),q['mui'],'Head',8,5)
    else:
        for s in(1,-1):
            zz=zt-.10*Lh;h=hai(zz,s*.02*K)
            if h and h[0] is not None:
                yy=h[0][1]+(h[1][1]-h[0][1])*.70;p=ray((s*.055*S*.55,yy,zt+S),(0,0,-1))
                if p is not None and p[2]>zt-.3*Lh:cau(m,p,A(.026,.020,.018)*K,hexl('#0b0808'),q['mui'],'Head',8,5)
    return m,C,sac
def thu(ten):
    d=9600
    for _ in range(5):
        m,C,sac=thu1(ten,d);tot=m.dem()+(sum(m.j['accessors'][p['indices']]['count']//3 for i in m.cung for p in m.j['meshes'][m.j['nodes'][i]['mesh']]['primitives']))
        if tot<=21900:break
        d-=(tot-21600)/DAY
    m.ghi(O+f'thu/{ten}.glb',C,goc=62,sac=sac,gocsac=45)
if __name__=='__main__':
    for k in sys.argv[1:] or list(TH):
        try:thu(k)
        except Exception as e:
            import traceback;print('LỖI',k,repr(e));traceback.print_exc(limit=-3)
