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
cards=[('POLTAVA · 1809','Bir Ukrayna çocukluğu',find("Bin sekiz yüz dokuz. Bugün")),
('ST. PETERSBURG','Memurlar dünyası',find("Genç Gogol de eğitim")),
('PUŞKİN · 1835','Bir komedi konusu',find("Peki Gogol'e böyle bir oyun")),
('I. NİKOLAY RUSYASI','Sansür ve izin',find("Şimdi oyunun yazıldığı Rusya'ya")),
('BİRİNCİ PERDE','Tatsız bir haber',find("Oyunun birinci perdesi")),
('İKİNCİ PERDE','Hlestakov',find("Adı İvan Aleksandroviç")),
('DOĞRULAMA YANLILIĞI','Darley & Gross · 1983',find("Sosyal psikologlar John Darley")),
('ÜÇÜNCÜ PERDE','Ziyafet ve yalanlar',find("Üçüncü perdede Hlestakov")),
('DÖRDÜNCÜ PERDE','Borç adı altında',find("Dördüncü perdede işler")),
('BEŞİNCİ PERDE','Mektup',find("Beşinci perde başladığında")),
('SESSİZ SAHNE','Gerçek müfettiş',find("Tam bu sırada odaya")),
('HÜKÜM','Kimse bakmadığında',find("Başlangıçtaki sorumuza dönelim"))]
BENT=[("Yüzün eğriyse","kızma","Rus atasözü · Müfettiş'in epigrafı",["Yüzün eğriyse aynaya kızma."]),
("Beyler, sizi","geliyor","Müfettiş · I. perde",["Beyler, sizi son derece tatsız bir haber vermek için çağırdım.","Bize bir müfettiş geliyor."]),
("Herkese açıkça","yavrularıyla","Müfettiş · I. perde",["Herkese açıkça rüşvet aldığımı söylüyorum,","ama neyle rüşvet alıyorum? Tazı yavrularıyla."]),
("Biliyor musunuz,","verin","Müfettiş · IV. perde",["Biliyor musunuz, onları bana borç verin."]),
("Kime gülüyorsunuz?","kendinize","Müfettiş · V. perde",["Kime gülüyorsunuz?","Kendinize gülüyorsunuz!"])]
bey=[];last=-1
for a,e,src,lines in BENT:
    t0,i0=find(a,last,idx=True)
    j=i0
    while j<i0+60 and not norm(words[j][3]).startswith(norm(e)): j+=1
    if j>=i0+60: j=i0+len(' '.join(lines).split())-1
    t1=min(max(words[j][4]+1.0,t0+5.0),t0+12.0)
    bey.append([t0-0.2,t1,'\\N'.join(lines),src]); last=t0
music=[('h',0),('m1',cards[0][2]),('m2',cards[3][2]),('m0',cards[4][2]),('m1',cards[7][2]),('m2',cards[9][2]),('h',cards[11][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Çünkü birazdan sahnedeki"),ttext="NİKOLAY GOGOL · MÜFETTİŞ",total=TOTAL,anim={},jen=find("Bin sekiz yüz dokuz. Bugün")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',len(bey),'beyit',[round(b[1]-b[0],1) for b in bey],[round(c[2]) for c in cards])
