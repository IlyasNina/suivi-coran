import subprocess,numpy as np,sys,json
from PIL import Image
src,tag=sys.argv[1],sys.argv[2]
W,H=420,140; FPS=10
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-vf',f'fps={FPS},crop={W}:{H}:60:795,format=gray','-f','rawvideo','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.int16)
d=[0]+[float(np.abs(fr[i]-fr[i-1]).mean()) for i in range(1,len(fr))]
ink=[float((f<120).mean()) for f in fr]
segs=[]; cur=None
for i in range(len(fr)):
    if cur is not None and d[i]>1.5:
        if i-cur>=4 and ink[(cur+i)//2]>0.04: segs.append((cur,i))
        cur=None
    if cur is None and d[i]<=1.5: cur=i
if cur is not None: segs.append((cur,len(fr)))
# merge identical neighbours
out=[]
for a,b in segs:
    if out and np.abs(fr[(a+b)//2]-fr[(out[-1][0]+out[-1][1])//2]).mean()<3: out[-1]=(out[-1][0],b)
    else: out.append((a,b))
json.dump([(a/FPS,b/FPS) for a,b in out],open(f'{tag}_segs.json','w'))
print(len(out))
# sheet
n=len(out); cols=3; rows=(n+cols-1)//cols
c=Image.new('L',(cols*W,rows*(H+16)),255)
from PIL import ImageDraw
d2=ImageDraw.Draw(c)
for k,(a,b) in enumerate(out):
    im=Image.fromarray(fr[(a+b)//2].astype(np.uint8)); x=(k%cols)*W; y=(k//cols)*(H+16)
    c.paste(im,(x,y+16)); d2.text((x+4,y+2),f'{k}: {a/FPS:.1f}-{b/FPS:.1f}',fill=0)
c.save(f'{tag}_caps.png')
