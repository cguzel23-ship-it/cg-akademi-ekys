import json,re
exec(open('shots.py').read().split('if __name__')[0])
s=open('Hiciv25_Bierce_senaryo.md').read().split('## Kaynak')[0]
E=", authentic {} period setting and clothing, lit only by daylight, oil lamps, candles or gas lamps, no modern objects, no electric lights, no cars, nobody in modern clothes"
ERA={11:"1840s Ohio",12:"1850s rural American",13:"1850s American",14:"1861 American",15:"1863 American",16:"1864 American",17:"1860s American",111:"1913",112:"1913",113:"1913"}
for i in [0,4,8,9,10,18,19,20,21,24,25,26,27,28,29,30,33,37,38,39,44,45,50,49,51,52,53,54,55,57,60,61,64,65,71,72,73,76,77,79,101]: ERA.setdefault(i,"1880s American")
out=[];pos=-1;i=0
for a,p in S:
    j=s.find(a,pos+1)
    if j<0: print('skip',a); continue
    pos=j
    p=re.sub(r" ?\(fictional[^)]*\)","",p).replace("floating antique","antique").replace(", comic","")
    out.append(p+(E.format(ERA[i]) if i in ERA else "")+ST); i+=1
json.dump(out,open('prompts_v2.json','w'),ensure_ascii=False,indent=0)
for i,p in enumerate(out): print(i,'*' if 'period setting' in p else ' ',p.split(', authentic')[0].split(', photoreal')[0][:80])
