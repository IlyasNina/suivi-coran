import json,subprocess,numpy as np,sys,os,wave
from PIL import Image,ImageDraw
SRC='/home/claude/suivi-coran/aide-ar.mp4'; FPS=30; GAP=0.15; BG=np.array([251,247,239],np.uint8)
W={int(k):v for k,v in json.load(open('/tmp/ar/win.json')).items()}; P={int(k):v for k,v in json.load(open('/tmp/ar/pauses.json')).items()}
ch={int(k):v for k,v in json.load(open('/tmp/ar/chunks2.json',encoding='utf8')).items()}
mot=np.load('/tmp/ar/mot.npy')
def cap(k): return np.asarray(Image.open(f'/tmp/ar/caps/{k}.png').convert('RGB').crop((0,0,416,136)))
# ---------- segments
CUT=W[7][3]
import wave as _w
TD=[_w.open(f'/tmp/ta/a/t{i}.wav').getnframes()/48000 for i in (1,2,3)]
D={p:P[p]['dur'] for p in P}
segs=[]  # dict(kind,dur,src=(f0,f1),audio=(p,a0,a1),caps=[(t0,t1,key)])
def part(p,src,caps_from=0,caps_to=None):
    b=W[p]; n=len(ch[p]) if caps_to is None else caps_to
    return dict(kind='part',dur=D[p]+GAP,src=src,audio=(p,0,D[p]),caps=[(b[k],b[k+1]+(GAP if k==n-1 else 0),f'p{p}_{k}') for k in range(caps_from,n)])
T=lambda s:int(round(s*FPS))
segs.append(part(1,(T(0),T(8.3))))
segs.append(part(2,(T(8.3),T(51.3))))
segs.append(part(3,(T(51.3),T(81.0))))
segs.append(part(4,(T(81.0),T(107.5))))
segs.append(part(5,(T(107.5),T(133.5))))
segs.append(part(6,(T(133.5),T(178.2))))
a7=part(7,(T(178.2),T(191.7)),0,3); a7['dur']=CUT+GAP; a7['audio']=(7,0,CUT); a7['caps'][-1]=(W[7][2],CUT+GAP,'p7_2'); segs.append(a7)
segs.append(dict(kind='tA',dur=TD[0]+1.0,audio=('t1',0,TD[0]),aoff=0.5,caps=[(0.15,TD[0]+0.75,'tA')]))
d7b=D[7]-CUT+GAP
segs.append(dict(kind='p7b',dur=d7b,audio=(7,CUT,D[7]),caps=[(0.0,d7b,'p7_3')]))
segs.append(dict(kind='tB',dur=TD[1]+1.1,audio=('t2',0,TD[1]),aoff=0.55,caps=[(0.15,TD[1]+1.0,'tB')]))
segs.append(dict(kind='tC',dur=144/FPS,audio=('t3',0,TD[2]),aoff=0.45,caps=[(0.15,135/FPS,'tC')]))
b8=part(8,(T(196.07),len(mot))); segs.append(b8)
# global times
t=0.0; fcount=0; starts=[]
for s in segs:
    s['t0']=t; s['f0']=fcount; s['nf']=int(round((t+s['dur'])*FPS))-fcount; t+=s['dur']; fcount+=s['nf']
TOTAL=fcount
print('total',TOTAL,TOTAL/FPS)
# global caption windows
CW=[]
for s in segs:
    for a,b,k in s['caps']: CW.append((s['t0']+a,s['t0']+b,k))
CAPS={k:cap(k) for _,_,k in CW}
FD=0.18
def caption_at(t):
    img=None
    for a,b,k in CW:
        if a-0.01<=t<=b+FD:
            al=min(1,max(0,(t-a)/FD+0.0))*min(1,max(0,(b+FD-t)/FD))
            if al<=0: continue
            c=CAPS[k].astype(float)
            if img is None: img=BG[None,None,:].astype(float)*(1-al)+c*al
            else: img=img*(1-al)+c*al
    return img
