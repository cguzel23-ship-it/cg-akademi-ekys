import json,re
src=open('shots.py').read().split('if __name__')[0]; exec(src)
s=open('Hiciv24_MarkTwain_senaryo.md').read()
ERA=", authentic small-town America in the 1890s, lit only by daylight, oil lamps, candles or gas lamps, no modern objects, no electric lights, no cars, no power lines, nobody in modern clothes"
MOD={0,1,3,63,64,65,66,67,97,98,99}
FIX={11:"1830s",13:"1850s",14:"1850s",15:"1860s"}
out=[];i=0
for a,p in S:
    if a not in s: continue
    p=re.sub(r" \((Edward Richards|Mary Richards|Reverend Burgess)\)","",p)
    e="" if i in MOD else ERA.replace("1890s",FIX.get(i,"1890s"))
    out.append(p+e+ST); i+=1
print(len(out)); json.dump(out,open('prompts_v2.json','w'),ensure_ascii=False,indent=0)
for j in sorted(MOD): print(j,out[j][:90])
