import json,os
exec(open('shots.py').read())
W=json.load(open('ed/words.json')); words=W['words']; TOTAL=W['total']
def norm(s): return s.strip('".,:!?…;\'’"()').lower().replace('i̇','i')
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
cards=[('FATİH · 1873','Bir medrese hocasının oğlu',find("Bin sekiz yüz yetmiş üç")),
('BAYTAR MEKTEBİ','Veteriner bir şair',find("Evet. Ailesinin geçimine")),
('SIRÂT-I MÜSTAKÎM · 1908','Kalem ve kürsü',find("Peki Âkif ne zaman gazeteciliğe")),
('İSTİBDAT','Keyfî yönetim',find("Bunun için önce istibdat")),
('HAFİYE VE JURNAL','Kulağı duvarda bir devir',find("Hafiye ve jurnal sistemi")),
('YAZ GECESİ','Mahalle',find("Âkif, manzumenin ikinci bölümünde")),
('SELÂM','Suçun adı',find("Kadının anlatımına göre")),
('SUSKUNLUK SARMALI','Noelle-Neumann · 1974',find("Alman kamuoyu araştırmacısı")),
('HÜKÜM','Sessizlik huzur mu?',find("Ve başlangıçta sorduğumuz soru"))]
BENT=[("Yıkıldın, gittin amma","yâd","İstibdat · Safahat I",["Yıkıldın, gittin amma ey mülevves devr-i istibdâd,","Bıraktın milletin kalbinde çıkmaz bir mülevves yâd!"]),
("Kısıldı karşıki evlerde","nefesi","İstibdat · Safahat I",["Kısıldı karşıki evlerde mumların hepsi,","Kısıldı sanki bütün bir mahallenin nefesi!"]),
("Zavallının büyük evlâdı","yerde","İstibdat · Safahat I",["Zavallının büyük evlâdı öldü askerde;","İkinci oğlu da sürgün Yemen'de bir yerde."]),
("Mahallemizde de çıt","aklısıra","İstibdat · Safahat I",["Mahallemizde de çıt yok, ne oldu komşulara?","Susup da kurtulacak sanki hepsi aklısıra."]),
("Utandım ağlayarak, ağladım","utanmayarak","İstibdat · Safahat I",["Utandım ağlayarak, ağladım utanmayarak!"])]
bey=[];last=-1
for a,e,src,lines in BENT:
    t0,i0=find(a,last,idx=True)
    j=i0
    while j<i0+60 and not norm(words[j][3]).startswith(norm(e)): j+=1
    if j>=i0+60: j=i0+len(' '.join(lines).split())-1
    t1=max(words[j][4]+1.0,t0+5.0)
    bey.append([t0-0.2,t1,'\\N'.join(lines),src]); last=t0
music=[('h',0),('m1',cards[0][2]),('m2',cards[3][2]),('m0',cards[5][2]),('m1',cards[7][2]),('h',cards[8][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Evet. Fakat bugün onun"),ttext="MEHMET ÂKİF · İSTİBDAT",total=TOTAL,anim={},jen=find("Bin sekiz yüz yetmiş üç")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',len(bey),'beyit',[round(b[1]-b[0],1) for b in bey],[round(c[2]) for c in cards])
