// Dữ liệu 6 thế giới, 60 loài. r: vai trò; d: độ nguy hiểm 0-5; m: [khuôn dựng, tham số]
const ROLES={SX:'Sinh vật sản xuất',TV:'Ăn thực vật',TA:'Ăn tạp',AT:'Săn mồi',LO:'Lọc thức ăn',PH:'Phân hủy, dọn xác',KS:'Ký sinh'};
const WORLDS=[
{id:'rung',n:'Thanh Lâm',t:'Rừng mưa nhiều tầng',sky:['#a9cdb0','#2f6b52'],ground:'#3c4f2a',prop:'fern',light:'#fff3d2',glow:0,
 env:'Trọng lực 0,9 g. Tán cây cao 90 m chắn gần hết ánh sáng, mưa mỗi chiều.',danger:'Tầm nhìn thấp, thú săn mồi ẩn mình, lũ quét.'},
{id:'thao',n:'Hoàng Phong',t:'Thảo nguyên gió lớn',sky:['#f6dfa4','#d08a4a'],ground:'#a58436',prop:'grass',light:'#ffe2ad',glow:0,
 env:'Gió thổi một chiều suốt nửa năm, cháy đồng cỏ theo mùa.',danger:'Bầy săn mồi, bão bụi, đàn thú lớn giẫm đạp.'},
{id:'sa',n:'Xích Sa',t:'Sa mạc hai mặt trời',sky:['#f7c79c','#b5533a'],ground:'#c4703f',prop:'rock',light:'#ffd9b0',glow:0,
 env:'Ngày 61 °C, đêm −18 °C. Nước chỉ có trong sương sớm và trong cơ thể sinh vật.',danger:'Sốc nhiệt, cát lún, nọc độc.'},
{id:'bang',n:'Băng Uyên',t:'Biển ngầm dưới lớp băng',sky:['#2f7f99','#06283d'],ground:'#28505c',prop:'vent',light:'#bfeaff',glow:1,
 env:'Biển sâu 40 km dưới 6 km băng. Năng lượng đến từ các miệng phun nhiệt.',danger:'Áp suất, giá lạnh, dòng xoáy, sinh vật phóng điện.'},
{id:'da',n:'Dạ Khuẩn',t:'Rừng nấm trên hành tinh không mặt trời',sky:['#4b3a6e','#120f26'],ground:'#2b2440',prop:'shroom',light:'#cdbcff',glow:1,
 env:'Hành tinh trôi tự do, tối vĩnh viễn. Sự sống dựa vào địa nhiệt và phóng xạ.',danger:'Bào tử xâm nhập giáp, thú săn theo âm thanh, phóng xạ.'},
{id:'van',n:'Vân Không',t:'Tầng mây của hành tinh khí',sky:['#f3c3ae','#4f7fba'],ground:null,prop:'cloud',light:'#fff1df',glow:0,
 env:'Không có mặt đất. Mọi loài phải nổi, bay hoặc bám vào đảo sinh vật.',danger:'Rơi vào tầng áp suất cao, sét, gió 300 km/giờ.'}];
