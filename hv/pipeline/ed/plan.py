import json,os
exec(open('shots.py').read())
W=json.load(open('ed/words.json')); words=W['words']; TOTAL=W['total']
def norm(s): return s.strip('".,:!?…;\'’"()').lower().replace('i̇','i')
def find0(p,after):
    for i in range(len(words)-len(p)+1):
        if words[i][4]<=after: continue
        if all(norm(words[i+q][3]).startswith(norm(p[q])) for q in range(len(p))): return words[i][4],i
    return None
def find(ph,after=-1,idx=False):
    p=ph.split(); x=find0(p,after)
    if x is None and len(p)>2: x=find0(p[:2],after)
    if x is None: raise Exception('nf '+ph)
    return x if idx else x[0]
# shot start times
st=[];last=-1
for a,_ in S:
    t=find(a,last); st.append(t); last=t
st[0]=0.0; st.append(TOTAL+4)
spans=[]
for i in range(len(S)):
    a,b=st[i],st[i+1]
    if os.path.exists(f'img/img_{i:03d}.jpg'): spans.append([i,a,b])
    elif spans: spans[-1][2]=b
cards=[('İSTANBUL · 1867',"Mehmed Tevfik'ten Fikret'e",find("Yirmi dört Aralık")),
('SİS · 1902','Boğulan bir şehir',find("Bin dokuz yüz iki yılının")),
('MEŞRUTİYET · 1908','Umut ve ayrılık',find("Peki bin dokuz yüz sekizde")),
('1912','Sopalı seçimler',find("Şimdi bin dokuz yüz on iki")),
('HÂN-I YAĞMA','Yağma sofrası',find("Hân-ı Yağma tam olarak")),
('AHLAKİ UZAKLAŞMA','Bandura · 1999',find("İnsan kendi davranışının haksızlık")),
('YOLSUZLUĞUN NORMALLEŞMESİ','Ashforth ve Anand · 2003',find("Peki bu tür davranışlar")),
('AŞİYAN','Boğaz’a bakan yuva',find("Fikret bu kadar sert")),
('HÜKÜM','İktidar mı değiştirir?',find("Başta sorduğun soruya"))]
BENT=[("Yiyin efendiler yiyin, bu","kadar","Nakarat",["Yiyin efendiler yiyin, bu hân-ı iştihâ sizin;","Doyunca, tıksırınca, çatlayıncaya kadar yiyin!"]),
("Bu sofracık, efendiler,","hapır...","1. bent",["Bu sofracık, efendiler, ki iltikâma muntazır,","Huzurunuzda titriyor; şu milletin hayatıdır;","Şu milletin ki muztarip, şu milletin ki muhtazır!","Fakat sakın çekinmeyin, yiyin, yutun hapır hapır..."]),
("Yiyin efendiler yiyin, bu","kadar","Nakarat",["Yiyin efendiler yiyin, bu hân-ı iştihâ sizin;","Doyunca, tıksırınca, çatlayıncaya kadar yiyin!"]),
("Efendiler pek açsınız,","bir...","2. bent",["Efendiler pek açsınız, bu çehrenizde bellidir;","Yiyin, yemezseniz bugün, yarın kalır mı kim bilir?","Şu nâdi-i niam, bakın, kudûmunuzla müftehir!","Bu hakkıdır gazânızın, evet, o hak da elde bir..."]),
("Bütün bu nazlı beylerin","kolay...","3. bent",["Bütün bu nazlı beylerin ne varsa ortalıkta, say:","Haseb, neseb, şeref, oyun, düğün, konak, saray,","Bütün sizin, efendiler, konak, saray, gelin, alay;","Bütün sizin, bütün sizin, hazır hazır, kolay kolay..."]),
("Büyüklüğün biraz ağır","lokmalar...","4. bent",["Büyüklüğün biraz ağır da olsa hazmı, yok zarar;","Gurûr-ı ihtişâmı var, sürûr-ı intikâmı var.","Bu sofra iltifâtınızdan işte âb u tâb umar;","Sizin şu baş, beyin, ciğer, bütün şu kanlı lokmalar..."]),
("Verir zavallı memleket,","helâlini...","5. bent",["Verir zavallı memleket, verir ne varsa: malını,","Vücudunu, hayatını, ümidini, hayâlini,","Bütün ferâğ-ı hâlini, olanca şevk-i bâlini;","Hemen yutun, düşünmeyin; haramını, helâlini..."]),
("Bu harmanın gelir sonu,","çanak...","6. bent",["Bu harmanın gelir sonu, kapıştırın giderayak!","Yarın bakarsınız söner bugün çıtırdayan ocak!","Bugünkü mideler kavî, bugünkü çorbalar sıcak;","Atıştırın, tıkıştırın, kapış kapış, çanak çanak..."])]
bey=[];last=-1
for a,e,src,lines in BENT:
    t0,i0=find(a,last,idx=True)
    j=i0
    while j<i0+60 and not norm(words[j][3]).startswith(norm(e)): j+=1
    if j>=i0+60: j=i0+len(' '.join(lines).split())-1
    t1=max(words[j][4]+1.0,t0+5.0)
    bey.append([t0-0.2,t1,'\\N'.join(lines),src]); last=t0
music=[('h',0),('m1',cards[0][2]),('m2',cards[2][2]),('m0',cards[4][2]),('m1',cards[6][2]),('m2',cards[7][2]),('h',cards[8][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Bugün Türk edebiyatının en sert"),ttext="TEVFİK FİKRET · HÂN-I YAĞMA",total=TOTAL,anim={},jen=find("Yirmi dört Aralık")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',len(bey),'beyit',[round(b[1]-b[0],1) for b in bey])
