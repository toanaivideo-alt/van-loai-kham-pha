# dụng cụ may vá: vẽ hoa văn theo vị trí 3D, đồ ôm người, mũ, râu
from nv import *
from scipy.spatial import cKDTree
from mh import _F as _F_,BF as _BF
def _h(x,y,z,s):
    n=(x*374761393+y*668265263+z*2147483647+s*1274126177)&0xffffffff;n=((n^(n>>13))*1274126177)&0xffffffff;return ((n^(n>>16))&0xffff)/65535.
import ctypes as _c
_nh=_c.CDLL('/home/claude/mh/xuong/nh.so');_pd=_c.POINTER(_c.c_double)
def nhieu(P,s=0):
    P=np.ascontiguousarray(P,'f8');n=P.size//3;o=np.empty(n);_nh.nhieu(_c.c_long(n),P.ctypes.data_as(_pd),_c.c_long(s),o.ctypes.data_as(_pd));return o.reshape(P.shape[:-1])
def fbm(P,o=4,s=0):
    r=0;w=.5;t=0
    for k in range(o):r=r+w*nhieu(P*2**k+k*17.3,s+k);t+=w;w*=.5
    return r/t
def o_vuong(P,s=0):
    '''ô Voronoi: trả khoảng cách gần nhất, gần nhì, mã ô'''
    P=np.ascontiguousarray(P,'f8');n=P.size//3;r=[np.empty(n) for _ in range(3)];_nh.vor(_c.c_long(n),P.ctypes.data_as(_pd),_c.c_long(s),*[x.ctypes.data_as(_pd) for x in r]);return tuple(x.reshape(P.shape[:-1]) for x in r)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
tron=lambda a,b,t:a+(b-a)*np.asarray(t)[...,None]
def bando(m,S):
    F,T,_=m.tam();N=getattr(m,'N',None);N=m.vn() if N is None else N;u=m.uv[T].copy();u[...,1]=1-u[...,1];o,k=ras((u*S).reshape(-1,6),np.concatenate([m.P,N],1)[F].reshape(-1,6),S,S);d=ndi.distance_transform_edt(~k,return_distances=True,return_indices=True);o=np.where((d[0]<9)[...,None],o[d[1][0],d[1][1]],o);return o[...,:3],o[...,3:],d[0]<9
