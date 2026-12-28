from nguoi2 import *
def chan(V,m0=.03,**k):pass
@nhanvat(10,1)
def f10():
    V=nuV(.42,.28);q=do_('outfit_toigo_dress_with_tiered_skirt',V,0,.02,tl=.95,rm=(.72,0,0,0));L=moc(V)
    def v(P,N,l,g):
        n=fbm(P*5);y=P[...,1];c=dam('#f6f1ea',.88+.16*n);e=G_(y-1.55,.13);c=tron(c,hexv('#e8bc4a')*(.85+.3*n)[...,None],sm(.3,.55,e));k=G_(y-L['co']+.15,.10);c=tron(c,hexv('#e8bc4a')*np.ones(3),sm(.4,.6,k));o=o_vuong(P*np.array([2.4,2.4,2.4]),3);t=sm(.13,.07,o[0])*(o[2]>.5)*sm(-1,-7,y);c=tron(c,hexv('#ecc870')*np.ones(3),t);d=sm(-3,-8,y);return tron(c,hexv('#ffe9c0')*np.ones(3),d*.4)
    dye(q,vai=v);return V,*bo(V,1,'young_caucasian_female2',[q],[tocn('long01',V,'#e0bd78'),may(V,4,'#a8824a'),mi(V,3)],'lightblue',dict(moi_=('#d86a6e',.55),ma=.5,sam=1.06))
@nhanvat(11,0)
def f11():
    V=namV(.75,.36,(('asian',1),));L=moc(V);J=L['J'];g=L['g'];ey=V[nhom('helper-l-eye')].mean(0)
    # toàn thân, mũ trùm chừa khe mắt
    def dk(P,W):
        dau=W[:,BI['Head']]>.35;khe=dau&(np.abs(P[:,1]-ey[1]-.02)<.27)&(P[:,2]>ey[2]-.62)&(np.abs(P[:,0])<.74);return (P[:,1]>L['mat']+.12)&~khe&(tayt(P,J)>-.02)
    m=om(V,dk,no=lambda P,W:np.where(W[:,BI['Head']]>.35,.012+.05*sm(.0,.5,np.abs(P[:,1]-ey[1])-.25)+.06*sm(ey[1]+.2,ey[1]+.6,P[:,1]),.055),ten='ninja');m.tl=.62
    # bịt mũi miệng phẳng
    mo=moi(V)
    def f(P,N,a):
        x,y,z=np.abs(P[...,0]),P[...,1],P[...,2];n=fbm(P*6);t=tayt(P,J);tan=t<8;c=dam('#23242e',.78+.45*n);h=n*.02
        gi=((P[...,0]*.55+y)*1.0);d1=G_(P[...,0]*.72+y-L['nguc']-1.15,.035)+G_(-P[...,0]*.72+y-L['nguc']-1.15,.035);k=(y>L['hong']+1.2)&~tan&(z>.1)&(y<L['co']-.1);h,c=vet(h,c,np.clip(d1,0,1)*k,.09,.5)
        b=np.maximum(sm(1.0,.96,t)*sm(.02,.05,t),sm(L['goi']-.35,L['goi']-.42,y)*~tan);s=np.where(tan,t*15,(y-.35*z)*3.1);nep=G_((s%1)-.5,.07)*b;c=tron(c,hexv('#3a3b48')*(.8+.4*n)[...,None],b*.9);h,c=vet(h,c,nep,.10,.55)
        for yy in(L['hong']-1.1,L['hong']-1.45):e=sm(.08,.06,np.abs(y-yy-.12*z))*(P[...,0]>0)*~tan*(y<L['hong']);c=tron(c,hexv('#6a1420')*(.8+.4*n)[...,None],e);h=h+e*.05
        dai=sm(.24,.21,np.abs(y-L['hong']-1.0))*~tan;c=tron(c,hexv('#8a1a26')*(.75+.5*n)[...,None],dai);h=h+dai*.07;h,c=vet(h,c,G_(((y*4.2+.3*z)%1)-.5,.06)*dai,.05,.4)
        q=sm(ey[1]+.42,ey[1]+.46,y)*sm(ey[1]+.80,ey[1]+.76,y)*(y>L['co']+.6);c=tron(c,hexv('#8a1a26')*(.75+.5*n)[...,None],q);kk=q*sm(.42,.39,x)*(z>.6);c=tron(c,hexv('#b8c0ca')*(.8+.4*n)[...,None],kk);h=h+q*.05+kk*.05
        return c,h,.8-.45*kk,kk*.9
    ve(m,f,2048);w=[]
    for s in(1,-1):
        p=om(V,lambda P,W:(tw(W,'UpperArmL' if s>0 else 'UpperArmR','ShoulderL' if s>0 else 'ShoulderR')>.6)&(tayt(P,J)>1.52)&(tayt(P,J)<2.05)&(P[:,1]>L['vai']-.75),no=.15,ten='vai',chia=1);ve(p,lambda P,N,a:(lambda n,k:(dam('#30313d',.75+.5*n)*(1-.5*k)[...,None],-k*.1,.45+.2*n,.4*np.ones_like(n)))(fbm(P*7),G_(((P[...,1]*2.6)%1)-.5,.06)),1024);p.tl=.32;w.append(p)
    return V,*bo(V,0,'young_asian_male',[m,*w,ung(V,-5.2,'#1c1c24',co='#101016',kieu='shoes_shoes03',det=0),gang_(V,.18,'#1c1c24',ngon=0,vien='#8a1a26')],[may(V,12,'#141014'),mi(V,1)],'brown',dict(sam=.95,xam=lambda P,N,c:tron(c,hexv('#1f2029')*(.75+.45*fbm(P*6))[...,None],sm(.98,1.03,(np.abs(P[...,0])/.70)**4+(np.abs(P[...,1]-ey[1]-.03)/.205)**4+4*sm(ey[2]-.42,ey[2]-.52,P[...,2]))*(P[...,1]>L['co']))))
