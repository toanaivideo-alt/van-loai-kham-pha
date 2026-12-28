import sys,json,struct,base64,ctypes,io,time;sys.path.insert(0,'/tmp/p')
from mh import *
from gop import ng
import cv2
from scipy import ndimage as ndi
_L=ctypes.CDLL('/home/claude/mh/xuong/ras.so')
def ras(uv,a,w,h):
    uv=np.ascontiguousarray(uv,'f4');a=np.ascontiguousarray(a,'f4');K=a.shape[-1];n=len(uv);o=np.zeros((h,w,K),'f4');m=np.zeros((h,w),'u1');p=lambda x,t:x.ctypes.data_as(ctypes.POINTER(t));_L.ras(n,p(uv,ctypes.c_float),p(a,ctypes.c_float),K,w,h,p(o,ctypes.c_float),p(m,ctypes.c_ubyte));return o,m>0
def loang(o,m,k=6):
    '''lan màu ra ngoài mép đảo'''
    d,i=ndi.distance_transform_edt(~m,return_indices=True);r=o[i[0],i[1]];return r
hexv=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])
def doc(f):
    im=Image.open(f);return np.asarray(im.convert('RGBA'),'f4')/255
# ---------- chuyển động tác cũ sang khung xương mới
def xoay2(a,b):
    '''ma trận xoay ngắn nhất đưa a về b'''
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def khung(d,s):
    d=d/np.linalg.norm(d);s=s-d*(s@d);s/=np.linalg.norm(s);return np.stack([d,s,np.cross(d,s)],1)
_cu={}
def cu(nu):
    if nu in _cu:return _cu[nu]
    n=ng('/home/claude/mh/cu/ng_%s.js'%('nu_Adventurer' if nu else 'nam_Adventurer'));h=n['hd'];F=sum(h['F']);m=n['mx'].reshape(F,h['nb'],12).astype(float);R=m[...,:9].reshape(F,-1,3,3).transpose(0,1,3,2)/16384;t=m[...,9:]/4096;s=np.linalg.norm(R[0,0,:,0]);b=h['bone'];piv=np.array(h['piv']);lui=0 if nu else 1;mp={}
    for x in X:
        y=x
        if not nu and x[:-2] in('Index','Middle','Ring','Pinky'):y=x[:-2]+str(int(x[-2])+1)+x[-1]
        if y not in b:y={'Thumb1':'Hand','Pinky3':'Pinky2'}.get(x[:-1],x[:-1])+x[-1]
        mp[x]=b.index(y)
    I=[mp[x] for x in X];pw=np.einsum('fbij,bj->fbi',R[:,I],piv[I])+t[:,I]
    piv=piv[I]*s;R=R[:,I]/s
    if piv[BI['UpperArmR']][2]<0:Y=np.diag([-1.,1,-1]);piv=piv@Y;R=R@Y     # bộ nam quay mặt về phía ngược lại
    y=(piv[BI['Hips']][1]-piv[BI['FootL']][1])+.053;_cu[nu]=dict(h=h,R=R,pw=pw,piv=piv,s=s,y=y);return _cu[nu]
def chuT(p):
    '''khớp ở dáng chữ T chuẩn: tay ngang, chân thẳng'''
    q=p.copy();B=BI
    for S,g in(('R',1.),('L',-1.)):
        z=np.array([0,0,g]);L=lambda a,b:np.linalg.norm(p[B[b+S]]-p[B[a+S]]);q[B['LowerArm'+S]]=q[B['UpperArm'+S]]+z*L('UpperArm','LowerArm');q[B['Hand'+S]]=q[B['LowerArm'+S]]+z*L('LowerArm','Hand');h=q[B['Hand'+S]];m=L('Hand','Middle1')
        for f,x in(('Index',.045),('Middle',.012),('Ring',-.018),('Pinky',-.045)):
            for k in(1,2,3):q[B[f'{f}{k}{S}']]=h+z*(m+.06*(k-1))+np.array([x*2.2*m/.2,0,0])
        for k in(1,2,3):q[B[f'Thumb{k}{S}']]=h+z*(.03+.05*k)+np.array([.05+.04*k,-.03,0])
        y=np.array([0,-1.,0]);q[B['LowerLeg'+S]]=q[B['UpperLeg'+S]]+y*L('UpperLeg','LowerLeg');q[B['Foot'+S]]=q[B['LowerLeg'+S]]+y*L('LowerLeg','Foot')
    return q
