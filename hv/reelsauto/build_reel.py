#!/usr/bin/env python3
# build_reel.py cfg.json : fast-paced vertical reel with subs, music, vertical jenerik
import json,sys,subprocess,re,os
cfg=json.load(open(sys.argv[1])); os.chdir(cfg['dir'])
FPS=30; SP=cfg.get('speed',1.08)
JEN='/home/claude/hv/jen/HV_jenerik_dikey.mp4'
# speed voice
subprocess.run(['ffmpeg','-v','error','-y','-i',cfg['voice'],'-af',f'atempo={SP},aresample=48000','-ac','1','vfast.wav'],check=True)
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','vfast.wav'],capture_output=True,text=True).stdout)
o=subprocess.run(['ffmpeg','-hide_banner','-i','vfast.wav','-af','silencedetect=n=-35dB:d=0.22','-f','null','-'],capture_output=True,text=True).stderr
S=[float(x) for x in re.findall(r'silence_start: ([0-9.]+)',o)];E=[float(x) for x in re.findall(r'silence_end: ([0-9.]+)',o)]
sil=list(zip(S,E+[dur]*(len(S)-len(E))))
# speech regions
reg=[];t=0
for a,b in sil:
    if a>t+0.05: reg.append((t,a))
    t=b
if dur>t+0.05: reg.append((t,dur))
# phrases
txt=cfg['script']
ph=[p.strip() for p in re.split(r'(?<=[.,;:?!…])\s+',txt) if p.strip()]
L=sum(len(p) for p in ph); RT=sum(b-a for a,b in reg)
def t_at(frac):
    x=frac*RT
    for a,b in reg:
        if x<=b-a: return a+x
        x-=b-a
    return reg[-1][1]
cues=[];c=0
for p in ph:
    s=t_at(c/L); c+=len(p); e=t_at(c/L); cues.append([s,e,p])
# merge tiny cues
m=[]
for s,e,p in cues:
    if m and (len(p)<14 or len(m[-1][2])<10) and len(m[-1][2])+len(p)<44: m[-1][1]=e; m[-1][2]+=' '+p
    else: m.append([s,e,p])
cues=m
last=cues[-1]; JS=max(last[0]-0.6,cues[-2][1]); TOT=JS+5.0
cues=cues[:-1]
# visuals
imgs=cfg['images']; n=len(imgs)
ID=0.0
if cfg.get('intro'):  # Flow acilis klibi: sesi atilir, ilk saniyeleri kaplar
    ID=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',cfg['intro']],capture_output=True,text=True).stdout)
    ID=min(ID,JS*0.4)
    subprocess.run(['ffmpeg','-v','error','-y','-i',cfg['intro'],'-an','-t',f'{ID:.3f}','-vf',f'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps={FPS},eq=saturation=0.97:contrast=1.05,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','_qi.mp4'],check=True)
    ID=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','_qi.mp4'],capture_output=True,text=True).stdout)
per=(JS-ID)/n
moves=[("1.0+0.30*T","0.5","0.5"),("1.26","0.33+0.34*T","0.5"),("1.30-0.30*T","0.5","0.45"),("1.26","0.5","0.64-0.26*T"),("1.0+0.32*T","0.62","0.38"),("1.26","0.67-0.34*T","0.5")]
parts=['_qi.mp4'] if ID else [];mi=0
for i,im in enumerate(imgs):
    a=i*per; d=per
    CL=cfg.get('clips',{}).get(str(i))
    if CL:  # Flow animasyon klibi: yavaslatilmis klip, kalan sure gorselle
        cdur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',CL],capture_output=True,text=True).stdout)
        sp=cfg.get('clip_slow',0.75); cd=min(d,cdur/sp)
        out=f'_q{len(parts):02d}.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-i',CL,'-an','-vf',f'setpts=PTS/{sp},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps={FPS},eq=saturation=0.97:contrast=1.05,format=yuv420p','-t',f'{cd:.3f}','-c:v','libx264','-preset','veryfast','-crf','19','-r',str(FPS),out],check=True)
        parts.append(out); d=d-cd
        if d<0.4:
            continue
    k=max(1,round(d/2.5))
    for q in range(k):
        nf=round(d/k*FPS); z,cx,cy=moves[mi%6]; mi+=1; T=f"(on/{nf})"
        vf=(f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=2160:3840,"
            f"zoompan=z='{z.replace('T',T)}':x='max(0,min(iw-iw/zoom,({cx.replace('T',T)})*iw-iw/zoom/2))':y='max(0,min(ih-ih/zoom,({cy.replace('T',T)})*ih-ih/zoom/2))':d={nf}:s=1080x1920:fps={FPS},"
            f"eq=saturation=0.97:contrast=1.05,format=yuv420p")
        if cfg.get('stopmotion'):  # kesme kagit hissi: 12 fps adim, hafif sallanma
            vf=vf.replace('s=1080x1920','s=1140x2027').replace(',format=yuv420p',f",fps=12,rotate='0.008*sin(2*PI*t*0.55+{q})':fillcolor=black,crop=1080:1920,fps={FPS},format=yuv420p")
        out=f'_q{len(parts):02d}.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i',im,'-vf',vf,'-frames:v',str(nf),'-c:v','libx264','-preset','veryfast','-crf','19','-r',str(FPS),out],check=True)
        parts.append(out)
