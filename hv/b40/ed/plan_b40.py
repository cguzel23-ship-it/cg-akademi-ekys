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
cards=[('MOTİHARİ · 1903','Bir sömürge çocukluğu',find("Yirmi beş Haziran, bin")),
('BURMA · 1922','İmparatorluk polisi',find("Evet. Eton'daki eğitiminden")),
('İSPANYA · 1936','POUM milisi',find("Otuz üç. Bin dokuz")),
('REDDEDİLEN KİTAP','1944 · Londra',find("İkinci Dünya Savaşı devam")),
('BİRİNCİ BÖLÜM','Yaşlı Reis\'in rüyası',find("Birinci bölümde çiftliğin")),
('YEDİ EMİR','İkinci bölüm',find("Romanın ikinci bölümünde domuzlar")),
('SÜT VE ELMALAR','İlk ayrıcalık',find("Üçüncü bölümde hayvanların")),
('DOĞRULUK YANILSAMASI','Hasher, Goldstein & Toppino · 1977',find("Psikolog Lynn Hasher")),
('YEL DEĞİRMENİ','Snowball sürgünde',find("Özellikle beşinci bölümden")),
('BOXER','Daha çok çalışacağım',find("Boxer, Türkçede Boksör")),
('KURALLAR DEĞİŞİYOR','Altıncı – dokuzuncu bölüm',find("Altıncı bölümde hayvanlar")),
('ONUNCU BÖLÜM','Daha eşit',find("Onuncu bölümde yıllar")),
('HÜKÜM','Vaat ve sonuç',find("Orwell romanını bu görüntüyle"))]
BENT=[("Birinci emir:",None,"Hayvan Çiftliği · II. bölüm",["1. İki ayak üzerinde yürüyen her şey düşmandır.","2. Dört ayak üzerinde yürüyen veya kanatları olan her şey dosttur.","3. Hiçbir hayvan giysi giymeyecektir.","4. Hiçbir hayvan yatakta uyumayacaktır.","5. Hiçbir hayvan alkol içmeyecektir.","6. Hiçbir hayvan başka bir hayvanı öldürmeyecektir.","7. Bütün hayvanlar eşittir."],53),
("Dört ayak iyi,",None,"Hayvan Çiftliği · III. bölüm",["Dört ayak iyi, iki ayak kötü."],6),
("Daha çok çalışacağım.",None,"Boxer · Hayvan Çiftliği",["Daha çok çalışacağım."],3),
("Bütün hayvanlar eşittir ama",None,"Hayvan Çiftliği · X. bölüm",["Bütün hayvanlar eşittir,","ama bazı hayvanlar ötekilerden daha eşittir."],11),
("Dışarıdaki hayvanlar domuzdan",None,"Hayvan Çiftliği · X. bölüm",["Dışarıdaki hayvanlar domuzdan insana, insandan domuza baktılar;","hangisinin hangisi olduğunu söylemek artık imkânsızdı."],25)]
bey=[];last=-1
for a,e,src,lines,nw in BENT:
    t0,i0=find(a,last,idx=True)
    j=min(i0+nw-1,len(words)-1)
    t1=max(words[j][4]+1.2,t0+5.0)
    bey.append([t0-0.2,t1,'\\N'.join(lines),src]); last=t0
music=[('h',0),('m1',cards[0][2]),('m2',cards[3][2]),('m0',cards[4][2]),('m1',cards[7][2]),('m2',cards[9][2]),('h',cards[12][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("İşte bugün bir devrimin"),ttext="GEORGE ORWELL · HAYVAN ÇİFTLİĞİ",total=TOTAL,anim={},jen=find("Yirmi beş Haziran, bin")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',len(bey),'beyit',[round(b[1]-b[0],1) for b in bey],[round(c[2]) for c in cards])
