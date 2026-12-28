# bộ chạy của nhân vật nam + động tác nhặt đồ đứng: dựng tư thế theo góc khớp, chân lấy nhịp từ người chạy thật
from clip import *
import json,base64,struct
rad=np.pi/180
def E(ax,d):return Ro.from_euler(ax,d,degrees=True).as_matrix()
def khung(S,V,F):
    '''ma trận quay đưa xương (chữ T) về hướng V, mặt gập khuỷu về F; V,F: (n,3)'''
    V=V/np.linalg.norm(V,axis=1,keepdims=True);F=F-(F*V).sum(1,keepdims=True)*V;F/=np.linalg.norm(F,axis=1,keepdims=True);z=-V if S=='L' else V;y=np.cross(z,F);return np.stack([F,y,z],-1)
def huong(S,goc,dang):
    '''goc: từ thẳng xuống, dương về trước; dang: dạng ra ngoài'''
    g,d=goc*rad,dang*rad*np.ones_like(goc);z=-1 if S=='L' else 1;return np.stack([np.sin(g)*np.cos(d),-np.cos(g)*np.cos(d),z*np.sin(d)],-1)
def tay(R,S,vai,dang,khuyu,vao,T):
    '''vai: góc cánh tay (0 thẳng xuống, + ra trước), khuyu: độ gập, vao: cẳng tay chụm vào giữa'''
    U=huong(S,vai,dang);W=huong(S,vai+khuyu,-np.ones_like(vai)*vao);U=np.einsum('nij,nj->ni',T,U);W=np.einsum('nij,nj->ni',T,W)
    nn=np.cross(U,W);R['UpperArm'+S]=khung(S,U,W);R['LowerArm'+S]=khung(S,W,np.cross(nn,W));R['Hand'+S]=R['LowerArm'+S].copy()
def pha(R,S):
    v=R['UpperLeg'+S]@np.array([0,-1.,0]);return np.arctan2(v[:,0],-v[:,1])/rad
def chay(ng,L,n,ngua,bien,khuyu,tb,xoay,dang,chanK,rong,goi=1.):
    R,p,d,bc=lam(ng,'di',None,None,L,n,noi=.22)
    f=pha(R,'L')-pha(R,'R');c=np.fft.rfft(f);ph=np.angle(c[1]);u=np.arange(n)/n*2*np.pi;s=np.cos(u+ph)     # +1: chân trái ở trước nhất
    # chân: sải rộng hơn, hai bàn chân tách nhau, bớt vặn
    for S,z in(('L',-1),('R',1)):
        for b,k in(('UpperLeg',chanK),('LowerLeg',goi),('Foot',1.)):
            q=Ro.from_matrix(R[b+S]).as_rotvec();q[:,2]*=k;q[:,0]*=.35;q[:,1]*=.45;R[b+S]=E('x',-z*rong*(1 if b!='Foot' else .3))@Ro.from_rotvec(q).as_matrix()
    nghi=np.sin(2*(u+ph))
    hong=np.array([E('y',-xoay*.55*x)for x in s]);R['Hips']=E('z',-ngua*.35)@hong
    for b,k,y in(('Abdomen',.6,-.15),('Torso',.85,.5),('Chest',1.,1.)):R[b]=np.stack([E('z',-ngua*k+.8*w)@E('y',xoay*y*x)for x,w in zip(s,nghi)])
    R['Neck']=np.stack([E('z',-ngua*.6)@E('y',xoay*.35*x)for x in s]);R['Head']=np.stack([E('z',-ngua*.18)@E('y',xoay*.08*x)for x in s])
    T=R['Chest']
    for S,z in(('L',-1),('R',1)):
        g=-s if S=='L' else s   # tay ngược chân cùng bên: tay trái ra trước khi chân trái ở sau
        g=np.sign(g)*np.abs(g)**.85;v=tb+bien*g;R['Shoulder'+S]=T@np.stack([E('y',(-z)*-9*x)@E('x',-z*4) for x in g]);tay(R,S,v,dang,khuyu+14*g,1+7*np.clip(g,0,1),T)
    p=p.copy();p[:,2]*=.25;return R,p,d,bc
