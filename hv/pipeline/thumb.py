import sys
from PIL import Image,ImageDraw,ImageFont
src,out,l1,l2,sub,flip=sys.argv[1:7]
im0=Image.open(src).convert('RGB');W,H=im0.size
import numpy as np
a=np.asarray(im0.convert('L'));r=np.where(a.mean(1)>18)[0];y0,y1=r[0],r[-1]
im=im0.crop((0,y0,W,y1)).resize((1280,720))
if flip=='1': im=im.transpose(Image.FLIP_LEFT_RIGHT)
g=Image.new('L',(1280,720));d=ImageDraw.Draw(g)
for x in range(1280): d.line([(x,0),(x,720)],fill=int(max(0,225*(1-x/760))))
im=Image.composite(Image.new('RGB',(1280,720),(0,0,0)),im,g)
d=ImageDraw.Draw(im);F=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',104);f2=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',44)
y=170
for t in [l1,l2]:
    d.text((60,y),t,font=F,fill=(255,210,40),stroke_width=5,stroke_fill=(0,0,0));y+=125
d.text((64,y+20),sub,font=f2,fill=(255,255,255),stroke_width=3,stroke_fill=(0,0,0))
im.save(out,quality=92)
