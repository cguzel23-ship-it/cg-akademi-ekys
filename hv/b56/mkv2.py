import json,re
exec(open('shots.py').read().split('if __name__')[0])
s=open('Hiciv29_AnatoleFrance_senaryo.md').read().split('\n---\n')[0]
E=", authentic {} setting and clothing, lit only by daylight, oil lamps or candles, no modern objects, no electric lights, no cars, nobody in modern clothes"
SIX=", authentic 1950s American university setting and clothing, no computers, no screens, no modern objects"
EM="early medieval Breton island"; F9="1890s French"; F0="early 1900s French"
# (ilk çapa, dönem) ; None = simgesel/dönemsiz, SIX = 1950'ler
BOL=[("Hiç çocukluğundan beri",F0),("Penguenleri mi?",None),("Peki insan olduktan",EM),("Hem de en kötü",F9),("İşte bugün Anatole",F0),
("On altı Nisan,","1840s Parisian"),("Evet. Gençliğinde yayıncılık","1870s French"),("Bin sekiz yüz doksan altıda",F9),("Şimdilik öyle.",None),("Penguenler Adası, bir ön",F0),
("Romanın birinci kitabında",EM),("İşte birinci kitabın altıncı",None),("Geçen bölümde Ugryum","early 19th century Russian"),("Ardından Mael, cüppesinin",EM),
("Evet. Bir davranışı hırsızlık",F0),("Yazarın sorguladığı","medieval"),("Dördüncü bölümde Penguenlerin",EM),
("Romanın sonraki kitaplarında","medieval French"),("Evet. Kurumları, orduları","19th century French"),("Altıncı kitapta anlatılan",F9),
("Evet. Bu noktada psikolog",SIX),("Edebî bir yorum olarak",F9),("Çünkü kazanan taraf",F0),("Şimdi romanın en karamsar",None),
("Fakat hikâye burada da","medieval French"),("İşte Anatole France'ın son",None),("Anatole France'ın finali",F0),("Anatole France, on iki Ekim","1920s French"),
("Romanın başında penguenlerin",None),("Şimdi size soruyoruz.",F0),("Gelecek bölümde Jaroslav","1914 Austro-Hungarian"),("Çünkü her şeyin bir hikâyesi",F0)]
A=[a for a,_ in S]
def ix(p,after=-1):
    r=[i for i,a in enumerate(A) if a.startswith(p) and i>after]
    if not r: raise SystemExit('anchor yok: '+p)
    return r[0]
start={};last=-1
for a,e in BOL: last=ix(a,last); start[last]=e
DUZ={"Kendi ailemiz hakkında":"a family around a table looking at old keepsakes and tied bundles of letters, warm lamplight",
"Peki bir milletin tarihi de":"museum visitors looking up at a huge heroic painted mural of knights on horseback in a grand hall",
"Bin dokuz yüz sekiz yılında":"a grey-bearded French writer in a velvet jacket writing at his desk, Paris rooftops through the window",
"Yazar eski":"",
"Mael'in yaptığı işlemi":"penguins on a rocky shore, behind them in golden mist the faint silhouettes of people standing in exactly the same poses, magical, dreamlike",
"Gündelik hayatta da bazen":"a stubborn man sawing the legs of a table to fit a crooked floor in a small room, symbolic, comedic",
"Sopasını indiriyor.":"a trampled small lettuce garden with an overturned wooden bucket on the ground, ominous, empty, no people",
"Romanın sonraki kitaplarında":"knights riding past a half-built gothic cathedral in a busy medieval town",
"Altıncı kitapta anlatılan":"an enormous empty military hay warehouse with only a few loose straws on the floor, puzzled soldiers looking around, satirical",
"İşte Anatole France'ın eleştirdiği":"a loud crowd in a city square shouting in unison, one quiet man standing still among them",
"Evet. Gerçekçi olmayan olaylar":MAEL+", sitting in a floating stone trough drifting among icebergs in a cold northern sea, grey sky",
"Ardından Mael, cüppesinin":MAEL+", sitting in a floating stone trough at sea and pulling a thin linen rope that stretches back to a whole rocky island following behind him",
"Evet. Sonunda şehri dinamit":"a deserted crumbling retro-futuristic city of tall towers at dusk with dust in the air, empty streets",
"Chaussepied önce şaşırıyor":CH+", astonished at a desk where opened case files spill out playing cards, paper grocery bags and fashion pictures, humorous",
"Şimdi romanın en karamsar":"an imagined future megacity as dreamed in 1908, endless stone and iron skyscrapers in smoggy amber light, airships faint in the haze",
"Anatole France bizi devasa":"crowded streets between huge banks and department stores in an imagined future city as dreamed in 1908, people in early 1900s clothes",
"Evler hiçbir zaman yeterince":"workers adding more floors on top of an already enormous tower above the clouds, imagined future city as dreamed in 1908",
"Binalar sürekli yükseltiliyor":"a wealthy man in a top hat stepping out of an early motor car past poor workers, imagined future city as dreamed in 1908"}
DUZ.pop("Yazar eski")
D={ix(k):v for k,v in DUZ.items()}
out=[];pos=-1;era=None
for n,(a,p) in enumerate(S):
    j=s.find(a,pos+1)
    if j<0: raise SystemExit('skip '+a)
    pos=j
    if n in start: era=start[n]
    p=D.get(n,p)
    p=re.sub(r" ?\((?:fictional|not a real)[^)]*\)","",p).replace(", unreadable","").replace(", labels unreadable","").replace("fictional ","").replace(", fictional","")
    p=p.replace("Ugryum-Burcheev, a tall gaunt grim Russian governor with a stony face in a plain dark military coat, early 19th century","Ugryum-Burcheev, a tall gaunt grim governor with a stony face in a plain dark military coat")
    p=p.replace("a dark frock coat, 1870s","a dark frock coat")
    out.append(p+((SIX if era==SIX else E.format(era)) if era else "")+ST)
json.dump(out,open('prompts_v2.json','w'),ensure_ascii=False,indent=0)
assert len(out)==len(S)
for i,p in enumerate(out): print(i,'|',A[i][:26],'|',(p.split(', authentic ')[1][:24] if ', authentic ' in p else '-'),'|',re.split(', authentic|, photoreal',p)[0][:120])
