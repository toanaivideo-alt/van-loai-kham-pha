import sys;sys.path.insert(0,'/home/claude/mh/voi')
from dau import *
from doc import *
G=lambda *a:np.array(a,float)
def sdf(p0):
    p=p0.copy();p[...,2]=np.sqrt(p[...,2]**2+4e-5)
    d=ell(p,(.42,.93,0),(.34,.33,.285),.25);d=smin(d,ell(p,(.55,1.10,0),(.27,.22,.27),.3),.10)
    d=smin(d,ell(p,(.08,.83,0),(.33,.265,.245),.2),.12);d=smin(d,ell(p,(-.20,.83,0),(.235,.215,.21)),.10)
    d=smin(d,ell(p,(.715,.90,.115),(.115,.155,.125),.2),.05)                  # ngực
    d=smin(d,ell(p,(.60,1.00,.285),(.165,.205,.135),.1),.07)                 # vai
    for y,z in[(.80,.10),(.72,.095),(.645,.09)]:d=smin(d,ell(p,(.50+(.8-y)*-.6,y-.02,z),(.10,.045,.075)),.035)   # bụng
    d=smin(d,cap(p,(.30,1.05,.22),(.02,.88,.21),.09,.07),.08)                 # cơ lưng
    a=cap(p,(.61,.95,.335),(.52,.60,.365),.118,.088);a=smin(a,ell(p,(.625,.77,.355),(.07,.15,.085)),.04);a=smin(a,ell(p,(.505,.76,.365),(.06,.14,.075)),.04)
    a=smin(a,cap(p,(.52,.60,.365),(.655,.17,.335),.088,.062),.04);a=smin(a,ell(p,(.565,.46,.375),(.092,.165,.088),.25),.05)
    h=smin(ell(p,(.695,.10,.33),(.085,.068,.082)),cap(p,(.655,.17,.335),(.69,.10,.33),.062,.06),.04)
    for z in(.262,.305,.349,.392):
        f=np.minimum(cap(p,(.70,.115,z),(.772,.085,z),.030,.031),cap(p,(.772,.085,z),(.755,.027,z),.030,.025));h=smin(h,f,.014)
    h=smin(h,cap(p,(.665,.11,.265),(.715,.045,.235),.026,.021),.02);a=smin(a,h,.035);d=smin(d,a,.055)
    l=cap(p,(-.21,.80,.195),(-.13,.49,.245),.155,.105);l=smin(l,cap(p,(-.13,.49,.245),(-.42,.15,.235),.098,.062),.05);l=smin(l,ell(p,(-.26,.375,.25),(.10,.125,.08),.6),.05)
    b=smin(cap(p,(-.455,.075,.235),(-.24,.05,.25),.062,.046),ell(p,(-.42,.10,.235),(.065,.075,.058)),.03)
    for z,x in((.205,-.165),(.236,-.15),(.265,-.155),(.293,-.17)):b=smin(b,cap(p,(-.26,.05,z),(x,.028,z),.027,.022),.014)
    b=smin(b,cap(p,(-.33,.055,.20),(-.235,.03,.15),.028,.024),.02);l=smin(l,b,.035);d=smin(d,l,.07)
    n=cap(p,(.66,1.12,0),(.96,1.22,0),.205,.155);n=smin(n,cap(p,(.50,1.20,.15),(.95,1.31,.045),.11,.075),.08);d=smin(d,n,.09)
    s=ell(p,(1.06,1.275,0),(.150,.140,.120));s=smin(s,ell(p,(1.00,1.405,0),(.135,.085,.045),.35),.07)          # mào sọ
    s=smin(s,ell(p,(1.165,1.245,0),(.085,.11,.088)),.04);s=smin(s,ell(p,(1.225,1.175,0),(.088,.066,.080)),.035) # mõm
    s=smin(s,ell(p,(1.165,1.115,0),(.115,.060,.086),-.12),.03);s=smin(s,ell(p,(1.12,1.20,.088),(.075,.085,.035)),.04)
    s=smin(s,cap(p,(1.195,1.327,.0),(1.175,1.318,.088),.030,.027),.022)       # gờ mày
    s=smin(s,ell(p,(1.262,1.232,0),(.030,.040,.020),.4),.02);s=smin(s,ell(p,(1.292,1.207,.026),(.024,.021,.024)),.012)
    s=smax(s,-ell(p,(1.318,1.205,.024),(.020,.0095,.011),-.3),.006)            # lỗ mũi
    s=smax(s,-ell(p,(1.215,1.133,0),(.115,.0055,.085),.03),.007)               # miệng
    s=smax(s,-(np.linalg.norm(p-G(1.212,1.284,.050),axis=-1)-.021),.012)       # hốc mắt
    s=smin(s,np.abs(ell(p,(1.03,1.275,.128),(.034,.044,.020)))-.0035,.01)
    return smin(d,s,.055)
h=.0082;x=np.arange(-.60,1.36,h);y=np.arange(-.03,1.56,h);z=np.arange(-4*h,.50,h);D=np.empty((len(x),len(y),len(z)),np.float32)
for i in range(0,len(x),10):
    X,Y,Z=np.meshgrid(x[i:i+10],y,z,indexing='ij');D[i:i+10]=sdf(np.stack([X,Y,Z],-1))
