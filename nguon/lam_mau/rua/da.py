# da: vảy, nếp nhăn, mỏ sừng, rêu, hà; xuất lưới + ảnh
from nan import *
import base64,struct,time
W,H=2048,1024
def nh(shape,cell,seed):   # nhiễu mượt lặp theo v
    r=np.random.default_rng(seed);h,w=shape;gh=max(2,int(h/cell[1]));gw=max(2,int(w/cell[0]))+2;g=r.random((gh,gw)).astype(np.float32);g=np.vstack([g,g[:3]]);y=np.linspace(0,gh,h,endpoint=False,dtype=np.float32);x=np.linspace(0,gw-2,w,dtype=np.float32);mx,my=np.meshgrid(x,y);return cv2.remap(g,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def n3(P,f,seed):          # nhiễu 3 chiều (đối xứng tùy P)
    q=P*f;i=np.floor(q).astype(np.int64);u=q-i;u=u*u*(3-2*u);o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):
                k=((i[...,0]+a)*73856093^(i[...,1]+b)*19349663^(i[...,2]+c)*83492791^seed*2654435)&0x7fffffff;k=(k*1103515245+12345)&0x7fffffff;k=((k>>13)^k)*1274126177&0x7fffffff
                o=o+(k%65536)/65535.*(u[...,0] if a else 1-u[...,0])*(u[...,1] if b else 1-u[...,1])*(u[...,2] if c else 1-u[...,2])
    return o
def fb(P,f,seed,n=4):
    s=0;a=.5;t=0
    for k in range(n):s=s+a*n3(P,f*2**k,seed+k);t+=a;a*=.5
    return s/t
