# gói 12 động tác quay người thật thành tệp dùng chung
from clip import *
import base64,struct
sys.path.insert(0,'/home/claude/mh/xuong')
def tu_cu(ci,n):
    import xuat
    c=xuat.cu(1);h=c['h'];o=sum(h['F'][:ci]);F=h['F'][ci];ix=np.arange(n)/n*F;a=np.floor(ix).astype(int)%F;b=(a+1)%F;u=ix-np.floor(ix);R={}
    for k in XB:
        q=Ro.from_matrix(c['R'][o:o+F,xuat.BI[k]]);A=q[a];B=q[b];R[k]=(A*Ro.from_rotvec((A.inv()*B).as_rotvec()*u[:,None])).as_matrix()
    p=c['pw'][o:o+F,xuat.BI['Hips']]-[0,0,0];lg=c['piv'][xuat.BI['UpperLegL']][1]-c['piv'][xuat.BI['FootL']][1];p=(p[a]*(1-u[:,None])+p[b]*u[:,None])/lg;p[:,[0,2]]-=p[:,[0,2]].mean(0);return R,p,h['dai'][ci],0
# tên, nguồn, kiểu, đoạn, độ dài chu kỳ, số khung, mức nắm tay, tốc độ phát
DS=[('dung','40_10','mot',37.2,44.2,None,64,1.,1.),('di','35_01','di',None,None,(.9,1.5),32,1.,1.),('chay','35_18','di',None,None,(.55,.95),26,1.9,1.),('nuocrut','09_03','di',None,None,(.55,.95),24,2.1,1.),('nhay','49_04','mot',1.22,1.99,None,24,1.2,1.),('khom','136_09','di',None,6,(1.,2.2),34,1.1,1.),('khomdung','136_09','mot',2.2,4.4,None,24,1.,.6),('quet','137_41','mot',33.9,39.9,None,64,1.,1.),('boi',8,'cu',0,0,None,40,.15,1.),('boidung',9,'cu',0,0,None,28,.3,1.),('nhaymua','77_21','mot',2,9,None,64,1.,1.),('nhat','111_17','mot',.8,3.8,None,34,.9,1.)]
def dong(ra='/home/claude/game/site/mau/ng_dong.js',ghi=1):
    O=[];hd=dict(xuong=XB,ten=[],F=[],dai=[],buoc=[],nam=[])
    for t,ng,k,a,b,L,n,nm,v in DS:
        if k=='cu':R,p,d,bc=tu_cu(ng,n)
        else:R,p,d,bc=lam(ng,k,a,b,L or (1,2),n,giu=k=='mot' and t not in('nhay','nhat'),noi=.22 if k=='di' else .30,dich=t not in('nhat',))
        if t=='nuocrut':     # sải chân dài, người đổ về trước
            for S in'LR':
                R['UpperLeg'+S]=Ro.from_rotvec(Ro.from_matrix(R['UpperLeg'+S]).as_rotvec()*np.array([1,1,1.24])).as_matrix();R['UpperArm'+S]=np.einsum('ij,njk->nik',Ro.from_euler('z',0).as_matrix(),R['UpperArm'+S])
            for x in('Abdomen','Torso','Chest','Neck'):R[x]=np.einsum('ij,njk->nik',Ro.from_euler('z',-.13).as_matrix(),R[x])
            for S in'LR':
                for a_ in('Shoulder','UpperArm','LowerArm','Hand'):R[a_+S]=np.einsum('ij,njk->nik',Ro.from_euler('z',-.10).as_matrix(),R[a_+S])
            p[:,1]-=.02
        if t=='nhay':p[:,1]=1.13
        if t=='khomdung':     # dáng khom lấy trung bình của bước khom, chỉ thở nhẹ
            Rk,pk=O[5];u=np.arange(n)/n*2*np.pi
            for x in XB:
                m=Ro.from_matrix(Rk[x]).mean();R[x]=np.repeat(m.as_matrix()[None],n,0)
                if x in('Torso','Chest'):R[x]=np.einsum('nij,njk->nik',Ro.from_rotvec(np.outer(.018*np.sin(u),[0,0,1.])).as_matrix(),R[x])
            p=np.repeat(pk.mean(0)[None],n,0);p[:,1]+=.006*np.sin(u)-.02;d=3.2
        hd['ten'].append(t);hd['F'].append(n);hd['dai'].append(round(d/v,4));hd['buoc'].append(round(bc,4) if k=='di' and t!='boi' else 0);hd['nam'].append(nm);O.append((R,p))
    if ghi:
        q=np.concatenate([np.stack([Ro.from_matrix(R[x]).as_quat() for x in XB],1) for R,p in O]);P=np.concatenate([p for R,p in O]);h=json.dumps(hd,separators=(',',':')).encode();h+=b' '*((-len(h))%4);d=struct.pack('<I',len(h))+h+np.round(q*32000).astype('<i2').tobytes()+np.round(P*8000).astype('<i2').tobytes();open(ra,'w').write('/*\nng_dong\t'+base64.b64encode(d).decode()+'\n*/\n');print(len(d)//1024,'KB',sum(hd['F']))
    return hd,O
if __name__=='__main__':dong()
