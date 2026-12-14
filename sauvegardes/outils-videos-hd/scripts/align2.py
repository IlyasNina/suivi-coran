import json,re
from align import sil,dur
def syl(s):
    s=re.sub(r'[^\wÀ-ÿ؀-ۿ]+',' ',s.lower())
    n=len(re.findall(r'[aeiouyàâéèêëîïôûùü]+',s))+len(re.findall(r'[؀-ۿ]+',s))*3+len(re.findall(r'\d',s))*1
    return max(1,n)
def align(f,sents):
    S=sil(f); D=dur(f)
    # candidate boundaries: silence ends
    C=[b for a,b in S]
    # speech amount helper: duration minus silences between x and y
    def sp(x,y):
        t=y-x
        for a,b in S:
            o=max(0,min(b,y)-max(a,x)); t-=o
        return t
    E=[syl(s) for s in sents]; k=sp(0,D)/sum(E)
    n=len(sents); INF=1e18
    pts=[0.0]+C
    # dp[i][j]: sentence i starts at pts[j]
    import functools
    @functools.lru_cache(None)
    def best(i,j):
        if i==n-1: d=sp(pts[j],D); return ((d-k*E[i])**2/(k*E[i]),(pts[j],))
        r=(INF,None)
        for j2 in range(j+1,len(pts)):
            d=sp(pts[j],pts[j2])
            c=(d-k*E[i])**2/(k*E[i])
            if c>r[0]: 
                if d>k*E[i]: break
                continue
            sub=best(i+1,j2)
            if c+sub[0]<r[0]: r=(c+sub[0],(pts[j],)+sub[1])
        return r
    cost,starts=best(0,0)
    return [round(x,2) for x in starts],D
if __name__=='__main__':
    R=json.load(open('sent.json'))
    for n in ('a1','a2','a3','a4'):
        st,D=align(n+'.mp3',R[n]['s']); R[n]['t']=st
        print(n); [print('  ',t,s[:70]) for t,s in zip(st,R[n]['s'])]
    json.dump(R,open('sent.json','w'),ensure_ascii=False)
