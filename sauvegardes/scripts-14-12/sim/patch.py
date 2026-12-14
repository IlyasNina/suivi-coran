p='/tmp/proto/index.html';s=open(p).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# tours : les parties répétées sont espacées, le reste (1×) est découpé à la suite entre les tours
rep("const _hzc=new Map();", r'''/* Répète en « tours » : chaque tour a la même charge, chaque sourate reste dans son ordre. */
function mkTours(A,L){
  const bins=Array.from({length:L},()=>[]), load=new Array(L).fill(0), W=A.reduce((a,x)=>a+x.w*x.m,0);
  A.forEach((x,i)=>x.i=i);
  Array.from(new Set(A.map(x=>x.m))).filter(m=>m>1).sort((a,b)=>b-a).forEach(m=>{
    const S=A.filter(x=>x.m===m), at=o=>Array.from({length:m},(_,j)=>(o+Math.floor(j*L/m))%L);
    let best=0,bv=1e18; for(let o=0;o<L;o++){ const v=at(o).reduce((a,r)=>a+load[r],0); if(v<bv-1e-9){ bv=v; best=o; } }
    at(best).forEach(r=>S.forEach(x=>{ bins[r].push(x); load[r]+=x.w; })); });
  const one=A.filter(x=>x.m===1), Wo=one.reduce((a,x)=>a+x.w,0), cap=load.map(v=>Math.max(0,W/L-v)), cs=cap.reduce((a,v)=>a+v,0)||1;
  let c=0; one.forEach(x=>{ const pos=(c+x.w/2)/Wo*cs; let r=0,acc=cap[0]; while(r<L-1&&acc<=pos){ r++; acc+=cap[r]; } bins[r].push(x); c+=x.w; });
  const out=[]; bins.forEach((b,r)=>b.sort((a,b)=>a.i-b.i).forEach(x=>out.push({x:x,tour:r})));
  return out;
}
const _hzc=new Map();''')
# hizb
rep("const maxL=freq.reduce((a,f)=>Math.max(a,f.l),1), spaced", r'''const lapsOf=it=>Math.min(N,levelLaps(levelOf(P,it.sn))), Lm=qad.reduce((a,it)=>Math.max(a,lapsOf(it)),1);
      let nv=null;
      if(Lm>1){ const A=[]; Array.from(new Set(qad.map(lapsOf))).forEach(m=>hzAtoms(qad.filter(it=>lapsOf(it)===m)).forEach(z=>{ z.m=m; A.push(z); }));
        A.sort((a,b)=>a.r-b.r||a.m-b.m);
        const sq=mkTours(A,Lm).map(o=>({r:o.x.r,w:o.x.w,v:o.x.v,parts:o.x.parts,u:o.x.r+'|'+o.x.m,rep:o.tour}));
        nv=hzSolve(sq,N,N>=2*Lm,0); }
      const maxL=freq.reduce((a,f)=>Math.max(a,f.l),1), spaced''')
rep("let bs=hzSolve(mkSeq(ph,bounds),N,spaced,gvMin), budget=90;","let bs=nv||hzSolve(mkSeq(ph,bounds),N,spaced,gvMin), budget=nv?0:90;")
rep("if(seq[t].r===seq[u].r) return true;","if((seq[t].u||seq[t].r)===(seq[u].u||seq[u].r)) return true;")
rep("if(seen.has(seq[j].r)) dp=true; seen.add(seq[j].r);","if(seen.has(seq[j].u||seq[j].r)) dp=true; seen.add(seq[j].u||seq[j].r);")
rep("if(new Set(g.map(z=>z.r)).size!==g.length) dd++; g.forEach(z=>(occ[z.r]=occ[z.r]||[]).push(i));","if(new Set(g.map(z=>z.u||z.r)).size!==g.length) dd++; g.forEach(z=>(occ[z.u||z.r]=occ[z.u||z.r]||[]).push(i));")
# pages
rep("let seq=arr.slice(); for(let j=2;j<=kmax;j++) seq=seq.concat(arr.filter(it=>levelLaps(levelOf(P,it.sn))>=j));",
"let seq=arr.slice(); if(kmax>1){ const Lm=Math.min(kmax,m); seq=mkTours(arr.map(it=>({it:it,w:itemW(it),m:Math.min(Lm,levelLaps(levelOf(P,it.sn)))})),Lm).map(o=>o.x.it); }")
open(p,'w').write(s)
