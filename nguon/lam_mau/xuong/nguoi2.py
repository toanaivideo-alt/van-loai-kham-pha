from nguoi import *
def moc(V):J=khop(V);return dict(J=J,g=V[BFI][:,1].min(),co=J['neck_01'][1],vai=J['upperarm_l'][1],nguc=J['spine_03'][1],hong=J['thigh_l'][1],goi=J['calf_l'][1],mat=J['foot_l'][1])
def tayt(P,J):
    '''dọc cánh tay: 0 cổ tay, 1 khuỷu, 2 vai (chỗ khác: 9)'''
    r=np.full(P.shape[:-1],9.)
    for s,g in(('l',1),('r',-1)):
        h,e,u=J['hand_'+s],J['lowerarm_'+s],J['upperarm_'+s];k=(P[...,0]*g>u[0]*g*.98)
        a=((P-h)@(e-h))/((e-h)@(e-h));b=((P-e)@(u-e))/((u-e)@(u-e));q1=h+np.clip(a,-.9,1)[...,None]*(e-h);q2=e+np.clip(b,0,1)[...,None]*(u-e);kc=np.minimum(np.linalg.norm(P-q1,axis=-1),np.linalg.norm(P-q2,axis=-1));r=np.where(k&(kc<.95),np.where(b>0,1+b,a),r)
    return r
def bosuit(V,no=.05,tay=0,chia=0,co=0.,ten='suit',them=None,tl=.62):
    '''bộ đồ liền thân từ cổ tới mắt cá; tay=1 bọc cả bàn tay'''
    M_=moc(V);J=M_['J']
    def dk(P,W):
        q=(P[:,1]<M_['co']+.25+co)&(W[:,BI['Head']]<.35)&(P[:,1]>M_['mat']+.12)
        if not tay:q&=tayt(P,J)>-.02
        return q
    m=om(V,dk,no=no,ten=ten,chia=chia);m.tl=tl;m.M_=M_;return m
G_=lambda x,s:np.exp(-(x/s)**2)
def vet(h,c,t,sau=.10,toi=.45):
    '''khắc rãnh theo mặt nạ t'''
    return h-t*sau,c*(1-toi*t)[...,None]
@nhanvat(2,1)
def f2():
    V=nuV(.55,.3,(('asian',.55),('caucasian',.45)));m=bosuit(V,.06,tay=1);L=m.M_;J=L['J']
    def f(P,N,a):
        x,y,z=np.abs(P[...,0]),P[...,1],P[...,2];n=fbm(P*7);t=tayt(P,J);tan=t<8;c=dam('#eef2f6',.86+.22*n);h=n*.012
        ben=sm(.62,.70,x+.10*np.sin(y*1.2))*(y>L['hong']+.4)*(~tan);c=tron(c,hexv('#1f63c8')*(.85+.3*n)[...,None],ben);h=h+ben*.03
        q=sm(.0,.06,np.abs(N[...,0])-.82)*(y<L['hong']+.4)*(y>L['goi']-2.6)*~tan;c=tron(c,hexv('#1f63c8')*np.ones(3),q);
        g=sm(.30,.27,t)*1.;c=tron(c,hexv('#2a3040')*(.8+.4*n)[...,None],g);h=h+g*.03
        for yy in(L['hong']+1.05,L['nguc']+1.35,L['goi']+.75,L['goi']-.75,L['hong']-1.4):h,c=vet(h,c,G_(y-yy-.10*np.cos(x*2.2),.022)*~tan)
        for tt in(1.05,1.55,.32):h,c=vet(h,c,G_(t-tt,.012))
        h,c=vet(h,c,G_(x-.02,.018)*(z>.3)*(y>L['hong']+1.05)*~tan)
        r=np.hypot(P[...,0]-0,(y-L['nguc']-.75))*1.;k=sm(.24,.22,r)*(z>.3);v=k-sm(.17,.15,r)*(z>.3);c=tron(c,hexv('#39e0ff')*np.ones(3),k);c=tron(c,hexv('#c8d0d8')*np.ones(3),v);h=h+k*.06
        d=G_(x-.70-.10*np.sin(y*1.2)+.05,.035)*(y>L['hong']+.6)*~tan;c=tron(c,hexv('#39e0ff')*np.ones(3),d);sg=np.clip(k-v+d,0,1);goi=sm(.52,.42,np.hypot(x-1.33,(y-L['goi'])*.9))*(z>.3);c=tron(c,hexv('#2a3040')*(.8+.4*n)[...,None],goi);h=h+goi*.07
        return c,h,.38+.25*n+.2*g,.05*np.ones_like(n),sg*.9
    ve(m,f,2048);return V,*bo(V,1,'young_asian_female',[m,giay(V,'shoes_shoes05'),that(V,1.05,.3,'#2a3040','#c8d0d8',no=.13)],[tocn('toigo_inverted_bob_with_bangs',V,'#22263a'),may(V,1,'#1c1a22'),mi(V,3)],'brown',lmoi('#c85a6a'))
