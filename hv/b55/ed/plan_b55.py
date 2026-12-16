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
cards=[('RUSYA · 1826','Mihail Saltıkov doğuyor',find("Bin sekiz yüz yirmi altı.")),
('VYATKA','Sürgün · 1848–1855',find("Evet. Avrupa'da devrimlerin")),
('OTEÇESTVENNIYE ZAPİSKİ','Edebiyat dergisi · 1868',find("Bin sekiz yüz altmış sekizde")),
('GLUPOV','Bir Kentin Tarihi · 1869–1870',find("Kitabın adı Bir Kentin")),
('YÖNETİCİLER LİSTESİ','Glupov Vakanüvisi · 1731–1825',find("Şimdi eserin en ilginç")),
('DEMENTİY BRUDASTI','Organçik · Küçük Org',find("Dementiy Varlamoviç Brudastı.")),
('OTORİTEYE İTAAT','Stanley Milgram · 1963',find("Amerikalı sosyal psikolog Stanley")),
('BORODAVKİN','Aydınlanma Uğruna Savaşlar',find("Şehir yöneticilerinin listesini okumaya")),
('UGRYUM-BURÇEYEV','Dümdüz bir şehir',find("Ugryum-Burçeyev'in zihninde kusursuz")),
('NEHİR','Emir dinlemeyen akış',find("Evet. Nehir, şehrin içerisinden")),
('NEPREKLONSK','“Boyun eğmez” şehir',find("Nehirle mücadelesinde başarısız olan")),
('SON YAPRAK','Tövbenin Doğrulanması ve Sonuç',find("Bir hafta sonra kuzeyin")),
('1889',"Saltıkov-Şçedrin'e veda",find("Saltıkov-Şçedrin, bin sekiz yüz seksen"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
K="Saltıkov-Şçedrin · Bir Kentin Tarihi (1870) · "
bey=[quote("Razoryu!",'etmem',"“Razoryu!” … “Ne poterplyu!”\\NMahvederim! … Tahammül etmem!",K+"Organçik"),
     quote("Herkes her an birlikte",'hisseder',"Herkes her an birlikte yaşar\\Nama herkes kendini yalnız hisseder.",K+"Tövbenin Doğrulanması ve Sonuç"),
     quote("O geldi...",'geldi',"“Ono prişlo…”\\NO geldi…",K+"Tövbenin Doğrulanması ve Sonuç"),
     quote("Tarih akışını durdurdu.",'durdurdu',"“İstoriya prekratila teçeniye svoyo.”\\NTarih akışını durdurdu.",K+"Tövbenin Doğrulanması ve Sonuç")]
c=[x[2] for x in cards]
music=[('h',0),('m1',c[0]),('m0',c[1]),('m2',c[2]),('m0',c[3]),('m1',c[4]),('m0',c[5]),('m2',c[6]),('m1',c[7]),('m0',c[8]),('m2',c[9]),('h',c[10]),('m0',c[11]),('h',c[12])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=min(find("Bugün Saltıkov-Şçedrin'in Bir Kentin"),c[0]-8.3),ttext="SALTIKOV-ŞÇEDRİN\\NBİR KENTİN TARİHİ",total=TOTAL,anim={},jen=c[0]-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(x) for x in c],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
