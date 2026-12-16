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
cards=[('PARİS · 16 NİSAN 1844','Anatole France doğuyor',find("On altı Nisan, bin")),
('ÖN SÖZ','Penguenlerin tarihçisi',find("Penguenler Adası, bir ön söz")),
('AZİZ MAEL','1. kitap · Taş tekne',find("Romanın birinci kitabında Aziz")),
('CENNETTE TOPLANTI','1. kitap · 6–8. bölümler',find("İşte birinci kitabın altıncı")),
('İLK TARLALAR','2. kitap · 3. bölüm',find("İkinci kitabın üçüncü bölümünde")),
('ALKA EJDERHASI','2. kitap · Kraken ile Orberose',find("İkinci kitapta Kraken adında")),
('SEKSEN BİN BALYA SAMAN','6. kitap · Pyrot davası',find("Altıncı kitapta anlatılan Seksen")),
('DREYFUS OLAYI','1894–1906',find("Evet. Bin sekiz yüz doksan dört")),
('COLOMBAN','Duvardaki afiş',find("Mahkûmiyetin ardından bir gün")),
('GRUP BASKISI','Solomon Asch · 1951',find("Evet. Bu noktada psikolog")),
('14.626.312 DOSYA','Yargıç Chaussepied',find("Panther bu öğüdü dinlemiyor.")),
('GELECEK ZAMANLAR','8. kitap · Bitmeyen Tarih',find("Şimdi romanın en karamsar")),
('12 EKİM 1924',"Anatole France'a veda",find("Anatole France, on iki Ekim"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
K="Anatole France · Penguenler Adası (1908) · "
bey=[quote("Il est extrêmement",'zordur',"“Il est extrêmement difficile d'écrire l'histoire.”\\NTarih yazmak son derece zordur.",K+"Ön söz"),
     quote("La propriété a",'güçtür',"“La propriété a pour unique\\Net glorieuse origine la force.”\\NMülkiyetin tek ve şanlı kökeni güçtür.",K+"2. kitap, 3. bölüm"),
     quote("Il n'est pas",'yoktur',"“Il n'est pas pire métier\\Nque de faire le dragon.”\\NEjderhalık yapmaktan daha kötü bir meslek yoktur.",K+"2. kitap, 11. bölüm"),
     quote("C'est certain; il",'kalıyor',"“C'est certain; il ne reste plus qu'à le prouver.”\\NBu kesin; geriye yalnızca bunu kanıtlamak kalıyor.",K+"6. kitap, 1. bölüm"),
     quote("On ne trouvait",'bulunmuyordu',"“On ne trouvait jamais les maisons assez hautes.”\\NEvler hiçbir zaman yeterince yüksek bulunmuyordu.",K+"8. kitap")]
c=[x[2] for x in cards]
music=[('h',0),('m1',c[0]),('m0',c[1]),('m2',c[2]),('m0',c[3]),('m1',c[4]),('m0',c[5]),('m2',c[6]),('m1',c[7]),('m0',c[8]),('m2',c[9]),('h',c[10]),('m0',c[11]),('h',c[12])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=min(find("İşte bugün Anatole France'ın"),c[0]-8.3),ttext="ANATOLE FRANCE\\NPENGUENLER ADASI",total=TOTAL,anim={},jen=c[0]-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(x) for x in c],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
