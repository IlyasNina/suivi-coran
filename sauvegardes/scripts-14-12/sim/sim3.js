(args)=>{ const [from,count]=args; const out=[];
for(let seed=from;seed<from+count;seed++){
  let s=(seed*2654435761)>>>0; const R=()=>{ s^=s<<13; s>>>=0; s^=s>>>17; s^=s<<5; s>>>=0; return s/4294967296; };
  const ri=(a,b)=>a+Math.floor(R()*(b-a+1)), pick=a=>a[ri(0,a.length-1)];
  const fam=seed%6; const extra=[]; const addR=(a,b)=>{ for(let n=a;n<=b;n++) if(extra.indexOf(n)<0) extra.push(n); };
  if(fam===1){ addR(67,77); if(R()<0.5) addR(58,66); }
  if(fam===2){ extra.push(2); if(R()<0.3) addR(67,77); }
  if(fam===3){ addR(2,ri(3,9)); if(R()<0.6) addR(67,77); if(R()<0.4) addR(58,66); if(R()<0.4) extra.push(pick([18,36])); }
  if(fam===4){ addR(2,ri(9,18)); addR(58,77); if(R()<0.5) addR(36,57); }
  if(fam===5){ addR(2,57); addR(58,77); }
  const id='psim'+seed; const P={name:'S',kind:'adult',marks:{},fresh:{},done:{},extra:extra,levels:{},fragLv:{},loop:{n:7,start:wkKey(mondayOf(new Date()))}};
  state.profiles={}; state.profiles[id]=P; state.order=[id]; state.teacher=0; pk=id;
  state.settings.fo=ri(1,4);
  const items=itemsFor(id); const bySur={}; items.forEach(it=>(bySur[it.sn]=bySur[it.sn]||[]).push(it));
  const pf=pick([0,0.05,0.15,0.35]);
  Object.keys(bySur).forEach(sn=>{ const a=bySur[sn]; if(a[0].kind==='b'){ const L=R()<0.5?a.length:ri(1,a.length); for(let i=0;i<L;i++) P.marks[a[i].id]=R()<pf?'o':'v'; if(R()<0.3){ P.marks[a[L-1].id]='b'; P.fresh[a[L-1].id]=Date.now(); } }
    else a.forEach(it=>{ P.marks[it.id]=R()<pf?'o':'v'; }); });
  const pickL=()=>{ const r=R(); return r<0.5?'n':r<0.68?'k2':r<0.78?'k3':r<0.83?'k4':r<0.86?'k'+ri(5,7):r<0.93?'e'+ri(2,4):'x'; };
  const groups=[[1],[2],[3],[4]]; [[58,66],[67,77],[78,114]].forEach(g=>{ const a=[]; for(let n=g[0];n<=g[1];n++) a.push(n); groups.push(a); });
  groups.forEach(g=>{ if(R()<0.55) return; const l=pickL(); g.forEach(n=>{ if(bySur[n]&&l!=='n') P.levels[n]=l; }); });
  if(R()<0.25) for(let t=0;t<ri(1,6);t++){ const n=ri(78,114), l=pickL(); if(l!=='n') P.levels[n]=l; }
  const hz=R()<0.6; let mode='pages';
  if(hz){ P.loop.mode='h'; const st=hzStats(id); if(st.ok){ mode='hizb'; if(R()<0.5){ P.loop.hs='q'; P.loop.q=pick([0.5,1,1.5,2,3]); P.loop.n=7; } else { P.loop.n=ri(3,Math.min(st.maxN,40)); } try{ settleHizb(); }catch(e){} P.loop.start=wkKey(mondayOf(new Date())); } else delete P.loop.mode; }
  if(mode==='pages') P.loop.n=R()<0.5?7:ri(3,40);
  const N=P.loop.n; const rec={seed:seed,mode:mode,N:N,fam:fam};
  try{
    const C=buildCycle(id,0), D=C.days; const sum=a=>a.reduce((x,it)=>x+itemW(it),0);
    const load=D.map(d=>{ const sc=daySecs(id,d); return (mode==='hizb'?d.hz.reduce((x,z)=>x+z.w,0):sum(d.block))+sum(sc.oranges)+sum(sc.blues.filter(it=>P.marks[it.id]==='b')); });
    const mean=load.reduce((a,v)=>a+v,0)/N, mx=Math.max(...load), mn=Math.min(...load);
    rec.mean=mean; rec.mx=mx; rec.mn=mn;
    let mk=1; items.forEach(it=>{ if(P.marks[it.id]) mk=Math.max(mk,levelLaps(levelOf(P,it.sn))); }); rec.k=mk;
    /* 1. ordre dans chaque sourate suivie page par page (suite cyclique) */
    let bad=0;
    Object.keys(bySur).forEach(sn=>{ if(bySur[sn][0].kind!=='b') return; let seq=[], ref=[];
      if(mode==='hizb'){ D.forEach(d=>d.hz.forEach(z=>z.parts.forEach(p=>{ if(p.it.sn==sn) seq.push(z.r); }))); seq=seq.filter((v,i)=>!i||v!==seq[i-1]); ref=Array.from(new Set(seq)).sort((a,b)=>a-b); }
      else { D.forEach(d=>d.block.forEach(it=>{ if(it.sn==sn) seq.push(it.p); })); ref=Array.from(new Set(seq)).sort((a,b)=>a-b); }
      if(ref.length<2) return; let br=0; for(let i=1;i<seq.length;i++){ const a=ref.indexOf(seq[i-1]), b=ref.indexOf(seq[i]); if(b!==(a+1)%ref.length) br++; } bad+=br; });
    rec.order=bad;
    /* 3. passages répétés : jamais deux fois le même jour, pas deux jours de suite quand la boucle le permet */
    let twice=0, close=0; const occ={};
    D.forEach((d,i)=>{ const keys=mode==='hizb'?[].concat(...d.hz.map(z=>z.parts.map(p=>p.it.id+':'+p.a))):d.block.map(it=>it.id); const seen={}; keys.forEach(k=>{ if(seen[k]) twice++; seen[k]=1; (occ[k]=occ[k]||[]).push(i); }); });
    Object.keys(occ).forEach(k=>{ const a=Array.from(new Set(occ[k])); if(a.length<2||N<2*a.length+1) return; for(let i=0;i<a.length;i++){ const nx=i+1<a.length?a[i+1]:a[0]+N; if(nx-a[i]<=1){ close++; break; } } });
    rec.twice=twice; rec.close=close;
    /* chaque élément appris revient exactement le bon nombre de fois */
    let miss=0; const cnt={}; D.forEach(d=>{ if(mode==='hizb') d.hz.forEach(z=>z.parts.forEach(p=>cnt[p.it.id]=(cnt[p.it.id]||0)+(p.b-p.a+1))); else d.block.forEach(it=>cnt[it.id]=(cnt[it.id]||0)+1); });
    items.forEach(it=>{ const mk=P.marks[it.id], l=levelOf(P,it.sn); if(mk!=='v'||l==='x'||l.charAt(0)==='e') return; const k=Math.min(N,levelLaps(l));
      let per=1; if(mode==='hizb'){ const g=itemRange(it); per=g[1]-g[0]+1; } if((cnt[it.id]||0)<k*per) miss++; });
    rec.miss=miss;
    rec.hash=D.map(d=>(mode==='hizb'?d.hz.map(z=>z.r).join('.'):d.block.map(it=>it.id).join('.'))+'/'+d.reinf.map(it=>it.id).join('.')).join(';').split('').reduce((h,c)=>(h*31+c.charCodeAt(0))|0,7);
  }catch(e){ rec.err=String(e).slice(0,120); }
  rec.lv=Object.values(P.levels).filter(l=>l!=='n').length;
  out.push(rec);
}
return out; }
