from dau import *
m=doc();P=m['P'];h=m['hd'];b=h['bone'];nb0=h['nb'];J=m['j'];W=m['w'];mt=m['mt']
hw=np.zeros(len(P));
for k in range(4):hw+=np.where(np.isin(J[:,k],[b.index('Head')]),W[:,k],0)/255
eye=(mt==2)&(P[:,0]>1);n3=np.isin(J[:,0],[b.index('Head'),b.index('Neck3')])
bo=((n3&(P[:,0]>.72))|(np.isin(J[:,0],[b.index('Head')])))&~eye
giu=~bo;print('bỏ',bo.sum(),'giữ',giu.sum())
v,f=luoi();print('lưới',len(v),len(f))
a=v[f[:200]];g=phap(a[:,0]);s=np.sign((np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0])*g).sum(1).mean());f=f if s>0 else f[:,::-1]
v,f=fs.simplify(v.astype(np.float32),f.astype(np.int32),target_count=25000,agg=3);v=v.astype(float);
for _ in range(2):v-=phap(v)*sdf(v)[:,None]*.9
n=phap(v);print('rút',len(v),len(f))
# bỏ phần cổ chìm sau thân
kq=v[:,0]>.5;ff=f[kq[f].all(1)]
H=b.index('Head');N2=b.index('Neck2');N3=b.index('Neck3');nb=nb0;TR=[nb0+i for i in range(5)];EL,ER=nb0+5,nb0+6
pv=[[1.235,1.36,0],[1.345,1.14,0],[1.383,.87,0],[1.388,.60,0],[1.425,.33,0]];ev=[1.035,1.49,.16]
_,iu=VT.query(v[:,:2]);u=iu/119;dv=np.array([np.abs(sdf0) for sdf0 in [voi(v)]])[0]
la=(sm(.10,.20,u)*np.maximum(sm(.05,.012,dv),sm(.35,.5,u)*(v[:,1]<1.02)))[:,None]            # thuộc vòi
moc=[np.interp(q[1],VS[::-1,1][20:],np.linspace(1,0,120)[20:]) for q in pv];moc[4]=.80 if moc[4]>.9 else moc[4];print('mốc',np.round(moc,2))
WW=[]
for i in range(len(v)):
    w={}
    x=v[i,0];kh=float(sm(.74,.98,x+(v[i,1]-1.4)*.25));t=float(la[i,0])
    w[H]=kh*(1-t);w[N3]=(1-kh)*float(sm(.58,.8,x));w[N2]=(1-kh)*(1-float(sm(.58,.8,x)))
    if t>0:
        for q in w:w[q]=w[q] if q!=H else w[q]
        e=u[i];c=[H]+TR;mm=[0]+moc;k=max(0,np.searchsorted(mm,e)-1);k=min(k,5);lo=mm[k];hi=mm[k+1] if k<5 else 1.4;mid=np.clip((e-lo)/max(.001,hi-lo),0,1);z=float(sm(.0,.5,mid)) if k>0 else 1
        A=c[k];B=c[max(0,k-1)];w[A]=w.get(A,0)+t*kh*(.5+.5*z);w[B]=w.get(B,0)+t*kh*(.5-.5*z)
    q=sorted(w.items(),key=lambda e:-e[1])[:4]
    # vòi không tính vào kích thước đầu: chẻ đôi trọng số
    if q[0][0] in TR and q[0][1]>.7:q=[(q[0][0],q[0][1]/2),(q[0][0],q[0][1]/2)]+q[1:3]
    s=sum(e[1] for e in q) or 1;q=[(a,b/s) for a,b in q]+[(0,0)]*(4-len(q));WW.append(q)
def wj(WW):
    j=np.array([[a for a,_ in q] for q in WW],np.uint8);w=np.array([[round(b*255) for _,b in q] for q in WW],int);w[:,0]+=255-w.sum(1);return j,w.astype(np.uint8)
nJ,nW=wj(WW)
ao=np.clip(np.minimum(sdf(v+n*.03)/.03,sdf(v+n*.09)/.09),0,1);ao=.55+.45*ao
u0=np.interp(u,[0,1],[0,1]);hong=.5*sm(.5,1,u)*la[:,0]+.35*sm(1.16,1.0,v[:,1])*(1-la[:,0])*sm(.95,1.1,v[:,0])
ph=(np.sin(v[:,0]*61+7*v[:,1])*np.sin(v[:,1]*53)*np.sin(v[:,2]*71)>.12);hong=np.clip(hong*(.6+.5*ph),0,.6)
rnd=np.random.default_rng(3)
P2=[P[giu]];N2_=[m['n'][giu]/127.];C2=[m['c'][giu]];J2=[J[giu]];W2=[W[giu]];M2=[mt[giu]]
mp=-np.ones(len(P),int);mp[giu]=np.arange(giu.sum());f0=m['I'];f0=mp[f0[giu[f0].all(1)]];l0=m['L'];l0=mp[l0[giu[l0].all(1)]];F2=[f0];L2=[l0]
# mắt: thu nhỏ và dời tới hốc mắt mới
E=eye[giu];
for sd in[1,-1]:
    q=E&(P2[0][:,2]*sd>0);c=(P2[0][q].min(0)+P2[0][q].max(0))/2;P2[0][q]=(P2[0][q]-c)*.86+np.array([1.172,1.430,sd*.146])
    d2=J2[0][q];print('mắt',q.sum(),c.round(3))
def them(p,n,c,j,w,k,f,l):
    o=sum(len(x) for x in P2);P2.append(p);N2_.append(n);C2.append(c.astype(np.uint8));J2.append(j);W2.append(w);M2.append(np.full(len(p),k,np.uint8));F2.append(f+o);L2.append(l+o)
