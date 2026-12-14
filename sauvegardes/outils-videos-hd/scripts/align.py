import subprocess,re,json,sys
def sil(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','silencedetect=n=-38dB:d=0.2','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
    return list(zip(st,en))
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def align(f,sents):
    S=sil(f); D=dur(f)
    speech=[]; t=0
    for a,b in S:
        if a>t: speech.append((t,a))
        t=b
    if t<D: speech.append((t,D))
    tot=sum(b-a for a,b in speech); L=[len(s) for s in sents]; T=sum(L)
    def at(frac):
        x=frac*tot
        for a,b in speech:
            if x<=b-a: return a+x
            x-=b-a
        return D
    mids=[(a+b)/2 for a,b in S]
    out=[]; c=0
    for i,s in enumerate(sents):
        st=0 if i==0 else min(mids,key=lambda m:abs(m-at(c/T)))
        out.append(st); c+=L[i]
    # start times snapped to silence END
    res=[]
    for i,st in enumerate(out):
        if i==0: s0=speech[0][0]
        else:
            k=min(range(len(S)),key=lambda j:abs((S[j][0]+S[j][1])/2-st)); s0=S[k][1]
        res.append(round(s0,2))
    return res,D