subprocess.run(['ffmpeg','-v','error','-y','-i',JEN,'-an','-vf',f'fps={FPS},format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','_pj.mp4'],check=True)
parts.append('_pj.mp4')
open('_list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','_list.txt','-c','copy','_v.mp4'],check=True)
def ts(t): return f"0:{int(t//60):02d}:{t%60:05.2f}"
def wrap(s):
    w=s.split()
    if len(s)<=26: return s
    best=None
    for i in range(1,len(w)):
        a=' '.join(w[:i]);b=' '.join(w[i:]);sc=abs(len(a)-len(b))
        if best is None or sc<best[0]: best=(sc,a+'\\N'+b)
    return best[1]
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Poppins,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,1,0,0,0,100,100,0,0,1,5,2,2,70,70,560,1
Style: Hook,Poppins,70,&H0000D7FF,&H00FFFFFF,&H00000000,&H90000000,1,0,0,0,100,100,0,0,1,6,2,2,70,70,560,1
Style: Tag,Poppins,40,&H0000D7FF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,4,0,1,3,1,8,60,60,150,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[f"Dialogue: 1,{ts(0)},{ts(JS)},Tag,,0,0,0,,{cfg.get('tag','BU DUYGUNUN BİR ADI VAR')}"]
for i,(s,e,p) in enumerate(cues):
    ev.append(f"Dialogue: 0,{ts(s)},{ts(min(e+0.25,JS,cues[i+1][0]-0.02 if i+1<len(cues) else JS))},{'Hook' if i<cfg.get('hookn',2) else 'Sub'},,0,0,0,,{{\\fad(60,60)}}{wrap(p)}")
if cfg.get('style')=='kart':
    # kitUP benzeri: koyu kutulu altyazi, sari vurgu, sari baslik bandi
    hdr=hdr.split('Style: Sub')[0]+"""Style: Sub,Poppins,64,&H00FFFFFF,&H00FFFFFF,&H26141414,&H00000000,1,0,0,0,100,100,0,0,3,16,0,2,90,90,300,1
Style: Ban,Poppins,80,&H00141414,&H00141414,&H0000D7FF,&H00000000,1,0,0,0,100,100,1,0,3,20,0,8,70,70,250,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    V=[w.lower() for w in cfg.get('vurgu',[])]
    def hl(t):
        out=[]
        for w in t.split(' '):
            k=re.sub(r'[^\wçğıöşüâîû]','',w.lower())
            out.append('{\\c&H0000D7FF&}'+w+'{\\c&HFFFFFF&}' if any(k.startswith(v) for v in V) else w)
        return ' '.join(out)
    ev=[]
    TU=lambda x:x.replace('i','İ').replace('ı','I').upper()
    bt=TU(cfg.get('banner',cfg.get('tag','')))
    if bt: ev.append(f"Dialogue: 2,{ts(0)},{ts(min(3.2,JS))},Ban,,0,0,0,,{{\\fad(120,150)}}{bt}")
    kb=cfg.get('kavram_banner')
    for i,(s_,e_,p_) in enumerate(cues):
        e2=min(e_+0.25,JS,cues[i+1][0]-0.02 if i+1<len(cues) else JS)
        ev.append(f"Dialogue: 0,{ts(s_)},{ts(e2)},Sub,,0,0,0,,{{\\fad(60,60)}}{hl(wrap(p_))}")
        if kb and kb[0].lower() in p_.lower():
            ev.append(f"Dialogue: 2,{ts(s_)},{ts(min(s_+3.5,JS))},Ban,,0,0,0,,{{\\fad(120,150)}}{TU(kb[1])}"); kb=None
open('_subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
mv=cfg.get('mvol',0.30)
fc=(f"[0:v]ass=_subs.ass:fontsdir=/usr/share/fonts/truetype/google-fonts[v];"
    f"[1:a]aformat=channel_layouts=stereo,volume='if(gte(t,{JS:.2f}),{cfg.get('endboost',2.2)},1)':eval=frame,apad=whole_dur={TOT},asplit[vo][sc];"
    f"[3:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start={cfg.get('mstart',0)},asetpts=PTS-STARTPTS,aloop=loop=-1:size=2e9,atrim=0:{TOT},volume={mv},afade=t=in:d=1,afade=t=out:st={TOT-2.5}:d=2.5[m];"
    f"[m][sc]sidechaincompress=threshold=0.04:ratio=4:attack=30:release=500[md];"
    f"[2:a]aresample=48000,volume=0.16,adelay={int(JS*1000)}|{int(JS*1000)},apad=whole_dur={TOT}[j];"
    f"[vo][md][j]amix=inputs=3:normalize=0:duration=first,atrim=0:{TOT},loudnorm=I=-14:TP=-1.5[a]")
subprocess.run(['ffmpeg','-v','error','-y','-i','_v.mp4','-i','vfast.wav','-i',JEN,'-i',cfg['music'],'-filter_complex',fc,
 '-map','[v]','-map','[a]','-t',str(TOT),'-c:v','libx264','-preset','medium','-crf','21','-c:a','aac','-b:a','192k','-movflags','+faststart',cfg['out']],check=True)
for p in parts+['_v.mp4']: os.remove(p)
print('OK',cfg['out'],round(TOT,1),len(parts)-1,'shots',len(cues),'cues')