@nhanvat(3,0)
def f3():
    V=namV(.6,.55);L=moc(V);J=L['J']
    ph=lambda P,W:.30+.10*np.sin(P[:,1]*2.6)*(np.abs(P[:,0])<9)-.12*sm(.35,.0,np.clip(tayt(P,J),-1,9))*(tayt(P,J)<8)-.12*G_(P[:,1]-L['co'],.4)
    m=bosuit(V,ph,tay=1,chia=0,co=-.05)
    def f(P,N,a):
        x,y,z=np.abs(P[...,0]),P[...,1],P[...,2];n=fbm(P*5);t=tayt(P,J);tan=t<8;c=dam('#eceae4',.84+.24*n);nep=np.sin((y+.25*nhieu(P*1.3))*11)*.5+.5;nt=np.sin(t*24+3*nhieu(P*1.5))*.5+.5;w=np.maximum(sm(1.0,.4,np.abs(y-L['goi'])),sm(.9,.3,np.abs(y-L['hong']-.2)))*~tan;h=n*.03+nep*.07*w+nt*.06*sm(.45,.2,np.abs(t-1))*tan;c=c*(1-.13*(1-nep)*w)[...,None]
        cam=np.maximum(np.maximum(G_(t-1.62,.07),G_(t-.30,.045)),G_(y-L['mat']-1.0,.10)*~tan);cam=sm(.5,.6,cam);c=tron(c,hexv('#e8702a')*(.8+.4*n)[...,None],cam);h=h+cam*.05;g=sm(.20,.17,t);c=tron(c,hexv('#54585e')*(.75+.5*n)[...,None],g)
        k=(z>.2)*sm(.86,.82,np.abs(P[...,0]))*sm(.62,.58,np.abs(y-L['nguc']-.55))*~tan;c=tron(c,hexv('#c4c9ce')*(.85+.3*n)[...,None],k);h=h+k*.12;X=P[...,0];Y=y-L['nguc']-.55
        man=k*sm(.34,.31,np.abs(X+.35))*sm(.24,.21,np.abs(Y-.2));c=tron(c,hexv('#39d0ff')*(.6+.5*(np.sin(X*40)*np.sin(Y*30)>.2))[...,None],man);sg=man*.9
        for i,mm in enumerate(('#ff4a3a','#ffd23a','#3ae07a')):b=sm(.075,.06,np.hypot(X-.18-.2*i,Y-.25))*k;c=tron(c,hexv(mm)*np.ones(3),b);h=h+b*.05;sg=np.maximum(sg,b*.8)
        for i in range(2):b=sm(.10,.085,np.hypot(X-.25-.32*i,Y+.25))*k;c=tron(c,hexv('#3a4048')*np.ones(3),b);h=h+b*.08
        co=sm(-.42,-.36,y-L['co'])*~tan;c=tron(c,hexv('#b8bec4')*np.ones(3),co);return c,h,.62+.25*n-.25*k,.4*co+.1*k,sg
    ve(m,f,2048);H,rx,rz=daudo(V);cy=H[1]-1.02;R0=1.42;pf=[(R0*np.sin(a),cy+R0*1.02*-np.cos(a)) for a in np.linspace(.62,np.pi-.02,30)];mu=tien(pf,{'Head':1},64,'mu',lambda P:P*[1,1,1.05]+[0,0,H[2]+.02])
    def fm(P,N,a):
        d=(P-[0,cy,H[2]])/R0;az=np.arctan2(d[...,0],d[...,2]);el=np.arcsin(np.clip(d[...,1],-1,1));e=(np.abs(az)/1.12)**2.6+(np.abs(el-.04)/.62)**2.6;k=sm(1.06,.98,e);v=sm(1.38,1.32,e)-k;n=fbm(P*4);c=dam('#eceff0',.92+.12*n);c=tron(c,hexv('#9aa2aa')*np.ones(3),v);g=np.clip(.5+el*1.1+.25*np.sin(az*2+1),0,1);c=tron(c,hexv('#c8862a')*(1-g)[...,None]+hexv('#ffe2a0')*g[...,None],k);r=G_(np.abs(az)-1.75,.05)*(np.abs(el)<.5);c=tron(c,hexv('#e8702a')*np.ones(3),r);return c,v*.10+n*.005-k*.02,.35-.29*k,.95*k+.6*v
    ve(mu,fm,1024);mu.tl=.8;co=tien([(1.02,0),(1.14,.04),(1.18,.16),(1.14,.28),(.98,.32)],{'Neck':.4,'Chest':.6},56,'co',lambda P:P*[1,1,1.02]+[0,L['co']-.02,H[2]-.12],rm=(.3,.8,0,0));co.mau=hexv('#aab2ba');co.tl=.1;m.xoa=BFI
    gi=ung(V,-5.6,'#dfe2e4',no=.42,co='#5a6068',det=0,loe=.02,kieu='shoes_shoes03',gap=0,tron_='#4a5058');return V,*bo(V,0,'young_caucasian_male',[m,mu,co,gi],[],None)
