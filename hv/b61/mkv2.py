import json,re
exec(open('shots.py').read().split('if __name__')[0])
KEY=sorted(P)
TAIL=", no modern objects, no computers, no screens, no cars, nobody in modern clothes"
EK=", authentic {} setting and clothing"+TAIL
DEF="2nd-century Roman"
DON={k:None for k in (65,136,141,143,145,147,154,202,204,206,217,218,220,221,222,224,226,228,233,236,240,242,244,245,247,248,249)}
DON.update({139:"early 1970s American university",209:"3rd century BC Carthaginian",207:"3rd century BC Carthaginian",211:"2nd century BC Hellenistic",213:"4th century BC Macedonian",250:"1910s Istanbul"})
DUZ={65:"a modern city traffic jam at night in front of a floodlit ancient Roman arch",
70:"a rich man reading in a curtained litter carried high above a packed street while a poor man is squeezed in the crowd right below it",
85:TR+" receiving a dinner invitation from a household messenger, overjoyed",
141:"a contemporary meeting room where everyone nods while one person hesitates with a doubtful look",
143:"a long table of silent people in a contemporary meeting, all avoiding each other's eyes",
145:"a modern boardroom with a faded ancient Roman council fresco on its wall, executives seated below",
206:"a person in a library choosing between a glossy magazine and a thick civic book, covers blank"}
for k in list(DON)+list(DUZ): assert k in P,k
SETT=", ancient Rome in the early 2nd century AD"; assert SETT in ST
out=[]
for k in KEY:
    p=DUZ.get(k,P[k]).replace("fictional ",""); era=DON.get(k,DEF)
    out.append(p+(EK.format(era) if era else "")+(ST if era==DEF else ST.replace(SETT,"")))
json.dump(out,open('prompts_v2.json','w'),ensure_ascii=False,indent=0)
pos=-1
for a,_ in S:
    j=s.find(a,pos+1); assert j>=0,a; pos=j
print(len(out),'ok')
