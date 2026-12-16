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
cards=[('CHINON','François Rabelais dünyaya geliyor · 1483 ya da 1494',find("On beşinci yüzyılın sonlarında")),
('MONTPELLIER','Tıp öğrenimi · 1530',find("Farklı şehirlerde bulunuyor, üniversite")),
('PANTAGRUEL','Lyon · 1532 · Takma ad: Alcofribas Nasier',find("Bin beş yüz otuz iki yılında")),
('BİR DEVİN EĞİTİMİ','Gargantua ve ilk öğretmenleri',find("Şimdi Gargantua'nın çocukluk yıllarına")),
('PONOCRATES','Yeni öğretmen, yeni yöntem',find("Evet. Gargantua'nın babası da")),
('BABADAN OĞULA MEKTUP','Pantagruel · 8. bölüm',find("Rabelais'nin eğitim hakkındaki düşüncelerini daha")),
('NOTRE-DAME ÇANLARI','Janotus de Bragmardo\'nun nutku',find("Gargantua'da bunun çok komik")),
('ÇÖREK SAVAŞI','Picrochole ile Grandgousier',find("Şimdi eğitim meselesinden uzaklaşıp")),
('THÉLÈME','Tek kurallı manastır',find("Savaşın sona ermesinin ardından")),
('PANURGE','Üçüncü Kitap · 1546',find("Şimdi Gargantua'yı bir kenara")),
('GÜDÜLENMİŞ AKIL YÜRÜTME','Ziva Kunda · 1990',find("Sosyal psikolog Ziva Kunda,")),
('ZARLA ADALET','Yargıç Bridoye · Üçüncü Kitap, 39. bölüm',find("Panurge'ün danışma turu sırasında")),
('KUTSAL ŞİŞE','Dördüncü ve Beşinci Kitap',find("Panurge bütün danışmalarına rağmen"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
K="François Rabelais · "
bey=[quote("science sans conscience n'est",'değildir',"“science sans conscience n'est que ruyne de l'ame.”\\NVicdansız bilim, ruhun yıkımından başka bir şey değildir.",K+"Pantagruel (1532) · 8. bölüm"),
     quote("car il me desplaist",'gelmiyor',"“car il me desplaist par trop de lever guerre.”\\NÇünkü savaş açmak bana hiç mi hiç hoş gelmiyor.",K+"Gargantua · 32. bölüm"),
     quote("Fay ce que vouldras.",'yap',"“Fay ce que vouldras.”\\NDilediğini yap.",K+"Gargantua · 57. bölüm"),
     quote("Point doncques ne vous",'evlenmeyin',"“Point doncques ne vous mariez.”\\NÖyleyse hiç evlenmeyin.",K+"Üçüncü Kitap (1546) · 9. bölüm"),
     quote("Les dez des iugements,",'zarları',"“Les dez des iugements, Alea iudiciorum.”\\NHükümlerin zarları.",K+"Üçüncü Kitap (1546) · 39. bölüm")]
c=[x[2] for x in cards]
music=[('h',0),('m1',c[0]),('m0',c[1]),('m2',c[2]),('m0',c[3]),('m1',c[4]),('m0',c[5]),('m2',c[6]),('m1',c[7]),('m0',c[8]),('m2',c[9]),('h',c[10]),('m0',c[11]),('h',c[12])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=min(find("Evet. François Rabelais'nin Gargantua"),c[0]-8.3),ttext="FRANÇOIS RABELAIS\\NGARGANTUA VE PANTAGRUEL",total=TOTAL,anim={},jen=c[0]-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(x) for x in c],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
