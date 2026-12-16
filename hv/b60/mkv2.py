import json,re
exec(open('shots.py').read().split('if __name__')[0])
KEY=sorted(P)
TAIL=", no modern objects, no computers, no screens, no cars, nobody in modern clothes"
EK=", authentic {} setting and clothing"+TAIL
DEF="1530s Renaissance French"
DON={k:None for k in (173,175,177,179,181,183,189,237,240,241,242)}
DON.update({13:"1490s French",15:"1490s French",243:"2nd-century Roman"})
DUZ={173:"a modern university psychology office with a researcher reviewing printed papers, contemporary",
181:"an entrepreneur in a contemporary office looking away from a worried colleague who holds a falling line chart"}
for k in list(DON)+list(DUZ): assert k in P,k
DUZ[240]="an empty modern classroom with an old Renaissance book lying on the front desk, city skyline through the window"
SETT=", early-16th-century Renaissance France setting"; assert SETT in ST
out=[]
for k in KEY:
    p=DUZ.get(k,P[k]).replace("fictional ",""); era=DON.get(k,DEF)
    out.append(p+(EK.format(era) if era else "")+(ST if era and "French" in era else ST.replace(SETT,"")))
json.dump(out,open('prompts_v2.json','w'),ensure_ascii=False,indent=0)
pos=-1
for a,_ in S:
    j=s.find(a,pos+1); assert j>=0,a; pos=j
print(len(out),'ok')
