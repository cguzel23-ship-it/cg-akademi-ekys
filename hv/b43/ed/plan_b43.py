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
cards=[('KANDİLLİ · 1829','Bir şair doğuyor',find("Bin sekiz yüz yirmi dokuz. İstanbul'un")),
('MÂBEYN · 1856','Sarayda kâtip',find("Bin sekiz yüz elli altıda Sadrazam")),
('ÂLİ PAŞA','Bir rekabetin başlangıcı',find("Başlangıçta padişahın takdirini")),
('YENİ OSMANLILAR','Meşrutiyet arayışı',find("Bu tartışmaların önemli aktörlerinden")),
('PARİS · 1867','Gizli yolculuk',find("Bin sekiz yüz altmış yedide Ziya")),
('HÜRRİYET · 1869','Londra’da bir gazete',find("Hürriyet'in on bir Ekim")),
('HAMPTON COURT','Rüya başlıyor',find("Şimdi Londra'da başlayan o")),
('MÜHÜR','Rollerin değişmesi',find("Rüyadaki padişah Ziya Paşa'ya")),
('GÜÇ VE DAVRANIŞ','Keltner, Gruenfeld & Anderson · 2003',find("Amerikalı psikologlar Dacher Keltner")),
('UYANIŞ','Yine Londra',find("Birkaç dakika önce bütün")),
('İSTANBUL · 1871','Dönüş',find("Âli Paşa, yedi Eylül")),
('HÜKÜM','Adalet ve intikam',find("Yetki sahibi olduğunda eleştiriye"))]
t0,i0=find("Millet meclisi Zât-ı Şâhânenizin",idx=True)
i1=next(i for i in range(i0,len(words)) if norm(words[i][3])=='etmez')
bey=[[t0,words[i1][4]+1.6,"“Millet meclisi Zât-ı Şâhânenizin meşrû olan istiklâlinizi kat'iyyen ihlâl etmez.”","Ziya Paşa · Rüyâ (1869)"]]
music=[('h',0),('m1',cards[0][2]),('m2',cards[3][2]),('m0',cards[6][2]),('m1',cards[8][2]),('m2',cards[9][2]),('h',cards[11][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Tam olarak. Ziya Paşa'nın Rüyâ"),ttext="ZİYA PAŞA\\NRÜYÂ",total=TOTAL,anim={},jen=find("Bin sekiz yüz yirmi dokuz. İstanbul'un")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(c[2]) for c in cards])
