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
cards=[('ROTTERDAM · 1460\'LAR','Bir düşünür doğuyor',find("Bin dört yüz altmışlı yılların")),
('İNGİLTERE · 1499','Thomas More ile dostluk',find("Bin dört yüz doksan dokuzda")),
('MORIAE ENCOMIUM','1509 · Londra — 1511 · Paris',find("Eserin fikri, bin beş")),
('DELİLİK KÜRSÜDE','Kendini öven konuşmacı',find("Delilik, daha konuşmasının başında")),
('PHILAUTIA','Kendine hayranlık ve yardımcıları',find("Hem de oldukça tanıdık")),
('KOLAKIA','Pohpohlamanın hicvi',find("İkinci yardımcımız Kolakia.")),
('OLUMLU YANILSAMALAR','Shelley Taylor – Jonathon Brown · 1988',find("Bu düşünceler bizi modern")),
('BİLGİNLER','Bilgi mi, gösteriş mi?',find("Şimdi Delilik'in kürsüsünden")),
('DUNNING–KRUGER','Kendini değerlendirme · 1999',find("Justin Kruger ve David")),
('İLAHİYATÇILAR','Ayrıntıda kaybolan amaç',find("Erasmus'un en tartışmalı bölümlerinden")),
('HÜKÜMDARLAR','Taç, asa ve sorumluluk',find("Elli beşinci bölümde Delilik,")),
('KUTSAL DELİLİK','Kendini aşmak',find("Çünkü eser, hiç beklemediğimiz")),
('HÜKÜM','Kendini sev, kusurunu gör',find("Bir bakıma. Kendini sevmekten"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
bey=[quote("Quis enim me melius",'anlatabilir','“Quis enim me melius exprimat quam ipsa me?” — Beni benden daha iyi kim anlatabilir?',"Erasmus · Deliliğe Övgü (3. bölüm)"),
     quote("Nihil enim aliud",'değildir','“Nihil enim aliud Philautia, quam cum quis ipse sibi palpatur.”',"Erasmus · Deliliğe Övgü (44. bölüm)"),
     quote("Valete, plaudite, vivite,",'için','“Valete, plaudite, vivite, bibite.”\\NHoşça kalın, alkışlayın, yaşayın, için.',"Erasmus · Deliliğe Övgü (68. bölüm)")]
music=[('h',0),('m1',cards[0][2]),('m0',cards[2][2]),('m2',cards[3][2]),('m0',cards[4][2]),('m1',cards[6][2]),('m2',cards[7][2]),('m0',cards[8][2]),('m1',cards[10][2]),('m2',cards[11][2]),('h',cards[12][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Bundan beş yüz yılı"),ttext="ERASMUS\\NDELİLİĞE ÖVGÜ",total=TOTAL,anim={},jen=find("Bin dört yüz altmışlı yılların")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(c[2]) for c in cards],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
