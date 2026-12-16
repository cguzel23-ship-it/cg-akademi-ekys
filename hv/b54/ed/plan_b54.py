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
cards=[('LANGAR · 1835','Samuel Butler doğuyor',find("Bin sekiz yüz otuz beş.")),
('YENİ ZELANDA','1860–1864',find("Hayır. Bin sekiz yüz elli")),
('MAKİNELER ARASINDA DARWIN','The Press · 13 Haziran 1863',find("Bu soruyu on üç")),
('EREWHON','Londra · Mart 1872',find("Sonunda bin sekiz yüz yetmiş")),
('DAĞLARIN ÖTESİ','Anlatıcının yolculuğu',find("Anlatıcımız, uzak bir")),
('NOSNIBOR','Suç, hastalık sayılırsa',find("Anlatıcı, başkente gönderildiğinde")),
('MAHKEME','11. bölüm · Hastalık, suç sayılırsa',find("Romanın on birinci bölümünde")),
('ADİL DÜNYA İNANCI','Melvin Lerner · 1980',find("Sosyal psikolog Melvin Lerner,")),
('MÜZİKLİ BANKALAR','15. bölüm',find("Anlatıcı, Erewhon'da yaşadığı süre")),
('MANTIKSIZLIK KOLEJLERİ','21–22. bölümler',find("Şimdi Erewhon'un eğitim")),
('MAKİNELER KİTABI','23–25. bölümler',find("Şimdi romanın bugün en")),
('AROWHENA','Balonla kaçış',find("Anlatıcının Erewhon'daki hayatına")),
('LONDRA · 18 HAZİRAN 1902',"Samuel Butler'a veda",find("Samuel Butler, on sekiz Haziran"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
K="Samuel Butler · Erewhon (1872) · "
bey=[quote("The office of straightener",'meslektir',"“The office of straightener is one which requires\\Nlong and special training.”\\NDüzelticilik, uzun ve özel bir eğitim gerektiren bir meslektir.",K+"10. bölüm"),
     quote("the amount so kept",'yoktu',"“…the amount so kept had no direct commercial value\\Nin the outside world.”\\NOrada tutulan paranın dış dünyada doğrudan\\Nhiçbir ticari değeri yoktu.",K+"15. bölüm"),
     quote("Unreason is a part",'parçasıdır',"“Unreason is a part of reason.”\\NAkıl dışılık, aklın bir parçasıdır.",K+"21. bölüm"),
     quote("It is not our business",'değil',"“It is not our business to help students\\Nto think for themselves.”\\NÖğrencilerin kendi başlarına düşünmelerine\\Nyardım etmek bizim işimiz değil.",K+"22. bölüm"),
     quote("Where does consciousness begin,",'erer',"“Where does consciousness begin, and where end?”\\NBilinç nerede başlar, nerede sona erer?",K+"23. bölüm"),
     quote("Are we not ourselves",'muyuz',"“Are we not ourselves creating our successors\\Nin the supremacy of the earth?”\\NDünya üzerindeki üstünlüğümüzün haleflerini\\Nbizzat kendimiz yaratmıyor muyuz?",K+"24. bölüm")]
c=[x[2] for x in cards]
music=[('h',0),('m1',c[0]),('m0',c[1]),('m2',c[2]),('m0',c[3]),('m1',c[4]),('m0',c[5]),('m2',c[6]),('m1',c[7]),('m0',c[8]),('m2',c[9]),('h',c[10]),('m0',c[11]),('h',c[12])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=min(find("İşte bugün bunu araştıracağız."),c[0]-8.3),ttext="SAMUEL BUTLER\\NEREWHON",total=TOTAL,anim={},jen=c[0]-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(x) for x in c],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
