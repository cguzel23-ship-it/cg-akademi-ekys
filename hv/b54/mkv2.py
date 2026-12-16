import json,re
exec(open('shots.py').read().split('if __name__')[0])
s=open('Hiciv27_Butler_senaryo.md').read().split('## Kaynak')[0]
E=", authentic {} setting and clothing, lit only by daylight, oil lamps or candles, no modern objects, no electric lights, no cars, nobody in modern clothes"
# Bölüm aralıkları: (ilk çapa, dönem). None = çağdaş/simgesel, dönem eki yok
VIC="1870s Victorian English period"; NZ="1860s colonial New Zealand period"
ERE="pre-industrial fable-like mountain kingdom, simple timeless long robes and stone architecture,"
BOL=[("Bir sabah hastalandığın",ERE),("Bin sekiz yüz yetmiş iki yılında İngiliz",VIC),("Oldukça tuhaf bir toplum.",ERE),
("Bir dakika. Makinelerin insanları",VIC),("Evet. Bugün yapay zekâ",None),("Erewhon. Gerçekte bulunmayan",ERE),("İşte bugün bunu araştıracağız.",VIC),
("Bin sekiz yüz otuz beş.","1830s English village period"),("Evet. Babası bir rahip","1850s Victorian English period"),
("Hayır. Bin sekiz yüz elli dokuz",NZ),("Sanayi Devrimi'nin ortasında","1860s industrial English period"),("İngiltere'ye döndükten sonra",VIC),
("Fakat orada yaşayan insanların",ERE),("Anlatıcımız, uzak bir İngiliz",NZ),("Burada karşılaştığı insanların",ERE),
("Butler'ın hicvi, bugünkü",None),("Romanın on birinci bölümünde",ERE),("Kesinlikle. Burada Butler'ın",VIC),("Ya da hastalanan bir insanın",ERE),
("Sosyal psikolog Melvin Lerner",None),("Anlatıcı, Erewhon'da yaşadığı",ERE),("Evet. Butler burada özellikle",VIC),
("Evet. İnsanlara dürüstlükten",None),("Şimdi Erewhon'un eğitim",ERE),("Aristofanes'in Bulutlar","ancient Greek period"),("Z: “Unreason is a part",ERE),
("Evet. Buharlı makineler",VIC),("Evet. Ancak Butler'ın modern",None),("Erewhon halkı böyle düşünmüş.",ERE),("Eğitimde yapay zekâ kullanmak",None),
("Anlatıcının Erewhon'daki hayatına",ERE),("Fakat yolculukları kolay",VIC),("Geçen bölümde Usbek","18th century period"),
("Erewhon'un anlatıcısı da",VIC),("Samuel Butler, on sekiz Haziran","around 1900 late Victorian English period"),
("Şimdi size soruyoruz.",None),("Gelecek bölümde Saltıkov","1860s Russian provincial period"),("Çünkü her şeyin bir hikâyesi",VIC)]
A=[a for a,_ in S]; start={}
last=-1
for a,e in BOL:
    i=A.index(a,last+1); start[i]=e; last=i
# tek görsel istisnaları
TEK={"Makineler Kitabı'nın yazarı, Dünya'nın":None}
# prompt düzeltmeleri (dönem/uyum)
DUZ={"Bir sabah hastalandığın":"a feverish man in simple robes sitting up in bed, looking anxiously at a sealed court summons held by a robed messenger",
"Hastalık suç, suç ise":"a brass scale of justice tipped completely upside down on a stone table, symbolic, warm light",
"Fakat orada yaşayan insanların":"people of a hidden mountain city in simple robes strolling on a stone terrace at golden hour, polite and elegant, distant snowy peaks",
"Kesinlikle. Anlatıcının yanında":"a Victorian pocket watch held up and examined by puzzled robed officials in a stone hall, the bearded foreign traveller standing before them",
"Evet. Ancak uygulanan tedaviler":"a bowl of bread and a jug of water on a bare wooden table in an austere stone room, symbolic",
"Fakat hastalığın gerçek olduğu":"a robed judge calmly pronouncing a verdict from a high stone bench, jury seated, a thin pale defendant listening, solemn",
"Evet. Bir mahkemenin usullere":"a perfectly ordered row of old law books beside a brass scale on a stone desk, symbolic order",
"Erewhon halkı böyle düşünmüş.":"villagers in simple robes ploughing and weaving entirely by hand, an abandoned rusty engine half buried in the grass behind them",
"İngilizcede hiçbir yer anlamına":"a hand turning a small blank signpost backwards at a misty empty crossroads, symbolic of nowhere, blank boards",
"Fakat adaletsizliğin gerçek":"a magnifying glass resting on an aerial model of a small town, symbolic investigation",
"Ya da öğretmeninin bütün":"a student in robes copying word by word while an elderly teacher dictates, stone classroom",
"Bu soruyu on üç Haziran":"printers working at a hand-operated printing press in an 1860s colonial newspaper office in Christchurch, sheets of paper hanging to dry",
"Evet. Bir okulun başarısını":"young graduates in robes lined up in a sunny stone courtyard, one of them looking lost and thoughtful"}
assert not [k for k in list(TEK)+list(DUZ) if k not in A],[k for k in list(TEK)+list(DUZ) if k not in A]
out=[];pos=-1;era=None
for n,(a,p) in enumerate(S):
    j=s.find(a,pos+1)
    if j<0: raise SystemExit('skip '+a)
    pos=j
    if n in start: era=start[n]
    e=TEK.get(a,era)
    p=DUZ.get(a,p)
    p=re.sub(r" ?\((?:fictional)[^)]*\)","",p).replace(" (fictional, not a real person)","").replace(", unreadable","")
    if e==ERE and "the narrator, a young Victorian" in p: p+=", he alone wears Victorian English clothes, everyone else wears robes"
    out.append(p+(E.format(e) if e else "")+ST)
json.dump(out,open('prompts_v2.json','w'),ensure_ascii=False,indent=0)
assert len(out)==len(S)
for i,p in enumerate(out): print(i,'|',A[i][:26],'|',(p.split(', authentic ')[1][:22] if ', authentic ' in p else '-'),'|',re.split(', authentic|, photoreal',p)[0][:105])