def nhat(n=36,d=1.15):
    '''đứng, hơi chùng gối, tay phải với xuống trước, gom lại rồi cất vào túi hông'''
    u=np.arange(n)/n;K=np.array([0,.16,.34,.46,.66,.84,1.])
    from scipy.interpolate import PchipInterpolator as P
    def c(*v):return P(K,np.array(v,float))(u)
    ng=c(0,12,23,22,9,2,0);xo=c(0,8,17,14,-6,-4,0);chung=c(0,.45,1,.95,.4,.05,0)
    R={};z0=np.zeros(n)
    R['Hips']=np.stack([E('z',-a*.4)@E('y',b*.35)for a,b in zip(ng,xo)])
    for b,k,y in(('Abdomen',.7,.5),('Torso',.95,.85),('Chest',1.1,1.)):R[b]=np.stack([E('z',-a*k)@E('y',q*y)for a,q in zip(ng,xo)])
    dau=c(4,20,33,30,20,6,4);R['Neck']=np.stack([E('z',-a*.8)@E('y',b*.4)for a,b in zip(dau,xo)]);R['Head']=np.stack([E('z',-a)@E('y',b*.1-8*w)for a,b,w in zip(dau,xo,chung)])
    T=R['Chest'];TR=np.stack([E('z',-a*.35)@E('y',b)for a,b in zip(ng,xo)])
    R['ShoulderR']=T@np.stack([E('y',10*w)@E('x',6*w)for w in chung]);R['ShoulderL']=T
    tay(R,'R',c(4,24,31,26,-2,-24,4),c(9,6,2,3,16,20,9),c(18,16,8,30,100,74,18),c(-4,3,6,12,20,4,-4),TR)
    tay(R,'L',c(3,-4,-14,-10,6,6,3),c(9,15,20,18,12,10,9),c(18,34,46,42,30,22,18),c(-4,-2,0,0,2,-2,-4),TR)
    # chân: trái nửa bước lên trước, chùng gối; tính ngược từ vị trí bàn chân
    l1=l2=.5;hy=.985-.115*chung;hx=.05*chung
    for S,z,fx in(('L',-1,.17),('R',1,-.13)):
        dx=fx*np.ones(n)-hx;dy=-hy;D=np.minimum(np.hypot(dx,dy),.998);a=np.arctan2(dx,-dy);k=np.arccos(np.clip(D/(2*l1),-1,1));t=(a+k)/rad;g=(a-k)/rad
        R['UpperLeg'+S]=np.stack([E('y',-z*9)@E('x',-z*4)@E('z',x)for x in t]);R['LowerLeg'+S]=np.stack([E('y',-z*9)@E('x',-z*4)@E('z',x)for x in g]);R['Foot'+S]=np.stack([E('y',-z*10)]*n)
    p=np.stack([hx,hy,.015*chung],1);return R,p,d,0
def gop(ra='/home/claude/game/site/mau/ng_dong.js'):
    from dongtac import dong
    hd,O=dong(ghi=0);i=11
    R,p,d,_=nhat();hd['F'][i]=len(p);hd['dai'][i]=d;hd['nam'][i]=1.1;O[i]=(R,p)
    for t,a,nm in(('dinam',dict(ng='35_01',L=(.9,1.5),n=32,ngua=3,bien=23,khuyu=26,tb=2,xoay=5,dang=13,chanK=1.02,rong=2.5),2.6),
                  ('chaynam',dict(ng='09_05',L=(.55,.95),n=28,ngua=11,bien=43,khuyu=92,tb=-10,xoay=8,dang=17,chanK=1.06,rong=2.2),3.7),
                  ('rutnam',dict(ng='09_03',L=(.55,.95),n=28,ngua=17,bien=60,khuyu=96,tb=-8,xoay=11,dang=16,chanK=1.24,rong=2.,goi=1.08),3.9)):
        R,p,d,bc=chay(**a);hd['ten'].append(t);hd['F'].append(len(p));hd['dai'].append(round(d,4));hd['buoc'].append(round(bc,4));hd['nam'].append(nm);O.append((R,p))
    q=np.concatenate([np.stack([Ro.from_matrix(R[x]).as_quat() for x in XB],1) for R,p in O]);P=np.concatenate([p for R,p in O]);assert np.isfinite(q).all()
    h=json.dumps(hd,separators=(',',':')).encode();h+=b' '*((-len(h))%4);b=struct.pack('<I',len(h))+h+np.round(q*32000).astype('<i2').tobytes()+np.round(P*8000).astype('<i2').tobytes();open(ra,'w').write('/*\nng_dong\t'+base64.b64encode(b).decode()+'\n*/\n');print(len(b)//1024,'KB',hd['ten'],hd['buoc'])
if __name__=='__main__':gop()
