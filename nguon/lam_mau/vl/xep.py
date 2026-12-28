import glob,os,struct,json,shutil,hashlib
o="""thu/Alpaca thu/Bull thu/Cow thu/Donkey thu/Fox thu/Horse thu/Horse_White thu/Husky thu/ShibaInu thu/Stag khunglong/Apatosaurus khunglong/Parasaurolophus khunglong/Stegosaurus khunglong/Triceratops khunglong/Velociraptor khac/Bee khac/Frog khac/Snake khac/Spider khac/Wasp khac/Rat cay/BirchTree_1 cay/BushBerries_1 cay/Bush_1 cay/CommonTree_1 cay/CommonTree_3 cay/Flowers cay/Lilypad cay/PineTree_1 cay/Plant_3 cay/Rock_3 cay/Rock_Moss_4 cay/Tent cay/TreeStump_Moss cay/Willow_1 cay/WoodLog_Moss
ca/Anglerfish ca/ArmoredCatfish ca/Betta ca/BlackLionFish ca/Blobfish ca/BlueGoldfish ca/BlueTang ca/ButterflyFish ca/CardinalFish ca/Clownfish ca/CoralGrouper ca/Cowfish ca/Dolphin ca/Fish1 ca/Fish2 ca/Fish3 ca/Flatfish ca/FlowerHorn ca/GoblinShark ca/Goldfish ca/Humphead ca/Lionfish ca/MandarinFish ca/Manta_ray ca/MoorishIdol ca/ParrotFish ca/Piranha ca/Puffer ca/RedSnapper ca/RoyalGramma ca/Shark ca/Sunfish ca/Swordfish ca/Tang ca/Tetra ca/Tuna ca/Turbot ca/Whale ca/YellowTang ca/ZebraClownFish
nam/Adventurer nam/Beach nam/Casual nam/Casual2 nam/Farmer nam/King nam/Punk nam/Suit nam/Spacesuit nam/Swat nam/Worker nu/Casual nu/Formal nu/Medieval nu/Punk nu/SciFi nu/Soldier nu/Suit nu/Witch nu/Worker""".split()
f=[x for x in glob.glob('/tmp/claude-tool-results/*/mcp-claude-artifacts-blob-*.bin') if int(x.split('blob-')[1].split('-')[0])>1798089000000]
f.sort(key=lambda x:os.stat(x).st_mtime_ns);print(len(f),len(o))
kt={'nam/Adventurer':1272560,'nu/Worker':772396,'ca/Tuna':190904,'thu/Stag':685176,'khac/Rat':550764,'cay/Tent':45036,'nam/Swat':889396,'ca/Puffer':238584,'nu/SciFi':884236,'nam/Suit':857732,'ca/Goldfish':177416,'khac/Snake':216696,'nu/Casual':804896,'nam/Farmer':699104,'ca/Whale':68764,'cay/Rock_3':5812}
for a,b in zip(f,o):
    d=open(a,'rb').read();j=json.loads(d[20:20+struct.unpack('<I',d[12:16])[0]]);n=[m['name'] for m in j['meshes']]
    if b in kt:assert len(d)==kt[b],(b,len(d))
    if not n[0].lower().startswith(b.split('/')[1].lower()[:4]):print(b,n)
    p='goc/glb/'+b+'.glb';os.makedirs(os.path.dirname(p),exist_ok=True);shutil.copyfile(a,p);os.chmod(p,0o644)
