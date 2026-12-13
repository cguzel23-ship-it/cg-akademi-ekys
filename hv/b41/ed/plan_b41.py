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
cards=[('DUBLİN · 1667','Yetim bir çocuk',find("Otuz Kasım, bin altı")),
('AZİZ PATRICK · 1713','Dekan Swift',find("Bin yedi yüz on üç yılında")),
('KUMAŞ TÜCCARININ MEKTUPLARI','1724 – 1725',find("Bin yedi yüz yirmi dört ve")),
("GÜLİVER'İN GEZİLERİ",'1726',find("Bin yedi yüz yirmi altıda")),
('İRLANDA · 1729','Kıtlık, kira, yoksulluk',find("Bin yedi yüz yirmi dokuz yılına")),
('ANLATICI','Yazar ile maske',find("Burada iki kişiyi birbirinden")),
('AHLAKİ UZAKLAŞMA','Albert Bandura · 1999',find("Psikolog Albert Bandura")),
('REDDEDİLEN ÇÖZÜMLER',"Swift'in gerçek önerileri",find("Şimdi eserin belki de en")),
('TANINABİLİR KURBAN','Small, Loewenstein & Slovic · 2007',find("Şimdi başlangıçta konuştuğumuz rakamlar")),
('DUBLİN · 1745','Bir vasiyet',find("Jonathan Swift, on dokuz Ekim")),
('HÜKÜM','Rakamların arkasındaki hayatlar',find("İnsanları yalnızca ürettikleri"))]
BENT=[("Eserin tam başlığını",None,"Mütevazı Bir Öneri · Dublin, 1729",["İrlanda'daki yoksul insanların çocuklarının","anne babalarına veya ülkelerine yük olmalarını önlemek","ve onları toplum için yararlı hâle getirmek üzere","mütevazı bir öneri."],30),
("Anlatıcı bunun için her",None,"Mütevazı Bir Öneri · 1729",["Her sterlinden beş şilin."],12),
("Toprak sahiplerine kiracılarına",None,"Mütevazı Bir Öneri · 1729",["Toprak sahiplerine kiracılarına karşı","hiç değilse biraz merhamet göstermeyi öğretmek."],11)]
bey=[];last=-1
for a,e,src,lines,nw in BENT:
    t0,i0=find(a,last,idx=True)
    j=min(i0+nw-1,len(words)-1)
    t1=max(words[j][4]+1.2,t0+5.0)
    bey.append([t0-0.2,t1,'\\N'.join(lines),src]); last=t0
music=[('h',0),('m1',cards[0][2]),('m2',cards[3][2]),('m0',cards[5][2]),('m1',cards[6][2]),('m2',cards[8][2]),('h',cards[10][2])]
P=dict(spans=spans,cards=cards,beyit=bey,music=music,title=find("Bugün anlatacağımız hikâye aslında"),ttext="JONATHAN SWIFT · MÜTEVAZI BİR ÖNERİ",total=TOTAL,anim={},jen=find("Otuz Kasım, bin altı")-0.3)
json.dump(P,open('ed/plan.json','w'),ensure_ascii=False)
print(len(spans),'spans',round(TOTAL,1),'s',len(bey),'beyit',[round(b[1]-b[0],1) for b in bey],[round(c[2]) for c in cards])
