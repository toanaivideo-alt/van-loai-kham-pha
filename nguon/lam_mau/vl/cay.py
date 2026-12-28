# cây, đá: chia mịn và làm tròn tán lá, giữ hình bao và tên vật liệu; bản gốc làm bản nhẹ cho cây ở xa
import bpy,bmesh,sys,glob,os,math
from mathutils import Vector,noise
CF={'BirchTree_1':1,'CommonTree_1':1,'CommonTree_3':1,'PineTree_1':1,'Willow_1':1,'Bush_1':2,'BushBerries_1':1,'Rock_3':2,'Rock_Moss_4':2,'TreeStump_Moss':1,'WoodLog_Moss':1,'Flowers':1,'Plant_3':1,'Lilypad':1}
for k,lv in CF.items():
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'goc/glb/cay/{k}.glb');obs=[o for o in bpy.data.objects if o.type=='MESH'];t0=t1=0
    for o in obs:
        me=o.data;t0+=sum(len(p.vertices)-2 for p in me.polygons);bm=bmesh.new();bm.from_mesh(me);S=max(o.dimensions)/max(1e-9,max(abs(s) for s in o.matrix_world.to_scale()));bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=S*1e-4)
        cr=bm.edges.layers.float.get('crease_edge') or bm.edges.layers.float.new('crease_edge')
        la=[f for f in bm.faces if any(w in me.materials[f.material_index].name for w in('Green','Rock','Grey','Moss','Snow','Leaf','White','Berry')) ] if me.materials else list(bm.faces);da='Rock' in k;print(k,[m.name for m in me.materials],len(bm.faces),len(la)) 
        hard=[e for e in bm.edges if e.is_boundary or len(e.link_faces)!=2 or e.link_faces[0].material_index!=e.link_faces[1].material_index]
        for e in hard:e[cr]=.6
        if da:
            for e in bm.edges:e[cr]=max(e[cr],.45 if e.calc_face_angle(0)>.5 else 0)
        bm.to_mesh(me);bm.free();m=o.modifiers.new('s','SUBSURF');m.levels=m.render_levels=lv;bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.modifier_apply(modifier='s')
        am=.018*S if da else .010*S if k not in('Flowers','Plant_3','Lilypad') else 0
        if am:
            me.calc_loop_triangles();N=[v.normal.copy() for v in me.vertices];gi=set(i for p in me.polygons if da or 'Green' in me.materials[p.material_index].name for i in p.vertices)
            for i,v in enumerate(me.vertices):
                if i in gi:v.co+=N[i]*am*noise.noise(v.co*(7/S*(1.6 if da else 2.2)))*1.6
        dich=5200/len(obs);co=sum(len(p.vertices)-2 for p in me.polygons)
        if co>dich:
            q=o.modifiers.new('d','DECIMATE');q.ratio=dich/co;bpy.ops.object.modifier_apply(modifier='d');me=o.data
        for p in me.polygons:p.use_smooth=True
        t1+=sum(len(p.vertices)-2 for p in me.polygons)
    bpy.ops.export_scene.gltf(filepath=f'/home/claude/vl/moi/glb/cay/{k}.glb',export_format='GLB',export_animations=False,export_texcoords=False,export_yup=True);print('==',k,t0,'->',t1,os.path.getsize(f'moi/glb/cay/{k}.glb')//1024,'KB')
os.makedirs('moi/glb/cay/nhe',exist_ok=True)
import shutil
for k in CF:shutil.copy(f'goc/glb/cay/{k}.glb',f'moi/glb/cay/nhe/{k}.glb')