@nhanvat(12,0)
def f12():
    V=namV(.8,.36);m=bosuit(V,.045,tay=1,chia=0);L=m.M_;J=L['J']
    def f(P,N,a):
        x,y,z=np.abs(P[...,0]),P[...,1],P[...,2];X=P[...,0];n=fbm(P*7);t=tayt(P,J);tan=t<8;c=dam('#f2b81c',.86+.22*n);h=n*.01
        do=np.maximum(sm(.62,.70,x+.16*(y-L['nguc'])*.5)*(y>L['hong']+.7)*~tan,sm(-.10,.0,np.abs(X)-1.62)*0);c=tron(c,hexv('#c8221e')*(.82+.35*n)[...,None],do)
        z_=(np.abs(((t*3.2)%1)-.5)*2);e=sm(.30,.24,np.abs(np.where(tan,(N[...,0]*np.sign(X)*0+N[...,1]*.5),9)+(z_-.5)*.7))*tan;c=tron(c,hexv('#c8221e')*(.82+.35*n)[...,None],e)
        zl=(np.abs(((y*.55)%1)-.5)*2);ch=sm(.24,.19,np.abs(z*.9-.15+(zl-.5)*.7))*(np.abs(N[...,0])>.45)*(y<L['hong']+.2)*~tan;c=tron(c,hexv('#1e1e26')*np.ones(3),ch)
        g=np.maximum(sm(.34,.31,t),sm(L['goi']-.9,L['goi']-1.0,y)*~tan);c=tron(c,hexv('#c8221e')*(.82+.35*n)[...,None],g);da_=sm(.20,.17,np.abs(y-L['hong']-.95-.30*np.abs(((X*1.1)%1)-.5)))*~tan;c=tron(c,hexv('#1e1e26')*np.ones(3),da_);h=h+da_*.05
        for yy in(L['hong']+2.0,L['goi']+.6,L['goi']-.6):h,c=vet(h,c,G_(y-yy-.1*np.cos(x*2.2),.018)*~tan,.07,.3)
        return c,h,.42+.25*n
    ve(m,f,2048);ey=V[nhom('helper-l-eye')].mean(0)
    def xam(P,N,c):
        x=np.abs(P[...,0]);y=P[...,1]-ey[1];lo=np.hypot((x-ey[0])*.80,y*1.25-.02);k=sm(-.30,-.26,y-.30*x)*sm(.36,.32,y-.10*x)*sm(ey[2]-1.05,ey[2]-.95,P[...,2])*sm(.17,.185,lo)*(P[...,1]>L['co']+.4);return tron(c,hexv('#c8221e')*(.85+.3*fbm(P*6))[...,None],k)
    return V,*bo(V,0,'young_caucasian_male2',[m,giay(V,'shoes_shoes06','#c8302a')],[tocn('short02',V,'#7a4a26'),may(V,12,'#5a3820'),mi(V,1)],'lightblue',dict(xam=xam))
