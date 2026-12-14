
import json
def load(f): return {x['seed']:x for x in map(json.loads,open(f))}
A,B=load('/tmp/sim/a.jsonl'),load('/tmp/sim/b.jsonl'); S=sorted(set(A)&set(B))
names=['Juzz Amma seul','Amma+Tabarak','Baqara','plusieurs sourates','avancée','hafidha']
un=lambda x:x['mean']>=4 and (x['mx']>x['mean']*1.35+2 or x['mn']<x['mean']*.6-2)
print('profils',len(S),'err',sum('err' in A[i] for i in S),sum('err' in B[i] for i in S))
S=[i for i in S if 'err' not in A[i] and 'err' not in B[i]]
print('1x identiques',sum(A[i]['hash']==B[i]['hash'] for i in S if A[i]['k']==1),'/',sum(A[i]['k']==1 for i in S))
T=[i for i in S if A[i]['k']>1 and A[i]['N']>=7 and A[i]['mean']>0]
for f,n in enumerate(names):
    s=[i for i in T if A[i]['fam']==f]
    if not s: continue
    for lab,g in (('deseq',un),('meme_jour',lambda x:x['twice']>0),('colles',lambda x:x['close']>0),('ordre',lambda x:x['order']>1),('manque',lambda x:x['miss']>0)):
        print(n,len(s),lab,'avant',round(100*sum(g(A[i]) for i in s)/len(s),1),'apres',round(100*sum(g(B[i]) for i in s)/len(s),1))
worse=[i for i in T if (un(B[i]) and not un(A[i])) or (B[i]['twice']>0 and A[i]['twice']==0) or B[i]['miss']>A[i]['miss'] or B[i]['order']>max(1,A[i]['order'])]
print('pires qu avant',len(worse),'sur',len(T), [(i,B[i]['mode'],B[i]['N'],B[i]['k'],A[i]['mx'],B[i]['mx'],round(B[i]['mean'],1),B[i]['twice'],B[i]['order']) for i in worse[:6]])