t0=time.time()
u0=np.linspace(0,1,640);v0=np.linspace(0,1,481);U0,V0=np.meshgrid(u0,v0);c0,D0,r0=ban(U0,V0);r0=.5*(r0+r0[::-1]);r0=cv2.GaussianBlur(np.vstack([r0[:-1]]*3).astype(np.float32),(0,0),1.)[480:960+1].astype(float);r0[-1]=r0[0]
u=(np.arange(W)+.5)/W;v=(np.arange(H)+.5)/H;UU,VV=np.meshgrid(u,v)
mx=(UU*639).astype(np.float32);my=(VV*480).astype(np.float32);r1=cv2.remap(r0.astype(np.float32),mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(float)
c,D=tia(UU,VV);P=c+D*r1[...,None];print('hình',time.time()-t0)
dU=np.gradient(P,axis=1);dV=np.gradient(P,axis=0);N=np.cross(dU,dV);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
if (N*D).sum(-1).mean()<0:N=-N
x,y,z=P[...,0],P[...,1],P[...,2];az=np.abs(z);PS=np.stack([x,y,az],-1);phi=np.abs(VV-.5)*2   # 0 đỉnh, 1 bụng
# miệng
ym=lambda x:np.interp(x,[8,16,26,36,48,58,64,72],[42.5,38.6,35.6,34.2,33.6,31.5,27.4,24.5])
dm=(y-ym(x));dm=dm/np.sqrt(1+np.gradient(ym(np.linspace(0,80,200)),80/199)[np.clip(x/80*199,0,199).astype(int)]**2);tr=sm(12,20,x)
mieng=np.exp(-(dm/.85)**2)*tr;duoi=sm(.4,-1.2,dm)*sm(-12,-4,dm)*tr
sung=np.clip(sm(9,3.5,np.abs(dm-1.5*0)-(x-30)*.16)*sm(26,42,x)+sm(56,63,x),0,1)*sm(-.4,.2,N[...,1]+1.0)  # mỏ sừng
mat_=np.sqrt((x-25)**2+(y-53.5)**2+(az-23)**2)
dau=sm(-30,-14,x+ (y-45)*.25)
# vảy: điểm rải, kích thước theo vùng
dinh=np.clip(1-phi/.36,0,1)
rho=lp(2.5,lp(4.6,9.5,sm(.0,.45,dinh)),dau);rho=np.where(mat_<17,np.minimum(rho,lp(2.3,5.,sm(9.5,17,mat_))),rho);rho=lp(rho,2.6,sm(.72,.88,phi)*dau);rho=lp(rho,3.4,sm(-60,-30,x)*(1-dau)*sm(.5,.2,phi))
half=slice(H//2,H);A=np.linalg.norm(np.cross(dU,dV),axis=-1)[half];p=(A/rho[half]**2).ravel();p/=p.sum();idx=rng.choice(p.size,60000,p=p);C=P[half].reshape(-1,3)[idx];R=rho[half].ravel()[idx]
pts=[[x_,None,0.] for x_ in(34,22,8,-8)];K=[]
for x_ in(43,31.5,17,-1,-16):
    q=np.argmin(np.abs(P[H//2,:,0]-x_)+(1-dau[H//2])*50*(x_>-10));K.append(P[H//2,q]*[1,1,0])
acc=np.array(K);ra=np.array([6.5,7.5,10.5,10.,7.5]);ra2=list(ra);acc=list(acc)
cell={}
def key(q):return tuple((q//10).astype(int))
for i,q in enumerate(acc):cell.setdefault(key(q),[]).append(i)
for q,rq in zip(C,R):
    if q[2]<rq*.34:continue
    k=key(q);ok=1
    for a in(-1,0,1):
        for b in(-1,0,1):
            for e in(-1,0,1):
                for j in cell.get((k[0]+a,k[1]+b,k[2]+e),()):
                    if np.sum((acc[j]-q)**2)<(.5*(rq+ra2[j])*.86)**2:ok=0;break
                if not ok:break
            if not ok:break
        if not ok:break
    if ok:cell.setdefault(k,[]).append(len(acc));acc.append(q);ra2.append(rq)
acc=np.array(acc);ra=np.array(ra2);m=acc[:,2]>.01;id0=np.arange(len(acc));SA=np.vstack([acc,acc[m]*[1,1,-1]]);SR=np.r_[ra,ra[m]];SI=np.r_[id0,id0[m]];print('vảy',len(SA),time.time()-t0)
wob=np.stack([fb(PS,.23,11,2),fb(PS,.23,12,2),fb(PS,.23,13,2)],-1)-.5;Q=PS+wob*1.5;Q[...,2]=np.where(z<0,-1,1)*Q[...,2]
d,ii=cKDTree(SA).query(Q.reshape(-1,3).astype(np.float32),k=3,workers=2);w=d/SR[ii];o=np.argsort(w,1);w=np.take_along_axis(w,o,1);ii=np.take_along_axis(ii,o,1);e=((w[:,1]-w[:,0])*SR[ii[:,0]]*.5).reshape(H,W);w1=w[:,0].reshape(H,W);rr=SR[ii[:,0]].reshape(H,W);sid=SI[ii[:,0]].reshape(H,W);rs=rng.random(len(acc));cr=np.clip(rs[sid]+(z>0)*.22-.11,0,1);cr2=rng.random(len(acc))[sid];print('vor',time.time()-t0)
khe=1-sm(.06,.30,e/rr**.7)          # khe giữa vảy
vay=sm(.0,.42,e/rr**.75)
ho=sm(-.02,.1,mat_-10.6)            # ngoài hốc mắt
kv=(1-sung)*ho
# nếp nhăn cổ
ds=np.linalg.norm(dU,axis=-1);S=np.cumsum(ds[H//2]);S=np.broadcast_to(S,(H,W))
wa=(fb(PS,.035,21,3)-.5)*26+ (phi**2)*14
g=lambda per,k:np.abs(np.sin((S+wa*k)/per*np.pi))
nep=(1-dau)*sm(.0,.4,phi+.12)
f1=1-np.power(g(11.5,1.),.42);f2=1-np.power(g(4.3,1.35),.5)
nhan=(f1*1.9+f2*.55)*nep
hong=dau*sm(.7,.85,phi)*sm(30,5,x);nhan=nhan+hong*(1-np.power(g(6,.6),.5))*.9
# vân sừng
van=fb(np.stack([x*.05+0*x,y*.3,az*.75],-1),1.,31,4);tho=fb(P,.5,41,4);to=fb(P,.045,51,4);min_=fb(P,1.6,61,3)
# rêu: mặt ngửa, trong khe, theo mảng
reu=sm(.5,.62,to*.75+.25*tho+.05*khe)*sm(.35,.8,N[...,1])*(1-sung)*ho*sm(8,14,mat_)
reu=np.clip(reu+.75*khe*sm(.15,.6,N[...,1])*sm(.38,.55,to)*kv,0,1)*sm(48,30,x)
# hà bám gần mặt nước
haM=sm(17,9,y)*sm(-14,-5,y)*sm(-20,-45,x);B=[];bi=np.argwhere(haM>.3);rng.shuffle(bi);cl_=bi[:46];
hb=np.zeros((H,W));cb=np.zeros((H,W))
for (a,b) in cl_:
    for k in range(rng.integers(5,16)):
        q=P[a,b]+rng.normal(0,2.4,3);rb=rng.uniform(.5,1.35);y0,y1=max(0,a-70),min(H,a+70);x0,x1=max(0,b-70),min(W,b+70);dd=np.linalg.norm(P[y0:y1,x0:x1]-q,axis=-1)
        if dd.min()>1.2:continue
        dd=dd-dd.min();t=np.clip(1-dd/rb,0,1);hh=np.where(t>.62,.62-(t-.62)*1.6,t)*rb*1.05;hb[y0:y1,x0:x1]=np.maximum(hb[y0:y1,x0:x1],hh);cb[y0:y1,x0:x1]=np.maximum(cb[y0:y1,x0:x1],sm(0,.12,t)*(1-.75*sm(.72,.85,t)))
# độ cao
vong=.5+.5*np.sin(w1*rr*3.1+tho*3);lon=sm(5,8,rr)
h=(kv*(vay*lp(.30,.75,sm(3,9,rr))*lp(.62,1,dau)-khe*.22+lon*vay*(vong*.10-.05)*sm(.1,.4,e/rr))-nhan*1.0-mieng*1.75*(1+.3*sung)-duoi*.75+sung*(van-.5)*.55+(tho-.5)*.35*(1-sung*.6)+(min_-.5)*.14+reu*(.35+.5*(min_-.3))+hb)
dm2=np.sqrt((x-57.5)**2+(y-49.3)**2+(az-4.6)**2);h-=1.6*np.exp(-(dm2/1.5)**2)      # lỗ mũi
r_l=sm(12.5,10.4,mat_)*sm(8.8,10,mat_);h+=r_l*.7
# che khuất
ao=np.zeros((H//4,W//4));Pq=P[::4,::4]+N[::4,::4]*0;Nq=N[::4,::4]
for k,q in enumerate((2,5,10,18)):ao+=np.clip(q-sdf(Pq+Nq*q),0,q)/q*[.3,.3,.25,.15][k]
ao=1-cv2.resize(cv2.GaussianBlur(ao,(0,0),1.5),(W,H),interpolation=cv2.INTER_CUBIC)
lom=np.clip((cv2.GaussianBlur(h,(0,0),7)-h)*1.1,0,1);loi=np.clip((h-cv2.GaussianBlur(h,(0,0),5))*1.5,0,1)
def C_(s):s=s.lstrip('#');return np.array([int(s[i:i+2],16)/255 for i in(0,2,4)])**2.2
def M(a,b,t):return a+(b-a)*t[...,None]
one=np.ones((H,W,1))
trong=M(C_('#4c5230')*one,C_('#7c7a45'),np.clip(cr*.8+.3*(to-.3),0,1));trong=M(trong,C_('#34381f'),sm(.55,.05,w1)*.45*(.4+.6*cr2)*lon+.15*cr2)
trong=M(trong,C_('#8a6a3a'),sm(.78,.95,cr2)*.55)
co=M(C_('#6b6a40')*one,C_('#a39763'),sm(.35,.8,phi)*.8+.2*cr);co=M(co,C_('#4d5530'),sm(.45,.1,phi)*.75)
col=M(co,trong,dau*sm(.86,.6,phi)+0*x)
bung=sm(.62,.86,phi)*dau;col=M(col,M(C_('#b5a878')*one,C_('#8f8656'),cr),bung*.85)
col=M(col,M(C_('#d6c994')*one,C_('#a99a62'),tho),khe*kv*dau*.72*(1-bung*.5));col=M(col,C_('#38351f'),khe*kv*(1-dau)*.55)
su=M(C_('#b39a5c')*one,C_('#7a5f34'),sm(.35,.75,van));su=M(su,C_('#40301b'),sm(56,69,x)*.62*sm(.3,.6,van+.15)+.5*sm(3.2,.6,np.abs(dm))*sm(.35,.6,van));col=M(col,su,sung)
col=col*(1-.62*np.clip(nhan*.55,0,1))[...,None];col=M(col,C_('#1b140d'),np.clip(mieng*1.15,0,.93));col=M(col,C_('#1a140e'),np.exp(-(dm2/1.35)**2)*.9)
col=M(col,C_('#2c2a1a'),r_l*.35);col=M(col,C_('#1d1711'),sm(10,8,mat_)*.8)
rcol=M(C_('#3f5a1c')*one,C_('#8fa63c'),np.clip(min_*.9+(to-.4),0,1));col=M(col,rcol,reu*.92)
uot=sm(8,2,y+ (tho-.5)*5);col=M(col,C_('#33401f'),uot*.62*(1-cb));col=M(col,M(C_('#d8cfb4')*one,C_('#9a917a'),tho),np.clip(cb,0,1))
col*=(.72+.56*tho)[...,None];col*=(1-.55*lom)[...,None];col=M(col,col*1.45+.01,loi*.6);col*=np.clip(ao*1.12,.25,1)[...,None]
srgb=np.clip(col,0,1)**(1/2.2);cv2.imwrite('ruad_c.png',(srgb[...,::-1]*255).round().astype(np.uint8))
# pháp tuyến: đạo hàm theo mét
hh=np.vstack([h[-8:],h,h[:8]]);lu=np.maximum(np.linalg.norm(dU,axis=-1),.01);lv=np.maximum(np.linalg.norm(dV,axis=-1),.01)
gx=cv2.Sobel(h,cv2.CV_64F,1,0,ksize=3,scale=1/8)/lu;gy=cv2.Sobel(hh,cv2.CV_64F,0,1,ksize=3,scale=1/8)[8:-8]/lv
fd=sm(1.0,.985,UU);n=np.stack([-gx*fd,-gy*fd,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
rough=np.clip(.45*np.exp(-(dm/2.5)**2)*tr+.78-.3*sung+.15*reu-.25*uot+.1*khe,0,1)
cv2.imwrite('ruad_n.png',np.round((np.stack([rough*2-1,n[...,1],n[...,0]],-1)*.5+.5)*255).astype(np.uint8))   # R=nx G=ny B=độ nhám
np.savez('/tmp/p/da.npz',h=h);
# lưới: nu x nv, cộng phần gồ thấp tần
NU,NV=224,160;hl=cv2.GaussianBlur(np.vstack([h]*3),(0,0),3)[H:2*H]
ug=np.linspace(0,1,NU);vg=np.linspace(0,1,NV+1);a,b=np.meshgrid(ug,vg);r2=cv2.remap(r0.astype(np.float32),(a*639).astype(np.float32),(b*480).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
h2=cv2.remap(hl.astype(np.float32),(a*W-.5).astype(np.float32),((b*H-.5)%H).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);cc,DD=tia(a,b);G=cc+DD*(r2+h2*.8*sm(1,.97,a))[...,None];G[-1]=G[0];G[:,-1]=G[:,-1].mean(0)
q=np.round((G+[240,90,64])/[340,180,128]*65535).clip(0,65535).astype('<u2');open('ruad.bin','wb').write(struct.pack('<HH',NU,NV+1)+q.tobytes());print(G.min((0,1)),G.max((0,1)),q.nbytes,time.time()-t0)
