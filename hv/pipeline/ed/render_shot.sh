#!/bin/bash
cd /home/claude/hv/bolum34
python3 - "$1" <<'P'
import json,sys,subprocess
i=int(sys.argv[1]); s=json.load(open('ed/sub.json'))[i]; N=s['n']
G="eq=saturation=0.94:contrast=1.05:gamma=1.03"
tail=",vignette=PI/6,noise=alls=3:allf=t"
if s['first']: tail+=",fade=t=in:st=0:d=0.3"
if s['last']: tail+=f",fade=t=out:st={N/25-0.3:.3f}:d=0.3"
tail+=",format=yuv420p"
if s['kind']=='anim':
    vf="scale=1920:1080:flags=lanczos,fps=25,"+G+tail
    cmd=['ffmpeg','-v','error','-y','-i',s['file'],'-an','-vf',vf,'-frames:v',str(N)]
else:
    z0,z1,x0,y0,x1,y1={'in':(1.0,1.18,.5,.5,.5,.5),'out':(1.18,1.0,.5,.5,.5,.5),'lr':(1.12,1.12,.38,.5,.62,.5),'rl':(1.12,1.12,.62,.5,.38,.5),'in_tl':(1.02,1.22,.5,.5,.38,.4),'in_br':(1.02,1.22,.5,.5,.62,.6)}[s['mv']]
    e=f"(1-cos(PI*on/{max(N-1,1)}))/2"; z=f"{z0}+({z1}-{z0})*{e}"
    cx=f"({x0}+({x1}-{x0})*{e})"; cy=f"({y0}+({y1}-{y0})*{e})"
    x=f"max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))"; y=f"max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))"
    vf=f"scale=2880:1620:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={N}:s=1920x1080:fps=25,"+G
    if s['night']: vf+=":eval=frame:brightness='0.018*sin(2*PI*t*1.3)+0.012*sin(2*PI*t*3.7+1)'"
    vf+=tail
    cmd=['ffmpeg','-v','error','-y','-loop','1','-framerate','25','-i',f"img/img_{s['img']:03d}.jpg",'-vf',vf,'-frames:v',str(N)]
cmd+=['-c:v','libx264','-preset','veryfast','-crf','21','-r','25',f'ed/seg/s{i:03d}.mp4']
r=subprocess.run(cmd,capture_output=True,text=True); print(i,N,r.returncode,r.stderr[-200:])
P
