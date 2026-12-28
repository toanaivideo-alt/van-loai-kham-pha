// Lớp chuyển tiếp: 6 dải ranh giới giữa hai vùng đất và dải mép nước. b: vùng thứ hai; zn: tên dải
const D4=[[0,`
huouria|Hươu Ven Rừng|Cervus limitis|d|TV|1.9|0||7|tresao,cochuong|Nửa trước nâu rừng, nửa sau vàng cỏ, đuôi trắng.|Sáng ra gặm cỏ, trưa lùi vào bóng cây.~DEER;c:#8a6a3c;c2:#efe0bc;c3:#c89a52;pat:saddle;horn:antler;hc:#8a8a4a
caohaimau|Cáo Hai Mùa|Vulpes bicolor|d|TA|1|1||2|huouria,saodat|Lưng đỏ lá khô, chân đen, chóp đuôi trắng.|Lông đổi giữa màu rừng và màu cỏ theo mùa.~DOG;c:#b0602c;c2:#f4e4c4;c3:#4a2c1a;pat:saddle;tr:.16;tail:.95;R:.23;H:.72
lonvoiria|Lợn Vòi Đồng Cỏ|Tapirus campestris|d|TV|1.6|0||3|cochuong,tresao|Nâu vàng, bụng kem, mũi dài.|Mang hạt rừng ra đồng, mỗi năm rừng rộng thêm vài mét.~PIG;c:#8a7048;c2:#d8c494;c3:#5a4630;pat:side;snout:1.15;R:.38;H:.58
giatrico|Trĩ Bìa Rừng|Phasianus limes|d|TA|.9|0||5|bomun,cochuong|Cổ lục, thân đồng đỏ, chân khỏe.|Ngủ trên cành, kiếm ăn dưới cỏ.~RU;c:#a8602c;c2:#2f8a5a;leg:#8a7a5a;beak:#d8c08a;bill:.45
buomria|Bướm Vệt Nắng|Pararge limitis|d|TV|.35|0||10|denlong,quayphong|Nâu vàng lốm đốm như nắng lọt lá.|Chỉ bay ở chỗ có cả nắng lẫn bóng.~BF;c:#3a2a1c;w1:#a87a34;w2:#d8b45a;w3:#f8ecb0
tamgiacmach|Dây Bìm Ranh Giới|Convolvus limes|t|SX|1.2|0|||Hoa loa tím hồng trên thảm lá tim.||Thân bò nối gốc cây rừng với bụi cỏ.~BL;c:#a86ad8;c2:#fbe8ff;cen:#ffe07a;leaf:#6a9a3a;h:.55;n:6;multi:5;L:.42;W:.44`,{b:1,zn:'Bìa rừng'}],
[1,`
linhduongcat|Linh Dương Cồn Cỏ|Gazella transitus|d|TV|1.6|0||9|cochuong,hongcat|Lưng cát, sọc hông nâu, sừng nhẫn.|Lấy đủ nước từ lá, không cần uống cả tháng.~DEER;c:#d0a05c;c2:#fdf2da;c3:#7a4a26;pat:side;horn:spiral;hc:#3a2c22
choncattai|Chồn Đất Tai Dài|Cynictis transitus|d|TA|.6|0||6|moithap,bosuong|Vàng cam, mắt viền sẫm, tai cao.|Chia hang với sóc và rùa để đổi lấy người canh.~WEA;c:#d0903e;c2:#fbe6c0;c3:#7a4a24;pat:mottle;ears:.2;mask:1
kynhongmua|Tắc Kè Đổi Màu Nắng|Chamaeleo solis|d|AT|.5|0||1|bosuong,cochau|Lục vàng chuyển cam, mào lưng nhọn.|Mắt quay riêng từng bên.~LIZ;c:#a8a840;c2:#f0d890;c3:#d8702a;pat:band;R:.22;crest:#e8a03a
rancatco|Rắn Roi Vàng|Psammophis transitus|d|AT|1.8|3|c|1|thohoang,chuotnhay|Mảnh, vàng rơm sọc nâu.|Bò nhanh nhất trong các loài rắn ở đây.~SN;c:#c8a048;c2:#fbeabc;c3:#7a5424
chimotac|Ô Tác Lớn|Otis magna|d|TA|1.3|0||4|cochau,cochuong|Nâu vằn, cổ xám, ria trắng.|Loài chim nặng nhất còn bay được.~RU;c:#b07a42;c2:#c8ccd0;leg:#8a7a68;beak:#8a8a90;bill:.5
keonguoc|Keo Lùn Bán Hoang|Vachellia minor|t|SX|3.6|1|c|||Tán thưa xám lục, gai cong.|Rễ sâu 30 m chạm mạch nước dưới cát.~TR;bark:#7a5638;leaf:#a0a458,#c0bc6a,#747a3c;flat:1;tiers:1;h:1.6;r:.1`,{b:2,zn:'Bán hoang mạc'}],
[2,`
thanlanthan|Thằn Lằn Than Hồng|Ignisaurus rimae|d|AT|1.2|3|b|2|bosuong,bocong|Đen than, khe vảy rực cam.|Sưởi trên khe nóng rồi đi vào vùng tối.~LIZ;c:#2a2024;c2:#5a3a34;c3:#ff6a2a;pat:leaf;ps:1.5;ec:#ffb03a;R:.21
caotro|Cáo Tro|Vulpes cineris|d|TA|.8|1||3|chuotnhay,chuotmu|Xám tím, tai lớn, mắt cam sáng.|Tai nghe mạch nhiệt dưới đất.~DOG;c:#6a5a6a;c2:#d8bcae;c3:#3a2c3a;pat:saddle;ears:.42;R:.2;H:.6;head:.42;hr:.16;ec:#ffa03a;tr:.15
bocapquang|Bò Cạp Quang|Scorpio limen|d|AT|.6|4|c|1|bosuong,sencuc|Tím sẫm, viền giáp phát lục.|Hấp thu nắng ban ngày để sáng ban đêm.~['arth',{body:[[-.55,.34,.27,.42],[-.1,.36,.32,.42],[.35,.34,.26,.3]],legs:4,ll:.75,lh:.5,c:'#3a2450',c2:'#7affa0',pat:'ring',claws:.6,sting:1.3,stc:'#8affb0',gloss:1,lr:.045}]
doihoanghon|Dơi Hoàng Hôn|Vesperugo rimae|d|TA|.6|0||12|onghoang,ngaiso|Cam đất, cánh tím.|Chỉ bay trong một giờ lúc sáng tối giao nhau.~['bat',{c:'#c87844',c2:'#f4c89a',wing:'#6a3f6a'}]
xuongrongdem|Trụ Đêm|Cereus umbrae|t|SX|3.4|1|c|||Thân tím lục, đỉnh nở chùm pha lê hồng.|Tinh thể trữ nắng của Xích Sa rồi soi cho Dạ Khuẩn.~['cactus',{c:'#4f5a6a',c2:'#8a86a8',cry:'#ff9ac0'}]
namcatden|Nấm Khe Nóng|Thermomyces rimae|n|PH|.7|2|a||hongcat|Mũ nâu đỏ, phiến cam sáng.|Mọc theo đúng đường nứt của đất.~SH;c:#a8482a;c2:#f4d0a8;gl:#ff9a4a;n:8`,{b:4,zn:'Khe nứt nóng'}],
[4,`
dedamsuong|Dê Vách Sương|Capra nebulae|d|TV|1.5|1||5|reuxa,comay|Lông tím khói bạc dần lên lưng, sừng cong.|Leo từ đáy tối lên mặt mây trong một buổi.~DEER;c:#7a6c94;c2:#ece6f4;c3:#cfc6e0;pat:saddle;horn:ram;hc:#c0b4d0;R:.32;neck:.45;up:.65
cuvach|Cú Vách Đá|Bubo limen|d|AT|1.2|2||1|chuotmu,thobong|Tím bạc, mắt cam, tai lông.|Bay ngược cột gió lạnh từ thung lũng lên.~BI;c:#6a6088;c2:#e8def0;head:#8478a4;beak:#e8b86a;span:1.4
ngaimay|Ngài Bạc Hai Tầng|Luna limen|d|TV|.5|0||9|chuongdem,hoamay|Bạc tím, đuôi cánh vàng.|Mang bào tử lên cao và phấn hoa xuống thấp.~BF;c:#d8d0e8;w1:#a89ad8;w2:#e8e0fa;w3:#ffd88a
suongran|Rắn Sương|Nebulophis vagus|d|AT|2.6|4|c|1|thobong,cocden|Trắng xám ánh tím, mờ như khói.|Vảy ngưng sương nên luôn có màn mù quanh thân.~SN;c:#c8c4d8;c2:#f4f2fa;c3:#8a80aa
duongxisuong|Dương Xỉ Sương|Nebulopteris|t|SX|1.8|0|||Tàu lá bạc tím, mép đọng giọt sáng.||Hứng mây tràn qua vách rồi nhỏ nước xuống thung lũng.~['palm',{h:.5,r:.12,c:'#5a5070',c3:'#3a3450',leaf:'#a8a0d0',glow:'#d8f4ff',n:14,FL:1.3}]
nammaysang|Nấm Mây Sáng|Nubimyces limen|n|PH|.7|0|||quamay|Mũ trắng hồng, cuống tím.|Bám vách đá, sáng khi mây chạm vào.~SH;c:#f0c8e0;c2:#b8a4d8;gl:#ffe0f4;n:9`,{b:5,zn:'Vách sương'}],
[5,`
huoutuyetmay|Hươu Xạ Đỉnh Mây|Moschus nivis|d|TV|1.2|0||4|comay,reubang|Trắng xám đốm bạc, răng nanh nhỏ.|Tuyến xạ thơm còn vương cả tháng trên đá.~DEER;c:#b8b4b4;c2:#fbfaf8;c3:#e8e8ee;pat:spot;R:.27;H:1;neck:.5;tusk:.7
baobangmay|Báo Bạch Vân|Panthera nubinivis|d|AT|2|5||1|huoutuyetmay,detuyet|Trắng ánh lam, đốm mây nhạt.|Nhảy 15 m qua khe vực.~CAT;c:#dce4ec;c2:#ffffff;c3:#8a9cb4;pat:leaf;ps:1.2;tail:1.45;tr:.13;ec:#7ad0ff
gaotuyet|Gà Gô Tuyết|Lagopus transitus|d|TV|.5|0||8|reubang,comay|Trắng, chân phủ lông.|Đào hang ngủ trong tuyết.~BI;c:#f0f2f6;c2:#ffffff;head:#f8f8fa;beak:#3a3a40;span:1
sechanbang|Sếu Trắng Vượt Đỉnh|Leucogeranus altus|d|TA|1.5|0||7|cachuon,catuyet|Trắng, mặt đỏ, chân hồng.|Bay qua đỉnh núi trong gió 200 km/giờ.~RU;c:#f2f4f8;c2:#ffffff;leg:#e08a8a;beak:#c87a6a
thongmay|Thông Lùn Đỉnh Gió|Pinus ventinivis|t|SX|3.6|0|||Thân cong, tán xanh phủ sương.||Nghìn tuổi mà chỉ cao bằng hai người.~['conifer',{c:'#4a7a6a',c2:'#eef6ff',bark:'#7a6250'}]
senbang|Sen Tuyết Đá|Saussurea alta|t|SX|.6|0|||Lá bạc ôm đài hoa hồng nhạt.||Nở giữa hai trận tuyết.~['rosette',{c:'#a8b8c0',c2:'#f4c8d8'}]`,{b:3,zn:'Đỉnh băng mây'}],
[3,`
nailungrung|Nai Rừng Tuyết|Alces nemoris|d|TV|2.8|2||3|thongtuyet,tresao|Nâu sẫm to cao, gạc rộng, chân xám.|Lội tuyết sâu 1 m, mở đường cho thú nhỏ.~DEER;c:#5a4230;c2:#b8a890;c3:#3a2a1f;pat:saddle;horn:antler;hc:#b8a888;R:.4;neck:.5;up:.6;head:.56;hr:.18;mane:#4a3626
linhmieu|Linh Miêu Lá Kim|Lynx transitus|d|AT|1.2|3||1|thotuyet,soccay|Xám nâu đốm, tai có chùm lông, đuôi cụt.|Bàn chân như giày tuyết, đi không để tiếng.~CAT;c:#a8967c;c2:#f8f2e6;c3:#5a4a3a;pat:spot;ps:1.8;tail:.3;tr:.09;ears:.24;L:1.55;H:.92;leg:.12
socthong|Sóc Thông Bạc|Sciurus pinus|d|TV|.45|0||4|thongtuyet|Xám bạc, tai chùm, đuôi mây.|Giấu 20.000 hạt thông dưới tuyết.~ROD;c:#8a8e96;c2:#ffffff;c3:#5a5e68;pat:saddle;tail:1.2;tr:.18;tup:.85;ears:.24
chimgokien|Gõ Kiến Mào Lửa|Dryocopus ignis|d|TA|.6|0||2|bomun,thongtuyet|Đen, mào đỏ, má trắng.|Gõ 12.000 nhịp mỗi ngày.~BI;c:#26262c;c2:#f0f0f0;head:#d8302a;beak:#d8d0b8;span:1.05
bachduong|Bạch Dương Ranh Tuyết|Betula limes|t|SX|5|0|||Thân trắng vằn đen, lá vàng.||Cây đầu tiên mọc nơi băng vừa rút.~TR;bark:#e8e4da;leaf:#d8b83a,#f0d86a,#a89a34;tiers:2;h:3;r:.13
namtuyet|Nấm Chân Tuyết|Flammulina nivis|n|PH|.6|0|||bachduong|Mũ vàng mật, mọc xuyên tuyết.|Có chất chống đông trong tế bào.~SH;c:#e8a83a;c2:#fff0cc;gl:#ffe0a0;n:9`,{b:0,zn:'Rừng thông tuyết'}],
[0,`
nhaibun|Cá Thòi Lòi Lá|Periophthalmus foliorum|d|TA|.42|0||8|bomun|Nâu lục, mắt lồi, vây xòe hoa văn.|Đi trên bùn bằng vây, thở qua da ướt.~FR;c:#6a7a4a;c2:#d8c89a;c3:#3a8ac8;eye:#e8b03a;pad:#8a9a6a
casaurung|Cá Sấu Rễ|Crocodylus radicis|d|AT|3.6|5||2|lonrung,cachepda|Lục đen gồ ghề, lưng gai, răng lộ.|Nằm giữa rễ cây, chỉ mắt nổi trên nước.~LIZ;c:#4a5236;c2:#b8b48a;c3:#2c3220;pat:mottle;R:.25;H:.28;leg:.1;tail:1.7;tr:.15;head:.72;hr:.17;snout:1.25;fang:1;crest:#3a4228
dieclam|Diệc Lam Đứng Lặng|Ardea ripae|d|AT|1.2|0||2|cachepda,echcanhla|Xám lam, mào đen, chân dài.|Đứng im 40 phút rồi mổ trong 0,06 giây.~RU;c:#6a8298;c2:#eef0ee;leg:#8a8a5a;beak:#e0a83a
rualuongcu|Rùa Tai Đỏ Hai Bờ|Trachemys ripae|d|TA|.6|0||5|sennuoc|Mai lục vân vàng, má đỏ.|Phơi nắng xếp chồng lên nhau.~['quad',{L:1.4,H:.26,R:.28,neck:.45,up:.5,head:.34,hr:.13,tail:.3,c:'#4a6a3a',c2:'#d8d87a',c3:'#d8402a',pat:'stripe',bare:1,leg:.09,claw:1,shell:{c:'#3a5230',c2:'#b8b04a'}}]`,{b:'nuoc',zn:'Mép nước rừng'}],
[1,`
haily|Hải Ly Đồng Lau|Castor ripae|d|TV|1|0||4|cochuong,odu|Nâu đỏ, đuôi dẹt, răng cam.|Đắp đập tạo ao mới giữa đồng cỏ.~WEA;c:#7a4a2c;c2:#c89a6a;c3:#4a2c1a;pat:mottle;R:.3;tail:.6;tr:.12;hr:.17
chuotnuocl|Chuột Lang Nước|Hydrochoerus ripae|d|TV|1.2|0||8|cochuong|Nâu vàng, mõm vuông, hiền.|Chim và rùa hay ngồi nhờ trên lưng.~ROD;c:#a87a48;c2:#d8b884;c3:#7a5630;pat:mottle;L:1.35;R:.36;H:.46;head:.52;hr:.2;tail:.05;leg:.085
vitmoc|Vịt Đồng Lau|Anas ripae|d|TA|.6|0||9|cochuong,cochau|Đầu lục óng, ngực nâu, thân xám.|Ngủ với một nửa bộ não còn thức.~BI;c:#8a8478;c2:#7a4a30;head:#1f7a4a;beak:#e8c03a;span:1.05;nk:.3`,{b:'nuoc',zn:'Mép nước đồng cỏ'}],
[3,`
raicabien|Rái Cá Băng|Enhydra glaciei|d|AT|1.2|0||6|cuaquet,nhimbien|Nâu bạc, mặt sáng, ria dài.|Nắm tay nhau khi ngủ để khỏi trôi.~WEA;c:#6a5444;c2:#e8dcc8;c3:#46362c;pat:saddle;R:.25;hr:.17;tr:.11
cuatuyet|Cua Tuyết Hai Bờ|Chionoecetes ripae|d|PH|.7|1||7|catuyet|Cam nhạt, chân dài.|Lên băng lột vỏ rồi quay lại đáy sâu.~['crab',{c:'#e8946a',c2:'#fbe8d8'}]
haicaucon|Hải Cẩu Vòng Bạc|Pusa argentea|d|AT|1.4|0||5|catuyet,cahoi|Xám sẫm vòng bạc, mặt tròn.|Đào hang tuyết ngay trên lỗ thở.~['seal',{c:'#5a646e',c2:'#d8dee2',c3:'#c8d4dc'}]`,{b:'nuoc',zn:'Mép băng'}]];
