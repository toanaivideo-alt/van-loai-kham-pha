import sys;import dep;dep.DAY=2.6;dep.LONG=1.35
from kl import *;import kl as K_,lam as L_,ca as C_,thu as T_
V='moi/glb/vua/';ghi0=Mau.ghi
def tia_(m,o,d,bv):
    h=bv.ray_cast(Vector(o),Vector(d));return None if h[0] is None else (np.array(h[0]),np.array(h[1]),m.W[m.F[h[2]]].mean(0),h[2])
def tinh(m,p,d,dai,r,c0,c1,mat,W,keep=1.,n=6,nghieng=0):   # tinh thể / gai: thân thon, đỉnh nhọn
    d=U(d);x=U(np.cross(A(.3,1,.2),d));y=np.cross(d,x);P=[];C=[];F=[]
    for f,rr,t in((-.12,.8,0),(.35,1.,.25),(.62,.72,.55)):
        for h in range(n):a=h/n*2*np.pi+nghieng;P.append(p+d*dai*f+(x*np.cos(a)+y*np.sin(a))*r*rr);C.append(mix(c0,c1,t))
    P.append(p+d*dai);C.append(c1)
    for k in range(2):
        for h in range(n):a,b=k*n+h,k*n+(h+1)%n;F+=[(a,b,a+n),(b,b+n,a+n)]
    for h in range(n):F.append((2*n+h,2*n+(h+1)%n,3*n))
    P=np.array(P);F=np.array(F);Q=P[F].reshape(-1,3);N=np.repeat(U(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])),3,0)
    m.them(Q,np.arange(len(Q)).reshape(-1,3),np.array(C)[F].reshape(-1,3),mat,None,0,keep,N=N,W=np.repeat(c_(W)[None],len(Q),0))
def ong(m,pts,r0,r1,c0,c1,mat,W,keep=1.,n=7,seg=10):        # nhánh cong (sừng, san hô, dây leo)
    pts=c_(pts);t=np.linspace(0,len(pts)-1,seg+1);i=np.minimum(t.astype(int),len(pts)-2);u=(t-i)[:,None];k=lambda j:pts[np.clip(j,0,len(pts)-1)];q=.5*(2*k(i)+(k(i+1)-k(i-1))*u+(2*k(i-1)-5*k(i)+4*k(i+1)-k(i+2))*u*u+(3*k(i)-k(i-1)-3*k(i+1)+k(i+2))*u**3);T=U(np.gradient(q,axis=0));P=[];C=[];F=[]
    for s in range(seg+1):
        x=U(np.cross(T[s],A(.21,.93,.3)));y=np.cross(T[s],x);r=r0+(r1-r0)*s/seg
        for h in range(n):a=h/n*2*np.pi;P.append(q[s]+(x*np.cos(a)+y*np.sin(a))*r);C.append(mix(c0,c1,s/seg))
    for s in range(seg):
        for h in range(n):a,b=s*n+h,s*n+(h+1)%n;F+=[(a,b,a+n),(b,b+n,a+n)]
    P.append(q[-1]+T[-1]*r1);C.append(c1)
    for h in range(n):F.append((seg*n+h,seg*n+(h+1)%n,len(P)-1))
    m.them(P,F,np.array(C),mat,None,0,keep,W=np.repeat(c_(W)[None],len(P),0));return q
def la(m,p,d,up,dai,rong,c0,c1,mat,W,keep=1.):
    d=U(d);x=U(np.cross(up,d));u=np.cross(d,x);P=[p,p+d*dai*.45+x*rong+u*dai*.10,p+d*dai*.45-x*rong+u*dai*.10,p+d*dai+u*dai*-.05,p+d*dai*.5+u*dai*.02];F=[(0,1,4),(4,1,3),(0,4,2),(4,3,2)];F+=[f[::-1] for f in F];P=np.array(P+P)
    F=[tuple(F[i]) if i<4 else tuple(j+5 for j in F[i]) for i in range(8)];m.them(P,F,np.array([c0,c1,c1,c1,c0]*2),mat,None,0,keep,W=np.repeat(c_(W)[None],10,0))
