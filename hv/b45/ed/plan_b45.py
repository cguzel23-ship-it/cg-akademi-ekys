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
cards=[('PARİS · 1622','Bir oyuncu doğuyor',find("Bin altı yüz yirmi iki. Paris.")),
('ILLUSTRE THÉÂTRE · 1643','İlk topluluk',find("Bin altı yüz kırk üç yılında oyuncu")),
('1645','Borç ve hapis',find("Bin altı yüz kırk beşte borçları")),
('TAŞRA YILLARI','Fransa yollarında',find("Paris dışında farklı şehirlerde")),
('LOUVRE · 1658','Kralın huzurunda',find("Bin altı yüz elli sekiz yılında Molière")),
('PALAIS-ROYAL · 1668','Cimri sahnede',find("Cimri ise dokuz Eylül bin")),
('PLAUTUS','Aulularia',find("Antik Roma'nın önemli komedi yazarlarından")),
('HARPAGON’UN EVİ','Birinci perde',find("Oyunun birinci perdesinde Harpagon'un kızı")),
('TIGHTWADS & SPENDTHRIFTS','Rick, Cryder & Loewenstein · 2008',find("Scott Rick, Cynthia Cryder ve George")),
('BEKLENTİ KURAMI','Kahneman & Tversky · 1979',find("Daniel Kahneman ve Amos Tversky,")),
('PARİS · 1673','Son perde',find("Molière, on yedi Şubat bin altı")),
('HÜKÜM','Para ve hayat',find("Geleceğin için para biriktir ama"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
bey=[quote('"Sans dot." Yani','çeyizsiz','“Sans dot.” — Çeyizsiz.',"Molière · Cimri (I, 5)"),
     quote('"Au voleur, au voleur,','cani','“Au voleur, au voleur, à l’assassin, au meurtrier!”',"Molière · Cimri (IV, 7)"),
     quote('"Sans toi, il','değil','“Sans toi, il m’est impossible de vivre.”',"Molière · Cimri (IV, 7)")]
music=[('h',0),('m1',cards[0][2]),('m2',cards[4][2]),('m0',cards[7][2]),('m1',cards[8][2]),('m2',cards[10][2]),('h',cards[11][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Bugün dünya tiyatrosunun en ünlü"),ttext="MOLIÈRE\\NCİMRİ",total=TOTAL,anim={},jen=find("Bin altı yüz yirmi iki. Paris.")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(c[2]) for c in cards],[round(b[0]) for b in bey],P['title'],P['jen'])
