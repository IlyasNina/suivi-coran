import json,subprocess,numpy as np
SRC='/home/claude/suivi-coran/aide-ar.mp4'
ch={int(k):v for k,v in json.load(open('/tmp/ar/chunks2.json',encoding='utf8')).items()}
P=json.load(open('/tmp/ar/pauses.json')); P={int(k):v for k,v in P.items()}
FPS=30; GAP=0.15
# --- motion of old video
raw=subprocess.run(['ffmpeg','-v','error','-i',SRC,'-vf','crop=450:690:45:30,scale=150:230,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,230,150).astype(float)
mot=np.array([0]+[np.abs(a[i]-a[i-1]).mean() for i in range(1,len(a))])
np.save('/tmp/ar/mot.npy',mot)
print('frames',len(a),'static<0.15:',(mot<0.15).mean().round(2),'<0.3',(mot<0.3).mean().round(2))
# --- chunk windows
def windows(p,txt=None,cut=None):
    d=P[p]['dur']; ps=P[p]['pauses']
    lead=ps[0][1] if ps and ps[0][0]<0.05 else 0.0
    tail=ps[-1][0] if ps and ps[-1][1]>d-0.1 else d
    pcs=[ (s+e)/2 for s,e in ps if s>0.05 and e<d-0.1]
    L=[len(c.replace(' ','')) for c in ch[p]]; tot=sum(L)
    b=[max(0,lead-0.15)]; cum=0
    for k in range(len(L)-1):
        cum+=L[k]; t=lead+cum/tot*(tail-lead)
        cand=[(e-s_-0.15*abs((s_+e)/2-t),(s_+e)/2) for s_,e in ps if s_>0.05 and e<d-0.1 and abs((s_+e)/2-t)<=3.0 and (s_+e)/2>b[-1]+0.8]
        if cand: t=max(cand)[1]
        if t<=b[-1]+0.8: t=b[-1]+0.8
        b.append(t)
    b.append(min(d,tail+0.5))
    return b
W={p:windows(p) for p in range(1,9)}
for p in W: print(p,[round(x,1) for x in W[p]])
json.dump(W,open('/tmp/ar/win.json','w'))
