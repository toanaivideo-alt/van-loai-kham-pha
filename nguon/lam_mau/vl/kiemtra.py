import sys,json,struct,numpy as np
from dep import Mau
GH={'nu':32000,'nam':32000,'thu':22000,'khunglong':22000,'ca':10000,'khac':10000}
def kt(p):
    a=Mau('goc/glb/'+p);b=Mau('moi/glb/'+p);A,B=a.j,b.j;loi=[]
    if A['nodes']!=B['nodes']:loi.append('nút/xương khác')
    if [m['name'] for m in A['materials']]!=[m['name'] for m in B['materials']]:loi.append('tên vật liệu khác')
    if [s['joints'] for s in A['skins']]!=[s['joints'] for s in B['skins']]:loi.append('khớp khác')
    for s,t in zip(A['skins'],B['skins']):
        if not np.array_equal(a.acc(s['inverseBindMatrices']),b.acc(t['inverseBindMatrices'])):loi.append('tư thế gốc khác')
    x,y=A.get('animations',[]),B.get('animations',[])
    if [(q['name'],q['channels']) for q in x]!=[(q['name'],q['channels']) for q in y]:loi.append('động tác khác')
    for q,r in zip(x,y):
        for s,t in zip(q['samplers'],r['samplers']):
            if not(np.array_equal(a.acc(s['input']),b.acc(t['input'])) and np.array_equal(a.acc(s['output']),b.acc(t['output']))):loi.append('dữ liệu động tác khác '+q['name']);break
    import os;kb=os.path.getsize('moi/glb/'+p)/1e6;tri=len(b.F);vt=set()
    for m in B['meshes']:
        for pr in m['primitives']:
            vt.add(pr['material']);P_=b.acc(pr['attributes']['POSITION']);w=np.ones(1) if 'WEIGHTS_0' not in pr['attributes'] else b.acc(pr['attributes']['WEIGHTS_0']).astype(float).sum(1)/65535
            if not np.isfinite(P_).all() or abs(w-1).max()>1e-3:loi.append('trọng số/đỉnh hỏng')
    va={pr['material'] for m in A['meshes'] for pr in m['primitives']}
    if va-vt:loi.append('vật liệu không còn mặt nào: '+','.join(B['materials'][i]['name'] for i in va-vt))
    if tri>GH[p.split('/')[0]]:loi.append(f'quá tam giác {tri}')
    if kb>1.5:loi.append('quá 1,5MB')
    s0=np.ptp(a.P,axis=0);s1=np.ptp(b.P,axis=0);print(p,'tam giác',a.tri0,'->',tri,f'{kb:.2f}MB','động tác',len(y),'khung lệch %',((s1/s0-1)*100).round(1),'ĐẠT' if not loi else loi)
for p in sys.argv[1:]:kt(p)
