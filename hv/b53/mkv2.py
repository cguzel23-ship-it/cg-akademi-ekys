import json,re
exec(open('shots.py').read().split('if __name__')[0])
s=open('Hiciv26_Montesquieu_senaryo.md').read().split('## Kaynak')[0]
E=", authentic {} period setting and clothing, lit only by daylight, oil lamps or candles, no modern objects, no electric lights, no cars, nobody in modern clothes"
DEF="early 18th century"
# None = çağdaş/simgesel sahne, dönem eki eklenmez
ERA={"Bugün sosyal medyada":None,"Sosyal psikologlar Lee Ross":None,"Naif gerçekçilik.":None,"Evet. Bu eğilim nedeniyle":None,
"Karşı tarafın yeterince":None,"Ross ve Ward, bu düşünce":None,"Hayır. Naif gerçekçiliği":None,"Bu benzetme yapılabilir.":None,"Evet. İnsanların ellerinde":None,
"Edebiyat araştırmacısı Edward Said":None,"Evet. İyi bir okuyucu":None,"İran Mektupları ise bize":None,"Alışkanlıklarını gerçeklerin":None,
"Geçen bölümlerde Mark Twain":"1890s American","Gelecek bölümde Samuel Butler":"1870s Victorian","Montesquieu, on Şubat bin yedi":"1750s French"}
assert all(any(k==a for a,_ in S) for k in ERA),[k for k in ERA if k not in dict(S)]
FAB=range([a for a,_ in S].index("Şimdi Paris'ten uzaklaşalım."),[a for a,_ in S].index("Geçen bölümlerde Mark Twain"))
out=[];pos=-1
for n,(a,p) in enumerate(S):
    j=s.find(a,pos+1)
    if j<0: raise SystemExit('skip '+a)
    pos=j
    p=re.sub(r" ?\((?:fictional|not a real)[^)]*\)","",p).replace(", comic","").replace("split-feeling scene: ","")
    era=ERA.get(a,"simple ancient Mediterranean" if n in FAB else DEF)
    out.append(p+(E.format(era) if era else "")+ST)
json.dump(out,open('prompts_v2.json','w'),ensure_ascii=False,indent=0)
for i,p in enumerate(out): print(i,'*' if 'period setting' in p else ' ',p.split(', authentic')[0].split(', photoreal')[0][:110])
