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
cards=[('İSTANBUL · 1840\'LAR','Tanzimat çocuğu',find("Bin sekiz yüz kırklı yılların")),
('KARANTİNA · 1873','Bir bürokratın yolu',find("Bin sekiz yüz yetmiş üçte Sıhhiye")),
('DİREKTÖR','Düyûn-ı Umûmiyye',find("Peki Direktör lakabı")),
('MİZAH BASINI','Sansür ve takma adlar',find("Fakat bu sözlükten önce")),
('LEHÇETÜ\'L-HAKÂYIK','Hakikatlerin dili',find("Şimdi sözlüğün kendisine gelelim")),
('ÇERÇEVELEME ETKİSİ','Tversky & Kahneman · 1981',find("Bu soru bizi psikolojide")),
('ADALET','Ayarı bozuk terazi',find("Şimdi adalet kavramına geçelim")),
('1899','Göksu',find("Bin sekiz yüz doksan dokuz yılının")),
('HÜKÜM','Kelimeler ve davranışlar',find("Başlangıçtaki toplantıyı yeniden"))]
BENT=[("“Politika:","vesselam","Lehçetü'l-Hakâyık",["Politika: Ekserî yalan söylemeli,","dâimâ vaat etmeli, iş becermeli vesselam!"]),
("“Islahat:","tamiri","Lehçetü'l-Hakâyık",["Islahat: Köhne elbise tamiri."]),
("“Rüşvet:","hediye","Lehçetü'l-Hakâyık",["Rüşvet: Hizmet mukabili hediye."]),
("“Adâlet:","kem-ayâr","Lehçetü'l-Hakâyık",["Adâlet: Mizân-ı kem-ayâr."]),
("“Avukat:","câme-şûyucusu","Lehçetü'l-Hakâyık",["Avukat: Mücrimler câme-şûyucusu."]),
("“Hırs-ı","bilmek","Lehçetü'l-Hakâyık",["Hırs-ı şân: Pek yükselmek için","pek alçalmayı bilmek."]),
("“Gurur:","açar","Lehçetü'l-Hakâyık",["Gurur: Bir tavus ki tüyleri döküldüğü halde","yine kuyruğunu yelpaze gibi açar."]),
("“Âlim:","bilmeyen","Lehçetü'l-Hakâyık",["Âlim: Bir şey bilmediğini bilen.","Câhil: Bir şey bilmediğini bilmeyen."]),
("“Dost:","kişi","Lehçetü'l-Hakâyık",["Dost: Bize hizmete hazır zannettiğimiz kişi."])]
bey=[];last=-1
for a,e,src,lines in BENT:
    t0,i0=find(a,last,idx=True)
    j=i0
    while j<i0+60 and not norm(words[j][3]).startswith(norm(e)): j+=1
    if j>=i0+60: j=i0+len(' '.join(lines).split())-1
    t1=min(max(words[j][4]+1.0,t0+5.0),t0+12.0)
    bey.append([t0-0.2,t1,'\\N'.join(lines),src]); last=t0
music=[('h',0),('m1',cards[0][2]),('m2',cards[3][2]),('m0',cards[4][2]),('m1',cards[6][2]),('h',cards[8][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("O zaman bugün biraz kelimelerle"),ttext="DİREKTÖR ÂLİ BEY · LEHÇETÜ'L-HAKÂYIK",total=TOTAL,anim={},jen=find("Bin sekiz yüz kırklı yılların")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',len(bey),'beyit',[round(b[1]-b[0],1) for b in bey],[round(c[2]) for c in cards])