def lung(m,bv,zs,xx=0):
    for zz in zs:
        h=tia_(m,(xx,99,zz),(0,-1,0),bv)
        if h:yield h
def nhuom(m,f,mats=None):   # đổi màu lông, mắt đã gắn
    m.X=[(x[0],x[1],x[2],f(x[3],x[0]) if (mats is None or m.mats[x[5]] in mats) and len(x[0])>300 else x[3],*x[4:]) for x in m.X]
gr=np.random.default_rng(12)
sang=lambda C:C@A(.3,.59,.11)
def rung(m,C):      # Đại Ngàn: hươu phủ rêu, gạc nở hoa
    P,N=m.P,m.vn();S=m.size;mos=sm(.15,.8,N[:,1]+(fbm(P*4)-.5)*1.1)*(P[:,1]>1.9);g1,g2=hexl('#3f7a2c'),hexl('#9ccc4a');C=mix(C*A(.75,.85,.6),mix(g1,g2,noise(P*9)),mos*.9);r=np.abs(fbm(P*2.1+5)-.5);dg=sm(.022,.003,m.loang(r,1))*(P[:,1]>1.5)*(m.bw('Head')<.4);C=mix(C,hexl('#a8ff5a'),dg);m.phat=dg*.9
    nhuom(m,lambda c,p:mix(c,mix(hexl('#5a8a35'),hexl('#e4f0a0'),np.clip(sang(c)*1.5,0,1)),.55));bv=m.bvh();mt='Material.003'
    H=m.bp['Head'];w=np.zeros(len(m.bn));w[m.B['Head']]=1
    nd=[i for i in m.cung][0];a=m.j['meshes'][m.j['nodes'][nd]['mesh']]['primitives'][0]['attributes'];Q=m.acc(a['POSITION']).astype(float);M=m.wm[nd];Q=Q@M[:3,:3].T+M[:3,3];d=np.linalg.norm(Q-Q[np.argmin(Q[:,1])],axis=1)
    old=m.mauc;m.mauc=lambda p,n:mix(old(p,n)*.8,mix(g1,g2,noise(p*9)),sm(.3,.9,n[:,1])*.75)
    # gạc lớn thêm bằng nhánh, lá, hoa phát sáng
    xa=np.argsort(-Q[:,1])[:1];
    sel=gr.choice(np.where(d>np.percentile(d,35))[0],95,replace=False)
    for k,i in enumerate(sel):
        p=Q[i];dd=U(gr.normal(size=3)+A(0,-.35,0));la(m,p,dd,(0,1,0),gr.uniform(.10,.20),gr.uniform(.035,.06),g1,g2*1.05,mt,w)
        if k%5==0:
            c=[hexl('#ffe27a'),hexl('#ff9ad0'),hexl('#b8f4ff')][k//5%3]
            for t in range(5):la(m,p,(np.cos(t*1.2566),.45,np.sin(t*1.2566)),(0,1,0),.085,.034,c,c,mt,w,.25)
            cau(m,p+A(0,.012,0),(.02,)*3,hexl('#fff6c0'),mt,'Head',6,4,0,.25)
    for i in gr.choice(np.where(d>np.percentile(d,50))[0],14,replace=False):p=Q[i];L=gr.uniform(.3,.7);q=ong(m,[p,p+A(gr.uniform(-.04,.04),-L*.5,.03),p+A(gr.uniform(-.06,.06),-L,0)],.010,.005,g1,g2,mt,w,seg=5,n=4);[la(m,x,(gr.choice([-1,1]),-.6,gr.uniform(-1,1)),(0,1,0),.075,.026,g1,g2,mt,w) for x in q[1:]]
    m.long_(lambda p,n,W:sm(.35,.8,n[:,1])*(p[:,1]>2.2)*(m.bw('Head',W=W)<.3),lambda p,n:np.c_[p[:,0]*.4,0*p[:,0]+.2,0*p[:,0]-1],.17,.040,110,lambda b,n,W:np.stack([g1,g2]),mt,nang=.55,cach=.08,cong=.3,doan=2,seed=31)
    return C
def tuyet(m,C):     # Bạch Phong: sói băng
    P,N=m.P,m.vn();l=np.clip(sang(C)*2.2,0,1);f=lambda c,p:mix(mix(hexl('#33598f'),hexl('#dcefff'),np.clip(sang(c)*2.4,0,1)**1.05),c,(sang(c)<.012)*.9);C=f(C,P);C=mix(C,hexl('#3f6fae'),sm(.2,.95,N[:,1])*.55);nhuom(m,f);bv=m.bvh();mt='Main'
    for i,h in enumerate(lung(m,bv,np.linspace(1.35,-1.05,15))):
        for s in((0,) if i%2 else (-1,1)):
            p,n,W,_=h;q=tia_(m,(s*.24,99,p[2]),(0,-1,0),bv) if s else h
            if q:L=(.62 if s==0 else .40)*(.55+.75*np.exp(-((p[2]-.75)/.75)**2));tinh(m,q[0],q[1]+A(s*.35,.4,-.75),L,L*.17,hexl('#4fa8e8'),hexl('#e6fbff'),mt,q[2],.25 if i%3==0 else .6)
    for s in(1,-1):
        for k,(yy,zz) in enumerate(((1.75,1.05),(1.60,.85),(1.85,.80),(1.70,1.25))):
            h=tia_(m,(s*3,yy,zz),(-s,0,0),bv)
            if h:tinh(m,h[0],h[1]+A(0,.7,-.5),.42-.05*k,.065,hexl('#4fa8e8'),hexl('#e6fbff'),mt,h[2],.25 if k==0 else .6)
    w=np.zeros(len(m.bn));w[m.B['Head']]=1
    for a in np.linspace(-1.1,1.1,7):   # vương miện băng
        h=tia_(m,(np.sin(a)*.17,9,2.10-.05*np.cos(a)),(0,-1,0),bv)
        if h:tinh(m,h[0],A(np.sin(a)*.5,1,-.45),.34+.22*np.cos(a),.040,hexl('#6fc6ff'),hexl('#ffffff'),mt,w,.25)
    # mắt sáng xanh
    m.X=[(x[0],x[1],x[2],np.where((x[3][:,:1]>x[3][:,2:]*1.6),x[3][:,[2,1,0]]*1.6+.05,x[3]),*x[4:]) if m.mats[x[5]]=='Eyes_Black' else x for x in m.X];return np.clip(C,0,1)
def lua(m,C):       # Hỏa Long
    P,N=m.P,m.vn();r=np.abs(fbm(P*.62+3)-.5);nt=sm(.050,.010,m.loang(r,1))*(m.bw('Head')<2);rg=np.isin(np.arange(len(P)),np.unique(m.F[m.FM==m.mats.index('LightYellow')]));b=mix(hexl('#2a2024'),hexl('#4a3836'),fbm(P*1.7));C1=mix(b,hexl('#7a2a1a'),sm(-.1,-.8,N[:,1])*.7);C1=mix(C1,mix(hexl('#ff3a08'),hexl('#ffd23a'),sm(.02,.0,r)),nt*(~rg));m.phat=m.loang(nt,1)*(~rg);C=np.where(rg[:,None],C,C1)
    f=lambda c,p:mix(c,mix(hexl('#3a1a14'),hexl('#ff8a1a'),np.clip(sang(c)*3,0,1)),.85);m.X=[(x[0],x[1],x[2],f(x[3],x[0]),*x[4:6],x[6],.25 if gr.random()<.35 else 1) if m.mats[x[5]]=='Green' and len(x[0])<30 else x for x in m.X];m.X=[(x[0],x[1],x[2],mix(b.mean(0),hexl('#6a2a1a'),.3)[None]*np.ones((len(x[0]),1)),*x[4:]) if m.mats[x[5]]=='Green' and len(x[0])>=60 else x for x in m.X]
    bv=m.bvh();mt='Green'
    for i,h in enumerate(lung(m,bv,np.linspace(9.0,-12,22))):
        p,n,W,_=h;L=(1.0+2.3*np.exp(-((p[2]-1.0)/5.5)**2));tinh(m,p,n+A(0,.8,-.55),L,L*.20,hexl('#2a1a18'),hexl('#ff7a1a'),mt,W,.25 if i%2 else 1.)
        for s in(1,-1):
            q=tia_(m,(s*.85,99,p[2]),(0,-1,0),bv)
            if q and i%2==0 and p[2]>-6:tinh(m,q[0],q[1]+A(s*.5,.5,-.5),L*.62,L*.13,hexl('#2a1a18'),hexl('#ff5a10'),mt,q[2])
    w=np.zeros(len(m.bn));w[m.B['Head']]=1
    for s in(1,-1):
        for z_,L,o in((10.2,2.3,.95),(9.7,1.6,1.15),(11.4,1.0,.8)):
            h=tia_(m,(s*o,99,z_),(0,-1,0),bv)
            if h:p=h[0];ong(m,[p-A(0,.2,0),p+A(s*.35,.55,-.45)*L*.55,p+A(s*.55,1.15,-.55)*L*.7,p+A(s*.35,1.75,-.25)*L*.7],.24*L/2.3,.03,hexl('#2a1a18'),hexl('#ff9a2a'),mt,w,seg=8)
    return C
def vang(m,C):      # Kim Giác: bò mộng sừng vàng
    P,N=m.P,m.vn();hn=m.matv('Horns');H=P[:,1].max();b=mix(hexl('#5a2a14'),hexl('#b8742a'),np.clip(fbm(P*2.2)*1.2-.1+N[:,1]*.25,0,1));k=1-sm(.4,.9,hn);l=np.clip(sang(C)/.02,.35,1.6)[:,None];C=mix(C,b*np.clip(l,.55,1.25),k*.92);C=mix(C,mix(hexl('#a8701a'),hexl('#ffe27a'),sm(-.4,.9,N[:,1])),sm(.4,.9,hn))
    # sừng to gấp bội
    for s in(1,-1):
        t=(hn>.5)&(s*P[:,0]>0);b0=P[t][np.argmin(np.abs(P[t][:,0]))];w=t[:,None];P[:]=np.where(w,b0+(P-b0)*1.0,P)
    r=np.abs(fbm(P*1.7+9)-.5);nt=sm(.024,.004,m.loang(r,1))*(hn<.1)*sm(.25,.5,P[:,1]/H)*(m.bw('Head')<.5);C=mix(C,hexl('#ffc22a'),nt);m.phat=nt*.8;nhuom(m,lambda c,p:mix(hexl('#7a3a14'),hexl('#ffcf5a'),np.clip(sang(c)*14,0,1)));bv=m.bvh();mt='Main';wh=np.zeros(len(m.bn));wh[m.B['Head']]=1
    for s in(1,-1):
        b0=P[(hn>.5)&(s*P[:,0]>0)];p=b0[np.argmin(np.abs(b0[:,0]))];q=ong(m,[p,p+A(s*.62,.10,.10),p+A(s*1.18,.42,.30),p+A(s*1.22,1.05,.42),p+A(s*.90,1.50,.40)],.175,.015,hexl('#a8701a'),hexl('#fff0a0'),'Horns',wh,n=12,seg=20)
        for k in range(2,14,2):
            d=U(q[k+1]-q[k-1]);R=.175*(1-k/20)+.022
            x=U(np.cross(d,A(0,1,.3)));y=np.cross(d,x);pp=[];FF=[]
            for a in range(14):
                t=a/14*6.2832
                for u,v in((-.02,0),(0,.022),(.02,0)):pp.append(q[k]+d*u+(x*np.cos(t)+y*np.sin(t))*(R-.012+v))
            for a in range(14):
                for j in range(2):i0=a*3+j;i1=(a+1)%14*3+j;FF+=[(i0,i1,i0+1),(i1,i1+1,i0+1)]
            m.them(pp,[f[::-1] for f in FF],hexl('#ffe58a'),'Horns',None,0,.25 if k%4==0 else 1,W=np.repeat(wh[None],len(pp),0))
    for i,h in enumerate(lung(m,bv,np.linspace(1.35,-1.6,13))):
        p,n,W,_=h;L=.30+.34*np.exp(-((p[2]-.6)/.7)**2);tinh(m,p,n+A(0,.5,-.6),L,.12,hexl('#8a5a1a'),hexl('#ffe27a'),mt,W,1 if i%2 else .25,5)
    LL=lambda loc,h_,d,r_,n_,sd:m.long_(loc,h_,d,r_,n_,lambda b_,n,W:np.stack([hexl('#6a2f12'),hexl('#ffbf4a')]),mt,nang=.35,cach=.05,cong=.2,doan=2,seed=sd)
    LL(lambda p,n,W:m.bw('Neck1','Neck2','Neck3','Torso3',W=W)*(p[:,1]>.35*H)*(m.bw('Head',W=W)<.4),lambda p,n:np.c_[p[:,0]*.3,0*p[:,0]-.9,0*p[:,0]-.5],.42,.060,150,41);return np.clip(C,0,1)
def cat(m,C):       # Cát Xà: rắn cát đội vương miện
    P,N=m.P,m.vn();x,y,z=P.T;bg=m.matv('LightGreen');rd=m.matv('Red')+m.matv('Teeth')+m.matv('Purple');q=np.arctan2(x,z)*2+y*7+np.hypot(x,z)*4;v=sm(.25,.55,np.sin(q*1.4)+(fbm(P*6)-.5));b=mix(hexl('#e0a24a'),hexl('#8a4a20'),v);b=mix(b,hexl('#1fb5b0'),sm(.80,.95,np.sin(q*1.4+1.7))*.95);b=mix(b,hexl('#ffe9b0'),np.clip(bg,0,1));b=b*(.72+.36*(np.abs(np.sin(y*46)*np.sin((x+z)*40))<.55))[:,None]*(.8+.3*sm(-.6,.8,N[:,1]))[:,None];C=np.where((rd>.4)[:,None],C,b);m.phat=m.loang(sm(.82,.96,np.sin(q*1.4+1.7))*(rd<.1)*(bg<.2),1)*.8
    m.X=[(x_[0],x_[1],x_[2],np.repeat(hexl('#c8843a')[None],len(x_[0]),0)*(.35+.9*np.clip(sang(x_[3])*6,0,1))[:,None],*x_[4:]) if m.mats[x_[5]]=='DarkGreen' else x_ for x_ in m.X];bv=m.bvh();mt='DarkGreen';i0=cKDTree(P)
    for a in np.linspace(-2.0,2.0,9):     # vương miện gai vàng quanh gáy
        h=tia_(m,(np.sin(a)*.30,9,.50-.16*np.cos(a)),(0,-1,0),bv)
        if h:L=.26+.30*np.cos(a*.7);tinh(m,h[0],A(np.sin(a)*.75,1,-.55),L,.05,hexl('#a8701a'),hexl('#ffe27a'),mt,h[2])
    h=tia_(m,(0,9,.88),(0,-1,0),bv)
    if h:tinh(m,h[0]+A(0,-.02,0),h[1],.13,.075,hexl('#0fa8c8'),hexl('#a8fbff'),mt,h[2],.25,8)
    for s in(1,-1):
        h=tia_(m,(s*.30,9,.42),(0,-1,0),bv)
        if h:p=h[0];ong(m,[p-A(0,.05,0),p+A(s*.18,.20,-.12),p+A(s*.42,.32,-.38),p+A(s*.50,.62,-.52)],.075,.008,hexl('#6a3a18'),hexl('#ffe9b0'),mt,h[2],n=9)
    # gai dọc thân: đỉnh cao nhất theo lưới
    vi=np.where((N[:,1]>.80)&(y<1.6)&(rd<.1))[0];gr.shuffle(vi);dd=[]
    for i in vi:
        if len(dd)>46:break
        if all(np.linalg.norm(P[i]-P[j])>.17 for j in dd):dd.append(i);tinh(m,P[i],N[i]+A(0,.4,0),.13,.035,hexl('#8a5a1a'),hexl('#ffe27a'),mt,m.W[i],1,5)
    return np.clip(C,0,1)
def dam(m,C):       # Lục Thiềm: ếch đầm lầy đội nấm
    P,N=m.P,m.vn();x,y,z=P.T;tr=np.clip(bg:=m.loang(m.matv('Yellow'),1),0,1);w=noise(P*11);wt=sm(.62,.80,w)*sm(-.2,.4,N[:,1]);m.P=P=P+N*(wt*.035)[:,None];b=mix(hexl('#1f4a2c'),hexl('#6f9a3a'),fbm(P*3.2)*1.1);b=mix(b,hexl('#c8e86a'),wt*.8);b=mix(b,hexl('#d8d09a'),sm(.0,-.7,N[:,1])*.85);C=b*np.clip(sang(C)*4,.55,1.1)[:,None];m.phat=sm(.74,.86,w)*(N[:,1]>.1)*.75;C=mix(C,hexl('#7affa0'),m.phat)
    m.X=[(x_[0],x_[1],x_[2],np.where((x_[3][:,:1]>x_[3][:,1:2]*3),x_[3]*A(1.2,.2,1)+A(0,.42,0)*x_[3][:,:1],x_[3]) if m.mats[x_[5]]=='Red' else np.repeat(hexl('#3a6a30')[None],len(x_[0]),0)*(.35+np.clip(sang(x_[3])*2,0,.8))[:,None] if m.mats[x_[5]]=='Green' and len(x_[0])>60 else x_[3],*x_[4:]) for x_ in m.X];bv=m.bvh();mt='Green'
    def nam(p,n,W,k,c,sg):
        n=U(n+A(0,.9,0));q=ong(m,[p-n*.03,p+n*.16*k,p+n*.30*k+A(.02,0,.01)],.040*k,.028*k,hexl('#e8dcc0'),hexl('#fff6e0'),mt,W,seg=4);t=q[-1];X=U(np.cross(n,A(.3,.1,1)));Y=np.cross(n,X);PP=[];FF=[];CC=[];K=14
        for r_,h_,cc in((.0,.105,1.15),(.09,.085,1.1),(.155,.03,1),(.175,-.025,.8),(.10,-.012,.5),(.0,.0,.45)):
            for a in range(K):th=a/K*6.2832;PP.append(t+(X*np.cos(th)+Y*np.sin(th))*r_*k+n*h_*k);d=(.5+.5*np.sin(th*3+r_*40))>.86 and .05<r_<.16;CC.append(hexl('#fffbe0') if d else c*cc)
        for j in range(5):
            for a in range(K):i0=j*K+a;i1=j*K+(a+1)%K;FF+=[(i0,i0+K,i1),(i1,i0+K,i1+K)]
        m.them(PP,FF,np.clip(np.array(CC),0,1),mt,None,0,.25 if sg else 1,W=np.repeat(c_(W)[None],len(PP),0))
    dd=[]
    for _ in range(400):
        if len(dd)>22:break
        h=tia_(m,(gr.uniform(-.62,.62),9,gr.uniform(-1.0,.55)),(0,-1,0),bv)
        if h and h[1][1]>.35 and h[0][1]>.75 and all(np.linalg.norm(h[0]-q)>.20 for q in dd):dd.append(h[0]);k=gr.uniform(.6,1.7);sg=len(dd)%3==0;nam(h[0],h[1],h[2],k,hexl('#5affc8' if sg else ['#e2412f','#c94fb0'][len(dd)%2]),sg)
    for a in np.linspace(-1.3,1.3,7):
        h=tia_(m,(np.sin(a)*.27,9,1.02-.16*np.cos(a)),(0,-1,0),bv)
        if h:tinh(m,h[0],A(np.sin(a)*.55,1,-.25),.24+.16*np.cos(a),.032,hexl('#a8701a'),hexl('#ffe27a'),mt,h[2])
    return np.clip(C,0,1)
def bien(m,C):      # Thâm Hải: cá voi phát quang, san hô trên lưng
    P,N=m.P,m.vn();S=m.size;b=mix(hexl('#0c2a5a'),hexl('#1f6fb0'),fbm(P*(7/S))*.9);b=mix(b,hexl('#cfe8f4'),sm(-.05,-.7,N[:,1])*.85);C=b;w=noise(P*(30/S));ln=np.abs(np.sin(P[:,2]*(26/S)+np.abs(P[:,0])*(10/S))+0);m.phat=np.maximum(sm(.76,.86,noise(P*(44/S)))*(N[:,1]>-.35),sm(.10,.02,ln)*sm(.42,.15,np.abs(N[:,1])));C=mix(C,hexl('#4ff0ff'),m.phat);bv=m.bvh();mt=m.mats[0];z0,z1=P[:,2].min(),P[:,2].max();col=['#ff6a8a','#ffb03a','#c86aff','#ff8a5a','#5affd0']
    m.X=[(x_[0],x_[1],x_[2],np.repeat(hexl('#164a80')[None],len(x_[0]),0) if sang(x_[3]).max()<.25 and len(x_[0])>60 and np.ptp(x_[3],axis=0).max()<.12 else x_[3],*x_[4:]) for x_ in m.X];dd=[]
    for _ in range(900):
        if len(dd)>54:break
        zz=gr.uniform(z0+.35*(z1-z0),z1-.10*(z1-z0));h=tia_(m,(gr.normal()*.055*S,99,zz),(0,-1,0),bv)
        if not h or h[1][1]<.55 or any(np.linalg.norm(h[0]-q)<.028*S for q in dd):continue
        dd.append(h[0]);p,n,W,_=h;c=hexl(col[len(dd)%5]);k=S*gr.uniform(.018,.050)*(1.35 if abs(p[0])<.03*S else .8);sg=.25 if len(dd)%4==0 else 1
        for j in range(5):
            d=U(n*1.3+gr.normal(size=3)*.75);e=p+d*k;ong(m,[p-n*.05*k,p+d*k*.5+gr.normal(size=3)*k*.07,e],k*.13,k*.055,c*.55,np.minimum(c*1.2,1),mt,W,sg,n=5,seg=4)
            for t in range(2):d2=U(d+gr.normal(size=3)*.8);ong(m,[p+d*k*.55,p+d*k*.55+d2*k*.5],k*.07,k*.03,c*.8,np.minimum(c*1.3,1),mt,W,sg,n=5,seg=2)
    for i,h in enumerate(lung(m,bv,np.linspace(z1-.10*(z1-z0),z1-.26*(z1-z0),6))):   # vương miện vàng
        for s in(-1,1):
            q=tia_(m,(s*.05*S,99,h[0][2]),(0,-1,0),bv)
            if q:tinh(m,q[0],q[1]+A(s*.3,.5,-.3),.06*S,.010*S,hexl('#c98a1a'),hexl('#ffe27a'),mt,q[2])
    return np.clip(C,0,1)
BO=dict(DaiNgan=(rung,lambda:T_.thu1('Stag',10500)),KimGiac=(vang,lambda:T_.thu1('Bull',10500)),BachPhong=(tuyet,L_.soi),HoaLong=(lua,L_.trex),CatXa=(cat,K_.snake),LucThiem=(dam,K_.frog),ThamHai=(bien,lambda:C_.ca2('Whale')))
def lam_(k):
    dep.DAY=dict(CatXa=5.2,LucThiem=4.2,HoaLong=3.7,BachPhong=3.2).get(k,2.6)
    f,g=BO[k]
    def ghi(s,path,C,**kw):
        C=f(s,np.array(C));ghi0(s,V+k+'.glb',C,**kw)
    Mau.ghi=ghi;r=g()
    if isinstance(r,tuple):m,C,sac=r;m.ghi('',C,goc=62,sac=sac,gocsac=45)
    Mau.ghi=ghi0
if __name__=='__main__':
    for k in sys.argv[1:] or list(BO):
        try:lam_(k)
        except Exception as e:
            import traceback;print('LỖI',k,repr(e));traceback.print_exc(limit=-3)
