from xuat import *
def docm(m):
    if not hasattr(m,'anh_'):m.anh_=doc(m.anh) if isinstance(m.anh,str) else m.anh
    return m.anh_
def tachda(b,mat=1.,tay=.62,nguoi_=.42):
    '''cắt da thành đầu, tay, thân để dành nhiều điểm ảnh cho mặt'''
    b.N=b.vn();n=max(max(t) for t in b.QT)+1;p=np.arange(n)
    def f(i):
        while p[i]!=i:p[i]=p[p[i]];i=p[i]
        return i
    for t in b.QT:
        a=f(t[0])
        for q in t[1:]:p[f(q)]=a
    ca=np.array([f(t[0]) for t in b.QT]);uc={};o=[]
    for r in np.unique(ca):
        k=np.where(ca==r)[0];u=b.uv[np.unique(np.concatenate([b.QT[i] for i in k]))];c=u.mean(0);y=1-c[1];g='dau' if c[0]>.62 and .1<y<.86 and np.ptp(u[:,1])>.2 else 'tay' if .38<c[0]<.78 and y>.79 and np.ptp(u[:,0])<.3 else 'than' if np.ptp(u[:,0])>.3 or y<.86 and .3<np.ptp(u[:,1]) else 'chan';uc.setdefault(g,[]).extend(k)
    A_=docm(b)
    for g,k in uc.items():
        m=Manh(b.P,[b.Q[i] for i in k],[b.QT[i] for i in k],b.uv,b.W,ten='da_'+g,rm=b.rm,da=1);m.anh_=A_;m.nor=b.nor;m.goc=b.goc;m.N=None;Nn=b.N;u=np.unique(np.concatenate(m.Q));m.giu([1]*len(m.Q));m.N=Nn[u];m.tl={'dau':.52*mat,'tay':tay,'than':nguoi_,'chan':.3}[g];o.append(m)
    return o
def mat_(V,mau='green',tl=.3):
    m=proxy('eyes_high-poly',V);a=doc(A+f'textures/eyes_{mau}.png');m.N=m.vn();c=np.array([m.uv[t].mean(0) for t in m.QT]);H,W=a.shape[:2];al=a[np.clip(((1-c[:,1])*H).astype(int),0,H-1),np.clip((c[:,0]*W).astype(int),0,W-1),3];k=al>.5;u=np.unique(np.concatenate([q for q,z in zip(m.Q,k) if z]));N=m.N;m.giu(k);m.N=N[u];a=a.copy();a[...,:3]=np.clip(a[...,:3]*1.05,0,1);m.anh_=a;m.rm=(.1,0,0,0);m.tl=tl;m.ten='mat';return m
def nhuom(a,h,d=1.,tuong=1.):
    '''nhuộm ảnh theo màu h, giữ đậm nhạt'''
    l=a[...,:3]@np.array([.3,.55,.15]);l0=np.median(l[a[...,3]>.5]) if (a[...,3]>.5).any() else .5;t=np.clip((l/max(l0,.02))**tuong,0,2.2)[...,None]*hexv(h);r=a.copy();r[...,:3]=np.clip(a[...,:3]*(1-d)+t*d,0,1);return r
def tocn(t,V,mau=None,d=.95,tuong=.8,tl=1.):
    m=proxy('hair_'+t,V);a=doc(m.anh);f=m.anh[:-4]+'_dye.png'
    if mau and os.path.exists(f):g=doc(f);k=g[...,3]>.5;l=g[...,:3]@np.array([.3,.55,.15]);l=l/np.median(l[k]);a=g.copy();a[...,:3]=np.clip(hexv(mau)*(np.clip(l,0,2)**tuong)[...,None],0,1)
    elif mau:a=nhuom(a,mau,d,tuong)
    m.anh_=a;m.tl=tl;m.rm=(.82,0,0,0);return m
def may(V,k=1,mau="#3a2416",tl=.35,day=1.7):
    m=proxy(f'eyebrows_eyebrow{k:03d}',V);a=doc(m.anh);a=a.copy();a[...,:3]=hexv(mau);a[...,3]=np.clip(a[...,3]*day,0,1);m.anh_=a;m.tl=tl;m.rm=(.8,0,0,0);return m
def mi(V,k=1,tl=.35):
    m=proxy(f'eyelashes_eyelashes0{k}',V);a=doc(m.anh).copy();a[...,:3]*=.35;m.anh_=a;m.tl=tl;m.rm=(.8,0,0,0);return m
def do_(ten,V,chia=0,no=0,tl=.5,rm=None,**k):
    m=proxy(ten,V,no);docm(m)
    if chia:m.chia()
    m.tl=tl
    if rm:m.rm=rm
    return m