D=np.concatenate([D[:,:,:4:-1][:,:,:-0 or None],D[:,:,4:]],2);z=np.r_[-z[:4:-1],z[4:]];assert np.allclose(np.diff(z),h,atol=1e-6),np.diff(z).max()
v,f,_,_=measure.marching_cubes(D,0,spacing=(h,)*3);v+=G(x[0],y[0],z[0])
import dau;dau.sdf=sdf
g=phap(v[f[:300,0]]);a=v[f[:300]];s=np.sign((np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0])*g).sum(1).mean());f=f if s>0 else f[:,::-1]
v,f=fs.simplify(v.astype(np.float32),f.astype(np.int32),target_count=44000,agg=2);v=v.astype(float)
for _ in range(2):v-=phap(v)*sdf(v)[:,None]*.9
n=phap(v);print('lưới',len(v),len(f))
m=doc('/home/claude/mh/vuon/goc.js');P=m['P'];b=m['hd']['bone'];mt=m['mt'];eye=mt==2;hd=m['hd'];nb=hd['nb']
# trọng số lấy từ điểm gần nhất trên thân cũ, làm mượt 12 láng giềng; tay chân chỉ nhận xương cùng bên
S=~eye;PS=P[S];JS=m['j'][S];WS=m['w'][S]/255.;W=np.zeros((len(PS),nb))
for k in range(4):np.add.at(W,(np.arange(len(PS)),JS[:,k]),WS[:,k])
ear=[i for i,q in enumerate(b) if q.startswith('Ear')];W[:,b.index('Head')]+=W[:,ear].sum(1);W[:,ear]=0
vq=v.copy();vq[:,2]=np.where(np.abs(v[:,2])>.12,np.sign(v[:,2])*(.12+(np.abs(v[:,2])-.12)*.62),v[:,2]);dd,ii=cKDTree(PS).query(vq,k=14);wk=1/(dd+.02)**2;wk/=wk.sum(1,keepdims=True);WV=(W[ii]*wk[...,None]).sum(1)
H=b.index('Head');k=sm(.93,1.06,v[:,0]+(v[:,1]-1.2)*.2);WV*=(1-k)[:,None];WV[:,H]+=k
# làm mượt theo lưới
import scipy.sparse as sp
e=np.r_[f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]];e=np.r_[e,e[:,::-1]];A=sp.csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(v),)*2);A.data[:]=1;A=sp.diags(1/np.maximum(1,np.asarray(A.sum(1)).ravel()))@A
for _ in range(14):WV=.5*WV+.5*(A@WV)
o=np.argsort(-WV,1)[:,:4];w=np.take_along_axis(WV,o,1);w/=w.sum(1,keepdims=True);wi=np.round(w*255).astype(int);wi[:,0]+=255-wi.sum(1)
ao=np.clip(np.minimum(sdf(v+n*.035)/.035,sdf(v+n*.10)/.10),0,1);ao=.5+.5*ao
bac=np.clip(sm(.75,.35,v[:,0])*sm(.86,1.0,v[:,1]+.25*np.maximum(0,-v[:,0]))*sm(.0,.5,n[:,1]),0,1)*.8
C=np.c_[180*np.sqrt(ao),255*np.sqrt(bac),0*ao,0*ao].astype(np.uint8);M=np.zeros(len(v),np.uint8)
mat=(v[:,0]>1.135)&(v[:,1]<1.335)&(np.abs(v[:,2])<.088)|(v[:,0]>1.0)&(v[:,0]<1.075)&(np.abs(v[:,2])>.131)&(v[:,1]>1.225)&(v[:,1]<1.33)|(v[:,1]<.13)&(v[:,0]>.6)|(v[:,1]<.085)&(v[:,0]<0)
mat|=(v[:,0]>.66)&(v[:,0]<.88)&(v[:,1]>.80)&(v[:,1]<.99)&(np.abs(v[:,2])<.19)&(n[:,0]>.45)
M[mat]=4;C[mat]=np.c_[60*np.sqrt(ao[mat]),56*np.sqrt(ao[mat]),58*np.sqrt(ao[mat]),0*ao[mat]].astype(np.uint8)
# mắt
Pe=P[eye].copy();ne=m['n'][eye]/127.
for sd in[1,-1]:
    q=Pe[:,2]*sd>0;c=(Pe[q].min(0)+Pe[q].max(0))/2;Pe[q]=(Pe[q]-c)*.78+G(1.213,1.284,sd*.050)
mp=-np.ones(len(P),int);mp[eye]=np.arange(eye.sum())+len(v);fe=m['I'];fe=mp[fe[eye[fe].all(1)]];le=m['L'];le=mp[le[eye[le].all(1)]]
P2=np.r_[v,Pe];N2=np.r_[n,ne];C2=np.r_[C,m['c'][eye]];J2=np.r_[o,m['j'][eye]].astype(np.uint8);W2=np.r_[wi,m['w'][eye]].astype(np.uint8);M2=np.r_[M,mt[eye]];F=np.r_[f,fe];L=np.r_[lod(v,f,7600),le]
h2=dict(hd);h2.update(V=len(P2),nI=F.size,nL=L.size);lo,hi=P2.min(0)-1e-4,P2.max(0)+1e-4;h2['lo'],h2['hi']=lo.tolist(),hi.tolist();h2['parts']=[{**p,'n':int((M2==k).sum())} for k,p in enumerate(hd['parts'])];h2['parts'][4]['c']=[.055,.048,.05]
js=json.dumps(h2,separators=(',',':'),ensure_ascii=False).encode();js+=b' '*((-(4+len(js)))%4)
X=struct.pack('<I',len(js))+js+m['mx'].astype('<i2').tobytes()+np.round((P2-lo)/(hi-lo)*65535).astype('<u2').tobytes()+F.astype('<u2').tobytes()+L.astype('<u2').tobytes()+np.round(N2/np.linalg.norm(N2,axis=1,keepdims=True)*127).astype('i1').tobytes()+C2.tobytes()+J2.tobytes()+W2.tobytes()+M2.tobytes()
open('/home/claude/game/site/mau/gTH_dot.js','w').write(m['dau']+base64.b64encode(X).decode()+m['cuoi']);print('xong',len(X),len(P2),len(F),len(L))
