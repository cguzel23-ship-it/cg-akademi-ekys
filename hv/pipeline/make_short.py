#!/usr/bin/env python3
"""Hiciv bölümünden dikey Short üretir.
Kullanım: python3 make_short.py <final.mp4 | -> <words.json> <out.mp4> "<üst başlık>" [--start S] [--from-short]
YENİ KURAL (15 Ara, kullanıcı onayı): Short en fazla ~50 sn, TAM DİKEY (9:16 kırpma), SONDA JENERİK YOK.
--from-short: girdi eski düzen short.mp4 ise (ortadaki 1080x820 bandı kırpar).
- final.mp4 yerine '-' verilirse video stdin'den okunur (GitHub parçalarını cat ile birleştirip pipe'la).
- Varsayılan kesit: bölümün açılış kancası (0 s'den başlar), 38–58 s arasında bir cümle sonunda biter.
  --start S verilirse S'den başlar, S+38..S+58 arasında cümle sonunda biter.
- Düzen 1080x1920: bulanık arka plan + ortada 16:9 video (yakılmış altyazılarla) + üstte başlık,
  altta "Tam bölüm kanalda" ; sonunda 5 sn dikey jenerik.
"""
import json, subprocess, sys, os, re, shutil

a = sys.argv[1:]
start = 0.0
from_short = '--from-short' in a
if from_short: a.remove('--from-short')
if '--start' in a:
    i = a.index('--start'); start = float(a[i + 1]); del a[i:i + 2]
# --pan "0:0.25,8.0:0.78" → o saniyeden itibaren kırpma merkezi (0-1, kişinin yatay konumu); yoksa orta
pan = []
if '--pan' in a:
    i = a.index('--pan'); pan = [tuple(map(float, q.split(':'))) for q in a[i + 1].split(',')]; del a[i:i + 2]
src, wj, out, title = a[0], a[1], a[2], a[3]
jen = None  # jenerik kaldırıldı

W = json.load(open(wj))['words']
ends = [w[4] for w in W]
# kelime bitişi ~ sonraki kelimenin başı
cands = []
for k, w in enumerate(W):
    t_end = W[k + 1][4] - 0.05 if k + 1 < len(W) else w[4] + 0.6
    if re.search(r'[.?!…]$', w[3]) and start + 30 <= t_end <= start + 50:
        cands.append(t_end)
end = max(cands) if cands else start + 48
dur = end - start + 0.4

ASS='/tmp/_short.ass'
FONT = '/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'
def ts(t):
    t=max(0,t); return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
seg=[w for w in W if start<=w[4]<end]
lines=[]; i=0
while i<len(seg):
    g=seg[i:i+4]; j=i+len(g)
    for k,w in enumerate(g):
        if re.search(r'[.,?!…;:]$',w[3]): g=g[:k+1]; j=i+k+1; break
    t0=g[0][4]-start; t1=(seg[j][4]-start) if j<len(seg) else end-start
    lines.append(f"Dialogue: 0,{ts(t0)},{ts(t1-0.02)},S,,0,0,0,,"+' '.join(w[3] for w in g))
    i=j
open(ASS,'w').write("""[Script Info]
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Lora,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,3,2,70,70,560,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+"\n".join(lines)+"\n")
def esc(s): return s.replace('\\', '\\\\').replace(':', '\\:').replace("'", "’")
src_crop = "crop=1080:820:0:550," if from_short else "crop=iw:ih*0.84:0:0,"
cx = '0.5'
for t0, c in pan: cx = f"if(gte(t,{t0-0.02:.2f}),{c},{cx})"
CROPX = f"'max(0,min(iw-ih*9/16,({cx})*iw-ih*9/32))'"
vf = (
    f"[0:v]{src_crop}crop=ih*9/16:ih:{CROPX}:0,scale=1080:1920:flags=lanczos,"
    "drawbox=x=0:y=0:w=1080:h=420:color=black@0.45:t=fill,"
    f"drawtext=fontfile={FONT}:text='HİCİV HİKÂYELERİ':fontsize=40:fontcolor=0xC9A45C:x=(w-text_w)/2:y=190:borderw=2:bordercolor=black@0.6,"
    f"drawtext=fontfile={FONT}:text='{esc(title)}':fontsize=62:fontcolor=0xF3E9D7:x=(w-text_w)/2:y=255:borderw=3:bordercolor=black@0.7,"
    f"ass={ASS},setsar=1,fps=30,format=yuv420p[v]"
)
inp = ['-i', 'pipe:0'] if src == '-' else ['-ss', f'{start:.2f}', '-i', src]
pre = [] if src != '-' else []
cmd = ['ffmpeg', '-v', 'error', '-y'] + inp
if src == '-':
    cmd += ['-ss', f'{start:.2f}']
cmd += ['-t', f'{dur:.2f}', '-filter_complex', vf, '-map', '[v]', '-map', '0:a',
        '-af', f'afade=t=out:st={dur-0.5:.2f}:d=0.5', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21',
        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '/tmp/_short_body.mp4']
subprocess.run(cmd, check=True, stdin=sys.stdin.buffer if src == '-' else None)
if jen and os.path.exists(jen):
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', '/tmp/_short_body.mp4', '-i', jen, '-filter_complex',
                    '[1:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[j];[1:a]aresample=48000,aformat=channel_layouts=stereo[ja];'
                    '[0:v][0:a][j][ja]concat=n=2:v=1:a=1[v][a]', '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '192k', out], check=True, stdin=subprocess.DEVNULL)
else:
    shutil.move("/tmp/_short_body.mp4", out)
print('OK', out, round(start, 2), round(end, 2))
