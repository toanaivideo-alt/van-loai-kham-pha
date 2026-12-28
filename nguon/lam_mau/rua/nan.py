# nặn đầu + cổ Quy Khư: SDF -> lưới tia quanh trục (u dọc thân, v quanh) + ảnh da + ảnh pháp tuyến
import numpy as np,cv2,sys
from scipy.spatial import cKDTree
rng=np.random.default_rng(7)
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
def cap(p,a,b,ra,rb,zs=1.):
    a=np.array(a,float);b=np.array(b,float);q=p.copy();q[...,2]=q[...,2]/zs;d=b-a;t=np.clip(((q-a)@d)/(d@d),0,1);return np.linalg.norm(q-a-t[...,None]*d,axis=-1)-lp(ra,rb,t)
from scipy.interpolate import PchipInterpolator as _P
_n=np.array([(-215,-28,47),(-150,-10,38),(-100,7,30.5),(-58,24,25.5),(-22,39,23.5)],float);_x=np.linspace(-215,-22,14);NECK=np.c_[_x,_P(_n[:,0],_n[:,1])(_x),_P(_n[:,0],_n[:,2])(_x)]
def sdf(p0):
    p=p0.copy();p[...,2]=np.sqrt(p[...,2]**2+.25)      # đối xứng
    n=None
    for i in range(len(NECK)-1):
        a,b=NECK[i],NECK[i+1];c=cap(p,(a[0],a[1],0),(b[0],b[1],0),a[2],b[2],1.12);n=c if n is None else np.minimum(n,c)
    s=ell(p,(4,51,0),(41,23,26))                          # hộp sọ
    s=smin(s,ell(p,(-20,49,0),(28,22,25)),10)
    s=smin(s,ell(p,(36,46,0),(31,18,19.5),-.18),9)        # mõm
    s=smin(s,ell(p,(54,40.5,0),(17,14.5,12.5),-.45),7)         # mỏ trên quặp
    s=smin(s,ell(p,(65,31.5,0),(5.6,9.5,5.6),-.1),4.5)    # chóp mỏ
    s=smin(s,ell(p,(4,37,15),(24,15,12.5)),8)             # cơ hàm
    s=smin(s,ell(p,(31,29.5,0),(31,9.,16),.05),6)          # hàm dưới
    s=smin(s,ell(p,(8,27,0),(26,10,17)),8)               # họng
    s=smin(s,cap(p,(38,60,12.5),(2,66.5,20),3.6,5.2),6)      # gờ mày
    s=smin(s,cap(p,(-6,64,21),(-26,58,22),5,3),7)
    s=smin(s,ell(p,(6,70,0),(24,4,10)),9)
    d=smin(n,s,15)
    d=smax(d,-(np.linalg.norm(p-np.array([25,53.5,25.]),axis=-1)-9.),3.2)  # hốc mắt
    d=smin(d,cap(p,(34,46.5,18.6),(16,45,23.4),2.4,3),4)    # bọng dưới mắt
    return d
AX=np.array([[-215,-26,0],[-150,-9,0],[-100,8,0],[-58,25,0],[-22,40,0],[10,46,0],[40,42,0],[52,40,0.]])
def truc(U):
    """U 0..1 -> gốc tia, hướng trục, độ nghiêng"""
    U=np.asarray(U,float);kn=np.array([0,.11,.2,.29,.4,.55,.72,.8]);t=np.minimum(U,.8)
    from scipy.interpolate import PchipInterpolator as P
    f=P(kn,AX);c=f(t);d=f.derivative()(np.minimum(t,.795));d/=np.linalg.norm(d,axis=-1,keepdims=True);b=np.clip((U-.62)/.38,0,1);b=(b**1.25)*np.pi/2;return c,d,b
def tia(U,V):
    c,d,b=truc(U);ph=(V-.5)*2*np.pi;Y=np.stack([-d[...,1],d[...,0],0*d[...,0]],-1);Z=np.array([0,0,1.]);r=np.cos(ph)[...,None]*Y+np.sin(ph)[...,None]*Z
    return c,np.cos(b)[...,None]*r+np.sin(b)[...,None]*d
def ban(U,V):
    c,D=tia(U,V);r=np.full(U.shape,1.);
    for _ in range(90):
        s=sdf(c+D*r[...,None]);r=r+np.clip(-s*.8,-3,4)
    return c,D,np.maximum(r,.5)
def luoi(nu,nv):return np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing='xy')  # [v,u]
def ongoi():
    pass
