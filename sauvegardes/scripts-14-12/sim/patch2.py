p='/tmp/proto/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("function buildCycle(pk,k){\n","function rawCycle(pk,k,tours){\n")
rep("if(hizbOn(P)) return buildHizb(pk,k);","if(hizbOn(P)) return buildHizb(pk,k,tours);")
rep("function buildHizb(pk,k){","function buildHizb(pk,k,tours){")
rep("const key=JSON.stringify([pk,N,L.map(","const key=JSON.stringify([tours?1:0,pk,N,L.map(")
rep("if(Lm>1){ const A=[];","if(Lm>1&&tours){ const A=[];")
rep("if(kmax>1){ const Lm","if(!tours){ for(let j=2;j<=kmax;j++) seq=seq.concat(arr.filter(it=>levelLaps(levelOf(P,it.sn))>=j)); } else if(kmax>1){ const Lm")
rep("const _hzc=new Map();", r'''const _hzc=new Map();
/* ---------- Choix et lissage du plan : on ne garde un changement que s'il est strictement meilleur ---------- */
const planW=z=>z.w;
function planModel(pk,C){
  const P=state.profiles[pk], hz=C.days.some(d=>d.hz&&d.hz.length), N=C.days.length, fullJ={};
  const days=C.days.map(d=>(hz?(d.hz||[]):d.block).map(z=>{
    if(hz){ const pg=z.parts.find(p=>p.it.kind==='b'&&p.it.sn!==1); return {z:z,w:z.w,ids:z.parts.map(p=>p.it.id+':'+p.a),s:pg?'b'+pg.it.sn:'s',pos:z.r}; }
    const j=z.kind==='b'?null:juzOf(z.n); return {z:z,w:itemW(z),ids:[z.id],s:z.kind==='b'?'b'+z.sn:(j?'j'+j.id:'o'),pos:z.kind==='b'?z.p:z.n}; }));
  const base=C.days.map(d=>d.reinf.reduce((a,x)=>a+((P.marks[x.id]==='o'||P.marks[x.id]==='b')?itemW(x):0),0));
  return {hz:hz,N:N,days:days,base:base};
}
function planScore(M){
  const N=M.N, load=M.days.map((d,i)=>d.reduce((a,u)=>a+u.w,M.base[i])), mean=load.reduce((a,v)=>a+v,0)/N, mx=Math.max.apply(null,load), mn=Math.min.apply(null,load);
  let dup=0; const occ={};
  M.days.forEach((d,i)=>{ const seen={}; d.forEach(u=>u.ids.forEach(x=>{ if(seen[x]) dup++; seen[x]=1; const a=occ[x]||(occ[x]=[]); if(a[a.length-1]!==i) a.push(i); })); });
  let close=0; for(const x in occ){ const a=occ[x]; if(a.length<2||N<2*a.length+1) continue; for(let i=0;i<a.length;i++){ const nx=i+1<a.length?a[i+1]:a[0]+N; if(nx-a[i]<=1) close++; } }
  const seq={}; M.days.forEach(d=>d.forEach(u=>{ if(u.s.charAt(0)!=='b') return; const a=seq[u.s]||(seq[u.s]=[]); if(a[a.length-1]!==u.pos) a.push(u.pos); }));
  let order=0; for(const k in seq){ const a=seq[k], ref=Array.from(new Set(a)).sort((x,y)=>x-y); if(ref.length<2) continue; let n=0; for(let i=1;i<a.length;i++) if(ref.indexOf(a[i])!==(ref.indexOf(a[i-1])+1)%ref.length) n++; if(n>1) order+=n-1; }
  const unb=(mean>=4&&N>=3&&(mx>mean*1.35+2||mn<mean*0.6-2))?1:0, empty=mean>=2?load.filter(v=>v===0).length:0;
  let sse=0; load.forEach(v=>sse+=(v-mean)*(v-mean));
  return {dup:dup,order:order,unb:unb,empty:empty,close:close,spread:sse/N/((mean*mean)||1),load:load};
}
const SKEYS=['dup','order','unb','empty','close','spread'];
function planBetter(a,b){ for(const k of SKEYS){ if(a[k]<b[k]-1e-9) return true; if(a[k]>b[k]+1e-9) return false; } return false; }
function planBad(s){ return s.dup||s.order||s.unb||s.empty||s.close; }
/* Déplace le premier passage d'une sourate vers la veille, ou son dernier vers le lendemain : l'ordre de la sourate est gardé. */
function planMoves(M,d){
  const out=[], D=M.days[d], seen={};
  D.forEach((u,i)=>{ if(seen[u.s]===undefined){ seen[u.s]={f:i,l:i}; } else seen[u.s].l=i; });
  for(const s in seen){ if(d>0) out.push({from:d,to:d-1,i:seen[s].f}); if(d<M.N-1) out.push({from:d,to:d+1,i:seen[s].l}); }
  return out;
}
function planApply(M,m){
  const u=M.days[m.from][m.i], T=M.days[m.to];
  if(T.some(x=>x.ids.some(id=>u.ids.indexOf(id)>=0))) return null;
  const days=M.days.slice(), F=days[m.from].slice(); F.splice(m.i,1); days[m.from]=F; const G=T.slice();
  let at=-1; if(m.to<m.from){ for(let i=G.length-1;i>=0;i--) if(G[i].s===u.s){ at=i+1; break; } } else at=G.findIndex(x=>x.s===u.s);
  if(at<0){ at=G.findIndex(x=>x.z&&u.z&&(x.z.r||0)>(u.z.r||0)); if(at<0) at=G.length; }
  G.splice(at,0,u); days[m.to]=G;
  return {hz:M.hz,N:M.N,days:days,base:M.base};
}
function planPolish(M){
  let cur=M, sc=planScore(M), budget=2500;
  for(let it=0;it<120&&planBad(sc)&&budget>0;it++){
    let best=null, bs=sc;
    /* déplacements en chaîne : d'un jour vers un autre, de proche en proche */
    const byLoad=sc.load.map((v,i)=>i).sort((a,b)=>sc.load[b]-sc.load[a]), starts=byLoad.slice(0,3).concat(byLoad.slice(-3));
    for(let d=0;d<cur.N;d++) planMoves(cur,d).forEach(m=>{ if(budget<=0) return; const X=planApply(cur,m); if(!X) return; budget--; const s=planScore(X); if(planBetter(s,bs)){ bs=s; best=X; } });
    if(!best) for(const st of starts){ for(const dir of [1,-1]){
        let X=cur, d=st;
        for(let n=0;n<cur.N-1&&budget>0;n++){
          const heavy=sc.load[st]>=sc.load[byLoad[Math.floor(byLoad.length/2)]], from=heavy?d:d+dir, to=heavy?d+dir:d;
          if(from<0||from>=cur.N||to<0||to>=cur.N) break;
          let nb=null, ns=null; planMoves(X,from).filter(m=>m.to===to).forEach(m=>{ const Y=planApply(X,m); if(!Y) return; budget--; const s=planScore(Y); if(!ns||planBetter(s,ns)){ ns=s; nb=Y; } });
          if(!nb) break; X=nb; d+=dir; if(planBetter(ns,bs)){ bs=ns; best=X; }
        }
      } if(best) break; }
    if(!best) break; cur=best; sc=bs;
  }
  return {M:cur,score:sc};
}
const _plc=new Map();
function buildCycle(pk,k){
  const P=state.profiles[pk];
  const key=JSON.stringify([pk,k,P.loop,P.marks,P.levels,P.fragLv,P.extra,state.settings.fo,state.settings.foT]);
  let r=_plc.get(key); if(r) return r;
  let C=rawCycle(pk,k,false);
  if(C.days.length){
    let M=planModel(pk,C), sc=planScore(M);
    if(planBad(sc)){
      const repeated=itemsFor(pk).some(it=>P.marks[it.id]&&levelLaps(levelOf(P,it.sn))>1);
      let changed=false;
      if(repeated){ const C2=rawCycle(pk,k,true), M2=planModel(pk,C2), s2=planScore(M2); if(planBetter(s2,sc)){ C=C2; M=M2; sc=s2; } }
      if(planBad(sc)){ const res=planPolish(M); if(planBetter(res.score,sc)){ M=res.M; changed=true; } }
      if(changed){
        const days=C.days.map((d,i)=>{ const o={block:d.block,reinf:d.reinf,prio:d.prio};
          if(M.hz){ o.hz=M.days[i].map(u=>u.z); const seen={}, bl=[]; o.hz.forEach(z=>z.parts.forEach(p=>{ if(!seen[p.it.id]){ seen[p.it.id]=1; bl.push(p.it); } })); o.block=bl; }
          else { if(d.hz) o.hz=d.hz; o.block=M.days[i].map(u=>u.z); }
          return o; });
        C={dates:C.dates,days:days};
      }
    }
  }
  if(_plc.size>40) _plc.clear(); _plc.set(key,C);
  return C;
}''')
open(p,'w').write(s)
