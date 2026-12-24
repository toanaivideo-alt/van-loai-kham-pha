// Đợt 3: 186 loài. Dòng: id|tên|latin|nhóm|vai trò|cỡ m|nguy hiểm|độc|bầy|thức ăn|ngoại hình|đặc điểm ; M3: khuôn dựng
// độc: '' không; a độc khi ăn; c độc khi chạm/cắn; b cả hai
const P=(b,o)=>['quad',{...b,...o}];
const CAT={L:1.8,H:.88,R:.3,neck:.3,up:.45,head:.45,hr:.21,tail:1.15,tr:.06,tup:.2,ears:.13,leg:.11,claw:1,fang:1,ec:'#e8b02e'},
DOG={L:1.6,H:.95,R:.26,neck:.4,up:.55,head:.52,hr:.18,tail:.75,tr:.11,tup:-.3,ears:.25,leg:.082,claw:1,fang:1,ec:'#d99a2e'},
DEER={L:1.6,H:1.2,R:.28,neck:.66,up:.95,head:.4,hr:.14,tail:.28,ears:.24,leg:.07,hoof:1},
COW={L:1.95,H:.95,R:.46,neck:.4,up:.35,head:.6,hr:.23,tail:.9,tr:.035,tup:-.9,ears:.2,leg:.13,hoof:1},
BEAR={L:1.75,H:.72,R:.46,neck:.34,up:.3,head:.56,hr:.25,tail:.1,ears:.13,leg:.17,claw:1,fang:1,ec:'#3a2414'},
ROD={L:1.15,H:.36,R:.26,neck:.18,up:.35,head:.44,hr:.18,tail:.9,tr:.04,tup:.1,ears:.15,leg:.06,claw:1,ec:'#1a100c'},
WEA={L:1.6,H:.36,R:.19,neck:.4,up:.6,head:.36,hr:.145,tail:.8,tr:.1,tup:.1,ears:.09,leg:.065,claw:1,ec:'#1a100c'},
LIZ={L:1.55,H:.3,R:.18,neck:.28,up:.3,head:.44,hr:.13,tail:1.9,tr:.08,tup:.05,bare:1,leg:.065,claw:1,ec:'#e8c02e'},
ELE={L:1.95,H:1.05,R:.72,neck:.25,up:.35,head:.62,hr:.42,tail:.7,tr:.05,tup:-.9,ears:.75,leg:.24,hoof:1,pat:'bark',ec:'#3a2414'},
PIG={L:1.5,H:.5,R:.36,neck:.2,up:.05,head:.62,hr:.21,tail:.35,tr:.03,tup:.3,ears:.2,leg:.09,hoof:1,ec:'#2a1810'};
const FI=(sh,c,c2,c3,fin,o)=>['fish',{sh,c,c2,c3,fin,eye:'#f0d060',...o}],BI=(c,c2,head,beak,o)=>['bird',{c,c2,head,beak,span:1.4,pairs:1,...o}],BE=(c,c2,o)=>['arth',{body:[[-.35,.42,.42,.6],[.3,.38,.29,.26],[.57,.34,.19,.19]],legs:3,ll:.62,lh:.5,c,c2,pat:'rib',mand:.3,ant:.35,lr:.055,gloss:1,elytra:1,...o}],SP=(c,c2,o)=>['arth',{body:[[-.62,.62,.42,.5],[.12,.5,.24,.3],[.42,.47,.17,.18]],legs:4,ll:1.3,lh:.95,c,c2,pat:'spot',band:c2,eyes:8,lr:.045,...o}],BF=(c,w1,w2,w3)=>['butterfly',{c,w1,w2,w3}],BL=(c,c2,cen,leaf,o)=>['bloom',{h:1.1,n:7,layers:2,L:.6,W:.34,cup:.5,c,c2,cen,leaf,multi:3,...o}],TR=(bark,leaf,o)=>['tree',{h:2.8,r:.22,bark,leaf,tiers:3,...o}],SH=(c,c2,gl,o)=>['shroom',{h:1,R:.42,c,c2,gl,n:7,bell:1,...o}],FU=(t,c,c2,o)=>['fungus',{t,c,c2,...o}],FR=(c,c2,c3,eye,pad,o)=>['frog',{c,c2,c3,eye,pad,...o}],SN=(c,c2,c3,o)=>['snake',{c,c2,c3,...o}],RU=(c,c2,leg,beak,o)=>['runner',{c,c2,leg,beak,bill:o&&o.bill||1}];
const D3=[[0,`
tigrung|Hổ Rừng Mưa|Panthera silvae|d|AT|2.8|5||1|huoureu,lonrung|Lông cam rực vằn đen, má trắng, bụng kem.|Vằn vỡ hình trong bóng lá nên chỉ thấy khi nó đã rất gần.~CAT;c:#d9762a;c2:#f7ecd6;c3:#1c1512;pat:stripe
voirung|Voi Rừng Tán|Elephas umbrae|d|TV|4.2|3||8|cothu,tresao|Da xám nâu nhăn, tai rộng, vòi dài, ngà cong màu ngà.|Mở lối trong rừng rậm cho mọi loài nhỏ hơn.~ELE;c:#7d7468;c2:#9c9184;c3:#5a5148;trunk:1;tusk:1
lonrung|Heo Nanh Cong|Sus curvidens|d|TA|1.3|2||9|saodat,bacthang|Lông cứng nâu đen, bờm dựng, nanh cong ngược.|Đánh hơi được nấm dưới 30 cm đất.~PIG;c:#4a3a30;c2:#7a6450;c3:#2a2018;pat:mottle;tusk:.5;mane:#2a1c14
tapir|Lợn Vòi Hai Màu|Tapirus bicolor|d|TV|1.9|0||2|tresao,hamsoi|Nửa trước đen, nửa sau trắng, mũi dài mềm.|Bơi giỏi, trốn thú săn bằng cách lặn.~PIG;c:#26242a;c2:#26242a;c3:#ece8e0;pat:saddle;R:.4;H:.62;snout:1.15
gaurung|Bò Tót Sương|Bos nebulae|d|TV|3|4||7|tresao,vayren|Thân đen nâu, chân trắng như đi tất, sừng xanh ngà.|Vai gồ chứa cơ, húc đổ cây nhỏ.~COW;c:#3a2a22;c2:#6a5240;c3:#1f1612;pat:mottle;horn:bull;hc:#d8ceb0
gaungua|Gấu Mặt Trăng|Ursus lunaris|d|TA|1.9|4||1|bomun,denlong|Lông đen bóng, ngực có vầng trăng vàng.|Leo cây lấy mật dù nặng 150 kg.~BEAR;c:#1f1c1e;c2:#e8c878;c3:#2f2a2a;pat:mottle
soccay|Sóc Đuôi Lửa|Sciurus ignicauda|d|TA|.5|0||3|denlong,tresao|Lưng hạt dẻ, đuôi đỏ cam xù to hơn thân.|Chôn hơn 3.000 hạt mỗi mùa.~ROD;c:#7a4a2a;c2:#f2dcb8;c3:#d8642a;pat:saddle;tail:1.3;tr:.2;tup:.9;ears:.2
cayhuong|Cầy Hương Vằn|Viverra odora|d|TA|.9|1||1|soccay,bomun|Thân xám đốm đen, đuôi khoang trắng đen.|Tuyến mùi đánh dấu lối đi bền cả tháng.~WEA;c:#8f8574;c2:#d8ceb8;c3:#2a2420;pat:spot;tail:1.2;ps:1.2
raica|Rái Cá Suối|Lutra rivi|d|AT|1.1|0||4|echcanhla,cachepda|Lông nâu mượt, họng kem, đuôi dày.|Dùng đá đập vỏ ốc, cất đá quen dưới nách.~WEA;c:#5a4030;c2:#d8c4a4;c3:#3a2820;pat:mottle;tr:.12;tup:-.1
nhimrung|Nhím Mây|Hystrix silvae|d|TV|.8|2||2|tresao,bacthang|Gai trắng khoang nâu dài che kín nửa thân sau.|Rung gai thành tiếng lách cách trước khi lùi vào kẻ địch.~ROD;c:#3f332c;c2:#8a7462;c3:#2a211c;R:.32;tail:.2;quill:#f4ead4,#3a2a20
kydalc|Kỳ Đà Rêu|Varanus muscosus|d|AT|2.2|3|c|1|echcanhla,ocvom|Da lục đen đốm vàng, lưỡi chẻ xanh.|Nước bọt có độc làm con mồi yếu dần.~LIZ;c:#3a4a30;c2:#a8a070;c3:#d8c04a;pat:spot;ps:2
tackelc|Tắc Kè Lá Khô|Uroplatus siccus|d|AT|.4|0||1|bomun,chuonla|Mình như chiếc lá mục, đuôi dẹt có gân.|Bám ngược trên kính ướt nhờ lông chân siêu nhỏ.~LIZ;c:#8a6238;c2:#c8a472;c3:#5a3c20;pat:bark;tail:1.1;tr:.13;ec:#f0d890
trangam|Trăn Gấm Lưới|Python reticulum|d|AT|6|4||1|lonrung,soccay|Vảy vàng nâu đan lưới đen, óng cầu vồng.|Hố nhiệt trên môi thấy được con mồi trong đêm.~SN;c:#a8843a;c2:#e8d8a8;c3:#2f2418;metal:.4
ranluc|Rắn Lục Mi|Trimeresurus cilium|d|AT|.9|5|b|1|echcanhla,soccay|Xanh lá tươi, vảy mi vàng dựng trên mắt.|Treo mình như dây leo, cắn trong 0,05 giây.~SN;c:#4fae3f;c2:#d8e88a;c3:#f0d23a
echphi|Ếch Phi Tiêu Lam|Dendrobates azureus|d|AT|.35|3|b|6|bomun,kienlua|Lam rực đốm đen, nhỏ như đồng xu.|Da có độc lấy từ kiến; nuôi xa rừng thì hết độc.~FR;c:#2f6fe0;c2:#5a9af0;c3:#101a3a;eye:#1a1a20;pad:#2a50b0;wart:1
hongtoc|Hồng Tước Rừng|Cardina silvatica|d|TV|.35|0||12|denlong,tresao|Đỏ thắm, mào nhọn, mặt nạ đen.|Hót đôi, con mái đáp đúng nhịp.~BI;c:#c8283a;c2:#e86a5a;head:#c8283a;beak:#e8903a;span:.95
vetba|Vẹt Tam Sắc|Ara tricolor|d|TV|.9|0||10|denlong,cothu|Thân đỏ, cánh vàng lam, đuôi dài.|Ăn đất sét để trung hòa độc trong hạt.~BI;c:#d8302a;c2:#3a6fe0;head:#d8302a;beak:#2a2422;span:1.3;fork:1
hongmoang|Hồng Hoàng Mũ|Buceros galea|d|TA|1.2|0||2|denlong,soccay|Đen trắng, mỏ vàng to có mũ sừng.|Chim trống xây tường bùn nhốt vợ ấp để bảo vệ tổ.~BI;c:#22222a;c2:#f2ead8;head:#f0d890;beak:#f0a82a;span:1.5;nk:.32
dieuhau|Diều Hâu Tán|Accipiter canopii|d|AT|1.1|2||1|hongtoc,soccay|Lưng xám thép, ngực vằn nâu, mắt vàng.|Lách qua khe cành hẹp hơn sải cánh.~BI;c:#5a6068;c2:#e8dcc8;head:#4a5058;beak:#2a2a2a;span:1.35
ruoicong|Chim Ruồi Hoàng Ngọc|Trochilus topazius|d|TV|.35|0||5|denlong,vuongmien|Họng ruby, lưng ngọc lục, mỏ kim.|Đập cánh 70 lần mỗi giây, tim đập 1.200 nhịp mỗi phút.~BI;c:#1f9a6a;c2:#e83a6a;head:#2fb88a;beak:#1a1a1a;span:.85;sword:1
buomxanh|Bướm Lam Ngọc|Morpho sapphirus|d|TV|.4|0||9|denlong|Cánh lam ánh kim viền đen.|Màu xanh sinh ra từ cấu trúc vảy, không có sắc tố.~BF;c:#1a1a24;w1:#1f6fe8;w2:#2fa8f8;w3:#a8e8ff
ngaihodiep|Ngài Khế Khổng Lồ|Attacus magnus|d|TV|.6|0||1|tresao|Cánh nâu đỏ, đầu cánh giống đầu rắn.|Giả đầu rắn để dọa chim.~BF;c:#6a3018;w1:#b8502a;w2:#d8904a;w3:#f4e0b0
bosunghc|Bọ Hung Ba Sừng|Trixocera rex|d|PH|.4|0||2|bacthang|Giáp nâu đỏ bóng, ba sừng dài.|Nhấc vật nặng gấp 850 lần thân.~BE;c:#4a1f14;c2:#8a4a2a;horn:.7
kienlua|Kiến Quân Đoàn|Eciton legio|d|AT|.35|3|c|22|bomun,echphi|Đỏ nâu, hàm lớn, thân nhỏ.|Kết thân thành cầu sống qua khe suối.~BE;c:#8a2a1a;c2:#c85a2a;elytra:0;mand:.5
retcuon|Cuốn Chiếu Mùn|Archispira humi|d|PH|.35|0|a|6|bacthang|Đen bóng khoang đỏ, cuộn tròn khi bị chạm.|Tiết mùi hạnh nhân chứa độc.~['centi',{c:'#1f1a1a',c2:'#b8402a',leg:'#c87a3a'}]
cachepda|Cá Chép Đá|Cyprinus petrae|d|TV|.8|0||9|sennuoc|Vảy cam trắng loang đen.|Nhớ được mặt người cho ăn.~FI;sh:reef;c:#f07a3a;c2:#fff2e4;c3:#2a2420;fin:#f8b48a
piraha|Cá Răng Đỏ|Serrasalmus rubor|d|AT|.45|4||16|cachepda|Bụng đỏ, thân bạc, răng tam giác.|Cả đàn chỉ tấn công khi có mùi máu.~FI;sh:reef;c:#6a7a86;c2:#e0402a;c3:#2f3a44;fin:#c8402a
sennuoc|Súng Đêm|Nymphaea noctis|t|SX|1.6|0|||Lá tròn nổi, hoa tím nhạt nở về đêm.||Hoa ấm hơn không khí 4 °C để giữ chân bọ.~['lily',{c:'#9a6ae0',c2:'#f4e8ff',pad:'#2f7a4a',pad2:'#8fc46a'}]
duongxico|Dương Xỉ Mộc|Cyathea prisca|t|SX|4|0|||Thân xơ nâu, tán lá lông chim xòe như ô.||Tồn tại gần như nguyên dạng từ thời khủng long.~['palm',{h:1.9,r:.13,c:'#5a4030',c3:'#3a2a20',leaf:'#4f9a4a',n:16,FL:1.35}]
lanrung|Lan Bọ Ngựa|Orchis mantidea|t|SX|.7|0|||Hoa hồng trắng có cánh giống chân bọ ngựa.||Giả làm con cái để ong tới thụ phấn.~BL;c:#f0a0c8;c2:#fff4fa;cen:#c83a6a;leaf:#4a8a4a;n:6;L:.5
namtimdoc|Nấm Mũ Tử Thần|Amanita mortis|n|PH|.4|4|a||cothu|Mũ lục nhạt óng, chân trắng có vòng.|Vị ngọt nhưng nửa mũ đủ làm ngưng gan.~['shroom',{h:1.3,R:.6,c:'#a8b86a',c2:'#f8f4e4',gl:'#d8e8a8',n:3,spots:1}]`],
[1,`
sutucat|Sư Tử Đồng Vàng|Panthera auri|d|AT|2.6|5||6|nguavan,linhduong|Lông vàng cát, bờm nâu đỏ dày.|Tiếng gầm nghe xa 8 km.~CAT;c:#c89a58;c2:#f0dcb4;c3:#a87838;pat:mottle;mane:#7a3f1c;hr:.24
baosan|Báo Gió|Acinonyx ventus|d|AT|1.9|3||2|linhduong,thonai|Thân mảnh, đốm đen đặc, vệt lệ dưới mắt.|Đạt 110 km/giờ trong ba giây rồi phải nghỉ.~CAT;c:#dcae62;c2:#faf0d8;c3:#1f1814;pat:spot;ps:2.2;H:1.05;R:.24;leg:.085;tail:1.3
nguavan|Ngựa Vằn Đồng Cỏ|Equus striatus|d|TV|2.2|1||14|cochuong,longcong|Vằn đen trắng, bờm dựng.|Vằn làm ruồi không đáp xuống được.~DEER;c:#f4f0e8;c2:#f8f6f0;c3:#1a1818;pat:stripe;ps:1.45;R:.35;neck:.6;up:.8;head:.52;hr:.16;ears:.16;mane:#1a1818;tail:.8;tr:.06
huoucao|Hươu Cao Cổ Hoa Gấm|Giraffa brocata|d|TV|5|1||6|odu,binhnuoc|Mảng nâu ghép trên nền kem, cổ cực dài.|Tim nặng 11 kg bơm máu lên đầu.~DEER;L:1.45;H:1.75;R:.34;neck:2.1;up:1.15;head:.42;hr:.13;c:#dcc394;c2:#e8d8b4;c3:#8a4a22;pat:leaf;ps:1.5;tail:.9;tr:.03;ears:.18;horn:knob
voidong|Voi Đồng Cỏ|Loxodonta campi|d|TV|4.8|4||9|cochuong,binhnuoc|Xám đất đỏ, tai lớn như quạt.|Nghe tiếng bước chân qua bàn chân từ 16 km.~ELE;c:#8a7a6e;c2:#a89888;c3:#665a50;trunk:1;tusk:1;ears:.95
hamadong|Hà Mã Bùn|Hippopotamus limi|d|TV|3.4|5||6|cochuong|Da hồng xám bóng, mõm vuông khổng lồ.|Mồ hôi đỏ là kem chống nắng tự nhiên.~COW;c:#7a6468;c2:#c89a94;c3:#5a484c;bare:1;pat:mottle;H:.42;R:.62;head:.8;hr:.32;leg:.17;ears:.1;tail:.25;tusk:.3
trauung|Trâu Sừng Mũ|Syncerus galeatus|d|TV|2.7|4||16|cochuong|Đen tro, sừng liền thành mũ giữa trán.|Cả đàn quay lại cứu con bị bắt.~COW;c:#3a3430;c2:#5a5048;c3:#1f1b18;pat:mottle;horn:bull;hc:#6a6258
linhcau|Linh Cẩu Đốm|Crocuta maculata|d|PH|1.4|4||8|linhduong,nguavan|Lưng dốc, lông vàng xám đốm nâu.|Hàm nghiền được xương ngựa vằn.~DOG;c:#a89068;c2:#c8b48a;c3:#4a3828;pat:spot;ps:1.6;mane:#6a5238;ears:.2;H:.88
lonnanh|Lợn Bờm Đồng Cỏ|Phacochoerus campi|d|TA|1.2|2||6|longcong,nammat|Da xám, bờm dài, nanh cong lên.|Quỳ gối trước để ăn cỏ.~PIG;c:#7a685a;c2:#9c8a78;c3:#4a3c32;pat:mottle;tusk:.6;mane:#6a4a30;tail:.6
tetedong|Tê Giác Trắng|Ceratotherium album|d|TV|3.6|4||2|cochuong|Da xám dày, hai sừng trước mũi.|Thị lực kém nhưng nghe và ngửi rất xa.~COW;c:#8f8a84;c2:#a8a29a;c3:#6a6660;bare:1;pat:bark;R:.56;H:.72;head:.78;hr:.28;leg:.17;horn:plow;hc:#5a5048
soican|Sói Đất Tai To|Otocyon terrae|d|AT|.7|0||4|moithap,kienmat|Tai rất lớn, chân đen, lông xám bạc.|Nghe được ấu trùng cựa dưới đất.~DOG;c:#9c8a74;c2:#e0d0b0;c3:#2f2824;pat:saddle;ears:.44;R:.2;H:.7;head:.42;hr:.15
thohoang|Thỏ Đồng Chân Dài|Lepus celeris|d|TV|.6|0||3|cochuong|Lông vàng xám, đầu tai đen.|Bật xa 3 m và ngoặt gấp liên tục.~['hopper',{c:'#b89a6c',c2:'#f4e8d0',bun:1,ear:'#e0a890'}]
chuotchui|Chuột Đất Má Túi|Geomys saccus|d|TV|.4|0||8|longcong|Tròn nâu, má phồng chứa hạt.|Đào 200 m hầm mỗi năm.~ROD;c:#8a6440;c2:#dcc09a;c3:#5a3e26;pat:mottle;tail:.35;ears:.08;R:.29
kydong|Kỳ Đà Đồng Cỏ|Varanus savannae|d|AT|1.4|2|c|1|chuotchui,trungdat|Da xám vàng khoang tối, đuôi khỏe.|Quất đuôi như roi khi bị dồn.~LIZ;c:#9a8a62;c2:#d8c89a;c3:#5a4c34;pat:band
ranhomang|Hổ Mang Đồng|Naja campi|d|AT|2|5|c|1|chuotchui,thohoang|Vàng nâu, mang bạnh có hình mắt kính.|Phun nọc trúng mắt từ 2 m.~SN;c:#8a6a34;c2:#f0dcae;c3:#3a2a18;hood:1
rua3|Rùa Báo Đồng|Stigmochelys campi|d|TV|.8|0||1|cochuong|Mai vòm vàng đốm đen.|Sống trên 100 năm, nhớ mọi vũng nước.~['quad',{L:1.5,H:.36,R:.34,neck:.4,up:.4,head:.34,hr:.14,tail:.2,c:'#b09a62',c2:'#dccb98',c3:'#7a6a40',pat:'mottle',bare:1,leg:.13,claw:1,shell:{c:'#3a2f1c',c2:'#d8b65a'}}]
dadieu|Đà Điểu Đen|Struthio niger|d|TA|2.4|3||6|cochuong,bonglan|Lông đen trắng, cổ hồng, chân dài khỏe.|Cú đá giết được sư tử.~RU;c:#2a2628;c2:#e8c4b0;leg:#c89a88;beak:#d8a888;bill:.55
sechan|Sếu Vương Miện|Balearica coronata|d|TA|1.4|0||4|cochuong,kienmat|Xám bạc, mào vàng xòe như tia nắng.|Múa đôi cả năm, không chỉ mùa sinh sản.~RU;c:#8f98a4;c2:#f4f0ea;leg:#3a3a40;beak:#5a5a60
chimthuky|Chim Thư Ký|Sagittarius serpens|d|AT|1.3|1||2|ranhomang,chuotchui|Xám đen, lông mào như bút cài tai.|Giẫm rắn bằng lực gấp năm lần thân.~RU;c:#a8b0b8;c2:#f0ece4;leg:#e8a088;beak:#e87a3a;bill:.55
daibang|Đại Bàng Đồng Cỏ|Aquila campi|d|AT|2.2|3||1|thohoang,choncanh|Nâu sẫm, gáy vàng, vuốt đen.|Thấy con thỏ từ 3 km.~BI;c:#4a3220;c2:#8a6238;head:#a8783a;beak:#e0b03a;span:1.6
senho|Sẻ Thợ Dệt|Ploceus textor|d|TV|.3|0||26|cochuong,quayphong|Vàng tươi, mặt đen.|Cả đàn dệt chung một tổ nặng cả tạ.~BI;c:#f0c02a;c2:#fff0a0;head:#2a2420;beak:#3a3430;span:.95
cochau|Châu Chấu Gió|Locusta ventorum|d|TV|.35|0||20|cochuong|Lục vàng, chân sau dài có gai.|Đổi màu và gộp bầy khi quá đông.~BE;c:#a8b04a;c2:#e0d080;elytra:0;mand:0;horn:0;ant:.4;body:[[-.4,.4,.2,.75],[.42,.42,.2,.22]]
bobung|Bọ Phân Vàng|Scarabaeus auri|d|PH|.35|0||5|trungdat|Giáp vàng đồng, đầu như xẻng.|Lăn viên phân theo hướng dải Ngân Hà.~BE;c:#8a6a1f;c2:#d8b04a
ongmat|Ong Mật Đồng|Apis campi|d|TV|.35|2|c|18|quayphong,thaoduoc|Vàng nâu có lông mịn.|Nhảy múa số tám để chỉ đường tới hoa.~['arth',{body:[[-.45,.6,.27,.44],[.1,.62,.27,.28],[.46,.58,.2,.2]],legs:3,ll:.42,lh:.2,c:'#d8962a',c2:'#2f1f14',pat:'ring',ant:.3,lr:.032,wings:['#fff4d8','#a87a3a'],fuzz:['#e8b04a','#7a4a1c'],hover:1}]
ruoidoc|Nhện Sói Cỏ|Lycosa herbae|d|AT|.4|3|c|1|cochau|Nâu xám sọc kem, chân lông.|Cõng cả trăm con non trên lưng.~SP;c:#6a5238;c2:#d8c49a
baobapcu|Bao Báp Lùn|Adansonia nana|t|SX|5|0|||Thân tròn xám, cành như rễ mọc ngược.||Vỏ cháy vẫn mọc lại được.~['palm',{h:1.7,r:.34,bulge:1.6,c:'#a08c78',c3:'#6a5a4c',leaf:'#6f9a3a',n:9,FL:.8,fruit:'#c8a05a'}]
keogai|Keo Gai Trắng|Vachellia alba|t|SX|4|2|c|||Tán phẳng, gai trắng dài như kim.|Nuôi kiến trong gai rỗng để tự vệ.~TR;bark:#6a4a30;leaf:#8a9a3a,#a8b04a,#5a6a28;flat:1;tiers:1;h:1.8;r:.13
thaoduoc|Oải Hương Gió|Lavandula ventorum|t|SX|.8|0|||Bông tím thơm, lá bạc.||Tinh dầu làm dịu vết đốt.~['plume',{c:'#7a8f7a',c2:'#a8b8a0',eye:'#5a3ab0',ring:'#a87ae0',n:22}]
hoalua|Hoa Lưỡi Lửa|Gloriosa flammea|t|SX|1|2|a|||Cánh cuốn ngược đỏ viền vàng.|Củ rất độc, thợ săn cổ dùng tẩm tên.~BL;c:#e8402a;c2:#ffd23a;cen:#c8e04a;leaf:#5a9a3a;n:6;L:.62;W:.2;cup:-.3
namdu3|Nấm Ô Đồng Cỏ|Macrolepiota campi|n|PH|.6|0|||cochuong|Mũ kem vảy nâu, chân cao có vòng.|Mọc thành vòng tròn lớn dần mỗi năm.~['shroom',{h:1.6,R:.75,c:'#d8bc8a',c2:'#f4ead4',gl:'#fff0d0',n:3,spots:1}]`],
[2,`
linhcat|Linh Dương Sừng Kiếm|Oryx gladius|d|TV|1.9|1||7|hongcat,dasong|Trắng ngà, mặt nạ đen, sừng thẳng dài.|Để thân nóng tới 45 °C thay vì đổ mồ hôi.~DEER;c:#ece2d0;c2:#fffaf0;c3:#2f2824;pat:side;horn:spiral;hc:#2a2420
caofennec|Cáo Cát Tai Lớn|Vulpes zerda|d|TA|.5|0||4|bosuong,chuotnhay|Kem nhạt, tai bằng nửa thân.|Lòng bàn chân có lông để khỏi bỏng.~DOG;c:#e8cc9c;c2:#fff8ea;c3:#c89a62;pat:saddle;ears:.5;R:.19;H:.55;head:.4;hr:.16;tr:.14;tup:.1;fang:0;ec:#2a1810
meocat|Mèo Cát|Felis harenae|d|AT|.7|1||1|chuotnhay,thachsung|Vàng cát vằn mờ, mặt rộng.|Không cần uống nước, lấy từ con mồi.~CAT;c:#d8b47c;c2:#f8ecd2;c3:#a8804e;pat:stripe;head:.34;hr:.2;H:.6;R:.22;ears:.24;leg:.075
chosoisa|Chó Hoang Cát|Lycaon arenae|d|AT|1.3|4||8|linhcat,thonguoi|Loang đen vàng trắng, tai tròn.|Bỏ phiếu bằng cách hắt hơi trước khi đi săn.~DOG;c:#c88a3a;c2:#f0e0c0;c3:#241c18;pat:mottle;ears:.3
thonguoi|Thỏ Cồn|Lepus dunae|d|TV|.55|0||4|hongcat|Cát nhạt, tai trong suốt thấy mạch.|Nằm trong bóng của chính cái tai.~['hopper',{c:'#d8b88a',c2:'#fff4e0',bun:1,ear:'#f0a48a'}]
cuusung|Cừu Sừng Xoắn Đá|Ovis spiralis|d|TV|1.7|2||8|diaydong|Nâu xám, sừng xoắn lớn.|Húc nhau với lực gấp 40 lần thể trọng.~DEER;c:#a8845c;c2:#f0e0c4;c3:#6a4a30;pat:saddle;R:.36;neck:.45;up:.65;head:.46;hr:.17;horn:ram;hc:#c8b48c
luabien|Lừa Hoang Đỏ|Equus ruber|d|TV|2|1||6|dasong,hongcat|Đỏ đất, bụng trắng, sọc lưng sẫm.|Đào giếng sâu 1,5 m giúp cả vùng có nước.~DEER;c:#b8703f;c2:#f8ead4;c3:#5a3420;pat:side;R:.33;head:.52;hr:.15;ears:.34;mane:#4a2c1c;tail:.7;tr:.05
nhimcat|Nhím Cát|Hemiechinus arenae|d|TA|.35|1|c|1|bosuong,bocap|Gai kem nâu, mặt trắng.|Miễn nhiễm một phần nọc bò cạp.~ROD;L:.95;R:.3;H:.24;tail:.08;c:#d8bc94;c2:#fff4e2;c3:#a88058;quill:#f4e8d0,#8a6440
chuotnuoc|Chuột Kangaroo Cồn|Dipodomys dunae|d|TV|.4|0||6|hongcat|Vàng nhạt, đuôi chùm trắng.|Hắt cát vào mắt rắn khi chạy.~['hopper',{c:'#e0b878',c2:'#fffaf0',ear:'#e8b89a'}]
thachsung|Thạch Sùng Chân Màng|Pachydactylus rangei|d|AT|.35|0||2|bosuong|Hồng trong suốt, mắt khổng lồ.|Liếm sương đọng trên chính mắt mình.~LIZ;c:#f0b8a0;c2:#fff0e4;c3:#d88a78;pat:band;tail:1.2;hr:.16;ec:#c8402a
quyda|Quỷ Gai|Moloch horridus|d|AT|.4|0||1|kiensa|Vàng nâu phủ gai nhọn.|Hút nước bằng rãnh da từ chân lên miệng.~LIZ;c:#d89a4a;c2:#f4dcae;c3:#8a4a28;pat:leaf;R:.24;tail:1;quill:#f0c88a,#c88a4a
ctokhong|Kỳ Nhông Cát Nọc|Heloderma arenae|d|AT|.8|4|c|1|chuotnuoc,trungda|Hồng đen hạt cườm, đuôi mập.|Đuôi trữ mỡ đủ nhịn ăn nửa năm.~LIZ;c:#e88a6a;c2:#f8c8a8;c3:#1f1818;pat:leaf;ps:1.6;tr:.15;tail:1.1;R:.22
ransung|Rắn Sừng Cát|Cerastes dunae|d|AT|.9|5|c|1|chuotnuoc,thachsung|Màu cát, hai sừng nhỏ trên mắt.|Bò nghiêng chỉ chạm cát ở hai điểm.~SN;c:#d8a868;c2:#f8e4bc;c3:#a87040
ranchuong|Rắn Đuôi Chuông Đỏ|Crotalus rufus|d|AT|1.6|5|c|1|thonguoi|Đỏ gạch hoa thoi, đuôi có chuông.|Chuông rung 90 lần mỗi giây để cảnh báo.~SN;c:#b8603a;c2:#f0d0a4;c3:#6a2f1c
rua4|Rùa Đào Hầm|Gopherus fodiens|d|TV|.7|0||2|hongcat,dasong|Mai nâu phẳng, chân trước như xẻng.|Hầm của nó che chở hơn 300 loài khác.~['quad',{L:1.45,H:.32,R:.32,neck:.36,up:.35,head:.32,hr:.14,tail:.15,c:'#9a7a52',c2:'#d8bc8a',c3:'#6a5034',pat:'mottle',bare:1,leg:.14,claw:1,shell:{c:'#7a5a34',c2:'#c89c5a'}}]
cucat|Cú Hang|Athene fossoris|d|AT|.45|1||4|bosuong,chuotnuoc|Nâu đốm trắng, mắt vàng.|Nhại tiếng rắn chuông để dọa kẻ vào hang.~BI;c:#8a6844;c2:#f4e4c4;head:#a88058;beak:#e8c85a;span:1
gacat|Gà Cát|Pterocles arenae|d|TV|.5|0||12|hongcat|Vàng đốm nâu, bụng đen.|Con trống thấm nước vào lông ngực mang về cho con.~BI;c:#c89a58;c2:#6a4a2c;head:#e0b468;beak:#6a6a6a;span:1.05;fork:1
chimchay|Gà Lôi Chạy Cát|Geococcyx arenae|d|AT|.7|0||1|ransung,quyda|Nâu vằn, mào nhọn, đuôi dài.|Đập rắn chuông vào đá.~RU;c:#6a5a48;c2:#f0e0c4;leg:#5a7a8a;beak:#4a4a4a
dieusa|Ó Hoàng Hôn|Buteo vesperi|d|AT|1.3|2||1|thonguoi,quyda|Lưng đen, đuôi hung đỏ.|Đứng gió trên mép vách đá.~BI;c:#3f3030;c2:#e0b088;head:#5a4038;beak:#d8a83a;span:1.45
kiensa|Kiến Bạc|Cataglyphis argenti|d|PH|.35|1||20|diaydong|Lông bạc phản chiếu nắng.|Đếm bước chân để về tổ.~BE;c:#a8a8b0;c2:#f0f0f4;elytra:0;pat:;mand:.25
bocapden|Bò Cạp Hoàng Đế|Pandinus niger|d|AT|.5|4|c|1|bosuong,kiensa|Đen ánh lam, càng lớn.|Càng to thì nọc nhẹ, càng nhỏ mới đáng sợ.~['arth',{body:[[-.55,.34,.27,.42],[-.1,.36,.32,.42],[.35,.34,.26,.3]],legs:4,ll:.75,lh:.5,c:'#1f2a34',c2:'#3a5a6a',pat:'ring',claws:.75,sting:1.2,stc:'#c8f0ff',gloss:1,lr:.05}]
nhenlac|Nhện Lạc Đà|Solifuga velox|d|AT|.5|3||1|thachsung,bosuong|Vàng cam lông tơ, hàm khổng lồ.|Chạy theo bóng râm chứ không đuổi người.~SP;c:#d8984a;c2:#f4d49a;pat:mottle;mand:.4
ongdat|Tò Vò Lam|Pepsis azurea|d|TV|.4|3|c|2|nuadem|Thân lam đen, cánh cam.|Vết đốt đau nhất trong thế giới côn trùng.~['arth',{body:[[-.55,.6,.2,.45],[.08,.62,.2,.26],[.42,.6,.16,.17]],legs:3,ll:.55,lh:.2,c:'#1f2f5a',c2:'#3a5a9a',pat:'ring',ant:.45,lr:.03,wings:['#ff9a3a','#8a3a14'],gloss:1,hover:1}]
buomcat|Bướm Cải Cát|Pontia deserti|d|TV|.3|0||8|nuadem,hongcat|Trắng kem đốm lục.|Nhộng chờ mưa tới bốn năm.~BF;c:#8a7a5a;w1:#fff4d8;w2:#f0dca8;w3:#8aa85a
trungda|Chim Chích Đá|Oenanthe petrae|d|AT|.3|0||5|bosuong|Trắng đen, ngực cam.|Lót cửa tổ bằng hàng trăm viên sỏi.~BI;c:#2f2a2a;c2:#f4b47a;head:#fff8ec;beak:#2a2a2a;span:.9
xuongthung|Xương Rồng Thùng Vàng|Echinocactus auri|t|SX|1.2|1|c|||Hình cầu khía sâu, gai vàng óng.|Nghiêng về phía nam như la bàn.~['cactus',{c:'#5a8a3a',c2:'#a8c44a',cry:'#ffd23a',barrel:1}]
nopal|Xương Rồng Tai Thỏ|Opuntia auris|t|SX|1.6|1|c|||Đốt dẹt lục, quả đỏ tím.|Quả ngọt nhưng phải đốt sạch gai mới ăn được.~['cactus',{c:'#7a9a5a',c2:'#a8c47a',cry:'#e84a7a'}]
lohoi|Lô Hội Kiếm|Aloe gladiata|t|SX|1|0|||Lá mọng nhọn, bông hoa cam cao.||Nhựa lá làm lành vết bỏng.~['rosette',{c:'#5f8a5a',c2:'#d8c48a'}]
hoagiay|Hoa Giấy Đá|Bougainvillea petrae|t|SX|1.4|0|||Cụm hoa tím hồng phủ kín cành khô.||Phần có màu thật ra là lá.~BL;c:#d83a9a;c2:#ffb0d8;cen:#fff4b0;leaf:#7a9a4a;n:5;L:.4;W:.36;multi:5
namsa|Nấm Bụi Sa Mạc|Podaxis arenae|n|PH|.4|2|a||lohoi|Trắng xám như ngọn đuốc.|Có thể ngủ khô 20 năm.~['fungus',{t:'morel',c:'#a89a84',c2:'#f0e8d8',n:5}]`],
[3,`
gautrang|Gấu Băng|Ursus glacialis|d|AT|2.8|5||1|haicau,canhcut|Lông trắng ngà, mũi đen, bàn chân rộng.|Ngửi thấy hải cẩu dưới 1 m băng.~BEAR;c:#f0ece0;c2:#fffdf6;c3:#d8d0bc;pat:mottle;neck:.5;L:1.95
caotuyet|Cáo Tuyết|Vulpes nivis|d|AT|.9|0||2|chuottuyet,canhcut|Trắng muốt, đuôi bông.|Lao đầu xuống tuyết bắt chuột theo từ trường.~DOG;c:#f4f6fa;c2:#ffffff;c3:#d8e0ea;pat:mottle;ears:.17;R:.24;H:.62;head:.42;hr:.16;tail:.95;tr:.19;fang:0;ec:#c88a2a
soituyet|Sói Băng Nguyên|Canis glacialis|d|AT|1.7|5||7|tuanloc,boxa|Xám bạc, mắt lam.|Đi nối vết chân nhau để tiết kiệm sức.~DOG;c:#b8c0c8;c2:#f8fafc;c3:#6a7480;pat:saddle;ec:#7ac8f0;mane:#d8dee4;tr:.14
baotuyet|Báo Tuyết|Panthera nivis|d|AT|2|4||1|detuyet,tuanloc|Xám khói đốm hoa, đuôi rất dài.|Quấn đuôi quanh mặt khi ngủ.~CAT;c:#c8c8c4;c2:#fcfcf8;c3:#3f3f42;pat:spot;ps:1.5;tail:1.5;tr:.13;leg:.12
tuanloc|Tuần Lộc|Rangifer borealis|d|TV|2.1|1||16|reubang|Nâu xám, ngực trắng, gạc lớn.|Mắt đổi từ vàng sang lam vào mùa đông.~DEER;c:#7a6654;c2:#f0ece0;c3:#d8d0c4;pat:saddle;horn:antler;hc:#8a7a5a;R:.34;mane:#e8e0d0
boxa|Bò Xạ|Ovibos lanatus|d|TV|2.4|3||9|reubang|Lông nâu dài chấm đất, sừng úp.|Xếp vòng tròn che con non.~COW;c:#4a3626;c2:#6a5038;c3:#2f2218;pat:mottle;horn:bull;hc:#c8bc9a;mane:#5a4230;R:.52
detuyet|Dê Núi Tuyết|Oreamnos niveus|d|TV|1.5|1||6|reubang|Trắng xù, sừng đen nhọn.|Móng có đệm hút, leo vách dốc 60 độ.~DEER;c:#f4f0e6;c2:#fffef8;c3:#e0d8c8;pat:mottle;R:.36;neck:.42;up:.6;head:.46;hr:.16;horn:spiral;hc:#1f1c1c;mane:#fffaf0
chuottuyet|Chuột Lem Tuyết|Lemmus nivis|d|TV|.3|0||12|reubang|Tròn, vàng nâu loang đen.|Đào thành phố hầm dưới tuyết.~ROD;c:#a87a44;c2:#f0dcb4;c3:#3a2a20;pat:saddle;tail:.1;ears:.06;R:.3
thotuyet|Thỏ Tuyết|Lepus nivis|d|TV|.6|0||5|reubang|Trắng, đầu tai đen.|Bàn chân sau như giày tuyết.~['hopper',{c:'#f2f4f8',c2:'#ffffff',bun:1,ear:'#f0c8c0'}]
haicau|Hải Cẩu Đốm|Phoca maculosa|d|AT|1.8|1||7|catuyet,tomden|Xám bạc đốm, mắt to đen.|Khoét lỗ thở bằng răng.~['seal',{c:'#9aa4ac',c2:'#e4e8ea',c3:'#4a545c'}]
hama|Hải Mã Ngà Dài|Odobenus dentatus|d|AT|3.2|4||9|cuaquet,soden|Nâu hồng nhăn, ria dày, ngà dài.|Kéo mình lên băng bằng ngà.~['seal',{c:'#9a6a54',c2:'#c89a84',c3:'#6a4434',tusk:1}]
canhcut|Cánh Cụt Vua|Aptenodytes regalis|d|AT|1|0||24|catuyet,tomden|Lưng xanh đen, má cam, bụng trắng.|Thay nhau đứng giữa bầy để sưởi.~['penguin',{c:'#26303f',c2:'#fffdf4',c3:'#f8a82a'}]
canhcutmao|Cánh Cụt Mào Vàng|Eudyptes aureus|d|AT|.6|1||18|tomden|Nhỏ, lông mày vàng xù.|Nhảy từng bậc đá cao gấp đôi thân.~['penguin',{c:'#2f3438',c2:'#ffffff',c3:'#f8dc3a',crest:1}]
cutuyet|Cú Tuyết|Bubo nivis|d|AT|1.3|2||1|chuottuyet,thotuyet|Trắng khoang nâu nhạt, mắt vàng.|Săn cả ngày lẫn đêm.~BI;c:#f0f0f0;c2:#ffffff;head:#fafafa;beak:#2a2a2a;span:1.5
haiau|Hải Âu Lãng Du|Diomedea errans|d|AT|2.8|0||5|catuyet,tomden|Trắng, cánh đen dài.|Bay sáu tháng không đặt chân xuống đất.~BI;c:#3a3f46;c2:#f4f6f8;head:#fcfcfc;beak:#f0b8a0;span:1.95;sword:1
nhanbien|Nhạn Bắc Cực|Sterna polaris|d|AT|.7|1||14|catuyet|Xám trắng, mũ đen, mỏ đỏ.|Mỗi năm bay từ cực này sang cực kia.~BI;c:#c8d0d8;c2:#ffffff;head:#22262c;beak:#d8302a;span:1.3;sword:1;fork:1
catuyet|Cá Tuyết Kính|Gadus vitreus|d|TV|.6|0||24|taobang,rongnho|Bạc trong, sọc bên xanh.|Máu có chất chống đông.~FI;sh:reef;c:#8fa8b8;c2:#f4fafc;c3:#4a6a80;fin:#b8d0dc;deep:.62
cahoi|Cá Hồi Băng|Salmo glaciei|d|AT|.9|0||12|catuyet,tomden|Lưng lam, bụng bạc, hông hồng.|Tìm về đúng dòng suối nơi sinh ra.~FI;sh:reef;c:#4a7a9a;c2:#fce8e4;c3:#2a4a64;fin:#e89a8a;deep:.6
cahe|Cá Hề Ngọc|Amphiprion gemma|d|TA|.35|0||6|haiquy|Cam ba khoang trắng viền đen.|Chất nhầy giúp sống giữa tua hải quỳ.~FI;sh:reef;c:#f8782a;c2:#f8782a;c3:#ffffff;fin:#ff9a4a;pat:band;ps:.42
cabuomb|Cá Bướm Đêm|Chaetodon nox|d|TV|.4|0||8|sanhodien|Vàng chanh sọc đen, mõm dài.|Kết đôi trọn đời.~FI;sh:reef;c:#f8dc2a;c2:#fff8c8;c3:#1a1a24;fin:#f8e86a;pat:band;ps:.6;deep:1.5
casu|Cá Sư Tử|Pterois radians|d|AT|.5|4|c|1|catuyet,cahe|Vằn đỏ trắng, vây gai xòe như quạt.|Mỗi gai là một ống tiêm nọc.~FI;sh:reef;c:#c8402a;c2:#fff0e0;c3:#5a1a14;fin:#f0a080;pat:band;ps:1.1;fan:1
camapd|Cá Mập Lam|Prionace azurea|d|AT|3.6|5||1|cahoi,haicau|Lam thẫm, bụng trắng, mình thon.|Ngửi giọt máu trong 100 lít nước.~FI;sh:shark;c:#2f5f9a;c2:#f4f8fa;c3:#1f3f6a;fin:#2a558a;pat:
caheo|Cá Heo Băng|Delphinus glaciei|d|AT|2.4|0||9|catuyet,cahoi|Xám lam, hông vàng nhạt.|Gọi nhau bằng tên riêng.~FI;sh:dolphin;c:#5a7288;c2:#f8f8f4;c3:#3a4e60;fin:#4a6074
cavoisat|Kình Đen Trắng|Orcinus regius|d|AT|6|5||5|haicau,camapd|Đen tuyền, bụng và mắt trắng.|Tạo sóng hất hải cẩu khỏi băng.~FI;sh:dolphin;c:#14181e;c2:#ffffff;c3:#14181e;fin:#14181e;big:1
bachtuoc|Bạch Tuộc Biến Sắc|Octopus mutans|d|AT|1.6|3|c|1|cuaquet,soden|Đỏ cam vân tím, tám tay có giác.|Ba tim, chín cụm não, đổi màu trong chớp mắt.~['squid',{c:'#c8502f',c2:'#f0a078',eye:'#f8e08a'}]
haiquy|Hải Quỳ Lửa|Actinia ignea|d|AT|.8|2|c||cahe,tomden|Tua hồng tím đung đưa, đầu tua sáng.|Phóng hàng triệu kim chích khi bị chạm.~['tubes',{c:'#d86a8a',c2:'#f8a8e0',n:9}]
nhimbien|Nhím Biển Tím|Diadema violae|d|TV|.4|3|c|6|rongnho,taobang|Gai dài tím đen như kim.|Gai gãy trong da vẫn tiết độc.~['urchin',{c:'#3a1f5a',c2:'#8a5ac0'}]
soden|Sò Khổng Lồ|Tridacna gemma|d|LO|1.2|0|||Vỏ gợn sóng, thịt lam lục óng ánh.||Nuôi tảo trong thịt để tự có đường.~['clam',{c:'#c8bca8',c2:'#2fb0c8'}]
reubang|Rêu Tuyết|Cladonia nivis|t|SX|.6|0|||Thảm bụi xám lục mọc trên đá.||Mọc 3 mm mỗi năm.~['lichen',{c:'#a8c0a8',c2:'#d8e0c0'}]
thongtuyet|Thông Phủ Tuyết|Picea nivalis|t|SX|6|0|||Tháp nhọn lục đậm, cành trĩu tuyết.||Cành dốc để tuyết tự trượt.~['conifer',{c:'#2f5a4a',c2:'#f4faff',bark:'#5a4436'}]
hoabang|Hoa Tuyết Liên|Saussurea nivis|t|SX|.6|0|||Trắng ngà, lông tơ bao như chăn.||Ấm hơn bên ngoài 10 °C.~BL;c:#fffaf0;c2:#e8f0d8;cen:#8a5ac0;leaf:#8aa88a;h:.5;n:9;layers:3;multi:3`],
[4,`
hodem|Hổ Bóng Tối|Panthera tenebrae|d|AT|2.6|5||1|naiquang,soinam|Lam đen vằn sáng lục mờ.|Tắt vằn sáng ngay trước khi vồ.~CAT;c:#23243f;c2:#4a4a7a;c3:#5af0c0;pat:stripe;ec:#6affd8
naiquang|Nai Gạc Quang|Cervus luminis|d|TV|1.9|0||8|reuxa,duongxi|Tím khói, gạc phủ rêu phát sáng.|Gạc sáng dần khi cả đàn yên tâm.~DEER;c:#5a4f7a;c2:#b8a8d8;c3:#8af0e0;pat:spot;horn:antler;hc:#6af0d0
chonsang|Chồn Lông Đèn|Mustela lucerna|d|AT|.8|1||3|chuotmu,sencuc|Lông hồng tím, chóp đuôi sáng.|Vẫy đuôi làm mồi nhử côn trùng.~WEA;c:#8a5a9a;c2:#f0c8e8;c3:#5a3a6a;pat:mottle;tail:1.1;tr:.15;ec:#ffd06a
chuotmu|Chuột Chũi Mũi Sao|Condylura stellae|d|AT|.4|0||7|bocong|Nâu đen, mũi hồng tua sao.|Ngửi được dưới nước bằng cách thổi bong bóng.~ROD;c:#3a3040;c2:#6a5a70;c3:#241c2a;pat:mottle;ears:.03;noeye:1;beard:#f090b0;tail:.5
gauhang|Gấu Hang Rêu|Ursus cavernae|d|TA|2.4|5||1|namvom,cocden|Lông tím đen mọc rêu sáng.|Ngủ đông theo nhịp địa nhiệt.~BEAR;c:#3a3250;c2:#5a4f74;c3:#2a243a;pat:mottle;shrooms:#8af0c8
khunglong|Kỳ Nhông Thủy Tinh|Proteus vitreus|d|AT|.6|0||2|bocong|Trắng hồng trong suốt, mang đỏ.|Nhịn ăn được mười năm.~LIZ;c:#f0c0c8;c2:#fff0f2;c3:#e0909a;pat:mottle;noeye:1;frill:#e8405a,#ff9aa8
thanlanden|Thằn Lằn Vảy Đèn|Lampropholis nox|d|AT|.7|1||3|bocong,sanholam|Vảy đen, hai dãy đốm lam.|Nhấp nháy theo mã riêng mỗi con.~LIZ;c:#1f1f34;c2:#4a4a70;c3:#5ac8ff;pat:spot;ps:2.4;ec:#5ac8ff
ranma|Rắn Ma|Phasma serpens|d|AT|2.4|5|c|1|chuotmu,cocden|Trắng nhợt, mắt đỏ, bụng tím.|Nọc phát sáng lan trong mạch con mồi.~SN;c:#d8d0e8;c2:#ffffff;c3:#8a6ac0
rongrey|Rồng Komodo Nấm|Varanus fungorum|d|AT|3|5|b|1|thure,naiquang|Đen tím, lưng mọc nấm cam.|Bào tử trong nước bọt làm mồi mê man.~LIZ;c:#3a2f4a;c2:#7a6a8a;c3:#1f182a;pat:mottle;R:.24;H:.4;leg:.1;shrooms:#ff9a4a
oxoan|Ốc Đèn Lồng|Cochlea lampas|d|TV|.6|0||4|sanholam|Vỏ tím trong có ánh vàng bên trong.|Ăn nấm nào vỏ sáng màu ấy.~['snail',{c:'#c8a8d0',c2:'#7a5a8a',shell:'#6a3ab0',shell2:'#ffc86a'}]
ocgai|Ốc Gai Pha Lê|Spinacochlea|d|TV|.5|2|c|2|reuxa|Vỏ lục lam tua cứng.|Gai rỗng chứa dịch tê.~['snail',{c:'#a8c8c0',c2:'#5a8a80',shell:'#1f8a8a',shell2:'#a8fff0',scales:1}]
sendo|Sên Biển Khô|Limax rosae|d|TV|.7|2|a|2|namnhip|Hồng rực đốm vàng, mang xù.|Giữ độc của nấm làm vũ khí.~['slug',{c:'#c83a6a',c2:'#ffd06a',gl:'#ff8ac0'}]
nhentim|Nhện Tơ Quang|Nephila luminis|d|AT|.9|4|c|1|ngaiso,doikm|Tím hồng, khớp chân sáng.|Tơ phát sáng dụ ngài.~SP;c:#4a2a6a;c2:#ff8ae0
nhencao|Nhện Cao Cẳng|Opilio procerus|d|PH|1.6|0||7|namvom|Thân nhỏ, chân dài như que.|Cả bầy nhún nhảy để làm rối mắt kẻ săn.~SP;c:#6a5a7a;c2:#c8b8d8;ll:2.4;lh:2;lr:.026
bohungq|Bọ Kim Quang|Chrysina lumen|d|PH|.4|0||6|sanholam|Vàng kim soi gương.|Phản chiếu làm nó biến mất trong ánh nấm.~BE;c:#c8a02f;c2:#fff0a0
dodom|Đom Đóm Chuỗi|Lampyris catena|d|TV|.3|0||26|reuxa|Nhỏ, bụng vàng lục chớp sáng.|Hàng nghìn con chớp cùng nhịp.~['arth',{body:[[-.4,.5,.2,.45],[.1,.52,.19,.22],[.38,.5,.14,.15]],legs:3,ll:.35,lh:.15,c:'#2a2430',c2:'#e0a03a',pat:'',ant:.3,lr:.025,wings:['#d8ccf0','#5a4a7a'],hover:1,honey:'#d8ff5a'}]
retnhp|Rết Lam|Scolopendra azurea|d|AT|1.4|4|c|1|chuotmu,bocong|Xanh lam, chân cam.|Mười bốn đôi chân đi như sóng.~['centi',{c:'#1f4a8a',c2:'#3a8ad8',leg:'#ff9a3a'}]
doidom|Dơi Lửa Đêm|Pipistrellus ignis|d|AT|.7|0||16|ngaiso,dodom|Nâu cam, cánh đen.|Ăn 3.000 côn trùng mỗi đêm.~['bat',{c:'#b8602a',c2:'#f0b070',wing:'#3a2a34'}]
doiqua|Dơi Quạ|Pteropus nox|d|TV|1.7|0||10|chuongdem|Đầu cáo hung, cánh rộng.|Gieo hạt xa hơn mọi loài chim.~['bat',{c:'#6a3f2a',c2:'#d8a06a',wing:'#2a2030'}]
cumeod|Cú Lợn Bạc|Tyto argentum|d|AT|1.1|2||1|chuotmu|Mặt tim trắng, lưng bạc.|Tai lệch nhau để định vị theo chiều cao.~BI;c:#a89ac0;c2:#fff4f0;head:#fffaf4;beak:#e8c8b0;span:1.4
quabong|Quạ Bóng Tối|Corvus umbrae|d|PH|1|1||9|naiquang,gauhang|Đen ánh tím, mắt trắng.|Dùng que câu ấu trùng.~BI;c:#1a1628;c2:#3a2f5a;head:#1a1628;beak:#2a2430;span:1.35
ngailam|Ngài Tơ Lam|Bombyx caerulea|d|TV|.4|0||9|duongxi|Lam nhạt óng, râu lông.|Tơ dẫn điện yếu.~BF;c:#c8d8f0;w1:#4a9af0;w2:#a8d8ff;w3:#ffffff
buommat|Bướm Mắt Cú|Caligo nox|d|TV|.5|0||3|chuongdem|Nâu tím, hai đốm mắt vàng.|Xòe cánh thành khuôn mặt cú.~BF;c:#3a2a3a;w1:#6a3f6a;w2:#a86a5a;w3:#ffc83a
cocgai|Cóc Sừng Đêm|Ceratophrys nox|d|AT|.4|1||1|bohungq,chuotmu|Lục tím, miệng rộng bằng thân.|Nuốt con mồi to bằng chính mình.~FR;c:#4a5a3a;c2:#d8c8a8;c3:#8a3a6a;eye:#e0503a;pad:#6a5a4a;wart:1
echthuy|Ếch Kính Đêm|Hyalinobatrachium|d|AT|.35|0||6|dodom|Trong lục, thấy cả tim đập.|Giấu máu vào gan khi ngủ để trong hơn.~FR;c:#8ae0a8;c2:#e8fff0;c3:#4ac0a0;eye:#ffd84a;pad:#a8f0c8
chuongdem|Chuông Đêm|Campanula noctis|t|SX|1.4|0|||Chuông hoa lam rủ, lòng sáng vàng.||Mở khi nghe tiếng dơi.~['lantern',{c:'#4a6ae0',c2:'#c8e0ff',n:6}]
caymau|Cây Mạch Máu|Sanguidendron|t|SX|5|1|||Thân tím, tán đỏ thẫm, nhựa đỏ sáng.||Hút sắt từ quặng nên lá có vị kim loại.~TR;bark:#3a2a44;leaf:#8a1f3f,#c83a5a,#5a1a3a;tiers:2
tinhthe|Bụi Tinh Thể|Crystallus vivus|t|SX|1.6|2|c|||Trụ tím mọc chùm tinh thể hồng.|Lớn bằng cách kết khoáng từ sương.~['cactus',{c:'#5a4a8a',c2:'#8a7ac0',cry:'#ff9ae0'}]
namma|Nấm Bóng Ma|Omphalotus phasma|n|PH|.7|3|a||caymau|Trắng lục sáng, mọc bậc trên gỗ.|Sáng đẹp nhất khi độc nhất.~SH;c:#a8f0c8;c2:#e8fff4;gl:#6affb8;n:9
namluoi|Nấm Lưỡi Rồng|Lingua draconis|n|PH|.8|0|||caymau|Phiến đỏ cam như lưỡi lửa.|Giòn, vị như gà nướng.~['fungus',{t:'bracket',c:'#e8502a',c2:'#ffd08a',c3:'#3a2a44'}]
namngoc|Nấm Ngọc Lam|Entoloma gemma|n|PH|.4|2|a||reuxa|Lam ngọc toàn thân, mũ nón nhọn.|Sắc lam đổi sang xanh lục khi bị bẻ.~SH;c:#2f6ae8;c2:#8ab0ff;gl:#6aa0ff;n:7;h:1.3;R:.34`],
[5,`
kylan|Bạch Mã Mây|Equus nubis|d|TV|2.3|1||8|comay,senmay|Trắng ngần, bờm như khói.|Phi trên mây mỏng mà không lún.~DEER;c:#f4f2f6;c2:#ffffff;c3:#d8d4e4;pat:mottle;R:.35;neck:.72;head:.52;hr:.16;ears:.17;mane:#e8f0ff;tail:.95;tr:.1;horn:uni;hc:#f8e4b0
deleo|Sơn Dương Vách Mây|Capra nubium|d|TV|1.4|1||7|comay,reumay|Nâu lam, sừng cong răng cưa.|Leo vách gần thẳng đứng để liếm muối.~DEER;c:#8a7a74;c2:#f0e8e0;c3:#4a4048;pat:side;horn:ram;hc:#a89a84;R:.31;neck:.45;up:.7
gautruc|Gấu Trúc Mây|Ailuropoda nubis|d|TV|1.6|2||2|tremay|Trắng, tai và chân đen, quầng mắt.|Ăn 14 giờ mỗi ngày.~BEAR;c:#f4f2ec;c2:#f8f6f0;c3:#1c1a1e;pat:saddle;mask:1;fang:0;ears:.17
gautrucdo|Gấu Trúc Đỏ|Ailurus rubens|d|TA|.9|0||2|tremay,quamay|Đỏ hung, mặt trắng, đuôi khoang.|Đuôi làm chăn và gối.~WEA;c:#b8501f;c2:#3a1c14;c3:#e8a058;pat:mottle;tail:1.2;tr:.17;ears:.2;R:.25;H:.42
baomay|Báo Gấm Mây|Neofelis nubium|d|AT|1.9|4||1|deleo,gautrucdo|Vàng xám mảng mây viền đen.|Xuống cây bằng đầu nhờ khớp cổ chân xoay.~CAT;c:#c0a888;c2:#f8f0e0;c3:#4a3f3a;pat:leaf;ps:1.3;tail:1.4;tr:.09
soimay|Sói Lông Mây|Canis nubis|d|AT|1.6|4||6|kylan,deleo|Trắng lam, lông như sương.|Hú thành hòa âm để giả bầy đông hơn.~DOG;c:#d0dcec;c2:#ffffff;c3:#8aa0c0;pat:saddle;mane:#f4f8ff;tr:.15;ec:#f8c84a
thobong|Thỏ Bông Mây|Ochotona nubis|d|TV|.4|0||9|comay|Tròn xù trắng hồng.|Phơi cỏ thành đống để dành.~['hopper',{c:'#f8e4e0',c2:'#ffffff',bun:1,ear:'#ffb8b8'}]
socbay|Sóc Bay|Glaucomys nubis|d|TV|.4|0||6|quamay|Xám lam, bụng trắng, màng da.|Lượn 90 m giữa hai đảo.~ROD;c:#8a94a8;c2:#ffffff;c3:#5a6478;pat:saddle;tail:1.2;tr:.13;tup:.5;wing:{k:'bat',span:.95,c:'#8a94a8',c2:'#f4e8e4'}
nganma|Thiên Nga Tuyết|Cygnus nubis|d|TV|1.9|1||8|senmay|Trắng, cổ dài, mỏ đen cam.|Bay cao 8.000 m qua đỉnh núi.~BI;c:#f8f8fc;c2:#ffffff;head:#ffffff;beak:#e8803a;span:1.6;nk:.62
secodo|Sếu Đầu Đỏ|Grus antigone|d|TA|1.6|0||6|comay,cachuon|Xám ngọc, đầu đỏ.|Nhảy múa đôi quanh năm.~RU;c:#a8b8c8;c2:#d8402a;leg:#d88a7a;beak:#8a9a8a
honghac|Hồng Hạc Mây|Phoenicopterus nubis|d|LO|1.4|0||18|phudu|Hồng đào, chân dài, mỏ cong.|Càng ăn nhiều phù du càng hồng.~RU;c:#f8909a;c2:#ffd0cc;leg:#f0707a;beak:#3a2a2a
daibangm|Đại Bàng Bão|Haliaeetus procellae|d|AT|2.4|4||1|cachuon,thobong|Nâu đen, vai trắng, mỏ vàng to.|Cưỡi gió trước mặt bão.~BI;c:#2f2a30;c2:#f4f0ec;head:#3a3238;beak:#f8b82a;span:1.7
cat|Cắt Sao Băng|Falco meteoris|d|AT|1|2||1|senmayc,enkiem|Lam xám, má đen, ngực vằn.|Bổ nhào 380 km/giờ.~BI;c:#4a5a74;c2:#f4e8d8;head:#2f3a4c;beak:#f0c83a;span:1.4;sword:1
senmayc|Sẻ Ngũ Sắc|Tangara iridis|d|TV|.3|0||20|quamay|Lam, lục, vàng, cam trên cùng một thân.|Cả đàn như cầu vồng vỡ.~BI;c:#1fa0d8;c2:#ffb83a;head:#3ac86a;beak:#2a2a2a;span:.95
vetmao|Vẹt Mào Hoàng Hôn|Cacatua vesperi|d|TV|.8|0||9|quamay|Trắng hồng, mào cam.|Gõ que làm trống gọi bạn.~BI;c:#f8d8d4;c2:#ffffff;head:#fff0ec;beak:#6a6068;span:1.25
tricong|Trĩ Sao|Argusianus stellae|d|TA|1.8|0||2|comay,buomkinhm|Nâu vàng, lông đuôi đầy mắt sao.|Dọn sân khấu sạch lá trước khi múa.~['bird',{c:'#8a5a34',c2:'#f0d8a8',head:'#3a7ac0',beak:'#e8d8b0',span:1.15,pairs:1,fan:['#a87a4a','#f0d08a','#2a2a5a']}]
chimbaod|Chim Báo Bão|Hydrobates procellae|d|LO|.6|0||14|phudu|Đen khói, trán trắng.|Chạy trên mặt mây như chạy trên nước.~BI;c:#2f3440;c2:#8a94a4;head:#3a404c;beak:#1a1a1a;span:1.2;sword:1
buomkinhm|Bướm Cánh Pha Lê|Greta nubis|d|TV|.35|0||12|hoamay|Cánh trong, viền hồng đỏ.|Cánh không phản sáng nên gần như vô hình.~BF;c:#4a3a4a;w1:#e8f4ff;w2:#fff0f8;w3:#ff9ab0
buomnang|Bướm Nắng|Urania solis|d|TV|.4|0||12|hoamay|Vàng cam ánh lục.|Di cư theo dải nắng.~BF;c:#2a2a1a;w1:#ffc02a;w2:#ff8a3a;w3:#8af0a0
ongmay|Ong Bông|Bombus nubis|d|TV|.35|1|c|10|hoamay|Tròn xù trắng cam.|Rung cơ để giữ ấm ở độ cao lớn.~['arth',{body:[[-.4,.6,.34,.42],[.14,.64,.3,.3],[.5,.58,.2,.2]],legs:3,ll:.4,lh:.2,c:'#f0a04a',c2:'#fff4e4',pat:'ring',ant:.28,lr:.035,wings:['#ffffff','#a8b8d8'],fuzz:['#fff0dc','#f0a04a'],hover:1}]
boruay|Bọ Rùa Bảy Sao|Coccinella stellata|d|AT|.35|0|a|7|vedien|Đỏ bóng chấm đen.|Chảy máu vàng đắng khi bị bắt.~BE;c:#d8281f;c2:#1a1414;pat:spot;mand:0;body:[[-.15,.42,.46,.55],[.42,.34,.2,.16]]
suathaom|Sứa Trăng Mây|Aurelia nubis|d|LO|1.4|2|c|9|phudu|Trong lam, bốn vòng hồng.|Xếp hàng theo luồng gió.~['jelly',{c:'#c8d8ff',c2:'#ffb8e0',ten:14,R:.8}]
camaymap|Cá Kiếm Mây|Xiphias nubis|d|AT|2.6|3||2|cachuon,cabaccmay|Lam tím, mõm kiếm.|Chém đàn cá chuồn bằng mõm.~FI;sh:shark;c:#3a4a9a;c2:#e8ecff;c3:#2a3470;fin:#4a5ab8;pat:;bill:1
cabaccmay|Cá Cơm Mây|Engraulis nubis|d|LO|.35|0||26|phudu|Bạc nhỏ sọc lam.|Xoay thành quả cầu để rối mắt.~FI;sh:reef;c:#a8c8e8;c2:#ffffff;c3:#5a8ac8;fin:#d8e8f8;deep:.55
duoimay|Đuối Hồng Mây|Myliobatis roseus|d|LO|2.2|0||7|phudu|Hồng phấn, bụng trắng.|Bay thành chữ V.~['manta',{c:'#e88aa8',c2:'#fff4f4',gl:'#ffe08a',span:1.7}]
rongxanh|Rồng Lụa Ngọc|Draco viridis|d|AT|7|3||1|duoimay,nganma|Ngọc lục viền vàng, bờm trắng.|Mang mưa tới nơi nó cuộn mình.~SN;c:#1f9a78;c2:#f8f0c0;c3:#5ae0b0;swim:1;fin:#f8d86a;mane:#ffffff;sky:1
tremay|Trúc Mây|Bambusa nubis|t|SX|4|0|||Thân trắng xanh, lá mảnh.||Mọc 90 cm mỗi ngày.~['bamboo',{c:'#a8c8b0',c2:'#f0f0d8',leaf:'#7ab87a',n:9}]
hoamay|Đỗ Quyên Mây|Rhododendron nubis|t|SX|1.5|2|a|||Cụm hoa hồng rực trên lá xanh đậm.|Mật gây say, chỉ ong bông chịu được.~BL;c:#f04a8a;c2:#ffd0e0;cen:#fff0b0;leaf:#2f6a4a;n:6;multi:5;L:.42;W:.32
quamay|Đào Tiên|Prunus nubis|t|SX|4|0|||Tán hoa hồng nhạt, quả đào mọng.||Quả hồi sức, chín quanh năm.~TR;bark:#6a4a44;leaf:#ffb8d0,#ff9ab8,#fff0f4;tiers:2;twist:1
comay|Cỏ Lụa Mây|Stipa nubis|t|SX|.8|0|||Sợi trắng bạc mềm như tóc.||Gợn sóng theo từng cơn gió.~['plume',{c:'#c8dcc8',c2:'#ffffff',eye:'#ffffff',ring:'#f8f0ff',n:20,thin:1}]
reumay|Nấm Mây Hồng|Tremella nubis|n|PH|.6|0|||quamay|Khối keo hồng trong xếp nếp.|Nấu lên ngọt mát, hồi năng lượng.~['fungus',{t:'cup',c:'#f08ab0',c2:'#ffd8e8',c3:'#ffffff',n:8}]`]];
{const PRE={CAT,DOG,DEER,COW,BEAR,ROD,WEA,LIZ,ELE,PIG},KM={d:'dv',t:'tv',n:'nam',l:'lai'};
const val=v=>v.includes(',')&&!v.startsWith('{')&&!v.startsWith('[')?v.split(','):v===''?'':/^[{[]/.test(v)?(new Function('return '+v))():isNaN(v)?v:+v;
const kv=s=>{const o={};let d=0,c='',P=[];for(const ch of s){if('{['.includes(ch))d++;if('}]'.includes(ch))d--;if(ch===';'&&!d){P.push(c);c=''}else c+=ch}c&&P.push(c);P.forEach(p=>{const i=p.indexOf(':');o[p.slice(0,i)]=val(p.slice(i+1))});return o};
const SEP={BL:o=>BL(o.c,o.c2,o.cen,o.leaf,o),TR:o=>TR(o.bark,o.leaf,o),BI:o=>BI(o.c,o.c2,o.head,o.beak,o),FI:o=>FI(o.sh,o.c,o.c2,o.c3,o.fin,o),BE:o=>BE(o.c,o.c2,o),SP:o=>SP(o.c,o.c2,o),BF:o=>BF(o.c,o.w1,o.w2,o.w3),SN:o=>SN(o.c,o.c2,o.c3,o),FR:o=>FR(o.c,o.c2,o.c3,o.eye,o.pad,o),RU:o=>RU(o.c,o.c2,o.leg,o.beak,o),SH:o=>SH(o.c,o.c2,o.gl,o)};
D3.concat(typeof D4==='undefined'?[]:D4).forEach(([w,t,xt])=>t.trim().split('\n').forEach(l=>{const cut=l.indexOf('~'),f=l.slice(0,cut).split('|'),m=l.slice(cut+1);const F=f.slice(0,7),rest=f.slice(7).filter(x=>x!==''),tail=rest.slice(-2);rest.slice(0,-2).forEach(x=>/^[abc]$/.test(x)?F[7]=x:/^\d+$/.test(x)?F[8]=x:F[9]=x);let mm;if(m[0]==='[')mm=(new Function('return '+m))();else{const i=m.indexOf(';'),h=m.slice(0,i),o=kv(m.slice(i+1));if(o.head!=null&&PRE[h])o.head=+o.head;mm=PRE[h]?P(PRE[h],o):SEP[h](o)}
 S.push({id:F[0],w,k:KM[F[3]],n:F[1],l:F[2],r:F[4],z:+F[5],d:+F[6]||0,tox:F[7]||'',herd:+F[8]||1,food:F[9]?F[9].split(','):[],look:tail[0],trait:tail[1],m:mm,...(xt||{})})}))}
typeof addD5==='function'&&addD5();addD6();
// Độc tính và tập tính bầy của 120 loài đầu; '' = không độc
const TOX={amsuong:'c',buomkinh:'a',nhenman:'c',moithap:'',bocap:'c',ranguong:'c',sanhodien:'c',suathuy:'c',luonsam:'c',mucbong:'c',namnhip:'a',reuxa:'b',sencuc:'a',retdot:'c',namdoat:'b',dayset:'c',suakhi:'c',vedien:'c',vuongmien:'a',hamsoi:'c',vayren:'a',echcanhla:'a',trungdat:'a',buomlua:'a',sunhim:'c',quediem:'a',onghoang:'c',meobocap:'c',thanlan:'',xuongkinh:'a',saosan:'c',calongden:'',thanhong:'c',sanholam:'a',choangsao:'a',namphao:'b',ngaiso:'',soinam:'c',cocden:'b',nhimphale:'c',namdu:'a',chuonset:'c'};
const HERD={huoureu:8,ocvom:2,buomkinh:9,caocay:2,bomun:9,tegiap:3,linhduong:14,moxeng:4,soibom:7,dieu4:3,moithap:16,choncanh:8,lacda:7,bosuong:12,chuotnhay:7,kenken:4,tomden:26,duoiloc:5,suathuy:6,cuaquet:5,bocong:6,sencuc:3,doikm:14,thure:4,voimay:3,suakhi:6,enkiem:18,vedien:7,echcanhla:4,chuonla:5,kienmat:12,buomlua:11,nguaung:5,sunhim:3,thonai:3,thanlan:2,onghoang:12,teteda:1,caodoi:5,huebien:5,cangua:3,ruasanho:2,ngaiso:7,soinam:6,cocden:2,nhimphale:2,cachuon:20,chuonset:5,naimay:7,meocu:3,phuongcong:2};
S.forEach(s=>{if(s.tox==null)s.tox=TOX[s.id]||'';if(!s.herd)s.herd=HERD[s.id]||1;if(!s.z){const m=(s.s||'').replace(/(\d),(\d)/g,'$1.$2').match(/([\d.]+)(?:–([\d.]+))?\s*(mm|cm|m|km)?/);let v=m?+(m[2]||m[1]):1;const u=(s.s||'').includes('cm')&&!/ m/.test(s.s)?.01:(m&&m[3]==='mm')?.001:(m&&m[3]==='cm')?.01:1;s.z=v*u*(s.s&&s.s.includes('vai')?1.45:1)}});
// Kích thước trong trò chơi (m): đủ lớn để nhìn thấy, đủ gọn để không che cảnh
const GZ={cothu:17,odu:11,namvom:15,voimay:16,kinhbang:13,giuncay:9,bongkhi:9,taobang:6,dayset:6,duoibao:9,rongruy:9,suakhi:3.2,cochuong:1.8,tresao:7,binhnuoc:7,cokinh:7,phudu:2.4,diaydong:1.6,denlong:1.3,senmay:4,bocanh:2.6,moithap:1.6,tomden:.5};
S.forEach(s=>s.g=s.fl?s.z:s.gz||(s.chu&&s.d6?s.z:0)||GZ[s.id]||Math.min(12,Math.max(s.k==='tv'||s.k==='nam'?.7:.42,s.z)));
S.forEach(s=>{if(s.food&&!s.fl)E.forEach(e=>{if(e.a===s.id&&e.t==='an'&&!s.food.includes(e.b))s.food.push(e.b)})});
{const id=new Map(S.map(s=>[s.id,s])),has=new Set(E.map(e=>e.a+'>'+e.b));S.forEach(s=>(s.food||[]).forEach((f,i)=>{const b=id.get(f);if(!b||b.w!==s.w&&b.w!==s.b&&s.w!==b.b&&!(s.nc||b.nc||s.phuc||b.phuc))throw Error('food '+s.id+' '+f);if(has.has(s.id+'>'+f))return;E.push({a:s.id,b:f,t:b.r==='SX'&&/buom|ong|ngai|ruoi/.test(s.id)&&i<2?'cs':'an',x:s.r==='PH'?'Phân hủy phần chết':b.r==='SX'?(/buom|ong|ngai|ruoi/.test(s.id)?'Lấy mật và thụ phấn':'Ăn lá, quả hoặc hạt'):s.herd>3?'Săn cùng cả bầy':'Săn một mình'})}));
 S.forEach(s=>{if(!s.food)s.food=E.filter(e=>e.a===s.id&&e.t==='an').map(e=>e.b)});
 // mô tả suy ra từ thuộc tính cho các loài đợt 3
 const name=i=>id.get(i).n;S.forEach(s=>{if(s.act)return;const eat=s.food.map(name).join(', '),by=E.filter(e=>e.b===s.id&&e.t==='an').map(e=>name(e.a));
  s.s=(s.k==='tv'||s.k==='nam'?'Cao ':'Dài ')+(s.z<1?Math.round(s.z*100)+' cm':String(s.z).replace('.',',')+' m');
  s.act=s.rg?'Chỉ sống trên Đảo Rồng. ':s.fan?'Chỉ sống trên Fansipan. ':s.dao?'Chỉ có ở Đảo Cô Lập, không gặp ở đâu khác. ':s.tt?'Thần thoại '+s.den+'. Chỉ gặp quanh '+({d0:'Thần Mộc',d1:'Bộ Xương Tổ Long',d2:'Kim Tự Tháp Mặt Trời',d3:'Núi Băng Vĩnh Cửu',d4:'Nấm Mẹ',d5:'Quần Đảo Bay',b5:'Vạn Lý Trường Thành cổ'})[s.tt]+'. ':s.tsu?'Động vật tiền sử còn sót lại. ':s.zn?(s.b==='nuoc'?'Sống cả trên bờ lẫn dưới nước, quanh '+s.zn.toLowerCase()+'. ':`Sống ở dải ${s.zn.toLowerCase()}, nơi ${WORLDS[s.w].n} giáp ${WORLDS[s.b].n}. `):'';s.act+=s.fl?['Mọc sát đất thành thảm, che phủ nền và giữ ẩm.','Bụi rậm, là chỗ trốn và chỗ làm tổ của thú nhỏ.','Tầng cây thấp, mọc dưới bóng những cây cao hơn.','Tầng cây trung bình, tạo mái che liền nhau.','Tầng cây lớn nhất, vươn lên trên mọi cây khác.'][s.tier]:s.k==='tv'?'Mọc thành cụm ở nơi đủ nước và ánh sáng hợp với mình.':s.k==='nam'?'Mọc quanh gốc cây và gỗ mục, nhiều nhất sau mưa.':s.herd>=12?`Sống theo đàn lớn khoảng ${s.herd} con; một con hoảng thì cả đàn cùng đổi hướng.`:s.herd>=4?`Đi theo bầy khoảng ${s.herd} con, ${s.r==='AT'?'vây con mồi từ nhiều phía':'thay nhau canh gác'}.`:s.herd>=2?'Thường đi theo đôi hoặc nhóm rất nhỏ.':'Sống đơn lẻ, giữ lãnh địa riêng.';
  s.eco=(eat?`Ăn ${eat}. `:'')+(by.length?`Là thức ăn của ${by.slice(0,3).join(', ')}.`:s.r==='AT'?'Đứng gần đỉnh chuỗi thức ăn.':s.r==='SX'?'Nuôi nhiều loài ăn thực vật quanh nó.':'Ít bị săn, góp phần giữ vùng đất cân bằng.');
  s.scan=s.k!=='dv'?'Đứng gần và giữ máy quét ba giây.':s.d>=4?'Quét từ xa hoặc trên cao, luôn chừa đường lui.':s.herd>=8?'Tiếp cận chậm từ phía dưới gió để đàn không chạy.':'Đứng yên cho nó quen rồi mới giơ máy quét.'})}