@nhanvat(13,1)
def f13():
    V=nuV(.42,.28);q=do_('outfit_toigo_halter_dress_with_fluted_skirt',V,1,.02,tl=.95,rm=(.5,0,0,0))
    def v(P,N,l,g):
        y=P[...,1];n=fbm(P*4);d=sm(4.5,-7,y);c=tron(dam('#eef8ff',.9+.15*n),hexv('#3f8fd8')*(.8+.4*n)[...,None],d);o=o_vuong(P*np.array([2.0,1.4,2.0]),5);k=G_(o[1]-o[0],.035);c=tron(c,hexv('#ffffff')*np.ones(3),k*.55);s=o_vuong(P*5.2,8);t=sm(.14,.05,s[0])*(s[2]>.6);c=tron(c,hexv('#ffffff')*np.ones(3),t);return tron(c,hexv('#d8ecf8')*np.ones(3),sm(.3,.5,G_(y-1.55,.12)))
    dye(q,vai=v);g=gang_(V,1.15,'#a8d4f0',vien='#f4fbff',no=.03)
    return V,*bo(V,1,'young_caucasian_female2',[q,g,giay(V,'shoes_shoes03','#a8c8e0')],[tocn('elvs_french_braid_variation',V,'#dfe8f0'),may(V,8,'#a8b8c8'),mi(V,3)],'ice',dict(moi_=('#9a6a98',.55),ma=.35,mauma='#8ab0e8',bong=('#6aa8e0',.5),sam=1.06,am=('#cfe0f2',.35)))
@nhanvat(14,0)
def f14():
    V=namV(1.,.42,(('african',.4),('caucasian',.6)));q=do_('outfit_male_casualsuit04',V,1,.03,tl=.7,rm=(.8,0,0,0));phan(q,lambda P:P[:,1].max()<3.6);L=moc(V);J=L['J'];q.xoa=np.array([i for i in q.xoa if V[i][1]<L['hong']+1.25 and tayt(V[i][None],J)[0]>8])
    def v(P,N,l,g):n=fbm(P*4);y=P[...,1];c=dam('#241c1e',np.clip(l,.5,1.4)*(.75+.5*n));o=o_vuong(P*np.array([1.4,1.0,1.4])+fbm(P*2)[...,None]*.6,3);k=G_(o[1]-o[0],.05)*sm(-3,-7.6,y);return tron(c,hexv('#ff7a1a')*np.ones(3),np.clip(k*1.3,0,1))
    dye(q,vai=v)
    def xam(P,N,c):
        x,y,z=P[...,0],P[...,1],P[...,2];n=fbm(P*3);t=tayt(P,J);o=o_vuong(P*np.array([1.15,.9,1.15])+fbm(P*1.7,3)[...,None]*1.1,11);k=G_(o[1]-o[0],.045);v=np.maximum(sm(L['nguc']+.2,L['nguc']+1.8,y)*sm(L['co']+.35,L['co']-.1,y),sm(1.8,.4,np.where(t<8,t,9)));v=np.maximum(v,.75*(np.hypot(x,y-L['nguc']-.3)<1.6)*(z>0));den=sm(.0,.26,o[1]-o[0]);c=tron(c,hexv('#2a1614')*(.8+.5*n)[...,None],v*(1-den)*.85);r=k*v;c=tron(c,hexv('#ffb040')*np.ones(3)*1.,np.clip(r*1.4,0,1));return c
    r=V,*bo(V,0,'young_african_male',[q,ung(V,-5.3,'#2a1c1a',co='#8a3a14',no=.16),that(V,.95,.36,'#2a1c1a','#ff9a3a',no=.12)],[may(V,9,'#1c0e08'),mi(V,1)],'brownlight',dict(xam=xam,am=('#a8623c',.55),sam=1.35))
    for m in r[1]:
        if m.ten.startswith('da_') and m.ten!='da_dau':
            P=m.P;t=tayt(P,J);o=o_vuong(P*np.array([1.15,.9,1.15])+fbm(P*1.7,3)[...,None]*1.1,11);m.rm=np.tile([.55,0,.6,.0],(len(P),1));m.rm[:,3]=np.maximum(sm(1.8,.4,np.where(t<8,t,9)),sm(L['nguc']+.0,L['nguc']+1.4,P[:,1]))*.85
        if m.ten=='outfit_male_casualsuit04':m.rm=np.tile([.8,0,0,0],(len(m.P),1));m.rm[:,3]=sm(-3,-6,m.P[:,1])*.9
    return r
