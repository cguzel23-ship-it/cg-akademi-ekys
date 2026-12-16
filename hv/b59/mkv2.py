import json,re
exec(open('shots.py').read().split('if __name__')[0])
KEY=sorted(P)
TAIL=", no modern objects, no computers, no screens, no cars, nobody in modern clothes"
EK=", authentic {} setting and clothing"+TAIL
DEF="1927 Soviet Russian"; US8="1980s American"
DON={11:"1900s Odessa",13:"1900s Odessa",15:"1910 Odessa",17:"1922 Odessa",31:"1942 Soviet wartime",45:"1927 provincial Russian",47:"1917 Russian",49:"1918 Russian",
123:"1950s American university",183:US8,187:US8,189:US8,231:"16th-century French Renaissance",
0:None,8:None,10:None,29:None,91:None,121:None,127:None,129:None,145:None,185:None,191:None,195:None,197:None,223:None,227:None,228:None,229:None,230:None}
DUZ={28:"an old printing press in a 1928 Moscow printshop with stacks of blank pages drying",
127:"a glossy old fashion photo of a glamorous woman in pearls, face blurred, lying next to a simple everyday breakfast, contrast",
129:"a young person in bed at night looking at a glowing phone, blurred glimmers of jewels and luxury reflected around, modern day",
169:"a crowd of townspeople listening raptly to a speaker on a wooden platform in a town square, hopeful faces",
203:VO+" sitting awake in a dim room with a cold calculating expression, a young man asleep in an armchair behind him, tense mood, empty hands visible",
189:"half-empty theatre seats with a few eager patrons"}
for k in list(DON)+list(DUZ): assert k in P,k
SETT=", late-1920s Soviet setting"; assert SETT in ST
out=[]
for k in KEY:
    p=DUZ.get(k,P[k]).replace("fictional ",""); era=DON.get(k,DEF)
    stil=ST if era==DEF else ST.replace(SETT,"")
    out.append(p+(EK.format(era) if era else "")+stil)
json.dump(out,open('prompts_v2.json','w'),ensure_ascii=False,indent=0)
pos=-1
for a,_ in S:
    j=s.find(a,pos+1); assert j>=0,a; pos=j
print(len(out),'ok')
