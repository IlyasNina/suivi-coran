p='/tmp/proto/index.html';s=open(p).read()
old="const freq=[]; Array.from(new Set(qad.map(it=>it.sn))).forEach(sn=>{ const l=levelLaps(levelOf(P,sn)); if(l>1) freq.push({sn:sn,l:Math.min(l,N)}); });"
new="const freq=[], fg={}; qad.forEach(it=>{ const l=levelLaps(levelOf(P,it.sn)); if(l<2) return; const j=it.kind==='b'?null:juzOf(it.sn), key=(it.kind==='b'?'b'+it.sn:'j'+(j?j.id:it.sn))+'|'+l; let f=fg[key]; if(!f){ f=fg[key]={sn:it.sn,l:Math.min(l,N),its:[]}; freq.push(f); } f.its.push(it); });"
assert s.count(old)==1; s=s.replace(old,new)
a="hzAtoms(qad.filter(it=>it.sn===f.sn))"; assert s.count(a)==2; s=s.replace(a,"hzAtoms(f.its)")
open(p,'w').write(s)
