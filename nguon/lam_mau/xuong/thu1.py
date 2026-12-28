from xuat import *
V=than(1,co=.55,can=.42);
q=proxy('outfit_female_casualsuit02',V);sh=proxy('shoes_shoes02',V);sh.chia();q.chia();b=da(V,list(q.xoa)+list(sh.xoa));b.anh=A+'textures/skin_young_caucasian_female.jpg'
ey=proxy('eyes_high-poly',V);ey.anh=A+'textures/eyes_green.png';ey.rm=(.12,0,0,0)
t=[proxy('hair_ponytail01',V),proxy('eyebrows_eyebrow001',V),proxy('eyelashes_eyelashes01',V)];print([ (m.ten,m.anh) for m in t])
xuat('thu',[b,q,sh,ey],t,V,1,ra='/tmp/p/')
