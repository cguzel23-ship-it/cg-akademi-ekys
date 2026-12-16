import json,re
exec(open('shots.py').read().split('if __name__')[0])
KEY=sorted(P)
TAIL=", no modern objects, no computers, no screens, no cars, nobody in modern clothes"
EK=", authentic {} setting and clothing"+TAIL
DEF="1910s Ottoman Istanbul"; US5="early 1950s American university"
DON={k:None for k in (75,94,125,131,133,143,153,159,161,163,167,169,171,173,176,178,179)}
DON.update({11:"1880s Anatolian",17:"1911 Thessaloniki",23:"1912 Balkan winter",30:"1908 Istanbul",32:"1908 Istanbul",79:US5,81:US5,83:US5,85:US5,127:"1990s American university",129:None,180:"1880s provincial Russian"})
DUZ={94:"a hand holding a phone glowing in a dark room, soft coloured light fading on the person's face, contemporary",
129:"chalk bars of unequal height drawn on a classroom chalkboard, a teacher's hand adding the last one, contemporary",
153:"a modern classroom seen through the open door of an old village schoolroom",
161:"a modern influencer speaking confidently to a camera on a tripod in a small bright studio"}
for k in list(DON)+list(DUZ): assert k in P,k
SETT=", late Ottoman Istanbul around 1908-1920"; HAT=", men in bowler hats, straw boaters, flat caps or bare heads"; assert SETT in ST and HAT in ST
out=[]
for k in KEY:
    p=DUZ.get(k,P[k]).replace("fictional ",""); era=DON.get(k,DEF); st=ST
    if era!=DEF and era!="1908 Istanbul": st=st.replace(SETT,"").replace(HAT,"")
    out.append(p+(EK.format(era) if era else "")+st)
json.dump(out,open('prompts_v2.json','w'),ensure_ascii=False,indent=0)
pos=-1
for a,_ in S:
    j=s.find(a,pos+1); assert j>=0,a; pos=j
print(len(out),'ok')
