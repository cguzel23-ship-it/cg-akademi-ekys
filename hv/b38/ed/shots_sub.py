import json,math,subprocess
P=json.load(open('ed/plan.json')); FPS=25
NIGHT=set()
moves=['in','out','lr','rl','in_tl','in_br','out','in']
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
sub=[];mi=0
for img,a,b in P['spans']:
    an=P['anim'].get(str(img))
    if an:
        import os
        f=f'anim/{an}.mp4'
        if os.path.exists(f):
            d=min(dur(f)-0.3,b-a,9.0)
            sub.append(dict(kind='anim',file=f,t0=a,t1=a+d,first=True,last=(a+d>=b-0.05),img=img)); a=a+d
    d=b-a
    if d<0.3:
        sub[-1]['t1']=b; sub[-1]['last']=True; continue
    n=max(1,math.ceil(d/9.5))
    for q in range(n):
        sub.append(dict(kind='img',img=img,t0=a+d*q/n,t1=a+d*(q+1)/n,mv=moves[mi%8],first=(q==0 and not an),last=q==n-1,night=img in NIGHT)); mi+=1
for s in sub: s['f0']=round(s['t0']*FPS); s['f1']=round(s['t1']*FPS); s['n']=s['f1']-s['f0']
json.dump(sub,open('ed/sub.json','w')); print(len(sub),sum(s['n'] for s in sub)/FPS, sum(s['kind']=='anim' for s in sub))
