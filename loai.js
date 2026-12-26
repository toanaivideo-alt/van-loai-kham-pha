// Gắn mẫu dựng sẵn cho các loài đã có: [tệp, dáng, phần thêm]
{const id=new Map(S.map(s=>[s.id,s]));
// Dáng nắn từ mẫu gốc: sn dài mõm, sw/sh bề ngang/cao mõm, hd đầu, ear tai, tl/tr đuôi dài/dày, gi thân, lr chân, lg chân ngắn, s tỉ lệ
const G={
 meo:{sn:.5,sw:1.5,sh:1.15,hd:1.02,hw:1.12,ear:.62,ew:.85,tl:.04,tr:.3,gi:1.12,lr:1.3,nk:1.05,s:[1.2,.92,1]},
 bao:{sn:.52,sw:1.45,sh:1.1,hd:.92,hw:1.1,ear:.55,ew:.8,tl:.04,tr:.3,gi:.98,lr:1.12,nk:.95,s:[1.2,.92,1]},
 baot:{sn:.5,sw:1.45,sh:1.1,hd:.95,hw:1.12,ear:.55,ew:.8,tl:.04,tr:.3,gi:1.1,lr:1.35,s:[1.2,.92,1]},
 meon:{sn:.42,sw:1.35,hd:1.18,hw:1.1,ear:1,ew:1,tl:.04,tr:.3,gi:1,lr:1.05,s:[1.2,.92,1]},
 linh:{sn:.45,sw:1.45,hd:1.12,hw:1.18,ear:1,ew:.85,tl:.3,tr:.6,gi:1.12,lr:1.4},
 gau:{sn:.72,sw:1.3,sh:1.05,hd:1.02,hw:1.25,ear:.42,ew:.75,er:.35,tl:.12,tr:.25,gi:1.5,be:1.42,lr:1.95,nk:1.35,lg:.86},
 truc:{sn:.55,sw:1.5,hd:1.2,hw:1.3,ear:.5,ew:.85,er:.4,tl:.12,tr:.3,gi:1.55,be:1.5,lr:1.95,nk:1.3,lg:.78},
 chon:{sn:.62,sw:1.1,hd:.82,ear:.36,ew:.7,tl:.95,tr:.55,gi:.86,lr:1,lg:.5,s:[1.12,.95,.95]},
 raica:{sn:.5,sw:1.5,hd:.9,hw:1.2,ear:.26,ew:.5,tl:.85,tr:.62,gi:1.08,lr:1.2,lg:.42,s:[1.12,.95,1]},
 haily:{sn:.52,sw:1.5,hd:1,hw:1.2,ear:.28,ew:.6,tl:.55,tr:.95,gi:1.45,be:1.3,lr:1.2,lg:.42},
 soc:{sn:.45,sw:1.2,hd:1.1,ear:.7,ew:.7,tl:1.05,tr:1.45,gi:1.02,lr:1.05,lg:.62},
 linhc:{sn:.8,sw:1.2,hd:1.02,ear:.75,ew:1,tl:.55,tr:.7,gi:1.1,lr:1.05},
 fen:{sn:.75,hd:1.05,ear:1.75,ew:1.35,tl:.95,gi:.9,lr:.85},
 heo:{sn:1.3,sw:.8,sh:.85,hd:1.08,tl:.35,tr:.6,gi:1.12,be:1.05,lr:.95,nk:1.3,lg:.62},
 voi:{sn:1.15,sw:1.1,hd:1.05,tl:.15,tr:.6,gi:1.18,be:1.12,lr:1.05,nk:1.25,lg:.7},
 lang:{sn:.7,sw:1.5,sh:1.3,hd:1,hw:1.2,ear:.3,ew:.6,tl:.05,tr:.2,gi:1.5,be:1.35,lr:1.15,nk:1.4,lg:.62},
 cu:{gi:1.12,be:1.05,nk:1.25,lr:1.15,hd:1.02},de:{hd:.95,nk:.8,gi:1.12,lr:1,sn:.85},linhd:{gi:.95,nk:.8,lr:.85,hd:.9}};
const NG=(o)=>({t:[o.c,o.c2],c3:o.c3,pat:/bark|mottle/.test(o.pat||'')?'':o.pat});
const m=(ids,f,g,x)=>ids.split(' ').forEach(k=>{const s=id.get(k);if(!s){console.warn('thiếu loài',k);return}const o=s.m[1]||{};s.mau={f,g:{...(G[g]||{}),...(x&&x.g)},...NG(o),...(x||{}),g:{...(G[g]||{}),...(x&&x.g)}}});
const bom=(c,c2,r,l)=>['bom',{c,c2,r,l}];
// họ mèo
const mt=(ids,g,o)=>ids.split(' ').forEach(k=>{const q=id.get(k).m[1];m(k,'Husky',g,{ps:1,lc:q.c,ec:q.ec||'#e0b030',...o,add:[['duoi',{c:q.c,c3:o&&o.dk===0?null:q.c3,l:(o&&o.dl)||1,r:(o&&o.dr)||.035,t:o&&o.dt}],...((o&&o.add)||[])]})});
mt('tigrung hodem','meo',{ps:.8});mt('sutucat','meo',{dk:0,dt:'#5a2c14',pat:'',add:[bom('#7a3f1c','#b8743a',.2,.25)]});mt('baosan','bao',{ps:1.05});mt('baotuyet baomay baobangmay','baot',{dr:.065,dl:1.1});mt('baobong','bao',{dl:1.15,add:[['coDoi',{c:'#4f8a4a'}]]});mt('meocat','meon',{dl:.95,dr:.04});m('linhmieu','Husky','linh',{ps:1.2,lc:'#a8967c',ec:'#d8b040',add:[['tuitai',{y:.12,z:.12}]]});
mt('sunhim','meo',{dk:0,add:[bom('#5a2c18','#8a5a28',.2,.22),['gailung',{c:'#f6ead2',c2:'#2c1c14',l:.3}]]});mt('meocu','meon',{dr:.07,add:[['canh',{c:'#7f93ad',c2:'#eef2f6',l:.8}]]});mt('cubao','bao',{add:[['canh',{c:'#8a5a2c',c2:'#f3e4c4',l:1}]]});m('meobocap','Husky','meon',{ps:1.1,lc:'#d9b07a',ec:'#b8d040',add:[['kim',{c:'#8a5a34'}]]});
// thú lai và thú lớn
m('caodoi','Fox','fen',{g:{ear:1.3},add:[['canh',{d:1,c:'#8a5a44',c2:'#c98a5c',l:.95}]]});m('nguaung','Horse','',{add:[['canh',{c:'#8a4f2c',c2:'#f4ead2',l:1.15}]]});m('naimay','Deer','',{pat:'',add:[['canh',{c:'#ffffff',c2:'#ffdfe4',l:1}],['gac',{c:'#e8b4bc',k:.8}]]});m('huoureu','Stag','',{ps:.9,add:[['la',{c:'#5a8a3a',h:.62,w:.5}],['coDoi',{c:'#6f8a3a'}]]});m('linhduong','Deer','linhd',{add:[['xoan',{l:.45}],['buom',{c:'#e5743a',c2:'#8c3a1c'}]]});m('socbay','Fox','soc',{add:[]});
const BO=['Horns'];m('voirung voidong','Bull','',{mv:.55,pat:'',bo:BO,g:{gi:1.5,be:1.25,sn:.55,sw:1.15,hd:1.25,hw:1.2,lr:1.75,nk:1.35,tl:.7,s:[.82,1.08,1]},t:['#7d7468','#8f8576'],add:[['voi',{c:'#7d7468',c2:'#a08f80',e:.62}]]});id.get('voidong').mau={...id.get('voidong').mau,t:['#8a7a6e','#9c8c7e'],add:[['voi',{c:'#8a7a6e',c2:'#b09a8a',e:.85}]]};
m('tetedong tegiap','Bull','',{mv:.35,pat:'mottle',bo:BO,g:{gi:1.28,be:1.3,sn:1.12,sw:1.05,hd:1.1,lr:1.5,nk:1.4,lg:.72,tl:.7},add:[['sungte',{}]]});id.get('tegiap').mau.add=[['sungte',{c:'#cbb68f'}],['coDoi',{c:'#96943f'}]];m('hamadong','Bull','',{pat:'mottle',bo:BO,g:{gi:1.5,be:1.45,sn:1.05,sw:1.75,sh:1.35,hd:1.2,lr:1.55,nk:1.6,lg:.45,tl:.3}});
m('huoucao','Deer','',{g:{nl:2.5,nk:.95,gi:1.05,lr:.95,tl:1.2,s:[.8,1.25,.85],hd:.95},ps:.8,bl:0,add:[['sungnho',{c:'#dcc394'}]]});m('lacda','Alpaca','',{g:{nl:.8,nk:.8,gi:1.2,sn:1.15,lr:1.05,ear:.6},pat:'mottle',add:[['buou',{n:3,c:'#cfa36a',c3:'#a67843'}]]});
m('nhimrung nhimcat nhimphale','Rat','',{pat:'',g:{gi:1.25,tl:.25,lg:.8},add:[['gailung',{l:.42}]]});for(const k of['nhimrung','nhimcat','nhimphale']){const o=id.get(k).m[1],q=o.quill||o.crys;id.get(k).mau.add=[['gailung',{l:.24,c:(q&&q[0])||'#f4ead4',c2:(q&&q[1])||'#3a2c24'}]]}
// họ chó
m('soibom','Wolf','',{add:[bom('#a8462f','#d8704a',.13,.17)],g:{gi:1.02}});m('soituyet soimay','Wolf','');m('soinam','Wolf','',{add:[['daonam',{c:'#6af0c8'}]]});m('chosoisa','Husky','linhc',{ec:'#8a5a20',g:{ear:1.1,tl:1,tr:1}});m('linhcau','Wolf','linhc',{g:{gi:1.15},ps:1.1});m('soican','Fox','fen',{g:{ear:1.45,ew:1.2,lr:.9}});m('caofennec caotro','Fox','fen');m('caotuyet','Fox','',{g:{ear:.65,sn:.75,gi:1.12,tr:1.15}});m('caohaimau','Fox','');
// gấu
m('gaungua','Husky','gau',{lc:'#1f1c1e',ec:'#5a3a20'});m('gautrang','Husky','gau',{ec:'#4a3020'});m('gauhang','Husky','gau',{lc:'#3a3250',ec:'#8af0c8',add:[['daonam',{c:'#8af0c8',y:.3}]]});m('gautruc','Husky','truc',{pat:'',t:['#f4f2ec','#fbfaf6'],lc:'#1c1a1e',tc:'#1c1a1e',ec:'#3a2418',add:[['mat2',{c:'#1c1a1e',k:1.05}]]});m('gautrucdo','Fox','',{g:{sn:.5,sw:1.4,hd:1.15,hw:1.15,ear:.7,ew:1,gi:1.2,lr:1.35,tr:1.05,lg:.78},t:['#b8501f','#f4dcc0']});
// chồn, rái cá, sóc, gặm nhấm
m('cayhuong choncanh choncattai chonsang','Fox','chon');m('choncattai','Fox','chon',{g:{ear:.7,ew:.8}});m('raica raicabien','Fox','raica');m('haily','Fox','haily');m('soccay socthong','Fox','soc');m('chuotnuocl','ShibaInu','lang');m('chuotchui chuottuyet','Rat','',{g:{tl:.35,gi:1.2}});
// guốc
m('nguavan','Horse','',{t:['#f6f2ea','#1a1818'],c3:'#1a1818',pat:'stripe',ps:.95,bl:0,g:{hd:1,nk:1.05}});m('luabien','Donkey','');m('kylan','Horse_White','',{pat:'',t:['#f6f4fa','#dfe6ff'],add:[['mot',{}]]});
m('gaurung','Bull','',{g:{gi:1.1}});m('trauung','Bull','',{g:{gi:1.12,hd:1.05}});m('boxa','Bull','',{g:{gi:1.3,be:1.45,lg:.8,nk:1.2},add:[bom('#5a4230','#7a5c40',.2,.2)]});
m('naiquang','Deer','',{add:[['gac',{c:'#8af0e0',k:.75,g:'#8af0e0'}]]});m('huouria','Deer','');m('huoutuyetmay','Deer','',{add:[['nanh',{k:.7}]],g:{hd:1.02}});m('tuanloc','Stag','',{g:{gi:1.12,nk:1.2}});m('nailungrung','Stag','',{g:{gi:1.18,lr:1.15}});
m('linhduongcat linhcat','Deer','linhd',{add:[['xoan',{l:.5}]]});m('detuyet','Alpaca','de',{add:[['xoan',{l:.24}]]});m('cuusung deleo dedamsuong','Alpaca','de',{add:[['cuu',{r:.13}]]});
m('lonrung lonnanh','Bull','heo',{mv:.7,bo:['Horns'],pat:'',add:[['nanh',{len:1}],['bom',{c:'#2a1c14',c2:'#5a4030',r:.12,l:.1}]]});m('tapir lonvoiria','Bull','voi',{mv:.75,bo:['Horns']});
id.get('tapir').mau.add=[['mui',{c:'#26242a',k:.6}]];id.get('lonvoiria').mau.add=[['mui',{c:'#8a7048',k:.6}]];
// ếch, rắn, nhện, ong
m('echphi echthuy cocgai echcanhla','Frog','',{m:{Green:0,Yellow:1}});m('ranluc ranma ranhomang rancatco ranchuong ransung suongran trangam ranguong','Snake','',{m:{DarkGreen:0,LightGreen:1}});m('ruoidoc nhentim','Spider','');m('ongmat onghoang ongmay','Bee','');m('ongdat','Wasp','',{t:['#2a3a8a','#c8642a','#4a6ad8']});
// cá
const ca=(k,f,x)=>m(k,f,'',{t:null,pat:'',...x});ca('cahe','Clownfish');ca('cabuomb','ButterflyFish');ca('casu','Lionfish');ca('piraha','Piranha');ca('cachepda','Koi');ca('cahoi','Tuna',{t:['#e87a5a','#f0d8d0']});ca('catuyet','Fish1',{t:['#9ac0d0','#eaf6fa']});ca('camapd','Shark');ca('caheo','Dolphin');ca('cavoisat','Dolphin',{t:['#fafafa','#14161c'],m:{Bottom:0,Top:1},g:{gi:1.25}});ca('calongden','Anglerfish');ca('camaymap','Swordfish',{t:['#b8a8e8','#f6eeff']});ca('kinhbang','Whale',{t:['#5a7a94','#dfeef4']});
// loài mới
for(const s of S)if(s.d6){if(s.tu){const g=id.get(s.tu);if(g.mau&&!s.mau0){const o=s.m[1];s.mau={...g.mau,t:[o.c,o.c2],c3:o.c3}}}if(s.mau0){const q=s.mau0;s.mau={g:{},pat:'',...q};if(s.mau.t&&s.mau.t[2]&&!s.mau.c3)s.mau.c3=s.mau.t[2];if(q.dang)s.mau.g={...G[q.dang],...(q.g||{})};delete s.mau0}}
for(const s of S)if(/^h\d(cao|soi)$/.test(s.id))s.mau.lc=s.mau.t[0];
// rắn cạn: bỏ mẫu cuộn ngắn, dùng thân dài uốn khúc (ranCan). [độ mảnh, hoa văn, tỉ lệ hoa văn, thêm]
const RAN={ranguong:[23,'vay',1,{hood:1,metal:.5,mat:'#ff6a3a'}],trangam:[15,'thoi',1,{khuc:1.8,dau:1.4,mat:'#d8a020'}],ranluc:[22,'band',.8,{dau:1.9,mat:'#ffd020'}],ranhomang:[21,'band',.55,{hood:1,mat:'#ff9a20'}],ransung:[17,'thoi',1,{dau:1.85,sung:'#c89a5a',mat:'#ffb040'}],ranchuong:[17,'thoi',1,{dau:1.9,lac:1,mat:'#ffc83a'}],ranma:[26,'band',.4,{dau:1.4,mat:'#c08aff'}],rancatco:[30,'side',1,{dau:1.35,khuc:2.5,mat:'#ffe060'}],suongran:[25,'mottle',1,{dau:1.5,mat:'#9ae8ff'}],satien:[14,'thoi',1,{khuc:1.9,dau:1.45,mat:'#ffb020'}],cg_bocap:[19,'ring',.7,{may:1,metal:.8,dau:1.6}],h1ran:[20,'thoi',1,{dau:1.6,mat:'#ff5a1a'}],pk_tran:[14,'spot',1,{khuc:1.8,dau:1.4,mat:'#e8c040'}],dc_ranngoc:[20,'band',.6,{dau:2,mat:'#fff06a'}],tt_apep:[15,'band',.7,{mao:'#ff8a1a',mao2:'#5a1218',dau:1.7,mat:'#ff3a10'}],tt_basilisk:[16,'thoi',1,{vuong:'#ffd23a',dau:1.75,mat:'#ffe81a'}]};
for(const k in RAN){const s=id.get(k);if(!s)continue;const q=s.mau||{},o=s.m[1]||{},[mong,pat,ps,x]=RAN[k],t=q.t||['#5a636c','#9aa6b0'];s.m=['snake',{c:t[0],c2:t[1],c3:q.c3||t[2]||'#3a2a1a',...(k==='cg_bocap'?{c:'#4c555e',c2:'#8a96a0',c3:'#20262c'}:{}),pat,ps,mong,ran:1,...x}];if(!q.c3&&!t[2]&&k!=='cg_bocap'){const c={satien:'#7a4a20',h1ran:'#8a3c10'}[k];if(c)s.m[1].c3=c}delete s.mau;s.g=+(s.g*(s.g<4?1.55:s.g<10?1.4:1.15)).toFixed(2)}
// ánh mắt thú săn mồi: màu tròng, gờ mày, con ngươi khe dọc hoặc tròn, răng nanh
{const K={Husky:{khe:0,nanh:1},Wolf:{nanh:.8},BachPhong:{},Fox:{nanh:.6},Trex:{khe:1,n:-.3},HoaLong:{khe:1,n:-.3},Velociraptor:{khe:1},Shark:{ca:1,n:0,s:0,vien:'#39434c'},Bull:{}},toi=h=>'#'+[1,3,5].map(i=>Math.round(parseInt(h.slice(i,i+2),16)*.42).toString(16).padStart(2,'0')).join(''),W0=['#ffc21a','#ffa310','#ff7a1a','#7ae0ff','#c08aff','#ff9a4a'];
 for(const s of S){const q=s.mau;if(!q||!K[q.f]||q.co||s.tau!=null)continue;if(!(s.r==='AT'||s.agg)||['meocat','linhmieu'].includes(s.id)&&0)continue;const c=q.ec&&!/^#([0-5][0-9a-f]){3}$/i.test(q.ec)?q.ec:W0[s.w]||'#ffb01a',dx=q.lc||(q.t&&q.t[0])||'#4a3a2c';q.du={c:s.tt||s.vua?'#ff3a14':q.f==='Shark'?'#0a0c0e':c,da:toi(dx),...K[q.f],...(/^(Husky|Fox)$/.test(q.f)&&!/soi|cho|gau/.test(s.id)?{khe:1}:{})};if(q.add&&q.add.some(a=>a[0]==='nanh'))q.du.nanh=0}}
// ---------- hình thú dựng theo giải phẫu (thư mục mau/gTH_*): [mẫu, dáng thêm, hoa văn, tỉ lệ hoa văn, màu mắt]
{const T={
 TH_ho:['tigrung hodem t_ho ts_hosang ts_hosangco tt_cungky',{lg:.88},'stripe',1,'#e8b030'],TH_sutu:['sutucat ts_sutuhang tt_nemea tt_nhansu tt_chimera tt_griffin',{lg:.9},'',1,'#d89a30'],
 TH_bao:['baobong baomay baobangmay pk_bao cubao sunhim cg_bao',{lg:.92},'hoa',1,'#e0a828'],TH_baotuyet:['baotuyet',{lg:.88},'hoa',1.15,'#a8c8c0'],TH_san:['baosan',{},'spot',1.25,'#e0a030'],TH_meo:['meocat linhmieu meobocap meocu',{},'stripe',1,'#8ac850'],
 TH_gau:['gaungua gautrang gauhang gautruc h3gau ts_gaumatngan cg_gau',{lg:.82},'',1,'#4a2e18'],TH_cholai:['chosoisa cholavang tt_anubis',{},'',1,'#8a5a20'],TH_soi:['chotuyet soibom soinam soituyet soimay soixam cg_soi h4soi ts_soihung tt_fenrir tt_raiju',{},'',1,'#e0a830'],TH_linhcau:['linhcau',{},'spot',.9,'#6a4a20'],
 TH_cao:['caotuyet caohaimau caodo caotro dc_caolam h3cao h5cao tt_cuuvy caodoi',{},'',1,'#d89020'],TH_caotai:['soican caofennec',{},'',1,'#6a4020'],TH_chon:['choncanh cayhuong choncattai chonsang',{lg:.7},'',1,'#2a1a10'],TH_raica:['raica raicabien haily',{lg:.62},'',1,'#2a1a10'],
 TH_huou:['huouria naiquang naimay huoutuyetmay hoangrung ts_nguathuy dc_naisan',{nl:.6},'',1,'#2a1810'],TH_huoucao:['huoucao',{nl:2.3,s:[.8,1.2,.85]},'spot',.6,'#1c120c'],TH_linhduong:['linhduong linhcat linhduongcat',{nl:.62},'',1,'#1c120c'],TH_nai:['tuanloc nailungrung huoudo cg_huou ts_naisung huoureu tt_eikthyr',{},'',1,'#2a1810'],
 TH_ngua:['nguaung nguanau bachma kylan t_ma tt_ngua9mao tt_sleipnir tt_kylanmot luabien luaxam ts_thuvuot',{},'',1,'#24140c'],TH_vanngua:['nguavan',{},'stripe',1,'#1c120c'],
 TH_bo:['gaurung bocai tt_apis tt_bachtrach',{},'',1,'#1c120c'],TH_boxa:['boxa boduc',{},'',1,'#1c120c'],TH_trau:['trauung',{},'',1,'#1c120c'],TH_voi:['voirung voidong mamut ts_voirangxeng dc_voilun tt_voi9nga',{},'',1,'#6a4a24'],TH_tegiac:['tegiap tetedong cg_te ts_telong2',{},'',1,'#1c120c'],TH_hama:['hamadong',{lg:.66},'',1,'#2a1a10'],TH_lon:['lonrung lonnanh ts_lonnguc',{lg:.85},'',1,'#2a1a10'],TH_tapir:['tapir lonvoiria',{lg:.82},'',1,'#1c120c'],
 TH_de:['detuyet deleo dedamsuong',{nl:.42},'',1,'#8a6a30'],TH_cuu:['cuusung t_cuu',{nl:.4},'',1,'#8a6a30'],TH_lacda:['lacda',{nl:.85},'',1,'#2a1a10'],TH_alpaca:['alpaca',{nl:.8},'',1,'#1c120c']},
 BO1=/^(duoi|matdu|bom|voi|sungte|nanh|xoan|cuu|buou)$/,GIU={ts_hosang:/nanh/,ts_hosangco:/nanh/,soibom:/bom/,huoutuyetmay:/nanh/};
 const MAU2={gaungua:['#2a2523','#6a5240'],gautrang:['#ece6da','#f6f2ea'],tigrung:['#c8691e','#f2e8d6','#17100c'],sutucat:['#b8864a','#e8d4ae'],baosan:['#cf9f58','#f4e8d0','#1c140e'],baotuyet:['#b9b4aa','#f4f2ee','#2c2a2c'],soixam:['#7d7870','#d8d2c6'],caodo:['#c0521c','#f4ece2'],nguavan:['#f2eee6','#ffffff','#14100e'],huoucao:['#e4c48c','#f0dcb4','#9a5420'],gautruc:['#f0eee8','#f0eee8'],linhcau:['#a08560','#c0a880','#3a2a1c'],nguanau:['#7a4526','#a87a52'],luaxam:['#8a8680','#d8d2c8'],luabien:['#a0603a','#ecdcc4']};
 for(const f in T){const[ds,g,pat,ps,ec]=T[f];for(const k of ds.split(' ')){const s=id.get(k);if(!s||!s.mau){continue}const q=s.mau,o=s.m[1]||{},t=MAU2[k]||[(q.t&&q.t[0])||o.c||'#8a7a68',(q.t&&q.t[1])||o.c2||'#d8ccb8'],hv=q.pat&&/spot|stripe|mottle|band|leaf/.test(q.pat)?q.pat==='leaf'?'mottle':q.pat:'';const giu=GIU[k];
  s.mau={f,g:{...g},t,c3:(MAU2[k]&&MAU2[k][2])||q.c3||(q.t&&q.t[2])||o.c3||'#2a2018',pat:q.pat===''&&!/^(TH_ho|TH_bao|TH_baotuyet)$/.test(f)?'':pat||hv,ps:pat?ps:q.ps||1,ec:q.ec&&!/husky/i.test(q.ec)&&q.f!=='Husky'?q.ec:ec,lc:q.f==='Husky'||q.lc===t[0]?(k==='gautruc'?'#1c1a1e':undefined):q.lc,tc:k==='gautruc'?'#1c1a1e':undefined,co:q.co,mv:q.mv,lon:q.lon,nhan:q.nhan,add:(q.add||[]).filter(a=>!BO1.test(a[0])||giu&&giu.test(a[0])),add2:q.add2};for(const z in s.mau)if(s.mau[z]===undefined)delete s.mau[z]}}
 for(const[k,c]of Object.entries({bachma:'#f4f0e8',kylan:'#f0eaff',t_ma:'#f8e8b0',tt_kylanmot:'#f4ecff',tt_ngua9mao:'#5a0a0a',tt_sleipnir:'#dfeaf4',luaxam:'#4a4642'}))if(id.get(k)&&id.get(k).mau)id.get(k).mau.cb=c;
 for(const k of['gaungua','gautrang','sutucat'])if(id.get(k).mau)id.get(k).mau.pat='';
 for(const k of['mamut','ts_telong2'])if(id.get(k)&&id.get(k).mau)id.get(k).mau.pat='mottle'}
}

// chim và cá sấu trên mặt đất: mẫu nặn riêng, mỗi loài một bộ màu [nền, phụ, ba, đầu, mỏ, chân]
{const id=new Map(S.map(s=>[s.id,s])),M={
 TV_ung:'kenken dieuhau daibang dieusa daibangm cat tt_horus wt_daibangv gl_roc wg_daibangre ck_ung ru_unganui th_kimsi th_loidieu',
 TV_cu:'cucat cutuyet cumeod cuvach',TV_nhan:'enkiem nhanbien chimbaod sd_yen',TV_haiau:'haiau',
 TV_se:'hongtoc senho trungda gaotuyet gacat q_chim chimbatve fan_khuou senmayc',TV_mao:'chimgokien',TV_qua:'quabong tt_huginn',
 TV_vet:'vetba vetmao gl_vetdo',TV_hong:'hongmoang wt_hongh',TV_ruoi:'ruoicong wt_chimruoi fan_hutmat ru_hutmat',TV_ngong:'nganma tm_ngong vitmoc',TV_seu:'tm_seuvan',
 TV_phuong:'phuongcong tricong t_phuong wt_congsuong tm_congtroi th_bangphuong th_thanhloan'},
 // màu thứ ba, màu chân cho loài cần khác mặc định
 X={kenken:['#2e2a2e'],dieuhau:['#2a2e34'],daibang:['#2a1a10'],dieusa:['#1c1416'],daibangm:['#141218'],cat:['#1e2836'],tt_horus:['#e8a82a','#e8b030'],wt_daibangv:['#1c1a1a'],gl_roc:['#24180e'],wg_daibangre:['#2c1c10'],ck_ung:['#2a323c','#8a94a0'],ru_unganui:['#0c0b0d'],th_kimsi:['#b0541a'],th_loidieu:['#ffe85a'],
 cucat:['#4a3420'],cutuyet:['#7a7a80'],cumeod:['#6a5a8a'],cuvach:['#2e2844'],enkiem:['#16283e'],nhanbien:['#5a6470','#d8302a'],chimbaod:['#14161c'],sd_yen:['#241c18'],haiau:['#16181c','#e8b0a0'],
 hongtoc:['#4a1a20'],senho:['#2a2420'],trungda:['#e8843a'],gaotuyet:['#2a2a30'],gacat:['#3a2818'],q_chim:['#c85aa0'],chimbatve:['#3a3028'],fan_khuou:['#d8302a'],senmayc:['#e8303a'],chimgokien:['#16161a'],
 vetba:['#f0c030','#4a4440'],vetmao:['#ffb03a','#6a6068'],gl_vetdo:['#1f4ad8','#4a4440'],hongmoang:['#f6f0e0'],wt_hongh:['#f6f0e0'],ruoicong:['#14402e'],wt_chimruoi:['#12382a'],fan_hutmat:['#1a5a2a'],ru_hutmat:['#1a8a6a'],nganma:['#d8dce4','#2a2a2c'],tm_ngong:['#2a3240','#e8903a'],vitmoc:['#2a4ab0','#e8903a'],tm_seuvan:['#1c1c22','#3a3a3a'],
 phuongcong:['#f4b83a'],tricong:['#2a2a5a'],t_phuong:['#fff0a0'],wt_congsuong:['#e8d070'],tm_congtroi:['#f4b83a'],th_bangphuong:['#3a7ad8'],th_thanhloan:['#f4c84a']};
 const sam=(h,k)=>{const n=parseInt(h.slice(1),16);return'#'+[n>>16,n>>8&255,n&255].map(v=>Math.max(0,Math.min(255,Math.round(v*k))).toString(16).padStart(2,'0')).join('')};
 for(const f in M)for(const k of M[f].split(' ')){const s=id.get(k);if(!s||s.mau)continue;const o=s.m[1],x=X[k]||[];s.mau={f,tl:[o.c,o.c2,x[0]||sam(o.c,.4),o.head||o.c,o.beak||'#4a4038',x[1]||(f==='TV_ung'?'#e0b040':f==='TV_phuong'?'#c8a060':'#5a4c40')],pat:''}}
 const CS={casaurung:['#4a4a2a','#c8b888','#262a18'],pk_sauvang:['#8a7440','#e8d8a0','#4a3a1c'],pk_saucat:['#a8865a','#f0dcb0','#5e4426'],pk_saubang:['#8aa4b4','#eef6fa','#4a6474'],pk_saunam:['#5a3f6e','#d8b8e0','#2c1c3a'],pk_gavial:['#5e6238','#dcd4a8','#33361c']};
 for(const k in CS){const s=id.get(k);if(s&&s.k!=='tv')s.mau={f:k==='pk_gavial'?'TV_gavi':'TV_sau',tl:[...CS[k],'#d88a7a','#000000','#000000'],pat:''}}}

// Đợt 26/12: nặn lại toàn bộ rồng. Bảng màu: nền, bụng, lưng, lòng miệng và khe nứt, sừng, gai hoặc bờm, màng trong, màng ngoài (ngọn bờm), mắt
{const T=(k,f,tl,o)=>{const s=S.find(q=>q.id===k);if(s)s.mau={f,tl,pat:'',mq:.55,...o}},L=(c,c2,c3,d,sg,mao,mao2,mat,o)=>[[c,c2,c3,d,sg,mao,mao,mao2,mat],o];
 const R={r_hoalong:L('#c01c18','#ffcf5a','#6a0a10','#ff6a2a','#ffe0a0','#ff6a1a','#ffd23a','#ffe04a'),r_kimlong:L('#d08a14','#fff0b0','#7a4606','#e87a4a','#fff0c8','#f0c880','#fff8e0','#ff5a2a'),r_thanhlong:L('#0f7a72','#d8fff0','#0a3550','#4ab0c8','#d8e8d0','#2ab8a0','#d8fff4','#ffe86a'),r_hacthuy:L('#1e1a2a','#8a7aa8','#2f1440','#a83ad8','#5a5468','#7a2ad0','#e0a8ff','#ff2a1a'),r_vanlong:L('#d84424','#ffe6a8','#8a1812','#ff8a5a','#fff4d8','#ffa83a','#fff0c0','#6affea')};
 for(const k in R)T(k,'TV_rta',...R[k]);T('r_longtu','TV_rcon',...L('#f08a3a','#fff0c8','#b8481a','#e8604a','#fff0d0','#ffb83a','#fff4c0','#5affc0'));
 T('r_hoaduc','TV_rhoa',['#5a1410','#e8a05a','#2a0a0a','#ff4a10','#2a1a16','#ff6a1a','#b8301a','#ff8a2a','#ffd21a'],{nung:.9});T('r_doclong','TV_rdoc',['#2f5a1e','#d8e08a','#16300e','#c85a6a','#d8d0a0','#c8e03a','#6a8a1e','#d8d85a','#e8ff3a']);
 T('r_bangduc','TV_rbang',['#a8c8dc','#ffffff','#4a7a9a','#5a9ad0','#e8fbff','#d0f4ff','#6ab0d8','#e8fbff','#3ad8ff']);T('r_tieulong','TV_rnho',['#8a2a5a','#ffd0b0','#4a1030','#d85a6a','#f0d8b0','#ffb05a','#d85a8a','#ffc0a0','#ffe04a']);
 T('r_thachlong','TV_rthach',['#3a3634','#8a7a6a','#1a1614','#ff3a08','#8a8078','#6a6058','#4a3a34','#a85a2a','#ff7a1a'],{nung:1.1});T('r_luclong','TV_rluc',['#3f6a34','#d8d8a0','#1f3a1c','#b84a4a','#8a6a44','#8ab04a','#5a7a2a','#b8c86a','#ffc83a']);
 T('r_thanlan','TV_rlan',['#b8864a','#fff0c8','#6a4420','#c85a5a','#e8d8b0','#e85a2a','#d8a05a','#ffe0a0','#e8b83a']);
 const C1=['#2a1210','#c8602a','#120606','#ff3a08','#1a1210','#ff7a1a','#6a1410','#ff6a1a','#ffea3a'];T('r_chua','TV_rchua',C1,{nung:1.3});T('r_chuabay','TV_rchuab',C1,{nung:1.3});T('ck_rong','TV_rmay',['#2a2e36','#8a94a0','#14161a','#ff3a10','#c8d0d8','#ff4a1a','#a81a1a','#ff6a3a','#5affff'],{nungm:.35,kim:{rg:.38,mt:.55}})}

// Đợt 26/12: chim chạy, cánh cụt, dơi, rắn nặn riêng. Bảng màu: nền, phụ, ba, đầu/lòng, mỏ/sừng, chân/gai, mào, mào phụ, mắt
{const T=(f,o)=>{for(const k in o){const s=S.find(q=>q.id===k);if(s)s.mau={f,tl:o[k],pat:''}}},P=t=>t.split(' ').map(x=>'#'+x);
 T('TV_dadieu',{dadieu:P('1c1a1c f4f0e8 3a3634 d8a08c c88a70 c88a78 f0c8a0 ffffff 5a2a14'),gl_dadieu:P('3a3430 f0e4d8 5a4c40 c89a88 b88060 c89a88 e8c0a0 ffffff 6a3014')});
 T('TV_moa',{ts_chimmoa:P('7a5a3a c8a87a 3a2416 8a6a4e b8a07a 8a7a5a c8a070 e8d0a0 e8a030'),ru_moa:P('5a3a24 e8a04a 2a160c c8502a d8a888 c89a88 ff5a2a ffb04a ffc83a')});
 T('TV_seumien',{sechan:P('6a7480 f4f0ea 2a2420 1c1c20 3a3a40 2e2e34 f0c03a fff0a0 9ac8e8')});
 T('TV_seudo',{secodo:P('a8b0b8 e8ecf0 24262c c8281c 8a8a78 d88a7a c8281c c8281c f0a020'),sechanbang:P('f0f2f6 ffffff 1c1c22 e8dcdc c87a6a e08a8a c8281c c8281c f0d040')});
 T('TV_diec',{dieclam:P('6a8098 f0f0f0 22283a 1c2030 e0b040 8a7a50 1c2030 3a4a68 f0d030')});
 T('TV_honghac',{honghac:P('f08a98 ffd0d4 1c1a1e f7a8b0 f4d8d0 e87888 f08a98 ffffff f0e060')});
 T('TV_thuky',{chimthuky:P('b8c0c8 f0f2f4 1c1c20 e8642a 5a6068 e8a890 1c1c20 1c1c20 5a3a20')});
 T('TV_otac',{chimotac:P('b07a44 f6f2ea 2e2018 b8bcc0 9a9484 8a8470 c8c8c8 ffffff a86a28')});
 T('TV_tri',{giatrico:P('b8642a f0c878 2e1a10 1f5a3a e0d0a0 8a7a68 1f5a3a 4a9a6a e85a2a'),chimchay:P('8a6c48 f0e0c4 4a3420 5a7a8a 5a5048 6a8a9a 3a5a6a a8c0cc e8a03a')});
 T('TV_galoi',{fan_galoitia:P('2a3a8a f4f4fa 6a2a5a 2a3aa8 4a4a50 d8483a 24243a 8a5ad8 e85a1a')});
 T('TV_ga',{gl_gatrong:P('d8481a ffc04a 1f5a4a f0a02a e8c060 e8b84a e02018 e02018 f08a1a')});
 T('TV_gacua',{tt_ga9cua:P('c8301a f8b83a 14322e f8a82a e8c060 f0c040 d81e1a d81e1a f08a1a')});
 T('TV_dodo',{dc_dodo:P('7a8490 f0f0ea 5a6068 c8b8a0 c8b070 e0b04a 8a8a8a ffffff e8d070'),ru_dodo:P('4a7aa8 dce8f0 2a4a6a a8c0d0 d8b070 f0c040 8a8a8a ffffff ffd84a')});
 T('TV_kiwi',{ru_kiwi:P('7a5638 c8a078 3a281a 8a7050 e0c8a8 a88a70 8a8a8a ffffff 2a1a10')});
 T('TV_khungbo',{ts_chimkhungbo:P('6a4a3a f0e0c8 2a1a12 c89a5a e8b04a d8a03a d8401a ffb03a ffc020'),ru_ungchan:P('8a2a20 f0d8b0 2a0e0a e0a03a e8b04a d8a03a ff5a1a ffc04a ffe03a')});
 T('TV_moxeng',{moxeng:P('5a7a8a e8e0c8 24343e d87a3a e0a040 d8984a d8401a ffb03a ffd040')});
 T('TV_canhcut',{canhcut:P('1c222c f4f2ea f0a020 1c222c 2a2a30 3a3438 f0c020 fff0a0 4a2a18'),ru_canhcut:P('1f3a4a ffffff f8a82a 1a2e3a d87a3a d8906a f8a82a fff0a0 c85a1a')});
 T('TV_canhmao',{canhcutmao:P('1c222c f4f2ea f0a020 1c222c d8602a e8a898 f4d020 fff0a0 c8281c')});
 T('TV_doi',{doikm:P('5a4766 c79ab8 7a5088 d88a9a 2a2422 3a3040 7a5088 9a6aa8 3a2a40'),doidom:P('b8602a f0b070 4a343a e88a7a 2a2422 2a2422 6a4448 8a5a5a ffb03a'),doihoanghon:P('b8703c f4c89a 6a3f5a e08a8a 2a2422 2a2422 6a4448 8a5a5a 201410'),h0doi:P('5a6a3a a8c07a 34502e d88a7a 2a2422 2a2422 4a6a3a 7a9a5a e8f05a'),h1doi:P('c8902c ffe8b0 6a4418 e09a7a 2a2422 2a2422 8a6030 c89a4a 2a1408'),h2doi:P('4a4040 8a7a74 2e2626 a86a6a 1a1616 1a1616 4a3c3c 6a5a5a ff7a2a'),h4doi:P('c8b0e8 ffffff 7a5aa8 d8a0e0 5a4a7a 5a4a7a 9a7ac8 d8c0ff b06aff'),h5doi:P('c86aa0 ffd8ec 8a3a6a ff9ac8 4a2a3a 4a2a3a a84a80 e88ac0 3a1a2a'),dc_doidao:P('ece4dc ffffff b898a4 e8a0a8 6a5a5a 6a5a5a c8a8b8 f0d8e0 c82a2a'),gl_doiquy:P('3a1c1c a85a4a 5a1818 c83a3a 1a1010 1a1010 6a1a1a a83a2a ff3a1a'),kl_doichua:P('4a2a7a d0a8ff 34205e d06ae8 1a1028 1a1028 4a2a8a 8a5ad8 6affd8')});
 T('TV_doico',{doiqua:P('5a3626 d8985a 33262a c87a7a 2a2422 2a2422 3a2a30 5a4044 5a2a10'),sd_doi:P('4a3424 d89a4a 2a201c c87a7a 2a2422 2a2422 3a2a30 5a4044 8a4a1a'),ru_doicao:P('b86a22 ffe0a0 332832 d88a7a 2a2422 2a2422 3a2a30 5a4044 6a3a10')});
 const R=(f,o)=>{for(const k in o){const s=S.find(q=>q.id===k);if(s){const m=s.m[1],x=o[k]||{};s.mau={f,tl:[m.c,m.c2,m.c3||'#2a1c10',x.l||'#d86a7a',x.s||m.sung||m.vuong||'#e8dcc0','#d8b070','#8a5a2a','#d8b070',x.m||m.mat||'#f0c020'],pat:'',mq:x.q||.25,...x.o}}}};
 R('TV_rthoi',{trangam:0,satien:0,h1ran:0,rancatco:0,wg_trancore:{},gl_trannhan:{}});R('TV_rkhoang',{ranluc:0,ranma:{q:.8},dc_ranngoc:0,sd_ran:0,tt_apep:{q:.9,l:'#c82a1a'}});R('TV_rdom',{pk_tran:0,sd_trandat:0,suongran:{q:.6},kl_trancuon:{}});
 R('TV_rmu',{ranhomang:0,ranguong:{o:{kim:{rg:.22,mt:.6}}}});R('TV_rchuong',{ranchuong:0});R('TV_rsung',{ransung:0,fan_luc:0});R('TV_rvuong',{tt_basilisk:{q:.9}});
 for(const[k,...tl]of[['gl_trannhan','#c8962a','#fff0b8','#6a3a10','#e06a6a','#e8dcc0','#d8b070','#8a5a2a','#d8b070','#ff8a1a'],['wg_trancore','#6a5434','#c8b88a','#2a3a1a','#c86a6a','#e8dcc0','#d8b070','#8a5a2a','#d8b070','#a8e03a'],['kl_trancuon','#4f6a2a','#d8d890','#1c2810','#d86a7a','#e8dcc0','#d8b070','#8a5a2a','#d8b070','#f0c020']]){const s=S.find(q=>q.id===k);if(s&&s.mau)s.mau.tl=tl}}

// Đợt 26/12: cá, bạch tuộc, ốc nặn riêng theo từng loài
{const M={cahe:'cahe',ca_zebraclownfish:'hevan',ca_bluetang:'bluetang',ca_yellowtang:'yellowtang',ca_tang:'tang',ca_moorishidol:'thulu',cabuomb:'bienbuom',ca_mandarinfish:'trangnguyen',ca_royalgramma:'hoanggia',ca_cardinalfish:'hongy',casu:'casu',ca_blacklionfish:'sutuden',ca_parrotfish:'cavet',ca_humphead:'trango',ca_coralgrouper:'camu',n_muphuc:'muphuc',ca_cowfish:'bohop',ca_puffer:'canoc',ca_redsnapper:'cahong',ca_sunfish:'sunfish',kb_matrang:'matrangkl',cahoi:'cahoi',n_neon:'neon',n_caco:'caco',n_longtong:'longtong',n_chep:'chep',n_tre:'tre',ts_cavaytay:'vaytay',dc_cagiap:'capgiap',ca_blobfish:'giotnuoc',ca_goblinshark:'mapyeutinh',ca_flatfish:'bon',ca_turbot:'bonda',camapd:'camapd',n_vayden:'vayden',megalo:'megalo',kb_nhamvoi:'nhamvoi',dc_camapcua:'camapcua',dc_camapdao:'camapdao',bachtuoc:'bachtuoc',kb_bachtuoc:'bachtuockl',n_ochuong:'ochuong',n_ocbuou:'ocbuou',n_com:'com',catuyet:'tuyetkinh',caep:'ep',ca_fish2:'lungbac',n_hong:'songhong',ca_fish3:'viensoc',n_loc:'loc',cachepda:'koida',calongden:'longden',ca_goldfish:'cavang',ca_bluegoldfish:'cavanglam',ca_betta:'betta',ca_flowerhorn:'lahan',ca_armoredcatfish:'giap',ca_tetra:'tetraden'};for(const k in M){const s=S.find(q=>q.id===k);if(s)s.mau={f:'TV_c'+M[k],pat:''}}}
{const M={huoudo:['#9a4a22','#e0c49a'],hoangrung:['#a8622c','#ecd8b4'],cholavang:['#d89a3c','#f6e2b0'],bachma:['#ece8e0','#fbf9f4'],boduc:['#4a2c1a','#a88858'],bocai:['#5a3524','#f6f2ea'],alpaca:['#c89a68','#f0dcbc'],chotuyet:['#6a727c','#f4f6f8'],t_ma:['#f0eef2','#ffffff']};for(const k in M){const s=S.find(q=>q.id===k);if(s&&s.mau&&s.mau.t){s.mau={...s.mau,t:M[k].slice(0,2)};if(M[k][2]){s.mau.c3=M[k][2];s.mau.pat='mottle';s.mau.ps=.8}if(k==='chotuyet')s.mau.ec='#5ab0e8'}}}
