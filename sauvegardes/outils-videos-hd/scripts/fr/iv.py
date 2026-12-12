import subprocess,numpy as np,json,sys
W,H=420,140
raw=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','fps=10,crop=420:140:60:795,format=gray','-f','rawvideo','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.int16)
d=[0]+[float(np.abs(fr[i]-fr[i-1]).mean()) for i in range(1,len(fr))]
iv=[];cur=0
for i in range(1,len(fr)):
    if d[i]>0.8:
        if i-cur>=3: iv.append([cur,i])
        cur=i
iv.append([cur,len(fr)])
out=[]
for a,b in iv:
    m=fr[(a+b)//2]
    if out and np.abs(m-fr[(out[-1][0]+out[-1][1])//2]).mean()<2.5: out[-1][1]=b
    else: out.append([a,b])
print(' '.join(f'{a/10:.1f}-{b/10:.1f}' for a,b in out)); print(len(fr)/10)
