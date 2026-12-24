// Đợt 2: 60 loài mới. k: nhóm (tv thực vật, nam nấm, dv động vật, lai loài lai); hy: hai dòng lai
const KINDS={dv:'Động vật',tv:'Thực vật',nam:'Nấm và địa y',lai:'Loài lai'};
S.forEach(s=>s.k=['namnhip','namvom','namdoat','diaydong'].includes(s.id)?'nam':s.r==='SX'&&!['ongkhoi','sanhodien'].includes(s.id)?'tv':'dv');
const N=(w,k,id,n,l,r,s,d,look,trait,act,eco,scan,m,hy)=>S.push({id,w,k,n,l,r,s,d,look,trait,act,eco,scan,m,hy});
// ---- THANH LÂM
N(0,'tv','tresao','Tre Sáo','Bambusa cantans','SX','Cao 12 m',0,'Thân lục ngọc có đốt vàng, trên mỗi đốt có lỗ tròn như sáo.','Gió qua lỗ tạo hợp âm, mỗi bụi một giọng.','Cả rừng tre nở hoa cùng một đêm, 60 năm một lần.','Giữ bờ suối, làm chỗ đậu cho Chuồn Chuồn Lá.','Thu âm đủ năm nốt của một bụi.',['bamboo',{c:'#4f9a5a',c2:'#d9c25a',leaf:'#8cc152',n:9}]);
N(0,'tv','vuongmien','Hoa Vương Miện','Coronaflora regia','KS','Rộng 1,4 m',1,'Bông hoa đỏ thẫm đốm kem mọc sát đất, năm cánh dày, lòng hoa sâu như chén.','Không lá, không rễ thật; hút nhựa từ rễ Cổ Thụ Mẹ.','Nở bốn ngày, tỏa mùi quả chín lên men.','Gọi côn trùng tới gốc cây, nơi đất cần được xới.','Tìm nụ trước khi nở nhờ hơi ấm.',['bloom',{h:.05,n:5,layers:2,L:1.2,W:1.1,cup:1.22,c:'#a8283a',c2:'#f1c9a6',spot:1,cen:'#e8a04a',bowl:1}]);
N(0,'tv','hamsoi','Cây Hàm Sói','Lupofauces viridis','SX','Cao 80 cm',2,'Mỗi cuống mang một cặp lá như hàm răng, lòng lá đỏ hồng, răng trắng ngà.','Đếm số lần chạm; đủ ba chạm mới khép, tránh phí sức vì mưa.','Khép trong 0,2 giây, mở lại sau năm ngày.','Bắt bọ đông quá mức, cây chết thành ổ cho ếch.','Chạm nhẹ hai lần rồi dừng đúng lúc.',['trap',{c:'#6fae45',c2:'#d8405c',n:6}]);
N(0,'nam','bacthang','Nấm Bậc Thang','Scalafomes arboris','PH','Mỗi bậc rộng 50 cm',0,'Những mũ nửa tròn xếp xoắn quanh thân gỗ, vân nâu, cam, kem đồng tâm.','Mũ già cứng như gỗ, chịu được sức nặng của một người.','Mỗi mùa mưa mọc thêm một bậc.','Phân hủy gỗ chết, làm cầu thang cho thú leo cây.','Leo hết một thân cây bằng các bậc nấm.',['fungus',{t:'bracket',c:'#c9702e',c2:'#f4dfae',c3:'#6b3a22'}]);
N(0,'nam','vayren','Nấm Váy Ren','Velofungus nuptialis','PH','Cao 35 cm',0,'Thân trắng xốp, mũ chuông vàng chanh, buông tấm lưới ren tới sát đất.','Lưới ren bẫy hơi ẩm và làm thang cho bọ bò lên lấy bào tử.','Từ nụ tới nở trọn chỉ mất 40 phút lúc bình minh.','Nuôi bọ, đổi lại bào tử được mang đi xa.','Quay liền mạch 40 phút nở.',['fungus',{t:'veil',c:'#e8c94a',c2:'#fff6e4',net:'#fffaf0'}]);
N(0,'nam','saodat','Nấm Sao Đất','Geastrella pluvialis','PH','Rộng 12 cm',0,'Quả cầu xám tím nằm giữa ngôi sao tám cánh nâu mật.','Cánh sao xòe khi ẩm, tự nâng quả cầu lên khỏi lá mục.','Một giọt mưa rơi trúng là phun một làn bào tử.','Phân hủy lá mục, là món ưa thích của Rùa Vườn Treo.','Chờ mưa và chụp đúng lúc phun.',['fungus',{t:'star',c:'#a8703c',c2:'#efd3a0',c3:'#7d6b8c'}]);
N(0,'dv','echcanhla','Ếch Cánh Lá','Phyllorana volans','AT','Dài 14 cm',1,'Lưng lục non có gân lá, bụng cam, mắt đỏ son, ngón chân có đệm tròn.','Màng chân rộng giúp lượn 20 m giữa hai cây.','Đẻ trứng trong ấm của Dây Ấm Sương.','Ăn côn trùng, báo hiệu nước sạch.','Theo một cú lượn từ đầu tới cuối.',['frog',{c:'#69b64a',c2:'#f0a24a',c3:'#c4e07a',eye:'#e0302a',pad:'#f4823c'}]);
N(0,'dv','chuonla','Chuồn Chuồn Lá','Foliodonata agilis','AT','Sải cánh 22 cm',0,'Thân lam ngọc đốt đen, bốn cánh trong có vân lục như gân lá.','Bốn cánh điều khiển riêng, bay lùi và đứng yên được.','Canh giữ một khúc suối và đuổi mọi kẻ lạ.','Bắt côn trùng bay, ấu trùng làm sạch vũng nước.','Khóa nét trong lúc nó bay lùi.',['dragonfly',{c:'#1f8f8a',c2:'#122a33',w:'#bfeec2',v:'#3f8a4a'}]);
N(0,'lai','cubao','Cú Báo','Strigopardus noctis','AT','Dài 2 m, sải cánh 4 m',4,'Mình báo vàng nâu đốm hoa, mặt cú hình tim, đôi cánh lông xếp trên vai.','Lông mép cánh dập tiếng gió nên lao xuống không một âm thanh.','Săn đêm, nhường ban ngày cho Báo Bóng Lá.','Lấp vai trò thú săn đêm của tầng tán.','Nghe tiếng gù rồi chờ dưới lối bay.',['quad',{L:1.75,H:.9,R:.3,neck:.32,up:.7,head:.44,hr:.23,tail:1.2,tr:.07,tup:.2,c:'#b07a3f',c2:'#f3e4c4',c3:'#54341d',pat:'spot',ps:1.4,ears:.13,leg:.105,claw:1,ec:'#ffb11f',beak:'#d9a13a',disc:'#f7ead0',wing:{k:'feather',span:1.75,ch:.62,c:'#9a6632',c2:'#f0dcb4'}}],'Cú × báo');
N(0,'lai','ruavuon','Rùa Vườn Treo','Hortichelys pensilis','TV','Dài 2,2 m',0,'Mai cao như ngọn đồi phủ rêu, hoa và một cây non mọc ngay trên đỉnh.','Cây trên mai nuôi rùa bằng đường qua mạch chung.','Mỗi năm chỉ đi 3 km, dừng ở nơi thiếu cây.','Vườn ươm di động: hạt rơi dọc đường đi.','Đếm số loài cây trên mai.',['quad',{L:1.7,H:.42,R:.4,neck:.5,up:.45,head:.38,hr:.17,tail:.4,c:'#7f8a4e',c2:'#d6cf9a',c3:'#55622f',pat:'mottle',bare:1,leg:.15,claw:1,shell:{c:'#6b5a34',c2:'#b9a055',top:'garden'}}],'Rùa × cây bụi');
// ---- HOÀNG PHONG
N(1,'tv','quayphong','Hoa Chong Chóng','Ventirota aurea','SX','Cao 1,8 m',0,'Đài hoa vàng nghệ xoắn như chong chóng, nhụy nâu đỏ, lá bạc.','Hoa quay theo gió để phân tán phấn đều bốn phía.','Khép cánh một giờ trước bão.','Nguồn phấn cho bướm và Kiến Mật.','Đo số vòng quay ở ba mức gió.',['bloom',{h:1.5,n:9,layers:2,L:.62,W:.3,cup:.25,c:'#f0a71f',c2:'#fff0a8',cen:'#8a3a1c',spin:1,leaf:'#9aa56a',multi:3}]);
N(1,'tv','binhnuoc','Cây Bình Nước','Amphoradendron','SX','Cao 9 m',0,'Thân phình như chiếc bình đất đỏ, chỏm lá xòe nhỏ, hoa hồng rực.','Chứa 9.000 lít nước, vỏ gõ nghe được mực nước.','Rụng lá để giữ nước trong mùa cháy.','Bể nước cuối cùng khi các ao đã cạn.','Gõ thân nghe âm ở ba độ cao.',['palm',{h:2,r:.2,bulge:2.6,c:'#b5633f',c3:'#7d3f2a',leaf:'#7f9a45',n:11,FL:.75,fruit:'#ef6f8e'}]);
N(1,'tv','longcong','Cỏ Lông Công','Pavograminis','SX','Cao 1,5 m',0,'Lá xanh lam, bông cỏ tròn như mắt lông công ánh tím.','Bông cỏ phản chiếu tia cực tím mà chim nhìn thấy từ xa.','Đổi hướng bông theo mặt trời.','Dẫn chim tới gieo hạt vào đất trống.','Chụp bằng kính lọc cực tím.',['plume',{c:'#3f8f7c',c2:'#7cc9a0',eye:'#4a3fb0',ring:'#e8b64a',n:15}]);
N(1,'nam','trungdat','Nấm Trứng Đất','Ovomyces terrestris','PH','Đường kính 60 cm',0,'Những quả cầu trắng ngà phủ vảy nâu, nằm thành vòng tròn trên cỏ.','Mỗi quả chứa bảy nghìn tỷ bào tử.','Vỏ nứt khi bị giẫm, phun cột khói nâu.','Phân hủy phân thú lớn, làm đất phì nhiêu.','Tìm một vòng nấm đủ 20 quả.',['fungus',{t:'puff',c:'#f2e8d2',c2:'#a87a4a',n:9}]);
N(1,'nam','nammat','Nấm Tổ Tro','Cineromorchella','PH','Cao 30 cm',0,'Mũ nâu than có ô như tổ ong, thân kem, mọc giữa đất cháy.','Bào tử ngủ tới khi có lửa đi qua.','Mọc kín đất cháy chỉ sau ba ngày.','Giữ dưỡng chất sau cháy, dọn đường cho Bông Lăn.','Đến một bãi cháy trong vòng ba ngày.',['fungus',{t:'morel',c:'#6b4a33',c2:'#f0dcb6',n:7}]);
N(1,'dv','kienmat','Kiến Mật','Mellimyrmex pendens','TA','Thợ 2 cm, bụng mật 6 cm',0,'Thân đỏ rượu, bụng căng trong như giọt hổ phách.','Một nhóm thợ biến thân thành hũ mật sống cho cả tổ.','Treo mình trên trần tổ suốt mùa khô.','Giữ mật qua mùa đói, là món quý của Chồn Canh Gác.','Đưa ống soi vào phòng mật mà không làm rơi con nào.',['arth',{body:[[-.55,.62,.58,.62],[.2,.42,.17,.24],[.52,.46,.22,.24]],legs:3,ll:.7,lh:.5,c:'#7a2a22',c2:'#f0a62c',pat:'',mand:.22,ant:.55,lr:.038,gloss:1,honey:'#ffb52a'}]);
N(1,'dv','buomlua','Bướm Tàn Lửa','Scintilla papilio','TV','Sải cánh 12 cm',0,'Cánh cam đỏ viền than, đốm vàng như tàn lửa đang bay.','Vảy cánh chịu nóng, đẻ trứng trên đất vừa cháy.','Bay sau đám cháy thành từng dải đỏ.','Thụ phấn cho lứa cây đầu tiên sau lửa.','Theo dải bướm tới vùng cháy mới.',['butterfly',{c:'#2a1712',w1:'#e8431f',w2:'#ff9a2e',w3:'#ffe27a'}]);
N(1,'lai','nguaung','Ngựa Đại Bàng','Aquilequus ventorum','TV','Cao vai 1,8 m, sải cánh 7 m',2,'Mình ngựa màu hạt dẻ, đầu và cổ phủ lông vũ trắng, mỏ vàng, cánh rộng.','Chạy lấy đà 200 m rồi mới cất cánh.','Bay theo gió mùa, hạ cánh nơi cỏ vừa mọc.','Mang hạt cỏ vượt qua những vùng khô.','Chạy song song bằng xe khi nó lấy đà.',['quad',{L:1.75,H:1.3,R:.34,neck:.72,up:.9,head:.46,hr:.17,tail:1.05,tr:.1,tup:-.8,c:'#8a4f2c',c2:'#e9d3ae',c3:'#3d2316',pat:'saddle',ears:.18,leg:.09,hoof:1,ec:'#ffc22e',beak:'#e8a62c',mane:'#f4ead2',wing:{k:'feather',span:2.3,ch:.8,c:'#c98d54',c2:'#fff4dc'}}],'Ngựa × đại bàng');
N(1,'lai','sunhim','Sư Nhím','Leohystrix rex','AT','Dài 2,3 m',5,'Thân vàng cát, bờm và lưng là những chiếc lông nhím vằn trắng đen.','Lông nhím rung tạo tiếng rít, cắm vào giáp là gây nhiễu điện.','Con cái đi săn, con đực giữ ao nước.','Kẻ săn duy nhất dám động tới Tê Giáp non.','Quan sát từ trên Cây Ô Dù.',['quad',{L:1.85,H:.92,R:.33,neck:.34,up:.5,head:.45,hr:.27,tail:1.05,tr:.055,tup:.15,c:'#cf9a4c',c2:'#f2dfb4',c3:'#8a5a28',pat:'mottle',ears:.13,leg:.125,claw:1,ec:'#e8a020',fang:1,mane:'#5a2c18',quill:['#f6ead2','#2c1f18']}],'Sư tử × nhím');
N(1,'lai','thonai','Thỏ Sừng Nai','Lepocervus celer','TV','Dài 60 cm',0,'Lông xám nâu, tai dài hồng, gạc nhỏ phân nhánh như cành khô.','Gạc dùng để dò đường hầm và gõ báo động.','Chạy zíc zắc 75 km/giờ, đấu gạc lúc trăng tròn.','Tỉa mầm, là mồi của sói, hang thành nơi trú cho bọ.','Chờ một trận đấu gạc.',['hopper',{c:'#a68463',c2:'#f4e8d2',ear:'#e8a090',bun:1,antler:'#6a4a30'}],'Thỏ × nai');
// ---- XÍCH SA
N(2,'tv','cokinh','Cọ Lưu Ly','Vitropalma nitens','SX','Cao 7 m',0,'Thân khía cam, tàu lá trong xanh như thủy tinh thổi, buồng quả tím.','Silica trong lá bẻ sáng, tạo cầu vồng trên cát.','Lá kêu leng keng khi trời chuyển lạnh.','Bóng mát, quả nuôi Cáo Cánh Dơi.','Tìm góc nhìn có đủ bảy màu cầu vồng.',['palm',{h:2.3,r:.13,c:'#c0703e',c3:'#6b3520',leaf:'#6fd0c4',glass:1,n:12,FL:1.25,fruit:'#8a4fc0'}]);
N(2,'tv','dasong','Cây Đá Sống','Lithovita duplex','SX','Rộng 5 cm',0,'Cặp lá tròn như hai viên cuội có vân, giữa khe nở bông hoa vàng.','Đỉnh lá trong suốt dẫn sáng xuống phần chôn dưới cát.','Mỗi năm thay một cặp lá.','Nguồn nước bí mật của Chuột Nhảy.','Phân biệt năm cây với đá thật.',['pebble',{cs:['#b78a6a','#8f9a78','#a86f66','#c2a57a'],c2:'#5e3c34',fl:'#ffd23f'}]);
N(2,'tv','nuadem','Hoa Nửa Đêm','Noctiflora lunae','SX','Cao 1 m',0,'Đóa hoa trắng sữa nhiều lớp, đài tím, tỏa sáng dịu như trăng.','Chỉ nở một đêm mỗi năm, cả sa mạc cùng nở.','Khép vĩnh viễn khi mặt trời đầu tiên mọc.','Đêm hội của mọi loài thụ phấn.','Có mặt đúng đêm nở.',['bloom',{h:.85,n:11,layers:3,L:.72,W:.26,cup:.55,c:'#fff3ea',c2:'#f7bcd6',cen:'#ffd86a',glow:'#ffe6f4',leaf:'#7d8f6a',multi:2}]);
N(2,'nam','ngoccat','Nấm Ngọc Cát','Tuberarena gemma','PH','Đường kính 8 cm',0,'Khối tròn sần nâu đỏ, chỗ vỡ lộ ruột vân cẩm thạch tím trắng.','Mùi thơm xuyên 40 cm cát.','Lớn lên sau sấm, dù chưa có mưa.','Phân hủy rễ chết, đổi khoáng lấy đường từ cây.','Dò bằng cảm biến mùi.',['fungus',{t:'truffle',c:'#8a4a38',c2:'#f4e2e6',c3:'#7a4a8a'}]);
N(2,'nam','quediem','Nấm Que Diêm','Flammiclava arida','PH','Cao 15 cm',1,'Cụm que mảnh màu kem, đầu đỏ cam rực như diêm vừa quẹt.','Đầu nấm chứa chất cay khiến thú không dám ăn nhiều.','Mọc trên xác khô sau một đêm sương.','Phân hủy xương và da khô.','Tìm một bộ xương có đủ ba lứa nấm.',['fungus',{t:'club',c:'#f0dcb4',c2:'#f0502a',n:34}]);
N(2,'dv','thanlan','Thằn Lằn Quạt Lửa','Flabellosaurus ignis','TA','Dài 90 cm',2,'Vảy cam đất, quanh cổ xòe chiếc quạt đỏ tía có vân như ngọn lửa.','Quạt xòe để dọa địch và tỏa nhiệt.','Nhảy múa trên hai chân sau khi cát quá nóng.','Ăn bọ và hoa, là mồi của Kền Kền và Rắn Gương.','Khiến nó xòe quạt mà không bỏ chạy.',['quad',{L:1.5,H:.36,R:.17,neck:.32,up:.6,head:.42,hr:.13,tail:1.8,tr:.07,tup:.18,c:'#c4713a',c2:'#f2d3a0',c3:'#7a3520',pat:'band',bare:1,leg:.06,claw:1,ec:'#ffcf3a',frill:['#d8352a','#ffb04a']}]);
N(2,'dv','onghoang','Ong Hoàng Thổ','Terrapis regina','TV','Dài 4 cm',1,'Thân lông vàng nghệ khoang nâu đen, cánh hổ phách, chân mang giỏ phấn.','Nhớ vị trí từng bông hoa trong bán kính 10 km.','Đào tổ dọc trong cát, niêm miệng bằng sáp.','Loài thụ phấn quan trọng nhất của sa mạc.','Gắn chấm màu và theo dõi ba chuyến bay.',['arth',{body:[[-.5,.62,.36,.52],[.12,.66,.32,.32],[.52,.6,.23,.22]],legs:3,ll:.5,lh:.2,c:'#e2a02c',c2:'#3a2416',pat:'ring',ant:.35,lr:.04,wings:['#ffdf9e','#8a5a20'],fuzz:['#f4c04a','#8a5a20'],hover:1}]);
N(2,'lai','meobocap','Mèo Đuôi Bọ Cạp','Feliscorpio aridus','AT','Dài 1,1 m',4,'Mình mèo cát vằn nâu, tai to, đuôi là chuỗi đốt giáp với ngòi nọc sáng.','Bàn chân có lông dày để đi êm trên cát nóng.','Rình trước hang, dùng đuôi đánh từ trên xuống.','Giữ số Chuột Nhảy và rắn non ở mức vừa phải.','Quét khi nó đang rửa mặt, lúc đuôi hạ xuống.',['quad',{L:1.4,H:.72,R:.23,neck:.26,up:.75,head:.33,hr:.21,tail:.12,tr:.05,c:'#d9b07a',c2:'#fbeed6',c3:'#8a5a34',pat:'stripe',ears:.27,leg:.08,claw:1,ec:'#8fe04a',sting:{c:'#a8542c',c2:'#f0b860',g:'#9dff6a',k:1.25}}],'Mèo cát × bọ cạp');
N(2,'lai','teteda','Tê Tê Hoa Cương','Petromanis rotans','TA','Dài 1,3 m',1,'Vảy xếp lớp như đá mài màu đồng, mép vảy lấp lánh khoáng.','Ăn cát khoáng để làm vảy cứng thêm.','Cuộn tròn và lăn xuống cồn để thoát thân.','Đào tổ ong và mối cát, để lại hang trú nóng.','Đo tốc độ một cú lăn.',['quad',{L:1.45,H:.46,R:.3,neck:.34,up:-.1,head:.46,hr:.13,tail:1.25,tr:.2,tup:-.12,c:'#9a7350',c2:'#e8cfa8',c3:'#6a4a34',pat:'mottle',bare:1,leg:.09,claw:1,ec:'#2a1a10',scales:['#8a5a38','#e0a860']}],'Tê tê × khoáng vật sống');
N(2,'lai','caodoi','Cáo Cánh Dơi','Vulpiptera crepusculi','TA','Dài 70 cm, sải cánh 1,6 m',1,'Lông kem hồng, tai khổng lồ, cánh da cam đỏ mỏng thấy rõ mạch.','Dùng tai định hướng, cánh vừa bay vừa tản nhiệt.','Đu ngược dưới Cọ Lưu Ly ngủ suốt buổi trưa.','Thụ phấn hoa đêm và mang hạt cọ đi xa.','Đợi dưới tán cọ lúc chạng vạng.',['quad',{L:1.2,H:.6,R:.21,neck:.3,up:.7,head:.42,hr:.19,tail:1,tr:.16,tup:.35,c:'#e6bd92',c2:'#fff4e2',c3:'#c98a5c',pat:'saddle',ears:.46,leg:.06,claw:1,ec:'#3a1f12',wing:{k:'bat',span:1.65,c:'#d8653a',c2:'#ffb27a'}}],'Cáo sa mạc × dơi');
// ---- BĂNG UYÊN
N(3,'dv','huebien','Huệ Biển Đèn','Crinolampas abyssi','LO','Cao 2,4 m',0,'Cuống dài có đốt, trên đỉnh là chùm tay lông vũ vàng san hô.','Mỗi tay lông có hàng nghìn chân ống bắt vụn thức ăn.','Có thể nhổ gốc bò đi khi dòng nước đổi.','Lọc nước, giữ rạn trong suốt.','Quan sát một lần di chuyển.',['bloom',{h:1.75,n:16,layers:2,L:1.0,W:.15,cup:.62,c:'#f2a33c',c2:'#ffe9b0',cen:'#d9603f',glow:'#ffcf7a',feather:1,stalk:'#d9b88a',noleaf:1}]);
N(3,'tv','rongnho','Rong Nho Ngọc','Caulerpa margarita','SX','Cao 80 cm',0,'Cành xanh đậm đeo hạt tròn trong veo như ngọc trai lục.','Mỗi hạt là một tế bào khổng lồ dự trữ đường.','Nhả hạt đồng loạt khi nước ấm lên.','Thức ăn chính của Rùa San Hô.','Đếm hạt trên một cành.',['grape',{c:'#4fbf7a',c2:'#d2ffd8',st:'#1f6b52',n:15}]);
N(3,'tv','cobang','Cỏ Thủy Tinh','Hyalograminis','SX','Cao 1 m',0,'Phiến lá mảnh trong suốt, đầu lá lóe lam như sợi cáp quang.','Dẫn ánh sáng từ miệng phun lên cao cho tảo khác dùng.','Cả thảm nháy sáng theo sóng nước.','Nơi đẻ trứng của Cá Ngựa Lá.','Dò theo ánh sáng từ gốc tới ngọn.',['plume',{c:'#3a8fa8',c2:'#c8f6ff',eye:'#5ff0ff',ring:'#e4ffff',n:24,thin:1,glow:1}]);
N(3,'nam','xuongkinh','Nấm Xương Kình','Osteomyces ceti','PH','Cao 40 cm',0,'Những ngón tay hồng đào mọc kín trên khúc xương trắng khổng lồ.','Tiết axit hòa tan xương để lấy chất béo.','Sống nối nhiều đời trên cùng một bộ xương.','Biến xác Kình thành vườn nuôi cả đáy biển.','Lần theo một bộ xương hoàn chỉnh.',['fungus',{t:'club',c:'#f4a08a',c2:'#ffe2cc',n:26,bone:1,fat:1}]);
N(3,'nam','chenbang','Nấm Chén Băng','Glaciopeziza','PH','Rộng 20 cm',0,'Những chiếc chén men lam lục, lòng chén đựng hạt trắng như trứng.','Lòng chén giữ một bóng khí cho loài nhỏ thở.','Phun hạt khi có vật bơi qua.','Phân hủy tảo rụng, là trạm nghỉ của tôm non.','Đếm loài trú trong mười chiếc chén.',['fungus',{t:'cup',c:'#2f8fae',c2:'#9ff2e6',c3:'#ffffff',n:8}]);
N(3,'dv','saosan','Sao Biển Thợ Săn','Venatoraster nonus','AT','Rộng 1,2 m',2,'Chín cánh tím mận gai vàng, tâm sáng như la bàn.','Đẩy dạ dày ra ngoài để ăn con mồi to hơn miệng.','Rượt mồi 1 m mỗi phút, nhanh nhất trong họ sao biển.','Giữ cho cua và huệ biển không lấn át rạn.','Đặt máy quay chậm ghi một cuộc săn.',['star',{c:'#7a3f8f',c2:'#f0b445',n:9,g:'#ffd36a'}]);
N(3,'dv','calongden','Cá Lồng Đèn','Lanternichthys vorax','AT','Dài 1,1 m',3,'Thân tròn nâu đen, miệng rộng răng kim, trán treo ngọn đèn lục.','Đèn chứa vi khuẩn phát sáng sống cộng sinh.','Nằm yên, chỉ rung nhẹ ngọn đèn.','Săn tôm lạc đàn, kéo năng lượng xuống tầng tối.','Bắt chước nhịp đèn để nó trả lời.',['fish',{sh:'angler',c:'#4a3a42',c2:'#8a6a6a',c3:'#241a20',pat:'mottle',fin:'#7a5560',lure:'#8dffb8',eye:'#d8f0ff'}]);
N(3,'lai','cangua','Cá Ngựa Lá','Hippophyllus draco','TV','Dài 45 cm',0,'Thân cá ngựa vàng lục, khắp mình mọc những vạt lá lụa như rong.','Lá thật sự quang hợp được, bù một phần thức ăn.','Con bố ấp trứng giữa đám Cỏ Thủy Tinh.','Tỉa rong nhỏ, là dấu hiệu rạn khỏe.','Tìm ra nó giữa rong trong một phút.',['seahorse',{c:'#c9b13c',c2:'#f4e6a4',leaf:['#6fa83c','#e08a3a']}],'Cá ngựa × rong lá');
N(3,'lai','homap','Hổ Mập','Tigrisqualus imperator','AT','Dài 7 m',5,'Mình cá mập cam vằn đen, bụng trắng, mắt vàng, ria mép như hổ.','Ria cảm nhận điện yếu của con mồi trong bùn.','Tuần tra một vòng lãnh địa đúng 6 ngày.','Đỉnh chuỗi thức ăn ngoài rạn, khiến đuối và cá không tụ một chỗ.','Đi trước nó một chặng trên vòng tuần tra.',['fish',{sh:'shark',c:'#e07a2a',c2:'#fff4e4',c3:'#1f1714',pat:'stripe',fin:'#c4601f',eye:'#ffd23a',whisk:1}],'Hổ × cá mập');
N(3,'lai','ruasanho','Rùa San Hô','Corallochelys antiqua','TV','Dài 3 m',0,'Mai là một rạn san hô thu nhỏ, đủ màu hồng, cam, tím; da xanh lam.','San hô trên mai lấy thức ăn thừa và che chắn cho rùa.','Bơi theo tuyến đường 80 năm không đổi.','Chở san hô con sang rạn mới.','Lập bản đồ các nhánh trên mai.',['quad',{L:1.65,H:.36,R:.36,neck:.5,up:.3,head:.4,hr:.17,tail:.35,c:'#3f8f9a',c2:'#d2f0e4',c3:'#1f5566',pat:'mottle',bare:1,flip:1,leg:.12,ec:'#152a30',shell:{c:'#2f6b78',c2:'#8fd0c4',top:'coral'}}],'Rùa × san hô');
// ---- DẠ KHUẨN
N(4,'tv','duongxi','Dương Xỉ Huyền','Nigrofilix thermalis','SX','Cao 3 m',0,'Tàu lá tím đen, mặt dưới có hàng ổ túi sáng lục lam.','Dùng hơi nóng từ khe đất để tạo đường.','Lá cuộn lại như tai voi khi đất nguội.','Chỗ nấp cho bọ, thức ăn của Thú Rễ Câm.','Đo nhiệt gốc cây trong một chu kỳ cuộn.',['palm',{h:.7,r:.16,c:'#3a2f4a',c3:'#1f1a2c',leaf:'#4a3a78',glow:'#5af0d8',n:15,FL:1.5}]);
N(4,'tv','thanhong','Hoa Than Hồng','Prunaflora ignea','SX','Cao 60 cm',2,'Cánh hoa đen như than, kẽ cánh rực đỏ cam như còn cháy.','Nhiệt độ giữa hoa lên tới 70 °C.','Nở khi có dòng dung nham gần mặt đất.','Lò sưởi cho sên và cóc; báo mạch nhiệt.','Đến gần bằng áo điều nhiệt cấp 2.',['bloom',{h:.45,n:8,layers:3,L:.78,W:.42,cup:.5,c:'#2a1a1e',c2:'#ff5a24',cen:'#ffc24a',glow:'#ff6a2a',ember:1,leaf:'#3a3040'}]);
N(4,'nam','sanholam','Nấm San Hô Lam','Ramaria cyanea','PH','Cao 50 cm',0,'Bụi nhánh lam sáng chuyển hồng ở ngọn, mềm như thạch.','Đổi màu theo độ axit của đất.','Vươn nhánh về phía có tiếng động.','Phân hủy mùn sâu, làm bản đồ đất sống cho người thám hiểm.','Lập bảng màu theo bốn loại đất.',['fungus',{t:'coral',c:'#3f6fe0',c2:'#ff9ad0',g:'#6fb0ff'}]);
N(4,'nam','choangsao','Nấm Choàng Sao','Astrovelum lucis','PH','Cao 90 cm',0,'Mũ tím than lấm tấm sao, buông màng lưới lam bạc phát sáng.','Lưới sáng theo từng đợt để gọi dơi tới.','Tan thành nước sau một đêm.','Đổi ánh sáng và mật lấy việc phát tán bào tử.','Ghi trọn một đợt sáng.',['fungus',{t:'veil',c:'#4a3f9a',c2:'#d8d0f4',net:'#8fd8ff',g:'#8fd8ff'}]);
N(4,'nam','namphao','Nấm Pháo','Bombardomyces','PH','Đường kính 40 cm',3,'Quả cầu tím hồng phủ gai mềm, khe nứt lộ ruột sáng vàng.','Nén khí trong ruột rồi bắn bào tử xa 30 m.','Nổ dây chuyền khi một quả bị chạm.','Mở khoảng trống cho rêu và nấm non.','Kích nổ bằng drone từ xa.',['fungus',{t:'puff',c:'#8a4a9a',c2:'#f0a0d8',g:'#ffd86a',n:7,spike:1}]);
N(4,'nam','rausu','Nấm Râu Thác','Hericium cascada','PH','Rộng 1 m',0,'Khối nấm trắng ngà buông hàng nghìn sợi như thác nước đóng băng.','Sợi nấm khuếch đại âm thanh yếu.','Rung lên khi có thú lớn đi cách đó 500 m.','Phân hủy gỗ hóa thạch, là chuông báo của rừng.','Dùng nó nghe được một bầy đang tới.',['fungus',{t:'beard',c:'#f4ecdc',c2:'#cfd8ff',c3:'#4a3a52'}]);
N(4,'dv','ngaiso','Ngài Trăng Khuyết','Lunactias umbra','TV','Sải cánh 60 cm',0,'Cánh lam nhạt đuôi dài thướt tha, đốm mắt hình trăng khuyết.','Con trưởng thành không có miệng, sống bằng mỡ dự trữ.','Bay theo ánh sáng của Nấm Choàng Sao.','Mang bào tử giữa các hố sâu.','Dựng một ngọn đèn giả làm nấm.',['butterfly',{c:'#e4dcf4',w1:'#8fd8e0',w2:'#b79cf0',w3:'#fff2a8'}]);
N(4,'lai','soinam','Sói Nấm','Mycolupus fidelis','AT','Dài 1,7 m',4,'Lông tím xám, vai và lưng mọc nấm sáng, mắt lục, bờm sợi trắng.','Bào tử trên lưng nối cả bầy thành một mạng cảm giác.','Một con thấy là cả bầy cùng biết.','Săn sên và nhím; bầy gieo nấm trên mỗi lối đi.','Quét hai con cùng lúc để thấy tín hiệu truyền.',['quad',{L:1.6,H:.98,R:.28,neck:.44,up:.52,head:.56,hr:.19,tail:.9,tr:.14,tup:-.2,c:'#5f5478',c2:'#b8a8cc',c3:'#2f2842',pat:'saddle',ears:.28,leg:.088,claw:1,fang:1,ec:'#6affb0',mane:'#d8d0ee',shrooms:'#6af0c8'}],'Sói × nấm');
N(4,'lai','cocden','Cóc Vườn Đèn','Bufofungus hortus','TA','Dài 50 cm',1,'Da sần tím nâu, lưng là vườn nấm đèn cam, bụng vàng nhạt.','Nấm trên lưng nhử bọ tới sát miệng.','Ngồi yên nhiều ngày, chỉ động lưỡi.','Kìm số bọ, giữ giống Nấm Nhịp Tim.','Đếm số bọ bị lừa trong một giờ.',['frog',{c:'#6b4a6e',c2:'#e8cf9a',c3:'#9a6a8a',eye:'#ffb52e',pad:'#a87a8a',shrooms:'#ffa04a',wart:1}],'Cóc × nấm đèn');
N(4,'lai','nhimphale','Nhím Pha Lê','Crystallinaceus','TV','Dài 45 cm',2,'Thân tròn tím nhạt, lưng là rừng tinh thể hồng lam trong suốt.','Tinh thể tích tia phóng xạ rồi phát sáng khi sợ.','Ăn rêu phóng xạ, thay gai mỗi năm.','Gai rụng thành mầm tinh thể trong hang.','Nhặt một chiếc gai rụng, không lấy từ con vật.',['quad',{L:1.15,H:.32,R:.33,neck:.2,up:.2,head:.46,hr:.17,tail:.12,c:'#9a86b4',c2:'#efe2f0',c3:'#6a5688',pat:'mottle',ears:.14,leg:.075,claw:1,ec:'#1a1020',crys:['#ff9ae0','#8fe0ff']}],'Nhím × tinh thể');
// ---- VÂN KHÔNG
N(5,'tv','senmay','Sen Mây','Nubilumbo sacra','SX','Lá rộng 6 m',0,'Đóa sen hồng phấn trên lá tròn mép cong, rễ buông như mưa.','Lá chứa khí ấm, nổi như thuyền.','Khép hoa khi gió vượt 100 km/giờ.','Bến đậu của chim và nơi hứng nước mưa.','Đứng trên lá qua một cơn mưa.',['lily',{c:'#f590b4',c2:'#fff0f2',pad:'#4f9f78',pad2:'#c4e4a0'}]);
N(5,'tv','bocanh','Bồ Công Anh Buồm','Taraxacum navigans','SX','Quả cầu rộng 3 m',0,'Quả cầu tơ trắng ánh vàng, mỗi hạt có một cánh buồm lụa.','Hạt chọn luồng gió bằng cách xoay buồm.','Tách hạt theo từng nhóm trong 9 ngày.','Trồng cây mới lên các đảo bóng khí.','Cưỡi theo một hạt từ lúc rời hoa.',['dande',{c:'#fff6e0',c2:'#f4c46a',st:'#7fae7a'}]);
N(5,'tv','chuongkhi','Nho Khí Cầu','Aerovitis pendula','SX','Chùm dài 2 m',0,'Chùm bóng tím hồng trong suốt nổi ngược lên trời.','Mỗi quả chứa khí nhẹ, cả chùm nâng được 5 kg.','Đứt cuống khi chín và bay đi gieo hạt.','Trái ngọt của Én Kiếm và Nai Mây.','Hái một chùm mà không để nó bay mất.',['grape',{c:'#a868d8',c2:'#ffd0ec',st:'#4f8a6a',n:13,big:1}]);
N(5,'nam','namdu','Nấm Dù','Parasolomyces volans','PH','Rộng 1,8 m',0,'Mũ dù đỏ cam đốm kem, viền tua, treo một bầu bào tử bên dưới.','Mũ bật mở khi rơi rồi cưỡi khí nóng bay lên lại.','Cả đàn trôi như đội nhảy dù.','Đón xác rơi giữa không trung và phân hủy.','Bám theo một chiếc qua hai lần lên xuống.',['fungus',{t:'para',c:'#e8583a',c2:'#ffeccc',g:'#ffc27a'}]);
N(5,'nam','keobong','Nấm Kẹo Bông','Saccharomyces nubis','PH','Rộng 1 m',0,'Khối bông xoắn hồng phấn và lam nhạt bám trên cành khô.','Kết từ hơi nước và đường của lá mục.','Tan khi gặp mưa rồi kết lại vào sáng hôm sau.','Tái chế lá rụng của đảo, nuôi Ốc Neo.','Theo dõi một lần tan và kết lại.',['fungus',{t:'cotton',c:'#ffb3d1',c2:'#bfe2ff',c3:'#7a5a48'}]);
N(5,'dv','cachuon','Cá Chuồn Mây','Exonubila gregaria','LO','Dài 40 cm',0,'Thân bạc lam, đôi vây ngực dài như cánh màu cầu vồng.','Lọc phù du qua mang, lượn 400 m không vỗ vây.','Đàn nghìn con phóng khỏi biển mây cùng lúc.','Nguồn mồi lớn cho Mèo Cú Mây và Rồng Ruy Băng.','Đón đúng điểm đàn phóng lên.',['fish',{sh:'fly',c:'#5f9fd0',c2:'#fff4ec',c3:'#2f5f9a',pat:'side',fin:'#ffb0c8',fin2:'#9fe8ff',eye:'#1a2430'}]);
N(5,'dv','chuonset','Chuồn Chuồn Sét','Fulgurodonata','AT','Sải cánh 80 cm',2,'Thân đồng đen khoang vàng điện, cánh khói có tia sáng chạy theo gân.','Tích điện khi vỗ cánh, phóng tia nhỏ để hạ mồi.','Bay thành vòng quanh Dây Leo Sét trước giông.','Kìm số ve, báo giông sớm.','Đếm số tia trong một phút.',['dragonfly',{c:'#e8c22e',c2:'#1f2430',w:'#e6ecff',v:'#5a6fd8',big:1}]);
N(5,'lai','naimay','Nai Mây','Cervinubes albus','TV','Cao vai 1,5 m, sải cánh 5 m',0,'Lông trắng ánh hồng, gạc như cành hoa, đôi cánh dài đuôi xanh.','Móng có đệm khí nên đi được trên lá Sen Mây.','Mùa đông cả đàn bay về phía nắng.','Mang phấn trên gạc giữa các đảo.','Để nó tự tới gần khi bạn ngồi yên.',['quad',{L:1.6,H:1.25,R:.28,neck:.75,up:.98,head:.4,hr:.145,tail:.35,c:'#ece2e2',c2:'#ffffff',c3:'#e8b4bc',pat:'spot',horn:'antler',hc:'#f29ab8',ears:.25,leg:.068,hoof:1,ec:'#3a5a9a',wing:{k:'feather',span:2,ch:.7,c:'#f4eef4',c2:'#8fc4f0'}}],'Nai × thiên nga');
N(5,'lai','meocu','Mèo Cú Mây','Strigifelis nimbus','AT','Dài 90 cm, sải cánh 2 m',2,'Lông xù lam xám, mặt tròn mắt vàng to, cánh cú vằn, đuôi bông.','Nhìn được chuyển động sau màn mây dày.','Ngủ thành cụm trên đảo, đi săn lúc giao nắng.','Bắt cá chuồn và ve, giữ đảo sạch.','Mang theo một con cá chuồn để làm quen.',['quad',{L:1.2,H:.6,R:.25,neck:.22,up:.75,head:.42,hr:.25,tail:1.05,tr:.17,tup:.5,c:'#7f93ad',c2:'#f4f0e8',c3:'#4a5c78',pat:'stripe',ears:.24,leg:.075,claw:1,ec:'#ffc62a',disc:'#eef2f6',wing:{k:'feather',span:1.35,ch:.5,c:'#6a80a0',c2:'#f2e8d8'}}],'Mèo × cú');
N(5,'lai','phuongcong','Phượng Công','Pavophoenix aurora','TA','Sải cánh 2,6 m',1,'Thân đỏ vàng, cổ xanh ngọc, đuôi công xòe rộng với mắt lông như mặt trời.','Lông đuôi phản quang, nhìn thấy từ cách 20 km.','Con trống dựng đuôi thành cầu vồng khi trời hửng sau bão.','Gieo hạt sen; tiếng gọi báo bão đã tan.','Chờ ngay sau một cơn bão.',['bird',{c:'#d8402a',c2:'#ffc24a',head:'#1f9a94',beak:'#f0b030',span:1.45,pairs:1,fan:['#2fae8c','#f4b83a','#3a3fa8'],nk:.32}],'Phượng × công');
const E2=`tresao chuonla ho Cành tre làm chỗ đậu
tresao huoureu ho Mầm tre cứu đói mùa khô
huoureu tresao an Ăn mầm tre
vuongmien cothu ks Hút nhựa từ rễ
bomun vuongmien cs Uống mật, xới đất cho hạt nảy
hamsoi bomun an Kẹp bọ đi lạc
hamsoi buomkinh an Bẫy bướm đậu nhầm
bacthang cothu ho Phân hủy cành chết, giảm gánh nặng cho cây
bacthang caocay ho Làm bậc thang leo cây
vayren bomun cs Cho bọ ăn, nhờ mang bào tử
vayren denlong ho Trả dưỡng chất cho đất quanh gốc hoa
saodat denlong ho Trả dưỡng chất từ lá mục
ruavuon saodat an Ăn nấm non
ruavuon denlong cs Chở hoa trên mai đi xa
echcanhla nhenman an Bắt nhện con
echcanhla amsuong cs Đẻ trong ấm, để lại đạm
chuonla buomkinh an Bắt bướm nhỏ
echcanhla chuonla an Đớp khi chuồn đậu
cubao caocay an Săn ban đêm
cubao echcanhla an Bắt trên cành
cubao baobong ct Chia ngày và đêm trên cùng lãnh địa
quayphong buomlua cs Cho mật, nhận thụ phấn
quayphong kienmat ho Nguồn mật dự trữ
binhnuoc tegiap ho Nước cuối mùa khô
binhnuoc choncanh ho Hốc cây làm trạm gác
longcong moxeng cs Dẫn chim tới gieo hạt
trungdat cochuong ho Biến phân thú thành đất tốt
trungdat tegiap an Phân hủy phân tê giáp
nammat bonglan ho Giữ đất cháy màu mỡ
buomlua nammat cs Đẻ trứng cạnh nấm, mang bào tử
moxeng nammat an Ăn mũ nấm
kienmat buomlua an Bắt sâu bướm
choncanh kienmat an Đào hũ mật
nguaung longcong cs Ăn cỏ, mang hạt đi xa
nguaung cochuong an Gặm cỏ non
sunhim linhduong an Săn theo đôi
sunhim nguaung an Vồ lúc ngựa lấy đà
sunhim soibom ct Tranh ao nước và con mồi
thonai quayphong an Gặm mầm hoa
soibom thonai an Rượt đuổi trên đồng
dieu4 thonai an Bắt thỏ non
cokinh caodoi cs Cho quả, nhờ gieo hạt
cokinh lacda ho Bóng mát buổi trưa
dasong chuotnhay ho Lá mọng cho nước
chuotnhay dasong an Gặm lá mọng
nuadem onghoang cs Mật đêm hội đổi lấy thụ phấn
nuadem caodoi cs Mật đêm đổi lấy thụ phấn
ngoccat langkinh cs Đổi khoáng lấy đường qua rễ
teteda ngoccat an Đào nấm bằng mũi
quediem lacda an Phân hủy xương và da
quediem hongcat ho Trả khoáng từ xương
thanlan bosuong an Bắt lúc sáng sớm
thanlan nuadem an Ăn cánh hoa tàn
ranguong thanlan an Phục kích bên đá
onghoang langkinh cs Thụ phấn xương rồng
onghoang hongcat cs Thụ phấn sau mưa
teteda onghoang an Phá tổ ong
meobocap chuotnhay an Rình trước hang
meobocap thanlan an Đánh bằng đuôi
meobocap bocap ct Tranh hang và con mồi
kenken teteda an Dọn xác
huebien tomden an Lọc tôm con và vụn
huebien sanhodien ho Giữ nước trong cho rạn
rongnho tomden ho Chỗ trú cho tôm non
ruasanho rongnho an Thức ăn chính
ruasanho sanhodien cs Chở san hô con sang nơi mới
cobang cangua ho Nơi giấu trứng
cobang taobang ho Dẫn ánh sáng lên cao
xuongkinh kinhbang an Phân hủy xương Kình
xuongkinh ongkhoi ho Nhả lưu huỳnh từ xương
chenbang taobang an Phân hủy tảo rụng
chenbang tomden ho Trạm nghỉ có bóng khí
saosan cuaquet an Rượt cua dưới đáy
saosan huebien an Ăn tay lông
calongden tomden an Nhử bằng đèn
calongden cangua an Nuốt khi lạc khỏi rong
cangua cobang an Tỉa mầm nhỏ trên lá
homap duoiloc an Săn đuối yếu
homap calongden an Vồ từ phía sau ánh đèn
homap luonsam ct Tránh nhau ở ranh giới rạn
cuaquet homap an Dọn xác
duongxi bocong ho Chỗ nấp dưới tàu lá
thure duongxi an Gặm lá non
thanhong sencuc ho Sưởi ấm giữa nền đất lạnh
thanhong cocden ho Hơi ấm để tiêu hóa
sanholam reuxa ho Nhả khoáng từ mùn sâu
sencuc sanholam an Gặm ngọn nhánh
choangsao doikm cs Mật và ánh sáng đổi lấy phát tán
choangsao ngaiso cs Ánh sáng dẫn đường, nhờ mang bào tử
namphao reuxa ho Mở khoảng trống cho rêu lan
namphao retdot ct Nổ làm sập hầm của rết
rausu thure ho Rung báo có thú săn
rausu namvom cs Nối chung mạng sợi ngầm
bongua ngaiso an Bắt khi ngài sà xuống
soinam sencuc an Vây theo bầy
soinam nhimphale an Lật ngửa để tránh gai
soinam namvom cs Gieo bào tử trên lối đi
retdot soinam ct Tranh con mồi trên mặt đất
cocden bocong an Đớp bằng lưỡi
cocden namnhip cs Nuôi nấm trên lưng, nhờ nấm nhử mồi
nhimphale reuxa an Ăn rêu, tích phóng xạ
namdoat cocden ks Nhiễm qua bọ bị ăn
senmay ocneo ho Bến nghỉ giữa các đảo
senmay naimay ho Chỗ đậu và nước mưa
naimay senmay cs Thụ phấn bằng gạc
bocanh bongkhi ho Gieo cây mới lên đảo
enkiem bocanh an Ăn hạt khi bay
chuongkhi enkiem cs Quả đổi lấy gieo hạt
chuongkhi naimay cs Quả đổi lấy gieo hạt
namdu suakhi an Phân hủy xác rơi
namdu phudu ho Rắc khoáng cho phù du
keobong bongkhi an Tái chế lá rụng
ocneo keobong an Liếm lớp đường
cachuon phudu an Lọc phù du
rongruy cachuon an Đón đàn phóng lên
meocu cachuon an Vồ giữa không trung
meocu vedien an Rỉa ve cho nhau
chuonset vedien an Bắt ve bằng tia điện
chuonset dayset cs Nạp điện, đuổi bọ ăn lá
duoibao naimay an Săn con lạc đàn
phuongcong senmay cs Ăn hạt và gieo hạt
phuongcong chuonset an Bắt chuồn chuồn khi trời tạnh
meocu enkiem ct Tranh đàn cá chuồn`.split('\n').map(l=>{const a=l.split(' ');return{a:a[0],b:a[1],t:a[2],x:a.slice(3).join(' ')}});
E.push(...E2);
