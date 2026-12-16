import json,re
exec(open('shots.py').read().split('if __name__')[0])
s=open('Hiciv28_SaltikovScedrin_senaryo.md').read().split('\n---\n')[0]
E=", authentic {} setting and clothing, lit only by daylight, oil lamps or candles, no modern objects, no electric lights, no cars, nobody in modern clothes"
SIX=", authentic early 1960s American university setting and clothing, no computers, no screens, no modern objects"
GL="18th century provincial Russian"; UB="early 19th century provincial Russian"
# (ilk çapa, dönem) ; None = simgesel/dönemsiz, SIX = 1960'lar
BOL=[("Bir şehrin bütün sorunlarını",GL),("Evet. Bütün dünyayı kendi",UB),("Bin sekiz yüz yirmi altı.","1820s Russian"),
("Şçedrin, edebiyat hayatında","1840s Russian"),("Evet. Ancak eserlerindeki her","1850s Russian"),("Evet. Bu nedenle eserlerindeki","1860s Russian"),
("Kitabın adı Bir Kentin",GL),("Evet. Fakat eserin anlatım","1860s Russian"),("Ve bu tarih, büyük",GL),
("Eserin başlarında Glupov halkının","ancient Slavic legendary"),("Buradaki mesele, insanların",GL),
("Bir doktor bütün hastalarına","19th century Russian"),("Brudastı'nın kafasındaki org",GL),
("Tam olarak. Burada modern",SIX),("Bir insan kendisini yalnızca","19th century Russian"),("Şehir yöneticilerinin listesini",GL),
("Evet. Fakat Glupov'un bütün",UB),("Evet. Ancak Saltıkov, on","1870s Russian"),("Yönetici, Glupov'un mevcut",UB),
("Bir köprünün dayanıklılığını,","19th century Russian"),("Ugryum-Burçeyev'in en büyük",UB),
("Ve tam bu noktada","1860s Russian"),("Bir hafta sonra kuzeyin",UB),("Saltıkov-Şçedrin, bin sekiz","1880s Russian"),
("Yetkiyi bilgiyle,","19th century Russian"),("Gelecek bölümde Anatole",None),("Çünkü her şeyin bir hikâyesi","19th century Russian")]
A=[a for a,_ in S]
def ix(p,after=-1):
    r=[i for i,a in enumerate(A) if a.startswith(p) and i>after]
    if not r: raise SystemExit('anchor yok: '+p)
    return r[0]
