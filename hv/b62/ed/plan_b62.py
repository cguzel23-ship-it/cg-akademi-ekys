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
cards=[('GÖNEN','Ömer Seyfettin dünyaya geliyor · 1884',find("Bin sekiz yüz seksen dört.")),
('YENİ LİSAN','Genç Kalemler · Selanik, Nisan 1911',find("Selanik'te çıkan Genç Kalemler")),
('EFRUZ BEY','İlk basımı · 1919',find("Birinci Dünya Savaşı'ndan sonra.")),
('İKİNCİ MEŞRUTİYET','23 Temmuz 1908',find("Şimdi bin dokuz yüz sekiz")),
('HÜRRİYETE LÂYIK BİR KAHRAMAN','Birinci macera',find("Ahmet Bey ise insanların")),
('GRUP BASKISI','Solomon Asch · 1951',find("Burada sosyal psikolog Solomon")),
('ÜÇ GÜNLÜK KAHRAMAN','Sorgu ve unutuluş',find("Yalnızca üç gün. İttihat")),
('BİLGİ BUCAĞINDA','İkinci macera',find("Bilgi Bucağında adlı macerada")),
('KRUGER VE DUNNING','Kendini değerlendirme araştırması · 1999',find("Şimdi burada modern psikolojinin")),
('AÇIK HAVA MEKTEBİ','Üçüncü macera',find("Şimdi belki de en")),
('HAYIRSIZADA','Büyük bir okul hayali',find("Efruz Bey, çocuklarla birlikte")),
('AYNA','Kendi çevresini hicvetmek',find("Evet. Türkiye Diyanet Vakfı")),
('İSTANBUL','6 Mart 1920',find("Ömer Seyfettin altı Mart"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
K="Ömer Seyfettin · "
bey=[quote("Pek gençti. Pek yakışıklıydı.",'edipti',"“Pek gençti. Pek yakışıklıydı. Pek kibardı.\\NPek zengindi. Pek âlimdi. Pek edipti.”",K+"Hürriyete Lâyık Bir Kahraman (1919)"),
     quote("Cumhur… bu dinleyen, dinleyerek",'yığın',"“Cumhur… bu dinleyen, dinleyerek susan yığın.”",K+"Hürriyete Lâyık Bir Kahraman (1919)"),
     quote("İlmi, fazlı, kuvveti, kibarlığı,",'idi',"“İlmi, fazlı, kuvveti, kibarlığı, şıklığı, hasılı her şeyi\\Nbiraz kabuk, biraz renk, biraz boya idi.”",K+"Hürriyete Lâyık Bir Kahraman (1919)"),
     quote("Müsademe-i hakikat bârika-i efkârdan",'doğar',"“Müsademe-i hakikat bârika-i efkârdan doğar.”\\N(Efruz Bey sözü tersinden söylüyor)",K+"Bilgi Bucağında"),
     quote("Veriyordum, fakat samimî değil.",'değil',"“Veriyordum, fakat samimî değil.”",K+"Efruz Bey'in Açık Hava Mektebi")]
c=[x[2] for x in cards]
music=[('h',0),('m1',c[0]),('m0',c[1]),('m2',c[2]),('m0',c[3]),('m1',c[4]),('m0',c[5]),('m2',c[6]),('m1',c[7]),('m0',c[8]),('m2',c[9]),('h',c[10]),('m0',c[11]),('h',c[12])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=min(find("Evet. Bugün Ömer Seyfettin'in Efruz"),c[0]-8.3),ttext="ÖMER SEYFETTİN\\NEFRUZ BEY",total=TOTAL,anim={},jen=c[0]-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(x) for x in c],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