@nhanvat(15,0,2.96)
def f15():
    V=than(0,1.,.72,deu=1,them=[('head/head-square',.7),('chin/chin-width-incr',.8),('chin/chin-prominent-incr',.7),('eyebrows/eyebrows-trans-down',.5),('neck/neck-scale-horiz-incr',.6)] if os.path.exists(M+'targets/neck/neck-scale-horiz-incr.target.gz') else [('head/head-square',.7),('chin/chin-width-incr',.8)]);L=moc(V);ey=V[nhom('helper-l-eye')].mean(0);mo=moi(V)
    def ph(P,W):
        o=o_vuong(P*1.05,4);k=sm(.0,.30,o[1]-o[0]);tay=tw(W,*[f+str(k)+S for S in'LR' for f in'Thumb Index Middle Ring Pinky'.split() for k in(1,2,3)]);mat=np.exp(-((np.hypot(np.abs(P[:,0])-ey[0],P[:,1]-ey[1])/.30)**2))*(P[:,2]>.5);return (.05+.16*k+.10*fbm(P*2.2))*(1-.6*tay)*(1-.9*mat)
    m=om(V,lambda P,W:np.ones(len(P),bool),no=ph,ten='da',chia=0);m.chia()
    def f(P,N,a):
        y=P[...,1];o=o_vuong(P*1.05,4);n=fbm(P*4,5);k=G_(o[1]-o[0],.055);n2=nhieu(P*17);c=dam('#8a857a',.50+.75*n+.18*n2)*(.86+.28*o[2])[...,None];h=n*.16+n2*.03;h=h-k*.22;c=c*(1-.62*k)[...,None];r=sm(.46,.62,N[...,1]*.55+fbm(P*1.6,3,7)*.95-.12)*(1-k)*(1-.9*sm(1.3,.8,np.hypot(P[...,0],y-ey[1]+.2))*(P[...,2]>.3));c=tron(c,dam('#5f8436',.5+.8*nhieu(P*13)),r*.92);h=h+r*.05*nhieu(P*22);q=G_(o[1]-o[0],.03)*sm(.55,.75,nhieu(P*.8,5))*(y>L['hong']-1.5);c=tron(c,hexv('#ffb040')*np.ones(3),np.clip(q*1.5,0,1));e_=sm(.15,.11,np.hypot((np.abs(P[...,0])-ey[0])*.8,(y-ey[1])*1.5))*(P[...,2]>.6);kh=sm(.27,.20,np.hypot((np.abs(P[...,0])-ey[0])*.8,(y-ey[1])*1.3))*(P[...,2]>.6);q=q*(1-kh)*(np.hypot(P[...,0],y-ey[1]+.3)>1.2);c=tron(c,hexv('#1c1814')*np.ones(3),kh);c=tron(c,hexv('#ffc040')*np.ones(3),e_);return c,h,.95-.1*n,0*n,np.maximum(q,e_)
    ve(m,f,2048);m.tl=1.;m.rm[:,3]=sm(.52,.7,nhieu(m.P*.8,5))*.8*(m.P[:,1]>L['hong']-1.5);m.rm[:,3]=np.maximum(m.rm[:,3]*(np.hypot(m.P[:,0],m.P[:,1]-ey[1]+.3)>1.1),(np.hypot(np.abs(m.P[:,0])-ey[0],m.P[:,1]-ey[1])<.34)*(m.P[:,2]>.6)*1.)
    return V,[m],[]
@nhanvat(16,1)
def f16():
    V=nuV(.55,.28,(('asian',.4),('caucasian',.6)));m=bosuit(V,.03,tay=0);L=m.M_;J=L['J'];m.giu([not (tayt(m.P[q],J)<8).any() and m.P[q][:,1].max()<L['nguc']+1.55 for q in m.Q]);b_=BFI[(V[BFI][:,1]<L['nguc']+1.42)&(tayt(V[BFI],J)>8)&(V[BFI][:,1]>L['mat']+.12)];m.xoa=b_
    def vay(P):
        u=np.arctan2(P[...,0]-np.where(P[...,1]<L['hong'],np.sign(P[...,0])*1.2,0),P[...,2]);return u
    def f(P,N,a):
        x,y,z=P[...,0],P[...,1],P[...,2];n=fbm(P*4);u=np.where(np.abs(N[...,2])>.55,x,np.where(np.abs(N[...,0])>.5,z,x+z))*4.6;w=y*4.2;r=np.floor(w);fx=((u+.5*(r%2))%1)-.5;fy=w-r;d=np.hypot(fx*1.05,fy-1.0);k=sm(.62,.50,d);b=sm(.44,.60,d)*sm(.70,.62,d);d2=sm(3.5,-7,y);c0=tron(hexv('#46e0cc')*np.ones(P.shape),hexv('#12508a')*np.ones(3),np.clip(d2+.35*(n-.5),0,1));m2=.5+.5*np.sin(x*2+y*1.3+n*5);c0=tron(c0,hexv('#c88af0')*np.ones(3),m2*.28);c=c0*(.86+.22*fy+.15*n)[...,None];c=c*(1-.55*b)[...,None];h=(1-d*.9)*.16+n*.01;v=sm(L['nguc']+1.18,L['nguc']+1.24,y);c=tron(c,hexv('#f0c860')*(.85+.3*n)[...,None],v);return c,np.where(v>.5,.16,h),.28+.2*n+.1*v,.35+.4*v
    ve(m,f,2048)
    def xam(P,N,c):
        o=o_vuong(P*4.2,3);y=P[...,1];t=np.where(tayt(P,J)<8,tayt(P,J),9);v=np.maximum(np.maximum(sm(.9,.1,t),sm(L['mat']+1.2,L['mat']-.4,y)),sm(.52,.70,np.abs(P[...,0]))*(y>L['co']+.7)*(P[...,2]>.35)*sm(1.0,1.3,P[...,2]+.25)*.9);k=sm(.0,.12,o[1]-o[0]);return tron(c,hexv('#3ad0c0')*(.6+.6*k)[...,None],np.clip(v*(.35+.65*(o[2]>.35)),0,1)*.75)
    return V,*bo(V,1,'young_caucasian_female2',[m],[tocn('culturalibre_hair_01',V,'#1a9a9a'),may(V,8,'#0f5a5a'),mi(V,3)],'bluegreen',dict(moi_=('#c8506a',.6),ma=.4,bong=('#2ab8b0',.6),xam=xam,sam=1.02),than_=.6)
