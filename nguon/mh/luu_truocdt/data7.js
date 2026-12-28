// Đợt 7: quần thể dưới nước và thú phục kích ven nước. Được gọi cuối addD6.
const addD7=(T,id)=>{
 // thảm đáy: nc biển/sông, sau = khoảng độ sâu (m)
 const F=(w,ids,n,l,k,tier,h,den,nc,sau,look,trait,t,o)=>{const m={t,h,...o};const q={id:ids,w,k,n,l,r:k==='tv'?'SX':'LO',z:h,d:0,tox:o.tox||'',herd:1,food:[],look,trait,m:['flora',m],fl:1,tier,den,nc,sau,nhat:o.nhat||0,noi:o.noi||0};S.push(q);id.set(ids,q)};
 const c=(bark,leaf,x={})=>({bark,leaf:leaf.split(','),...x});
 F(3,'sh_sung','San Hô Sừng Hươu','Acropora cervicornis','dv',1,1.5,1.5,'bien',[2,17],'Cành cam nhạt, đầu cành sáng.','Mọc nhanh nhất rạn, cá con trốn giữa các cành.','sunghuou',c('#d8784a','#ff9a5a,#ffd0a0,#fff0d8'));
 F(3,'sh_tim','San Hô Cành Tím','Pocillopora viola','dv',1,1.2,1.2,'bien',[2,20],'Cành dày, tím hồng.','Đổi màu nhạt đi khi nước quá ấm.','sunghuou',c('#7a3a9a','#b45ae0,#e8a0ff,#ffe0ff'));
 F(3,'sh_ban','San Hô Bàn','Acropora mensa','dv',2,1.7,1.1,'bien',[3,18],'Phiến phẳng xếp tầng, mép sáng.','Che nắng cho cả một xóm cá phía dưới.','sanban',c('#6a5a4a','#3a9a8a,#6ad0b0,#d8ffe0'));
 F(3,'sh_banvang','San Hô Bàn Vàng','Acropora aurea','dv',2,1.4,.8,'bien',[3,18],'Phiến vàng mật, viền trắng.','Mỗi năm rộng thêm một gang tay.','sanban',c('#7a5a3a','#c88a2a,#f0c050,#fff6c8'));
 F(3,'sh_nao','San Hô Não','Diploria cerebri','dv',1,.9,1.1,'bien',[3,22],'Khối tròn, rãnh uốn như bộ não.','Có khối già hơn chín trăm năm.','nao',c('#6a7a4a','#5a7a3a,#b8d878'));
 F(3,'sh_naohong','San Hô Não Hồng','Platygyra rosea','dv',2,1.7,.5,'bien',[4,22],'Khối lớn hồng đất, rãnh sâu.','Cá mó gặm vết trắng lên mặt nó.','nao',c('#8a4a4a','#9a4a5a,#f0a8a0'));
 F(3,'quatbien','Quạt Biển Đỏ','Gorgonia rubra','dv',2,2.1,.8,'bien',[5,26],'Mạng cành phẳng như chiếc quạt.','Luôn xoay mặt chắn dòng nước để bắt mồi.','quat',c('#8a1a2a','#d8344a,#ff7a6a,#ffd0b0'));
 F(3,'quattim','Quạt Biển Tím','Gorgonia ventalina','dv',1,1.3,.9,'bien',[4,24],'Quạt nhỏ màu tím.','Cá ngựa quấn đuôi vào đây để ngủ.','quat',c('#4a2a7a','#8a4ad0,#c89aff,#f0e0ff'));
 F(3,'botong','Bọt Biển Ống Vàng','Aplysina fistularis','dv',1,1.1,.8,'bien',[4,30],'Chùm ống vàng rỗng ruột.','Lọc cả nghìn lít nước mỗi ngày.','ongbien',c('#7a6a4a','#f0c030,#c88a1a'));
 F(3,'botthung','Bọt Biển Thùng','Xestospongia muta','dv',2,1.6,.4,'bien',[6,34],'Như chiếc thùng gỗ khía rãnh.','Có thể sống hơn hai nghìn năm.','thung',c('#5a2a2a','#9a4a3a,#d88a6a'));
 F(3,'haiqu','Hải Quỳ Tua Hồng','Heteractis magnifica','dv',0,.6,.9,'bien',[2,20],'Trăm tua mềm, đầu tua hồng sáng.','Cá hề sống giữa tua độc mà không sao.','haiq',c('#8a3a5a','#d8b070,#f0d8a0,#ff7ac0',{tox:'c'}));
 F(3,'taobe','Tảo Bẹ Khổng Lồ','Macrocystis altissima','tv',3,8.5,1.5,'bien',[9,40],'Dải lá nâu vàng vươn lên mặt nước.','Mỗi ngày dài thêm nửa mét, làm nên rừng dưới biển.','taobe',c('#5a5a20','#6a6a1e,#9a942e,#c8b84a'));
 F(3,'cobien','Cỏ Biển','Zostera pelagica','tv',0,.75,2.4,'bien',[.6,8],'Lá dải hẹp, xanh tươi.','Đồng cỏ của rùa biển và bò biển.','cobien',c('#4a7a3a','#3a7a34,#5fa048,#9ac86a'));
 F(3,'taodo','Tảo Đỏ Lông Chim','Plumaria rubra','tv',0,.6,1.1,'bien',[2,26],'Búi lông chim đỏ thẫm.','Sống được ở chỗ ánh sáng rất yếu.','rong',c('#7a1a2a','#8a1e34,#c23a4a,#f07a70'));
 F(3,'dasan','Đá San Hô Vụn','Corallium saxum','dv',0,.55,1,'bien',[1.5,40],'Tảng đá phủ san hô con đủ màu.','Nơi ấu trùng san hô bám rễ đầu tiên.','dasan',c('#7a7468','#a85a7a,#ff8a5a,#5ad0c8'));
 F(3,'traitaitruong','Trai Tai Tượng','Tridacna gigas','dv',1,.9,.35,'bien',[2,16],'Vỏ gợn sóng, vạt áo xanh lam đốm sáng.','Nuôi tảo trong vạt áo để lấy đường.','traito',c('#8a7a6a','#d8c8a8,#2a7ad8',{nhat:1}));
 F(3,'sodiep','Sò Điệp Hoa','Pecten floralis','dv',0,.26,.8,'bien',[.8,18],'Vỏ xòe hình quạt, nhiều màu.','Vỗ hai mảnh vỏ để bơi giật lùi.','so',c('#a8946a','#e87a5a,#f0b080,#8a2a3a',{nhat:1}));
 F(3,'haubien','Hàu Đá','Crassostrea rupis','dv',0,.55,.7,'bien',[.5,9],'Vỏ xù xì bám chồng lên đá.','Một rạn hàu đỡ sóng tốt hơn cả đê.','hau',c('#6a665c','#8a8678,#b8b0a0,#ece4d4',{nhat:1}));
 // nước ngọt
 F(0,'taosoi','Tảo Sợi Xanh','Spirogyra fluvii','tv',0,.42,2.6,'song',[.45,9],'Búi sợi mảnh xanh non.','Nhả bọt ôxy li ti vào buổi trưa.','taosoi',c('#4a7a2a','#3f7a24,#6aa834,#a8d85a'));
 F(0,'rongmaicheo','Rong Mái Chèo','Vallisneria longa','tv',0,.95,2,'song',[.8,12],'Dải lá dài uốn theo dòng chảy.','Nhìn hướng lá là biết hướng nước.','cobien',c('#3a6a2a','#2f6a2a,#4f9038,#8abf58',{to:.045}));
 F(0,'rongduoichon','Rong Đuôi Chồn','Ceratophyllum fluvii','tv',1,1.35,1.5,'song',[1.1,12],'Thân mềm, lá kim xếp vòng như đuôi chồn.','Chỗ đẻ trứng ưa thích của cá nhỏ.','rong',c('#3a6a34','#2f6a34,#4f9a48,#98d078'));
 F(1,'rongdo','Rong Đỏ Bờ Sông','Rotala rubra','tv',0,.55,1,'song',[.6,8],'Ngọn đỏ hồng, gốc xanh.','Nắng càng gắt thì càng đỏ.','rong',c('#6a3a2a','#8a5a2a,#c84a3a,#ff8a6a'));
 F(4,'sungnuoc','Súng Nước','Nymphaea fluvii','tv',0,.55,.8,'song',[.5,3.2],'Lá tròn nổi, hoa hồng nhiều cánh.','Hoa khép lại khi mặt trời lặn.','sung',c('#4a6a3a','#3f7a3a,#6aa84f,#a8d070',{fl:'#ff9ac0',noi:1}));
 F(0,'ngaosong','Ngao Sông','Corbicula fluvii','dv',0,.16,1.6,'song',[.45,8],'Vỏ tròn vàng nâu, vân đồng tâm.','Vùi nửa mình trong cát để lọc nước.','so',c('#a8946a','#b8944a,#8a6a34,#5a4424',{nhat:1,rib:2}));
 F(0,'traisong','Trai Sông','Anodonta fluvii','dv',0,.3,.8,'song',[.7,10],'Vỏ dài xanh đen, lòng óng xà cừ.','Đôi khi có ngọc bên trong.','so',c('#8a7a5a','#3a4a3a,#4a5a34,#1e2a24',{nhat:1,rib:1}));
 F(1,'vemsong','Vẹm Bám Đá','Dreissena rupis','dv',0,.42,.9,'song',[.5,8],'Từng chùm vỏ thuôn xanh đen.','Bám bằng sợi tơ chắc hơn cả dây câu.','vem',c('#6a685c','#24344a,#4a6a7a',{nhat:1}));
 // loài di động: nc biển hoặc sông
 const o=(nc,x={})=>({nc,...x});
 T(3,'n_com','Cá Cơm Bạc','Stolephorus argenti','TV',.42,0,26,'taodo','Thân bạc mảnh, lưng xanh.','Cả đàn đổi hướng cùng một lúc như tấm gương xoay.',{f:'Fish1',t:['#6a9ac8','#f4fbff'],bl:.7},o('bien',{gz:0.8,m:['fish',{c:'#8ab8d8'}],day:26}));
 T(3,'n_hong','Cá Sơn Hồng','Apogon roseus','TV',.42,0,18,'taodo,cobien','Hồng cam, mắt to.','Ban ngày nấp trong san hô cành.',{f:'Fish2',t:['#ff7a6a','#ffe0d0'],bl:.6},o('bien',{gz:0.72,m:['fish',{c:'#ff8a7a'}]}));
 T(3,'n_neon','Cá Neon Biển','Gobius luminis','TV',.42,0,16,'dasan','Sọc lam sáng trên thân đen.','Dọn ký sinh cho cá lớn, được cá lớn chừa ra.',{f:'Tetra',t:['#1a2a5a','#6af0ff'],bl:.5},o('bien',{gz:0.68,m:['fish',{c:'#2a4a9a'}]}));
 T(3,'n_tomhe','Tôm Hề Đỏ','Lysmata rubra','TA',.42,0,7,'taodo,dasan','Sọc đỏ trắng, râu dài trắng.','Leo vào miệng cá lớn để rỉa răng.',null,o('bien',{gz:0.6,tu:'tomden',c:{c:'#e03a2a',c2:'#fff0e0'}}));
 T(3,'n_tomhum','Tôm Hùm Lam','Homarus caeruleus','TA',.9,1,2,'sodiep,taodo','Giáp xanh lam, càng to.','Đi giật lùi vào hang khi gặp nguy.',null,o('bien',{tu:'tomden',thap:1,c:{c:'#2a5aa8',c2:'#8ad0ff'}}));
 T(3,'n_cuahue','Cua Huỳnh Đế','Ranina regia','TA',.8,1,4,'sodiep,haubien','Mai đỏ cam, viền gai.','Vùi mình dưới cát, chỉ chừa đôi mắt.',null,o('bien',{tu:'cuaquet',san:1,c:{c:'#d8502a',c2:'#ffd8a8'}}));
 T(3,'n_ghe','Ghẹ Xanh','Portunus azureus','TA',.55,0,6,'cobien,sodiep','Mai xanh đốm trắng, chân bơi dẹt.','Vừa bò ngang vừa bơi được.',null,o('bien',{gz:0.75,tu:'cuaquet',san:1,c:{c:'#2f7a9a',c2:'#d0f0ff'}}));
 T(3,'n_ochuong','Ốc Hương Biển','Babylonia maris','TV',.45,0,5,'cobien,taodo','Vỏ xoắn trắng đốm nâu.','Để lại vệt nhớt sáng trên cát.',null,o('bien',{tu:'?snail',san:1,c:{c:'#f0e0c8',c2:'#a85a3a'}}));
 T(3,'n_mucla','Mực Lá Nhỏ','Sepioteuthis parva','AT',.7,1,7,'n_com,n_tomhe','Thân trong, đốm đổi màu.','Bơi lơ lửng theo hàng, nháy màu để nói chuyện.',null,o('bien',{gz:0.95,tu:'bachtuoc',c:{c:'#e8b0c8',c2:'#8a5ad0'}}));
 T(3,'n_suaden','Sứa Đèn Lồng','Pelagia lucerna','AT',.7,0,9,'n_com','Chuông cam sáng, tua mảnh.','Cả bầy trôi như đèn thả sông.',null,o('bien',{gz:1.0,tu:'suathuy',tox:'c',c:{c:'#ffb06a',c2:'#ff6a8a'}}));
 T(3,'n_vayden','Cá Mập Vây Đen','Carcharhinus nigripinnis','AT',2.6,4,3,'n_com,n_hong,ca_redsnapper,n_mucla','Lưng xám, chóp vây đen.','Đi săn ba con, lùa cá vào chỗ nông.',{f:'Shark',t:['#8a94a0','#f4f6f8']},o('bien',{m:['fish',{c:'#8a94a0'}]}));
 T(3,'n_caco','Cá Cờ Lao','Istiophorus velox','AT',3.4,3,1,'n_com,n_hong,n_neon','Vây lưng như cánh buồm, mõm kiếm.','Nhanh nhất đại dương, lao xuyên đàn cá.',{f:'Swordfish',t:['#1e3a7a','#e0f0ff']},o('bien',{m:['fish',{c:'#2a4a8a'}],nhanh:1}));
 T(3,'n_muphuc','Cá Mú Rình Mồi','Epinephelus insidiae','AT',2,4,1,'n_hong,n_neon,ca_cardinalfish,n_tomhe','Thân nâu đốm lẫn vào đá.','Nằm im như tảng đá rồi há miệng hút mồi.',{f:'CoralGrouper',t:['#6a4a34','#c8a080'],pat:'mottle'},o('bien',{phuc:1,thap:1,m:['fish',{c:'#7a5a40'}]}));
 T(3,'n_chinh','Cá Chình Hoa','Gymnothorax florum','AT',2.6,4,1,'n_hong,ca_royalgramma,n_ghe','Thân dài đốm vàng, hàm răng lởm chởm.','Thò đầu khỏi hốc san hô chờ mồi bơi qua.',null,o('bien',{phuc:1,thap:1,tu:'luonsam',c:{c:'#4a3a1e',c2:'#f0d060'}}));
 T(0,'n_longtong','Cá Lòng Tong','Rasbora fluvii','TV',.42,0,20,'taosoi','Thân bạc, sọc đen giữa thân.','Đớp bọt nước mỗi khi trời sắp mưa.',{f:'Tetra',t:['#8a9a7a','#f8f4d8'],bl:.6},o('song',{gz:0.7,m:['fish',{c:'#a8b090'}]}));
 T(1,'n_chep','Cá Chép Đồng','Cyprinus campi','TA',.85,0,5,'taosoi,ngaosong','Vảy vàng đồng, râu ngắn.','Sục bùn tìm ốc làm nước đục lên.',{f:'Koi',t:['#a8803a','#f0d898'],bl:.7},o('song',{gz:1.15,m:['fish',{c:'#a8803a'}]}));
 T(1,'n_tre','Cá Trê Râu Dài','Clarias limi','TA',1.1,1,2,'n_tomcang,ngaosong','Da trơn xám đen, râu dài.','Bò qua bờ ruộng tìm vũng nước mới.',{f:'ArmoredCatfish',t:['#3a3a34','#b8a888'],bl:.7},o('song',{thap:1,m:['fish',{c:'#4a4a40'}]}));
 T(0,'n_tomcang','Tôm Càng Xanh','Macrobrachium fluvii','TA',.5,0,6,'taosoi','Thân trong xanh, càng lam dài.','Đổi vỏ xong thì trốn cả tuần.',null,o('song',{gz:0.62,tu:'tomden',thap:1,c:{c:'#4a90a8',c2:'#c8f0e0'}}));
 T(0,'n_cuadong','Cua Đồng','Somanniathelphusa agri','TA',.45,0,5,'taosoi,rongmaicheo','Mai nâu tím, càng vàng.','Đào hang sát mép nước.',null,o('song',{gz:0.6,tu:'cuaquet',san:1,c:{c:'#7a5238',c2:'#e0b070'}}));
 T(1,'n_ocbuou','Ốc Bươu','Pila campi','TV',.45,0,6,'taosoi,rongduoichon','Vỏ tròn nâu bóng.','Đóng nắp ngủ suốt mùa khô.',null,o('song',{tu:'?snail',san:1,c:{c:'#6a5430',c2:'#c8a860'}}));
 T(5,'n_baba','Ba Ba Trơn','Pelodiscus lacus','TA',.7,1,2,'n_ocbuou,n_tomcang','Mai dẹt mềm, mũi ống.','Chỉ thò chóp mũi lên thở.',null,o('song',{tu:'rualuongcu',san:1,c:{c:'#6a7050',c2:'#d8d0a0'}}));
 T(0,'n_loc','Cá Lóc Rình','Channa insidiae','AT',1.5,3,1,'n_longtong,n_tomcang,n_cuadong','Đầu rắn, thân vằn đen.','Treo mình giữa đám rong, đớp nhanh như chớp.',{f:'Fish3',t:['#3a4030','#d8d0a0'],pat:'stripe'},o('song',{phuc:1,thap:1,m:['fish',{c:'#4a503a'}]}));
 T(5,'n_heosong','Cá Heo Sông Hồng','Inia rosea','LO',2.2,0,3,'','Da hồng phấn, mõm dài.','Dẫn đường cho người lạc trên sông.',{f:'Dolphin',t:['#f0a0b0','#ffe8e8']},o('song',{m:['fish',{c:'#f0a0b0'}],sauh:1}));
 // phục kích ven nước
 const SAU=(c,c2,c3,x={})=>['quad',{sau:1,c,c2,c3,L:1.4,H:.36,R:.25,head:.6,hr:.15,tail:1.7,tr:.12,leg:.1,neck:.1,up:.1,bare:1,scales:1,...x}];
 const pk=(w,i,n,l,z,d,hd,food,look,trait,m,x={})=>T(w,'pk_'+i,n,l,'AT',z,d,hd,food,look,trait,null,{phuc:1,m,...x});
 pk(1,'sauvang','Cá Sấu Hoàng Phong','Crocodylus campi',5,5,2,'cochuong,linhduong,haily,chuotnuocl','Lưng vàng nâu gồ ghề, mõm rộng.','Nằm im dưới mép nước, phóng lên khi con mồi cúi uống.',SAU('#7a6a3a','#e0d0a0','#4a3e20'));
 pk(2,'saucat','Cá Sấu Ốc Đảo','Crocodylus oasis',4.2,5,1,'linhduong,alpaca','Da cát nhạt, gai lưng cam.','Vùi mình trong bùn chờ thú khát nước tìm tới.',SAU('#b08a54','#f4e4c0','#8a4a24',{eye:'#ff8a3a'}));
 pk(3,'saubang','Cá Sấu Băng','Crocodylus glacialis',4.6,5,1,'haicaucon,cuatuyet','Vảy xanh băng, răng trong như pha lê.','Để mũi lộ qua lỗ băng suốt cả mùa đông.',SAU('#5a86a0','#e8f8ff','#9ad8f0',{eye:'#6af0ff'}));
 pk(4,'saunam','Cá Sấu Đầm Tím','Crocodylus fungi',4.4,5,1,'bocong,cocden','Da tím sẫm, gai lưng phát sáng.','Lưng mọc nấm nên trông như khúc gỗ mục.',SAU('#3e2f5a','#b8a0d8','#8a6aff',{eye:'#8affc0'}));
 pk(5,'gavial','Cá Sấu Mõm Kiếm','Gavialis nubis',6.2,4,2,'maolong,n_heosong','Mõm dài mảnh, thân xanh rêu.','Quất ngang đầu để bắt cá và thú nhỏ.',SAU('#4a6a4a','#d0dcb0','#2a4030',{mom:1.35}));
 T(0,'pk_tran','Trăn Nước Xanh','Eunectes fluvii','AT',5.5,5,1,'tapir,hoangrung,haily','Thân lớn xanh rêu đốm đen.','Chỉ chừa mắt trên mặt nước, quấn mồi kéo xuống sâu.',{f:'Snake',t:['#4a6a2a','#d8d890','#1e2a14'],pat:'spot',ps:.8},{phuc:1,m:['snake',{c:'#4a6a2a'}]});
 T(5,'pk_bao','Báo Đầm Lầy','Panthera paludis','AT',2.4,5,1,'maolong,n_baba,t_cuu','Lông xanh xám, hoa mai sẫm.','Nằm trong lau sậy cạnh bến nước, nhảy một phát là trúng.',{f:'Husky',dang:'bao',t:['#7a8a6a','#e8ecd8','#2a3424'],pat:'spot',ec:'#ffd24a',add:[['duoi',{c:'#7a8a6a',c3:'#2a3424'}]]},{phuc:1});
};
