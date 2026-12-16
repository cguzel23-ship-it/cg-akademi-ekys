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
cards=[('KİEV · 15 MAYIS 1891','Mihail Bulgakov doğuyor',find("On beş Mayıs, bin")),
('EL KONULAN ESER','Yazılışı 1925 · Sovyetler Birliği\'nde yayını 1987',find("Bulgakov bu eseri bin")),
('ŞARİK','Moskova · Aralık 1924',find("Şimdi Moskova'nın soğuk bir")),
('PROFESÖR PREOBRAJENSKİ','Bir parça sucuk',find("Şarik'in karşısına iyi giyimli,")),
('EV KOMİTESİ','Şvonder kapıda',find("Bir gün ev komitesinin")),
('KAFALARDAKİ ÇÖKÜNTÜ','3. bölüm',find("Üçüncü bölümde Preobrajenski, ülkedeki")),
('DENEY','5. bölüm · Bormental\'in kayıtları',find("Bormental'in tuttuğu tıbbi kayıtlar")),
('POLİGRAF POLİGRAFOVİÇ','Şarik\'in yeni adı',find("Poligraf Poligrafoviç Şarikov. Takvimden")),
('HER ŞEYİ PAYLAŞTIRMAK','7. bölüm · Engels ile Kautsky',find("Yedinci bölümde profesör, Şarikov'un")),
('GÖZLEM YOLUYLA ÖĞRENME','Bandura, Ross ve Ross · 1961',find("Bu noktada modern psikolojinin")),
('YENİ GÖREV','9. bölüm',find("Evet. Fakat Şarikov geri")),
('İHBAR','Profesöre karşı',find("Fakat aralarındaki anlaşmazlık daha")),
('SON SÖZ','Şarik geri dönüyor',find("Şarikov'un ortadan kaybolmasının ardından"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
K="Mihail Bulgakov · Köpek Kalbi (1925) · "
bey=[quote("Razruha ne v",'kafalardadır',"“Razruha ne v klozetah, a v golovah.”\\NÇöküntü tuvaletlerde değil, kafalardadır.",K+"3. bölüm"),
     quote("Razve ya prosil",'istedim',"“Razve ya prosil mne operatsiyu delat?”\\NBen ameliyat yapılmasını mı istedim?",K+"6. bölüm"),
     quote("Vzyat vsyo, da",'paylaştırmak',"“Vzyat vsyo, da i podelit.”\\NHer şeyi alıp paylaştırmak.",K+"7. bölüm"),
     quote("Na doljnost postupil.",'atandım',"“Na doljnost postupil.”\\NBir göreve atandım.",K+"9. bölüm"),
     quote("Eto yeşçyo ne",'gelmez',"“Eto yeşçyo ne znaçit bıt çelovekom.”\\NBu, henüz insan olmak anlamına gelmez.",K+"Son söz")]
c=[x[2] for x in cards]
music=[('h',0),('m1',c[0]),('m0',c[1]),('m2',c[2]),('m0',c[3]),('m1',c[4]),('m0',c[5]),('m2',c[6]),('m1',c[7]),('m0',c[8]),('m2',c[9]),('h',c[10]),('m0',c[11]),('h',c[12])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=min(find("İşte bugün Mihail Bulgakov'un"),c[0]-8.3),ttext="MİHAİL BULGAKOV\\NKÖPEK KALBİ",total=TOTAL,anim={},jen=c[0]-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(x) for x in c],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
