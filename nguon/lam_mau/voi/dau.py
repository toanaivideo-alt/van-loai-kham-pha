# nặn lại đầu voi: sọ hai bướu, má, hàm, vòi có nếp, tai quạt; thêm xương cho vòi và tai
from doc import *
import sys;sys.path.insert(0,'/home/claude/mh/rua')
from skimage import measure
import fast_simplification as fs
from scipy.interpolate import PchipInterpolator as Pc,CubicSpline
from scipy.spatial import cKDTree
def sm(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def lp(a,b,t):return a+(b-a)*t
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return lp(b,a,h)-k*h*(1-h)
def smax(a,b,k):return -smin(-a,-b,k)
def ell(p,c,r,rot=0):
    q=p-np.array(c,float)
    if rot:
        c0,s0=np.cos(rot),np.sin(rot);q=np.stack([q[...,0]*c0+q[...,1]*s0,-q[...,0]*s0+q[...,1]*c0,q[...,2]],-1)
    r=np.array(r,float);k0=np.linalg.norm(q/r,axis=-1);k1=np.linalg.norm(q/(r*r),axis=-1)+1e-9;return k0*(k0-1)/k1
def cap(p,a,b,ra,rb):
    a=np.array(a,float);b=np.array(b,float);d=b-a;t=np.clip(((p-a)@d)/(d@d),0,1);return np.linalg.norm(p-a-t[...,None]*d,axis=-1)-lp(ra,rb,t)
VO=np.array([[1.17,1.45,.150],[1.265,1.33,.128],[1.335,1.18,.107],[1.375,1.0,.090],[1.385,.80,.076],[1.385,.60,.065],[1.40,.42,.056],[1.445,.28,.050],[1.525,.205,.045],[1.61,.215,.041],[1.665,.265,.037]])
vt=np.r_[0,np.cumsum(np.linalg.norm(np.diff(VO[:,:2],axis=0),axis=1))];vt/=vt[-1];VS=CubicSpline(vt,VO)(np.linspace(0,1,120));VT=cKDTree(VS[:,:2]);
def voi(p):
    x,y,z=p[...,0],p[...,1],p[...,2];sh=x.shape;_,i=VT.query(np.c_[x.ravel(),y.ravel()]);i=np.clip(i,1,118);a=VS[i-1,:2];b=VS[i+1,:2];d=b-a;q=np.c_[x.ravel(),y.ravel()]-a;t=(q*d).sum(1)/(d*d).sum(1);u=(i-1+2*np.clip(t,0 if 0 else -.2,1.2))/119;u=np.clip(u,0,1)
    c=np.c_[np.interp(u,np.linspace(0,1,120),VS[:,0]),np.interp(u,np.linspace(0,1,120),VS[:,1])];r=np.interp(u,np.linspace(0,1,120),VS[:,2]);dn=d/np.linalg.norm(d,axis=1,keepdims=True);w=((np.c_[x.ravel(),y.ravel()]-c)*np.c_[dn[:,1],-dn[:,0]]).sum(1) # >0: phía trước
    zz=z.ravel();truoc=sm(-.3,.8,w/r)   # nếp nhăn sâu ở mặt trước, mặt sau phẳng
    ph=u*46+.35*np.sin(zz*40);f=ph%1;nep=(np.abs(f-.5)*2)**3
    R=r*(1-.055*nep*(.45+.55*truoc)*sm(.06,.2,u)*(1-.5*sm(.9,1,u)))
    al=((np.c_[x.ravel(),y.ravel()]-c)*dn).sum(1);back=np.where(w<0,1.12,1.)
    s=np.sqrt((w*back)**2+zz**2+al**2)-R
    return s.reshape(sh)
def sdf(p0):
    p=p0.copy();p[...,2]=np.sqrt(p[...,2]**2+1e-5);G=lambda *a:np.array(a)
    n=np.minimum(ell(p,(.62,1.22,0),(.30,.285,.215),.35),9);n=smin(n,ell(p,(.86,1.40,0),(.22,.245,.195),.3),.08)
    s=ell(p,(1.0,1.50,0),(.205,.235,.180))
    s=smin(s,ell(p,(1.055,1.61,.062),(.150,.128,.098),-.35),.05)   # hai bướu trán
    s=smin(s,ell(p,(1.13,1.43,0),(.150,.200,.135),-.3),.07)
    s=smin(s,cap(p,(1.17,1.375,.110),(.97,1.40,.168),.052,.05),.05)  # gò má
    s=smin(s,cap(p,(1.165,1.505,.105),(1.05,1.535,.158),.032,.03),.035) # gờ mày
    s=smax(s,-ell(p,(1.075,1.462,.205),(.062,.045,.045)),.035)     # hõm thái dương
    s=smin(s,cap(p,(1.13,1.34,.092),(1.265,1.13,.118),.066,.050),.05) # ổ ngà
    j=cap(p,(.97,1.27,.085),(1.10,1.16,.062),.085,.066);j=smin(j,cap(p,(1.10,1.155,.03),(1.225,1.03,0),.062,.034),.05);j=smin(j,ell(p,(.93,1.22,0),(.13,.12,.12)),.08)
    s=smin(s,j,.045);v=voi(p);d=smin(s,v,.045);d=smin(d,n,.08)
    d=smax(d,-(np.linalg.norm(p-G(1.172,1.43,.158),axis=-1)-.030),.012)   # hốc mắt
    for r,k in[(.041,.0052),(.054,.0045),(.068,.004)]:                    # nếp quanh mắt
        e=np.linalg.norm((p-G(1.168,1.43,.150))*G(1,1.15,1),axis=-1);d=smin(d,np.maximum(np.abs(e-r)-k,d-.004),.006)
    t=VO[-1];d=smax(d,-cap(p,(t[0]+.05,t[1]+.075,.013),(t[0]-.03,t[1]-.02,.013),.0125,.008),.008) # lỗ mũi
    d=smin(d,ell(p,(1.668,.318,0),(.018,.026,.016),-.5),.018)                 # ngón ở đầu vòi
    return d
def luoi():
    h=.0066;x=np.arange(.46,1.74,h);y=np.arange(.12,1.82,h);z=np.arange(-.31,.31+h,h);D=np.empty((len(x),len(y),len(z)),np.float32)
    for i in range(0,len(x),12):
        X,Y,Z=np.meshgrid(x[i:i+12],y,z,indexing='ij');D[i:i+12]=sdf(np.stack([X,Y,Z],-1))
    D[0]=1;v,f,_,_=measure.marching_cubes(D,0,spacing=(h,)*3);v+=np.array([x[0],y[0],z[0]]);return v,f[:,::-1] if 0 else f
def phap(v):
    e=.004;g=np.stack([sdf(v+np.eye(3)[k]*e)-sdf(v-np.eye(3)[k]*e) for k in range(3)],-1);return g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-9)
