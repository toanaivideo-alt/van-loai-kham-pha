from do import *;import sys
T_=A+'textures/'
nen=lambda s:T_+f'skin_{s}.jpg'
def dye(m,mau=None,vai=None):
    '''nhuộm áo theo ảnh xám sẵn: vai(P,N,lum,goc)->màu'''
    ten=m.anh.split('/')[-1].split('.')[0];f=T_+ten+'_dye';f=f+('.jpg' if os.path.exists(f+'.jpg') else '.png');g=doc(f);S=min(2048,docm(m).shape[0]);P,N,k=bando(m,S);l=cv2.resize(g[...,:3]@np.array([.3,.55,.15]),(S,S),interpolation=cv2.INTER_AREA);go=cv2.resize(docm(m),(S,S),interpolation=cv2.INTER_AREA);l=l/max(np.median(l[k]),.05);c=vai(P,N,l,go[...,:3]) if vai else hexv(mau)*np.clip(l,.35,1.5)[...,None];a=go.copy();a[...,:3]=np.clip(c,0,1);m.anh_=a;return m
def nhan(m,S):
    '''bản đồ mã mảnh rời, và danh sách mảnh (ymin,ymax)'''
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    F,T,_=m.tam();g=coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),shape=(len(m.P),)*2);n,l=connected_components(g,directed=False);u=m.uv[T].copy();u[...,1]=1-u[...,1];o,k=ras((u*S).reshape(-1,6),l[F].astype(float).reshape(-1,3,1),S,S);i=ndi.distance_transform_edt(~k,return_distances=False,return_indices=True);return np.round(o[...,0])[i[0],i[1]].astype(int),[(m.P[l==j][:,1].min(),m.P[l==j][:,1].max()) for j in range(n)]
def aoquan(m,y=2.2):
    '''mặt nạ phần áo: các mảnh có đỉnh cao hơn y'''
    S=min(2048,docm(m).shape[0]);L,B=nhan(m,S);return np.array([b[1]>y for b in B])[L]
def xoahinh(l,P,V):
    '''xóa hình in trên ngực áo: thay sáng tối bằng mức quanh đó'''
    k=(P[...,2]>.6)&(np.abs(P[...,0])<1.0)&(P[...,1]>1.8)&(P[...,1]<4.6);b=np.median(l[k]) if k.any() else 1;return np.where(k,np.clip(l,b*.93,b*1.07),l)
dam=lambda h,l,a=.35,b=1.5:hexv(h)*np.clip(l,a,b)[...,None]
G2=lambda x,s:np.exp(-(x/s)**2)
def giay(V,ten='shoes_shoes01',mau=None,tron_=None,**k):
    m=do_(ten,V,tl=.34,rm=(.45,0,0,0),**k)
    if tron_:ve(m,lambda P,N,a:(lambda n,d:(tron(dam(mau,.82+.3*n),hexv(tron_)*np.ones(3),d),d*.05+.03*G2(((P[...,2]*2.2)%1)-.5,.06),.6))(fbm(P*5),sm(V[BFI][:,1].min()+.42,V[BFI][:,1].min()+.36,P[...,1])),1024)
    elif mau:m.anh_=nhuom(docm(m),mau,.85)
    return m
def ung(V,cao=-4.6,mau='#6a3f22',no=.10,co='#4a2a16',det=1,tl=.4,loe=.05,kieu='shoes_shoes01',gap=1,tron_=None):
    '''ủng da: giày thật ở bàn chân, ống da ôm cổ chân lên tới độ cao cao'''
    g=V[BFI][:,1].min();m=om(V,lambda P,W:(P[:,1]<cao+.42)&(P[:,1]>g+.62)&(tw(W,'FootL','FootR','LowerLegL','LowerLegR','UpperLegL','UpperLegR')>.5)&~((P[:,1]<g+1.0)&(P[:,2]>V[nhom('joint-l-ankle')].mean(0)[2]+.62)),no=lambda P,W:no+.05*sm(g+1.5,g+.7,P[:,1])+loe*sm(cao-1.4,cao,P[:,1])+gap*.035*np.sin(P[:,1]*7+np.sin(np.arctan2(P[:,2],np.abs(P[:,0])-1.4)*2)*1.6)*sm(g+.9,g+1.5,P[:,1])*sm(g+3.4,g+2.2,P[:,1]),ten='ung',chia=1);P=m.P;P[:,1]=np.minimum(P[:,1],cao);cy=g+.7
    def f(P,N,a):
        n=fbm(P*4,3);y=P[...,1]-g;c=dam(mau,.80+.40*n);h=n*.02;v=sm(cao-.30-g,cao-.26-g,y);c=tron(c,hexv(co)*(.8+.4*n)[...,None],v);h=h+v*.05-.05*np.exp(-((y-cao+g+.34)/.02)**2);s=np.exp(-((np.abs(N[...,0])-.99)/.02)**2)*(np.abs(N[...,2])<.15);c=c*(1-.35*s)[...,None];h=h-.05*s
        if det:
            for yy in(1.05,cao-g-.75):
                t=sm(.13,.10,np.abs(y-yy));k=t*sm(.10,.07,np.abs(np.abs(P[...,0])-1.55))*(N[...,2]>.3);c=tron(c,hexv(co)*.9,t);h=h+t*.08;c=tron(c,hexv('#c9a050')*np.ones(3),k);h=h+k*.05
        return c,h,.45+.3*(1-n)
    ve(m,f,1024);m.tl=tl;s=giay(V,kieu,mau,tron_);s.xoa=np.r_[s.xoa,m.xoa];m.giay=s;return m
