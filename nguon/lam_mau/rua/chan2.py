# chân bơi trước + sau: mặt cắt cánh, bả vai dày, khuỷu, sống ngón; lưới + ảnh da
import numpy as np,cv2,struct
from scipy.interpolate import PchipInterpolator as PC
from scipy.spatial import cKDTree
src=open('da.py').read()
exec(src[src.index('def n3('):src.index('t0=time')])
rng=np.random.default_rng(5)
def sm(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def lp(a,b,t):return a+(b-a)*t
K1=dict(t=[0,.15,.3,.45,.6,.75,.88,1],x=[-32,8,44,80,115,148,172,188],z=[-6,5,13,14,4,-17,-42,-72],c=[66,56,47,50,49,41,28,2.5],T=[23,18.5,13.5,10,7.2,4.8,2.9,.5],y=[-13,-6,0,2.5,1.5,-1,-3.5,-6])
K2=dict(t=[0,.17,.34,.5,.67,.84,1],x=[-22,4,25,45,65,83,96],z=[2,-1,-5,-12,-22,-33,-46],c=[46,42,44,53,57,44,5],T=[16,12.5,9,6.6,4.6,3,.6],y=[-9,-4,0,1.2,0,-2,-5])
def mat_cat(K,t,a,ch=True):
    f={k:PC(K['t'],K[k])(t) for k in'xzcTy'};dx=PC(K['t'],K['x']).derivative()(t);dz=PC(K['t'],K['z']).derivative()(t);l=np.hypot(dx,dz);cx,cz=-dz/l,dx/l   # hướng mép trước
    xi=(1-np.cos(2*np.pi*a))/2;s=np.where(a<.5,1,-1);tr=2*np.sqrt(np.clip(xi*(1-xi),0,1));kh=2.18*np.sqrt(np.clip(xi,0,1))*np.power(np.clip(1-xi,0,1),1.12);w=sm(.12,.42,t);h=lp(tr,kh,w)*f['T']*np.where(s>0,1,.8)
    c=f['c']*(1+(xi>.5)*0);off=(.5-xi)*c
    if ch:off=off-sm(.75,1,xi)*sm(.35,.55,t)*sm(1,.93,t)*1.8*np.sin(t*62+np.sin(t*23)*1.4)
    return np.stack([f['x']+cx*off,f['y']+s*h,f['z']+cz*off],-1),xi,s,f['c'],f['T']
W,H=1024,1024
t,a=np.meshgrid((np.arange(W)+.5)/W,(np.arange(H)+.5)/H);P,xi,sd,ch,T=mat_cat(K1,t,a);dU=np.gradient(P,axis=1);dV=np.gradient(P,axis=0);lu=np.maximum(np.linalg.norm(dU,axis=-1),.02);lv=np.maximum(np.linalg.norm(dV,axis=-1),.02);A=np.linalg.norm(np.cross(dU,dV),axis=-1);x=P[...,0];top=sd>0
le=sm(.2,.05,xi)*sm(.22,.36,t);rho=lp(2.6,4.4,sm(.18,.4,t));rho=lp(rho,3.,sm(.6,.9,xi));rho=lp(rho,8.5,le*sm(1,.93,t))
ngon=np.zeros_like(x);giua=np.zeros_like(x)
for p0,p1 in((.10,.10),(.26,.34),(.42,.56),(.60,.80)):
    q=np.abs(xi-lp(p0,p1,t));ngon=np.maximum(ngon,sm(.085,.0,q)*sm(.22,.4,t)*sm(.98,.7,t))
rho=lp(rho,6.3,sm(.35,.9,ngon)*.7*(1-le))
p=(A/rho**2).ravel();idx=rng.choice(p.size,70000,p=p/p.sum());L=[];cell={}
CP=P.reshape(-1,3);R=rho.ravel()
for i in idx:
    q=CP[i];r=R[i];k=tuple((q//10).astype(int));ok=1
    for da in(-1,0,1):
        for db in(-1,0,1):
            for dc in(-1,0,1):
                for j in cell.get((k[0]+da,k[1]+db,k[2]+dc),()):
                    if (L[j][0]-q[0])**2+(L[j][1]-q[1])**2+(L[j][2]-q[2])**2<(.43*(r+L[j][3]))**2:ok=0;break
                if not ok:break
            if not ok:break
        if not ok:break
    if ok:cell.setdefault(k,[]).append(len(L));L.append((*q,r))
L=np.array(L);print('vảy',len(L))
wb=np.stack([fb(P,.25,k,2) for k in(1,2,3)],-1)-.5;d,ii=cKDTree(L[:,:3]).query((P+wb*1.5).reshape(-1,3),k=4,workers=2);ww=d/L[ii,3];o=np.argsort(ww,1);ww=np.take_along_axis(ww,o,1);ii=np.take_along_axis(ii,o,1);rr=L[ii[:,0],3].reshape(H,W);e=(ww[:,1]-ww[:,0]).reshape(H,W)*rr*.5;w1=ww[:,0].reshape(H,W);cr=rng.random(len(L))[ii[:,0]].reshape(H,W);c2=rng.random(len(L))[ii[:,0]].reshape(H,W)
khe=1-sm(.05,.24,e/rr**.7);vay=sm(0,.4,e/rr**.75);tho=fb(P,.5,3,4);to=fb(P,.045,4,4);mi=fb(P,1.7,5,3)
vai=sm(.36,.2,t);wa=(fb(P,.05,21,3)-.5)*24
g=lambda per:np.abs(np.sin((x+wa+18*np.abs(xi-.5))/per*np.pi));nhan=vai*((1-g(12)**.42)*2.0+(1-g(4.6)**.5)*.6)
khuyu=np.exp(-((t-.33)/.05)**2)*sm(.45,.9,xi);nhan=nhan+khuyu*(1-np.abs(np.sin(xi*24+wa*.05))**.5)*1.3
h=vay*lp(.28,.85,sm(3.5,8,rr))-khe*.2-nhan+ngon*.95+(tho-.5)*.4+(mi-.5)*.16
def C_(s):s=s.lstrip('#');return np.array([int(s[i:i+2],16)/255 for i in(0,2,4)])**2.2
def M(a,b,t):return a+(b-a)*np.asarray(t)[...,None]
one=np.ones((H,W,1))
v=M(C_('#33331f')*one,C_('#5d5a34'),np.clip(cr*.75+.35*(to-.3),0,1));v=M(v,C_('#6e5128'),sm(.82,.95,c2)*.5);v=M(v,C_('#23241a'),sm(.6,.05,w1)*.5*sm(4,8,rr))
da_=M(C_('#66633c')*one,C_('#8a8052'),cr*.5+tho*.4);col=M(v,da_,vai*.8)
col=M(col,M(C_('#b3a574')*one,C_('#857a50'),tho),khe*lp(.62,.22,vai))
bung=(~top)*1.;bung=cv2.GaussianBlur(bung,(0,0),14);col=M(col,M(C_('#b0a47a')*one,C_('#8c8259'),cr),bung*.8);col=M(col,C_('#8f8558'),sm(.88,.99,xi)*.5)
reu=np.clip(sm(.52,.66,to*.75+.25*tho)*sm(.5,.15,t)*top+khe*sm(.45,.62,to)*.45*top,0,1);col=M(col,M(C_('#3c5220')*one,C_('#74893a'),np.clip(mi*.9+to-.4,0,1)),reu*.75)
col*=(1-.6*np.clip(nhan*.5,0,1))[...,None];col*=(.72+.56*tho)[...,None];b=cv2.GaussianBlur(h,(0,0),6);col*=(1-.5*np.clip(b-h,0,1))[...,None];col=M(col,col*1.35+.008,np.clip(h-b,0,1)*.6)
cv2.imwrite('ruac_c.png',(np.clip(col,0,1)[...,::-1]**(1/2.2)*255).round().astype(np.uint8))
hh=np.vstack([h[-8:],h,h[:8]]);gx=cv2.Sobel(h,cv2.CV_64F,1,0,ksize=3,scale=1/8)/lu;gy=cv2.Sobel(hh,cv2.CV_64F,0,1,ksize=3,scale=1/8)[8:-8]/lv;n=np.stack([-gx,-gy,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);ro=np.clip(.5+.25*reu+.12*khe+.1*vai,0,1)
cv2.imwrite('ruac_n.png',np.round((np.stack([ro*2-1,n[...,1],n[...,0]],-1)*.5+.5)*255).astype(np.uint8))
hl=cv2.GaussianBlur(np.vstack([h]*3),(0,0),4)[H:2*H]
B=b''
for K,NU,NV in((K1,84,48),(K2,56,40)):
    tt,aa=np.meshgrid(np.linspace(0,1,NU),np.linspace(0,1,NV+1));G,*_=mat_cat(K,tt,aa);g1=np.gradient(G,axis=1);g2=np.gradient(G,axis=0);N=np.cross(g1,g2);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
    if N[NV//4,NU//3,1]<0:N=-N
    k=cv2.remap(hl.astype(np.float32),(tt*W-.5).astype(np.float32),((aa*H-.5)%H).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);G=G+N*(k*(1. if K is K1 else .5)*sm(1,.95,tt))[...,None];G[-1]=G[0];G[:,-1]=G[:,-1].mean(0)
    q=np.round((G+[60,60,128])/[300,120,256]*65535).clip(0,65535).astype('<u2');B+=struct.pack('<HH',NU,NV+1)+q.tobytes();print(G.min((0,1)),G.max((0,1)))
import base64
from PIL import Image
D='/home/claude/game/site/mau/';open(D+'ng_ruac.js','w').write('/*\nng_ruac\t'+base64.b64encode(B).decode()+'\n*/\n')
for k in'cn':Image.open(f'ruac_{k}.png').save(D+f'ng_ruac_{k}.webp',quality=86,method=6)
