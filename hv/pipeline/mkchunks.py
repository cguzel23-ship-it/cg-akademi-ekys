import re,json,sys
f=sys.argv[1];s=open(f).read().split('## Kaynak')[0]
L=[]
for m in re.finditer(r'^([ZE]): (.*)$',s,re.M):
    t=re.sub(r'\*\*\(.*?\)\*\*','',m.group(2));t=re.sub(r'\[(Rivayet|Söylenti|Tartışmalı)[^\]]*\] ?','',t).strip()
    L.append((m.group(1),t))
B=[]
for a,t in L:
    if B and B[-1][0]==a: B[-1][1]+=' '+t
    else: B.append([a,t])
C=[];cur=[];n=0
for b in B:
    w=len(b[1].split())
    if cur and n+w>230 and b[0]=='Z': C.append(cur);cur=[];n=0
    cur.append(b);n+=w
C.append(cur)
json.dump(C,open('chunks.json','w'),ensure_ascii=False)
print(len(C),[sum(len(x[1].split()) for x in c) for c in C])