def gang_(V,dai=.35,mau='#5a3a22',no=.05,vien='#3a2416',ngon=1,tl=.36):
    '''găng tay; dai: phần cẳng tay được bọc (0..1); ngon=0: hở ngón'''
    J=khop(V)
    def dk(P,W):
        r=np.zeros(len(P),bool)
        for s in'lr':S=s.upper();h,e=J['hand_'+s],J['lowerarm_'+s];d=e-h;t=((P-h)@d)/(d@d);tay=tw(W,'LowerArm'+S,'Hand'+S,*[f+str(k)+S for f in'Thumb Index Middle Ring Pinky'.split() for k in(1,2,3)]);q=(tay>.5)&(t<dai);
        # gộp hai tay
        for s in'lr':
            S=s.upper();h,e=J['hand_'+s],J['lowerarm_'+s];d=e-h;t=((P-h)@d)/(d@d);tay=tw(W,'LowerArm'+S,'UpperArm'+S,'Hand'+S,*[f+str(k)+S for f in'Thumb Index Middle Ring Pinky'.split() for k in(1,2,3)]);q=(tay>.5)&(t<dai)
            if not ngon:q&=tw(W,*[f+str(k)+S for f in'Index Middle Ring Pinky'.split() for k in(2,3)],'Thumb3'+S)<.35
            r|=q
        return r
    m=om(V,dk,no=no,ten='gang');cv=J
    def f(P,N,a):
        n=fbm(P*8,4);c=dam(mau,.75+.5*n);h=n*.04
        for s in'lr':hh,e=J['hand_'+s],J['lowerarm_'+s];d=e-hh;t=((P-hh)@d)/(d@d)+(np.sign(P[...,0])*(1 if s=='l' else -1)<0)*9;v=sm(dai-.09,dai-.07,t)*(t<2);c=tron(c,hexv(vien),v);h=h+v*.05
        return c,h,.55+.3*(1-n)
    ve(m,f,1024);m.tl=tl;return m
def that(V,y=.95,cao=.34,mau='#5a3820',khoa='#d8b04a',no=.10,yb=None):
    '''thắt lưng da có khóa'''
    m=om(V,lambda P,W:(np.abs(P[:,1]-y)<cao*.5+.22)&(tw(W,'Hips','Abdomen','Torso','UpperLegL','UpperLegR')>.8)&(np.abs(P[:,0])<2.2),no=no,ten='that',chia=1);P=m.P;P[:,1]=np.clip(P[:,1],y-cao/2,y+cao/2)
    def f(P,N,a):
        n=fbm(P*9);yy=np.abs(P[...,1]-y)/(cao/2);x=P[...,0];c=dam(mau,.75+.5*n);h=n*.03-.06*np.exp(-((yy-.8)/.06)**2);k=(N[...,2]>.2)*sm(.30,.27,np.abs(x))*sm(1.04,.96,yy);lo=sm(.19,.16,np.abs(x))*sm(.62,.52,yy)*(N[...,2]>.2);kk=np.clip(k-lo,0,1);c=tron(c,hexv(khoa)*(.8+.4*n)[...,None],kk);return c,h+kk*.10,.5-.2*kk,kk*.9
    ve(m,f,1024);m.tl=.3;return m