@nhanvat(17,0)
def f17():
    V=namV(.5,.44,tuoi='old',diu=1.4);q=do_('outfit_toigo_suit_with_jacket_and_bowtie',V,0,.02,tl=.95,rm=(.9,0,0,0))
    def v(P,N,l,g):
        n=fbm(P*5);sang=g.min(-1)>.6;ke=(np.abs(((P[...,0]*3.4)%1)-.5)<.05)|(np.abs(((P[...,1]*3.4)%1)-.5)<.05);t=np.sin(P[...,0]*60+P[...,1]*60)*np.sin(P[...,1]*60-P[...,0]*60);c=dam('#8a5a34',np.clip(l,.6,1.3)*(.85+.25*n+.08*t));c=np.where((P[...,1]<.6)[...,None],dam('#5a4632',np.clip(l,.6,1.3)*(.85+.25*n+.08*t)),tron(c,hexv('#3a2414')*np.ones(3),ke*.45));b=(np.abs(P[...,1]-5.2)<.22)&(np.abs(P[...,0])<.45)&(P[...,2]>.5)&~sang;c=np.where(b[...,None],dam('#1f8a78',.8+.3*n),c);return np.where(sang[...,None],dam('#f4ead2',np.clip(l,.7,1.1)),c)
    dye(q,vai=v);return V,*bo(V,0,'old_caucasian_male',[q,giay(V)],[tocn('afro01',V,'#d4cfc4'),may(V,9,'#c0bab0'),mi(V,1),rau(V,'#cfc9be',.30,7,cam=0,mai=0,day=.7)],'blue',dict(ma=.4))
@nhanvat(18,1)
def f18():
    V=nuV(.48,.28,(('caucasian',.7),('asian',.3)));q=do_('outfit_aethelraed_flapper_dress',V,1,.03,tl=.95,rm=(.85,0,0,0))
    def v(P,N,l,g):
        n=fbm(P*4);y=P[...,1];sc=2.4;w=y*sc;r=np.floor(w);u=np.arctan2(P[...,0],P[...,2]+.1)*2.6*1.4;fx=((u+.5*(r%2))%1)-.5;fy=w-r;e=np.abs(fx)-.42*np.sqrt(np.clip(1-(fy-.35)**2/.55,0,1))*np.where(fy<.35,np.clip(fy/.35,0,1)**.6,1);k=sm(.02,-.04,e);id_=(np.sin(np.floor(u+.5*(r%2))*12.9898+r*78.233)*43758.5453)%1;la=tron(hexv('#4f8a34')*np.ones(P.shape),hexv('#a8c04a')*np.ones(3),id_);la=la*(.62+.55*fy+.2*n)[...,None];ga=G_(fx,.03)+.5*G_((np.abs(fx)*2.2+fy*1.0)%.33-.16,.03);la=la*(1-.28*np.clip(ga,0,1))[...,None];c=tron(hexv('#22401c')*(.7+.6*n)[...,None],la,k);return tron(c,hexv('#6a4626')*(.8+.4*n)[...,None],sm(.3,.5,G_(y-1.2,.14)))
    dye(q,vai=v);return V,*bo(V,1,'young_caucasian_female',[q,ung(V,-5.0,'#5a4a2a',co='#3f6a2a',no=.12)],[tocn('braid01',V,'#5a7a34'),may(V,1,'#4a5a2a'),mi(V,2)],'green',dict(moi_=('#c0686a',.45),ma=.55))
