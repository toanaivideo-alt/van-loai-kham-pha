import re
src=open('da.py').read();exec(src[src.index('def nh('):src.index('t0=time')],globals()) if 0 else None
import numpy as np,cv2
from scipy.spatial import cKDTree
exec(src[src.index('def n3('):src.index('t0=time')],globals().update(nan=1) or globals())
rng=np.random.default_rng(5);W,H=1024,512
def sm(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def lp(a,b,t):return a+(b-a)*t
u=(np.arange(W)+.5)/W;v=(np.arange(H)+.5)/H;t,q=np.meshgrid(u,v)      # q: 0 mép sau, 1 mép trước
wd=46*(.62+.55*np.sin(np.minimum(1,t*1.25)*np.pi*.8))*np.sqrt(np.maximum(.02,1-t**3.2));x=t*185;w=(q*2-1)*wd
rho=np.where(True,lp(4.2,3.,sm(-.2,-.9,q*2-1)),0);rho=lp(rho,11,sm(.5,.8,q*2-1)*sm(0,.12,t));rho=lp(rho,7,sm(.45,.1,np.abs(q*2-1-.12))*sm(.15,.3,t)*sm(.95,.7,t)*.8)
A=wd/rho**2;p=(A/A.sum()).ravel();idx=rng.choice(p.size,40000,p=p);acc=np.zeros((0,3));L=[]
cell={}
for i in idx:
    a=np.array([x.flat[i],w.flat[i]]);r=rho.flat[i];k=(int(a[0]//12),int(a[1]//12));ok=1
    for da in(-1,0,1):
        for db in(-1,0,1):
            for j in cell.get((k[0]+da,k[1]+db),()):
                if (L[j][0]-a[0])**2+(L[j][1]-a[1])**2<(.43*(r+L[j][2]))**2:ok=0
    if ok:cell.setdefault(k,[]).append(len(L));L.append((a[0],a[1],r))
L=np.array(L);P=np.stack([x,w,0*x],-1);print(len(L))
wb=np.stack([fb(P,.2,1,2),fb(P,.2,2,2)],-1)-.5;Q=np.stack([x,w],-1)+wb*1.6
d,ii=cKDTree(L[:,:2]).query(Q.reshape(-1,2),k=4);ww=d/L[ii,2];o=np.argsort(ww,1);ww=np.take_along_axis(ww,o,1);ii=np.take_along_axis(ii,o,1);rr=L[ii[:,0],2].reshape(H,W);e=((ww[:,1]-ww[:,0]).reshape(H,W)*rr*.5);w1=ww[:,0].reshape(H,W);cr=rng.random(len(L))[ii[:,0]].reshape(H,W);c2=rng.random(len(L))[ii[:,0]].reshape(H,W)
khe=1-sm(.06,.3,e/rr**.7);vay=sm(0,.42,e/rr**.75);tho=fb(P,.5,3,4);to=fb(P,.045,4,4);mi=fb(P,1.6,5,3);s=q*2-1
ngon=np.zeros_like(x)
for k,(a,b) in enumerate(((.38,.55),(.1,.2),(-.18,-.1),(-.42,-.4))):ngon=np.maximum(ngon,sm(.13,.0,np.abs(s-lp(a,b,t)))*sm(.12,.35,t)*sm(.97,.75,t))
reu=np.clip(sm(.5,.62,to*.75+.25*tho)*sm(.75,.3,t)+khe*sm(.42,.6,to)*.7,0,1)
bien=sm(.86,.97,np.abs(s))
h=vay*lp(.3,.8,sm(3,10,rr))-khe*.25+ngon*1.5+(tho-.5)*.35+(mi-.5)*.15+reu*(.3+.5*(mi-.3))
def C_(s):s=s.lstrip('#');return np.array([int(s[i:i+2],16)/255 for i in(0,2,4)])**2.2
def M(a,b,t):return a+(b-a)*np.asarray(t)[...,None]
one=np.ones((H,W,1));col=M(C_('#474d2d')*one,C_('#77763f'),np.clip(cr*.8+.3*(to-.3),0,1));col=M(col,C_('#30341d'),sm(.55,.05,w1)*.5*sm(4,8,rr)+.15*c2);col=M(col,C_('#866537'),sm(.8,.95,c2)*.5)
col=M(col,M(C_('#cfc28d')*one,C_('#a09157'),tho),khe*.5);col*=.8;col=M(col,C_('#9a8f60'),bien*.35);col=M(col,M(C_('#3f5a1c')*one,C_('#8fa63c'),np.clip(mi*.9+to-.4,0,1)),reu*.85)
col*=(.72+.56*tho)[...,None];col*=(1-.5*np.clip(cv2.GaussianBlur(h,(0,0),6)-h,0,1))[...,None]
cv2.imwrite('ruac_c.png',(np.clip(col,0,1)[...,::-1]**(1/2.2)*255).round().astype(np.uint8))
gx=cv2.Sobel(h,cv2.CV_64F,1,0,ksize=3,scale=1/8)/(185/W);gy=cv2.Sobel(h,cv2.CV_64F,0,1,ksize=3,scale=1/8)/(2*wd/H);n=np.stack([-gx,-gy,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);ro=np.clip(.72+.15*reu,0,1)
cv2.imwrite('ruac_n.png',np.round((np.stack([ro*2-1,n[...,1],n[...,0]],-1)*.5+.5)*255).astype(np.uint8))
