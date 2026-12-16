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
cards=[('JUVENALİS','Decimus Iunius Iuvenalis · 1. yüzyılın ikinci yarısı',find("Juvenalis'in tam adı Decimus")),
('ROMA İMPARATORLUĞU','Domitianus dönemi · MS 81–96',find("Juvenalis'in eser verdiği dönemi")),
('BİRİNCİ HİCİV','Neden hiciv yazıyor?',find("Birinci hicivde Juvenalis, neden")),
('UMBRICIUS','Üçüncü hiciv · Roma\'ya veda',find("Evet. Şimdi Roma'nın sokaklarına")),
('PATRON VE MÜŞTERİ','Beşinci hiciv · Virro\'nun sofrası',find("Kesinlikle. Şimdi Roma'daki toplumsal")),
('KALKAN BALIĞI','Dördüncü hiciv · İmparatorun danışmanları',find("Şimdi Roma'nın sıradan sokaklarından")),
('GRUP DÜŞÜNCESİ','Irving Janis · 1972',find("Sosyal psikolog Irving Janis,")),
('GÖZCÜLER','Altıncı hiciv',find("Bu soru bizi Juvenalis'in")),
('ONUNCU HİCİV','İnsanların yanlış dilekleri',find("Evet. Şimdi Juvenalis'in belki")),
('SEJANUS','Yükseliş ve düşüş · MS 31',find("Evet. Lucius Aelius Sejanus,")),
('EKMEK VE SİRK','Onuncu hiciv, 81. dize',find("Onuncu hicvin seksen birinci")),
('HANNIBAL','Şöhretin sonu',find("Kesinlikle. Şimdi onuncu hicvin")),
('DUYGUSAL ÖNGÖRÜ','Wilson ve Gilbert · 2005',find("Timothy Wilson ve Daniel"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
K="Juvenalis · Saturae · "
bey=[quote("Difficile est saturam non",'zordur',"“Difficile est saturam non scribere.”\\NHiciv yazmamak zordur.",K+"I, 30"),
     quote("Quid Romae faciam? Mentiri",'bilmiyorum',"“Quid Romae faciam? Mentiri nescio.”\\NRoma'da ne yapayım? Yalan söylemeyi bilmiyorum.",K+"III, 41"),
     quote("Quis custodiet ipsos custodes?",'gözetecek',"“Quis custodiet ipsos custodes?”\\NGözcülerin kendilerini kim gözetecek?",K+"VI, 347–348"),
     quote("Panem et circenses.",'oyunları',"“Panem et circenses.”\\NEkmek ve sirk oyunları.",K+"X, 81"),
     quote("Orandum est ut sit",'edilmelidir',"“Orandum est ut sit mens sana in corpore sano.”\\NSağlıklı bir bedende sağlıklı bir zihin için dua edilmelidir.",K+"X, 356")]
c=[x[2] for x in cards]
music=[('h',0),('m1',c[0]),('m0',c[1]),('m2',c[2]),('m0',c[3]),('m1',c[4]),('m0',c[5]),('m2',c[6]),('m1',c[7]),('m0',c[8]),('m2',c[9]),('h',c[10]),('m0',c[11]),('h',c[12])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=min(find("Bugün Juvenalis'in Hicivler adlı"),c[0]-8.3),ttext="JUVENALİS\\NHİCİVLER",total=TOTAL,anim={},jen=c[0]-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(x) for x in c],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
