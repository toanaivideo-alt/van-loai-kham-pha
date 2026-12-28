# xưởng dựng người từ dữ liệu MakeHuman (CC0)
import gzip,json,struct,os,numpy as np,glob
from PIL import Image
A='/home/claude/mh/npm/x_ara3d-data/package/assets/';M='/home/claude/mh/mpfb2/src/mpfb/data/'
def pack(f):
    b=gzip.decompress(open(f,'rb').read());L=struct.unpack('<I',b[4:8])[0];h=json.loads(b[8:8+L]);o=8+L;r={}
    for a in h['arrays']:
        t=np.dtype({'Uint32Array':'<u4','Float32Array':'<f4','Uint8Array':'u1','Int16Array':'<i2','Uint16Array':'<u2'}[a['type']]);r[a['name']]=np.frombuffer(b,t,a['length'],o+a['offset'])
    return h['meta'],r
# lưới gốc
_V=[];_T=[];_F=[];_FT=[];_G=[];g=''
for l in open(M+'3dobjs/base.obj'):
    if l.startswith('v '):_V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('vt '):_T.append([float(x) for x in l.split()[1:3]])
    elif l.startswith('g '):g=l[2:].strip()
    elif l.startswith('f '):
        p=[q.split('/') for q in l.split()[1:]];_F.append([int(q[0])-1 for q in p]);_FT.append([int(q[1])-1 if len(q)>1 and q[1] else 0 for q in p]);_G.append(g)
V0=np.array(_V);T0=np.array(_T);G0=np.array(_G)
def nhom(n):return np.unique(np.concatenate([_F[i] for i in np.where(G0==n)[0]]))
BF=[i for i in range(len(_F)) if _G[i]=='body']
def target(n):
    f=M+'targets/'+n+'.target.gz';i=[];d=[]
    for l in gzip.open(f,'rt'):
        if l[0]=='#' or not l.strip():continue
        p=l.split();i.append(int(p[0]));d.append([float(x) for x in p[1:4]])
    return np.array(i,int),np.array(d).reshape(-1,3)
_tc={}
def ap(V,n,w):
    if abs(w)<1e-4:return
    if n not in _tc:_tc[n]=target(n)
    i,d=_tc[n];V[i]+=d*w
def than(nu=1,co=.5,can=.5,cao=0,deu=1,toc=(('caucasian',1),),tuoi='young',them=()):
    '''co: cơ 0..1, can: cân nặng 0..1, deu: tỉ lệ đẹp, toc: pha chủng người'''
    V=V0.copy();s='female' if nu else 'male'
    for r,w in toc:ap(V,f'macrodetails/{r}-{s}-{tuoi}',w)
    def ba(x):return [('min',max(0,1-2*x)),('average',1-abs(2*x-1)),('max',max(0,2*x-1))]
    for m,a in ba(co):
        for c,b in ba(can):
            if a*b>1e-3:
                ap(V,f'macrodetails/universal-{s}-{tuoi}-{m}muscle-{c}weight',a*b)
                if deu:
                    n=f'macrodetails/proportions/{s}-{tuoi}-{m}muscle-{c}weight-idealproportions'
                    if os.path.exists(M+'targets/'+n+'.target.gz'):ap(V,n,a*b*deu)
    for n,w in them:ap(V,n,w)
    return V
# khớp & trọng số
RIG=json.load(open(M+'rigs/standard/rig.game_engine.json'));RIG=RIG.get('bones',RIG);WG=json.load(open(M+'rigs/standard/weights.game_engine.json'))['weights']
def khop(V):
    r={}
    for b,q in RIG.items():
        h=q['head'];
        if h['strategy']=='CUBE':r[b]=V[nhom(h['cube_name'])].mean(0)
        elif h['strategy']=='VERTEX':r[b]=V[h['vertex_index']]
        else:r[b]=V[h['vertex_indices']].mean(0)
    return r
X='Hips Abdomen Torso Chest Neck Head'.split();MB={'pelvis':'Hips','spine_01':'Abdomen','spine_02':'Torso','spine_03':'Chest','neck_01':'Neck','head':'Head','Root':'Hips'}
for s,S in(('l','L'),('r','R')):
    for a,b in(('clavicle','Shoulder'),('upperarm','UpperArm'),('lowerarm','LowerArm'),('hand','Hand'),('thigh','UpperLeg'),('calf','LowerLeg'),('foot','Foot')):MB[f'{a}_{s}']=b+S;X.append(b+S)
    MB[f'ball_{s}']='Foot'+S
    for a,b in(('thumb','Thumb'),('index','Index'),('middle','Middle'),('ring','Ring'),('pinky','Pinky')):
        for k in(1,2,3):MB[f'{a}_0{k}_{s}']=f'{b}{k}{S}';X.append(f'{b}{k}{S}')
