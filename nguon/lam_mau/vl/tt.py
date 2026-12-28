import sys,json,struct
for f in sys.argv[1:]:
    d=open(f,'rb').read();n=struct.unpack('<I',d[12:16])[0];j=json.loads(d[20:20+n]);A=j['accessors']
    tri=sum(A[p['indices']]['count']//3 for m in j['meshes'] for p in m['primitives'])
    print('==',f,len(d),'tam giác',tri,'ext',j.get('extensionsUsed'))
    for m in j['meshes']:print('  mesh',m['name'],[(j['materials'][p['material']]['name'],A[p['indices']]['count']//3,A[p['attributes']['POSITION']]['count'],list(p['attributes'])) for p in m['primitives']])
    print('  mat',[(m['name'],[round(x,3) for x in m.get('pbrMetallicRoughness',{}).get('baseColorFactor',[])],m.get('pbrMetallicRoughness',{}).get('baseColorTexture')) for m in j['materials']])
    print('  xương',[ (len(s['joints']),[j['nodes'][q]['name'] for q in s['joints']]) for s in j.get('skins',[])])
    print('  động tác',[(a['name'],len(a['channels'])) for a in j.get('animations',[])])
    print('  nút',[(q.get('name'),q.get('mesh'),q.get('skin'),q.get('scale'),q.get('rotation')) for q in j['nodes'] if 'mesh' in q],'ảnh',len(j.get('images',[])))
