import json
r=[json.loads(l) for l in open('/tmp/sim/res.jsonl')]
r=[x for x in r if 'err' in x or x.get('mean',0)>0]
def unbal(x): return x['mean']>=4 and x['N']>=3 and (x['mx']>x['mean']*1.35+2 or x['mn']<x['mean']*0.6-2)
def heavy(x): return x['mean']>=4 and x['mx']>x['mean']*1.6+3
def tab(name,f):
    s=[x for x in r if f(x)]
    if not s: return
    ok=[x for x in s if 'err' not in x]
    pc=lambda g: '%.1f%%'%(100*sum(1 for x in ok if g(x))/len(ok))
    print(f"{name:22} n={len(s):6} err={len(s)-len(ok)} desequilibre={pc(unbal)} tres={pc(heavy)} ordre={pc(lambda x:x['order']>1)} meme_jour={pc(lambda x:x['twice']>0)} jours_colles={pc(lambda x:x['close']>0)}")
tab('TOUT',lambda x:True)
for m in ('pages','hizb'):
    for lab,cond in (('1x',lambda x:x.get('k')==1),('2x',lambda x:x.get('k')==2),('3x',lambda x:x.get('k')==3),('4x+',lambda x:x.get('k',0)>=4)):
        tab(m+' '+lab,lambda x:x.get('mode')==m and cond(x))
bad=sorted([x for x in r if 'err' not in x and heavy(x)],key=lambda x:-(x['mx']-x['mean']))
print('pire',bad[:3])
import collections
print('order hist',collections.Counter(min(x.get('order',0),5) for x in r))
print('--- realiste: boucle>=7 j, moyenne<=40 pages')
r=[x for x in r if x['N']>=7 and x['mean']<=40]
for m in ('pages','hizb'):
    tab(m+' 1x',lambda x:x['mode']==m and x['k']==1); tab(m+' 2x',lambda x:x['mode']==m and x['k']==2); tab(m+' 3x',lambda x:x['mode']==m and x['k']==3)