const S=[
// ---- THANH LÂM
{id:'cothu',w:0,n:'Cổ Thụ Mẹ',l:'Matriarbor cava',r:'SX',s:'Cao 70–90 m',d:0,
 look:'Thân phình, rễ bạnh như vách tường, tán chia ba tầng. Vỏ nâu tím phủ rêu, có hốc lớn quanh gốc.',
 trait:'Trữ tới 40 tấn nước trong lõi xốp và nhả hơi ẩm vào mùa khô.',act:'Khi bị gặm lá, cây phát chất báo động qua rễ để các cây lân cận tăng vị đắng.',
 eco:'Loài trụ cột: tạo bóng râm, độ ẩm và chỗ ở cho phần lớn khu rừng.',scan:'Quét rễ, thân, tán; cắm cảm biến nước một ngày đêm.',
 m:['tree',{h:3.1,r:.34,bark:'#5b4338',leaf:['#2f6b35','#5c9440','#87b04c'],butt:7,tiers:3,vines:1}]},
{id:'amsuong',w:0,n:'Dây Ấm Sương',l:'Urceola nebulae',r:'SX',s:'Dài 6 m, ấm cao 40 cm',d:1,
 look:'Dây leo mang những chiếc ấm đỏ sọc xanh, nắp cong, miệng viền bóng như sáp.',
 trait:'Miệng ấm tiết mật trơn; dịch bên trong tiêu hóa côn trùng để lấy đạm.',act:'Đóng nắp khi mưa to, mở lại lúc rạng sáng.',
 eco:'Giữ số lượng côn trùng ổn định; ấm già thành vũng nước cho ốc.',scan:'Ghi hình một lần đóng nắp và một lần bắt mồi.',
 m:['pitcher',{c:'#a83a3f',c2:'#8fb04a',n:5}]},
{id:'denlong',w:0,n:'Hoa Đèn Lồng',l:'Lucerna silvestris',r:'SX',s:'Cao 1,2 m',d:0,
 look:'Hoa hình lồng đèn cam, cánh mỏng có gân, nhụy phát sáng dịu khi tối.',
 trait:'Ánh sáng chỉ bật khi mật đã đầy, báo cho loài thụ phấn biết.',act:'Nở theo từng đợt, cả thảm hoa sáng cùng lúc.',
 eco:'Nguồn mật và quả chính của tầng thấp.',scan:'Quan sát ban đêm, thu một mẫu phấn.',
 m:['lantern',{c:'#ee8a3a',c2:'#ffd68a',n:6}]},
{id:'huoureu',w:0,n:'Hươu Rêu',l:'Muscicervus viridis',r:'TV',s:'Cao vai 1,7 m',d:1,
 look:'Lông nâu ô liu, gạc rộng phủ rêu và hoa nhỏ, đốm sáng dọc lưng, chân thanh.',
 trait:'Rêu trên gạc sống cộng sinh, giúp ngụy trang và giữ ẩm.',act:'Đi theo đàn 5–9 con, con đầu đàn gõ móng báo nguy.',
 eco:'Tỉa cây non và mang bào tử rêu đi khắp rừng.',scan:'Bám theo đàn mà không làm chúng gõ móng quá hai lần.',
 m:['quad',{L:1.7,H:1.25,R:.33,neck:.75,up:.95,head:.42,hr:.15,tail:.3,c:'#7a6a3f',c2:'#cfc49a',c3:'#e6dfb4',pat:'spot',horn:'antler',hc:'#6f8f3c',ears:.26,leg:.09,hoof:1}]},
{id:'ocvom',w:0,n:'Ốc Vòm Lá',l:'Foliocochlea tecta',r:'TV',s:'Dài 60 cm',d:0,
 look:'Vỏ xoắn xanh ngọc xếp vảy như lá non, thân kem đốm nâu, mắt trên cuống dài.',
 trait:'Vảy vỏ chứa tảo, tự tạo một phần năng lượng dưới nắng.',act:'Ngủ trong ấm già của Dây Ấm Sương.',
 eco:'Dọn rêu và nấm mốc trên lá, giúp cây nhận đủ ánh sáng.',scan:'Quét vỏ dưới ánh sáng thường và tia cực tím.',
 m:['snail',{c:'#d8c9a0',c2:'#8d7446',shell:'#3f8f6c',shell2:'#b9d77c',scales:1}]},
{id:'buomkinh',w:0,n:'Bướm Kính Cửu Sắc',l:'Vitripapilio iris',r:'TV',s:'Sải cánh 35 cm',d:0,
 look:'Bốn cánh trong như kính màu, gân đen, đuôi cánh kéo dài; thân lông xanh thẫm.',
 trait:'Màu cánh đổi theo góc nhìn khiến kẻ săn khó đoán khoảng cách.',act:'Tụ thành cột xoáy trên thảm hoa lúc hoàng hôn.',
 eco:'Loài thụ phấn chính của Hoa Đèn Lồng và Cổ Thụ Mẹ.',scan:'Chụp đủ ba góc màu của cánh.',
 m:['butterfly',{c:'#1f3f55',w1:'#39b6b0',w2:'#e8678a',w3:'#f2c14e'}]},
{id:'caocay',w:0,n:'Cáo Cây Sáu Chân',l:'Hexavulpes arborea',r:'TA',s:'Dài 1,1 m kể cả đuôi',d:1,
 look:'Lông cam gạch, sáu chân ngắn có vuốt cong, tai lớn, đuôi xù dài vằn kem.',
 trait:'Đôi chân giữa chuyên bám cành, để hai chân trước hái quả.',act:'Giấu quả trong hốc cây rồi quên một phần.',
 eco:'Hạt trong kho quả bị quên mọc thành cây mới.',scan:'Tìm ba kho quả và một ổ con non.',
 m:['quad',{L:1.25,H:.6,R:.25,neck:.28,up:.55,head:.46,hr:.2,tail:1.45,tr:.2,tup:.8,c:'#c9652f',c2:'#f0dcb8',c3:'#f3e2c0',pat:'band',legs:3,ears:.36,leg:.085,claw:1}]},
{id:'baobong',w:0,n:'Báo Bóng Lá',l:'Umbrapardus foliatus',r:'AT',s:'Dài 2,4 m',d:5,
 look:'Thân dài xanh đen với hoa văn hình lá, vây lá dọc sống lưng, bốn mắt hổ phách.',
 trait:'Lông đổi sắc theo nền trong khoảng ba giây khi đứng yên.',act:'Săn đơn độc, rình trên cành thấp, bỏ cuộc nếu vồ trượt.',
 eco:'Đỉnh chuỗi thức ăn: giữ đàn hươu không gặm trụi cây non.',scan:'Dùng máy ảnh nhiệt; tàng hình ít nhất 20 giây.',
 m:['quad',{L:2,H:.85,R:.31,neck:.35,up:.35,head:.5,hr:.22,tail:1.5,tr:.07,tup:.35,c:'#24493f',c2:'#6f9170',c3:'#0e211d',pat:'leaf',ps:1.7,ears:.17,leg:.12,claw:1,eyes:4,ec:'#ffb52e',crest:'#4f8a4a',fang:1}]},
{id:'nhenman',w:0,n:'Nhện Dệt Màn',l:'Velaranea tectrix',r:'AT',s:'Sải chân 80 cm',d:3,
 look:'Thân tím than, bụng tròn hoa văn vàng, tám chân dài khoang sáng, tám mắt.',
 trait:'Tơ hút ẩm nên lưới đọng sương thành tấm màn lấp lánh.',act:'Rung lưới để đo trọng lượng con mồi trước khi tiến tới.',
 eco:'Kiềm chế bướm và bọ; lưới sương là chỗ uống của thú nhỏ.',scan:'Đo rung động của lưới từ xa, không chạm vào.',
 m:['arth',{body:[[-.62,.62,.42,.5],[.12,.5,.24,.3],[.42,.47,.17,.18]],legs:4,ll:1.35,lh:1,c:'#33284a',c2:'#e3b33d',pat:'spot',band:'#d9b65c',eyes:8,lr:.045}]},
{id:'bomun',w:0,n:'Bọ Thợ Mùn',l:'Humifaber laborans',r:'PH',s:'Dài 25 cm',d:0,
 look:'Mai đồng ánh lục có khía, hàm xúc rộng, sáu chân dẹt như xẻng.',
 trait:'Ruột chứa vi khuẩn biến gỗ mục thành mùn trong hai ngày.',act:'Lăn lá thành viên, nối nhau thành hàng dài.',
 eco:'Trả dưỡng chất từ xác và lá rụng về rễ cây.',scan:'Đi theo hàng bọ tới buồng ủ mùn.',
 m:['arth',{body:[[-.35,.42,.44,.62],[.32,.38,.3,.26],[.6,.34,.2,.2]],legs:3,ll:.62,lh:.5,c:'#3a6a4a',c2:'#b07a35',pat:'rib',mand:.4,horn:.4,ant:.35,lr:.06,gloss:1,elytra:1}]},
// ---- HOÀNG PHONG
{id:'cochuong',w:1,n:'Cỏ Chuông Gió',l:'Campanigramen ventus',r:'SX',s:'Cao 1–2 m',d:0,
 look:'Lá vàng óng, ngọn mang chùm quả rỗng hình chuông màu đồng.',trait:'Chuông rung ở tần số khác nhau tùy tốc độ gió.',
 act:'Gió đổi chiều thì cả cánh đồng đổi giọng trước khoảng một phút.',eco:'Nguồn thức ăn chính của thảo nguyên và là lời báo bão cho muôn loài.',scan:'Thu âm ở ba mức gió.',
 m:['grass',{c:'#d6a63c',c2:'#8f8a35',bell:'#a86a34',n:70}]},
{id:'odu',w:1,n:'Cây Ô Dù',l:'Umbracula plana',r:'SX',s:'Cao 14 m, tán rộng 25 m',d:0,
 look:'Thân xoắn đỏ nâu, tán phẳng mỏng nhiều lớp, gai trắng dài.',trait:'Tán nghiêng theo gió để không gãy, rễ ăn sâu 40 m.',
 act:'Tiết nhựa ngọt nuôi mối ở gốc.',eco:'Bóng râm duy nhất trong nhiều cây số, điểm hẹn của mọi loài.',scan:'Đặt camera dưới tán trọn một ngày.',
 m:['tree',{h:2.2,r:.17,bark:'#7d4a35',leaf:['#7d8a34','#a5a544','#5f7030'],flat:1,tiers:2,twist:1}]},
{id:'bonglan',w:1,n:'Bông Lăn',l:'Volvula errans',r:'SX',s:'Đường kính 50 cm–1,5 m',d:0,
 look:'Quả cầu cành cong rỗng ruột, bên trong giữ cụm hạt hồng.',trait:'Tự cắt gốc khi khô rồi lăn theo gió, vừa đi vừa rải hạt.',
 act:'Gặp nước thì mở bung và bén rễ trong một đêm.',eco:'Mở đường: cây đầu tiên mọc lại sau cháy.',scan:'Gắn thẻ định vị, theo dõi quãng lăn 1 km.',
 m:['tumble',{c:'#b98a4b',c2:'#e07a86'}]},
{id:'tegiap',w:1,n:'Tê Giáp Lưng Đồi',l:'Collirhinus gigas',r:'TV',s:'Cao vai 4,5 m, nặng 18 tấn',d:3,
 look:'Sáu chân cột, lưng gồ phủ mảng đất và cỏ, sừng mũi dẹt như lưỡi cày.',trait:'Lớp đất trên lưng chống nắng và là vườn di động.',
 act:'Húc đất tìm củ, để lại những hố trữ nước mưa.',eco:'Kỹ sư hệ sinh thái: hố của nó thành ao cho cả vùng.',scan:'Quét từ khoảng cách trên 30 m, tránh hướng gió.',
 m:['quad',{L:2.3,H:.85,R:.62,neck:.3,up:-.05,head:.75,hr:.3,tail:.5,c:'#7b6650',c2:'#a89273',c3:'#5c4a39',pat:'mottle',legs:3,leg:.2,hoof:1,horn:'plow',hc:'#d8cba8',ears:.17,hill:'#96943f'}]},
{id:'linhduong',w:1,n:'Linh Dương Buồm',l:'Velantilope celer',r:'TV',s:'Cao vai 1,3 m',d:0,
 look:'Thân thon màu mật, bụng trắng, sừng xoắn, cánh buồm da cam dựng trên lưng.',trait:'Dựng buồm để tản nhiệt hoặc nhờ gió đẩy khi chạy.',
 act:'Đàn chạy theo hình chữ V, thay nhau dẫn đầu.',eco:'Con mồi chính của thú săn, tỉa cỏ giúp đồng cỏ đâm chồi.',scan:'Quét khi buồm dựng và khi buồm xếp.',
 m:['quad',{L:1.5,H:1.2,R:.27,neck:.6,up:.9,head:.4,hr:.13,tail:.35,c:'#c98d48',c2:'#f5e8cc',c3:'#6d4425',pat:'side',horn:'spiral',hc:'#3f3027',ears:.22,leg:.065,hoof:1,sail:'#e5743a'}]},
{id:'moxeng',w:1,n:'Chim Chạy Mỏ Xẻng',l:'Palacursor altus',r:'TA',s:'Cao 2,3 m',d:2,
 look:'Thân lông xù xám xanh, chân dài đỏ, mỏ dẹt như xẻng, mào lông dựng.',trait:'Mỏ cảm nhận rung động của mối và củ dưới 50 cm đất.',
 act:'Đào tổ chung, con trống ấp trứng.',eco:'Xới đất, phát tán hạt, giữ số lượng mối.',scan:'Tìm tổ chung, đếm trứng mà không chạm.',
 m:['runner',{c:'#6d8794',c2:'#e9e2cf',leg:'#b8483a',beak:'#d99a3c'}]},
{id:'soibom',w:1,n:'Sói Bờm Gió',l:'Aerolupus gregarius',r:'AT',s:'Dài 1,8 m',d:4,
 look:'Lông xám tro, bờm dài đỏ gạch dựng từ gáy tới lưng, chân cao, mõm hẹp.',trait:'Bờm đo hướng gió để cả bầy luôn tiếp cận ngược gió.',
 act:'Bầy 6–12 con, đổi vai người đuổi và người chặn.',eco:'Loại bỏ con yếu bệnh, giữ đàn ăn cỏ luôn di chuyển.',scan:'Ghi trọn một cuộc săn từ trên cao bằng drone.',
 m:['quad',{L:1.6,H:.98,R:.27,neck:.42,up:.5,head:.55,hr:.18,tail:.8,tr:.12,tup:-.3,c:'#77706a',c2:'#cfc4b2',c3:'#3c3533',pat:'saddle',ears:.27,leg:.085,claw:1,mane:'#a8462f',fang:1,ec:'#f0c23b'}]},
{id:'dieu4',w:1,n:'Diều Bốn Cánh',l:'Tetraptornis milvus',r:'PH',s:'Sải cánh 3,2 m',d:2,
 look:'Bốn cánh lông nâu đỏ viền kem, đầu trắng, mỏ móc vàng, đuôi chẻ.',trait:'Cặp cánh sau làm bánh lái, giúp đứng yên trong gió mạnh.',
 act:'Bay vòng trên nơi có xác, vô tình chỉ đường cho sói.',eco:'Dọn xác trước khi mầm bệnh lan ra đàn thú.',scan:'Quét khi chim đang đứng gió.',
 m:['bird',{c:'#7c4a2e',c2:'#ecdcb9',head:'#f4efe2',beak:'#e0a42e',span:1.55,pairs:2,fork:1}]},
{id:'moithap',w:1,n:'Mối Tháp',l:'Turritermes architectus',r:'PH',s:'Thợ dài 3 cm, tháp cao 7 m',d:1,
 look:'Thân kem trong, đầu hổ phách lớn, hàm cong; sống trong tháp đất có ống thông gió.',trait:'Tháp giữ nhiệt độ lệch không quá 1 °C cả ngày.',
 act:'Trồng nấm bằng cỏ khô trong buồng tối.',eco:'Phân giải cỏ khô; tháp bỏ hoang thành hang cho Chồn Canh Gác.',scan:'Thả drone siêu nhỏ vào ống thông gió.',
 m:['arth',{body:[[-.6,.36,.33,.62],[.1,.34,.2,.24],[.45,.36,.27,.3]],legs:3,ll:.6,lh:.45,c:'#ecd7ab',c2:'#a85d22',pat:'ring',mand:.42,ant:.55,lr:.04,headc:'#b8691f',gloss:1,mound:1}]},
{id:'choncanh',w:1,n:'Chồn Canh Gác',l:'Vigilictis socialis',r:'TA',s:'Dài 55 cm',d:0,
 look:'Thân thon vàng cát, sọc đen quanh mắt, đuôi mảnh, thường đứng trông xa.',trait:'Có tiếng kêu riêng cho từng loại kẻ thù.',
 act:'Thay phiên gác; loài khác cũng nghe theo tiếng báo động.',eco:'Ăn mối, đào hang, làm hệ thống báo động chung.',scan:'Thu đủ bốn tiếng báo động khác nhau.',
 m:['quad',{L:1.35,H:.42,R:.2,neck:.42,up:1.05,head:.36,hr:.14,tail:.95,tr:.06,tup:.3,c:'#c7a160',c2:'#f1e3c2',c3:'#5b4128',pat:'stripe',ears:.1,leg:.06,claw:1,mask:1}]},
// ---- XÍCH SA
{id:'langkinh',w:2,n:'Xương Rồng Lăng Kính',l:'Prismacereus lucens',r:'SX',s:'Cao 5 m',d:1,
 look:'Thân trụ khía lục xám, trên đỉnh và nách cành mọc chùm tinh thể muối màu lam.',trait:'Tinh thể tán xạ nắng, làm thân mát hơn không khí 15 °C.',
 act:'Rỉ nước muối loãng vào lúc rạng sáng.',eco:'Trạm nước và bóng râm; nuôi phần lớn thú nhỏ.',scan:'Đo nhiệt ba lần trong ngày.',
 m:['cactus',{c:'#5f8463',c2:'#8fae7c',cry:'#7fc7dd'}]},
{id:'hongcat',w:2,n:'Hồng Cát Ngủ',l:'Rosarena dormiens',r:'SX',s:'Rộng 30 cm',d:0,
 look:'Lá mọng xếp hình hoa hồng, tím ở gốc, viền san hô, phủ phấn trắng.',trait:'Khô giòn suốt 12 năm vẫn sống lại sau một cơn mưa.',
 act:'Cuộn chặt ban ngày, mở ra trong đêm.',eco:'Rau tươi của sa mạc sau mỗi trận mưa.',scan:'Tưới nước và quay lại toàn bộ quá trình nở.',
 m:['rosette',{c:'#7d5f86',c2:'#ee8b78'}]},
{id:'diaydong',w:2,n:'Địa Y Đồng',l:'Cuprolichen saxi',r:'SX',s:'Mảng rộng tới 3 m',d:0,
 look:'Mảng vảy tròn xếp chồng trên đá, xanh đồng gỉ và cam cháy.',trait:'Hút khoáng từ đá, tạo vỏ giữ ẩm cho cát.',
 act:'Lớn 1 mm mỗi năm; mảng lớn nhất đã nghìn tuổi.',eco:'Khởi đầu chuỗi thức ăn, ngăn cát bay.',scan:'Lấy mẫu mép mảng, không giẫm lên.',
 m:['lichen',{c:'#4fa08c',c2:'#e08a3c'}]},
{id:'lacda',w:2,n:'Lạc Đà Ba Bướu',l:'Trigibbus viator',r:'TV',s:'Cao 2,8 m',d:1,
 look:'Lông cát sáng, ba bướu lệch cỡ, mi dài ba lớp, bàn chân xòe như giày tuyết.',trait:'Mỗi bướu giữ một thứ: mỡ, nước và muối.',
 act:'Nhớ đường tới nguồn nước qua nhiều thế hệ.',eco:'Đường mòn của đàn mang hạt đi hàng trăm cây số.',scan:'Đi cùng đàn từ giếng này tới giếng kia.',
 m:['quad',{L:1.75,H:1.4,R:.4,neck:.95,up:.75,head:.45,hr:.15,tail:.5,c:'#cfa36a',c2:'#ecd5a8',c3:'#a67843',pat:'mottle',ears:.13,leg:.1,pad:1,humps:3}]},
{id:'bosuong',w:2,n:'Bọ Hứng Sương',l:'Roricapta stans',r:'PH',s:'Dài 6 cm',d:0,
 look:'Mai đen nổi hạt trắng như ngọc, chân sau dài để chổng lưng đón sương.',trait:'Hạt trên mai hút hơi nước, rãnh dẫn nước về miệng.',
 act:'Mỗi sáng hàng nghìn con xếp hàng trên sống cồn cát.',eco:'Đưa nước và mùn từ xác khô vào chuỗi thức ăn.',scan:'Chụp cận cảnh giọt nước lăn trên mai.',
 m:['arth',{body:[[-.38,.62,.42,.6],[.27,.42,.28,.26],[.52,.34,.18,.18]],legs:3,ll:.8,lh:.55,c:'#26262e',c2:'#e9eef0',pat:'none',beads:'#dff1f5',ant:.3,lr:.045,gloss:1,elytra:1}]},
{id:'chuotnhay',w:2,n:'Chuột Nhảy Tai Buồm',l:'Saltomys velarius',r:'TA',s:'Thân 12 cm, đuôi 20 cm',d:0,
 look:'Thân tròn hồng cát, tai khổng lồ có mạch máu, chân sau dài, đuôi có chùm lông.',trait:'Tai tản nhiệt và nghe được tiếng bò dưới cát.',
 act:'Nhảy xa 3 m, đổi hướng giữa không trung bằng đuôi.',eco:'Con mồi phổ biến nhất; chôn hạt nên giúp cây mọc.',scan:'Dùng máy quay chậm để chụp cú nhảy.',
 m:['hopper',{c:'#d99b72',c2:'#f8e6cf',ear:'#e88f7d'}]},
{id:'bocap',w:2,n:'Bò Cạp Thủy Tinh',l:'Hyaloscorpio radians',r:'AT',s:'Dài 70 cm',d:4,
 look:'Giáp trong màu hổ phách, thấy bóng nội tạng; càng lớn, đuôi mang túi nọc sáng.',trait:'Giáp phát sáng lục dưới tia cực tím.',
 act:'Cuộn đuôi làm đèn nhử côn trùng ban đêm.',eco:'Săn chuột và bọ, là mồi cho Rắn Gương.',scan:'Quét bằng tia cực tím từ sau lưng.',
 m:['arth',{body:[[-.55,.34,.27,.42],[-.1,.36,.32,.42],[.35,.34,.26,.3]],legs:4,ll:.75,lh:.5,c:'#d08a32',c2:'#f3c777',pat:'ring',claws:.62,sting:1.35,stc:'#7dffb0',glass:1,lr:.045}]},
{id:'giuncay',w:2,n:'Giun Cày Cát',l:'Arator profundus',r:'LO',s:'Dài 25 m',d:3,
 look:'Thân đốt đỏ đất, miệng xòe tám thùy lót lông lọc màu kem.',trait:'Lọc vi sinh vật từ cát, thải ra cát tơi giàu khoáng.',
 act:'Trồi lên khi áp suất giảm trước bão.',eco:'Cày đất sâu, đưa hơi ẩm lên cho rễ cây.',scan:'Đặt ba máy đo địa chấn để đoán chỗ trồi.',
 m:['worm',{c:'#9c4a37',c2:'#d98d66',mouth:'#f0d9b5'}]},
{id:'ranguong',w:2,n:'Rắn Gương',l:'Speculophis fallax',r:'AT',s:'Dài 4 m',d:5,
 look:'Vảy bạc phản chiếu nền cát, mang bạnh hoa văn đồng, lưỡi xanh.',trait:'Vảy phản chiếu nên gần như vô hình giữa trưa.',
 act:'Dùng ảo ảnh nhiệt để che chuyển động khi tiến gần.',eco:'Kẻ săn mồi đỉnh của cồn cát.',scan:'Tìm bằng cảm biến nhiệt lúc bình minh.',
 m:['snake',{c:'#b9bcc0',c2:'#efe6d8',c3:'#b0683a',metal:1,hood:1}]},
{id:'kenken',w:2,n:'Kền Kền Cổ Lửa',l:'Ignivultur sacer',r:'PH',s:'Sải cánh 2,9 m',d:2,
 look:'Lông xám tro, cổ trụi đỏ rực, vòng lông trắng, mỏ khoằm sẫm.',trait:'Dịch vị diệt được hầu hết mầm bệnh và nọc độc.',
 act:'Thả xương từ trên cao xuống đá để lấy tủy.',eco:'Dọn xác, đưa khoáng từ xương về đất.',scan:'Tìm bãi đá đập xương.',
 m:['bird',{c:'#57535a',c2:'#8f8789',head:'#d8472b',beak:'#4a3a33',span:1.6,pairs:1,ruff:'#f2ece0',nk:.35}]},
// ---- BĂNG UYÊN
{id:'ongkhoi',w:3,n:'Ống Khói Sống',l:'Fumitubus vivens',r:'SX',s:'Cao 3 m',d:1,
 look:'Cụm ống trắng ngà vươn quanh miệng phun, đầu xòe mào lông đỏ thắm.',trait:'Vi khuẩn trong thân biến lưu huỳnh thành đường.',
 act:'Rụt mào trong 0,1 giây khi nước rung.',eco:'Nền của chuỗi thức ăn, thay vai trò của cây xanh.',scan:'Tiếp cận chậm để mào không rụt.',
 m:['tubes',{c:'#e8dfca',c2:'#c9293f',n:13}]},
{id:'taobang',w:3,n:'Tảo Trần Băng',l:'Glacialga pendula',r:'SX',s:'Dài 12 m',d:0,
 look:'Dải lụa xanh ngọc treo ngược từ trần băng, mép lượn, có hạt sáng.',trait:'Dùng ánh sáng yếu lọt qua vết nứt băng.',
 act:'Cuộn lên khi có dòng nước ấm.',eco:'Đồng cỏ lộn ngược nuôi tôm và cá con.',scan:'Bơi dọc theo dải từ ngọn tới gốc.',
 m:['kelp',{c:'#2f9d86',c2:'#a7f0c9'}]},
{id:'sanhodien',w:3,n:'San Hô Điện',l:'Electrocorallum ramosum',r:'SX',s:'Cao 2 m',d:3,
 look:'Nhánh tím phân đôi liên tục, đầu nhánh xanh sáng, thân có vân trắng.',trait:'Tạo điện từ chênh lệch nhiệt giữa hai dòng nước.',
 act:'Phóng điện theo nhịp, cả rạn nhấp nháy như sóng.',eco:'Vườn ươm cá con; xung điện dẫn đường cho Kình Băng.',scan:'Đo nhịp phóng điện, quét giữa hai nhịp.',
 m:['coral',{c:'#6b4a9a',tip:'#6ff0ff'}]},
{id:'tomden',w:3,n:'Tôm Đèn',l:'Lucicaris grex',r:'TV',s:'Dài 9 cm',d:0,
 look:'Thân cong trong suốt ánh hồng, dãy đốm lam dưới bụng, râu rất dài.',trait:'Bụng sáng xóa bóng của mình khi nhìn từ dưới lên.',
 act:'Đàn hàng triệu con lên xuống theo thủy triều.',eco:'Mắt xích nối tảo với mọi loài lớn.',scan:'Đếm mật độ đàn bằng sóng âm.',
 m:['shrimp',{c:'#f0a08e',c2:'#ffe0d2',gl:'#57d4ff'}]},
{id:'duoiloc',w:3,n:'Cá Đuối Lọc Sáng',l:'Cribromanta lucida',r:'LO',s:'Sải vây 5 m',d:0,
 look:'Thân dẹt xanh lam, bụng trắng, hai thùy đầu cuộn, hoa văn sáng trên lưng.',trait:'Hoa văn lưng là dấu nhận dạng riêng từng con.',
 act:'Lộn vòng liên tục qua đàn tôm để gom mồi.',eco:'Điều tiết đàn tôm, rải dưỡng chất ở tầng giữa.',scan:'Chụp hoa văn lưng của ba cá thể.',
 m:['manta',{c:'#1f5f8a',c2:'#e8f3f3',gl:'#7ff3ea',span:1.7}]},
{id:'suathuy',w:3,n:'Sứa Thủy Tinh',l:'Vitromedusa regalis',r:'AT',s:'Chuông rộng 1,5 m',d:3,
 look:'Chuông trong viền lam, bốn cơ quan hồng bên trong, tua mảnh dài 10 m.',trait:'Tua tự rụng và tiếp tục chích khi bị tấn công.',
 act:'Trôi thụ động, co bóp theo nhịp 8 giây.',eco:'Ăn tôm và cá con; xác sứa nuôi tầng đáy.',scan:'Quét từ phía trên chuông, giữ cách 4 m.',
 m:['jelly',{c:'#a8e4f2',c2:'#f08fb8',ten:18,R:.8}]},
{id:'kinhbang',w:3,n:'Kình Băng',l:'Glaciocetus cantor',r:'LO',s:'Dài 38 m',d:2,
 look:'Thân xanh thẫm, trán có mỏm giáp phá băng, bụng rãnh trắng, vây dài.',trait:'Tiếng hát 12 Hz truyền 900 km và làm nứt băng.',
 act:'Mở lỗ thở trên trần băng, giữ thông khí cho cả vùng.',eco:'Xác Kình nuôi đáy biển suốt 50 năm.',scan:'Ghi một bài hát trọn vẹn.',
 m:['whale',{c:'#24506b',c2:'#dce9ea',helm:'#9ec3cf'}]},
{id:'luonsam',w:3,n:'Lươn Sấm',l:'Tonitranguis abyssi',r:'AT',s:'Dài 6 m',d:5,
 look:'Thân đen lam mảnh, vây lưng liền dải, sọc điện vàng chanh, hàm răng kim.',trait:'Phóng 1.200 V, đủ làm giáp mất nguồn vài giây.',
 act:'Nạp điện nhờ cọ mình vào San Hô Điện.',eco:'Săn cá đuối non và mực, giữ rạn không bị ăn trụi.',scan:'Bật lớp cách điện, quét sau khi lươn vừa phóng.',
 m:['snake',{c:'#16283c',c2:'#3d6078',c3:'#d8f04a',swim:1,fin:'#2f8fa0',gl:'#e4ff5a'}]},
{id:'cuaquet',w:3,n:'Cua Quét Đáy',l:'Everricancer fundi',r:'PH',s:'Mai rộng 60 cm',d:1,
 look:'Mai cam sần gai, mắt cuống, càng to nhỏ lệch nhau, chân lông như chổi.',trait:'Lông chân giữ vi khuẩn phân giải xác.',
 act:'Kéo đến theo mùi, xếp vòng quanh xác theo cỡ.',eco:'Dọn xác, trả dưỡng chất về miệng phun.',scan:'Theo dõi một xác lớn trong ba ngày.',
 m:['crab',{c:'#d9683a',c2:'#f4d3a4'}]},
{id:'mucbong',w:3,n:'Mực Bóng Đêm',l:'Nocteuthis larva',r:'AT',s:'Dài 9 m',d:4,
 look:'Áo nhung đỏ đen, vây tim, mắt lam to như đĩa, tám tay có màng, hai tua dài.',trait:'Phun mực phát sáng thay vì mực đen.',
 act:'Xòe màng làm mái che, chờ tôm chui vào chỗ tối.',eco:'Săn cá đuối non và Tôm Đèn; là đối thủ của Lươn Sấm.',scan:'Tắt đèn giáp, dùng sóng âm.',
 m:['squid',{c:'#5a1f33',c2:'#b04a5a',eye:'#7fd8ff'}]},
// ---- DẠ KHUẨN
{id:'namvom',w:4,n:'Nấm Vòm Trời',l:'Caelofungus maximus',r:'PH',s:'Cao 45 m',d:0,
 look:'Mũ rộng tím lam đốm sáng, phiến nấm lục lam rực bên dưới, thân ngà có vòng.',trait:'Sợi nấm nối ngầm mọi cây nấm trong bán kính 30 km.',
 act:'Mưa bào tử sáng rơi đều sau mỗi trận động đất.',eco:'Trụ cột: phân giải xác, chia dưỡng chất và là ánh sáng của rừng.',scan:'Leo tới phiến nấm, lần theo sợi ngầm.',
 m:['shroom',{h:2.3,R:1.35,c:'#5b57a8',c2:'#e6ddec',gl:'#58f0d0',n:1,spots:1}]},
{id:'namnhip',w:4,n:'Nấm Nhịp Tim',l:'Cordimyces pulsans',r:'SX',s:'Cao 60 cm',d:1,
 look:'Cụm mũ chuông hồng san hô, sáng tối đều đặn như nhịp thở.',trait:'Hấp thu nhiệt đất; nhịp nhanh lên khi sắp có động đất.',
 act:'Cả cụm đồng bộ nhịp trong vài phút.',eco:'Nguồn thức ăn chính, đồng thời báo động đất.',scan:'Đo nhịp trước và sau một cơn rung.',
 m:['shroom',{h:1,R:.42,c:'#e8627c',c2:'#ffe1d6',gl:'#ff8f9c',n:9,bell:1,pulse:1}]},
{id:'reuxa',w:4,n:'Rêu Phóng Xạ',l:'Radiobryum nigrum',r:'SX',s:'Dày 15 cm',d:2,
 look:'Thảm đệm đen nhung, ngọn chồi vàng lục sáng như than hồng.',trait:'Sắc tố đen biến tia phóng xạ thành năng lượng.',
 act:'Lan dần về phía quặng, để lại đất an toàn hơn.',eco:'Sinh vật sản xuất chính, làm sạch phóng xạ.',scan:'Mang tấm chắn, đo liều ở rìa và giữa thảm.',
 m:['moss',{c:'#1d1a26',gl:'#c6f24a'}]},
{id:'bocong',w:4,n:'Bọ Cõng Nấm',l:'Mycophorus hortulanus',r:'TV',s:'Dài 40 cm',d:0,
 look:'Mai xám tím lõm như chậu cây, trên lưng mọc vườn nấm nhỏ nhiều màu.',trait:'Trồng nấm bằng phân của mình, ăn phần mũ già.',
 act:'Trao đổi giống nấm khi gặp bầy khác.',eco:'Gieo nấm tới nơi mới, giữ giống nấm hiếm.',scan:'Liệt kê các giống nấm trên lưng năm con.',
 m:['arth',{body:[[-.3,.48,.46,.66],[.4,.42,.3,.28],[.68,.38,.19,.2]],legs:3,ll:.66,lh:.52,c:'#5c5470',c2:'#a79bb8',pat:'rib',ant:.45,lr:.065,garden:1,eyec:'#ffd27a'}]},
{id:'sencuc',w:4,n:'Sên Cực Quang',l:'Aurolimax serena',r:'TV',s:'Dài 90 cm',d:1,
 look:'Thân mềm lam tím, mép váy lượn sáng đổi màu, chùm mang như lông vũ trên lưng.',trait:'Giữ lại chất phát sáng của nấm đã ăn để dọa kẻ thù.',
 act:'Để lại vệt nhớt sáng trong nhiều giờ.',eco:'Vệt nhớt là đường dẫn bào tử và chỉ lối cho Dơi.',scan:'Lần theo vệt sáng ngược về điểm xuất phát.',
 m:['slug',{c:'#4d4fb0',c2:'#c48af0',gl:'#5cf0c4'}]},
{id:'doikm',w:4,n:'Dơi Không Mắt',l:'Anophtera echonis',r:'TA',s:'Sải cánh 1,4 m',d:1,
 look:'Mặt phẳng không mắt, tai xếp hình hoa, cánh da tím mỏng thấy gân sáng.',trait:'Vẽ bản đồ 3D bằng âm vang chính xác tới 2 mm.',
 act:'Treo dưới mũ Nấm Vòm Trời thành đàn nghìn con.',eco:'Ăn bọ, mang bào tử giữa các rừng nấm.',scan:'Tắt mọi động cơ, thu sóng siêu âm.',
 m:['bat',{c:'#5a4766',c2:'#c79ab8',wing:'#8a5c9e'}]},
{id:'bongua',w:4,n:'Bọ Ngựa Đèn Nhử',l:'Fallomantis lampas',r:'AT',s:'Cao 1,1 m',d:4,
 look:'Thân mảnh như cuống nấm, đầu tam giác, càng gai gập, đèn nhử hình nấm trên trán.',trait:'Đèn nhử bắt chước đúng nhịp của Nấm Nhịp Tim.',
 act:'Đứng yên giữa cụm nấm hàng giờ.',eco:'Săn sên, bọ và dơi non; buộc con mồi phải đổi tuyến kiếm ăn.',scan:'Tìm cụm nấm có một nhịp bị lệch.',
 m:['mantis',{c:'#a98fb0',c2:'#e9cfe0',gl:'#ff8f9c'}]},
{id:'retdot',w:4,n:'Rết Trăm Đốt',l:'Centurio subterrae',r:'AT',s:'Dài 5 m',d:5,
 look:'Giáp đốt nâu đen viền đỏ, hàng chục chân vàng sáng, hàm cong, râu dài.',trait:'Nghe rung động qua từng chân, định vị trong bóng tối hoàn toàn.',
 act:'Đi dưới lớp mùn, chỉ trồi đầu khi tấn công.',eco:'Kẻ săn mồi đỉnh trên mặt đất, đào hầm thoáng khí.',scan:'Đứng yên trên đá, dùng mồi âm thanh.',
 m:['centi',{c:'#3a2630',c2:'#b8362f',leg:'#f0b648'}]},
{id:'thure',w:4,n:'Thú Rễ Câm',l:'Radicotherium mutum',r:'TV',s:'Cao vai 3 m',d:2,
 look:'Thân đồ sộ da như vỏ cây xám, không mắt, chùm râu rễ quanh mõm, đốm nấm trên vai.',trait:'Râu rễ cắm vào đất để đọc tín hiệu của mạng nấm.',
 act:'Di cư theo nhiệt ngầm, đi cả đời không phát tiếng kêu.',eco:'Bữa ăn và bãi phân của nó định hình rừng nấm.',scan:'Đọc bằng máy địa chấn, không dùng đèn.',
 m:['quad',{L:1.9,H:1.05,R:.52,neck:.4,up:.1,head:.6,hr:.27,tail:.7,tr:.12,c:'#6b6272',c2:'#9c91a0',c3:'#45404f',pat:'bark',leg:.17,hoof:1,noeye:1,beard:'#c9b9c2',shrooms:'#58f0d0'}]},
{id:'namdoat',w:4,n:'Nấm Đoạt Hồn',l:'Tyrannomyces cordis',r:'KS',s:'Sợi cao 20 cm',d:3,
 look:'Xác bọ khô bị những cuống nấm đỏ cam xuyên qua, đầu cuống nở túi bào tử.',trait:'Điều khiển vật chủ leo cao trước khi nở.',
 act:'Mỗi chủng chỉ nhiễm một loài.',eco:'Loài nào quá đông sẽ bị nhiễm nhiều, nhờ đó giữ đa dạng.',scan:'Niêm kín giáp, đốt mẫu sau khi quét.',
 m:['arth',{body:[[-.35,.4,.4,.58],[.3,.36,.27,.26],[.55,.3,.18,.18]],legs:3,ll:.62,lh:.4,c:'#5b5146',c2:'#857a68',pat:'mottle',ant:.3,lr:.05,fungus:'#ff6a3a'}]},
// ---- VÂN KHÔNG
{id:'bongkhi',w:5,n:'Rừng Bóng Khí',l:'Aerosilva natans',r:'SX',s:'Đảo rộng tới 2 km',d:0,
 look:'Chùm bóng xanh ngọc chứa khí, giữa là thảm rễ đan, dưới buông rễ dài.',trait:'Tự tạo khí hydro để nổi, chỉnh độ cao theo nắng.',
 act:'Các đảo va nhau rồi đan rễ thành đảo lớn.',eco:'Mặt đất duy nhất của Vân Không: nơi đậu, đẻ và trú bão.',scan:'Khoan mẫu bóng, bịt lại ngay sau đó.',
 m:['bulbs',{c:'#7fc4a4',c2:'#e9f5c8',root:'#8a6a4c'}]},
{id:'phudu',w:5,n:'Phù Du Mây',l:'Nubiplankton aureum',r:'SX',s:'Hạt 2 mm, đám dài 100 km',d:0,
 look:'Vô số hạt vàng hồng có cánh tơ, nhìn xa như dải mây ráng chiều.',trait:'Quang hợp và hút hơi nước để giữ độ cao.',
 act:'Nở rộ sau bão nhờ bụi khoáng cuốn lên.',eco:'Đồng cỏ của bầu trời; nuôi mọi loài lọc.',scan:'Bay xuyên đám với lưới lọc mở.',
 m:['plankton',{c:'#f7c46a',c2:'#f09a94'}]},
{id:'dayset',w:5,n:'Dây Leo Sét',l:'Fulguravitis captans',r:'SX',s:'Dài 80 m',d:3,
 look:'Dây đen bóng xoắn, gai đồng dựng, lá xanh lam, hoa trắng chỉ nở khi có sét.',trait:'Dẫn sét vào mô trữ điện để sống nhiều tuần.',
 act:'Vươn lên vùng mây giông, thu lại khi trời quang.',eco:'Che chắn đảo bóng khỏi sét; mật hoa nuôi Én Kiếm.',scan:'Chờ một cú sét, quét lúc hoa vừa nở.',
 m:['vine',{c:'#2c3340',c2:'#4f86c6',fl:'#ffffff',th:'#c98a4a'}]},
{id:'voimay',w:5,n:'Cá Voi Mây',l:'Nubicetus placidus',r:'LO',s:'Dài 60 m',d:1,
 look:'Thân trắng ngà ánh hồng, lưng phồng túi khí, vây rộng như cánh, râu lọc dài.',trait:'Hít khí ấm để nổi, thở ra để chìm.',
 act:'Mẹ con bay kề nhau, hát bằng túi khí.',eco:'Phân của nó gieo khoáng cho Phù Du Mây.',scan:'Đáp nhẹ lên lưng, đếm loài đi kèm.',
 m:['whale',{c:'#c98d92',c2:'#fbe9d8',sky:1,fin:'#d8a09a'}]},
{id:'suakhi',w:5,n:'Sứa Khí Cầu',l:'Aerostatum medusa',r:'AT',s:'Bóng rộng 4 m',d:3,
 look:'Bóng khí cam sọc kem như khinh khí cầu, váy ren, tua xoăn dài.',trait:'Tua dính bắt mồi, tích điện khi gió mạnh.',
 act:'Kết bè hàng trăm con khi sinh sản.',eco:'Bắt Én và ấu trùng, là nơi trú của Ve non.',scan:'Quét từ trên xuống, tránh tua.',
 m:['jelly',{c:'#e2762f',c2:'#f8e2bd',ten:12,R:.9,balloon:1}]},
{id:'enkiem',w:5,n:'Én Kiếm',l:'Gladiapus perpetuus',r:'TA',s:'Sải cánh 1,1 m',d:0,
 look:'Cánh hẹp cong như lưỡi kiếm, lưng lam thép, ngực hồng đào, đuôi kim dài.',trait:'Ngủ khi đang bay, cả đời chỉ đậu để đẻ.',
 act:'Đàn uốn lượn đồng loạt để né Rồng Ruy Băng.',eco:'Thụ phấn Dây Leo Sét, ăn ve trên mình Cá Voi Mây.',scan:'Bay cùng tốc độ với đàn trong 30 giây.',
 m:['bird',{c:'#365f8c',c2:'#f4b9a0',head:'#2a4c74',beak:'#2b2b33',span:1.55,pairs:1,sword:1,fork:1}]},
{id:'rongruy',w:5,n:'Rồng Ruy Băng',l:'Taeniadraco caeli',r:'AT',s:'Dài 15 m',d:4,
 look:'Thân dải lụa đỏ son viền vàng, đầu có bờm tua, vây chạy suốt thân.',trait:'Lượn bằng cách uốn sóng toàn thân, không cần cánh.',
 act:'Quấn thành vòng để dồn đàn Én vào giữa.',eco:'Giữ đàn Én và sứa cân bằng.',scan:'Quét đủ chiều dài trong một lần bay ngang.',
 m:['snake',{c:'#c43a34',c2:'#f6cf86',c3:'#f0b43c',swim:1,fin:'#f0a53c',mane:'#ffd98a',sky:1}]},
{id:'duoibao',w:5,n:'Cá Đuối Bão',l:'Tempestomanta rex',r:'AT',s:'Sải cánh 22 m',d:5,
 look:'Thân xanh đen, bụng nhạt có vân mây, mép cánh lóe tia điện, đuôi roi.',trait:'Cưỡi rìa bão, dùng chênh lệch áp suất để tăng tốc.',
 act:'Lao từ trên xuống, dùng sóng xung kích làm choáng mồi.',eco:'Kẻ săn mồi đỉnh; dấu hiệu bão sắp tới.',scan:'Chỉ quét được trong mắt bão.',
 m:['manta',{c:'#2d3b57',c2:'#cfdbe6',gl:'#9fd4ff',span:2,sharp:1}]},
{id:'ocneo',w:5,n:'Ốc Neo Đảo',l:'Ancoraconcha insulae',r:'PH',s:'Vỏ cao 1 m',d:0,
 look:'Vỏ xoắn dẹt trắng xanh có túi khí, chân bám rộng, tua dài buông xuống.',trait:'Tiết keo dán các bóng khí rách của đảo.',
 act:'Bò dọc rìa đảo, ăn rễ mục và xác.',eco:'Thợ sửa đảo: tái chế xác và giữ đảo không tan.',scan:'Chọc một lỗ nhỏ trên bóng mẫu, chờ ốc tới vá.',
 m:['snail',{c:'#e6c9b8',c2:'#b98f86',shell:'#8fb4d6',shell2:'#fff4e6',tendrils:1}]},
{id:'vedien',w:5,n:'Ve Hút Điện',l:'Electroixodes parvus',r:'KS',s:'Dài 12 cm',d:2,
 look:'Thân dẹt tròn lục lam trong, bụng phồng sáng khi no, tám chân móc.',trait:'Hút máu và điện sinh học của vật chủ, có thể rút pin giáp.',
 act:'Nhảy sang vật chủ mới khi hai con thú chạm nhau.',eco:'Làm yếu con quá đông, là thức ăn quan trọng của Én Kiếm.',scan:'Bắt ba con lúc đói, vừa và no.',
 m:['arth',{body:[[-.2,.4,.52,.6],[.42,.36,.2,.2]],legs:4,ll:.62,lh:.42,c:'#3f8f8c',c2:'#c9fff0',pat:'ring',glass:1,lr:.05,belly:'#8dffe0'}]}
];
// Quan hệ: [từ, tới, kiểu, ghi chú]. an: từ ăn tới; cs: cộng sinh; ho: từ hỗ trợ tới; ks: từ ký sinh tới; ct: cạnh tranh
const TYPES={an:'Ăn, săn',cs:'Cộng sinh hai chiều',ho:'Hỗ trợ một chiều',ks:'Ký sinh',ct:'Cạnh tranh'};
const E=`huoureu cothu an Gặm lá non và chồi thấp
huoureu denlong an Ăn hoa rụng
ocvom cothu cs Ăn rêu mốc trên lá, được che bóng
ocvom amsuong cs Ngủ trong ấm già, để lại phân làm đạm
buomkinh denlong cs Uống mật và thụ phấn
buomkinh cothu cs Thụ phấn hoa trên tán
caocay denlong cs Ăn quả và chôn hạt
caocay buomkinh an Bắt bướm khi bướm nghỉ đêm
caocay ocvom an Cạy vỏ ốc nhỏ
baobong huoureu an Con mồi chính
baobong caocay an Vồ khi cáo xuống đất
nhenman buomkinh an Bắt bằng lưới sương
nhenman bomun an Bắt bọ đi lạc hàng
amsuong buomkinh an Nhử bằng mật
amsuong nhenman ct Tranh nhau côn trùng
bomun cothu ho Trả mùn về rễ
bomun huoureu an Dọn xác và phân
cothu denlong ho Giữ ẩm và che nắng gắt
cothu nhenman ho Cành thấp làm khung lưới
tegiap cochuong an Ăn cỏ và củ
tegiap cochuong ho Hố húc đất trữ nước cho cỏ
linhduong cochuong an Gặm ngọn cỏ
linhduong bonglan an Ăn cụm hạt hồng
bonglan cochuong ho Che đất trống để cỏ mọc lại sau cháy
moxeng moithap an Xúc tổ mối
moxeng bonglan cs Ăn hạt và phát tán hạt
soibom linhduong an Săn theo bầy
soibom moxeng an Bắt con lạc đàn
soibom choncanh an Đào hang khi đói
dieu4 linhduong an Dọn xác
dieu4 tegiap an Dọn xác lớn
dieu4 soibom cs Chỉ chỗ có xác, ăn phần còn lại
moithap cochuong an Phân giải cỏ khô
moithap odu cs Nhận nhựa ngọt, làm tơi đất quanh rễ
odu linhduong ho Bóng râm giữa trưa
choncanh moithap an Ăn mối thợ
choncanh linhduong ho Tiếng báo động cả đàn nghe theo
moithap choncanh ho Tháp bỏ hoang thành hang
lacda langkinh an Ăn cành, uống nước trong thân
lacda hongcat cs Ăn lá và mang hạt đi xa
chuotnhay hongcat an Ăn lá non ban đêm
chuotnhay langkinh cs Ăn quả và chôn hạt
chuotnhay bosuong an Bắt lúc bọ hứng sương
bosuong diaydong an Gặm mép địa y
bosuong lacda an Ăn phân và xác khô
bocap bosuong an Nhử bằng đèn đuôi
bocap chuotnhay an Phục kích cửa hang
ranguong chuotnhay an Con mồi thường ngày
ranguong bocap an Miễn nhiễm nọc bò cạp
giuncay diaydong an Lọc mảnh địa y và vi sinh vật
giuncay langkinh ho Đưa hơi ẩm lên rễ
giuncay hongcat ho Làm tơi cát cho hạt nảy mầm
kenken lacda an Dọn xác
kenken ranguong ct Tranh con mồi yếu
kenken diaydong ho Bột xương nuôi địa y
diaydong hongcat ho Vỏ đất giữ ẩm cho cây con
langkinh bosuong ho Nước muối loãng buổi sáng
tomden taobang an Gặm mặt tảo
tomden ongkhoi an Ăn vi khuẩn rơi ra
duoiloc tomden an Lọc đàn tôm
kinhbang tomden an Mỗi ngày 3 tấn tôm
suathuy tomden an Bắt bằng tua
luonsam duoiloc an Săn cá đuối non
luonsam mucbong an Phóng điện làm tê
luonsam sanhodien cs Nạp điện, đuổi loài gặm san hô
mucbong duoiloc an Bắt cá đuối non
mucbong tomden an Nhử vào bóng tối
mucbong luonsam ct Tranh lãnh địa
cuaquet kinhbang an Dọn xác Kình
cuaquet suathuy an Dọn xác sứa
cuaquet ongkhoi ho Trả dưỡng chất về miệng phun
sanhodien tomden ho Chỗ trú cho tôm non
sanhodien kinhbang ho Xung điện dẫn đường
kinhbang taobang ho Phá băng cho ánh sáng lọt xuống
bocong namvom cs Ăn mũ già, gieo bào tử
bocong namnhip an Ăn mũ chuông
sencuc namnhip an Ăn để lấy chất phát sáng
sencuc reuxa an Gặm chồi sáng
sencuc doikm ho Vệt sáng làm nóng khí, dẫn đường
doikm bocong an Bắt bọ khi bọ bay
doikm namvom cs Treo ngủ dưới mũ, mang bào tử
bongua sencuc an Phục kích
bongua bocong an Phục kích
bongua doikm an Bắt dơi non
bongua namnhip cs Núp trong cụm, đuổi loài gặm nấm
retdot bongua an Tấn công từ dưới đất
retdot sencuc an Lần theo vệt nhớt
retdot thure an Bắt con non
thure reuxa an Ăn cả mảng rêu
thure namnhip an Ăn cụm nấm nhỏ
namvom thure an Phân giải xác
namvom reuxa ho Chuyển nước qua sợi ngầm
namvom namnhip ho Chuyển dưỡng chất qua sợi ngầm
namdoat bocong ks Điều khiển leo lên cao
namdoat bongua ks Nhiễm qua con mồi
voimay phudu cs Lọc phù du, trả khoáng qua phân
suakhi phudu an Lọc lúc còn non
suakhi enkiem an Bắt bằng tua dính
enkiem phudu an Đớp khi bay
enkiem dayset cs Uống mật và thụ phấn
enkiem vedien an Rỉa ve trên mình thú lớn
enkiem voimay ho Dọn ve cho cá voi
vedien voimay ks Hút máu và điện
vedien duoibao ks Bám mép cánh
vedien rongruy ks Bám dọc vây
rongruy enkiem an Dồn đàn vào vòng quấn
rongruy suakhi an Ăn phần bóng, bỏ tua
duoibao voimay an Săn cá voi non
duoibao rongruy an Làm choáng bằng sóng xung kích
ocneo bongkhi cs Vá bóng rách, ăn rễ mục
ocneo voimay an Dọn xác mắc trên đảo
dayset bongkhi cs Hứng sét thay đảo, được đảo nâng đỡ
bongkhi enkiem ho Nơi làm tổ
bongkhi phudu ho Nhả hơi nước và khoáng
suakhi vedien ho Nơi trú của ve non`.split('\n').map(l=>{const a=l.split(' ');return{a:a[0],b:a[1],t:a[2],x:a.slice(3).join(' ')}});
