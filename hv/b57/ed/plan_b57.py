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
cards=[('PRAG · 30 NİSAN 1883','Jaroslav Hašek doğuyor',find("Otuz Nisan, bin")),
('ILIMLI İLERLEME PARTİSİ','Bir mizah girişimi · 1911',find("Evet. Bin dokuz yüz on bir yılında, Yasa")),
('CEPHE VE ESARET','1914–1920',find("Bin dokuz yüz on dört yılında")),
('FERDİNAND HABERİ','1. kısım · 1. bölüm',find("Romanın birinci kısmının ilk")),
('KADEH MEYHANESİ','U Kalicha · Palivec ile Bretschneider',find("U Kalicha adlı bir")),
('POLİS MÜDÜRLÜĞÜ','1. kısım · 2. bölüm',find("İkinci bölümde Şvayk, polis")),
('TUTANAK VE DOKTORLAR','1. kısım · 3. bölüm',find("Üçüncü bölümde Şvayk, kendisini")),
('ASKERLİK ÇAĞRISI','Tekerlekli arabayla Prag sokakları',find("Şvayk'a askerlik çağrısı geliyor.")),
('OTTO KATZ','Askerî din görevlisi',find("Şimdi romanın önemli karakterlerinden")),
('ÜSTEĞMEN LUKÁŠ','Köpek meselesi',find("Üsteğmen Lukáš. Romanın bundan")),
('BUDĚJOVICE ANABASİSİ','2. kısım · 2. bölüm',find("İşte ikinci kısmın ikinci")),
('İTAAT ARAŞTIRMASI','Stanley Milgram · 1963',find("Otoriteyle kişisel sorumluluk arasındaki")),
('YARIM KALAN ROMAN','3. ve 4. kısım',find("Üçüncü kısmın sonunda Şvayk,"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
K="Jaroslav Hašek · Aslan Asker Şvayk (1921–1923) · "
bey=[quote("Tak nám zabili",'öldürdüler',"“Tak nám zabili Ferdinanda.”\\NDemek Ferdinand'ımızı öldürdüler.",K+"1. kısım, 1. bölüm"),
     quote("Ranní ptáče dál",'gider',"“Ranní ptáče dál doskáče.”\\NErken kalkan kuş daha uzağa gider.",K+"1. kısım, 2. bölüm"),
     quote("Pořádek musí bejt.",'şarttır',"“Pořádek musí bejt.”\\NDüzen şarttır.",K+"1. kısım, 3. bölüm"),
     quote("Do Budějovic se",'zorundayım',"“Do Budějovic se dostat musím.”\\NBudějovice'ye ulaşmak zorundayım.",K+"2. kısım, 2. bölüm"),
     quote("A přece jdu",'gidiyorum',"“A přece jdu do Budějovic.”\\NAma yine de Budějovice'ye gidiyorum.",K+"2. kısım, 2. bölüm")]
c=[x[2] for x in cards]
music=[('h',0),('m1',c[0]),('m0',c[1]),('m2',c[2]),('m0',c[3]),('m1',c[4]),('m0',c[5]),('m2',c[6]),('m1',c[7]),('m0',c[8]),('m2',c[9]),('h',c[10]),('m0',c[11]),('h',c[12])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=min(find("Bugün Jaroslav Hašek'in Aslan"),c[0]-8.3),ttext="JAROSLAV HAŠEK\\NASLAN ASKER ŞVAYK",total=TOTAL,anim={},jen=c[0]-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(x) for x in c],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
