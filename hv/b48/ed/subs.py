import json
W=json.load(open('ed/words.json'))['words']; P=json.load(open('ed/plan.json'))
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Poppins,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,3.2,1.5,2,160,160,70,1
Style: Card,Poppins,150,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,6,0,1,4,3,5,0,0,0,1
Style: CardSub,Poppins,52,&H0099E6F2,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,3,0,1,3,2,5,0,0,0,1
Style: Stamp,Poppins,40,&H0000D7FF,&H00FFFFFF,&H00000000,&HA0000000,1,0,0,0,100,100,4,0,3,10,0,7,70,70,60,1
Style: Beyit,Poppins,44,&H0045C8F0,&H00FFFFFF,&H00000000,&H90000000,1,1,0,0,100,100,1,0,3,14,0,8,180,180,90,1
Style: BeySrc,Poppins,30,&H00DDDDDD,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,2,0,1,2,1,8,0,0,0,1
Style: Title,Poppins,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,4,0,1,4,3,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]
# subtitles
groups=[];cur=[]
for i,w in enumerate(W):
    if cur and (w[0],w[1])!=(cur[-1][0],cur[-1][1]): groups.append(cur);cur=[]
    cur.append(w)
    txt=' '.join(x[3] for x in cur)
    if len(cur)>=6 or len(txt)>34 or w[3][-1] in '.?!:…' or (w[3][-1]==',' and len(cur)>=3):
        groups.append(cur);cur=[]
if cur: groups.append(cur)
for gi,g in enumerate(groups):
    a=g[0][4]-0.12; nxt=groups[gi+1][0][4]-0.12 if gi+1<len(groups) else a+3
    b=min(nxt, g[-1][4]+0.9); b=max(b,a+0.6)
    t=' '.join(x[3] for x in g).replace('{','(').replace('}',')')
    ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Sub,,0,0,0,,{t}")
for name,subt,t in P['cards']:
    fs=150
    while len(name)*fs*0.74>1720: fs-=2
    ev.append(f"Dialogue: 3,{ts(t)},{ts(t+3.2)},Card,,0,0,0,,{{\\fad(250,500)\\fs{fs}\\pos(960,470)\\t(0,3200,\\fscx106\\fscy106)}}{name}")
    ev.append(f"Dialogue: 3,{ts(t+0.3)},{ts(t+3.2)},CardSub,,0,0,0,,{{\\fad(300,500)\\pos(960,590)}}{subt}")
for n,t in P.get('stamps',[]):
    ev.append(f"Dialogue: 4,{ts(t)},{ts(t+4.0)},Stamp,,0,0,0,,{{\\fad(250,400)\\pos(70,60)}}{n}")
for t0,t1,txt,src in P.get('beyit',[]):
    import re as _r
    parts=_r.split(r'(?<=[,])\s+',txt,maxsplit=1)
    tx=txt if '\\N' in txt else '\\N'.join(x.strip() for x in parts)
    ev.append(f"Dialogue: 5,{ts(t0)},{ts(t1)},Beyit,,0,0,0,,{{\\fad(300,300)}}{tx}")
# title
tt=P['title']+3.0
ev.append(f"Dialogue: 3,{ts(tt)},{ts(tt+4.5)},Title,,0,0,0,,{{\\fad(600,700)\\pos(960,480)}}"+P.get("ttext",""))
end=P['total']
ev.append(f"Dialogue: 3,{ts(end-3.5)},{ts(end+4)},Title,,0,0,0,,{{\\fad(500,800)\\pos(960,450)}}HİKÂYESİ VAR")
ev.append(f"Dialogue: 3,{ts(end-3.0)},{ts(end+4)},CardSub,,0,0,0,,{{\\fad(500,800)\\pos(960,560)}}Abone ol ▶  Her şeyin bir hikâyesi var")
open('ed/subs.ass','w').write(hdr+'\n'.join(ev)+'\n')
print(len(groups))
