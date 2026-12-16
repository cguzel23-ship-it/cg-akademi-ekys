import json,subprocess,numpy as np
SR=44100
def load(f,ch=2):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,ch).copy()
V=[load(f'aud/aud_{k}.wav',1)[:,0] for k in range(len(json.load(open("chunks.json"))))]
gap=np.zeros(int(0.6*SR),np.float32)
voice=np.concatenate(sum([[v,gap] for v in V],[])[:-1])
P=json.load(open('ed/plan.json')); TOTAL=P['total']+4.0
N=int(TOTAL*SR); voice=np.pad(voice,(0,N-len(voice)))
import os
MZ='../reelsauto/muzik/';M={'m0':load(MZ+'pix2.mp3'),'m1':load(MZ+'gemini_tema.mp3'),'m2':load(MZ+'pix3.mp3')}
M['h']=load(MZ+'pixabay_emotional_arabian.mp3')
pos={k:0 for k in M}
bed=np.zeros((N,2),np.float32); XF=int(2.0*SR)
segs=P['music']+[('end',TOTAL)]
for (k,t0),(_,t1) in zip(segs,segs[1:]):
    a=int(t0*SR); b=min(N,int(t1*SR)+XF)
    L=b-a; trk=M[k]; out=np.zeros((L,2),np.float32); filled=0; p=pos[k]
    while filled<L:
        take=min(L-filled,len(trk)-p)
        chunk=trk[p:p+take].copy()
        if filled>0: # crossfade loop seam
            f=min(XF,take); r=np.linspace(0,1,f)[:,None]
            chunk[:f]*=r; out[filled-f:filled]*= (1-r[:min(f,filled)]) if False else 1
        out[filled:filled+take]+=chunk; filled+=take; p+=take
        if p>=len(trk): p=int(4*SR)
    pos[k]=p
    env=np.ones((L,1),np.float32); f=min(XF,L)
    if t0>0: env[:f,0]=np.linspace(0,1,f)
    env[-f:,0]*=np.linspace(1,0,f)
    bed[a:b]+=out*env
for _,_,t in P['cards']:
    a=int((t-1.4)*SR); b=int(t*SR); f=int(0.4*SR)
    bed[a:a+f]*=np.linspace(1,0,f)[:,None]; bed[a+f:b]=0
for t0,t1,_,_ in P.get('beyit',[]):
    a=int((t0-0.6)*SR); b=int((t1+0.4)*SR); f=int(0.5*SR)
    env=np.ones(b-a,np.float32)*0.32; env[:f]=np.linspace(1,0.32,f); env[-f:]=np.linspace(0.32,1,f)
    bed[a:b]*=env[:,None]
# final fade
fo=int(4*SR); bed[-fo:]*=np.linspace(1,0,fo)[:,None]

# ney sesi: küfür yerine
if P.get('ney'):
    d=1.1; n=int(d*SR); tt=np.arange(n)/SR
    f0=587.3*(1+0.006*np.sin(2*np.pi*5.2*tt))
    ph=2*np.pi*np.cumsum(f0)/SR
    tone=0.55*np.sin(ph)+0.18*np.sin(2*ph)+0.07*np.sin(3*ph)
    rng=np.random.default_rng(1); br=rng.standard_normal(n)
    br=np.convolve(br,np.ones(30)/30,'same')*0.9
    env=np.minimum(1,tt/0.12)*np.minimum(1,(d-tt)/0.35)
    ney=((tone+br*0.35)*env*0.22).astype(np.float32)
    a=int((P['ney']-d-0.05)*SR)
    voice[a:a+n]+=ney
def save(x,f,ch):
    p=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac',str(ch),'-i','-','-c:a','pcm_s16le',f],input=x.astype(np.float32).tobytes())
save(voice,'ed/voice.wav',1); save(bed,'ed/bed.wav',2)
print(TOTAL, len(voice)/SR)
