import subprocess,numpy as np,json,sys
from PIL import Image,ImageDraw
SRC,OUT=sys.argv[1],sys.argv[2]
W,H=540,960; fs=W*H*3
def frame(t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',SRC,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(H,W,3).astype(float)
S=frame(218.0); Pm=frame(215.3); Nm=frame(222.6)
X0,Y0,WW,HH=45,30,450,690; S4=4
BX=json.load(open('/tmp/vv/boxes.json'))['trep_fr']
im=Image.open('/tmp/vv/n_result_fr.png').convert('RGB').resize((WW*S4,HH*S4),Image.LANCZOS); d=ImageDraw.Draw(im); x,y,w,h=BX; pad=4
d.rounded_rectangle([(x-pad)*S4,(y-pad)*S4,(x+w+pad)*S4,(y+h+pad)*S4],radius=14*S4,outline=(45,91,191),width=3*S4)
im=im.resize((WW,HH),Image.LANCZOS)
newS=S.copy(); newS[Y0:Y0+HH,X0:X0+WW]=np.asarray(im,float)
bx0,by0,bx1,by1=X0+x-10,Y0+int(y)-10,X0+x+w+10,Y0+int(y+h)+10
rg=lambda a:a[by0:by1,bx0:bx1]
dS=rg(newS)-rg(S)
print('diff max',np.abs(dS).max())
def proj(r,base,tgt):
    v=tgt-base; return float(np.clip(((r-base)*v).sum()/max((v*v).sum(),1),0,1))
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','30','-i','-','-i',SRC,'-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf','22','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
i=0
while True:
    b=dec.stdout.read(fs)
    if len(b)<fs: break
    t=i/30; f=np.frombuffer(b,np.uint8).reshape(H,W,3)
    if 215.8<=t<=221.8:
        a=f.astype(float); r=rg(a)
        wt=proj(r,rg(Pm),rg(S)) if t<218 else proj(r,rg(Nm),rg(S))
        a[by0:by1,bx0:bx1]=np.clip(r+wt*dS,0,255); f=a.astype(np.uint8)
    enc.stdin.write(f.tobytes()); i+=1
enc.stdin.close(); enc.wait(); print('ok',i)