mau=lambda a,w:np.c_[177*np.sqrt(np.clip(a,.1,1.3)),255*np.sqrt(np.clip(w,0,1)),0*a,0*a]
them(v,n,mau(ao,hong),nJ,nW,0,ff,lod(v,ff,3600))
for sd,B in[(1,EL),(-1,ER)]:
    V,N,Fe,S,mat=tai(sd);k=sm(.02,.42,S);WWe=[[(B,x),(H,1-x)] if x>.5 else[(H,1-x),(B,x)] for x in k];WWe=[[(B,x/2),(B,x/2),(H,1-x)] if x>.7 else q for x,q in zip(k,WWe)];j,w=wj([q+[(0,0)]*(4-len(q)) for q in WWe])
    a=.68+.36*S;a=np.where(mat>0,a,a*.85);them(V,N,mau(a,np.where(mat>0,.30*sm(.45,1,S),.1)),j,w,0,Fe,lod(V,Fe,620))
nga=[[1.215,1.215,.112],[1.285,1.085,.128],[1.375,.965,.150],[1.505,.915,.150],[1.635,.955,.118]]
for sd in[1,-1]:
    V,N,Fn=ong(nga,[.040,.041,.034,.021,.003]);
    if sd<0:V=V*[1,1,-1];N=N*[1,1,-1];Fn=Fn[:,::-1]
    t=np.repeat(np.linspace(0,1,26),14);c=np.c_[np.interp(t,[0,.25,1],[170,205,222]),np.interp(t,[0,.25,1],[140,194,212]),np.interp(t,[0,.25,1],[108,166,190]),0*t];them(V,N,c,np.full((len(V),4),H,np.uint8),np.tile(np.array([255,0,0,0],np.uint8),(len(V),1)),5,Fn,lod(V,Fn,120))
P=np.concatenate(P2);N=np.concatenate(N2_);C=np.concatenate(C2);J=np.concatenate(J2);W=np.concatenate(W2);M=np.concatenate(M2);F=np.concatenate(F2);L=np.concatenate(L2)
us=np.unique(np.r_[F.ravel(),L.ravel()]);mp=-np.ones(len(P),int);mp[us]=np.arange(len(us));P,N,C,J,W,M=[x[us] for x in(P,N,C,J,W,M)];F=mp[F];L=mp[L];print('V',len(P),'tam giác',len(F),'nhẹ',len(L));assert len(P)<65535
# ---- khung xương mới
mx=m['mx'].reshape(-1,nb0,12);Fr=len(mx);X=np.zeros((Fr,nb0+7,12))
def m4(q):
    A=np.eye(4);A[:3,:]=q.reshape(4,3).T;A[:3,:3]/=16384;A[:3,3]/=4096;return A
def lui(A):
    B=A[:3].copy();B[:,:3]*=16384;B[:,3]*=4096;return B.T.reshape(12)
def quay(p,az=0,ay=0,ax=0):
    c,s=np.cos,np.sin;Rz=np.array([[c(az),-s(az),0],[s(az),c(az),0],[0,0,1]]);Ry=np.array([[c(ay),0,s(ay)],[0,1,0],[-s(ay),0,c(ay)]]);Rx=np.array([[1,0,0],[0,c(ax),-s(ax)],[0,s(ax),c(ax)]]);A=np.eye(4);A[:3,:3]=Rz@Ry@Rx;p=np.array(p);A[:3,3]=p-A[:3,:3]@p;return A
X[:,:nb0]=mx;i=0
bien=[.05,.07,.16,.03,.0]   # đi, chạy, ăn (vòi đưa lên), ...
for c,Nf in enumerate(h['F']):
    for k in range(Nf):
        t=2*np.pi*k/Nf;A=m4(mx[i,H]);B=[.055,.085,.05,.09,.03][c]
        G=A
        for q in range(5):
            G=G@quay(pv[q],az=B*(np.sin(t-q*.75)+.0)*(1+.25*q)-B*np.sin(-q*.75)*(1+.25*q)*(k==0)*0,ax=.6*B*np.sin(t-q*.75+1.2));X[i,TR[q]]=lui(G)
        e=[.10,.16,.12,.05,.02][c]*np.sin(t+.6)
        X[i,EL]=lui(A@quay(ev,ay=-e));X[i,ER]=lui(A@quay([ev[0],ev[1],-ev[2]],ay=e));i+=1
h2=dict(h);h2.update(V=len(P),nI=F.size,nL=L.size,nb=nb0+7,bone=b+['HeadVoi%d'%q for q in range(1,6)]+['HeadTaiL','HeadTaiR'],piv=h['piv']+pv+[ev,[ev[0],ev[1],-ev[2]]])
lo,hi=P.min(0)-1e-4,P.max(0)+1e-4;h2['lo'],h2['hi']=lo.tolist(),hi.tolist()
h2['parts']=[{**p,'n':int((M==k).sum())} for k,p in enumerate(h['parts'])]
js=json.dumps(h2,separators=(',',':'),ensure_ascii=False).encode();js+=b' '*((-(4+len(js)))%4)
N=N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)
D=struct.pack('<I',len(js))+js+np.round(X).clip(-32767,32767).astype('<i2').tobytes()+np.round((P-lo)/(hi-lo)*65535).astype('<u2').tobytes()+F.astype('<u2').tobytes()+L.astype('<u2').tobytes()+np.round(N*127).astype('i1').tobytes()+C.tobytes()+J.tobytes()+W.tobytes()+M.astype(np.uint8).tobytes()
open('/home/claude/game/site/mau/gTH_voi.js','w').write(m['dau']+base64.b64encode(D).decode()+m['cuoi']);print('xong',len(D))
