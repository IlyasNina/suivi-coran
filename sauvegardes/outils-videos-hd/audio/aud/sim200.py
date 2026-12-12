import json,random,sys
sys.path.insert(0,'/tmp/aud')
from setup import *
base=list(json.load(open('/tmp/aud/her.json'))['profiles'].values())[0]
random.seed(7)
profs=[]
LV=['x','e2','k2','k3','k4','k5']
for i in range(200):
    p=json.loads(json.dumps(base)); m={}
    sur=random.sample(range(78,115),random.randint(3,37))
    for s in sur: m['s%d'%s]=random.choice('vvvo')
    if random.random()<.8: m['s1']='v'
    for b in range(2,19):
        if random.random()<random.choice([.3,.7,1]): m['b%d'%b]=random.choice('vvvo')
    p['marks']=m
    lv={}
    for s in sur+[1,2]:
        if random.random()<.6: lv[str(s)]=random.choice(LV)
    lv['2']=random.choice(LV); p['levels']=lv
    p['loop']={'n':random.randint(3,14),'start':'2026-11-30','mode':'h'}
    profs.append(p)
JS="""(profs)=>{const res=[];for(const prof of profs){ const P=state.profiles[pk]; for(const k of Object.keys(prof)) P[k]=prof[k];
 let days; try{ days=buildHizb(pk,0).days; }catch(e){ res.push({err:String(e)}); continue }
 const N=days.length; const seqBySura={}; const base=[]; 
 let viol=0, tot=0, baseDesc=0, nrep=0, empty=0;
 const flat=[]; days.forEach((d,di)=>d.hz.forEach(z=>flat.push(z)));
 // per atom group by "sura-run": atoms with same rep or r contiguous
 const all=[...new Set(flat.map(z=>z.r))].sort((a,b)=>a-b);
 const rs=flat.filter(z=>z.rep!==undefined&&z.rep!==null).length; nrep=rs;
 // logical order: for each atom r that has several passes, the successor in flatten sequence among atoms of same sura must be next r (cyclic)
 const bySura={}; flat.forEach(z=>{const key=(z.rep!=null)?z.rep:'b'; });
 // generic: consider atoms r sequence within each maximal group of ranks that appear >1 time
 const cnt={}; flat.forEach(z=>cnt[z.r]=(cnt[z.r]||0)+1);
 const multi=all.filter(r=>cnt[r]>1);
 const rset={}; flat.forEach(z=>{ if(z.rep!=null){ (rset[z.rep]=rset[z.rep]||new Set()).add(z.r);} });
 Object.keys(rset).forEach(sn=>{ const rs=[...rset[sn]].sort((a,b)=>a-b); if(rs.length<2) return; const sq=flat.filter(z=>(z.rep==sn)||(z.rep==null&&rset[sn].has(z.r))).map(z=>z.r); for(let i=0;i<sq.length-1;i++){ tot++; const ia=rs.indexOf(sq[i]), ib=rs.indexOf(sq[i+1]); if(ib!==(ia+1)%rs.length) viol++; } });
 const bs=flat.filter(z=>z.rep==null).map(z=>z.r); for(let i=0;i<bs.length-1;i++) if(bs[i+1]<bs[i]) baseDesc++;
 days.forEach(d=>{ if(!d.hz.length) empty++; });
 // repeat of same atom in consecutive days
 let adj=0; for(let i=0;i<N-1;i++){ const s=new Set(days[i].hz.map(z=>z.r)); if(days[i+1].hz.some(z=>s.has(z.r))) adj++; }
 const w=days.map(d=>d.hz.reduce((a,z)=>a+z.w,0)); const mx=Math.max(...w), mn=Math.min(...w);
 res.push({N,viol,tot,baseDesc,empty,adj,nrep,mx:+mx.toFixed(1),mn:+mn.toFixed(1)}); }
 return res;}"""
def run(url):
    with sync_playwright() as p:
        b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690})
        ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','fr');")
        pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto(url); pg.wait_for_timeout(1500)
        pg.click('[data-act=newadult]'); pg.locator('input').first.fill('H'); pg.locator('[data-act=avpick]').first.click(); pg.click('[data-act=create]'); pg.wait_for_timeout(800)
        r=pg.evaluate(JS,profs); b.close(); return r,errs
srv=start(port=8812)
out={}
for name,u in [('ancien','http://localhost:8812/index.html'),('nouveau','http://localhost:8812/v2/index.html')]:
    r,e=run(u); out[name]=r
    ok=[x for x in r if 'err' not in x]; er=[x for x in r if 'err' in x]
    print(name,'profils',len(r),'erreurs buildHizb',len(er),'js',e[:2])
    print(' violations d\'ordre (profils avec ≥1):',sum(1 for x in ok if x['viol']>0),'/',len(ok),' total transitions fausses',sum(x['viol'] for x in ok),'/',sum(x['tot'] for x in ok))
    print(' base désordonnée:',sum(1 for x in ok if x['baseDesc']>1),' jours vides:',sum(x['empty'] for x in ok),' même moitié 2 jours de suite (total):',sum(x['adj'] for x in ok))
    print(' profils avec extras:',sum(1 for x in ok if x['nrep']>0),' charge max/min moyenne:',round(sum(x['mx'] for x in ok)/len(ok),1),round(sum(x['mn'] for x in ok)/len(ok),1))
json.dump(out,open('/tmp/aud/sim200.json','w'))
srv.terminate()