# ---------- audio
def rd(p):
    f=f'/tmp/ar/a/p{p}.ogg' if isinstance(p,int) else f'/tmp/ta/a/{p}.ogg'
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32)*0.5
SR=48000
aud=np.zeros(int(np.ceil(t*SR))+SR,np.float32)
for s_ in segs:
    if s_['audio']:
        p,a0,a1=s_['audio']; x=rd(p)[int(a0*SR):int(a1*SR)]
        i=int(round((s_['t0']+s_.get('aoff',0))*SR)); aud[i:i+len(x)]+=x
aud.tofile('/tmp/ar/mix.f32')
import re,json as _j
m=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','48000','-ac','1','-i','/tmp/ar/mix.f32','-af','loudnorm=I=-18:LRA=11:TP=-3.0:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
J=_j.loads(m[m.rindex('{'):m.rindex('}')+1])
LN=f"loudnorm=I=-18:LRA=11:TP=-3.0:measured_I={J['input_i']}:measured_LRA={J['input_lra']}:measured_TP={J['input_tp']}:measured_thresh={J['input_thresh']}:offset={J['target_offset']}:linear=true"
print('loudnorm',LN,flush=True)
# ---------- screens for test block
V='/home/claude/suivi-coran'; BX=json.load(open('/tmp/vv/boxes.json'))
X0,Y0,WW,HH,R=45,30,450,690,30; S=4
m=Image.new('L',(WW*S,HH*S),0); ImageDraw.Draw(m).rounded_rectangle([0,0,WW*S-1,HH*S-1],radius=R*S,fill=255); MASK=m.resize((WW,HH),Image.LANCZOS)
wd='/tmp/vv/w_ar'; told=Image.open(wd+'/told.png').convert('RGB')
def card(shot,box):
    im=Image.open(shot).convert('RGB').resize((WW*S,HH*S),Image.LANCZOS); d=ImageDraw.Draw(im); x,y,w,h=box; pad=4
    d.rounded_rectangle([(x-pad)*S,(y-pad)*S,(x+w+pad)*S,(y+h+pad)*S],radius=14*S,outline=(45,91,191),width=3*S)
    im=im.resize((WW,HH),Image.LANCZOS); out=told.copy(); out.paste(im,(X0,Y0),MASK); return np.asarray(out,float)
prev=np.asarray(Image.open(wd+'/prev.png').convert('RGB'),float); nxt=np.asarray(Image.open(wd+'/next.png').convert('RGB'),float)
ask=np.asarray(Image.open('/tmp/vv/test_ar.png').convert('RGB'),float)
s1=card('/tmp/vv/setup_ar.png',BX['setup_ar'][:4]); s3=card('/tmp/vv/result_ar.png',BX['trep_ar'])
im2=Image.open('/tmp/vv/res2_ar.png').convert('RGB').resize((WW,HH),Image.LANCZOS); s2i=told.copy(); s2i.paste(im2,(X0,Y0),MASK); s2=np.asarray(s2i,float)
mix=lambda a,b,t:a*(1-t)+b*t
fade=lambda a,b:[mix(a,b,(i+1)/10) for i in range(9)]
def still_seq(kind,n):
    if kind=='tA': L=fade(prev,s1)+[s1]*(n-9)
    elif kind=='p7b': L=fade(s1,ask)+[ask]*(n-9)
    elif kind=='tB': L=fade(ask,s2)+[s2]*(n-9)
    elif kind=='tC': L=fade(s2,s3)+[s3]*(n-18)+fade(s3,nxt)
    return [np.clip(x+0.5,0,255).astype(np.uint8) for x in L]
