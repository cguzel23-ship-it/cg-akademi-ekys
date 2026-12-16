import json,re
exec(open('shots.py').read().split('if __name__')[0])
KEY=sorted(P)
TAIL=", no modern objects, no computers, no screens, no cars, nobody in modern clothes"
E=", authentic {} setting and clothing"+TAIL
DEF="mid-1920s Moscow"; W60="early 1960s American university"
DON={12:"1890s Kiev",14:"1890s Kiev",16:"1916 Kiev",17:"1917 rural Russian",18:"1917 Russian",28:"1960s Western European",29:"1980s Moscow",30:"1940 Moscow",
152:W60,154:W60,156:W60,158:W60,164:None,168:None,170:None,188:None,232:None,234:None,236:None,237:None,239:None,10:None}
DUZ={28:"an old printing press in a small printshop, stacks of blank pages drying",
96:"an antique anatomical engraving of a human brain in an open old book on a wooden desk, soft light",
154:"a small child watching through a window as an adult plays with an inflatable clown toy",
156:"a small child playfully imitating an adult beside an inflatable clown toy in a playroom",
152:"a university psychology playroom with toys on shelves and an inflatable clown toy, empty",
168:"a glass double helix sculpture beside an old framed family photograph on a desk, faces blurred",
208:"two police officers in plain grey 1925 greatcoats and an investigator in a black coat with "+SHV+" at an apartment door",
238:"twelve antique chairs in a row in an old auction hall, comic mood"}
for k in list(DON)+list(DUZ): assert k in P,k
out=[]
for k in KEY:
    p=DUZ.get(k,P[k]); era=DON.get(k,DEF)
    p=p.replace("fictional ","")
    out.append(p+(E.format(era) if era else "")+ST)
json.dump(out,open('prompts_v2.json','w'),ensure_ascii=False,indent=0)
s0=s;pos=-1
for a,_ in S:
    j=s0.find(a,pos+1); assert j>=0,a; pos=j
print(len(out),'ok')
