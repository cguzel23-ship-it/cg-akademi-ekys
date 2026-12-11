import json,re,difflib,subprocess
C=json.load(open('chunks.json'))
GAP=0.6
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def norm(w): 
    w=w.lower().replace('i̇','i')
    return re.sub(r"[^0-9a-zçğıöşüâîû]","",w)
off=0;OUT=[]  # list of (chunk,block,wordidx,word,time)
offs=[]
for k,c in enumerate(C):
    d=dur(f'aud/aud_{k}.wav'); offs.append(off)
    # asr words with times
    aw=[];at=[]
    for line in open(f'aud/asr_{k}.txt'):
        m=re.match(r"\s*([0-9.]+)-\s*([0-9.]+) \| (.*)",line)
        if not m: continue
        a,b,t=float(m[1]),float(m[2]),m[3]
        ws=t.split(); L=sum(len(x)+1 for x in ws) or 1; p=0
        for x in ws:
            at.append(a+(b-a)*(p+len(x)/2)/L); aw.append(norm(x)); p+=len(x)+1
    sw=[];meta=[]
    for j,(s,t) in enumerate(c):
        for i,x in enumerate(t.split()):
            sw.append(norm(x)); meta.append((k,j,i,x))
    sm=difflib.SequenceMatcher(None,sw,aw,autojunk=False)
    T=[None]*len(sw)
    for bl in sm.get_matching_blocks():
        for q in range(bl.size): T[bl.a+q]=at[bl.b+q]
    # interpolate
    known=[(i,t) for i,t in enumerate(T) if t is not None]
    if not known or known[0][0]!=0: known=[(0,0.2)]+known
    if known[-1][0]!=len(sw)-1: known.append((len(sw)-1,d-0.3))
    for (i0,t0),(i1,t1) in zip(known,known[1:]):
        for i in range(i0,i1+1): T[i]=t0+(t1-t0)*(i-i0)/max(1,i1-i0)
    for m_,t in zip(meta,T): OUT.append(list(m_)+[round(off+t,3)])
    print(k,len(sw),sum(x is not None for x in [None]),round(len(known)/len(sw),2))
    off+=d+GAP
json.dump({'words':OUT,'offs':offs,'total':off-GAP},open('ed/words.json','w'),ensure_ascii=False)
print('total',off-GAP)
