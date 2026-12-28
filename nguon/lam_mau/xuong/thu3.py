from nv import *;import sys
sys.path.insert(0,'/tmp/p')
V=than(0,co=.68,can=.45);q=do_('outfit_male_casualsuit05',V);sh=do_('shoes_shoes01',V);b=da(V,list(q.xoa)+list(sh.xoa));b.anh=A+"textures/skin_young_caucasian_male.jpg"
xuat('t0',tachda(b)+[q,sh,mat_(V,'blue')],[tocn('short02',V),may(V,7),mi(V,1)],V,0,ra='/tmp/p/')
V=than(1,co=.5,can=.36);q=do_('outfit_female_casualsuit02',V,1,.02);sh=do_('shoes_shoes02',V);b=da(V,list(q.xoa)+list(sh.xoa));b.anh=A+"textures/skin_young_caucasian_female.jpg"
xuat('t1',tachda(b)+[q,sh,mat_(V,'green')],[tocn('ponytail01',V),may(V,3),mi(V,1)],V,1,ra='/tmp/p/')
from xemng import xem
P=[(0,0),(1,.1),(1,.6),(2,.2),(2,.7),(3,.2),(4,.5),(5,.3),(7,.5),(8,.3),(11,.5)]
xem([(t,[(236,480,c,p,-.7,1.35,8.2) for c,p in P]+[(700,480,0,0,-.35,2.55,1.9)]) for t in('t0','t1')],'/tmp/p/zz.jpg',12)
