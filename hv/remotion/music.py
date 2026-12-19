# Original plucked-string (oud-like) loop in a Hicaz-flavoured scale, Karplus-Strong synthesis + soft drum (def). Free, no samples.
import numpy as np, wave, sys
SR=48000; dur=float(sys.argv[1]) if len(sys.argv)>1 else 60
rng=np.random.default_rng(7)
def pluck(f,d,amp=0.5,bright=0.5):
    n=int(SR*d); N=int(SR/f); buf=rng.uniform(-1,1,N)*amp; out=np.zeros(n)
    for i in range(n):
        out[i]=buf[i%N]; buf[i%N]=0.5*(buf[i%N]+buf[(i+1)%N])*(0.996-0.004*(1-bright))
    return out
def env(n,a=0.005,r=0.3):
    e=np.ones(n); A=int(a*SR); e[:A]=np.linspace(0,1,A); R=min(n,int(r*SR)); e[-R:]*=np.linspace(1,0,R); return e
base=146.83 # D3
hicaz=[0,1,4,5,7,8,10,12]  # D Eb F# G A Bb C D
f=lambda k,o=0: base*2**((hicaz[k%8]+12*(k//8)+12*o)/12)
bpm=84; beat=60/bpm
melody=[(0,1),(2,.5),(3,.5),(4,1),(3,.5),(2,.5),(1,1),(0,1),(4,1),(5,.5),(4,.5),(3,1),(2,1),(1,.5),(2,.5),(0,2)]
out=np.zeros(int(SR*(dur+2)))
t=0.0
while t<dur:
    for k,b in melody:
        if t>=dur: break
        d=b*beat; s=pluck(f(k,1),min(d*1.6,2.0),0.35); i=int(t*SR); out[i:i+len(s)]+=s[:len(out)-i]
        t+=d
# bass drone + def
tt=np.arange(len(out))/SR
out+=0.05*np.sin(2*np.pi*base/2*tt)*(0.6+0.4*np.sin(2*np.pi*0.1*tt))
for bi in range(int(dur/beat)):
    i=int(bi*beat*SR); n=int(0.25*SR)
    if bi%4 in (0,2):
        k=np.sin(2*np.pi*70*np.arange(n)/SR)*np.exp(-np.arange(n)/SR*18)*0.35
    else:
        k=rng.uniform(-1,1,n)*np.exp(-np.arange(n)/SR*40)*0.12
    out[i:i+n]+=k[:len(out)-i]
out=out[:int(SR*dur)]
fade=int(SR*2); out[-fade:]*=np.linspace(1,0,fade); out[:int(SR*.5)]*=np.linspace(0,1,int(SR*.5))
out=out/np.max(np.abs(out))*0.8
w=wave.open('music.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
print('ok',dur)
