import sys,json,struct
for f in sys.argv[1:]:
    d=open(f,'rb').read();n=struct.unpack('<I',d[12:16])[0];j=json.loads(d[20:20+n]);A=j['accessors']
    def h(c):return '#'+''.join('%02x'%round(255*(1.055*x**(1/2.4)-.055 if x>.0031 else 12.92*x)) for x in c[:3])
    M={}
    for q in j['nodes']:
        if 'mesh' in q:
            for p in j['meshes'][q['mesh']]['primitives']:
                m=j['materials'][p['material']];k=m['name']+('' if 'skin' in q else '(cứng)');M.setdefault(k,[h(m['pbrMetallicRoughness'].get('baseColorFactor',[1]*4)),0]);M[k][1]+=A[p['indices']]['count']//3
    print(f[8:-4],sum(v[1] for v in M.values()),' '.join(f'{k}{v[0]}:{v[1]}' for k,v in M.items()),'|xương',len(j['skins'][0]['joints']) if 'skins' in j else 0,'|dt',[a['name'].split('|')[-1] for a in j.get('animations',[])] if '/ca/' not in f and 'thu/' not in f else len(j.get('animations',[])))
