# cắt vòng lặp từ động tác quay người thật
from bvh import *
import json,sys
XB='Hips Abdomen Torso Chest Neck Head'.split()+[a+s for s in'LR' for a in('Shoulder','UpperArm','LowerArm','Hand','UpperLeg','LowerLeg','Foot')]
def ngang(o,h):
    '''gỡ hướng đi về +x: quay ngược góc mặt hông trung bình trượt'''
    f=o['Hips'][:,:,0];a=np.unwrap(np.arctan2(-f[:,2],f[:,0]));return a
def yaw(a):c,s=np.cos(a),np.sin(a);z=np.zeros_like(a);u=np.ones_like(a);return np.stack([np.stack([c,z,s],-1),np.stack([z,u,z],-1),np.stack([-s,z,c],-1)],-2)
def lam(ten,kieu='di',a=None,b=None,L=(.7,1.4),n=32,noi=.22,giu=0,dich=1):
    '''kieu di: tự tìm một chu kỳ dài L giây; mot: lấy đoạn a..b giây'''
    o,h,hp,fc,dt=lay(ten);N=len(h);o={k:v[1:] for k,v in o.items()};h=h[1:];hp=hp[1:];N-=1;t0=int((a or .05)/dt);t1=min(N-1,int((b or (N-1)*dt)/dt));Rq={k:Ro.from_matrix(v) for k,v in o.items()}
    if kieu=='di':
        q=np.stack([Rq[k].as_quat() for k in('UpperLegL','UpperLegR','LowerLegL','LowerLegR','UpperArmL','UpperArmR','LowerArmL','LowerArmR','Torso')],1);an=ngang(o,h);Y=Ro.from_matrix(yaw(-an));q=np.stack([(Y*Rq[k]).as_quat() for k in('UpperLegL','UpperLegR','LowerLegL','LowerLegR','UpperArmL','UpperArmR','LowerArmL','LowerArmR','Torso')],1)
        best=(9e9,0,0);l0,l1=int(L[0]/dt),int(L[1]/dt);k=max(1,int(.04/dt))
        for s in range(t0+k,t1-l0-k,2):
            for l in range(l0,min(l1,t1-s-k),2):
                d=0
                for e in(-k,0,k):d+=(1-np.abs((q[s+e]*q[s+l+e]).sum(-1))).sum()
                # hai bước hoàn chỉnh: hông trái và phải lệch pha
                if d<best[0]:best=(d,s,l)
        d,s,l=best;t0,t1=s,s+l
    l=t1-t0;m=int(l*noi);ix=np.arange(n)/n*l+t0;i0=np.floor(ix).astype(int);u=ix-i0
    from scipy.spatial.transform import Slerp
    T=np.arange(N);an=ngang(o,h);am=np.interp(T,[t0,t1],[an[t0:t0+3].mean(),an[t1-2:t1+1].mean()]) if kieu!='di' else np.interp(T,[t0,t1],[np.mean(an[t0:t1]),np.mean(an[t0:t1])])
    dhp=hp[t1]-hp[t0];he=np.arctan2(-dhp[2],dhp[0]) if kieu=='di' else None
    if kieu=='di':am=np.full(N,he)
    Y=Ro.from_matrix(yaw(-am));Q={k:Slerp(T,Y*v) for k,v in Rq.items()};P=Y.apply(hp-hp[t0]);P[:,1]=hp[:,1];v=(P[t1]-P[t0])/l;
    if dich:P=P-np.outer(T-t0,[v[0],0,v[2]])
    p=lambda x:np.stack([np.interp(x,T,P[:,k]) for k in range(3)],1);R={k:Q[k](ix).as_matrix() for k in XB};pp=p(ix)
    if m and (kieu=='di' or giu):   # trộn đuôi với đoạn trước điểm đầu cho liền vòng
        w=np.clip((ix-(t1-m))/m,0,1);w=w*w*(3-2*w);iy=np.clip(ix-l,0,N-1)
        for k in XB:
            A=Q[k](ix);B=Q[k](iy);R[k]=(A*Ro.from_rotvec((A.inv()*B).as_rotvec()*w[:,None])).as_matrix()
        pp=pp*(1-w[:,None])+p(iy)*w[:,None]
    pp[:,[0,2]]-=pp[:,[0,2]].mean(0);print(ten,kieu,'đoạn',round(t0*dt,2),round(t1*dt,2),'dài',round(l*dt,2),'s; bước',round(float(np.hypot(v[0],v[2])*l),3),'khớp',round(best[0],4) if kieu=='di' else '')
    return R,pp,l*dt,float(np.hypot(v[0],v[2])*l)
if __name__=='__main__':
    for t in('35_01','07_01','08_01','137_24','16_15'):lam(t,L=(.9,1.5))
    for t in('35_17','35_18','16_35','09_01','09_03','16_55'):lam(t,L=(.55,.95))
    lam('136_09',L=(1.,2.2),b=6);lam('126_03',L=(1.2,3.2),a=3,b=14);lam('125_01',L=(1.2,3.2),a=6,b=18)