@nhanvat(5,1)
def f5():
    V=nuV(.42,.36);q=do_('outfit_mindfront_kimono',V,0,.02,tl=.9,rm=(.8,0,0,0));S=1024;Lb,B=nhan(q,S)
    def v(P,N,l,g):
        kh=(g.max(-1)-g.min(-1))>.22;vien=g.mean(-1)>.72;n=fbm(P*5);hoa=o_vuong(P*3.1,4);b=sm(.20,.12,hoa[0])*(hoa[2]>.35);c=dam('#7c2434',np.clip(l,.6,1.2)*(.78+.42*n));c=tron(c,hexv('#d8a850')*np.ones(3),b*.75);d=G_(P[...,1]+6.9,.11)*0+sm(.2,.5,G_(P[...,1]+6.75,.14));c=tron(c,hexv('#d8a850')*(.8+.4*n)[...,None],d);return np.where(vien[...,None],dam('#e0c078',.8+.4*n),c)
    dye(q,vai=v);return V,*bo(V,1,'young_caucasian_female',[q,giay(V,'shoes_shoes01','#6a2430')],[tocn('elvs_french_braid_variation',V,'#c89a50'),may(V,8,'#7a5528'),mi(V,2)],'blue',dict(moi_=('#c85560',.55),ma=.5))
