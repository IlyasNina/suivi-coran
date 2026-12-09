import json,subprocess,numpy as np
ch={int(k):v for k,v in json.load(open('/tmp/en/chunks.json',encoding='utf8')).items()}
res={};W={}
for p in range(1,12):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/en/a/p{p}.wav','-f','s16le','-ac','1','-ar','48000','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.int16).astype(float); n=len(x)//960
    e=20*np.log10(np.sqrt((x[:n*960].reshape(n,960)**2).mean(1))+1e-9)
    nf=np.percentile(e,3); pk=np.percentile(e,98); thr=nf+0.5*(pk-nf)
    low=e<thr; c=[];i=0
    while i<n:
        if low[i]:
            j=i
            while j<n and low[j]:j+=1
            if (j-i)*0.02>=0.10: c.append(((i+j)/2*0.02,(j-i)*0.02,float(e[i:j].min())))
            i=j
        else:i+=1
    d=n*0.02; sp=np.where(e>=thr)[0]; lead=sp[0]*0.02; tail=sp[-1]*0.02
    L=[len(t.replace(' ','')) for t in ch[p]]; tot=sum(L); K=len(L)-1; S=tail-lead
    Wd=[len(t.split()) for t in ch[p]]; cum=[(sum(L[:k+1])/tot+sum(Wd[:k+1])/sum(Wd))/2 for k in range(K)]
    exp=[lead+f*S for f in cum]
    cand=[m for m in c if lead+0.8<m[0]<tail-0.8]
    def cost(k,m): return ((m[0]-exp[k])/(0.04*S))**2-2.0*min(m[1]/0.30,1.6)
    INF=1e9
    if K>0:
        N=len(cand); T=[[INF]*N for _ in range(K)];B=[[-1]*N for _ in range(K)]
        for i,m in enumerate(cand):
            if m[0]-lead>=0.5*L[0]/tot*S: T[0][i]=cost(0,m)
        for k in range(1,K):
            for i,m in enumerate(cand):
                for j,mj in enumerate(cand):
                    if T[k-1][j]<INF and m[0]-mj[0]>=0.55*L[k]/tot*S:
                        v=T[k-1][j]+cost(k,m)
                        if v<T[k][i]: T[k][i]=v;B[k][i]=j
        fin=[T[K-1][i] if tail-cand[i][0]>=0.45*L[K]/tot*S else INF for i in range(N)]
        i=int(np.argmin(fin)); path=[i]
        for k in range(K-1,0,-1): i=B[k][i]; path.append(i)
        b=[round(cand[i][0],2) for i in path[::-1]]
    else: b=[]
    W[p]=[round(max(0,lead-0.15),2)]+b+[round(min(d,tail+0.5),2)]
    print(p,round(d,1),[round(v,1) for v in W[p]],'exp',[round(v,1) for v in exp])
json.dump(W,open('/tmp/en/win.json','w'))
