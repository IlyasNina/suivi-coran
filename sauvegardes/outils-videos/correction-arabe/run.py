import sys,subprocess,numpy as np,cv2,time,json
sys.path.insert(0,'/tmp/vfix')
from proc import Proc
from txt import build
SRC,OUT,SC,MODE=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4]
LIMIT=int(sys.argv[5]) if len(sys.argv)>5 else None
FPS=30; W,H=540,960
CI=np.load('/tmp/vfix/cur_img.npy'); CM=np.load('/tmp/vfix/cur_mask.npy')
CG=cv2.cvtColor(CI,cv2.COLOR_RGB2GRAY); CMu=(CM*255).astype(np.uint8)
def cursor(orig):
    g=cv2.cvtColor(orig,cv2.COLOR_RGB2GRAY)
    r=cv2.matchTemplate(g,CG,cv2.TM_SQDIFF,mask=CMu); mv,_,ml,_=cv2.minMaxLoc(r)
    return ml if mv/CM.sum()<350 else None
P=Proc(SC,thr=0.86)
PL=Proc(SC,thr=0.86,do_rows=False,do_lv=True) if MODE=='main' else None
TPS=build(1.05) if MODE=='main' else []
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**8)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',SRC,'-map','0:v','-map','1:a','-c:a','copy','-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
i=0; log={}; t0=time.time()
while True:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    fr=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); orig=fr.copy(); t=i/FPS; n=0
    if MODE!='main' or 13.0<=t<=57.5: n+=P(fr)
    if PL is not None and 125<=t<=240: n+=PL(fr)
    if TPS and 90<=t<=240: n+=sum(tp(fr) for tp in TPS)
    if n:
        c=cursor(orig)
        if c is not None:
            x,y=c; h,w=CM.shape; fr[y:y+h,x:x+w][CM]=orig[y:y+h,x:x+w][CM]
        log[i]=n
    enc.stdin.write(fr.tobytes()); i+=1
    if i%300==0: print(i,round(time.time()-t0),len(log),flush=True)
    if LIMIT and i>=LIMIT: break
enc.stdin.close(); enc.wait(); dec.kill()
json.dump(log,open(OUT+'.log.json','w')); print('done',i,len(log),round(time.time()-t0))