@nhanvat(19,0)
def f19():
    V=namV(.45,.4,tuoi='old',diu=1.);q=do_('outfit_mindfront_kimono',V,0,.03,tl=.95,rm=(.7,0,0,0))
    def v(P,N,l,g):
        vien=g.mean(-1)>.72;n=fbm(P*4);y=P[...,1];c=dam('#3a2288',np.clip(l,.6,1.2)*(.72+.5*n));c=tron(c,hexv('#160a44')*(.8+.4*n)[...,None],sm(0,-7.8,y)*.8);o=o_vuong(P*np.array([1.05,1.05,1.05]),6);r=o[0];v_=(o[2]>.35)*(G_(r-.30,.018)+G_(r-.22,.010)+G_(r-.03,.02));c=tron(c,hexv('#f0cc60')*np.ones(3),np.clip(v_,0,1)*.9);s=o_vuong(P*4.6,8);c=tron(c,hexv('#cfd8ff')*np.ones(3),sm(.10,.04,s[0])*(s[2]>.7));return np.where(vien[...,None],dam('#e8c050',.8+.4*n),c)
    dye(q,vai=v);return V,*bo(V,0,'old_asian_male',[q,giay(V,'shoes_shoes03')],[tocn('culturalibre_hair_01',V,'#dcdce6'),may(V,9,'#d0d0da'),mi(V,1),rau(V,'#e0e0e8',1.15,11,day=.7)],'lightblue',dict(ma=.3))
@nhanvat(20,1)
def f20():
    V=nuV(.52,.28,(('african',.45),('caucasian',.55)));q=do_('outfit_toigo_cut_out_dress',V,1,.03,tl=.8,rm=(.5,0,0,0));L=moc(V);J=L['J']
    def f(P,N,a):
        x,y,z=P[...,0],P[...,1],P[...,2];n=fbm(P*5);c=dam('#5a2ac0',.7+.55*n);c=tron(c,hexv('#1c0f4a')*(.8+.4*n)[...,None],sm(3,-2.6,y)*.7);w=fbm(P*np.array([1.1,.35,1.1]),4,3);k=G_(np.sin((x*1.1+z*.8+w*3.2)*3.1),.10)*sm(.35,.6,nhieu(P*1.1,9));c=tron(c,hexv('#ffe45a')*np.ones(3),np.clip(k*1.6,0,1));return c,n*.01,.45+.2*n,0*n,k
    ve(q,f,2048);q.rm[:,3]=.8
    return V,*bo(V,1,'young_african_female',[q,ung(V,-1.9,'#2a1a5a',co='#e8bc48',no=.07,loe=.05,kieu='shoes_shoes03'),gang_(V,.9,'#2a1a5a',ngon=0,vien='#e8bc48',no=.04)],[tocn('bob02',V,'#e8dcf8'),may(V,2,'#8a7aa8'),mi(V,3)],'lightblue',dict(moi_=('#7a2a8a',.65),ma=.3,bong=('#ffe45a',.4),am=('#b87a58',.35),sam=1.15))
@nhanvat(21,0)
def f21():
    V=namV(.78,.38,(('asian',.8),('caucasian',.2)));q=do_('outfit_male_casualsuit06',V,1,.02,tl=.62,rm=(.88,0,0,0));ao=aoquan(q)
    def v(P,N,l,g):
        n=fbm(P*5);y=P[...,1];c=dam('#d8662a',np.clip(xoahinh(l,P,V),.8,1.15)*(.84+.3*n));c=tron(c,hexv('#2a3440')*(.85+.3*n)[...,None],sm(.95,1.05,np.abs(P[...,0]))*(y>3));q=dam('#4a5560',np.clip(l,.55,1.3)*(.82+.35*n));k=sm(.75,.62,np.hypot(np.abs(P[...,0])-1.4,(y+3.3)*.9))*(P[...,2]>.2);q=tron(q,hexv('#2a3038')*(.85+.3*n)[...,None],k);return np.where(ao[...,None],c,q)
    dye(q,vai=v);return V,*bo(V,0,'young_asian_male',[q,giay(V,'shoes_shoes02'),gang_(V,.16,'#3a2c20',ngon=0,vien='#d8662a')],[tocn('short01',V,'#1c1614'),may(V,12,'#181210'),mi(V,1)],'brown',dict(xam=ramchan(V,'#2a1e18',.4)))
