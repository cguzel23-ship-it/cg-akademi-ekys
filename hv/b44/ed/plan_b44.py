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
cards=[('İSTANBUL · 1867','Bir şair doğuyor',find("Yirmi dört Aralık, bin sekiz")),
('MEKTEB-İ SULTÂNÎ','Galatasaray yılları',find("Mekteb-i Sultânî'ye, bugünkü Galatasaray")),
('SERVET-İ FÜNÛN · 1896','Yeni edebiyat',find("Bin sekiz yüz doksan altıda Fikret'in")),
('MECLİS · 1877','İlk parlamento',find("On dokuz Mart bin sekiz yüz yetmiş yedide")),
('13 ŞUBAT 1878','Meclis tatil ediliyor',find("Sultan İkinci Abdülhamid, on üç Şubat")),
('TANİN · 1908','Umut ve gazete',find("Bir Ağustos, bin dokuz yüz sekiz.")),
('31 MART · 1909','Kriz',find("Bin dokuz yüz dokuz yılında, Rumî")),
('18 OCAK 1912','Meclis feshediliyor',find("On sekiz Ocak bin dokuz yüz on ikide")),
('GÜÇ VE YOZLAŞMA','David Kipnis · 1972',find("Amerikalı sosyal psikolog David Kipnis")),
('AŞİYAN','Rumelihisarı’ndaki yuva',find("Fikret hayatının önemli bir bölümünü")),
('19 AĞUSTOS 1915','Veda',find("On dokuz Ağustos, bin dokuz yüz on beş.")),
('HÜKÜM','İlkeler ve kişiler',find("İlkelerini kişilere göre değiştirme."))]
def quote(start,last,txt):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,"Tevfik Fikret · Doksan Beşe Doğru (1912)"]
bey=[quote("Bir devr-i şeâmet: Yine","yeminler","“Bir devr-i şeâmet: Yine çiğnendi yeminler”"),
     quote("Kânun diye, kânun diye,","tepelendi","“Kânun diye, kânun diye, kânun tepelendi”"),
     quote("Millet yaşamaz, Meclisi","olurken","“Millet yaşamaz, Meclisi müstahkar olurken”")]
music=[('h',0),('m1',cards[0][2]),('m2',cards[3][2]),('m0',cards[5][2]),('m1',cards[8][2]),('m2',cards[9][2]),('h',cards[11][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Evet. Doksan Beşe Doğru, yalnızca"),ttext="TEVFİK FİKRET\\NDOKSAN BEŞE DOĞRU",total=TOTAL,anim={},jen=find("Bugün Tevfik Fikret'in hayatından")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(c[2]) for c in cards],[round(b[0]) for b in bey],P['title'],P['jen'])
