import bpy,json,struct,numpy as np,os
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
CT={5121:np.uint8,5123:np.uint16,5125:np.uint32,5126:np.float32,5120:np.int8,5122:np.int16};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
A=lambda *a:np.array(a,float)
def U(v):v=np.asarray(v,float);return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def hexl(h):
    c=np.array([int(h[i:i+2],16)/255 for i in(1,3,5)]);return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4)
def mix(a,b,t):t=np.asarray(t,float);t=t[...,None] if t.ndim else t;return np.asarray(a)*(1-t)+np.asarray(b)*t
rng=np.random.default_rng(7)
_g=rng.random((32,32,32))
def noise(p):
    p=np.asarray(p,float);i=np.floor(p).astype(int);f=p-i;f=f*f*(3-2*f);r=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):
                w=(f[...,0] if a else 1-f[...,0])*(f[...,1] if b else 1-f[...,1])*(f[...,2] if c else 1-f[...,2]);r=r+w*_g[(i[...,0]+a)%32,(i[...,1]+b)%32,(i[...,2]+c)%32]
    return r
fbm=lambda p:(noise(p)+.5*noise(np.asarray(p)*2.03+7)+.25*noise(np.asarray(p)*4.1+3))/1.75
import re
GIU=re.compile('eye|teeth|skin|white|pupil',re.I);GIU0=re.compile('lighter|brow|hair',re.I)
DAY=float(os.environ.get('DAY','1.85'));LONG=1.45
class Mau:
    def __init__(s,path):
        d=open(path,'rb').read();n=struct.unpack('<I',d[12:16])[0];s.j=json.loads(d[20:20+n]);s.bin=d[28+n:]
        j=s.j;s.wm=s.world();P,W,F,FM,FT=[],[],[],[],[];off=0;s.mats=[m['name'] for m in j['materials']];s.mats=[n if n not in s.mats[:i] else n+'#%d'%i for i,n in enumerate(s.mats)]
        s.matc=np.array([m['pbrMetallicRoughness'].get('baseColorFactor',[1]*4)[:3] for m in j['materials']])
        s.nodes=[i for i,q in enumerate(j['nodes']) if 'mesh' in q and 'skin' in q];s.cung=[i for i,q in enumerate(j['nodes']) if 'mesh' in q and 'skin' not in q];s.mauc=None
        sk0=j['skins'][j['nodes'][s.nodes[0]]['skin']];s.bn=[j['nodes'][q]['name'] for q in sk0['joints']];s.B={k:i for i,k in enumerate(s.bn)}
        M=s.wm[s.nodes[0]];s.M=M;ibm=s.acc(sk0['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1)
        s.BM=np.array([M@np.linalg.inv(m) for m in ibm]);s.bp={k:s.BM[i][:3,3] for k,i in s.B.items()}
        s.jidx=[]
        for mi,ni in enumerate(s.nodes):
            q=j['nodes'][ni];nm=[s.B[j['nodes'][x]['name']] for x in j['skins'][q['skin']]['joints']];s.jidx.append(nm);MM=s.wm[ni]
            for p in j['meshes'][q['mesh']]['primitives']:
                a=p['attributes'];v=s.acc(a['POSITION']).astype(float);v=v@MM[:3,:3].T+MM[:3,3];J=s.acc(a['JOINTS_0']).astype(int);w=s.acc(a['WEIGHTS_0']).astype(float)
                if s.j['accessors'][a['WEIGHTS_0']].get('normalized'):w=w/np.iinfo(s.acc(a['WEIGHTS_0']).dtype).max
                D=np.zeros((len(v),len(s.bn)));np.add.at(D,(np.repeat(np.arange(len(v)),4),np.array(nm)[J].ravel()),w.ravel());D/=D.sum(1,keepdims=True)
                f=s.acc(p['indices']).astype(int).reshape(-1,3);P.append(v);W.append(D);F.append(f+off);FM.append(np.full(len(f),p['material']));FT.append(np.full(len(f),mi));off+=len(v)
        P=np.vstack(P);W=np.vstack(W);F=np.vstack(F);s.size=float(np.ptp(P,axis=0).max())
        k=np.round(P/(s.size*2e-5)).astype(np.int64);_,i0,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
        s.P=P[i0];s.W=W[i0];s.F=inv[F];s.FM=np.concatenate(FM);s.FT=np.concatenate(FT);s.clean();s.X=[]   # X: chi tiết gắn thêm
        s.tri0=len(s.F)
    def acc(s,i):
        a=s.j['accessors'][i];b=s.j['bufferViews'][a['bufferView']];t=np.dtype(CT[a['componentType']]);c=NC[a['type']];o=b.get('byteOffset',0)+a.get('byteOffset',0);st=b.get('byteStride')
        if st and st!=t.itemsize*c:return np.stack([np.frombuffer(s.bin,t,c,o+st*k) for k in range(a['count'])])
        r=np.frombuffer(s.bin,t,a['count']*c,o);return r.reshape(-1,c) if c>1 else r
    def world(s):
        N=s.j['nodes'];R=[None]*len(N)
        def mat(q):
            if 'matrix' in q:return np.array(q['matrix']).reshape(4,4).T
            x,y,z,w=q.get('rotation',[0,0,0,1]);r=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]);m=np.eye(4);m[:3,:3]=r*np.array(q.get('scale',[1,1,1]));m[:3,3]=q.get('translation',[0,0,0]);return m
        def go(i,p):
            R[i]=p@mat(N[i])
            for c in N[i].get('children',[]):go(c,R[i])
        for r in s.j['scenes'][s.j.get('scene',0)]['nodes']:go(r,np.eye(4))
        return R
    def clean(s):
        f=s.F;ok=(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2]);s.keep(ok)
    def keep(s,ok):s.F=s.F[ok];s.FM=s.FM[ok];s.FT=s.FT[ok]
    def fn(s):
        p=s.P[s.F];n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);return U(n)
    def bw(s,*names,W=None):
        W=s.W if W is None else W;return W[:,[s.B[n] for n in names]].sum(1)
    def edges(s):
        F=s.F;E=np.stack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1).reshape(-1,2);e=np.sort(E,1);u,inv,c=np.unique(e,axis=0,return_inverse=True,return_counts=True);inv=inv.ravel()
        o=np.argsort(inv,kind='stable');st=np.concatenate([[0],np.cumsum(c)[:-1]]);h1=o[st];h2=np.where(c==2,o[np.minimum(st+1,len(o)-1)],-1);return u,inv.reshape(-1,3),c,h1,h2
    def crease(s,goc=70,sac=None,gocsac=35):
        """sac: mặt nạ theo mặt cần giữ nét sắc"""
        sac=sac(s) if callable(sac) else sac;u,fe,c,h1,h2=s.edges();n=s.fn();f1=h1//3;f2=h2//3;an=np.where(c==2,np.degrees(np.arccos(np.clip((n[f1]*n[f2]).sum(1),-1,1))),180);t=np.full(len(u),float(goc))
        if sac is not None:t[sac[f1]&((c!=2)|sac[f2])]=gocsac
        return u,fe,c,h1,h2,(an>t)|(c!=2),an
    def cornern(s,E):
        u,fe,c,h1,h2,cr,_=E;F=s.F;nf=len(F);ok=np.where(~cr)[0];f1=h1[ok]//3;f2=h2[ok]//3;row=[];col=[]
        for k in(0,1):
            v=u[ok,k];i1=np.argmax(F[f1]==v[:,None],1);i2=np.argmax(F[f2]==v[:,None],1);row.append(f1*3+i1);col.append(f2*3+i2)
        r=np.concatenate(row);q=np.concatenate(col);_,lab=connected_components(coo_matrix((np.ones(len(r)),(r,q)),shape=(3*nf,3*nf)),directed=False)
        p=s.P[F];n=s.fn();an=np.stack([np.arccos(np.clip((U(p[:,(k+1)%3]-p[:,k])*U(p[:,(k+2)%3]-p[:,k])).sum(1),-1,1)) for k in range(3)],1).ravel()
        N=np.zeros((lab.max()+1,3));np.add.at(N,lab,np.repeat(n,3,0)*an[:,None]);return U(N)[lab].reshape(nf,3,3),lab.reshape(nf,3)
    def chia(s,dich,al=.52,mask=None,mind=0,**kw):
        """chia cạnh dài nhất trước cho tới khi đủ số tam giác đích"""
        dich=int(dich*DAY)
        for _ in range(9):
            if len(s.F)>=dich*.97:break
            E=s.crease(**kw);u,fe,c,h1,h2,cr,an=E;CN,_l=s.cornern(E);L=np.linalg.norm(s.P[u[:,0]]-s.P[u[:,1]],axis=1);w=L*(1+np.minimum(an,60)/60*(c==2))
            can=L>mind
            if mask is not None:can&=mask(s)[h1//3]
            nb=min(int((dich-len(s.F))/2)+1,can.sum(),len(u));w=np.where(can,w,-1);pick=np.argsort(-w)[:nb];pick=pick[w[pick]>0]
            if not len(pick):break
            pick=pick[w[pick]>w[pick[0]]*.36];sp=np.zeros(len(u),bool);sp[pick]=1
            a,b=u[:,0],u[:,1];m=(s.P[a]+s.P[b])/2;f=h1//3
            na=CN[f,np.argmax(s.F[f]==a[:,None],1)];nb_=CN[f,np.argmax(s.F[f]==b[:,None],1)]
            pr=(m-((m-s.P[a])*na).sum(1)[:,None]*na+m-((m-s.P[b])*nb_).sum(1)[:,None]*nb_)/2;q=m+(pr-m)*al
            # cạnh sắc: uốn theo đường gờ
            ce=np.where(cr)[0];deg=np.bincount(u[ce].ravel(),minlength=len(s.P));nbr={}
            for e in ce:
                for x,y in(u[e],u[e][::-1]):
                    if deg[x]==2:nbr.setdefault(x,[]).append(y)
            for e in ce[sp[ce]]:
                x,y=u[e];g=np.zeros(3);k=0
                for p0,p1 in((x,y),(y,x)):
                    if deg[p0]==2:
                        z=[t for t in nbr[p0] if t!=p1]
                        if z and (U(s.P[p1]-s.P[p0])*U(s.P[p0]-s.P[z[0]])).sum()>.45:g+=(s.P[p1]-s.P[z[0]])/2-(s.P[p1]-s.P[p0]);g=g;k+=1
                q[e]=m[e]
                for p0,p1 in((x,y),(y,x)):
                    if deg[p0]==2:
                        z=[t for t in nbr[p0] if t!=p1]
                        if z and (U(s.P[p1]-s.P[p0])*U(s.P[p0]-s.P[z[0]])).sum()>.45:q[e]+=(s.P[p0]-s.P[z[0]]*.5-s.P[p1]*.5)/8
            idx=np.full(len(u),-1);idx[sp]=len(s.P)+np.arange(sp.sum());s.P=np.vstack([s.P,q[sp]]);s.W=np.vstack([s.W,(s.W[a]+s.W[b])[sp]/2])
            s._tri(fe,idx)
        return s
    def _tri(s,fe,idx):
        F=s.F;M=idx[fe];nf=[];fm=[];ft=[]
        for i,(f,m) in enumerate(zip(F,M)):
            h=[x for x in range(3) if m[x]>=0];k=len(h);a,b,c=f
            if k==0:t=[(a,b,c)]
            elif k==3:t=[(a,m[0],m[2]),(m[0],b,m[1]),(m[2],m[1],c),(m[0],m[1],m[2])]
            elif k==1:
                x=h[0];p,q,r=f[x],f[(x+1)%3],f[(x+2)%3];t=[(p,m[x],r),(m[x],q,r)]
            else:
                x=[y for y in range(3) if m[y]<0][0];p,q,r=f[x],f[(x+1)%3],f[(x+2)%3];mq,mp=m[(x+1)%3],m[(x+2)%3]
                t=[(mq,r,mp)]+([(p,q,mq),(p,mq,mp)] if np.linalg.norm(s.P[p]-s.P[mq])<np.linalg.norm(s.P[q]-s.P[mp]) else [(p,q,mp),(q,mq,mp)])
            nf+=t;fm+=[s.FM[i]]*len(t);ft+=[s.FT[i]]*len(t)
        s.F=np.array(nf);s.FM=np.array(fm);s.FT=np.array(ft)
    def lap(s,cr=None,mask=None):
        u=s.edges()[0] if cr is None else cr[0];n=len(s.P)
        if cr is not None:
            lock=np.zeros(n,bool);lock[u[cr[5]].ravel()]=1
        else:lock=np.zeros(n,bool)
        G=coo_matrix((np.ones(len(u)*2),(np.r_[u[:,0],u[:,1]],np.r_[u[:,1],u[:,0]])),shape=(n,n)).tocsr();d=np.maximum(np.asarray(G.sum(1)).ravel(),1);return G,d,lock
    def min_(s,it=2,l=.45,mu=-.47,**kw):
        G,d,lock=s.lap(s.crease(**kw))
        for _ in range(it):
            for k in(l,mu):q=(G@s.P)/d[:,None]-s.P;q[lock]=0;s.P=s.P+k*q
    def loang(s,x,it=2):
        G,d,_=s.lap();x=np.asarray(x,float)
        for _ in range(it):x=.5*x+.5*(((G@x).T/d).T)
        return x
    def matv(s,*names):
        """phần của mỗi đỉnh thuộc vật liệu names"""
        i=[s.mats.index(n) for n in names];h=np.isin(s.FM,i).astype(float);a=np.zeros(len(s.P));b=np.zeros(len(s.P));np.add.at(a,s.F.ravel(),np.repeat(h,3));np.add.at(b,s.F.ravel(),1);return a/np.maximum(b,1)
    def vn(s):
        N=np.zeros_like(s.P);np.add.at(N,s.F.ravel(),np.repeat(np.cross(s.P[s.F[:,1]]-s.P[s.F[:,0]],s.P[s.F[:,2]]-s.P[s.F[:,0]]),3,0));return U(N)
    def ao(s,dist=.22,n=40):
        import bpy
        from mathutils.bvhtree import BVHTree
        from mathutils import Vector
        bv=BVHTree.FromPolygons(s.P.tolist(),s.F.tolist(),all_triangles=True);N=s.vn();D=s.size*dist;i=np.arange(n)+.5;z=1-i/n;ph=i*2.39996;loc=np.stack([np.sqrt(1-z*z)*np.cos(ph),np.sqrt(1-z*z)*np.sin(ph),z],1);w=z;r=np.empty(len(s.P))
        for k in range(len(s.P)):
            t=N[k];a=U(np.cross(t,[0,1,0] if abs(t[1])<.9 else [1,0,0]));b=np.cross(t,a);d=loc[:,0:1]*a+loc[:,1:2]*b+loc[:,2:3]*t;o=Vector(s.P[k]+t*s.size*.004);h=0
            for x,ww in zip(d,w):
                q=bv.ray_cast(o,Vector(x),D)
                if q[0] is not None:h+=ww*(1-q[3]/D)
            r[k]=1-h/w.sum()
        return r
    # ---- chi tiết gắn thêm
    def them(s,P,F,C,mat,bone,mesh=0,keep=1.,N=None,W=None):
        P=np.asarray(P,float);F=np.asarray(F,int);C=np.broadcast_to(np.asarray(C,float),(len(P),3)).copy()
        if W is None:
            W=np.zeros((len(P),len(s.bn)))
            if isinstance(bone,str):bone={bone:1}
            for k,v in bone.items():W[:,s.B[k]]=v
        if N is None:
            N=np.zeros_like(P);np.add.at(N,F.ravel(),np.repeat(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),3,0));N=U(N)
        s.X.append((P,F,N,C,W,s.mats.index(mat),mesh,keep))
    def mat_(s,c,r,nhin,len_,mat,bone,iris,mesh=0,ban=.62,con=.34,det=1,khe=0,trang='#f4efe4',vien=.10,ks=1.,glint=1,n=20):
        """mắt: cầu với vòng trắng/mống/viền/con ngươi dựng theo hướng nhìn"""
        n=int(n*1.4);z=U(nhin);x=U(np.cross(len_,z));y=np.cross(z,x);r=np.broadcast_to(np.asarray(r,float),(3,));P=[];C=[];F=[]
        ir=hexl(iris);rs=[(0,'p'),(con,'p'),(con,'i'),((con+ban)*.5,'I'),(ban-vien*.5,'d'),(ban+.012,'d'),(ban+.012,'w'),(1.15,'w'),(1.75,'w')]
        col={'p':hexl('#0b0b0d'),'i':ir*.55,'I':np.minimum(ir*1.35,1),'d':ir*.22,'w':hexl(trang)}
        for a,k in rs:
            for i in range(n):
                t=i/n*2*np.pi;sx=khe if (k=='p' and khe) else 1
                u=np.array([np.sin(a)*np.cos(t)*(sx if sx else 1),np.sin(a)*np.sin(t)*(1.18 if (k in'pi' and khe) else 1),np.cos(a)]);u=U(u);P.append(u);q_=col[k].copy()
                if k in'iI':q_=q_*(1.25-.65*sm(-.2,.6,np.sin(t)*np.sin(a)/max(ban,.1)))   # nửa trên tối, dưới sáng
                if k=='w':q_=q_*(1-.42*sm(.35,.95,u[1]))
                C.append(q_)
        for a in range(len(rs)-1):
            for i in range(n):
                q=(i+1)%n;A_,B_,D_,E_=a*n+i,a*n+q,(a+1)*n+i,(a+1)*n+q
                if a>0:F.append((A_,D_,B_))
                F.append((B_,D_,E_))
        P=np.array(P);Q=P*r;R=np.stack([x,y,z],1);s.them(Q@R.T+c_(c),F,np.array(C),mat,bone,mesh,.5,N=U(P/r)@R.T)
        if glint:
            for gx,gy,gr in((.30*ks,.36,.17),(-.30*ks,-.30,.075)):
                u=U([gx,gy,.95]);a=U(np.cross([0,1,0],u));b=np.cross(u,a);k=9;pp=[u*1.03]+[U(u+(a*np.cos(t)+b*np.sin(t))*gr)*1.02 for t in np.arange(k)/k*2*np.pi]
                pp=np.array(pp)*r;s.them(pp@R.T+c_(c),[(0,1+i,1+(i+1)%k) for i in range(k)],A(1,1,1),mat,bone,mesh,.5,N=np.repeat((R@u)[None],k+1,0))
    def mi(s,c,r,nhin,len_,mat,bone,mau,mesh=0,tren=.62,duoi=-.72,nghieng=0,day=1.07,n=16,ben=1,mep=None):
        """mí: vỏ cầu phủ trên y>tren (nghiêng) và dưới y<duoi, theo hệ mắt"""
        z=U(nhin);x=U(np.cross(len_,z));y=np.cross(z,x);r=np.broadcast_to(np.asarray(r,float),(3,))*day;R=np.stack([x,y,z],1);mau=np.asarray(mau,float)
        for dau,cao in((1,tren),(-1,-duoi)):
            if cao>=.98:continue
            P=[];C=[];F=[];m=7
            for i in range(n+1):
                t=i/n*np.pi;cx=np.cos(t);                          # cx: +1..-1 ngang mắt
                h=np.clip(cao+(nghieng*cx*ben if dau>0 else 0),-.95,.97);z0=np.sqrt(max(1-h*h,0))
                for k in range(m+1):
                    f=k/m;y_=h+(1-h)*f;rr=np.sqrt(max(1-y_*y_,0));P.append((cx*rr,dau*y_,np.sin(t)*rr));C.append(mau*(.62+.38*min(1,f*3)) if mep is None else mix(mep,mau,min(1,f*3)))
                P.append((cx*z0*.93,dau*h,np.sin(t)*z0*.93));C.append(mau*.35)
            w=m+2
            for i in range(n):
                for k in list(range(m))+[-1]:
                    a,b=(i*w+k,i*w+k+1) if k>=0 else (i*w+m+1,i*w);d,e=a+w,b+w;F+=[(a,b,d),(b,e,d)] if dau>0 else [(a,d,b),(b,d,e)]
            P=np.array(P);F=np.array(F);fc=P[F].mean(1);g_=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);fl=(g_*fc).sum(1)<0;F[fl]=F[fl][:,::-1];s.them((P*r)@R.T+c_(c),F,np.array(C),mat,bone,mesh)
    def long_(s,loc,huong,dai,rong,n,mau,mat,mesh=0,nang=.35,cach=0,cong=.25,dep=.45,doan=3,seed=1,N=None):
        """chùm lông: loc(P,N,W)->xác suất trên mặt; huong(P,N)->hướng mọc"""
        n=int(n*LONG);cach=cach/1.2 if cach else cach;doan+=1
        g=np.random.default_rng(seed);p=s.P[s.F].mean(1);nn=s.fn();w=s.W[s.F].mean(1);ar=np.linalg.norm(np.cross(s.P[s.F[:,1]]-s.P[s.F[:,0]],s.P[s.F[:,2]]-s.P[s.F[:,0]]),axis=1)
        pr=np.asarray(loc(p,nn,w),float)*ar
        if pr.sum()<=0:raise ValueError('không có chỗ mọc lông')
        fs=g.choice(len(pr),n*6,p=pr/pr.sum());bc=g.dirichlet((1,1,1),len(fs));q=(s.P[s.F[fs]]*bc[...,None]).sum(1);qw=(s.W[s.F[fs]]*bc[...,None]).sum(1);VN=s.vn();qn=U((VN[s.F[fs]]*bc[...,None]).sum(1));sel=[]
        for i in range(len(fs)):
            if len(sel)>=n:break
            if not cach or not sel or np.min(np.linalg.norm(q[sel]-q[i],axis=1))>cach:sel.append(i)
        PP=[];FF=[];CC=[];WW=[];NN=[];o=0
        for i in sel:
            b=q[i];nr=qn[i];h=np.asarray(huong(b[None],nr[None])[0],float);h=U(h-nr*(h@nr));L=dai(b) if callable(dai) else dai;L*=g.uniform(.75,1.2);R_=rong(b) if callable(rong) else rong;R_*=g.uniform(.85,1.15);t=np.cross(nr,h)
            c=np.asarray(mau(b[None],nr[None],qw[i][None]),float).reshape(-1,3);c0=c[0];c1=c[-1] if len(c)>1 else c0*1.25;j=g.uniform(.88,1.12)
            for k in range(doan+1):
                f=k/doan;cen=b-nr*R_*.25+h*L*f+nr*L*(nang*f-cong*f*f);wd=R_*(1-f)**.75*(1+.35*np.sin(f*np.pi))
                if k==doan:PP.append(cen);NN.append(U(nr+h*.4));CC.append(c1*j);WW.append(qw[i])
                else:
                    for d,e,m in((t,-.15,-.25),(-t,-.15,-.25),(nr,dep,1)):
                        PP.append(cen+d*wd*(1 if m<0 else dep));NN.append(U(nr*.75+d*(.55 if m<0 else .4)));CC.append(mix(c0*(.72 if k==0 else .95),c1,f)*j);WW.append(qw[i])
            for k in range(doan-1):
                a=o+k*3
                for x,y in((1,2),(2,0),(0,1)):FF+=[(a+x,a+y,a+3+x),(a+y,a+3+y,a+3+x)]
            a=o+(doan-1)*3
            for x,y in((1,2),(2,0),(0,1)):FF.append((a+x,a+y,a+3))
            o+=doan*3+1
        F=np.array(FF);P=np.array(PP);NN=np.array(NN);fnn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);fl=(fnn*NN[F].mean(1)).sum(1)<0
        F[fl]=F[fl][:,::-1]
        s.them(P,F,np.array(CC),mat,None,mesh,N=NN,W=np.array(WW));return len(sel)
    def mongm(s):
        """mặt của tấm mỏng một mặt: nhìn từ phía sau thấy được"""
        import bpy
        from mathutils import Vector
        bv=s.bvh();n=s.fn();p=s.P[s.F];o=np.zeros(len(s.F),bool)
        for i in range(len(s.F)):
            k=0
            for w in((1/3,1/3,1/3),(.6,.2,.2),(.2,.6,.2),(.2,.2,.6)):
                c=(p[i]*np.array(w)[:,None]).sum(0);h=bv.ray_cast(Vector(c-n[i]*s.size*2e-4),Vector(-n[i]))
                k+=(h[0] is None) or (np.dot(n[h[2]],-n[i])<0)
            o[i]=k>=3
        return o
    def haimat(s,m):
        """nhân đôi mặt đơn, lùi mặt sau rất nhẹ để không chồng màu"""
        N=s.vn();v,iv=np.unique(s.F[m],return_inverse=True);iv=iv.reshape(-1,3);b=len(s.P);s.P=np.vstack([s.P,s.P[v]-N[v]*s.size*4e-4]);s.W=np.vstack([s.W,s.W[v]]);s.F=np.vstack([s.F,(iv+b)[:,::-1]]);s.FM=np.concatenate([s.FM,s.FM[m]]);s.FT=np.concatenate([s.FT,s.FT[m]]);return v
    def bvh(s):
        import bpy
        from mathutils.bvhtree import BVHTree
        return BVHTree.FromPolygons(s.P.tolist(),s.F.tolist(),all_triangles=True)
    def net(s,pts,rong,mau,mat,mesh=0,noi=.003,m=14,tia=None):
        """nét vẽ bám mặt da (miệng, đường viền). pts gần bề mặt; trọng số lấy theo da"""
        from mathutils import Vector
        bv=s.bvh();pts=c_(pts);t=np.linspace(0,len(pts)-1,m);i=np.minimum(t.astype(int),len(pts)-2);f=(t-i)[:,None]
        g=lambda k:pts[np.clip(k,0,len(pts)-1)];q=.5*(2*g(i)+(g(i+1)-g(i-1))*f+(2*g(i-1)-5*g(i)+4*g(i+1)-g(i+2))*f*f+(3*g(i)-g(i-1)-3*g(i+1)+g(i+2))*f**3)
        h=[(lambda a:a if a and a[0] is not None else bv.find_nearest(Vector(x)))(bv.ray_cast(Vector(x-c_(tia)*s.size*.4),Vector(tia)) if tia is not None else None) for x in q];P=np.array([list(a[0]) for a in h]);NN=s.vn();N=np.array([U(NN[s.F[a[2]]].mean(0)) for a in h]);W=np.array([s.W[s.F[a[2]]].mean(0) for a in h])
        d=U(np.gradient(P,axis=0));b=np.cross(N,d);rw=np.array([rong*(.25+.75*np.sin(np.pi*min(max(x,0.04),.96))**.6) for x in np.linspace(0,1,m)])[:,None]
        L=P+b*rw+N*noi*s.size;Rr=P-b*rw+N*noi*s.size;Q=np.stack([L,Rr],1).reshape(-1,3);F=[]
        for k in range(m-1):a=2*k;F+=[(a,a+1,a+2),(a+1,a+3,a+2)]
        F=np.array(F);NQ=np.repeat(N,2,0);g_=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]);fl=(g_*NQ[F[:,0]]).sum(1)<0;F[fl]=F[fl][:,::-1]
        s.them(Q,F,mau,mat,None,mesh,N=NQ,W=np.repeat(W,2,0))
    def dem(s):return len(s.F)+sum(len(x[1]) for x in s.X)
    # ---- ghi file
    def ghi(s,path,C,goc=50,sac=None,gocsac=30,giu=None,phap=None,hai=None):
        """C: màu tuyến tính theo đỉnh (n,3) hoặc theo góc (f,3,3). giu: vật liệu không đổi màu theo biến thể"""
        C=np.asarray(C);p_=s.P[s.F];ar=np.linalg.norm(np.cross(p_[:,1]-p_[:,0],p_[:,2]-p_[:,0]),axis=1);ok=ar>(s.size*2e-5)**2
        if C.ndim==3:C=C[ok]
        s.keep(ok);giu=[n for n in s.mats if GIU.search(n) and not GIU0.search(n)] if giu is None else giu;j=json.loads(json.dumps(s.j));E=s.crease(goc=goc,sac=sac(s) if sac else None,gocsac=gocsac);CN,lab=s.cornern(E);CN=phap(s,CN) if phap else CN;C=np.asarray(C);Cc=C[s.F] if C.ndim==2 else C
        out=bytearray();bv=[];ac=[]
        def put(a,typ,ct,**k):
            while len(out)%4:out.append(0)
            b=a.tobytes();bv.append({'buffer':0,'byteOffset':len(out),'byteLength':len(b),**({'target':k.pop('target')} if 'target' in k else {})});out.extend(b);ac.append({'bufferView':len(bv)-1,'componentType':ct,'count':len(a),'type':typ,**k});return len(ac)-1
        mp={}
        def cp(i):
            if i not in mp:
                a=s.j['accessors'][i];d=np.ascontiguousarray(s.acc(i));mp[i]=put(d,a['type'],a['componentType'],**{k:v for k,v in a.items() if k in('min','max','normalized')})
            return mp[i]
        for sk in j['skins']:sk['inverseBindMatrices']=cp(sk['inverseBindMatrices'])
        for an in j.get('animations',[]):
            for q in an['samplers']:q['input']=cp(q['input']);q['output']=cp(q['output'])
        tong=0
        co=[{p['material'] for p in s.j['meshes'][s.j['nodes'][n_]['mesh']]['primitives']} for n_ in s.nodes];s.X=[(*x[:6],x[6] if x[5] in co[x[6]] else next(i for i,c_s in enumerate(co) if x[5] in c_s),x[7]) for x in s.X]
        for mi_,ni in enumerate(s.nodes):
            Mi=np.linalg.inv(s.wm[ni]);inv=np.argsort(s.jidx[mi_]);pos_in={g:l for l,g in enumerate(s.jidx[mi_])};prims=[]
            old=[p['material'] for p in s.j['meshes'][s.j['nodes'][ni]['mesh']]['primitives']]
            for m in old:
                f=(s.FT==mi_)&(s.FM==m);Fi=s.F[f];ks=.5 if s.mats[m] in giu else 1.;VP=[s.P[Fi.ravel()]];VN=[CN[f].reshape(-1,3)];VC=[Cc[f].reshape(-1,3)];VW=[s.W[Fi.ravel()]];VK=[np.full(len(Fi)*3,ks) if getattr(s,'phat',None) is None else np.where(s.phat[Fi.ravel()]>.02,.34*(1-s.phat[Fi.ravel()]),ks)];key=[np.c_[Fi.ravel(),lab[f].ravel()]];o=10**9
                for P,F,N,Cx,W,mm,me,kp in s.X:
                    if mm==m and me==mi_:VP.append(P[F.ravel()]);VN.append(N[F.ravel()]);VC.append(Cx[F.ravel()]);VW.append(W[F.ravel()]);VK.append(np.full(F.size,.02 if kp==.25 else kp));key.append(np.c_[F.ravel()+o,F.ravel()*0]);o+=len(P)
                P=np.vstack(VP);N=np.vstack(VN);N[np.linalg.norm(N,axis=1)<.5]=(0,1,0);c=np.vstack(VC);W=np.vstack(VW);k=np.concatenate(VK);key=np.vstack(key)
                if not len(P):continue
                q16=np.round(np.clip(np.c_[c,k],0,1)*65535).astype(np.uint16);full=np.c_[key,q16.astype(np.int64)];_,i0,iv=np.unique(full,axis=0,return_index=True,return_inverse=True);iv=iv.ravel()
                P,N,q16,W=P[i0],N[i0],q16[i0],W[i0];PL=(P@Mi[:3,:3].T+Mi[:3,3]).astype(np.float32);NL=U(N@np.linalg.inv(Mi[:3,:3])).astype(np.float32)
                Jt=np.argsort(-W,1)[:,:4];Wt=np.take_along_axis(W,Jt,1);Wt/=Wt.sum(1,keepdims=True);loc=np.vectorize(pos_in.get)(Jt).astype(np.uint8);loc[Wt<1e-5]=0;ww=np.round(Wt*65535).astype(int);ww[:,0]+=65535-ww.sum(1);tong+=len(iv)//3
                ind=iv.astype(np.uint16 if len(P)<65535 else np.uint32)
                prims.append({'attributes':{'POSITION':put(PL,'VEC3',5126,min=PL.min(0).tolist(),max=PL.max(0).tolist(),target=34962),'NORMAL':put(NL,'VEC3',5126,target=34962),'COLOR_0':put(q16,'VEC4',5123,normalized=True,target=34962),'JOINTS_0':put(loc,'VEC4',5121,target=34962),'WEIGHTS_0':put(ww.astype(np.uint16),'VEC4',5123,normalized=True,target=34962)},'indices':put(ind,'SCALAR',5123 if ind.dtype==np.uint16 else 5125,target=34963),'material':m,'mode':4})
            j['meshes'][j['nodes'][ni]['mesh']]['primitives']=prims
        for ni in s.cung:
            for p in j['meshes'][j['nodes'][ni]['mesh']]['primitives']:
                a=p['attributes'];P=s.acc(a['POSITION']).astype(float);I=s.acc(p['indices']).astype(int).reshape(-1,3);wm=s.wm[ni];Pw=P@wm[:3,:3].T+wm[:3,3];_,i0,iv=np.unique(np.round(P/np.ptp(P)*5e4).astype(int),axis=0,return_index=True,return_inverse=True);iv=iv.ravel();P,Pw,I=P[i0],Pw[i0],iv[I]
                N=np.zeros_like(P);np.add.at(N,I.ravel(),np.repeat(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),3,0));N=U(N);c=np.clip(s.mauc(Pw,N) if s.mauc else np.repeat(s.matc[p['material']][None],len(P),0),0,1);q16=np.round(np.c_[c,np.ones(len(c))]*65535).astype(np.uint16);P=P.astype(np.float32);tong+=len(I)
                p['attributes']={'POSITION':put(P,'VEC3',5126,min=P.min(0).tolist(),max=P.max(0).tolist(),target=34962),'NORMAL':put(N.astype(np.float32),'VEC3',5126,target=34962),'COLOR_0':put(q16,'VEC4',5123,normalized=True,target=34962)};p['indices']=put(I.ravel().astype(np.uint16),'SCALAR',5123,target=34963)
        for m in j['materials']:m['pbrMetallicRoughness']['baseColorFactor']=[1,1,1,1]
        j['accessors']=ac;j['bufferViews']=bv;j['asset'].setdefault('extras',{})['mauDinh']=1
        while len(out)%4:out.append(0)
        j['buffers']=[{'byteLength':len(out)}];js=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode();js+=b' '*(-len(js)%4);os.makedirs(os.path.dirname(path),exist_ok=True)
        open(path,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(out))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(out),0x4E4942)+bytes(out));print(os.path.basename(path),'tam giác',s.tri0,'->',tong,'| KB',os.path.getsize(path)//1024)
c_=lambda c:np.asarray(c,float)