@nhanvat(22,1)
def f22():
    V=nuV(.55,.3,(('asian',.5),('african',.3),('caucasian',.2)));q=do_('outfit_wdg_mycenaean_tunic',V,1,.03,tl=.85,rm=(.92,0,0,0));L=moc(V)
    def v(P,N,l,g):
        y=P[...,1];X=P[...,0];n=fbm(P*5);c=dam('#a8743e',.72+.5*n);b=0
        for yy,mm in((L['nguc']+1.55,'#c8402a'),(-.2,'#c8402a'),(-2.4,'#1f8a88')):
            u=(X+P[...,2]*.6)*2.2;zg=np.abs((u%1)-.5);d=y-yy+.35*zg;k=sm(.10,.08,np.abs(d));k2=sm(.05,.03,np.abs(d-.17))+sm(.05,.03,np.abs(d+.17));c=tron(c,hexv(mm)*(.85+.3*n)[...,None],k);c=tron(c,hexv('#f0e2c0')*np.ones(3),np.clip(k2,0,1))
        t=sm(-2.95,-3.05,y);fr=(np.abs(((X+P[...,2])*6%1)-.5)<.16);c=np.where((t*fr>.5)[...,None],hexv('#3a2414'),c);return c
    dye(q,vai=v);return V,*bo(V,1,'young_asian_female',[q,ung(V,-4.9,'#8a5a30',co='#c8402a',no=.12),that(V,1.3,.36,'#5a3418','#1f8a88',no=.20),gang_(V,.8,'#8a5a30',ngon=0,vien='#c8402a',no=.05)],[tocn('elvs_double_mh_braid',V,'#17110f'),may(V,1,'#17110f'),mi(V,2)],'brown',dict(moi_=('#b05a50',.45),ma=.4,am=('#b0744c',.45),sam=.98))
@nhanvat(23,0)
def f23():
    V=namV(.7,.46);q=do_('outfit_toigo_suit_with_dinner_jacket',V,0,.02,tl=.95,rm=(.7,0,0,0))
    def v(P,N,l,g):
        n=fbm(P*4);y=P[...,1];X=P[...,0];sang=g.min(-1)>.6;va=(np.abs(X)<.62)&(P[...,2]>.35)&(y>1.0);ao=(y>1.0)&sang;c=dam('#8a1c1e',np.clip(l,.7,1.2)*(.74+.5*n));k=o_vuong(P*3.0,3);c=tron(c,hexv('#e0ae48')*np.ones(3),sm(.12,.07,k[0])*(k[2]>.55)*.8);t=G_(np.abs(X)-.60,.05)*(P[...,2]>.35)*(y>1.);c=tron(c,hexv('#e0ae48')*np.ones(3),sm(.4,.6,t));c=np.where((va&sang)[...,None],dam('#f0e6d0',np.clip(l,.75,1.1)),c);return np.where((~sang)[...,None],np.where((y<1.4)[...,None],dam('#2c2624',np.clip(l,.6,1.4)*(.8+.4*n)),dam('#4a1012',.8+.4*n)),c)
    dye(q,vai=v);kh=om(V,lambda P,W:(np.abs(P[:,1]-1.15)<.62)&(tw(W,'Hips','Abdomen','Torso')>.7)&(np.abs(P[:,0])<2),no=.20,ten='khan',chia=1);kh.P[:,1]=np.clip(kh.P[:,1],.85,1.45);ve(kh,lambda P,N,a:(dam('#d8a83a',.7+.5*fbm(P*4))*(1-.3*G_(((P[...,1]*5+.8*np.sin(P[...,0]*2))%1)-.5,.09))[...,None],-.08*G_(((P[...,1]*5+.8*np.sin(P[...,0]*2))%1)-.5,.09),.8),1024);kh.tl=.35
    return V,*bo(V,0,'middleage_caucasian_male',[q,kh,ung(V,-3.9,'#241c1a',co='#5a3a20',no=.24,loe=.16)],[tocn('culturalibre_hair_01',V,'#1c1412'),may(V,9,'#1c1412'),mi(V,1),rau(V,'#1f1613',.5,8,day=.75)],'brown',dict(sam=.95))
