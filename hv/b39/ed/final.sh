#!/bin/bash
# final assembly: mix audio, burn subs, insert jenerik after hook
set -e
cd /home/claude/hvw/hv/b39
J=$(python3 -c "import json;print(json.load(open('ed/plan.json'))['jen'])")
# audio mix: bed normalized quiet + ducked under voice
[ -s ed/mix.flac ] || ffmpeg -v error -y -i ed/voice.wav -i ed/bed.wav -filter_complex \
"[1:a]loudnorm=I=-38:TP=-8,aformat=channel_layouts=stereo[b];[0:a]aformat=channel_layouts=stereo,asplit[v][sc];[b][sc]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=600[bd];[v][bd]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5,aresample=48000[a]" \
-map "[a]" -c:a flac ed/mix.flac
JEN=/home/claude/hvw/hv/brand/HV_jenerik_5sn_isik.mp4
ffmpeg -v error -y -f concat -safe 0 -i ed/list.txt -i ed/mix.flac -i $JEN -filter_complex \
"[0:v]setsar=1,ass=ed/subs.ass:fontsdir=/usr/share/fonts/truetype/google-fonts,setsar=1,split=2[x1][x2];[x1]trim=0:$J,setpts=PTS-STARTPTS[v1];[x2]trim=start=$J,setpts=PTS-STARTPTS[v2];\
[2:v]scale=1920:1080,fps=25,format=yuv420p,setsar=1[v3];\
[1:a]asplit=2[y1][y2];[y1]atrim=0:$J,asetpts=PTS-STARTPTS[a1];[y2]atrim=start=$J,asetpts=PTS-STARTPTS[a2];[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.6[a3];\
[v1][a1][v3][a3][v2][a2]concat=n=3:v=1:a=1[v][a]" \
-map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 23 -c:a aac -b:a 192k -movflags +faststart final.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4