start={};last=-1
for a,e in BOL: last=ix(a,last); start[last]=e
BR="Brudasty, a stiff stern governor in an 18th century uniform with powdered hair and a blank, glassy stare"
DUZ={"Bundan yüz elli yılı":"an open wooden case holding a small antique barrel-organ mechanism with brass pins and a cylinder, close-up by candlelight",
"Moskova'da ve daha sonra":"students in dark uniforms walking in front of a classical yellow-and-white lyceum building with columns, autumn leaves",
"Evet. Avrupa'da devrimlerin":"two gendarmes calmly escorting a young man in a dark civil-service coat to a horse-drawn carriage on a snowy St Petersburg street, solemn",
"Evet. Küçük Org anlamına":"a hollow carved wooden head model opened on a workbench, a small brass barrel-organ cylinder with pins inside it, eerie candlelight",
"Evet. Bu defterlerin, birbiri":"four old archivists of different ages sitting side by side at a long desk, each writing in his own notebook by candlelight",
"Kesinlikle. Yazar, tarih yazıcılığının":"a dim corridor lined with large gilded portraits of stern invented rulers, a single small farmer looking up at them, symbolic",
"Evet. Bir toplumun ortak":"a town council of townsfolk and officials talking around a long wooden table",
"Hayır. Her birinin farklı":"a lineup of eccentric governors in uniforms and powdered wigs, each with a different odd pose, comedic, theatrical",
"Üstelik sürekli aynı ifadeyi":"frightened townsfolk peeking from behind wooden shutters at the governor's house across a muddy square",
"Saltıkov'un oluşturduğu bu":"a theatrical satire scene, a governor sitting at his desk whose hat is a small brass clockwork organ, officials pretending not to notice",
"Eser, bu karşılaşmayı son":"a stern provincial messenger leading two identical stiff governors in identical uniforms towards a waiting carriage, townsfolk staring, comedic",
"Bir tane yetmiyormuş gibi":"two identical stern governors in identical uniforms and powdered hair staring at each other in a muddy town square, townsfolk puzzled, comedic",
"Hayır. Diğer kişi araştırma":"a calm man in a shirt sitting in a chair in a separate small laboratory room, wires loosely attached to his sleeve, relaxed, clearly unharmed",
"Evet. Katılımcılar, öğrenme ve":"a nervous volunteer in a shirt and tie sitting at a large metal control panel with a long row of switches, blank panel",
"Amerikalı sosyal psikolog Stanley":"an invented psychologist in a grey lab coat with a clipboard standing in a plain university laboratory",
"Kesinlikle. Ayrıca insanların otoriteye":"a group of citizens calmly discussing in a wooden public hall, one person standing and speaking, others listening",
"Şehirde çeşitli yenilikler gerçekleştirmek":"a governor with a big moustache unrolling a plan before reluctant villagers while soldiers stand behind him, satirical",
"Daha önceki bir yöneticinin":"clay jars of mustard and wooden spoons stacked on a market table, suspicious villagers looking at them",
"Evet. Eserin Aydınlanma Uğruna":"a comedic procession of soldiers solemnly carrying big clay jars of mustard into a village, satirical",
"Saltıkov burada yeniliklere":"villagers at a long table reluctantly tasting mustard under a moustached governor's gaze, comedic",
"Hayır. Mevcut şehri yıkmaya":"Ugryum-Burcheev, a tall gaunt grim governor with a stony face in a plain dark military coat, walking alone towards an empty wooden house with an axe resting on his shoulder, townsfolk watching from afar",
"Güçlü bir ironi. Yönetici":"Ugryum-Burcheev, a tall gaunt grim governor with a stony face in a plain dark military coat, standing on a wooden platform above a crowd with bowed heads",
"Ve tam bu noktada":"a single yellowed page lying alone on a dusty empty archive shelf, a hand reaching for it",
"Evet. Bu nedenle eserlerindeki":"a provincial vice-governor's office with a large desk, maps and stacks of files, a bearded official reading reports",
"Saltıkov-Şçedrin, bin sekiz":"an elderly grey-bearded Russian writer with a high forehead and stern kind eyes in a dark frock coat, sitting thoughtfully at his desk in a St Petersburg study, window light"}
D={ix(k):v for k,v in DUZ.items()}
out=[];pos=-1;era=None
for n,(a,p) in enumerate(S):
    j=s.find(a,pos+1)
    if j<0: raise SystemExit('skip '+a)
    pos=j
    if n in start: era=start[n]
    p=D.get(n,p)
    p=re.sub(r" ?\((?:fictional|not a real)[^)]*\)","",p).replace(", unreadable","").replace(", labels unreadable","").replace("fictional ","").replace(", fictional","").replace("illustration-like photo","mood")
    p=p.replace("Ugryum-Burcheev, a tall gaunt grim Russian governor with a stony face in a plain dark military coat, early 19th century","Ugryum-Burcheev, a tall gaunt grim governor with a stony face in a plain dark military coat")
    p=p.replace("a dark frock coat, 1870s","a dark frock coat")
    out.append(p+((SIX if era==SIX else E.format(era)) if era else "")+ST)
json.dump(out,open('prompts_v2.json','w'),ensure_ascii=False,indent=0)
assert len(out)==len(S)
for i,p in enumerate(out): print(i,'|',A[i][:26],'|',(p.split(', authentic ')[1][:24] if ', authentic ' in p else '-'),'|',re.split(', authentic|, photoreal',p)[0][:120])
