import json
p='/tmp/hdt/fr/steps38.json'; st=json.load(open(p))
c=[s for s in st if 79.9<s['t']<83 and s.get('fade') is None and not s.get('keephl')]
print([(round(s['t'],2),s['png'][-8:]) for s in c])
assert len(c)==3
for s,v in zip(c,[81.2,81.6,82.9]): s['t']=v
st.sort(key=lambda s:s['t']); json.dump(st,open(p,'w'))
print([(round(s['t'],2),s['png'][-8:]) for s in st if 81.15<s['t']<86])