def bo(V,nu,da_,dac,toc,mat='brown',mk={},than_=.42,xoa=None,vong=1,bare=0):
    '''gộp da + đồ'''
    dac=[q for m in dac for q in([m,m.giay] if hasattr(m,'giay') else [m])];x=set()
    for m in dac:x|=set(map(int,getattr(m,'xoa',[])))
    b=da(V,thut(V,sorted(x),vong) if x else [])
    if b.Q:b.anh=nen(da_);dan(b,V,**(mk or {}))
    return (tachda(b,nguoi_=than_) if b.Q else [])+dac+([mat_(V,mat)] if mat else []),toc
def ramchan(V,mau='#3a2a20',d=.6):
    '''râu lún phún tô trên da'''
    mo=moi(V);
    def f(P,N,c):
        y=P[...,1]-mo[1];z=mo[2]-P[...,2];cx=np.abs(P[...,0]);t=sm(.05,-.18,y-.62*np.clip(z-.42,0,2)-.10*sm(.2,.42,cx))*sm(-1.6,-1.0,y)*sm(1.75,1.3,z)*sm(-1.2,-.8,y-.45*np.clip(z-.6,0,2));t=np.maximum(t,sm(.06,.13,y)*sm(.40,.29,y+.25*cx)*sm(.6,.4,cx)*sm(.62,.4,z));t=np.maximum(t,sm(1.0,1.12,z)*sm(1.62,1.5,z)*sm(1.35,1.1,y)*sm(-.4,-.1,y)*sm(.55,.65,cx)*sm(.8,.74,cx));n=nhieu(np.stack([P[...,0]*42,P[...,1]*16,P[...,2]*42],-1));return tron(c,np.broadcast_to(hexv(mau),c.shape),np.clip(t*d*(.45+.9*n),0,.95))
    return f
NV={}
def nhanvat(i,nu,cao=None):
    def d(f):NV[i]=(f,nu,cao or(2.80 if nu else 2.90));return f
    return d
nuV=lambda co=.5,can=.33,toc=(('caucasian',1),),diu=1.,them=():mattiep(than(1,co,can,toc=toc,them=them),1,diu)
namV=lambda co=.68,can=.45,toc=(('caucasian',1),),diu=.7,them=(),tuoi='young':mattiep(than(0,co,can,toc=toc,them=them,tuoi=tuoi),0,diu)
def lmoi(h,d=.55):return dict(moi_=(h,d),ma=.35)
@nhanvat(0,1)
def f0():
    V=nuV(.52,.34);q=do_('outfit_female_casualsuit02',V,1,.03,tl=.55,rm=(.88,0,0,0));ao=aoquan(q)
    def v(P,N,l,g):
        l2=xoahinh(l,P,V);n=fbm(P*5);c=dam('#7d8a4a',l2*(.88+.24*n));v=sm(1.15,1.28,l)*0;q=dam('#a98a5c',np.clip(l,.55,1.25)*(.85+.3*n));return np.where(ao[...,None],c,q)
    dye(q,vai=v);u=ung(V,-4.55,'#6e4526');g=gang_(V,.16,'#6a4428',ngon=0)
    return V,*bo(V,1,'young_caucasian_female',[q,u,g],[tocn('ponytail01',V,'#6a3d20'),may(V,1,'#5a3018'),mi(V,2)],'green',lmoi('#c8605a'))
@nhanvat(1,0)
def f1():
    V=namV(.72,.45);q=do_('outfit_male_casualsuit05',V,1,tl=.6,rm=(.85,0,0,0))
    def v(P,N,l,g):
        ao=g[...,1]>=g[...,2];so=(g[...,0]>g[...,1]*1.35);jean=(g[...,2]>g[...,0]*1.12);n=fbm(P*4);c=dam('#7a5a38',np.clip(l,.4,1.4)*(.8+.4*n));c=np.where(jean[...,None],dam('#6d6a4e',np.clip(l*.8,.5,1.2)),c);return np.where(((~ao)&~jean|so)[...,None],dam('#d8cba8',np.clip(l*.9,.6,1.15)),c)
    dye(q,vai=v);return V,*bo(V,0,'young_caucasian_male',[q,giay(V)],[tocn('short02',V,'#4a2e1c'),may(V,12,'#3a2416'),mi(V,1),],'blue',dict(xam=ramchan(V,'#3a2416',.75)))
