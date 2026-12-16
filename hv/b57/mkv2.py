import json,re
exec(open('shots.py').read().split('if __name__')[0])
s=open('Hiciv30_Hasek_senaryo.md').read().split('## Başlık')[0]
E=", authentic {} setting and clothing, lit only by daylight, oil lamps or candles, no modern objects, no electric lights, no cars, nobody in modern clothes"
SIX=", authentic 1960s American university setting and clothing, no computers, no screens, no modern objects"
DEF="1914 Austro-Hungarian Bohemian"
# çapa → dönem (None = simgesel/dönemsiz)
DON={"Herkesin akıllı":None,"Otuz Nisan, bin":"1880s Prague","Evet. Babası öğretmen":"1880s Prague","Sonradan bürokrasiyi":"1900s Prague","Uzun süre düzenli":"1900s Central European",
"Evet. Ruslara esir":"1915 Russian","Bu yıllarda gazetecilik":"1919 Russian","Evet. Aynı yıl Lipnice":"1921 Czech small town","Hayır. Üç Ocak":"1923 Czech small town","Evet. Şvayk'ın bütün maceralarının":"1923 Czech small town",
"Antik Yunan":"ancient Greek, 4th century BC","Anlatıcı, Şvayk'ın bu":"17th century Italian","Evet. Böylece karşımıza kendi":None,"Bu davranışı bir":None,
"Otoriteyle kişisel":SIX,"Evet. Araştırmada birçok":SIX,"Araştırmanın üzerinde":SIX,"Evet. Milgram'ın":SIX,"Kesinlikle. Ancak yanlış":None,"Dördüncü kısımda bu":"1923 Czech small town",
"Belki de Şvayk'ın":None,"Güzel bir yorum.":None,"Bir belgenin resmî":None,"Şimdi size soruyoruz.":None,"Gelecek bölümde Mihail":"1920s Moscow"}
DUZ={"Aynen öyle. Bir insan":SV+", standing calmly in the middle of a Prague street between a cheering crowd on his left and a frowning military doctor on his right",
"Antik Yunan":"ancient Greek soldiers in bronze helmets and cloaks marching in a long column through a mountain pass, epic",
"Romanın ikinci kısmının":"interior of a crowded steam train compartment with soldiers and civilians, steam outside the window",
"Hašek burada insanların":"a large human shadow with its hand cupped to its ear on a tavern wall above chatting people, symbolic",
"Evet. Aynı yıl Lipnice":"a small hilltop Czech town with a ruined castle and a country inn, autumn",
"Evet. Milgram'ın":"an old worn novel and a research notebook side by side on a wooden desk",
"Kesinlikle. Ancak yanlış":"ordinary people standing together calmly on the stone steps of a courthouse, morning light",
"Şimdi size soruyoruz.":"people of different ages in a lively discussion around a table in a cosy cafe"}
A=[a for a,_ in S]
def ix(p):
    r=[i for i,a in enumerate(A) if a.startswith(p) or p.startswith(a)]
    if len(r)!=1: raise SystemExit(f'anchor {p}: {r}')
    return r[0]
D={ix(k):v for k,v in DUZ.items()}; ERA={ix(k):v for k,v in DON.items()}
out=[];pos=-1
for n,(a,p) in enumerate(S):
    j=s.find(a,pos+1)
    if j<0: raise SystemExit('skip '+a)
    pos=j; p=D.get(n,p); era=ERA.get(n,DEF)
    p=p.replace("fictional ","")
    if n not in (0,1,2): p=re.sub(r",? (early 20th century|old) office$","",p)
    out.append(p+((SIX if era==SIX else E.format(era)) if era else "")+ST)
json.dump(out,open('prompts_v2.json','w'),ensure_ascii=False,indent=0)
assert len(out)==len(S)
for i,p in enumerate(out): print(i,'|',A[i][:24],'|',(p.split(', authentic ')[1][:22] if ', authentic ' in p else '-'),'|',re.split(', authentic|, photoreal',p)[0][:110])
