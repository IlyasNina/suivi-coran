import json,subprocess,numpy as np,sys,wave
from PIL import Image
SRC='/home/claude/suivi-coran/aide-enseignant-ar.mp4'; FPS=30; GAP=0.15; BG=np.array([251,247,239],np.uint8)
W={int(k):v for k,v in json.load(open('/tmp/en/win.json')).items()}
ch={int(k):v for k,v in json.load(open('/tmp/en/chunks.json',encoding='utf8')).items()}
mot=np.load('/tmp/en/mot.npy'); NP=len(mot)
import wave as _w
D={p:_w.open(f'/tmp/en/a/p{p}.wav').getnframes()/48000 for p in range(1,12)}
def cap(k): return np.asarray(Image.open(f'/tmp/en/caps/{k}.png').convert('RGB').crop((0,0,416,136)))
T=lambda s:int(round(s*FPS))
BND=[0,12.1,29.7,54.5,80.3,114.8,152.3,177.3,192.3,212.3,246.3,None]
ANCH={1:{1:4.0,2:6.9},2:{1:18.2},3:{1:33.3,2:38.9,3:47.9},4:{1:58.4,2:65.4,3:77.4},5:{1:84.3,2:91.3,3:97.3,4:101.8,5:107.8},6:{1:119.8,2:131.3,3:140.3,4:145.3},7:{1:156.3,2:164.3,3:172.3},8:{},9:{1:198.3,2:207.3},10:{1:229.3,2:238.8},11:{1:254.3,2:263.3,3:265.8}}
segs=[]
for p in range(1,12):
    b=W[p]; n=len(ch[p]); f0=T(BND[p-1]); f1=T(BND[p]) if BND[p] else NP
    segs.append(dict(kind='part',dur=D[p]+GAP,src=(f0,f1),audio=(p,0,D[p]),caps=[(b[k],b[k+1]+(GAP if k==n-1 else 0),f'p{p}_{k}') for k in range(n)]))
t=0.0;fc=0
for s in segs:
    s['t0']=t; s['f0']=fc; s['nf']=int(round((t+s['dur'])*FPS))-fc; t+=s['dur']; fc+=s['nf']
TOTAL=fc; print('total',TOTAL,TOTAL/FPS)
CW=[(s['t0']+a,s['t0']+b,k) for s in segs for a,b,k in s['caps']]
CAPS={k:cap(k) for _,_,k in CW}; FD=0.18
def caption_at(t):
    img=None
    for a,b,k in CW:
        if a-0.01<=t<=b+FD:
            al=min(1,max(0,(t-a)/FD))*min(1,max(0,(b+FD-t)/FD))
            if al<=0: continue
            c=CAPS[k].astype(float)
            img=(BG[None,None,:].astype(float)*(1-al)+c*al) if img is None else img*(1-al)+c*al
    return img
SR=48000; aud=np.zeros(int(np.ceil(t*SR))+SR,np.float32)
for s in segs:
    p,a0,a1=s['audio']
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/en/a/p{p}.ogg','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.float32)[int(a0*SR):int(a1*SR)]*0.5; i=int(round(s['t0']*SR)); aud[i:i+len(x)]+=x
aud.tofile('/tmp/en/mix.f32')
import json as _j
m=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','48000','-ac','1','-i','/tmp/en/mix.f32','-af','loudnorm=I=-18:LRA=11:TP=-3.0:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
J=_j.loads(m[m.rindex('{'):m.rindex('}')+1])
LN=f"loudnorm=I=-18:LRA=11:TP=-3.0:measured_I={J['input_i']}:measured_LRA={J['input_lra']}:measured_TP={J['input_tp']}:measured_thresh={J['input_thresh']}:offset={J['target_offset']}:linear=true"
print('loudnorm',LN,flush=True)
def seg_elastic(f0,f1,M):
    N=f1-f0
    if M<=0: return []
    st=mot[f0:f1]<0.15
    if M>=N:
        w=np.where(st,1.0,0.12); w[0]=0
        c=np.cumsum(w)/w.sum()*(M-N); dup=np.diff(np.concatenate([[0],np.floor(c+1e-9)])).astype(int)
        out=[]
        for i in range(N): out+=[f0+i]*(1+dup[i])
        return (out+[f1-1]*M)[:M]
    Dd=N-M; w=np.where(st,1.0,0.05); w[0]=0; w[-1]=0
    c=np.cumsum(w)/w.sum()*Dd; dr=np.diff(np.concatenate([[0],np.floor(c+1e-9)])).astype(int)
    keep=[f0+i for i in range(N) if dr[i]==0][:M]
    return keep+[f1-1]*(M-len(keep))
def seg_map(s):
    p=s['audio'][0]; f0,f1=s['src']; b=W[p]; A=[(0.0,f0)]
    for k,ot in ANCH[p].items():
        nt=b[k]; fo=T(ot)
        if nt>A[-1][0]+0.3 and fo>A[-1][1]+3: A.append((nt,fo))
    A.append((s['dur'],f1)); idx=[]
    for (t0,fa),(t1,fb) in zip(A,A[1:]): idx+=seg_elastic(fa,fb,int(round(t1*FPS))-int(round(t0*FPS)))
    n=s['nf']; return (idx+[f1-1]*n)[:n],A
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**8)
FS=540*960*3; cur_i=-1; cur=None
def getsrc(i):
    global cur_i,cur
    while cur_i<i:
        b=dec.stdout.read(FS)
        if len(b)<FS: break
        cur=np.frombuffer(b,np.uint8).reshape(960,540,3).copy(); cur_i+=1
    return cur
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','30','-i','-','-f','f32le','-ar','48000','-ac','1','-i','/tmp/en/mix.f32','-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf','24','-pix_fmt','yuv420p','-r','30','-movflags','+faststart','-af',LN,'-c:a','aac','-b:a','96k','-shortest',sys.argv[1]],stdin=subprocess.PIPE)
fi=0
for s in segs:
    idx,A=seg_map(s); print(s['audio'][0],[(round(a,1),b) for a,b in A],flush=True)
    for j in range(s['nf']):
        fr=getsrc(idx[j]).copy(); c=caption_at(fi/FPS)
        fr[800:936,62:478]=BG
        if c is not None: fr[800:936,62:478]=np.clip(c+0.5,0,255).astype(np.uint8)
        enc.stdin.write(fr.tobytes()); fi+=1
enc.stdin.close(); enc.wait(); print('done',fi)
json.dump([{k:v for k,v in s.items()} for s in segs],open('/tmp/en/segs.json','w'))
