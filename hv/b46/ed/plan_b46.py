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
cards=[('PARİS · 1694','Bir yazar doğuyor',find("Yirmi bir Kasım, bin altı")),
('BASTILLE · 1717','Hicvin bedeli',find("Voltaire de bu konuda istisna")),
('İNGİLTERE · 1726','Locke, Newton ve yeni bir bakış',find("Bin yedi yüz yirmi altıda")),
('LİZBON · 1755','Büyük deprem',find("Bir Kasım, bin yedi yüz")),
('LEIBNIZ','Mümkün dünyaların en iyisi',find("Tartışmanın önemli isimlerinden")),
('VESTFALYA','Pangloss ve öğrencisi',find("Romanın birinci bölümü Vestfalya'da,")),
('SAVAŞ','Üniformaların arkasındaki acı',find("Üçüncü bölümde savaş başlıyor.")),
('ADİL DÜNYA İNANCI','Melvin Lerner · 1980',find("Sosyal psikolog Melvin Lerner,")),
('EL DORADO','Altınla oynayan çocuklar',find("Candide ve Cacambo, çeşitli maceraların")),
('SURİNAM','Şekerin bedeli',find("Ve romanın on dokuzuncu bölümünde,")),
('GERÇEKÇİ OLMAYAN İYİMSERLİK','Neil Weinstein · 1980',find("Psikolog Neil Weinstein, bin")),
('İSTANBUL','Son durak',find("Romanın son bölümlerinde Candide,")),
('HÜKÜM','Umut ve gerçek',find("Umudunu koru ama gerçekleri"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
bey=[quote('"Tout est au','durumdadır','“Tout est au mieux.” — Her şey olabilecek en iyi durumdadır.',"Voltaire · Candide (1. bölüm)"),
     quote("C'est à ce prix",'yiyorsunuz','“C’est à ce prix que vous mangez du sucre en Europe.”',"Voltaire · Candide (19. bölüm)"),
     quote("Le travail éloigne de",'uzaklaştırır','“Le travail éloigne de nous trois grands maux.”',"Voltaire · Candide (30. bölüm)"),
     quote("Il faut cultiver notre",'biçmeliyiz','“Il faut cultiver notre jardin.” — Bahçemizi ekip biçmeliyiz.',"Voltaire · Candide (30. bölüm)")]
music=[('h',0),('m1',cards[0][2]),('m0',cards[3][2]),('m2',cards[5][2]),('m0',cards[6][2]),('m1',cards[7][2]),('m2',cards[8][2]),('m0',cards[9][2]),('m1',cards[10][2]),('m2',cards[11][2]),('h',cards[12][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Bugün Voltaire'in bin yedi yüz"),ttext="VOLTAIRE\\NCANDIDE",total=TOTAL,anim={},jen=find("Yirmi bir Kasım, bin altı")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(c[2]) for c in cards],[round(b[0]) for b in bey],P['title'],P['jen'])