ANCH={1:{0:None,1:3.8},2:{0:8.3,1:11.6,2:18.9,3:21.6,4:24.9,5:27.6,6:31.7,7:41.6,8:45.2},3:{0:51.3,1:54.3,2:56.8,3:60.4,4:65.7,5:69.2,6:74.3,7:79.0},4:{0:81.0,1:84.3,2:89.3,3:94.7,4:101.3,5:105.5},5:{0:107.5,1:117.8,2:120.5,3:122.3,4:123.7,5:127.2,6:130.2},6:{0:133.5,1:135.5,2:138.7,3:143.5,4:148.2,5:150.8,6:153.4,7:158.0,8:161.5,9:167.1,10:171.9,11:174.7},7:{0:178.2,1:180.6,2:189.1},8:{0:None,1:200.1,2:203.8,3:206.9}}
def seg_map(s):
    p=s['audio'][0]; f0,f1=s['src']; b=W[p]
    A=[(0.0,f0)]
    for k,ot in ANCH[p].items():
        if ot is None: continue
        nt=b[k]; fo=T(ot)
        if k==0: A[0]=(0.0,fo) if False else A[0]
        if nt>A[-1][0]+0.3 and fo>A[-1][1]+3: A.append((nt,fo))
    A.append((s['dur'],f1))
    idx=[]
    for (t0,fa),(t1,fb) in zip(A,A[1:]):
        M=int(round(t1*FPS))-int(round(t0*FPS)); idx+=seg_elastic(fa,fb,M)
    n=s['nf']; idx=(idx+[f1-1]*n)[:n]
    return idx,A
def seg_elastic(f0,f1,M):
    N=f1-f0
    if M<=0: return []
    st=mot[f0:f1]<0.15
    if M>=N:
        w=np.where(st,1.0,0.12); w[0]=0
        E=M-N; c=np.cumsum(w)/w.sum()*E; dup=np.diff(np.concatenate([[0],np.floor(c+1e-9)])).astype(int)
        out=[]
        for i in range(N): out+=[f0+i]*(1+dup[i])
        return (out+[f1-1]*M)[:M]
    # compress: drop frames, prefer static ones
    D=N-M; w=np.where(st,1.0,0.05); w[0]=0; w[-1]=0
    c=np.cumsum(w)/w.sum()*D; dr=np.diff(np.concatenate([[0],np.floor(c+1e-9)])).astype(int)
    keep=[f0+i for i in range(N) if dr[i]==0]
    if len(keep)>M: keep=keep[:M]
    return keep+[f1-1]*(M-len(keep))
# ---------- source mapping
def elastic(f0,f1,M):
    N=f1-f0
    st=mot[f0:f1]<0.15
    w=np.where(st,1.0,0.12); w[0]=0
    E=M-N
    idx=[]
    if E<0: raise SystemExit('compress needed')
    c=np.cumsum(w)/w.sum()*E; dup=np.diff(np.concatenate([[0],np.floor(c+1e-9)])).astype(int)
    for i in range(N): idx+= [f0+i]*(1+dup[i])
    idx=idx[:M]+[f1-1]*(M-len(idx))
    return idx
# ---------- render
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**8)
FS=540*960*3
cur_i=-1; cur=None
def getsrc(i):
    global cur_i,cur
    while cur_i<i:
        b=dec.stdout.read(FS)
        if len(b)<FS: break
        cur=np.frombuffer(b,np.uint8).reshape(960,540,3).copy(); cur_i+=1
    return cur
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','30','-i','-','-f','f32le','-ar','48000','-ac','1','-i','/tmp/ar/mix.f32','-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf','24','-pix_fmt','yuv420p','-r','30','-movflags','+faststart','-af',LN,'-c:a','aac','-b:a','96k','-shortest',sys.argv[1] if len(sys.argv)>1 else '/tmp/ar/aide-ar-new.mp4'],stdin=subprocess.PIPE)
fi=0
for s in segs:
    if s['kind']=='part': idx,A=seg_map(s); still=None; print(s['audio'][0],[(round(a,1),b) for a,b in A],flush=True)
    else: still=still_seq(s['kind'],s['nf'])
    for j in range(s['nf']):
        if still is None: fr=getsrc(idx[j]).copy()
        else: fr=still[j].copy()
        tt=fi/FPS
        c=caption_at(tt+0.0)
        fr[800:936,62:478]=BG
        if c is not None: fr[800:936,62:478]=np.clip(c+0.5,0,255).astype(np.uint8)
        enc.stdin.write(fr.tobytes()); fi+=1
        if fi%600==0: print(fi,TOTAL,flush=True)
enc.stdin.close(); enc.wait(); print('done',fi)
json.dump([{k:v for k,v in s.items() if k!='caps'} | {'caps':[list(c) for c in s['caps']]} for s in segs],open('/tmp/ar/segs.json','w'))
