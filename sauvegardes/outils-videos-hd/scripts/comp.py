import sys,json,subprocess; sys.path.insert(0,'/tmp/aud')
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
W,H=1080,1920
# fond dégradé (couleurs relevées sur la vidéo actuelle)
top=np.array([187,216,202],float); mid=np.array([213,224,209],float); bot=np.array([240,230,206],float)
y=np.linspace(0,1,H)[:,None,None]
g=np.where(y<0.5, top+(mid-top)*(y/0.5), mid+(bot-mid)*((y-0.5)/0.5)).astype(np.uint8)
bg=Image.fromarray(np.repeat(g,W,axis=1)).convert('RGBA')
# téléphone
ph=Image.open('/tmp/hdt/home.png').convert('RGBA'); px,py=90,60
def rr(size,r):
    m=Image.new('L',size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,size[0]-1,size[1]-1],r,fill=255); return m
sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh); d.rounded_rectangle([px,py+14,px+900,py+1380+14],56,fill=(40,60,50,70)); sh=sh.filter(ImageFilter.GaussianBlur(26)); bg.alpha_composite(sh)
m=rr(ph.size,52); bg.paste(ph,(px,py),m)
# bulle
bx,by,bw,bh=80,1564,920,332
sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh); d.rounded_rectangle([bx,by+8,bx+bw,by+bh+8],56,fill=(40,60,50,55)); sh=sh.filter(ImageFilter.GaussianBlur(16)); bg.alpha_composite(sh)
d=ImageDraw.Draw(bg); d.rounded_rectangle([bx,by,bx+bw,by+bh],56,fill=(251,247,239,255))
d.polygon([(bx+80,by+bh-2),(bx+150,by+bh-2),(bx+112,by+bh+18)],fill=(251,247,239,255))
bg.convert('RGB').save('/tmp/hdt/base.png')
