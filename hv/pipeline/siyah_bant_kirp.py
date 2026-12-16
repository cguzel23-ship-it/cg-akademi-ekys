import sys,glob,numpy as np
from PIL import Image
def edge(m,L):
    t=0
    while t<L*0.2 and m[t]<16: t+=1
    b=0
    while b<L*0.2 and m[L-1-b]<16: b+=1
    return t,b
for f in sorted(glob.glob(sys.argv[1])):
    im=Image.open(f);W,H=im.size; a=np.asarray(im.convert('L')).astype(int)
    t,b=edge(np.percentile(a,98,axis=1),H); l,r=edge(np.percentile(a,98,axis=0),W)
    if max(t,b,l,r)<6: continue
    x0,x1,y0,y1=(l+4 if l>5 else 0),W-(r+4 if r>5 else 0),(t+4 if t>5 else 0),H-(b+4 if b>5 else 0)
    w,h=x1-x0,y1-y0
    if w/h>16/9: nw=int(h*16/9); x0+=(w-nw)//2; w=nw
    else: nh=int(w*9/16); y0+=(h-nh)//2; h=nh
    im.crop((x0,y0,x0+w,y0+h)).resize((1376,774),Image.LANCZOS).save(f,quality=92); print(f[-11:],t,b,l,r)
