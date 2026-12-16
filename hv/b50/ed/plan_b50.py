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
cards=[('SAMOSATA · 2. YÜZYIL','Fırat kıyısında bir yazar',find("Milattan sonra ikinci yüzyıl.")),
('HEYKEL Mİ, SÖZ MÜ?','Lukianos’un eğitimi',find("Rüya adlı eserinde gençliğinde")),
('ESKİ YALANCILAR','Ktesias, Iambulos, Odysseus',find("Evet. Eserin önsözünde bu")),
('DÜRÜST YALAN','Birinci kitabın itirafı',find("Evet. Ardından kendisinin de")),
('HERAKLES SÜTUNLARI','Yolculuk başlıyor',find("Herakles Sütunları, Akdeniz'in Atlas")),
('AY’A YOLCULUK','Yedi gün, yedi gece',find("Birinci kitabın onuncu bölümünde")),
('AY – GÜNEŞ SAVAŞI','Endymion ve Phaethon',find("Ay'ın hükümdarı Endymion. Güneş'in")),
('BALİNANIN KARNI','Yutulan gemi',find("Yeniden denize indiklerinde iki")),
('KUTSANMIŞLAR ADASI','Homeros’a sorular',find("Antik Yunan mitolojisinde seçkin")),
('YALANCILARIN CEZASI','İkinci kitap, 31. bölüm',find("Kutsanmışlar Adası'ndan ayrıldıktan sonra")),
('YANLIŞ HABER DAHA HIZLI','Vosoughi, Roy, Aral · 2018',find("İki bin on sekiz yılında")),
('SON YALAN','Yazılmayan devam kitabı',find("Şimdi yolculuğun sonuna gelelim.")),
('HAYAL VE GERÇEK','Merakın seni aldatmasın',find("Hayal gücünden vazgeçmemiz değil."))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
bey=[quote("Kan hen gar dē",'söylüyorum','“Kan hen gar dē touto alētheusō legōn hoti pseudomai.”\\NHiç değilse şu tek konuda doğruyu söyleyeceğim: Yalan söylüyorum.',"Lukianos · Gerçek Bir Hikâye 1.4"),
     quote("Dio dei tous entynchanontas",'inanmamalıdır','“Dio dei tous entynchanontas mēdamōs pisteuein autois.”\\NBu nedenle okuyucular bunlara hiçbir şekilde inanmamalıdır.',"Lukianos · Gerçek Bir Hikâye 1.4"),
     quote("Ouden gar emautō pseudos",'değildim','“Ouden gar emautō pseudos eiponti synēpistamēn.”\\NÇünkü herhangi bir yalan söylediğimin farkında değildim.',"Lukianos · Gerçek Bir Hikâye 2.31"),
     quote("Ta de epi tēs",'anlatacağım','“Ta de epi tēs gēs en tais hexēs biblois diēgēsomai.”\\NKarada yaşadıklarımı sonraki kitaplarda anlatacağım.',"Lukianos · Gerçek Bir Hikâye 2.47")]
music=[('h',0),('m1',cards[0][2]),('m0',cards[2][2]),('m2',cards[4][2]),('m0',cards[5][2]),('m1',cards[7][2]),('m0',cards[8][2]),('m2',cards[9][2]),('m1',cards[10][2]),('m0',cards[11][2]),('h',cards[12][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Bugün Samosatalı Lukianos'un Gerçek"),ttext="LUKİANOS\\NGERÇEK BİR HİKÂYE",total=TOTAL,anim={},jen=find("Milattan sonra ikinci yüzyıl.")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(c[2]) for c in cards],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
