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
cards=[('FLORIDA, MISSOURI · 1835','Samuel Clemens doğuyor',find("Otuz Kasım, bin sekiz")),
('İFLAS VE DÜNYA TURU','1894 – 1898',find("Bin sekiz yüz doksanlı yılların")),
('EN DÜRÜST KASABA','Hadleyburg’un ünü',find("Hikâye şu cümleyle başlıyor")),
('ALTIN ÇUVALI','Edward ve Mary Richards',find("Altı ay sonra, bir akşam")),
('SÖYLENMEYEN GERÇEK','Rahip Burgess’in sırrı',find("Hikâyede Richards çiftinin geçmişine")),
('ON DOKUZ AİLE','Aynı hayal, aynı mektup',find("Günler geçiyor. Hadleyburg bütün")),
('AHLAKİ İKİYÜZLÜLÜK','Batson ve arkadaşları · 1997',find("Bu noktada modern psikolojide")),
('BÜYÜK TOPLANTI','Zarflar açılıyor',find("Şimdi büyük toplantının yapılacağı")),
('YALDIZLI KURŞUN','Tuzak ortaya çıkıyor',find("Burgess, yabancının çuvalda bıraktığı")),
('38.500 DOLAR','Ödül mü, yük mü?',find("Çuval açık artırmaya çıkarılıyor.")),
('YENİ SLOGAN','Bir kelime eksiliyor',find("Kasaba, eyalet meclisinden adını")),
('KİMSE GÖRMEZKEN','İlkelerine sadık kal',find("Dürüstlüğünü geçmişte yaptığın doğru"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
K="Mark Twain · Hadleyburg’u Yozlaştıran Adam (1899)"
bey=[quote("It was many years",'kasabasıydı','“It was many years ago. Hadleyburg was the most honest\\Nand upright town in all the region round about.”\\NYıllar önceydi. Hadleyburg, çevredeki bütün bölgenin\\Nen dürüst ve en doğru kasabasıydı.',K+" · I"),
     quote("I will corrupt the",'yozlaştıracağım','“I will corrupt the town.”\\NKasabayı yozlaştıracağım.',K+" · I"),
     quote("You are far from",'düzelt','“You are far from being a bad man: go, and reform.”\\NSen kötü bir insan olmaktan çok uzaksın. Git ve kendini düzelt.',K+" · II"),
     quote("Friends, they are only",'ibaret','“Friends, they are only gilded disks of lead!”\\NDostlar, bunlar yalnızca yaldızlı kurşun disklerden ibaret!',K+" · III"),
     quote("I signed a lie",'attım','“I signed a lie.”\\NBir yalanın altına imzamı attım.',K+" · IV")]
music=[('h',0),('m1',cards[0][2]),('m0',cards[2][2]),('m2',cards[3][2]),('m0',cards[4][2]),('m1',cards[5][2]),('m0',cards[6][2]),('m2',cards[7][2]),('m1',cards[9][2]),('m0',cards[10][2]),('h',cards[11][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Bugün Mark Twain'in Hadleyburg'u"),ttext="MARK TWAIN\\NHADLEYBURG’U\\NYOZLAŞTIRAN ADAM",total=TOTAL,anim={},jen=find("Otuz Kasım, bin sekiz")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(c[2]) for c in cards],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
