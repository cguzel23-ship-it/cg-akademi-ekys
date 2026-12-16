import json,os
exec(open('shots.py').read().split('if __name__')[0])
W=json.load(open('ed/words.json')); words=W['words']; TOTAL=W['total']
def norm(s): return s.strip('“”‘').strip('".,:!?…;\'’"()').strip('“”‘').lower().replace('i̇','i')
def find0(p,after):
    for i in range(len(words)-len(p)+1):
        if words[i][4]<=after: continue
        if all(norm(words[i+q][3]).startswith(norm(p[q])) for q in range(len(p))): return words[i][4],i
    return None
def find(ph,after=-1,idx=False):
    if ph.startswith('Z: '): ph=ph[3:]
    p=ph.split(); x=find0(p,after)
    if x is None and len(p)>2: x=find0(p[:2],after)
    if x is None: raise Exception('nf '+ph)
    return x if idx else x[0]
st=[];last=-1
for a,_ in S:
    t=find(a,last); st.append(t); last=t
st[0]=0.0; st.append(TOTAL+4)
spans=[]
for i in range(len(S)):
    a,b=st[i],st[i+1]
    if os.path.exists(f'img/img_{i:03d}.jpg'): spans.append([i,a,b])
    elif spans: spans[-1][2]=b
for q in range(len(spans)-1):  # tek sözcüklük repliklerde görsel en az 2,5 sn kalsın
    x,y=spans[q],spans[q+1]
    if x[2]-x[1]<2.5 and y[2]-y[1]>5: x[2]=y[1]=x[1]+2.5
cards=[('ODESSA','İlya İlf 1897 · Yevgeni Petrov 1902',find("Bin sekiz yüz doksan")),
('OTUZ DNEY','Romanın ilk yayını · 1928',find("Roman, bin dokuz yüz yirmi")),
('YENİ EKONOMİ POLİTİKASI','NEP · 1921',find("Bin dokuz yüz yirmi bir")),
('VOROBYANİNOV','Eski soylu, yeni memur',find("Romanın kahramanlarından İppolit Matveyeviç")),
('OSTAP BENDER','Stargorod',find("Evet. Bender genç, kendine")),
('KILIÇ VE SABAN BİRLİĞİ','Hayalî bir gizli örgüt',find("Stargorod'da eski toplumsal düzenin")),
('ELLOÇKA ŞÇUKİNA','22. bölüm · Otuz kelime',find("Bu insanların en unutulmazlarından")),
('SOSYAL KARŞILAŞTIRMA','Leon Festinger · 1954',find("Sosyal psikolog Leon Festinger,")),
('PEDER FYODOR','Yanlış sandalyelerin izinde',find("Şimdi sandalyelerin peşindeki diğer")),
('VASYUKİ','Volga kıyısında bir satranç kasabası',find("Küçük bir kasabanın satranç")),
('MEÇNİKOV','36. bölüm · Tiyatro elektrikçisi',find("Romanın otuz altıncı bölümünde,")),
('BATIK MALİYET','Arkes ve Blumer · 1985',find("Burada psikologlar Hal Arkes")),
('SON SANDALYE','40. bölüm · Demir yolu çalışanlarının kulübü',find("Evet. Son sandalyenin Moskova'da"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
K="İlya İlf ve Yevgeni Petrov · On İki Sandalye (1928) · "
bey=[quote("Lyod tronulsya, gospoda",'üyeleri',"“Lyod tronulsya, gospoda prisyajnıye zasedateli!”\\NBuzlar çözülmeye başladı, sayın jüri üyeleri!",K+"6. bölüm"),
     quote("Zagranitsa nam pomojet.",'edecek',"“Zagranitsa nam pomojet.”\\NYabancı ülkeler bize yardım edecek.",K+"14. bölüm"),
     quote("Elloçka Şçukina legko i",'ediyordu',"“Elloçka Şçukina legko i svobodno obhodilas tritsatyu.”\\NElloçka Şçukina, otuz kelimeyle rahatça ve özgürce idare ediyordu.",K+"22. bölüm"),
     quote("Utrom dengi, veçerom stulya.",'sandalyeler',"“Utrom dengi, veçerom stulya.”\\NSabah para, akşam sandalyeler.",K+"36. bölüm"),
     quote("Klub na nih postroili,",'delikanlı',"“Klub na nih postroili, soldatik!”\\NKulübü onlarla inşa ettiler, delikanlı!",K+"40. bölüm")]
c=[x[2] for x in cards]
music=[('h',0),('m1',c[0]),('m0',c[1]),('m2',c[2]),('m0',c[3]),('m1',c[4]),('m0',c[5]),('m2',c[6]),('m1',c[7]),('m0',c[8]),('m2',c[9]),('h',c[10]),('m0',c[11]),('h',c[12])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=min(find("Bugün İlya İlf ve"),c[0]-8.3),ttext="İLF VE PETROV\\NON İKİ SANDALYE",total=TOTAL,anim={},jen=c[0]-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(x) for x in c],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