def ve(m,f,S=1024,cao=1.):
    '''f(P,N,a) -> (màu, độ cao, nhám, kim loại, sáng). Vẽ lại ảnh của mảnh m theo vị trí thật trên người'''
    P,N,k=bando(m,S);a=cv2.resize(docm(m)[...,:3],(S,S),interpolation=cv2.INTER_AREA) if getattr(m,'anh_',None) is not None or m.anh else None;r=f(P,N,a);r=tuple(r)+(None,)*(5-len(r));c,h,ro,kl,sg=r;c=np.where(k[...,None],c,(c[k].mean(0) if k.any() else .5));m.anh_=np.dstack([c,np.ones((S,S))]).astype('f4')
    if h is not None:
        h=np.where(k,h,0).astype('f4')*cao;gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*S/20;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*S/20;e=ndi.binary_erosion(k,iterations=2);gx*=e;gy*=e;n=np.dstack([-gx,gy,np.ones_like(gx)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
        m.nor=(n*.5+.5).astype('f4')
    uv=np.zeros((len(m.P),2));F,T,_=m.tam();uv[F.ravel()]=m.uv[T.ravel()];x=np.clip((uv[:,0]*S).astype(int),0,S-1);y=np.clip(((1-uv[:,1])*S).astype(int),0,S-1);R=np.tile(np.asarray(m.rm,float) if np.ndim(m.rm)==1 else [.8,0,0,0],(len(m.P),1))
    for i,v in((0,ro),(1,kl),(3,sg)):
        if v is not None:R[:,i]=np.broadcast_to(v,(S,S))[y,x]
    m.rm=R;return m
def om(V,dk,no=.04,S=1024,ten='om',chia=0,tl=.5,nh=None):
    '''đồ ôm người: lấy các mặt da thỏa dk(P,W) rồi phồng ra no (số hoặc hàm)'''
    m=da(V);N=m.vn();P0=m.P.copy();c=dk(m.P,m.W);k=[c[q].all() for q in m.Q];n=no(m.P,m.W) if callable(no) else no;m.P=m.P+N*np.broadcast_to(n,len(m.P))[:,None]
    m.giu(k)
    if chia:m.chia()
    m.ten=ten;m.anh_=np.ones((8,8,4),'f4')*.6;m.tl=tl;m.rm=(.7,0,0,0);m.xoa=np.where(c_all(V,dk))[0];return m
def c_all(V,dk):
    x=np.zeros(len(V),bool);b=BFI;m=dk(V[b],W0[b]);x[b]=m;return x
def thut(V,x,vong=2):
    '''co vùng xóa da lại vài vòng để mép đồ không hở'''
    k=np.zeros(len(V),bool);k[np.asarray(list(x),int)]=1
    for _ in range(vong):
        n=k.copy()
        for i in _BF:
            q=_F_[i]
            if not k[q].all():n[q]=0
        k=n
    return np.where(k)[0]
tw=lambda W,*b:sum(W[:,BI[x]] for x in b)
def phan(m,dk):
    '''giữ các mảnh rời của m thỏa dk(P trung bình, hộp)'''
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    F,_,_=m.tam();g=coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),shape=(len(m.P),)*2);n,l=connected_components(g,directed=False);ok=np.array([dk(m.P[l==i]) if (l==i).any() else 0 for i in range(n)],bool);m.giu([ok[l[q[0]]] for q in m.Q]);return m
def tien(pf,xuong,n=48,ten='tien',meo=None,rm=(.6,0,0,0),S=512,kin=0):
    '''vật tiện tròn: pf [(bán kính, cao)], xuong {xương: trọng số}, meo(P)->P'''
    R=len(pf);P=[];uv=[];Q=[];L=np.r_[0,np.cumsum([np.hypot(pf[i+1][0]-pf[i][0],pf[i+1][1]-pf[i][1]) for i in range(R-1)])];L=L/L[-1]
    for i,(r,y) in enumerate(pf):
        for j in range(n+1):a=j/n*2*np.pi;P.append([r*np.sin(a),y,r*np.cos(a)]);uv.append([j/n,1-L[i]])
    for i in range(R-1):
        for j in range(n):a=i*(n+1)+j;Q.append([a,a+1,a+n+2,a+n+1])
    P=np.array(P)
    # nối mép: dùng chung đỉnh đầu và cuối
    q2=lambda k:k-n if k%(n+1)==n else k
    W=np.zeros((len(P),NB))
    for b,w in xuong.items():W[:,BI[b]]=w
    if meo:P=meo(P)
    m=Manh(P,[[q2(k) for k in q] for q in Q],Q,uv,W,ten=ten,rm=rm);m.anh_=np.ones((8,8,4),'f4')*.6;m.tl=.6
    v=m.vn();c=P.mean(0)
    if ((P-c)*v).sum(1)[[k for q in m.Q for k in q]].mean()<0:m.Q=[q[::-1] for q in m.Q];m.QT=[q[::-1] for q in m.QT]
    return m
def daudo(V):
    '''mốc đầu: tâm sọ, đỉnh, bán kính ngang/dọc'''
    b=BFI;w=W0[b][:,BI['Head']]>.9;P=V[b][w];top=P[:,1].max();s=P[P[:,1]>top-1.05];return np.array([0,top,(s[:,2].max()+s[:,2].min())/2]),np.ptp(s[:,0])/2,np.ptp(s[:,2])/2
