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
cards=[('ATİNA · MÖ 446','Bir komedi yazarı doğuyor',find("Milattan önce beşinci yüzyıl.")),
('PELOPONEZ SAVAŞI','MÖ 431 – 404',find("Özellikle Peloponez Savaşı nedeniyle.")),
('BÜYÜK DİONYSİA','MÖ 423 · Üçüncülük',find("Şimdi milattan önce dört")),
('UYKUSUZ BABA','Strepsiades ve borçları',find("Oyun, sabaha karşı uyuyamayan")),
('PHRONTİSTERİON','Düşünce Dükkânı',find("Evet. Yakınlarında insanların düşünme")),
('HAVADAKİ SEPET','Sahnedeki Sokrates',find("Strepsiades başını kaldırdığında onu")),
('BULUTLAR','Biçim değiştiren koro',find("Strepsiades ile Sokrates'in konuşması")),
('HAKLI SÖZ, HAKSIZ SÖZ','İki eğitim anlayışı',find("İki ayrı düşünme ve")),
('MOTİVASYONLU AKIL YÜRÜTME','Ziva Kunda · 1990',find("Sosyal psikolog Ziva Kunda,")),
('ALACAKLILAR KAPIDA','Pheidippides mezun oluyor',find("Bir süre sonra Pheidippides")),
('BABA VE OĞUL','Silah geri dönüyor',find("Baba ile oğul arasında")),
('SORUMLU KİM?','Bulutların cevabı',find("Strepsiades öfkelenerek yaşadığı bütün")),
('SOKRATES · MÖ 399','Komediden mahkemeye',find("Şimdi oyunun sahnelenmesinden yıllar")),
('HÜKÜM','Haklı çıkmak mı, haklı olmak mı?',find("Bilginin değeri, onu hangi"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
bey=[quote("Hoposois opheilō kai logisōmai",'hesaplayayım','“Hoposois opheilō kai logisōmai tous tokous.”\\NKimlere borçlu olduğumu göreyim ve faizleri hesaplayayım.',"Aristofanes · Bulutlar"),
     quote("Psychōn sophōn tout' esti",'yeridir','“Psychōn sophōn tout’ esti phrontistērion.”\\NBurası bilge ruhların düşünce yeridir.',"Aristofanes · Bulutlar (94. dize)"),
     quote("Aerobatō kai periphronō ton",'düşünüyorum','“Aerobatō kai periphronō ton hēlion.”\\NHavada yürüyor ve Güneş üzerine düşünüyorum.',"Aristofanes · Bulutlar (225. dize)"),
     quote("Autos men oun sautō",'sensin','“Autos men oun sautō sy toutōn aitios.”\\NBunların başına gelmesinin sorumlusu bizzat sensin.',"Aristofanes · Bulutlar (1454. dize)")]
music=[('h',0),('m1',cards[0][2]),('m0',cards[2][2]),('m2',cards[3][2]),('m0',cards[5][2]),('m1',cards[7][2]),('m2',cards[8][2]),('m0',cards[9][2]),('m1',cards[11][2]),('h',cards[13][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Kesinlikle. Bugün Aristofanes'in Bulutlar"),ttext="ARİSTOFANES\\NBULUTLAR",total=TOTAL,anim={},jen=find("Milattan önce beşinci yüzyıl.")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(c[2]) for c in cards],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
