import re,base64,json,struct,numpy as np
def doc(f='/home/claude/mh/voi/goc.js'):
    s=open(f).read();m=re.search(r'[A-Za-z0-9+/=]{4000,}',s);d=base64.b64decode(m.group(0));n=struct.unpack('<I',d[:4])[0];h=json.loads(d[4:4+n]);o=4+n;V=h['V'];F=sum(h['F']);r={'hd':h,'dau':s[:m.start()],'cuoi':s[m.end():]}
    for k,t,c in[('mx','<i2',F*h['nb']*12),('p','<u2',V*3),('I','<u2',h['nI']),('L','<u2',h['nL']),('n','i1',V*3),('c','u1',V*4),('j','u1',V*4),('w','u1',V*4),('mt','u1',V)]:
        a=np.frombuffer(d,t,c,o);o+=a.nbytes;r[k]=a.copy()
    assert o==len(d);r['mx']=r['mx'].reshape(F,h['nb'],3,4)
    for k in'pncjw':r[k]=r[k].reshape(V,-1)
    lo,hi=np.array(h['lo']),np.array(h['hi']);r['P']=lo+r['p']/65535*(hi-lo);r['I']=r['I'].reshape(-1,3);r['L']=r['L'].reshape(-1,3);return r