def rau(V,mau='#5a4030',dai=.5,lop=8,ria=1,cam=1,day=.5,seed=1,mai=1):
    '''râu bằng nhiều lớp mỏng có sợi'''
    j=V[nhom('joint-jaw')].mean(0);h=V[nhom('joint-head')].mean(0);b=da(V);P=b.P;N=b.vn();mi_=V[nhom('helper-tongue')];ym=mi_[:,1].mean();zf=P[(np.abs(P[:,0])<.1)&(b.W[:,BI['Head']]>.5)][:,2].max();import types
    mo=rau.moi(V);cx=np.abs(P[:,0]);d=np.zeros(len(P));hd=b.W[:,BI['Head']]+b.W[:,BI['Neck']]>.6
    y=P[:,1]-mo[1];z=mo[2]-P[:,2]
    if cam:d=np.maximum(d,sm(.02,-.14,y-.62*np.clip(z-.42,0,2)*(1 if mai else .25)-.10*sm(.2,.42,cx))*sm(-1.5,-1.05,y)*sm(1.75,1.35,z)*sm(-1.15,-.85,y-.45*np.clip(z-.6,0,2)))
    if mai:d=np.maximum(d,sm(1.0,1.12,z)*sm(1.62,1.5,z)*sm(1.35,1.1,y)*sm(-.4,-.1,y)*sm(.55,.65,cx)*sm(.80,.74,cx)*.8)
    if ria:d=np.maximum(d,sm(.06,.13,y)*sm(.38,.29,y+.25*cx)*sm(.56,.40,cx)*sm(.62,.4,z))
    d*=hd;k=[(d[q]>.04).all() for q in b.Q];b.d=d;L=[];g=np.random.default_rng(seed)
    for l in range(lop):
        u=(l+1)/lop;m=Manh(P+N*(.02+.13*u*min(dai,1))[...,None] if 0 else P+N*(.015+.12*u*min(dai,1.2))+np.array([0,-1,.12])*(dai*.62*u**1.4*d)[:,None],b.Q,b.QT,b.uv,b.W,ten=f'rau{l}');m.CV=np.stack([d,np.full(len(d),u)],1);m.goc=None;m.giu(k);L.append(m)
    # gộp các lớp thành một mảnh, mỗi lớp một ô ảnh
    A_=[];S=384;ph=Manh(np.concatenate([m.P for m in L]),[],[],np.zeros((1,2)),np.concatenate([m.W for m in L]));o=0;uvs=[];cot=4;hg=(lop+3)//4;at=np.zeros((S*hg,S*cot,4),'f4');u0=L[0].uv[np.unique(np.concatenate(L[0].QT))];lo,hi=u0.min(0),u0.max(0);cc=hexv(mau)
    for l,m in enumerate(L):
        ph.Q+=[[i+o for i in q] for q in m.Q];ph.QT+=[[i+l*len(m.uv) for i in q] for q in m.QT];o+=len(m.P);t=(m.uv-lo)/(hi-lo);x=(l%cot+.02+.96*t[:,0])/cot;y=(l//cot+.02+.96*(1-t[:,1]))/hg;uvs.append(np.stack([x,1-y],1))
        F,T,_=m.tam();q=np.stack([.02+.96*t[:,0],.02+.96*(1-t[:,1])],1)*S;Mx,k_=ras(q[T].reshape(-1,6),np.concatenate([m.CV,m.P],1)[F].reshape(-1,5),S,S);u=(l+1)/lop;n=nhieu(np.dstack([Mx[...,2]*13,Mx[...,3]*2.2,Mx[...,4]*13]),seed);n2=nhieu(np.dstack([Mx[...,2]*9,Mx[...,3]*2.,Mx[...,4]*9]),seed+3);al=(n*.75+n2*.25+(np.minimum(Mx[...,0],1)-.75)*.5>.36+.30*u*(1.35-day))&k_&(Mx[...,0]>.08);c=cc*(.50+.62*u)*(.62+.8*nhieu(np.dstack([Mx[...,2]*17,Mx[...,3]*1.6,Mx[...,4]*17]),seed+7)[...,None]);y0,x0=l//cot*S,l%cot*S;at[y0:y0+S,x0:x0+S,:3]=np.clip(c,0,1);at[y0:y0+S,x0:x0+S,3]=al
    ph.uv=np.concatenate(uvs);ph.anh_=at;ph.tl=.9;ph.rm=(.7,0,0,0);ph.ten='rau';ph.N=None;Ns=np.concatenate([(m.P-L[0].P.mean(0)) for m in L]);ph.N=Ns/np.linalg.norm(Ns,axis=1)[:,None];return ph
def moi(V):
    l=V[nhom('helper-upper-teeth')];t=V[nhom('helper-lower-teeth')];b=V[BFI];y=(l[:,1].min()+t[:,1].max())/2;s=b[(np.abs(b[:,0])<.12)&(np.abs(b[:,1]-y)<.25)];return np.array([0,y,s[:,2].max()])
rau.moi=moi
def mattiep(V,nu=1,diu=1.):
    '''chỉnh nét mặt cho hiền và ưa nhìn'''
    L=[('mouth/mouth-angles-up',.42*diu),('eyebrows/eyebrows-angle-up',.0),('eyebrows/eyebrows-trans-up',.35*diu)]
    if nu:L+=[(f'eyes/{s}-eye-scale-incr',.34) for s in'lr']+[(f'eyes/{s}-eye-height2-incr',.3) for s in'lr']+[('nose/nose-scale-horiz-decr',.3),('mouth/mouth-upperlip-volume-incr',.35),('mouth/mouth-lowerlip-volume-incr',.35),('chin/chin-width-decr',.3),('chin/chin-prominent-decr',.2),('head/head-oval',.25),('cheek/l-cheek-bones-incr',.25),('cheek/r-cheek-bones-incr',.25)]
    else:L+=[('chin/chin-width-incr',.25),('chin/chin-prominent-incr',.25),('eyes/l-eye-scale-incr',.12),('eyes/r-eye-scale-incr',.12)]
    for n,w in L:
        if os.path.exists(M+'targets/'+n+'.target.gz'):ap(V,n,w)
        else:print('thiếu',n)
    return V
def dan(b,V,moi_=None,ma=.0,mauma='#e0705a',bong=None,xam=None,sam=1.,am=None,toc=None,gang=None):
    '''trang điểm trên ảnh da: môi, má, bóng mắt, nền tóc, găng'''
    P,N,k=bando(b,2048);a=docm(b).copy();c=a[...,:3]*sam
    if am is not None:c=c*(1-am[1])+(c@np.array([.3,.55,.15]))[...,None]*hexv(am[0])*1.45*am[1]
    q=moi(V);x=np.abs(P[...,0]);y=P[...,1]-q[1];z=P[...,2]-q[2]
    if ma:
        t=np.exp(-(((x-.5)/.2)**2+((y-.32)/.17)**2))*(z>-.75)*ma;c=tron(c,np.broadcast_to(hexv(mauma),c.shape),t*.8)
    if moi_:
        r=a[...,0]-a[...,1];base=np.median(r[(x<.6)&(np.abs(y-.35)<.1)&(z>-.6)]);t=sm(base+.02,base+.13,r)*(x<.36)*(np.abs(y)<.24)*(z>-.5);t=cv2.GaussianBlur(t.astype('f4'),(0,0),1.6);l=(a[...,:3]@np.array([.3,.55,.15]));l/=max(np.median(l[t>.5]),.1) if (t>.5).any() else 1;c=tron(c,hexv(moi_[0])*np.clip(l,.5,1.5)[...,None],t*moi_[1])
    if bong:
        e=V[nhom('helper-l-eye')].mean(0);t=np.exp(-(((x-e[0])/.26)**2+((P[...,1]-e[1]-.10)/.11)**2))*(P[...,2]>e[2]-.25);c=tron(c,np.broadcast_to(hexv(bong[0]),c.shape),t*bong[1])
    if xam:c=xam(P,N,c)
    if gang:
        t=gang[1](P);c=tron(c,np.broadcast_to(hexv(gang[0]),c.shape)*(.75+.4*fbm(P*6))[...,None],t)
    a[...,:3]=np.clip(c,0,1);b.anh_=a;return b
