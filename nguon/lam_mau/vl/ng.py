import sys;from lam import *
from mathutils import Vector
from scipy.spatial import cKDTree
CUNG={'Gold','Metal','Metal_Dark','Earrings','SciFi_Light','SciFi_MainDark','SciFi_Light_Accent','SciFi_Main','Visor','Grey#h'}
TOC={'Hair','Hair_Blond','Hair_Black','Hair_White','Hair_Brown','Moustache','Eyebrows'}
P0=dict(Skin='#edb189',Skin_Darker='#c98a63',Hair='#5a3520',Eyebrows='#3f2415',Hair_Blond='#e0b152',Hair_Black='#2b2a36',Hair_White='#e8e6e2',Hair_Brown='#4a2c1b',Moustache='#6b3f22',Gold='#eab13a',Metal='#a9b4bf',Metal_Dark='#66717e',Earrings='#eab13a',White='#f4efe4',Black='#2c2e38',Grey='#8b8f94',
 Brown='#a0713f',Brown2='#5f3d25',Brown_02='#a8793f',LightBrown='#d8c6a0',DarkBrown='#5f3a26',Beige='#ecdcb4',Red='#d8342e',Red_Dark='#c9304a',Green='#5a7338',LightGreen='#8ea256',Purple='#6b3fb0',LightBlue='#3f6fa8',Blue='#2f63b8',Orange='#e8792e',LimeGreen='#3aa566',Pink='#d23bb0',Suit='#27406b',Tie='#c9364a',
 Swat='#5c6f86',Swat_Black='#2c323e',Visor='#1c3a55',Worker_Yellow='#ffd23a',Worker_Vest='#ff7a24',SciFi_Light='#f0f3f4',SciFi_MainDark='#22505e',SciFi_Light_Accent='#ff8a2a',SciFi_Main='#2f8f9c')
