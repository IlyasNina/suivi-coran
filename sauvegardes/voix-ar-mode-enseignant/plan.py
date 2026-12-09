import json,subprocess,numpy as np
SRC='/home/claude/suivi-coran/aide-enseignant-ar.mp4'
ch={int(k):v for k,v in json.load(open('/tmp/en/chunks.json',encoding='utf8')).items()}
P={}
for p in range(1,12):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/en/a/p{p}.wav','-f','s16le','-ac','1','-ar','48000','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.int16).astype(float); n=len(x)//960
    e=20*np.log10(np.sqrt((x[:n*960].reshape(n,960)**2).mean(1))+1e-9)
    nf=np.percentile(e,3); pk=np.percentile(e,98); thr=nf+0.35*(pk-nf)
    low=e<thr; ps=[];i=0
    while i<n:
        if low[i]:
            j=i
            while j<n and low[j]: j+=1
            if (j-i)*0.02>=0.25: ps.append([round(i*0.02,2),round(j*0.02,2)])
            i=j
        else: i+=1
    P[p]=dict(dur=round(len(x)/48000,2),pauses=ps)
json.dump(P,open('/tmp/en/pauses.json','w'))
def windows(p):
    d=P[p]['dur']; ps=P[p]['pauses']
    lead=ps[0][1] if ps and ps[0][0]<0.05 else 0.0
    tail=ps[-1][0] if ps and ps[-1][1]>d-0.1 else d
    L=[len(c.replace(' ','')) for c in ch[p]]; tot=sum(L)
    b=[max(0,lead-0.15)]; cum=0
    for k in range(len(L)-1):
        cum+=L[k]; t=lead+cum/tot*(tail-lead)
        cand=[(e-s_-0.15*abs((s_+e)/2-t),(s_+e)/2) for s_,e in ps if s_>0.05 and e<d-0.1 and abs((s_+e)/2-t)<=3.0 and (s_+e)/2>b[-1]+0.8]
        if cand: t=max(cand)[1]
        if t<=b[-1]+0.8: t=b[-1]+0.8
        b.append(t)
    b.append(min(d,tail+0.5)); return b
W={p:windows(p) for p in range(1,12)}
for p in W: print(p,P[p]['dur'],[round(x,1) for x in W[p]])
json.dump(W,open('/tmp/en/win.json','w'))
raw=subprocess.run(['ffmpeg','-v','error','-i',SRC,'-vf','crop=450:690:45:30,scale=150:230,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,230,150).astype(float)
mot=np.array([0]+[np.abs(a[i]-a[i-1]).mean() for i in range(1,len(a))]); np.save('/tmp/en/mot.npy',mot)
print('frames',len(a),'static',(mot<0.15).mean().round(2))
