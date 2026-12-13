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
cards=[('İSTANBUL · 1864','Bir yazar doğuyor',find("On yedi Ağustos, bin sekiz")),
('TERCÜMÂN-I HAKÎKAT','1887 · İlk roman: Şık',find("Gençlik yıllarında. İlk önemli")),
('TEFRİKA','Gazetede roman',find("Bin dokuz yüz sekizden sonra")),
('EDMOND HALLEY · 1705','Bir öngörü',find("İngiliz astronom Edmond Halley")),
('İSTANBUL · 1910','Gazeteler ve söylentiler',find("İstanbul'da gazeteler kuyruklu")),
('MAHALLE','Romanın kadınları',find("Roman, İstanbul'un bir kenar")),
('İRFAN GALİP','Bilgili ama kibirli',find("İrfan Galip. Aynı mahallede")),
('KONFERANS','Korkunun dersi',find("Konferansta İrfan, evren")),
('KONTROL VE ÖRÜNTÜ','Whitson & Galinsky · 2008',find("Bin dokuz yüz on yılındaki İstanbul'u")),
('MEKTUP','Kimliği gizli bir kadın',find("İrfan'ın konferanslarından sonra")),
('HEYBELİADA · 1944','Son yıllar',find("Yazar, hayatının son dönemini")),
('HÜKÜM','Bilgi ve bilgelik',find("Duyduğun her habere hemen"))]
bey=[]
music=[('h',0),('m1',cards[0][2]),('m2',cards[3][2]),('m0',cards[5][2]),('m1',cards[7][2]),('m2',cards[9][2]),('h',cards[11][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Bugün Kuyruklu Yıldız Altında"),ttext="HÜSEYİN RAHMİ\\NKUYRUKLU YILDIZ ALTINDA BİR İZDİVAÇ",total=TOTAL,anim={},jen=find("On yedi Ağustos, bin sekiz")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(c[2]) for c in cards])