@nhanvat(7,1)
def f7():
    V=nuV(.42,.28);q=do_('outfit_toigo_halter_dress_with_fluted_skirt',V,1,.02,tl=.95,rm=(.82,0,0,0));L=moc(V);J=L['J']
    def v(P,N,l,g):
        y=P[...,1];n=fbm(P*5);c=dam('#4a2090',.75+.5*n);d=sm(-2.5,-7.8,y);c=tron(c,hexv('#1a0a3c')*(.8+.4*n)[...,None],d*.85);s=o_vuong(P*2.6,7);t=sm(.085,.04,s[0])*(s[2]>.45);c=tron(c,hexv('#ffe08a')*np.ones(3),t);e=G_(y-1.55,.10);c=tron(c,hexv('#e0b040')*np.ones(3),sm(.3,.5,e));return c
    dye(q,vai=v);H,rx,rz=daudo(V);y0=H[1]-.46;pf=[(2.05,-.05),(1.9,-.10),(1.5,.0),(1.08,.12),(1.0,.20),(.98,.45),(.86,.9),(.66,1.5),(.44,2.1),(.24,2.7),(.10,3.15),(.02,3.3)];mu=tien(pf[::-1],{'Head':1},56,'mu',lambda P:np.stack([P[:,0]+.10*np.sin(P[:,1]*2.1)*sm(.4,2,P[:,1]),P[:,1]-.10*np.cos(np.arctan2(P[:,0],P[:,2])*2)*sm(1.0,2.0,np.hypot(P[:,0],P[:,2]))+y0-.05*0-.35*sm(1.6,3.3,P[:,1]),P[:,2]*1.12+H[2]-.55*sm(.6,3.3,P[:,1])**1.5-.16*(P[:,1])*.15],1))
    def fm(P,N,a):
        y=P[...,1]-y0;n=fbm(P*5);r=np.hypot(P[...,0],P[...,2]-H[2]);c=dam('#4a2090',.7+.55*n);b=sm(.12,.17,y)*sm(.52,.47,y)*(r<1.3);c=tron(c,hexv('#e0b040')*(.8+.4*n)[...,None],b);k=b*sm(.24,.20,np.abs(P[...,0]))*(P[...,2]>H[2]);c=tron(c,hexv('#2a1450')*np.ones(3),k*sm(.10,.13,np.maximum(np.abs(P[...,0]),np.abs(y-.32)*1.3)*0+np.hypot(P[...,0],y-.32)));s=o_vuong(P*2.2,9);t=sm(.09,.05,s[0])*(s[2]>.5)*(1-b);c=tron(c,hexv('#ffe08a')*np.ones(3),t);return c,b*.06+.05*np.sin(y*9+4*nhieu(P*2))*sm(.6,1.4,y),.8-.3*b,.6*b
    ve(mu,fm,1024);mu.rm=np.asarray(mu.rm);mu.tl=.62;g=gang_(V,1.25,'#2a1450',vien='#e0b040',no=.03)
    return V,*bo(V,1,'young_caucasian_female2',[q,mu,g,giay(V,'shoes_shoes03')],[tocn('culturalibre_hair_01',V,'#1a1424'),may(V,2,'#1a1218'),mi(V,3)],'lightblue',dict(moi_=('#8a1f4a',.75),ma=.25,bong=('#5a2a8a',.55),sam=1.04))