BI={b:i for i,b in enumerate(X)};NB=len(X)
W0=np.zeros((len(V0),NB))
for b,L in WG.items():
    for i,w in L:W0[i,BI[MB[b]]]+=w
W0/=np.maximum(W0.sum(1,keepdims=True),1e-9)
CHA={'Abdomen':'Hips','Torso':'Abdomen','Chest':'Torso','Neck':'Chest','Head':'Neck'}
for S in'LR':
    CHA.update({'Shoulder'+S:'Chest','UpperArm'+S:'Shoulder'+S,'LowerArm'+S:'UpperArm'+S,'Hand'+S:'LowerArm'+S,'UpperLeg'+S:'Hips','LowerLeg'+S:'UpperLeg'+S,'Foot'+S:'LowerLeg'+S})
    for f in'Thumb Index Middle Ring Pinky'.split():CHA[f+'1'+S]='Hand'+S;CHA[f+'2'+S]=f+'1'+S;CHA[f+'3'+S]=f+'2'+S
class Manh:
    '''một mảnh lưới: P đỉnh, F mặt (tam giác), T uv theo góc mặt, W trọng số, anh ảnh'''
    def __init__(s,P,Q,QT,uv,W,**k):s.P=np.asarray(P,float);s.Q=[list(q) for q in Q];s.QT=[list(q) for q in QT];s.uv=np.asarray(uv,float);s.W=np.asarray(W,float);s.anh=None;s.nor=None;s.rm=(.8,0,0,0);s.mau=None;s.toc=0;s.ten='';s.__dict__.update(k)
    def giu(s,m):
        '''giữ các mặt theo mặt nạ rồi bỏ đỉnh thừa'''
        s.Q=[q for q,k in zip(s.Q,m) if k];s.QT=[q for q,k in zip(s.QT,m) if k];u=np.unique(np.concatenate(s.Q)) if s.Q else np.zeros(0,int);mp=np.full(len(s.P),-1);mp[u]=np.arange(len(u));s.P=s.P[u];s.W=s.W[u];s.Q=[[int(mp[i]) for i in q] for q in s.Q]
        for k in('CV','goc'):
            if getattr(s,k,None) is not None:setattr(s,k,getattr(s,k)[u])
        return s
    def tam(s):
        F=[];T=[];f=[]
        for k,(q,t) in enumerate(zip(s.Q,s.QT)):
            if len(q)==4 and q[3]==q[2]:q=q[:3];t=t[:3]
            F.append(q[:3]);T.append(t[:3]);f.append(k)
            if len(q)==4:F.append([q[0],q[2],q[3]]);T.append([t[0],t[2],t[3]]);f.append(k)
        return np.array(F),np.array(T),np.array(f)
    def vn(s):
        F,_,_=s.tam();n=np.cross(s.P[F[:,1]]-s.P[F[:,0]],s.P[F[:,2]]-s.P[F[:,0]]);N=np.zeros_like(s.P)
        for k in range(3):np.add.at(N,F[:,k],n)
        return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
    def chia(s,muot=1.):
        '''chia nhỏ kiểu Catmull-Clark một lần (giữ mép hở)'''
        Q=[q[:3] if len(q)==4 and q[3]==q[2] else q for q in s.Q];QT=[t[:len(q)] for q,t in zip(Q,s.QT)];n=len(s.P);E={};fp=[];fw=[]
        for q in Q:fp.append(s.P[q].mean(0));fw.append(s.W[q].mean(0))
        fp=np.array(fp);fw=np.array(fw)
        for k,q in enumerate(Q):
            for i in range(len(q)):a,b=q[i],q[(i+1)%len(q)];E.setdefault((min(a,b),max(a,b)),[]).append(k)
        ek=list(E);ei={e:i for i,e in enumerate(ek)};ea=np.array(ek);mid=(s.P[ea[:,0]]+s.P[ea[:,1]])/2;ew=(s.W[ea[:,0]]+s.W[ea[:,1]])/2;bien=np.array([len(E[e])!=2 for e in ek]);ep=mid.copy();f2=np.array([[E[e][0],E[e][-1]] for e in ek]);ep[~bien]=(mid[~bien]*2+fp[f2[~bien,0]]+fp[f2[~bien,1]])/4*1
        # đỉnh cũ
        val=np.zeros(n);Rm=np.zeros((n,3));Fm=np.zeros((n,3));fc=np.zeros(n);bm=np.zeros((n,3));bc=np.zeros(n)
        for a in(0,1):np.add.at(val,ea[:,a],1);np.add.at(Rm,ea[:,a],mid)
        for a in(0,1):np.add.at(bm,ea[bien,a],mid[bien]);np.add.at(bc,ea[bien,a],1)
        for k,q in enumerate(Q):
            for i in q:Fm[i]+=fp[k];fc[i]+=1
        nn=np.maximum(val,1)[:,None];v=(Fm/np.maximum(fc,1)[:,None]+2*Rm/nn+(nn-3)*s.P)/nn;b=bc>0;v[b]=np.where((bc[b]==2)[:,None],(bm[b]/np.maximum(bc[b],1)[:,None]+s.P[b])/2,s.P[b]);v=s.P+(v-s.P)*muot
        # uv
        uv=list(map(tuple,s.uv));ut={};NQ=[];NT=[];U=[tuple(x) for x in s.uv]
        def them(p):
            if p not in ut:ut[p]=len(U);U.append(p)
            return ut[p]
        for k,(q,t) in enumerate(zip(Q,QT)):
            m=len(q);c=them(tuple(np.mean([s.uv[i] for i in t],0)));e=[them(tuple((s.uv[t[i]]+s.uv[t[(i+1)%m]])/2)) for i in range(m)];eq=[n+len(Q)+ei[(min(q[i],q[(i+1)%m]),max(q[i],q[(i+1)%m]))] for i in range(m)]
            for i in range(m):NQ.append([q[i],eq[i],n+k,eq[i-1]]);NT.append([t[i],e[i],c,e[i-1]])
        s.P=np.r_[v,fp,ep];s.W=np.r_[s.W,fw,ew];s.Q=NQ;s.QT=NT;s.uv=np.array(U);return s