@nhanvat(4,1)
def f4():
    V=nuV(.72,.34,(('caucasian',.6),('african',.4)));q=do_('outfit_female_sportsuit01',V,1,.03,rm=(.85,0,0,0))
    def v(P,N,l,g):
        q=o_vuong(np.stack([P[...,0]*1.1,P[...,1]*1.6,P[...,2]*1.1],-1)+fbm(P*1.5,3)[...,None]*2.2,5)[2];c=hexv('#5d6a3e')*np.ones(P.shape);c=np.where((q>.45)[...,None],hexv('#3c4a2c'),c);c=np.where((q>.72)[...,None],hexv('#8a8358'),c);c=np.where((q>.9)[...,None],hexv('#2a2f22'),c);c=c*np.clip(l,.6,1.25)[...,None]*(.85+.3*fbm(P*9))[...,None];return np.where((P[...,1]>1.35)[...,None],dam('#2e332c',xoahinh(l,P,V)),c)
    dye(q,vai=v);gi=om(V,lambda P,W:(P[:,1]>1.75)&(P[:,1]<4.75)&(tw(W,'Torso','Chest','Abdomen','ShoulderL','ShoulderR','Neck')>.55)&(np.abs(P[:,0])<1.55),no=.20,ten='giap',chia=1)
    def vg(P,N,a):
        x,y,z=P[...,0],P[...,1],P[...,2];n=fbm(P*6);c=dam('#4c5438',.75+.45*n);h=n*.03;m=np.minimum(np.abs(((y+.05*np.sin(x*3))*1.75)%1-.5),.5);k=np.exp(-((m-.5)/.05)**2);h=h-k*.12;c=c*(1-.45*k)[...,None];v=np.exp(-((np.abs(x)-.95)/.05)**2);h=h-v*.12;c=c*(1-.4*v)[...,None];tu=(z>.5)&(np.abs(np.abs(x)-.52)<.33)&(y>2.0)&(y<2.75);c=np.where(tu[...,None],dam('#3c4430',.8+.4*n),c);h=h+tu*.16;hu=(z>.6)&(np.abs(x-.55)<.2)&(np.abs(y-3.95)<.1);c=np.where(hu[...,None],hexv('#d8a83a'),c);return c,h,.75-.2*n
    ve(gi,vg,1024);return V,*bo(V,1,'young_caucasian_female',[q,gi,ung(V,-4.7,'#2c2b26',co='#191815'),that(V,1.05,.34,'#2b2a22','#8a9098',no=.16),gang_(V,.22,'#2c2b26',ngon=0)],[tocn('elvs_french_braid_variation',V,'#3a2316'),may(V,2,'#2a1810'),mi(V,2)],'brown',dict(moi_=('#b0605a',.4),ma=.2,sam=.92))
@nhanvat(6,0)
def f6():
    V=namV(.6,.62,diu=1.);q=do_('outfit_male_worksuit01',V,1,tl=.6,rm=(.9,0,0,0));a=docm(q)
    def v(P,N,l,g):
        tr=(g.min(-1)>.62)&(g.max(-1)-g.min(-1)<.16);k=(np.abs(((P[...,1]*2.2)%1)-.5)<.12)|(np.abs(((P[...,0]*2.2+P[...,2])%1)-.5)<.12);s=tron(dam('#c2402e',np.clip(l*.55,.6,1.05)),hexv('#f0dcc0')*np.ones(3),k*.55);return np.where(tr[...,None],s,np.clip(g*np.array([.9,.98,1.02]),0,1))
    dye(q,vai=v);m=do_('hat_fedora01',V,1,tl=.42,rm=(.9,0,0,0));c=m.P.mean(0);d=m.P-c;m.P=c+d*np.array([1.22,1.02,1.18])+[0,.05,0]
    def vm(P,N,a):r=np.arctan2(P[...,0],P[...,2]-c[2]);t=np.sin(r*70)*np.sin(P[...,1]*42+np.hypot(P[...,0],P[...,2]-c[2])*42);n=fbm(P*8);b=sm(.11,.07,np.abs(P[...,1]-c[1]+.17))*(np.hypot(P[...,0],P[...,2]-c[2])<1.15);return tron(dam('#d9b566',.8+.16*t+.25*n),hexv('#a8372a'),b),t*.05,.9
    ve(m,vm,1024);return V,*bo(V,0,'middleage_caucasian_male',[q,giay(V,mau='#5a4630'),m],[tocn('short01',V,'#7a4a24'),may(V,9,'#5a3a20'),mi(V,1),rau(V,'#7a4a28',.12,5,day=.35)],'green',dict(ma=.35))
