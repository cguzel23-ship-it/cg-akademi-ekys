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
cards=[('OHIO · 24 HAZİRAN 1842','Ambrose Bierce doğuyor',find("Yirmi dört Haziran, bin sekiz")),
('SÖZLÜK DOĞUYOR','Wasp dergisinden kitaba · 1881–1911',find("Bin sekiz yüz seksen bir yılında")),
('HAYRANLIK','Admiration',find("Şimdi sözlüğü açalım.")),
('BENMERKEZCİ','Egotist',find("İkinci kelimemiz egotist.")),
('SIKICI İNSAN','Bore',find("Üçüncü kelimemiz bore.")),
('EĞİTİM','Education',find("Dördüncü kelimemiz education.")),
('KESİN EMİN','Positive',find("Beşinci kelimemiz positive.")),
('SİYASET','Politics',find("Altıncı kelimemiz politics.")),
('AVUKAT','Lawyer',find("Yedinci kelimemiz lawyer.")),
('BARIŞ','Peace',find("Sekizinci kelimemiz peace.")),
('KİNİZMİN BEDELİ','Stavrova ve Ehlebracht · 2016',find("Bu noktada modern psikolojide")),
('SABIR','Patience',find("Dokuzuncu kelimemiz patience.")),
('KİNİK DÂHİ YANILSAMASI','Stavrova ve Ehlebracht · 2019',find("Şimdi Bierce'ün düşünce dünyasını")),
('YIL','Year',find("Ve geldik onuncu kelimemize.")),
('KAYIP YAZAR','Meksika · 1913',find("Bin dokuz yüz on üç yılında"))]
def quote(start,last,txt,src,ilk=0):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
K="Ambrose Bierce · Şeytanın Sözlüğü (1911) · "
bey=[quote("Our polite recognition",'etmemiz','“Our polite recognition of another’s resemblance to ourselves.”\\NBaşka bir insanın bize benzediğini nazikçe kabul etmemiz.',K+"Admiration"),
     quote("A person of low",'insan','“A person of low taste, more interested in himself than in me.”\\NBenimle ilgilenmek yerine kendisiyle daha fazla ilgilenen, zevksiz bir insan.',K+"Egotist"),
     quote("A person who talks",'kişi','“A person who talks when you wish him to listen.”\\NSen onun dinlemesini isterken konuşan kişi.',K+"Bore"),
     quote("That which discloses to",'şey','“That which discloses to the wise and disguises from the foolish\\Ntheir lack of understanding.”\\NBilge insanlara anlayışlarının eksikliğini gösteren,\\Nakılsız insanlardan ise bu eksikliği gizleyen şey.',K+"Education"),
     quote("Mistaken at the top",'yanılan','“Mistaken at the top of one’s voice.”\\NAvazı çıktığı kadar bağırarak yanılan.',K+"Positive"),
     quote("A strife of interests",'yürütülmesi','“A strife of interests masquerading as a contest of principles.\\NThe conduct of public affairs for private advantage.”\\Nİlkelerin mücadelesi kılığına girmiş bir çıkar çatışması.\\NKamu işlerinin kişisel menfaat uğruna yürütülmesi.',K+"Politics"),
     quote("One skilled in circumvention",'kişi','“One skilled in circumvention of the law.”\\NKanunun etrafından dolaşmakta ustalaşmış kişi.',K+"Lawyer"),
     quote("In international affairs, a",'dönemi','“In international affairs, a period of cheating\\Nbetween two periods of fighting.”\\NUluslararası ilişkilerde, iki savaş dönemi arasındaki bir aldatma dönemi.',K+"Peace"),
     quote("A minor form of",'biçimi','“A minor form of despair, disguised as a virtue.”\\NErdem kılığına girmiş hafif bir umutsuzluk biçimi.',K+"Patience"),
     quote("A period of three",'dönem','“A period of three hundred and sixty-five disappointments.”\\NÜç yüz altmış beş hayal kırıklığından oluşan bir dönem.',K+"Year")]
music=[('h',0),('m1',cards[0][2]),('m0',cards[1][2]),('m2',cards[2][2]),('m0',cards[4][2]),('m1',cards[6][2]),('m0',cards[8][2]),('m2',cards[10][2]),('m1',cards[11][2]),('m0',cards[13][2]),('h',cards[14][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Evet. Çünkü başkalarının ikiyüzlülüğünü"),ttext="AMBROSE BIERCE\\NŞEYTANIN SÖZLÜĞÜ",total=TOTAL,anim={},jen=find("Yirmi dört Haziran, bin sekiz")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(c[2]) for c in cards],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