_dg=None
def dong_():
    global _dg
    if _dg is None:
        import dongtac as D,io,contextlib
        with contextlib.redirect_stdout(io.StringIO()):_dg=D.dong(ghi=0)
    return _dg
CONG={'Index':(8,20,30),'Middle':(12,28,42),'Ring':(15,34,50),'Pinky':(18,38,56),'Thumb':(3,11,19)}
def tuthe(A,p,ci,k):
    '''ma trận xương của khung k trong động tác ci'''
    hd,O=dong_();R,P=O[ci];lg=p[BI['UpperLegL']][1]-p[BI['FootL']][1];G=np.zeros((NB,3,3));o=np.zeros((NB,3));nm=hd['nam'][ci]
    for x in X:
        if x in R:G[BI[x]]=R[x][k]
    for x in X:
        if x in R:continue
        t=np.radians(CONG[x[:-2]][int(x[-2])-1]*nm)*(1 if x[-1]=='R' else -1);G[BI[x]]=G[BI['Hand'+x[-1]]]@np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]])
    M_=G@A;mh=(p[BI['UpperLegL']]+p[BI['UpperLegR']])/2;o[0]=np.array([p[0][0],0,0])+P[k]*lg+[0,p[BI['FootL']][1],0]-M_[0]@(mh-p[0])
    for x in X:
        if x in CHA:i,j=BI[x],BI[CHA[x]];o[i]=o[j]+M_[j]@(p[i]-p[j])
    return M_,o-np.einsum('bij,bj->bi',M_,p)
def dongtac(J,nu,H=1.):
    '''J: khớp mới trong hệ trò chơi (đơn vị 2.9). Trả về ma trận xương mới từng khung và các ma trận nắn tư thế gốc'''
    p=np.array([J[x] for x in X]);po=chuT(p);A=np.tile(np.eye(3),(NB,1,1));B=BI
    for S in'LR':
        tay=lambda P:(P[B['Middle1'+S]]-P[B['Hand'+S]],P[B['Index1'+S]]-P[B['Pinky1'+S]]);dn,sn=tay(p);do,so=tay(po);Ah=khung(do,so)@khung(dn,sn).T;A[B['Hand'+S]]=Ah
        for a,b_ in(('UpperArm','LowerArm'),('LowerArm','Hand')):
            d1=p[B[b_+S]]-p[B[a+S]];d0=po[B[b_+S]]-po[B[a+S]];sx=np.array([1.,0,0])
            A[B[a+S]]=khung(d0,sx)@khung(d1,np.array([1.,0,0]) if a=='UpperArm' else sn).T if a=='LowerArm' else xoay2(d1,d0)
        for a,b_ in(('UpperLeg','LowerLeg'),('LowerLeg','Foot')):A[B[a+S]]=xoay2(p[B[b_+S]]-p[B[a+S]],po[B[b_+S]]-po[B[a+S]])
        for f in'Index Middle Ring Pinky Thumb'.split():
            for k in(1,2,3):
                i=B[f'{f}{k}{S}'];j=B.get(f'{f}{k+1}{S}')
                if j is None:A[i]=A[B[f'{f}{k-1}{S}']];continue
                A[i]=xoay2(Ah@(p[j]-p[i]),(po[j]-po[i]) if np.linalg.norm(po[j]-po[i])>1e-4 else Ah@(p[j]-p[i]))@Ah if f!='Thumb' else Ah
    return A,p
    for S,sg in(('R',1),('L',-1)):       # ngón tay cong tự nhiên
        for f,g in(('Index',(8,20,30)),('Middle',(12,28,42)),('Ring',(15,34,50)),('Pinky',(18,38,56)),('Thumb',(4,14,24))):
            for k in(1,2,3):
                t=np.radians(g[k-1])*sg*(1 if f!='Thumb' else .8);i=B[f'{f}{k}{S}'];A[i]=np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]])@A[i]
    F=len(R);ch=[p[B['UpperLeg'+s]][1]-p[B['Foot'+s]][1] for s in'LR'];co=[po[B['UpperLeg'+s]][1]-po[B['Foot'+s]][1] for s in'LR'];tl=np.mean(ch)/np.mean(co);Rn=np.einsum('fbij,bjk->fbik',R,A);pos=np.zeros((F,NB,3));hi=B['Hips']
    pos[:,hi]=p[hi]+(c['pw'][:,hi]-po0(c,hi))*tl
    for x in X:
        if x in CHA:i,j=B[x],B[CHA[x]];pos[:,i]=pos[:,j]+np.einsum('fij,j->fi',Rn[:,j],p[i]-p[j])
    T=pos-np.einsum('fbij,bj->fbi',Rn,p);return h,Rn,T,p,A,tl
