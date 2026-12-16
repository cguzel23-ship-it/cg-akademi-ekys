import json,os
exec(open('shots.py').read())
W=json.load(open('ed/words.json')); words=W['words']; TOTAL=W['total']
def norm(s): return s.strip('“”‘').strip('".,:!?…;\'’"()').strip('“”‘').lower().replace('i̇','i')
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
st=[];last=-1
for a,_ in S:
    t=find(a,last); st.append(t); last=t
st[0]=0.0; st.append(TOTAL+4)
spans=[]
for i in range(len(S)):
    a,b=st[i],st[i+1]
    if os.path.exists(f'img/img_{i:03d}.jpg'): spans.append([i,a,b])
    elif spans: spans[-1][2]=b
cards=[('ALCALÁ · 1547','Bir yazar doğuyor',find("Bin beş yüz kırk yedi.")),
('İNEBAHTI · 1571','Savaş ve esaret yılları',find("Evet. İtalya'ya gittikten sonra")),
('MADRİD · 1605','Birinci cilt yayımlanıyor',find("Evet. Bildiğimiz kesin bilgi,")),
('LA MANCHA','Adını hatırlamak istemediğim bir yer',find("Evet. Şimdi romanın birinci")),
('HAN MI, ŞATO MU?','İlk yolculuk',find("Don Kişot ilk yolculuğuna tek")),
('SANCHO PANZA','Yol arkadaşı',find("Fakat Don Kişot yeniden yola")),
('YEL DEĞİRMENLERİ','Devler ve büyücüler',find("Şimdi birinci cildin sekizinci")),
('BİLİŞSEL ÇELİŞKİ','Leon Festinger · 1957',find("Amerikalı sosyal psikolog Leon")),
('İKİNCİ CİLT · 1615','Kendi kitabını öğrenen kahraman',find("Özellikle ikinci ciltte bu")),
('DÜK VE DÜŞES','Asıl gülünç olan kim?',find("İkinci cildin otuzuncu bölümünden")),
('BARATARIA','Vali Sancho',find("Dük ve düşesin hazırladığı")),
('BARCELONA','Beyaz Ay Şövalyesi',find("İkinci cildin altmış dördüncü")),
('SON BÖLÜM','Alonso Quijano',find("İkinci cildin yetmiş dördüncü")),
('HÜKÜM','Hayal ve gerçek',find("Önce karşımızdakinin gerçekten ne"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
bey=[quote("En un lugar de",'corredor','“En un lugar de la Mancha,\\Nde cuyo nombre no quiero acordarme…”',"Cervantes · Don Kişot (I. cilt, 1. bölüm)"),
     quote("No son gigantes, sino",'değirmenleri','“No son gigantes, sino molinos de viento.”\\NOnlar dev değil, yel değirmenleri.',"Cervantes · Don Kişot (I. cilt, 8. bölüm)"),
     quote("Desnudo nací, desnudo me",'kazandım','“Desnudo nací, desnudo me hallo: ni pierdo ni gano.”\\NÇıplak doğdum, şimdi de çıplağım; ne kaybettim ne kazandım.',"Cervantes · Don Kişot (II. cilt, 53. bölüm)"),
     quote("Yo fui loco, y",'başımda','“Yo fui loco, y ya soy cuerdo.”\\NBen aklımı yitirmiştim, şimdi ise aklım başımda.',"Cervantes · Don Kişot (II. cilt, 74. bölüm)")]
music=[('h',0),('m1',cards[0][2]),('m0',cards[2][2]),('m2',cards[4][2]),('m0',cards[5][2]),('m1',cards[7][2]),('m2',cards[8][2]),('m0',cards[10][2]),('m1',cards[11][2]),('h',cards[12][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("İşte Miguel de Cervantes'in"),ttext="CERVANTES\\NDON KİŞOT",total=TOTAL,anim={},jen=find("Bin beş yüz kırk yedi.")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(c[2]) for c in cards],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