NG={
'nam/Adventurer':dict(pal=dict(Hair='#6b3f22',Green='#4f6b35',LightGreen='#a68a52',Brown='#bd9560'),iris='#4a8a4a',rau=1),
'nam/Beach':dict(pal=dict(LightBrown='#fff0cf',Hair='#7a4a26',Red_Dark='#ff5a4a',Skin='#dc9a6a'),iris='#2f8fc0',cuoi=1),
'nam/Casual':dict(pal=dict(Purple='#7a4fd0',Hair='#4a2c1e'),iris='#6b4a2a',cuoi=1),
'nam/Casual2':dict(pal=dict(LightBrown='#3aa7a0',Hair='#35231c',Skin='#b87a50',Skin_Darker='#9a6040',Red_Dark='#e0533a'),iris='#4a2c18',cuoi=1),
'nam/Farmer':dict(pal=dict(Brown='#d9543a',Beige='#ecd08a',LightBlue='#3f73b5',Skin='#e2a274',Eyebrows='#7a4a22'),iris='#3f8a5a',cuoi=1,mu=1),
'nam/King':dict(pal=dict(Blue='#2f55c0',DarkBrown='#7a2438',Metal='#b8c3cf',Metal_Dark='#7a8694'),iris='#3f78c0',rau=1),
'nam/Punk':dict(pal=dict(Red='#ff2f4a',Red_Dark='#b01f3a',Skin='#f2c09c'),iris='#4fc06a',du=1),
'nam/Spacesuit':dict(pal={}),
'nam/Suit':dict(pal=dict(Hair='#50301c'),iris='#3f6fa0'),
'nam/Swat':dict(pal={}),
'nam/Worker':dict(pal=dict(Skin='#d3935f',LightBrown='#efe6d2',Brown='#8a7a5a',Eyebrows='#3a2416'),iris='#5a3a1c',rau=1,mu=1),
'nu/Casual':dict(pal=dict(White='#fff3ea',Orange='#3f78b8',Hair_Brown='#b07f34'),iris='#3f8fd0'),
'nu/Formal':dict(pal=dict(LimeGreen='#1fa777',Red='#c23a24',Brown='#7a2f1c'),iris='#3fa66a',toc=['Red']),
'nu/Medieval':dict(pal=dict(DarkBrown='#8a2f2a',LightBrown='#b5763f',Black='#3a3547',White='#f3efe6',Brown='#8f8a86',Metal='#b8c3cf'),iris='#8a6fd8',toc=['White']),
'nu/Punk':dict(pal=dict(Pink='#e83fc0',Hair_Brown='#5a1f4a',Black='#2b2936',Skin='#f4c6a6'),iris='#38c6c0',du=1,toc=['Pink']),
'nu/SciFi':dict(pal=dict(Blue='#1f7ae0',LightBlue='#38d6f0',Black='#252a3c',Skin='#a86a48'),iris='#38c6f0'),
'nu/Soldier':dict(pal=dict(Swat='#6f8250',Black='#363b33',Grey='#8a8f7a',Skin='#dc9f74',Hair_Brown='#5a3520'),iris='#7a5a2a',du=.6),
'nu/Suit':dict(pal=dict(Black='#3a3560',Hair_Brown='#b07f34'),iris='#5f8fb0'),
'nu/Witch':dict(pal=dict(Purple='#6a32c0',Hair_Black='#2f2440',Brown='#4a3048',Brown2='#3a2438',Skin='#f0c4a4'),iris='#a44fe0'),
'nu/Worker':dict(pal=dict(DarkBrown='#5a3420',Brown_02='#5b7fae',Brown2='#8a5a30'),iris='#4a7a3a',toc=['DarkBrown'],mu=1),
}
def nguoi(ten,dich=11600):
    q=NG[ten];nu_=ten[:2]=='nu';m=Mau(G+ten+'.glb');M=m.mats.index;co=lambda n:n in m.mats;ti=lambda n:next((i for i,k in enumerate(m.nodes) if m.j['nodes'][k]['name'].endswith(n)),None)
    HD=ti('Head');BD=ti('Body');LG=ti('Legs') if ti('Legs') is not None else ti('Pants');mat_=ten not in('nam/Spacesuit','nam/Swat');ct=m.P[m.F].mean(1);toc_=TOC|set(q.get('toc',[]))
    if mat_:
        ow='Brown' if nu_ else 'Eye';e=m.P[np.unique(m.F[(m.FM==M(ow))&(m.FT==HD)&(ct[:,1]<1.712)])];e=e[e[:,0]>.01];ey=(e[:,1].min()+min(e[:,1].max(),1.702))/2
        r=(m.FT==HD)&((m.FM==M(ow))|(np.isin(m.FM,[i for i,n in enumerate(m.mats) if n in toc_])&(ct[:,2]>.125)&(ct[:,1]<1.724)&(ct[:,1]>1.688)&(np.abs(ct[:,0])<.078)))
        # chỉ bỏ các mảnh nhỏ tách rời, giữ tóc mái
        u=m.F;g_=coo_matrix((np.ones(len(u)*2),(np.r_[u[:,0],u[:,1]],np.r_[u[:,1],u[:,2]])),shape=(len(m.P),)*2);_,lb=connected_components(g_,directed=False);sz=np.bincount(lb[u[:,0]]);r&=(m.FM==M(ow))|(sz[lb[u[:,0]]]<60);m.keep(~r)
    if ten=='nu/Punk':ct=m.P[m.F].mean(1);m.keep(~((m.FT==HD)&(m.FM==M('Black'))&(ct[:,1]>1.595)&(ct[:,2]>.1)))
    cung=lambda s:np.isin(s.FM,[i for i,n in enumerate(s.mats) if n in CUNG])|((s.FT==HD)&np.isin(s.FM,[i for i,n in enumerate(s.mats) if n in('Swat','Swat_Black')]))
    tay=[b for b in m.bn if b[:4] in('Inde','Midd','Ring','Pink','Thum','Hand')];khong=lambda s:(s.bw(*tay)[s.F].mean(1)<.35)
    P=m.P;hd=(m.bw('Head')>.5)
    if nu_:mui=hd&(np.abs(P[:,0])<.024)&(P[:,1]>1.625)&(P[:,1]<1.70)&(P[:,2]>.150);P[mui,2]=.150+(P[mui,2]-.150)*.66;P[mui,1]+=.006*sm(1.66,1.63,P[mui,1])
    m.chia(dich,goc=78,mask=khong,sac=cung);m.min_(2,.4,-.42,goc=70,sac=cung(m))
    Gx,dg,_=m.lap();sk=np.clip(m.matv('Skin'),0,1)*(m.matv('Skin')>.99) if co('Skin') else np.zeros(len(m.P));da_=sk*(m.bw('Head')>.6);tai=(np.abs(m.P[:,0])>.082)|((not nu_)&(np.abs(m.P[:,0])<.020)&(m.P[:,1]>1.638)&(m.P[:,1]<1.712)&(m.P[:,2]>.150))
    for _i in range(4 if nu_ else 3):m.P+=((Gx@m.P)/dg[:,None]-m.P)*(.5*da_*~tai)[:,None]
    P=m.P;N=m.vn();x,y,z=P.T;vai_=[n for n in m.mats if n not in CUNG and n not in toc_ and n not in('Skin','Skin_Darker','Eye','Visor')]
    than=np.isin(np.arange(len(P)),np.unique(m.F[np.isin(m.FT,[i for i in(BD,LG) if i is not None])]))*(m.matv(*vai_)>.99 if vai_ else 0)
    g=np.sin(y*95+x*38+4*noise(P*14))*.6+(noise(P*A(26,60,26))-.5);amp=(.0030 if ten not in('nam/Suit','nu/Suit','nam/Spacesuit') else .0016)*than
    khuyu=np.zeros(len(P))
    for b in('LowerArm.L','LowerArm.R','LowerLeg.L','LowerLeg.R'):
        if b in m.bp:khuyu+=np.exp(-(np.linalg.norm(P-m.bp[b],axis=1)/.085)**2)
    m.P=P=P+N*((g*amp)+khuyu*than*np.sin(y*170)*.0022)[:,None];N=m.vn();ao=m.loang(m.ao(.07,40),1);f=fbm(P*18)
    pal={**P0,**q['pal']};C=np.zeros((len(m.F),3,3));K=lambda k:hexl(pal.get(m.mats[k].split('#')[0],'#999999'))
    for k in range(len(m.mats)):
        i=m.FM==k
        if i.any():C[i]=K(k)
    if ten=='nam/Adventurer':C[(m.FM==M('LightGreen'))&(m.FT==BD)]=hexl('#6f8a45')
    if ten=='nam/Swat':C[(m.FT==HD)&(m.FM==M('Swat_Black'))]=hexl('#3a4252')
    v=m.F;yy=y[v];Ps=P[v];isv=np.isin(m.FM,[i for i,n in enumerate(m.mats) if n in vai_]);isd=(m.FM==M('Skin')) if co('Skin') else isv*False;ish=np.isin(m.FM,[i for i,n in enumerate(m.mats) if n in toc_]);isk=cung(m)
    CC=C*(1+.11*(g*than)[v]*isv[:,None])[...,None]*(1+(f[v]-.5)*.14*(isv|isk)[:,None])[...,None]*(.86+.20*sm(-.7,.9,N[:,1])[v])[...,None]
    CC=np.where(isv[:,None,None]&(m.FT==LG)[:,None,None],CC*(.80+.20*sm(.15,.7,yy))[...,None],CC)                       # ống quần đậm dần
    ft=ti('Feet');CC=np.where((m.FT==ft)[:,None,None]&~isd[:,None,None],CC*(.68+.32*sm(.0,.10,yy))[...,None],CC)
    st=noise(P*A(95,11,95))*.65+noise(P*A(190,16,190))*.35;CC=np.where(ish[:,None,None],CC*(.58+.85*st[v])[...,None]*(.82+.34*sm(1.62,1.84,yy))[...,None],CC)   # sợi tóc
    if co('Metal') or co('Gold'):kl=np.isin(m.FM,[i for i,n in enumerate(m.mats) if n in('Metal','Metal_Dark','Gold','Earrings')]);CC=np.where(kl[:,None,None],CC*(.72+.55*sm(-.2,.95,N[:,1]*.7+N[:,2]*.5)[v])[...,None],CC)
    if co('Visor'):CC=np.where((m.FM==M('Visor'))[:,None,None],mix(mix(hexl('#10243c'),hexl('#3f9fd8'),sm(1.65,1.735,yy)),hexl('#e6faff'),(np.abs(Ps[...,0]*1.2+(yy-1.69)*.9-.035)<.011)*.85),CC)
    if ten=='nam/Spacesuit':
        vz=(m.FT==HD)[:,None]&(m.FM==M('Grey'))[:,None]&(Ps[...,2]>.10)&(np.abs(Ps[...,0])<.075)&(yy>1.60)&(yy<1.775);CC=np.where(vz[...,None],mix(mix(hexl('#0f2a44'),hexl('#38b6e0'),sm(1.61,1.76,yy)),hexl('#e6faff'),(np.abs(Ps[...,0]+(yy-1.70)*.8-.02)<.008)*.8),CC)
    da=hexl(pal['Skin'])
    if mat_:
        hong=mix(da,hexl('#e0604f'),.55);gy=1.648 if nu_ else 1.650
        for s in(1,-1):b=np.exp(-(((Ps-A(s*.052,gy,.135))/A(.021,.015,.035))**2).sum(-1));CC=np.where((isd[:,None]&(yy>1.55))[...,None],mix(CC,hong,b*(.50 if nu_ else .32)),CC)
        b=np.exp(-(((Ps-A(0,1.645,.178))/A(.014,.013,.022))**2).sum(-1));CC=np.where(isd[:,None,None],mix(CC,hong,b*.34),CC)
        if not nu_ and not q.get('rau'):b=np.exp(-(((Ps-A(0,1.575,.12))/A(.062,.030,.07))**2).sum(-1));CC=np.where(isd[:,None,None],mix(CC,da*.62,b*.30),CC)
    nt=np.zeros(len(P))
    for b_ in tay:nt+=np.exp(-(np.linalg.norm(P-m.bp[b_],axis=1)/.011)**2)*(b_[:4]!='Hand')
    CC=np.where(isd[:,None,None],mix(CC,mix(da,hexl('#d8674f'),.45),np.clip(nt,0,1)[v]*.35),CC)
    aov=.40+.60*sm(.08,.92,ao);aov=np.where((m.bw('Head')>.5)&(sk>0),np.maximum(aov,.93),aov);CC=np.clip(CC*aov[v][...,None],0,1)
    # ---- chi tiết
    bv=m.bvh();mm=lambda w:next((n for n in w if co(n) and (m.FM==M(n)).any()),None);cs=lambda p:CC.reshape(-1,3)[cKDTree(Ps.reshape(-1,3)).query(p)[1]]
    def bam(xx,y_,truoc=1):
        h=bv.ray_cast(Vector((xx,y_,truoc)),Vector((0,0,-truoc)));return None if h[0] is None else (np.array(h[0]),np.array(h[1]),m.mats[m.FM[h[2]]],m.FT[h[2]],h[2])
    def nut(xx,y_,r,mau,truoc=1,day=.5):
        h=bam(xx,y_,truoc)
        if h is None or h[2] in('Skin',):return
        w=m.W[m.F[h[4]]].mean(0);cau(m,h[0]+h[1]*r*.25,(r,r,r*day),c_(mau),h[2],{k:w[i] for k,i in m.B.items() if w[i]>.01},10,5,h[3])
    def duong(pt,rong,k=.55,truoc=1,mau=None,noi=.0018,n=14):
        h=bam(pt[len(pt)//2][0],pt[len(pt)//2][1],truoc)
        if h is None or h[2]=='Skin':return
        m.net([(a,b,.25*truoc) for a,b in pt],rong,(cs(h[0][None])[0]*k if mau is None else c_(mau)),h[2],h[3],noi=noi,m=n,tia=(0,0,-truoc))
    if mat_:
        skm='Skin';br=hexl(pal.get('Eyebrows') if not nu_ else pal['Hair_Brown' if co('Hair_Brown') else 'Brown'])*.8
        if nu_ and co('Hair_Black'):br=hexl(pal['Hair_Black'])*.8
        if q.get('toc')==['DarkBrown']:br=hexl('#3a2013')
        if ten=='nam/King':br=hexl('#c9c4bc')
        bm=next((n for n in ('Eyebrows','Hair_White','Hair_Brown','Hair_Black','DarkBrown','Brown','Red') if co(n)),skm);du=q.get('du',0);mim=hexl('#d2756a')
        if nu_:mim=mix(mim,da*.7,.25);mim=hexl('#c23a5a') if ten in('nu/Formal','nu/Witch') else hexl('#a83fa0') if ten=='nu/Punk' else mim
        for s in(1,-1):
            rr=.0240 if nu_ else .0203;yo=1.684 if nu_ else 1.690;h=bam(s*(.0425 if nu_ else .0400),yo);zf=h[0][2] if h is not None and h[0][2]<.17 else .150;c=A(s*(.0425 if nu_ else .0400),yo,(.1335 if nu_ else zf-rr*.62));gz=A(s*(.19 if nu_ else .14),.03,1);up=A(0,1,0)
            m.mat_(c,(rr*1.02,rr*.98,rr*.98),gz,up,ow,'Head',q['iris'],HD,ban=.70 if nu_ else .68,con=.34,vien=.10)
            m.mi(c,(rr*1.02,rr*.98,rr*.98),gz,up,skm,'Head',da*(.90 if nu_ else .84),HD,tren=(.60 if nu_ else .50)-.16*du,duoi=-.90 if nu_ else -.86,nghieng=(.13 if nu_ else .04)*s+.22*s*du,day=1.11,mep=hexl('#22120b') if nu_ else da*.38)
            if nu_:
                for a,b in((.90,.50),(.74,.68)):non(m,c+A(s*a*.0265,b*.0255,.0235*np.sqrt(max(1-a*a-b*b,.03))+.001),(s*1.0,.55,.55),.0075,.0020,hexl('#22120b'),ow,'Head',4,mesh=HD)
                m.net([(s*.017,1.7135-.004*du,.17),(s*.034,1.7205,.168),(s*.052,1.7195+.003*du,.16),(s*.068,1.710+.004*du,.15)],.0036,br,bm,HD,noi=.0016)
            else:m.net([(s*.013,1.7165-.007*du,.19),(s*.030,1.7225,.18),(s*.050,1.7225+.003*du,.17),(s*.069,1.712+.004*du,.15)],.0056,br,bm,HD,noi=.0022,m=16,tia=(0,0,-1))
        if nu_:
            cau(m,(0,1.6440,.1600),(.0125,.0090,.0095),da*.88,skm,'Head',12,7,HD);m.net([(-.022,1.6105,.16),(-.009,1.6108,.17),(0,1.6098,.17),(.009,1.6108,.17),(.022,1.6105,.16)],.0034,mim,skm,HD,noi=.0012,m=17);m.net([(-.018,1.6048,.16),(-.009,1.6030,.17),(0,1.6024,.17),(.009,1.6030,.17),(.018,1.6048,.16)],.0040,np.minimum(mim*1.2,1),skm,HD,noi=.0012,m=15);m.net([(-.0255,1.6118,.16),(-.012,1.6072,.17),(0,1.6062,.17),(.012,1.6072,.17),(.0255,1.6118,.16)],.0011,mim*.25,skm,HD,noi=.0022,m=15)
        else:
            z0=.160;cau(m,(0,1.6545,z0+.0065),(.0125,.0115,.0125),da*.97,skm,'Head',14,8,HD);cau(m,(0,1.680,z0-.0005),(.0078,.0290,.0120),da,skm,'Head',12,8,HD)
            for s in(1,-1):cau(m,(s*.0098,1.6505,z0-.0005),(.0060,.0062,.0085),da*.95,skm,'Head',10,6,HD)
        if ten=='nu/Punk':
            for t in np.linspace(-2.5,-.64,9):cau(m,(np.cos(t)*.0075,1.6365+np.sin(t)*.0095,.1625),(.0016,)*3,hexl('#dfe4ea'),'Black','Head',6,4,HD)
        if not nu_ and not q.get('rau'):
            k=.0055 if q.get('cuoi') else .001;ym=1.6150;m.net([(-.0245,ym+k,.2),(-.012,ym,.2),(0,ym-.001,.2),(.012,ym,.2),(.0245,ym+k,.2)],.0017,da*.22,skm,HD,noi=.0022,m=17,tia=(0,0,-1));m.net([(-.015,ym-.0095,.2),(0,ym-.0105,.2),(.015,ym-.0095,.2)],.0036,mix(da*.8,hexl('#c0604f'),.45),skm,HD,noi=.0014,m=11,tia=(0,0,-1))
    d=ten.split('/')[1]
    # quần: túi, đường chỉ, khóa
    if d in('Casual','Casual2','Punk','Suit','Farmer','Worker','Adventurer','Soldier','Swat','Beach') and LG is not None:
        t0=1.0 if not nu_ else 1.06
        for s in(1,-1):
            duong([(s*.055,t0-.02),(s*.085,t0-.05),(s*.118,t0-.075)],.0026);duong([(s*.045,t0-.06),(s*.045,t0-.11),(s*.085,t0-.125),(s*.120,t0-.11),(s*.120,t0-.06)],.0024,truoc=-1,n=20);duong([(s*.040,t0-.060),(s*.082,t0-.062),(s*.124,t0-.060)],.0028,truoc=-1)
        duong([(0,t0),(.002,t0-.05),(.010,t0-.10)],.0024)
        if d!='Beach':nut(0,t0+.012,.0075,hexl('#e2a93a') if d!='Suit' else hexl('#b8c3cf'))
    ngang=lambda y_,b,**k:duong([(-b,y_),(-b/2,y_-.004),(0,y_-.006),(b/2,y_-.004),(b,y_)],**k)
    if ten=='nam/Casual':
        duong([(-.105,1.10),(-.085,1.17),(-.065,1.195),(0,1.197),(.065,1.195),(.085,1.17),(.105,1.10)],.0034,n=26);ngang(1.055,.13,rong=.0030)
        for s in(1,-1):duong([(s*.022,1.452),(s*.026,1.40),(s*.022,1.34)],.0042,mau=hexl('#f4efe4'),noi=.004);nut(s*.022,1.337,.006,hexl('#eab13a'))
    if ten in('nam/Casual2','nam/Beach','nu/Casual'):
        ngang(1.075 if not nu_ else 1.16,.12,rong=.0024)
        if ten!='nam/Beach':duong([(.045,1.375),(.045,1.325),(.07,1.312),(.095,1.325),(.095,1.375)],.0026,n=22);duong([(.043,1.376),(.07,1.375),(.097,1.376)],.0034)
        else:
            for k,h_ in enumerate(('#ff8a3a','#ffcf3a','#3ac0b0')):ngang(1.29-.028*k,.115,rong=.0085,mau=hexl(h_),n=24)
        if ten=='nu/Casual':
            for k in range(3):ngang(1.33-.045*k,.10,rong=.0075,mau=hexl('#ff8f7a'),n=24)
    if ten=='nam/Suit' or ten=='nu/Suit':
        yb=(1.27,1.20,1.13) if not nu_ else (1.27,1.215)
        for yk in yb:nut(.012,yk,.0068,hexl('#c9a24a'))
        duong([(.004,1.30),(.006,1.20),(.004,1.06)],.0026)
        for s in(1,-1):duong([(s*.050,1.13),(s*.075,1.128),(s*.105,1.135)],.0046)
        duong([(.055,1.375),(.075,1.379),(.10,1.385)],.0060,mau=hexl('#f4efe4'));duong([(.062,1.388),(.072,1.398),(.080,1.390),(.088,1.402),(.094,1.392)],.0050,mau=hexl('#e2475a'))
        if not nu_:
            for k in range(3):duong([(-.012+.002*k,1.475-.045*k),(.0,1.467-.045*k),(.012,1.459-.045*k)],.0030,mau=hexl('#f2c04a'),n=7)
    if d=='Farmer':
        for s in(1,-1):nut(s*.068,1.305,.0115,hexl('#eab13a'))
        duong([(-.048,1.27),(-.045,1.205),(0,1.19),(.045,1.205),(.048,1.27)],.0028,n=22);duong([(-.05,1.27),(0,1.268),(.05,1.27)],.0034)
        for s in(1,-1):
            for k in range(3):duong([(s*(.02+.045*k),1.40),(s*(.02+.045*k),1.36),(s*(.02+.045*k),1.33)],.0045,mau=hexl('#8f2f22'),n=8)
    if d=='Worker':
        for yk in(1.38,1.31,1.24,1.17):nut(0 if nu_ else 0,yk,.0058,hexl('#8b8f94'))
        duong([(.048,1.36),(.052,1.31),(.085,1.312),(.092,1.36)],.0026,n=20)
    if ten=='nam/Adventurer':
        for yk in(1.40,1.335,1.27,1.205,1.14):nut(0,yk,.0062,hexl('#eab13a'))
        for s in(1,-1):duong([(s*.045,1.37),(s*.048,1.315),(s*.075,1.305),(s*.102,1.315),(s*.105,1.37)],.0028,n=22);duong([(s*.043,1.372),(s*.075,1.366),(s*.107,1.372)],.0055);nut(s*.075,1.36,.0052,hexl('#eab13a'))
    if ten=='nam/Punk':
        for s in(1,-1):duong([(s*.052,1.44),(s*.056,1.30),(s*.052,1.12)],.0034,mau=hexl('#c9ced6'),n=26)
        for k in range(4):nut(.085,1.40-.03*k,.0055,hexl('#dfe4ea'));nut(-.085,1.40-.03*k,.0055,hexl('#dfe4ea'))
        duong([(-.035,1.33),(-.012,1.27),(0,1.33),(.014,1.265),(.036,1.335)],.0075,mau=hexl('#ff2f4a'),n=26)
    if ten=='nam/King':
        for s in(1,-1):duong([(s*.10,1.40),(s*.045,1.37),(0,1.33)],.0050,mau=hexl('#eab13a'),n=18)
        duong([(0,1.33),(0,1.24),(0,1.14)],.0050,mau=hexl('#eab13a'));nut(0,1.35,.017,hexl('#d8342e'));nut(0,1.35,.0215,hexl('#eab13a'),day=.25)
        for a in np.linspace(-1.2,1.2,5):
            h=bv.ray_cast(Vector((np.sin(a)*.4,1.808,np.cos(a)*.4+.02)),Vector((-np.sin(a),0,-np.cos(a))))
            if h[0] is not None:cau(m,np.array(h[0]),(.0095,.0095,.0095),hexl(['#d8342e','#2f8fe0','#3ac07a','#2f8fe0','#d8342e'][int(round((a+1.2)/.6))]),'Gold','Head',10,6,HD)
    if ten in('nam/Swat','nu/Soldier'):
        for s in(1,-1):duong([(s*.035,1.28),(s*.037,1.215),(s*.065,1.208),(s*.095,1.215),(s*.097,1.28)],.0032,n=22);duong([(s*.033,1.282),(s*.065,1.276),(s*.099,1.282)],.0065);nut(s*.065,1.272,.0055,hexl('#b8b08a'))
        duong([(0,1.44),(.001,1.30),(0,1.14)],.0034,mau=hexl('#8b8f94'),n=26);duong([(.045,1.385),(.07,1.386),(.095,1.388)],.0100,mau=hexl('#d8c98a') if nu_ else hexl('#5fb6e8'))
    if ten=='nu/Formal':
        for k in range(7):nut(0+.0*k,1.395-.030*k,.0050,hexl('#f4e6c0'))
        for a in np.linspace(-1,1,9):
            h=bam(a*.055,1.478-.030*(1-a*a))
            if h is not None:cau(m,h[0]+h[1]*.003,(.0055,)*3,hexl('#fff6ea'),'Gold','Chest' if 'Chest' in m.B else 'Neck',8,5,BD)
    if ten=='nu/Medieval':
        for k in range(5):yk=1.40-.040*k;duong([(-.022,yk),(0,yk-.016),(.022,yk-.030)],.0030,mau=hexl('#ecdcb4'),n=8,noi=.003);duong([(.022,yk),(0,yk-.016),(-.022,yk-.030)],.0030,mau=hexl('#ecdcb4'),n=8,noi=.0042)
    if ten=='nu/Punk':
        for s in(1,-1):nut(s*.03,1.40,.006,hexl('#dfe4ea'));nut(s*.03,1.33,.006,hexl('#dfe4ea'))
        duong([(-.03,1.40),(0,1.365),(.03,1.33)],.0030,mau=hexl('#dfe4ea'));duong([(.03,1.40),(0,1.365),(-.03,1.33)],.0030,mau=hexl('#dfe4ea'),noi=.003)
    if ten=='nu/SciFi':
        nut(0,1.385,.016,hexl('#7af6ff'));nut(0,1.385,.020,hexl('#dfe4ea'),day=.25)
        for s in(1,-1):duong([(s*.032,1.45),(s*.040,1.36),(s*.034,1.27)],.0034,mau=hexl('#7af6ff'),n=20)
    if ten=='nam/Spacesuit':
        for k,h_ in enumerate(('#ff4a3a','#ffd23a','#3ae07a')):nut(-.050+.026*k,1.345,.0080,hexl(h_))
        duong([(.030,1.352),(.062,1.352),(.094,1.352)],.0120,mau=hexl('#38b6e0'));duong([(.040,1.352),(.055,1.360),(.065,1.346),(.085,1.352)],.0022,mau=hexl('#e6faff'),noi=.003)
    if ten=='nu/Witch':
        for k in range(3):nut(0,1.36-.05*k,.0068,hexl('#ffd86a'))
        g2=np.random.default_rng(4)
        for k in range(26):       # sao trên mũ
            a=g2.uniform(0,6.283);yk=g2.uniform(1.86,2.0);h=bv.ray_cast(Vector((np.sin(a)*.5,yk,np.cos(a)*.5-.03)),Vector((-np.sin(a),0,-np.cos(a))))
            if h[0] is not None and m.mats[m.FM[h[2]]]=='Purple':
                n_=np.array(h[1]);r_=g2.uniform(.006,.011);X=U(np.cross([0,1,0],n_));Y=np.cross(n_,X);pp=[np.array(h[0])+n_*.0016]+[np.array(h[0])+n_*.0016+(X*np.cos(t)+Y*np.sin(t))*r_*(1 if i%2==0 else .42) for i,t in enumerate(np.arange(10)/10*6.283+1.5708)];m.them(pp,[(0,1+i,1+(i+1)%10) for i in range(10)],hexl('#ffd86a'),'Purple','Head',HD,N=np.repeat(n_[None],11,0))
    if m.dem()>31500 and dich>7000:return nguoi(ten,dich-(m.dem()-31000)/DAY)
    phap=(lambda s,cn:np.where(((s.FM==M('Skin'))&(s.FT==HD))[:,None,None],U(cn+A(0,.50 if nu_ else .28,.10)*(s.P[s.F][...,1]>1.53)[...,None]),cn)) if mat_ else None
    m.ghi(O+ten+'.glb',CC,goc=52,sac=cung,gocsac=28,giu=None,phap=phap)
if __name__=='__main__':
    for k in sys.argv[1:] or list(NG):
        try:nguoi(k)
        except Exception as e:
            import traceback;print('LỖI',k,repr(e));traceback.print_exc(limit=-3)