def po0(c,i):
    # vị trí khớp hông lúc đứng thẳng trong hệ thế giới cũ
    k={0:0}
    return np.array([c['pw'][0,i][0],c['y'],0.])
def dau_(V,doi):
    b=BFI[W0[BFI][:,BI['Head']]>.9];P=doi(V[b]);e=doi(V[nhom('helper-l-eye')]).mean(0);t=P[:,1].max();s=P[P[:,1]>e[1]];return [round(float(x),4) for x in((s[:,0].max()+s[:,0].min())/2,e[1],t,np.ptp(s[:,2])/2,np.ptp(s[:,0])/2)]
def xuat(ten,dac,toc,V,nu,cao=2.86,ra='/home/claude/game/site/mau/',cat=2048,noi=None,xem=None):
    '''dac: các mảnh đặc; toc: các mảnh tóc, mày, mi (ảnh có lỗ)'''
    t0=time.time();b=np.unique(np.concatenate([BFI]));y0=V[b][:,1].min();k=cao/(V[b][:,1].max()-y0);doi=lambda P:np.stack([P[:,2],P[:,1]-y0,-P[:,0]],1)*k;J={}
    for a,v in khop(V).items():
        x=MB[a]
        if a in('Root',) or a.startswith('ball'):continue
        J[x]=doi(v[None])[0]
    Ab,p=dongtac(J,nu)
    # ---- gộp mảnh, xếp ảnh
    def xep(L,S,le=6):
        o=[]
        for m in L:
            F,Tg,_=m.tam();u=m.uv[Tg];lo,hi=u.reshape(-1,2).min(0),u.reshape(-1,2).max(0);ar=m.anh_ if hasattr(m,'anh_') else doc(m.anh) if isinstance(m.anh,str) else m.anh;m.anh_=ar;m.F=F;m.Tg=Tg;m.lo=lo;m.hi=hi;px=(hi-lo)*np.array([ar.shape[1],ar.shape[0]])*getattr(m,'tl',1.);o.append(px)
        s=1.
        while 1:
            q=sorted(range(len(L)),key=lambda i:-o[i][1]);x=y=hh=0;P={};ok=1
            for i in q:
                w,hq=[int(np.ceil(v*s))+2*le for v in o[i]]
                if w>S or hq>S:ok=0;break
                # tìm chỗ thấp nhất bằng quét kệ + lấp chỗ trống
                dat=None
                for yy in sorted({0}|{P[j][1]+P[j][3] for j in P}):
                    for xx in sorted({0}|{P[j][0]+P[j][2] for j in P}):
                        if xx+w<=S and yy+hq<=S and all(xx+w<=P[j][0] or P[j][0]+P[j][2]<=xx or yy+hq<=P[j][1] or P[j][1]+P[j][3]<=yy for j in P):dat=(xx,yy,w,hq);break
                    if dat:break
                if not dat:ok=0;break
                P[i]=dat
            if ok:return P,s
            s*=.97
    def anh(L,S,C,kenh,nor=0):
        P,s=xep(L,S);le=6;at=np.zeros((S,S,kenh),'f4');an=np.full((S//2,S//2,3),(.5,.5,1.),'f4') if nor else None
        for i,m in enumerate(L):
            x,y,w,hq=P[i];ar=m.anh_;H,W_=ar.shape[:2];sx,sy=(m.hi-m.lo)[0]*W_/(w-2*le),(m.hi-m.lo)[1]*H/(hq-2*le);M_=np.array([[sx,0,m.lo[0]*W_-le*sx+sx/2-.5],[0,sy,(1-m.hi[1])*H-le*sy+sy/2-.5]],'f4');bl=max(sx,sy);src=ar[...,:kenh]
            if bl>1.3:src=cv2.GaussianBlur(src,(0,0),bl*.42)
            at[y:y+hq,x:x+w]=cv2.warpAffine(src,M_,(w,hq),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_WRAP).reshape(hq,w,kenh)
            m.uva=np.stack([(x+le+(m.uv[:,0]-m.lo[0])/max(1e-9,(m.hi-m.lo)[0])*(w-2*le))/S,(y+le+(m.hi[1]-m.uv[:,1])/max(1e-9,(m.hi-m.lo)[1])*(hq-2*le))/S],1)
            if nor and m.nor is not None:
                nr=doc(m.nor)[...,:3] if isinstance(m.nor,str) else m.nor;H2,W2=nr.shape[:2];y2,x2,w2,h2=y//2,x//2,w//2,hq//2;f=np.array([[M_[0,0]*2*W2/W_,0,M_[0,2]*W2/W_],[0,M_[1,1]*2*H2/H,M_[1,2]*H2/H]],'f4');bl=f[0,0]
                if bl>1.3:nr=cv2.GaussianBlur(nr,(0,0),bl*.42)
                an[y2:y2+h2,x2:x2+w2]=cv2.warpAffine(nr,f,(w2,h2),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_WRAP)
        return np.clip(at,0,1),an,s
    at,an,s1=anh(dac,cat,None,3,1);th,_,s2=anh(toc,1024,None,4) if toc else (None,None,1)
    # ---- gộp đỉnh (tách theo uv)
    PV=[];NV=[];UV=[];CV=[];JV=[];WV=[];RM=[];II=[[],[]];mt=[];o=0
    ao=aodinh([m for m in dac],[m for m in toc]) if xem is None or xem.get('ao',1) else None;q=0
    for g_,L in((0,dac),(1,toc)):
        for m in L:
            N=getattr(m,'N',None);N=m.vn() if N is None else N;c=np.stack([m.F.ravel(),m.Tg.ravel()],1);u,iv=np.unique(c,axis=0,return_inverse=True);iv=iv.ravel();P=doi(m.P[u[:,0]]);n=N[u[:,0]];PV.append(P);NV.append(np.stack([n[:,2],n[:,1],-n[:,0]],1));UV.append(m.uva[u[:,1]]);a=ao[q][u[:,0]] if ao else np.ones(len(u));q+=1
            cv=np.ones((len(u),3)) if m.mau is None else np.broadcast_to(m.mau,(len(m.P),3))[u[:,0]];CV.append(cv*a[:,None]);W=m.W[u[:,0]];ix=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,ix,1);w/=w.sum(1,keepdims=True);JV.append(ix);WV.append(w);r=np.asarray(m.rm,float);r=np.broadcast_to(r,(len(m.P),4))[u[:,0]];RM.append(r);II[g_].append(iv.reshape(-1,3)+o);o+=len(u)
    P,N,U,C,Jx,W,RMx=[np.concatenate(z) for z in(PV,NV,UV,CV,JV,WV,RM)];I0=np.concatenate(II[0]);I1=np.concatenate(II[1]) if II[1] else np.zeros((0,3),int);I=np.concatenate([I0,I1]);assert len(P)<65536,len(P)
    # chân chạm đất theo từng động tác
    tb=[];sel=slice(None,None,3);hd_,_=dong_()
    for ci,Fn in enumerate(hd_['F']):
        ys=[]
        for f in range(0,Fn,2):M_,t_=tuthe(Ab,p,ci,f);ys.append(((np.einsum('nkij,nj->nki',M_[Jx[sel]],P[sel])+t_[Jx[sel]])*W[sel][...,None]).sum(1)[:,1].min())
        nm=hd_['ten'][ci];tb.append(round(float(0 if nm in('boi','boidung') else -np.percentile(ys,30 if nm in('di','khom') else 50 if nm in('dung','khomdung','quet','nhaymua') else 0 if nm=='nhay' else 12)),4))
    lo,hi=P.min(0),P.max(0);V_=len(P);hd=dict(v=2,ma=ten,V=V_,nI=I.size,nI0=I0.size,nL=0,nb=NB,F=[],dat=tb,lo=lo.tolist(),hi=hi.tolist(),bone=X,piv=p.round(4).tolist(),A=Ab.round(5).reshape(NB,9).tolist(),toc=bool(len(I1)),dau=dau_(V,doi))
    W8=np.round(W*255);W8[:,0]+=255-W8.sum(1);b=[np.round((P-lo)/(hi-lo)*65535).astype('<u2').tobytes(),I.astype('<u2').tobytes(),np.round(U*65535).clip(0,65535).astype('<u2').tobytes(),np.round(N*127).astype('i1').tobytes(),np.round(np.clip(C,0,1)*255).astype('u1').tobytes(),Jx.astype('u1').tobytes(),W8.clip(0,255).astype('u1').tobytes(),np.round(np.clip(RMx,0,1)*255).astype('u1').tobytes()]
    # canh lề chẵn cho mảng 16 bit
    hj=json.dumps(hd,separators=(',',':')).encode();hj+=b' '*((-len(hj))%4);d=struct.pack('<I',len(hj))+hj
    for x in b:d+=x+b'\0'*((-len(x))%2)
    f=ra+'nh_'+ten;open(f+'.js','w').write('/*\nnh_'+ten+'\t'+base64.b64encode(d).decode()+'\n*/\n');sv=lambda a,n,q:Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1')).save(f+n,quality=q,method=4);sv(at,'_c.webp',84);sv(an,'_n.webp',80)
    if th is not None:
        # màu lan ra vùng trong suốt để mép tóc không viền đen
        a=th[...,3]>.3;th[...,:3]=np.where(a[...,None],th[...,:3],loang(th[...,:3],a) if a.any() else 0);sv(th,'_t.webp',86)
    print(ten,'V',V_,'tam giác',len(I),'tóc',len(I1),'ảnh',round(s1,2),round(s2,2),'KB',[os.path.getsize(f+e)//1024 for e in('.js','_c.webp','_n.webp')]+([os.path.getsize(f+'_t.webp')//1024] if th is not None else []),'đất',tb[:4],round(time.time()-t0,1),'s');return hd
from mh import _F as _F_,BF as _BF
BFI=np.unique(np.concatenate([_F_[i] for i in _BF]))
_rng=np.random.default_rng(3);_D=_rng.normal(size=(48,3));_D/=np.linalg.norm(_D,axis=1)[:,None]
def aodinh(dac,toc,xa=2.2):
    import bpy
    from mathutils.bvhtree import BVHTree
    P=[];F=[];o=0
    for m in dac:P.append(m.P);F.append(m.F+o);o+=len(m.P)
    P=np.concatenate(P);F=np.concatenate(F);bv=BVHTree.FromPolygons(P.tolist(),F.tolist());r=[]
    for k,m in enumerate(list(dac)+list(toc)):
        N=m.vn();a=np.ones(len(m.P));D=_D[:28]
        if k<len(dac):
            for i in range(len(m.P)):
                n=N[i];q=m.P[i]+n*.03;s=0;w=0
                for d in D:
                    c=d@n
                    if c<0:d=-d;c=-c
                    if c<.08:continue
                    h=bv.ray_cast(q,d,xa);w+=c;s+=c*(1 if h[0] is None else (h[3]/xa)**.7)
                a[i]=s/max(w,1e-6)
        else:
            y=m.P[:,1];a[:]=1
        # làm mịn trên lưới
        if k<len(dac):
            for _ in range(2):
                S=np.zeros(len(a));c=np.zeros(len(a))
                for i,j in((0,1),(1,2),(2,0)):np.add.at(S,m.F[:,i],a[m.F[:,j]]);np.add.at(c,m.F[:,i],1);np.add.at(S,m.F[:,j],a[m.F[:,i]]);np.add.at(c,m.F[:,j],1)
                a=.5*a+.5*S/np.maximum(c,1)
        r.append(np.clip(.38+.66*a,0,1) if not getattr(m,'da',0) else np.clip(.6+.42*a,0,1))
    return r
