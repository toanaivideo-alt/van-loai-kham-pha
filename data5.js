// Thảm thực vật nhiều tầng: 60 loài. f: tầng (4 cây lớn, 3 cây trung bình, 2 cây thấp, 1 bụi rậm, 0 sát đất); h: cao (m); den: mật độ
const D5=[[0,`
chodo|Chò Chỉ Khổng Lồ|Parashorea gigas|4|34|1|Thân thẳng tắp xám bạc, rễ bạnh cao quá đầu người.|Tán vượt hẳn lên trên rừng, là nơi chim săn mồi làm tổ.~big;bark:#8a8272;leaf:#3f6a2c,#5c8a38,#86ac4e;butt:5;cr:.42
dacothu|Đa Rễ Buông|Ficus pendula|4|22|.6|Nhiều thân phụ, rễ thả từ cành xuống đất.|Một cây già có thể trông như cả khu rừng.~big;bark:#6e5c48;leaf:#2f5a2a,#4a7a34,#6f9a48;butt:7;wide:1;roots:1
sauvang|Sấu Rừng|Dracontomelon silvae|3|13|1.2|Tán tròn dày, quả vàng nhỏ.|Quả chua, thú ăn lá rất thích.~broad;bark:#6a5a44;leaf:#46702e,#648e3a,#8fb254;fr:#e0b040
codau|Cọ Dầu Lá Quạt|Livistona silvae|3|10|1|Thân cột, lá quạt xòe rộng.|Lá che mưa cho thú nhỏ.~palm;bark:#7a684e;leaf:#4a7c34,#7aa848;n:16
chuoirung|Chuối Rừng Hoa Đỏ|Musa rubra|2|4.2|1.3|Tàu lá bản lớn, bắp đỏ tươi.|Thân chứa đầy nước, uống được khi khát.~banana;leaf:#5c9a3a,#8cc452;fl:#d8382c
duongxithap|Dương Xỉ Thân Gỗ|Cyathea minor|2|3.6|1.3|Lá xẻ lông chim, ngọn non cuộn tròn.|Có từ thời khủng long.~palm;bark:#4a3a2c;leaf:#4f8a3a,#86b856;n:14;fern:1;pod:1
bumrung|Bụi Mua Tím|Melastoma silvae|1|1.7|1.4|Lá nhám, hoa tím hồng.|Quả chín nứt để lộ hạt ngọt.~bush;leaf:#3f6a30,#5f8a3e,#84a650;fl:#c25ad0
maygai|Bụi Mây Gai|Calamus horridus|1|2.1|1.1|Rậm rịt, thân leo có gai.|Chỗ trốn an toàn của thú nhỏ.~bush;leaf:#4a7434,#6f9844,#98b85a;big:1
raydat|Ráy Tai Voi|Alocasia ripae|0|1|1.5|Lá hình tim to như cái ô.|Luôn hướng mặt lá về chỗ sáng.~broadleaf;leaf:#3f7a34,#74a84c
quyetdat|Quyết Thảm|Pteridium silvae|0|.75|2|Lá kép mềm, phủ kín nền rừng.|Giữ ẩm cho đất và mầm non.~fernlow;leaf:#4c8238,#8ab452`],[1,`
baobabgia|Bao Báp Cổ|Adansonia vetus|4|18|.35|Thân phình như chiếc bình, cành ngắn như rễ.|Trữ được 100.000 lít nước.~baobab;bark:#9a7a60;leaf:#7a8a3a,#9aa84a,#b8bc62
muongvang|Muồng Vàng|Cassia aurea|4|15|.6|Tán ô rộng, phủ hoa vàng.|Mùa khô rụng hết lá rồi nở hoa.~umb;bark:#6a4e38;leaf:#8a9438,#a8a848,#d8b840;fl:#f0c838
xoandong|Xoan Đồng|Melia campi|3|9|1|Tán thưa lọt nắng, cành xòe.|Gỗ đắng, mối không ăn.~broad;bark:#7a604a;leaf:#7a8c3c,#9aa84c,#bcc068
sungdong|Sung Đồng Cỏ|Ficus campestris|3|8|.8|Gốc to, quả mọc thẳng trên thân.|Nuôi gần như mọi loài ăn quả.~broad;bark:#8a7458;leaf:#5e7a34,#80963f,#a2b054;fr:#c8502c
keothap|Keo Gai Thấp|Vachellia nana|2|3.6|1.2|Tán dẹt, gai trắng dài.|Kiến sống trong gốc gai và canh cây.~umb;bark:#6a4a34;leaf:#8a9446,#a8aa58,#c4c070
chalado|Chà Là Dại|Phoenix campi|2|4|.8|Lá lông chim cứng, chùm quả cam.|Quả ngọt sau trận mưa đầu mùa.~palm;bark:#7a5c40;leaf:#7a9444,#a8b45c;n:14;fern:1;fr:#d8782c
buitaodai|Bụi Táo Dại|Ziziphus campi|1|1.8|1.3|Cành đan dày, quả đỏ.|Chim tổ kín bên trong.~bush;leaf:#7c8840,#9aa250,#b8b868;fl:#c8402c
buixo|Bụi Xô Bạc|Salvia argentea|1|1.2|1.4|Lá xám bạc thơm, bông tím.|Mùi thơm đuổi ruồi.~bush;leaf:#8a947a,#a8b092,#c4c8ae;fl:#7a62c8
cuckho|Cúc Khô Vàng|Helichrysum campi|0|.7|1.6|Hoa vàng như giấy.|Hoa giữ màu cả năm.~flower;leaf:#8a944e,#b0b068;fl:#f0c030
covoi|Cỏ Voi|Cenchrus gigas|0|1.6|1.8|Bụi cỏ cao quá đầu, bông tím nâu.|Sư tử hay nằm rình trong này.~reed;leaf:#a89848,#d0bc68;fl:#a87860`],[2,`
xuongrongcot|Xương Rồng Cột|Carnegia titan|4|12|.7|Cột khía cao, tay cong lên trời.|Sống 200 năm, mỗi năm chỉ cao thêm vài centimet.~saguaro;bark:#5f7a4a;leaf:#7a9458;fl:#f8f0e0
huyetrong|Huyết Rồng|Dracaena rubra|4|10|.5|Tán hình ô khít như bàn tay, nhựa đỏ.|Hứng sương bằng tán, nhỏ xuống gốc.~dragon;bark:#a08a74;leaf:#5a7a54,#7e9c66
josua|Cây Giơ Tay|Yucca brachiata|3|6|1|Cành vặn, đầu cành là chùm lá nhọn.|Chỉ một loài ngài thụ phấn được cho nó.~josh;bark:#7a5e44;leaf:#7c9058,#a6b070
chalasa|Chà Là Ốc Đảo|Phoenix oasis|3|11|1.4|Thân thon, tàu lá dài, chùm quả nâu.|Chỉ mọc gần mạch nước.~palm;bark:#8a6844;leaf:#6a8c48,#9cb060;n:18;fern:1;fr:#a8501c;wet:1
bachxi|Bách Xù Sa Mạc|Juniperus deserti|2|3.6|1|Thân vặn xoắn, tán xanh xám.|Cành chết đứng hàng trăm năm.~twist;bark:#8a6a50;leaf:#6a7c5a,#8a9a70,#a4ae86
lieubach|Liễu Bách Cát|Tamarix arenae|2|3.4|1|Cành lông vũ hồng nhạt.|Tiết muối thừa qua lá.~weep;bark:#7a5a48;leaf:#9a9a7a,#c8a4a0,#e0b8b4
buingai|Bụi Ngải Cát|Artemisia arenae|1|1.1|1.7|Tròn, xám bạc, thơm hắc.|Giữ cát đứng yên quanh gốc.~bush;leaf:#9a9c80,#b4b498,#ccc8ae
buigailua|Bụi Gai Lửa|Fouquieria ignis|1|2.6|1.1|Roi gai dựng đứng, đầu nở hoa đỏ.|Ra lá trong hai ngày sau mưa.~ocot;bark:#7a6450;leaf:#7e9450,#a0b064;fl:#f0502c
thuasa|Thùa Lam|Agave caerulea|0|1|1.5|Hoa thị lá dày xanh lam, viền gai.|Nở một lần rồi chết.~agave;leaf:#6a9088,#9ab8a8
hoamua|Hoa Sau Mưa|Eschscholzia arenae|0|.45|1.6|Thảm hoa cam tím ngắn ngày.|Hạt ngủ mười năm chờ một trận mưa.~flower;leaf:#7a8a58,#a0a870;fl:#f08a3c`],[3,`
vansamdai|Vân Sam Đại Hàn|Picea gigas|4|28|1.1|Ngọn nhọn, cành rủ phủ tuyết.|Cành dốc để tuyết tự trượt xuống.~pine;bark:#5a463a;leaf:#2f5244,#486e58;snow:1
thongdo|Thông Đỏ Bờ Băng|Pinus glaciei|4|20|.6|Thân cam trần, tán chỉ ở ngọn.|Rễ bám được trên đá.~scots;bark:#a8623c;leaf:#3c5e48,#58805c,#d8e4e8
linhsam|Linh Sam Bạc|Abies argentea|3|11|1.4|Lá hai mặt, mặt dưới bạc.|Mùi nhựa át cả mùi thú.~pine;bark:#6a5a50;leaf:#4a7268,#7a9e94;snow:1
duongtuyet|Dương Rung Vàng|Populus nivis|3|10|.8|Thân trắng, lá vàng rung liên tục.|Cả rừng chung một bộ rễ.~birch;bark:#dcd8cc;leaf:#c89a2c,#e0bc4c,#f0d880
thonglun|Thông Lùn Tuyết|Pinus pumila nivis|2|2.8|1.4|Thân bò, tán đọng tuyết.|Nằm rạp dưới tuyết suốt mùa đông.~pine;bark:#5a4a3e;leaf:#3f6654,#5e8a70;snow:1;fat:1
lieulun|Liễu Lùn Đỏ|Salix rubra|2|2.4|1|Cành trần đỏ tươi trên nền tuyết.|Chồi non cứu đói cho thỏ.~redwig;bark:#a83a2c;leaf:#c8604c
buibachxu|Bụi Bách Xù|Juniperus nivis|1|1.3|1.6|Rậm thấp, quả xanh lam.|Quả làm ấm người.~bush;leaf:#4a6e5e,#6a8e7c,#dce8ec;fl:#4a62b0
buivietquat|Bụi Việt Quất Tuyết|Vaccinium nivis|1|.9|1.6|Lá chuyển đỏ thu, quả tím.|Gấu ăn 30.000 quả mỗi ngày.~bush;leaf:#8a3a34,#b05a40,#d0885c;fl:#3a3a90
reutuyet|Rêu Tuần Lộc|Cladonia nivis|0|.35|1.6|Cụm trắng xám như san hô.|Mười năm mới cao một đốt ngón tay.~moss;leaf:#b8c4b4,#dce4d8
bongtuyet|Bông Tuyết Đầm|Eriophorum nivis|0|.7|1.4|Ngọn bông trắng trên thân mảnh.|Bông giữ ấm cho mầm.~cotton;leaf:#8a9a78,#b0b898;fl:#ffffff`],[4,`
trunam|Trụ Nấm Trời|Colossomyces caeli|4|26|.8|Mũ rộng như mái nhà, phiến phát sáng.|Bào tử rơi như tuyết xanh.~mush;bark:#6a5c84;leaf:#4a3a8a;gl:#5affe0
nguyetque|Nguyệt Quế Rủ|Lunasalix pendula|4|18|.7|Tán rủ như thác, lá phát sáng lam.|Sáng theo nhịp gió.~weep;bark:#3a3450;leaf:#3a6aa8,#5aa8d8,#9aecff;glow:1
sanhonam|Nấm Tháp Hồng|Pagoda mycelis|3|8|1.1|Mũ hồng xòe rộng trên thân cao.|Không lá, ăn mùn qua sợi ngầm.~mush;bark:#e8c8d8;leaf:#c84a8a;gl:#ffb0e0
liemquang|Liễm Quang|Umbrolux silvae|3|9|1.1|Tán tím than, gân lá sáng.|Nuôi vi khuẩn sáng trong gân.~broad;bark:#40384e;leaf:#4a3c7c,#6a58a8,#a888e8;glow:1
namo|Nấm Ô Tím|Parasola noctis|2|3.6|1.4|Chùm ô mỏng tím hồng.|Cụp lại khi có tiếng động lớn.~mush;bark:#b8a0c8;leaf:#a85ac0;gl:#ff9af0;multi:4
duongxidem|Dương Xỉ Đêm|Noctifilix|2|3.2|1.2|Lá lam thẫm, mép viền sáng.|Cuộn kín lúc bình minh giả.~palm;bark:#2e2a40;leaf:#2f6a88,#5accd0;n:13;fern:1;glow:1
buidom|Bụi Đóm Trú|Lampyris frutex|1|1.7|1.5|Bụi đen tím, quả sáng vàng.|Đom đóm đẻ trứng ở mặt dưới lá.~bush;leaf:#3a3460,#54488a,#7664b0;fl:#ffe07a;glow:1
buixuc|Bụi Xúc Tu|Tentacula frutex|1|1.5|1.1|Tua mềm hồng sáng ở đầu.|Vẫy theo bước chân đi ngang.~tent;bark:#6a3a78;leaf:#ff8ad0
reusang|Rêu Sáng|Bryolux noctis|0|.4|1.7|Đệm rêu lục lam phát sáng.|Sáng rực chỗ vừa bị giẫm.~moss;leaf:#2a8a80,#6affd8;glow:1
namti|Nấm Li Ti|Mycena minuta|0|.55|1.6|Cụm nấm nhỏ trong mờ.|Báo gỗ mục bên dưới.~mini;bark:#c8c0e0;leaf:#7ae0ff`],[5,`
bachvan|Bách Vân Trụ|Cupressus nubis|4|22|.7|Cột xanh thẫm vươn khỏi mây.|Kim lá vắt nước từ mây.~cyp;bark:#7a6456;leaf:#3f6a5a,#5c8a72
trammay|Trâm Mây|Syzygium nubis|4|16|.7|Tán xếp tầng như bậc thang mây.|Mỗi tầng là nhà của một nhóm chim.~big;bark:#8a7a72;leaf:#5a8a6a,#7eaa82,#b8d0b0;wide:1
anhdao|Anh Đào Mây|Prunus nubis|3|8|1.5|Tán hồng phấn, cánh hoa bay.|Nở quanh năm nhờ gió mùa.~broad;bark:#5a4440;leaf:#f0a8c0,#f8c4d4,#ffe4ec
phongvan|Phong Vân|Acer nubis|3|9|1|Lá cam đỏ như mây chiều.|Đổi màu theo độ cao.~broad;bark:#6a5650;leaf:#c8502c,#e07a3c,#f0b060
tungbonsai|Tùng Bám Vách|Pinus rupis|2|3.4|1.3|Thân uốn lượn, tán từng đĩa.|Mọc từ khe đá không có đất.~bonsai;bark:#6a4e40;leaf:#3f6a4e,#5e8e66,#86ac84
tudang|Tử Đằng Đứng|Wisteria nubis|2|3.8|1|Chùm hoa tím rủ dài.|Ong mây ngủ trong chùm hoa.~weep;bark:#6a5648;leaf:#8a6ad0,#b094e8,#d8c4ff
buidoquyen|Bụi Đỗ Quyên|Rhododendron nubis|1|1.6|1.7|Bụi tròn phủ hoa hồng tía.|Mật có độc nhẹ.~bush;leaf:#4a7a5a,#6a9a70,#8ab488;fl:#e84a8c
buitretruc|Trúc Khói|Fargesia nubis|1|2.4|1.2|Thân mảnh vàng, lá nhọn.|Gió qua nghe như sáo.~bamb;bark:#c8b860;leaf:#7aa85a,#a8c878
thachthao|Thạch Thảo|Erica nubis|0|.55|1.8|Thảm hoa tím hồng.|Phủ kín đá sau hai mùa.~flower;leaf:#6a8a6a,#8aa484;fl:#b068c8
colau|Cỏ Lau Bạc|Miscanthus nubis|0|1.5|1.6|Bông bạc phất phơ.|Nghiêng cả đồi theo một cơn gió.~reed;leaf:#9ab08a,#c4ccaa;fl:#f4f0ec`]];
const addD5=()=>{D5.forEach(([w,t])=>t.trim().split('\n').forEach(l=>{const c=l.indexOf('~'),f=l.slice(0,c).split('|'),p=l.slice(c+1).split(';'),o={t:p[0],h:+f[4]};p.slice(1).forEach(q=>{const i=q.indexOf(':'),k=q.slice(0,i),v=q.slice(i+1);o[k]=k==='leaf'?v.split(','):isNaN(v)?v:+v});
 const nm=/mush|coral|mini/.test(o.t);S.push({id:f[0],w,k:nm?'nam':'tv',n:f[1],l:f[2],r:nm?'PH':'SX',z:o.h,d:0,tox:f[0]==='buidoquyen'||f[0]==='namo'?'a':f[0]==='maygai'?'c':'',herd:1,food:[],look:f[6],trait:f[7],m:['flora',o],fl:1,tier:+f[3],den:+f[5]})}));};
// động vật ăn lá, quả của tầng cây mới
`huoureu sauvang,quyetdat;caocay sauvang;ocvom raydat;voirung chuoirung,chodo;lonrung raydat,sauvang;bomun dacothu;huouria bumrung,xoandong;linhduong keothap,buitaodai;nguavan covoi,cuckho;huoucao muongvang,keothap;voidong baobabgia,sungdong;tegiap covoi;lacda buingai,josua;chuotnhay hoamua,buigailua;bosuong thuasa;thotuyet lieulun,reutuyet;huoutuyetmay buidoquyen;nailungrung linhsam,buivietquat;soccay chodo;socthong vansamdai,linhsam;chuotmu namti;nguaung buixuc;dedamsuong tungbonsai,thachthao;gaotuyet buibachxu;haily sungdong;detuyet thonglun`.split(';').forEach(l=>{const[a,b]=l.split(' ');b.split(',').forEach(x=>E.push({a,b:x,t:'an',x:'Ăn lá, quả hoặc hạt'}))});