def proxy(f,V,no=0,dai=1.):
    '''ướm một món đồ/tóc lên thân V'''
    h,r=pack(A+'proxies/'+f+'.pack');R=r['refs'].reshape(-1,3).astype(int);w=r['weights'].reshape(-1,3);o=r['offsets'].reshape(-1,3).copy();sc=np.array([1. if q is None else abs(V[q[0]][k]-V[q[1]][k])/q[2] for k,q in enumerate(h['scale'])]) if h.get('scale') else 1
    P=(V[R]*w[...,None]).sum(1)+o*sc;W=(W0[R]*np.clip(w,0,None)[...,None]).sum(1)
    # các đỉnh bám vào điểm phụ không có trọng số: lấy theo đỉnh gần nhất trên thân
    z=W.sum(1)<1e-6
    if z.any():
        from scipy.spatial import cKDTree
        b=np.unique(np.concatenate([_F[i] for i in BF]));W[z]=W0[b[cKDTree(V[b]).query(P[z])[1]]]
    W/=np.maximum(W.sum(1,keepdims=True),1e-9);Q=[];T=[];i=0
    for n in map(int,r['faceSizes']):Q.append(list(map(int,r['faceVerts'][i:i+n])));T.append(list(map(int,r['faceUVs'][i:i+n])));i+=n
    mt=h['material'] if 'material' in h else {};m=Manh(P,Q,T,r['uvs'].reshape(-1,2),W,ten=f);m.anh=A+'textures/'+mt['diffuse'] if mt.get('diffuse') else None;m.nor=A+'textures/'+mt['normal'] if mt.get('normal') else None;m.xoa=r['deleteVerts'].astype(int);m.meta=h
    if no:m.P+=m.vn()*no
    return m
def da(V,xoa=()):
    '''lưới da, bỏ phần nằm dưới quần áo'''
    x=np.zeros(len(V),bool);x[np.asarray(list(xoa),int)]=1;Q=[_F[i] for i in BF];T=[_FT[i] for i in BF];m=Manh(V.copy(),Q,T,T0,W0.copy(),ten='da',rm=(.52,0,1,0));m.goc=np.arange(len(V));m.giu([not x[q].all() for q in Q]);return m
