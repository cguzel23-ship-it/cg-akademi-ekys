#!/bin/bash
cd /home/claude/hvwork/hv/b42; mkdir -p ed/seg
while [ ! -f ed/stopbg ]; do
python3 - <<'P'
import json,os,subprocess
S=json.load(open('ed/sub.json'))
for i,s in enumerate(S):
    if os.path.exists(f'ed/seg/s{i:03d}.mp4') and os.path.getsize(f'ed/seg/s{i:03d}.mp4')>0: continue
    if s['kind']=='img' and not os.path.exists(f"img/img_{s['img']:03d}.jpg"): continue
    subprocess.run(['bash','ed/render_shot.sh',str(i)])
P
sleep 60; ./proc.sh >/dev/null 2>&1
done
