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
cards=[('LA BRÈDE · 18 OCAK 1689','Montesquieu doğuyor',find("On sekiz Ocak, bin altı")),
('İSİMSİZ BİR KİTAP','Amsterdam · 1721',find("Bin yedi yüz yirmi bir yılında İran")),
('USBEK VE RICA',"İsfahan'dan Paris'e",find("Başlıca iki karakterimiz Usbek")),
('BÜYÜK BÜYÜCÜ','24. mektup',find("Yirmi dördüncü mektupta Rica, şehrin")),
('MERAKLI PARİS','30. mektup',find("Rica'nın Paris'te karşılaştığı en")),
('NAİF GERÇEKÇİLİK','Ross ve Ward · 1996',find("Sosyal psikologlar Lee Ross")),
('MODA','100. mektup',find("Rica'nın dikkatini çeken başka")),
('KAHVEHANE','36. mektup',find("Şimdi Paris'in sokaklarından")),
('TROGLODİTLER','11–14. mektuplar',find("Şimdi Paris'ten uzaklaşalım.")),
("İSFAHAN'DAKİ EV",'Kapalı kapılar ardında',find("Usbek'in İsfahan'daki haremi,")),
('ROXANE','161. mektup',find("İşte Usbek bunu çok geç")),
('ORYANTALİZM','Edward Said · 1978',find("Edebiyat araştırmacısı Edward Said,")),
('PARİS · 10 ŞUBAT 1755',"Montesquieu'ye veda",find("Montesquieu, on Şubat bin yedi"))]
def quote(start,last,txt,src):
    t0,i0=find(start,idx=True)
    i1=next(i for i in range(i0,len(words)) if norm(words[i][3])==last)
    return [t0,words[i1][4]+1.6,txt,src]
K="Montesquieu · İran Mektupları (1721) · "
bey=[quote("D'ailleurs ce roi",'büyücüdür',"“D’ailleurs ce roi est un grand magicien.”\\NÜstelik bu kral büyük bir büyücüdür.",K+"24. mektup"),
     quote("Ce magicien s'appelle",'papadır',"“Ce magicien s’appelle le pape.”\\NBu büyücünün adı papadır.",K+"24. mektup"),
     quote("Comment peut-on être",'olabilir',"“Comment peut-on être Persan ?”\\Nİnsan nasıl İranlı olabilir?",K+"30. mektup"),
     quote("Je trouve les caprices",'buluyorum',"“Je trouve les caprices de la mode,\\Nchez les Français, étonnants.”\\NFransızların modadaki değişken heveslerini şaşırtıcı buluyorum.",K+"100. mektup"),
     quote("L'intérêt des particuliers",'bulunur',"“L’intérêt des particuliers se trouve toujours\\Ndans l’intérêt commun.”\\NBireylerin çıkarı her zaman ortak çıkarın içinde bulunur.",K+"12. mektup"),
     quote("J'ai pu vivre",'özgürdüm',"“J’ai pu vivre dans la servitude ;\\Nmais j’ai toujours été libre.”\\NEsaret içinde yaşamış olabilirim ama her zaman özgürdüm.",K+"161. mektup")]
c=[x[2] for x in cards]
music=[('h',0),('m1',c[0]),('m0',c[1]),('m2',c[2]),('m0',c[3]),('m1',c[4]),('m0',c[5]),('m2',c[6]),('m1',c[7]),('m0',c[8]),('m2',c[9]),('h',c[10]),('m0',c[11]),('h',c[12])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=min(find("İşte bugün Montesquieu'nün İran"),c[0]-8.3),ttext="MONTESQUIEU\\NİRAN MEKTUPLARI",total=TOTAL,anim={},jen=c[0]-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',[round(x) for x in c],[round(b[0]) for b in bey],[round(b[1]-b[0],1) for b in bey],P['title'],P['jen'])