@nhanvat(24,0)
def f24():
    V=namV(.8,.42);L=moc(V);J=L['J'];ey=V[nhom('helper-l-eye')].mean(0);H,rx,rz=daudo(V)
    m=om(V,lambda P,W:(W[:,BI['Head']]<.75)&(P[:,1]<L['co']+.75),no=lambda P,W:.10+.05*sm(.1,.4,np.abs(tayt(P,J)-1.)),ten='may');
    def f(P,N,a):
        x,y,z=np.abs(P[...,0]),P[...,1],P[...,2];n=fbm(P*6);t=tayt(P,J);tan=t<8;den=np.zeros_like(x)
        for yy,r in((L['goi'],.34),(L['hong']-.05,.26),(L['mat'],.20)):den=np.maximum(den,sm(r+.03,r-.03,np.abs(y-yy+.25*(x-1)*(yy>0)))*~tan)
        for tt,r in((1.0,.12),(.02,.07),(2.0,.12)):den=np.maximum(den,sm(r+.015,r-.015,np.abs(t-tt)))
        den=np.maximum(den,sm(-.02,-.06,t));den=np.maximum(den,sm(L['hong']+1.95,L['hong']+1.88,y)*sm(L['hong']+.85,L['hong']+.92,y)*~tan);den=np.maximum(den,sm(L['co']-.32,L['co']-.25,y)*~tan)
        c=tron(dam('#e6ebef',.88+.18*n),hexv('#343b45')*(.75+.5*n)[...,None],den);h=(1-den)*.14+n*.006;vt=G_(((y*5.2)%1)-.5,.09)*den;h,c=vet(h,c,vt,.05,.4);k=np.zeros_like(x)
        k=np.maximum(k,G_(x-.62-.1*np.sin(y*1.7),.016)*(y>L['hong']+1.95)*~tan);k=np.maximum(k,G_(y-L['nguc']-1.35+.35*x,.016)*~tan*(z>0));k=np.maximum(k,G_(np.where(tan,t,0)-1.5,.008)*tan);k=np.maximum(k,G_(np.where(tan,t,0)-.55,.008)*tan);k=np.maximum(k,G_(y-L['goi']-1.9-.2*np.sin(x*3),.018)*~tan);k=np.maximum(k,G_(y-L['goi']+1.7-.2*np.sin(x*3),.018)*~tan);h,c=vet(h,c,k*(1-den),.12,.65)
        r=np.hypot(P[...,0],(y-L['nguc']-.55));lo=sm(.26,.23,r)*(z>.3);v=sm(.34,.31,r)*(z>.3)-lo;c=tron(c,hexv('#5ae8ff')*np.ones(3),lo);c=tron(c,hexv('#343b45')*np.ones(3),v);sg=lo
        q=(G_(x-1.36,.045)*sm(.9,.7,np.abs(y-L['goi']-1.1))*(z>.3)+G_(x-1.42,.045)*sm(.8,.6,np.abs(y-L['goi']+1.0))*(z>.1))*~tan;q=np.maximum(q,0)*(1-den);c=tron(c,hexv('#5ae8ff')*np.ones(3),np.clip(q*1.5,0,1));sg=np.maximum(sg,np.clip(q*1.5,0,1));return c,h,.34+.2*n+.15*den,.35+.35*den,sg
    ve(m,f,2048);m.tl=.75;cy=H[1]-.98;R0=1.12;pf=[(R0*np.sin(a)**.8,cy+R0*1.12*-np.cos(a)) for a in np.linspace(.35,np.pi-.02,30)];mu=tien(pf,{'Head':1},64,'mu',lambda P:np.stack([P[:,0]*.92,P[:,1],(P[:,2])*1.08+H[2]],1))
    def fm(P,N,a):
        d=(P-[0,cy,H[2]])/R0;az=np.arctan2(d[...,0],d[...,2]);el=d[...,1]/1.12;e=(np.abs(az)/1.0)**4+(np.abs(el-.02-.10*np.abs(az))/.24)**4;k=sm(1.05,.95,e);v=sm(1.7,1.6,e)-k;n=fbm(P*5);c=dam('#e6ebef',.9+.16*n);c=tron(c,hexv('#343b45')*np.ones(3),v);c=tron(c,hexv('#0c2a3a')*np.ones(3),k);s=G_(el-.02-.10*np.abs(az),.075)*k*sm(.92,.86,np.abs(az));c=tron(c,hexv('#5af0ff')*np.ones(3),np.clip(s*1.3,0,1));j=G_(np.abs(az)-.30,.02)*(el<-.32)+G_(el+.42,.012)*(np.abs(az)<1.2)+G_(np.abs(az)-1.62,.018)+G_(az,.02)*(el>.45);j=np.clip(j,0,1)*(1-k);h=v*.0-k*.08+0*n;h,c=vet(h,c,j,.10,.6);g=(np.abs(((az*9)%1)-.5)<.18)*sm(.22,.18,np.abs(az))*sm(.10,.08,np.abs(el+.58));c=tron(c,hexv('#343b45')*np.ones(3),g*1.);return c,h,.32-.2*k,.4*np.ones_like(n),np.clip(s*1.3,0,1)
    ve(mu,fm,1024);mu.tl=.8;c=mu.rm;gi=ung(V,-5.4,'#dfe5ea',no=.24,co='#343b45',det=0,kieu='shoes_shoes03',gap=0,tron_='#343b45');m.xoa=BFI
    return V,*bo(V,0,'young_caucasian_male',[m,mu,gi],[],None)