def tai(sd,nu=26,nv=56,mat=1):
    O=np.array([[1.035,1.665],[.93,1.80],[.76,1.835],[.60,1.74],[.535,1.55],[.575,1.33],[.68,1.13],[.80,1.005],[.90,1.02],[.985,1.16],[1.045,1.315]]);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(O,axis=0),axis=1))];k/=k[-1];o=CubicSpline(k,O);t=np.linspace(0,1,nv);E=o(t)
    R=np.c_[1.035+.012*np.sin(t*np.pi),lp(1.655,1.325,t)];s=np.linspace(0,1,nu);S,T=np.meshgrid(s,t,indexing='xy')
    XY=R[:,None,:]+(E-R)[:,None,:]*S[...,None]
    rz=.088+.03*np.sin(T*np.pi);z=rz+.062*sm(0,.16,S)*np.sin(np.clip(T,.0,1)*np.pi)**.7+.235*np.power(S,.8)*(.72+.45*np.sin(np.clip(T*1.05,0,1)*np.pi))+.020*np.sin(T*15+1)*S**2.2+.010*np.sin(T*27)*S**4-.06*sm(.7,1,S)*sm(.32,.05,T)
    # mép trên gập về phía sau
    XY[...,1]-=.045*sm(.75,1,S)*sm(.42,.12,T);P=np.stack([XY[...,0],XY[...,1],z],-1);P[...,0]+=.02*S*np.sin(T*np.pi)
    du=np.gradient(P,axis=1);dv=np.gradient(P,axis=0);N=np.cross(du,dv);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
    if N[...,2].mean()<0:N=-N
    gan=.0022*np.sin(T*38+3*S)*sm(.1,.4,S)*(1-S);th=lp(.017,.0045,sm(0,.75,S));A=P+N*(th+gan)[...,None];B=P-N*th[...,None]
    V=np.r_[A.reshape(-1,3),B.reshape(-1,3)];n=nu*nv;F=[]
    for i in range(nv-1):
        for j in range(nu-1):
            a=i*nu+j;b=a+1;c=a+nu;d=c+1;F+=[(a,c,b),(b,c,d),(n+a,n+b,n+c),(n+b,n+d,n+c)]
    vien=[i*nu for i in[]]
    for i in range(nv-1):
        a=i*nu+nu-1;c=a+nu;F+=[(a,c,n+a),(c,n+c,n+a)]
    for i in[0,nv-1]:
        for j in range(nu-1):
            a=i*nu+j;b=a+1;q=[(a,b,n+a),(b,n+b,n+a)];F+=q if i==0 else[x[::-1] for x in q]
    F=np.array(F);a,b,c=V[F[0,0]],V[F[0,1]],V[F[0,2]]
    m=np.cross(b-a,c-a)
    if m@N.reshape(-1,3)[0]<0:F=F[:,::-1]
    NN=np.r_[N.reshape(-1,3),-N.reshape(-1,3)];Sx=np.r_[S.ravel(),S.ravel()];mt=np.r_[np.ones(n),np.zeros(n)]
    if sd<0:V=V*[1,1,-1];NN=NN*[1,1,-1];F=F[:,::-1]
    return V,NN,F,Sx,mt
def ong(P,R,n=26,m=14):
    P=np.array(P,float);k=np.linspace(0,1,len(P));t=np.linspace(0,1,n);c=CubicSpline(k,P)(t);r=Pc(k,R)(t);d=np.gradient(c,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);up=np.array([0,0,1.]);u=np.cross(d,up);u/=np.linalg.norm(u,axis=1,keepdims=True);w=np.cross(d,u);a=np.arange(m)/m*2*np.pi;N=np.cos(a)[None,:,None]*u[:,None]+np.sin(a)[None,:,None]*w[:,None];V=(c[:,None]+N*r[:,None,None]).reshape(-1,3);F=[]
    for i in range(n-1):
        for j in range(m):
            q=i*m+j;e=i*m+(j+1)%m;F+=[(q,e,q+m),(e,e+m,q+m)]
    F=np.array(F);x=V[F[0]];
    if np.cross(x[1]-x[0],x[2]-x[0])@N.reshape(-1,3)[F[0,0]]<0:F=F[:,::-1]
    return V,N.reshape(-1,3),F
def lod(V,F,muc):
    v,f=fs.simplify(V.astype(np.float32),F.astype(np.int32),target_count=muc,agg=4);_,i=cKDTree(V).query(v);f=i[f];return f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
