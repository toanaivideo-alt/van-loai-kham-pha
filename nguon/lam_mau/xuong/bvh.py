import numpy as np
from scipy.spatial.transform import Rotation as Ro
D='/home/claude/mh/cmu-mocap/data/'
def doc(ten):
    a=ten.split('_')[0].zfill(3);L=open(f'{D}{a}/{ten}.bvh').read().split('\n');J=[];st=[];i=0
    while not L[i].startswith('MOTION'):
        p=L[i].split()
        if p and p[0] in('ROOT','JOINT'):J.append(dict(n=p[1],p=st[-1] if st else -1,k=0));st.append(len(J)-1)
        elif p and p[0]=='End':st.append(-9)
        elif p and p[0]=='OFFSET' and st[-1]!=-9:J[st[-1]]['o']=np.array(p[1:4],float)
        elif p and p[0]=='CHANNELS':J[st[-1]]['c']=p[2:]
        elif p and p[0]=='}':st.pop()
        i+=1
    n=int(L[i+1].split()[1]);dt=float(L[i+2].split()[2]);M=np.array([l.split() for l in L[i+3:i+3+n]],float);R={};P={};o=0
    for j in J:
        c=j['c'];d=M[:,o:o+len(c)];o+=len(c);r=[k for k in range(len(c)) if 'rot' in c[k]];ax=''.join(c[k][0] for k in r);q=Ro.from_euler(ax,d[:,r],degrees=True);t=d[:,[k for k in range(len(c)) if 'pos' in c[k]]] if len(c)==6 else None
        if j['p']<0:R[j['n']]=q;P[j['n']]=t
        else:pn=J[j['p']]['n'];R[j['n']]=R[pn]*q;P[j['n']]=P[pn]+R[pn].apply(j['o'])
    return R,P,dt
C=np.array([[0,0,1.],[0,1,0],[-1,0,0]])
BD={'Hips':'Hips','Abdomen':'LowerBack','Torso':'Spine','Chest':'Spine1','Neck':'Neck1','Head':'Head'}
for S,s in(('L','Left'),('R','Right')):BD.update({'Shoulder'+S:s+'Shoulder','UpperArm'+S:s+'Arm','LowerArm'+S:s+'ForeArm','Hand'+S:s+'Hand','UpperLeg'+S:s+'UpLeg','LowerLeg'+S:s+'Leg','Foot'+S:s+'Foot'})
CH={'UpperArm':'ForeArm','LowerArm':'Hand','UpperLeg':'Leg','LowerLeg':'Foot'}
def ngan(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def lay(ten):
    '''động tác thô: quay của từng xương trong hệ trò chơi so với dáng chữ T, vị trí hông (đơn vị: dài chân = 1), dt'''
    R,P,dt=doc(ten);o={};Ci=C.T
    for x,j in BD.items():
        g=R[j].as_matrix();d=np.eye(3)
        k=x[:-1] if x[-1] in'LR' else x
        if k in CH:
            s='Left' if x[-1]=='L' else 'Right';a=C@(P[s+CH[k]][0]-P[j][0]);id_=np.array([0,0,-1.]) if x[-1]=='L' and 'Arm' in k else np.array([0,0,1.]) if 'Arm' in k else np.array([0,-1.,0]);d=ngan(id_,a)
        o[x]=C@(g@g[0].T)@Ci@d
    for S in'LR':o['Hand'+S]=C@(R[BD['Hand'+S]].as_matrix()@R[BD['Hand'+S]].as_matrix()[0].T)@Ci
    # bàn chân phẳng lúc trụ: sửa sai số tư thế gốc của từng người quay
    for S,j,t in(('L','LeftFoot','LeftToeBase'),('R','RightFoot','RightToeBase')):
        q=P[j];v=np.linalg.norm(np.gradient(q,axis=0),axis=1)/dt;y=q[:,1];k=(v<np.percentile(v[1:],35)+1e-6)&(y<np.percentile(y[1:],45));k[0]=0
        if k.sum()>5:
            u=(np.swapaxes(o['Foot'+S][k],1,2)@np.array([0,1.,0])).mean(0);u[2]=0;o['Foot'+S]=o['Foot'+S]@ngan(np.array([0,1.,0]),u)
    lg=np.linalg.norm(P['LeftLeg'][0]-P['LeftUpLeg'][0])+np.linalg.norm(P['LeftFoot'][0]-P['LeftLeg'][0]);hp=(P['LeftUpLeg']+P['RightUpLeg'])/2;return o,(P['Hips']@C.T)/lg,(hp@C.T)/lg,((P['LeftFoot']@C.T)/lg,(P['RightFoot']@C.T)/lg),dt
