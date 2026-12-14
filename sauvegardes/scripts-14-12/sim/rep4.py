import json,collections
def load(f): return {x['seed']:x for x in map(json.loads,open(f))}
A,B=load('aa.jsonl'),load('fin.jsonl')
keys=['unb','huge','empty','order','twice','close','miss','over','excl','fcount','ftwice','funb','jad','qoff']
def tab(D,S,title):
    ok=[D[i] for i in S if 'err' not in D[i]]
    print(title,len(S),'err',len(S)-len(ok),{k:(sum(x.get(k,0) for x in ok), round(100*sum(x.get(k,0) for x in ok)/max(1,len(ok)),2)) for k in keys})
S=sorted(set(A)&set(B))
tab(A,S,'AVANT communs'); tab(B,S,'APRES communs'); tab(B,list(B),'APRES tout')
for m in ('pages','hizb'):
    for lab,c in (('1x',lambda k:k==1),('2x+',lambda k:k>1)):
        T=[i for i in B if B[i].get('mode')==m and c(B[i].get('k',1)) and B[i].get('N',0)>=7 and B[i].get('mean',0)<=40]
        tab(B,T,'APRES courant '+m+' '+lab)
W=[i for i in S if 'err' not in A[i] and 'err' not in B[i] and any(B[i].get(k,0)>A[i].get(k,0) for k in keys)]
print('pire qu avant',len(W),collections.Counter(k for i in W for k in keys if B[i].get(k,0)>A[i].get(k,0)))
print([x for x in B.values() if 'err' in x][:3])
