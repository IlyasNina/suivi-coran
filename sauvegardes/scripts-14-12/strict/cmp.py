import json
load=lambda f:{x['seed']:x for x in map(json.loads,open(f))}
A,B=load('o.jsonl'),load('n.jsonl')
S=[i for i in set(A)&set(B) if 'err' not in A[i] and 'err' not in B[i]]
print('communs',len(S),'err',sum('err' in x for x in B.values()))
T=[i for i in S if A[i].get('mean',0)>=10 and A[i]['N']>=3]
print('>=10p',len(T))
for k,set_ in [('strict',T)]+[(k,S) for k in ['unb','huge','empty','order','twice','close','miss','over','excl','fcount','ftwice','funb','jad','qoff']]:
    a=sum(A[i].get(k,0) for i in set_); b=sum(B[i].get(k,0) for i in set_)
    w=sum(B[i].get(k,0)>A[i].get(k,0) for i in set_)
    print(k,a,round(100*a/len(set_),2),'->',b,round(100*b/len(set_),2),'pire',w)
