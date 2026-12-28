from nv import *;import sys
sys.path.insert(0,'/tmp/p')
L=[('outfit_mindfront_kimono',1,'elvs_reverse_french_braid_bun'),('outfit_aethelraed_flapper_dress',1,'toigo_blunt_bob_with_bangs'),('outfit_toigo_dress_with_tiered_skirt',1,'elvs_double_mh_braid'),('outfit_toigo_bodice_dress_with_lace_ruffle_skirt',1,'elvs_french_braid_variation'),('outfit_toigo_halter_dress_midi',1,'long01'),('outfit_wdg_mycenaean_tunic',0,'culturalibre_hair_02'),('outfit_toigo_strapless_ruffle_top_dress',1,'culturalibre_hair_01'),('outfit_toigo_female_suit',1,'bob02'),('outfit_toigo_male_double-breasted_suit',0,'short03'),('outfit_toigo_suit_with_dinner_jacket',0,'culturalibre_hair_05'),('outfit_toigo_halter_dress_with_fluted_skirt',1,'toigo_curled_under_bob'),('outfit_male_casualsuit05',0,'short02'),('outfit_male_worksuit01',0,'short01'),('outfit_male_elegantsuit01',0,'short04'),('outfit_male_casualsuit01',0,'afro01'),('outfit_toigo_cut_out_dress',1,'braid01')]
Vf=than(1,co=.55,can=.42);Vm=than(0,co=.7,can=.5);v=[]
for i,(o,nu,h) in enumerate(L):
    V=Vf if nu else Vm;q=do_(o,V);b=da(V,q.xoa);b.anh=A+f"textures/skin_young_caucasian_{'female' if nu else 'male'}.jpg"
    try:xuat(f't{i}',tachda(b)+[q,mat_(V,'blue')],[tocn(h,V),may(V,1+i%12),mi(V,1+i%4)],V,nu,ra='/tmp/p/',xem={'ao':0});v.append((f't{i}',[(330,620,0,0,-.6,1.45,7.2)]))
    except Exception as e:print('LỖI',o,repr(e)[:200])
from xemng import xem
xem(v,'/tmp/p/zz.jpg',8)
