cd /home/claude/hv/bolum34
N=$(python3 -c "import json;print(len(json.load(open('ed/sub.json'))))")
seq 0 $((N-1)) | xargs -P2 -I{} sh -c '[ -s ed/seg/s$(printf %03d {}).mp4 ] || bash ed/render_shot.sh {}' > ed/render.log 2>&1
python3 -c "
import json;n=len(json.load(open('ed/sub.json')))
open('ed/list.txt','w').write(''.join(f\"file 'seg/s{i:03d}.mp4'\n\" for i in range(n)))"
touch ed/render.done