@nhanvat(8,0)
def f8():
    V=namV(.55,.66,tuoi='old',diu=1.1);q=do_('outfit_toigo_male_double-breasted_suit',V,1,.02,tl=.95,rm=(.7,0,0,0))
    def v(P,N,l,g):
        n=fbm(P*5);y=P[...,1];sang=g.min(-1)>.6;nut=(g[...,0]<.42)&(g[...,2]<.5);c=dam('#2a48a8',np.clip(l,.6,1.2)*(.8+.35*n));b=sm(.16,.08,o_vuong(P*3.4,3)[0])*(y>.2);c=tron(c,hexv('#e0b040')*np.ones(3),b*.8);t=G_(np.abs(P[...,0])-.32,.05)*(P[...,2]>.4)*(y>0.4)*(y<4.4);c=tron(c,hexv('#e8bc48')*np.ones(3),sm(.4,.6,t));return np.where(sang[...,None],dam('#f6f0e2',.9+.15*n),c)
    dye(q,vai=v);H,rx,rz=daudo(V);y0=H[1]-.72;n_=64;pf=[(1.02,0),(1.06,.03),(1.06,.24),(1.03,.28),(1.06,.62),(1.0,.62),(.97,.28),(.96,.02)]
    def meo(P):a=np.arctan2(P[:,0],P[:,2]);d=np.abs(((a*8/(2*np.pi))%1)-.5)*2;t=sm(.5,.62,P[:,1]);return np.stack([P[:,0]*(1+.10*t),P[:,1]+t*(.42*(1-d)-.12)+y0,P[:,2]*1.12*(1+.10*t)+H[2]+.0],1)
    vm=tien(pf,{'Head':1},n_*2,'vuongmien',meo)
    def fm(P,N,a):
        y=P[...,1]-y0;az=np.arctan2(P[...,0],P[...,2]-H[2]);n=fbm(P*9);c=dam('#f0b83a',.85+.3*n);h=n*.02+.06*(G_(y-.05,.03)+G_(y-.22,.03));u=((az*8/(2*np.pi))%1)-.5;r=np.hypot(u*.85,y-.135);k=sm(.085,.07,r);i=np.floor(az*8/(2*np.pi))%2;c=np.where((k>.5)[...,None],np.where((i>0)[...,None],hexv('#d8203a'),hexv('#2a6ae0')),c);lo=sm(-.0,-.2,-1*0+N[...,1]*0)*0;return c,h+k*.08,.22+.1*n-.12*k,.95*(1-k)
    ve(vm,fm,1024);vm.tl=.42;return V,*bo(V,0,'old_caucasian_male',[q,vm,giay(V,'shoes_shoes03')],[tocn('short03',V,'#d8d4cc'),may(V,9,'#c8c2b8'),mi(V,1),rau(V,'#dcd8d0',.75,10,day=.65)],'blue',dict(ma=.4))
@nhanvat(9,1)
def f9():
    V=nuV(.45,.26,(('caucasian',.7),('asian',.3)));q=do_('outfit_female_casualsuit01',V,1,.03,tl=.6,rm=(.85,0,0,0));ao=aoquan(q)
    def v(P,N,l,g):
        x,y=P[...,0],P[...,1];n=fbm(P*5);c=dam('#1c1b22',xoahinh(l,P,V)*(.85+.3*n));z=(P[...,2]>.6);t=np.zeros_like(x)
        for a_,b_,c_,d_ in((-.42,3.9,.10,3.25),(.10,3.25,-.14,3.2),(-.14,3.2,.40,2.35)):
            u=np.clip(((x-a_)*(c_-a_)+(y-b_)*(d_-b_))/((c_-a_)**2+(d_-b_)**2),0,1);t=np.maximum(t,sm(.10,.06,np.hypot(x-a_-u*(c_-a_),y-b_-u*(d_-b_))*(1+.4*u)))
        c=tron(c,hexv('#ff3ac8')*np.ones(3),t*z);j=dam('#33363f',np.clip(l,.5,1.5)*(.8+.4*n));r=sm(.60,.70,nhieu(P*np.array([1.4,3.4,1.4]),5))*(P[...,2]>.35)*(y<-1.2)*(y>-5.2);j=tron(j,hexv('#d8a88c')*np.ones(3),r*.85);return np.where(ao[...,None],c,j)
    dye(q,vai=v);co=om(V,lambda P,W:(np.abs(P[:,1]-5.55)<.22)&(W[:,BI['Neck']]>.4),no=.04,ten='vongco');ve(co,lambda P,N,a:(np.where((sm(.05,.035,np.hypot(((np.arctan2(P[...,0],P[...,2])*3)%1)-.5,(P[...,1]-5.55)*1.6))>.5)[...,None],hexv('#d8dce2'),hexv('#141318')),None,.4),512);co.tl=.4
    return V,*bo(V,1,'young_caucasian_female',[q,co,ung(V,-5.7,'#17161b',co='#0f0e12',no=.14),gang_(V,.12,'#17161b',ngon=0,vien='#ff3ac8')],[tocn('toigo_inverted_bob',V,'#e838b8'),may(V,2,'#5a1a48'),mi(V,3)],'bluegreen',dict(moi_=('#b8206a',.8),ma=.3,bong=('#c83aa8',.5)))
