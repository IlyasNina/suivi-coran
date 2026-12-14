(args)=>{ const [from,count]=args; const out=[];
for(let seed=from;seed<from+count;seed++){
  let s=(seed*2654435761+12345)>>>0; const R=()=>{ s^=s<<13; s>>>=0; s^=s>>>17; s^=s<<5; s>>>=0; return s/4294967296; };
  for(let i=0;i<6;i++) R();
  const ri=(a,b)=>a+Math.floor(R()*(b-a+1)), pick=a=>a[ri(0,a.length-1)];
  const fam=ri(0,7); const extra=[]; const add=(a,b)=>{ for(let n=a;n<=b;n++) if(extra.indexOf(n)<0) extra.push(n); };
  if(fam===1){ add(67,77); if(R()<0.5) add(58,66); }
  if(fam===2){ add(2,2); if(R()<0.3) add(67,77); }
  if(fam===3){ add(2,ri(3,9)); if(R()<0.6) add(67,77); if(R()<0.4) add(58,66); if(R()<0.4) add(18,18); if(R()<0.3) add(36,36); }
  if(fam===4){ add(2,ri(9,18)); add(58,77); if(R()<0.5) add(36,57); }
  if(fam===5){ add(2,57); add(58,77); }
  if(fam===6){ /* sourates isolées, sans Al Baqara */ for(let t=0,n=ri(1,6);t<n;t++){ const x=pick([3,4,12,18,19,36,55,56,67]); add(x,x); } }
  if(fam===7){ /* par la fin du Coran */ add(ri(30,66),77); }
  const id='psim'+seed; const P={name:'S',kind:R()<0.2?'child':'adult',marks:{},fresh:{},done:{},extra:extra,levels:{},fragLv:{},loop:{n:7,start:wkKey(mondayOf(new Date()))}};
  state.profiles={}; state.profiles[id]=P; state.order=[id]; state.teacher=0; pk=id; state.settings.fo=ri(1,6); state.settings.foT=R()<0.5?1:0;
  const items=itemsFor(id); const bySur={}; items.forEach(it=>(bySur[it.sn]=bySur[it.sn]||[]).push(it));
  const pf=pick([0,0,0.05,0.15,0.35,0.7,1]), gaps=R()<0.2;
  const mk=()=>R()<pf?'o':'v';
  Object.keys(bySur).forEach(sn=>{ const a=bySur[sn]; if(a[0].kind==='b'){ const L=R()<0.5?a.length:ri(1,a.length); for(let i=0;i<L;i++) if(!gaps||R()<0.8) P.marks[a[i].id]=mk(); if(R()<0.3){ for(let t=0;t<ri(1,3);t++){ const x=a[Math.max(0,L-1-t)]; P.marks[x.id]='b'; P.fresh[x.id]=Date.now(); } } }
    else a.forEach(it=>{ if(!gaps||R()<0.8) P.marks[it.id]=mk(); }); });
  if(!Object.keys(P.marks).length) P.marks[items[0].id]='v';
  const pickL=()=>{ const r=R(); return r<0.45?'n':r<0.65?'k2':r<0.76?'k3':r<0.82?'k4':r<0.86?'k'+ri(5,7):r<0.93?'e'+ri(2,4):'x'; };
  const groups=[[1],[2],[3],[4]]; [[58,66],[67,77],[78,114]].forEach(g=>{ const a=[]; for(let n=g[0];n<=g[1];n++) a.push(n); groups.push(a); });
  const allOne=R()<0.35;
  if(!allOne){ groups.forEach(g=>{ if(R()<0.55) return; const l=pickL(); g.forEach(n=>{ if(bySur[n]&&l!=='n') P.levels[n]=l; }); });
    if(R()<0.3) for(let t=0;t<ri(1,8);t++){ const n=pick(Object.keys(bySur)), l=pickL(); if(l!=='n') P.levels[n]=l; }
    if(R()<0.15) P.fragLv[pick(Object.keys(bySur))]=ri(-2,3); }
  let mode='pages', qset=0;
  if(R()<0.55){ P.loop.mode='h'; const st=hzStats(id); if(st.ok){ mode='hizb'; if(R()<0.5){ P.loop.hs='q'; P.loop.q=pick([0.5,1,1.5,2,3,4]); P.loop.n=7; settleHizb(); qset=P.loop.q; } else { P.loop.n=ri(3,Math.min(st.maxN,40)); settleHizb(); } P.loop.start=wkKey(mondayOf(new Date())); } else delete P.loop.mode; }
  if(mode==='pages') P.loop.n=R()<0.45?7:ri(3,40);
  const N=P.loop.n; const rec={seed:seed,fam:fam,mode:mode,N:N};
  try{
    let k=1; items.forEach(it=>{ if(P.marks[it.id]) k=Math.max(k,levelLaps(levelOf(P,it.sn))); }); rec.k=Math.min(k,99);
    const fo=foEff(P);
    for(const c of [0,1]){
      const D=buildCycle(id,c).days; const sum=a=>a.reduce((x,it)=>x+itemW(it),0);
      const qad=D.map(d=>mode==='hizb'?d.hz.reduce((x,z)=>x+z.w,0):sum(d.block));
      const load=D.map((d,i)=>{ const sc=daySecs(id,d); return qad[i]+sum(sc.oranges)+sum(sc.blues.filter(it=>P.marks[it.id]==='b')); });
      const mean=load.reduce((a,v)=>a+v,0)/N, mx=Math.max(...load), mn=Math.min(...load);
      const set=(n,v)=>rec[n]=Math.max(rec[n]||0,v);
      if(!c){ rec.mean=mean; rec.mx=mx; rec.mn=mn; }
      set('unb',+(mean>=4&&N>=3&&(mx>mean*1.35+2||mn<mean*0.6-2)));
      set('huge',+(mean>=4&&mx>mean*1.7+4));
      set('strict',+(mean>=10&&N>=3&&(mx>mean*1.25+1||mn<mean*0.75-1)));
      set('empty',+(mean>=2&&mn===0));
      /* ordre dans chaque sourate à pages */
      let br=0; Object.keys(bySur).forEach(sn=>{ if(bySur[sn][0].kind!=='b') return; let seq=[];
        if(mode==='hizb'){ D.forEach(d=>d.hz.forEach(z=>z.parts.forEach(p=>{ if(p.it.sn==sn) seq.push(p.a); }))); }
        else D.forEach(d=>d.block.forEach(it=>{ if(it.sn==sn) seq.push(it.p); }));
        seq=seq.filter((v,i)=>!i||v!==seq[i-1]); const ref=Array.from(new Set(seq)).sort((a,b)=>a-b); if(ref.length<2) return;
        let n=0; for(let i=1;i<seq.length;i++){ const a=ref.indexOf(seq[i-1]), b=ref.indexOf(seq[i]); if(b!==(a+1)%ref.length) n++; } br=Math.max(br,n); });
      set('order',+(br>1));
      /* même passage deux fois le même jour / deux jours de suite */
      let twice=0, close=0; const occ={};
      D.forEach((d,i)=>{ const keys=mode==='hizb'?[].concat(...d.hz.map(z=>z.parts.map(p=>p.it.id+':'+p.a))):d.block.map(it=>it.id); const seen={}; keys.forEach(x=>{ if(seen[x]) twice=1; seen[x]=1; (occ[x]=occ[x]||[]).push(i); }); });
      Object.keys(occ).forEach(x=>{ const a=Array.from(new Set(occ[x])); if(a.length<2||N<2*a.length+1) return; for(let i=0;i<a.length;i++){ const nx=i+1<a.length?a[i+1]:a[0]+N; if(nx-a[i]<=1){ close=1; break; } } });
      set('twice',twice); set('close',close);
      /* quantité : chaque élément appris revient le bon nombre de fois ; rien d'exclu */
      const cnt={}; D.forEach(d=>{ if(mode==='hizb') d.hz.forEach(z=>z.parts.forEach(p=>cnt[p.it.id]=(cnt[p.it.id]||0)+(p.b-p.a+1))); else d.block.forEach(it=>cnt[it.id]=(cnt[it.id]||0)+1); });
      let miss=0, over=0, excl=0;
      items.forEach(it=>{ const m=P.marks[it.id], l=levelOf(P,it.sn); if(!m) { return; }
        if(l==='x'){ if(cnt[it.id]||D.some(d=>d.reinf.some(x=>x.id===it.id))) excl=1; return; }
        if(m!=='v'&&!(m==='o')) return;
        let kk=Math.min(N,levelLaps(l)); if(l.charAt(0)==='e'){ if(m==='o') return; const Rr=+l.slice(1); kk=(((c+it.sn)%Rr)+Rr)%Rr===0?1:0; }
        let per=1; if(mode==='hizb'){ const g=itemRange(it); per=g[1]-g[0]+1; }
        const got=cnt[it.id]||0; if(got<kk*per) miss=1; if(got>kk*per) over=1; });
      set('miss',miss); set('over',over); set('excl',excl);
      /* pages fragiles : bon nombre de passages, jamais deux fois le même jour, bien réparties */
      let fbad=0, ftw=0; const fr=items.filter(it=>P.marks[it.id]==='o'&&levelOf(P,it.sn)!=='x');
      fr.forEach(it=>{ const need=Math.max(1,Math.min(N,Math.round(Math.max(1,Math.min(7,fo+fragD(P,it.sn)))*N/7))); let got=0; D.forEach(d=>{ const h=d.reinf.filter(x=>x.id===it.id).length; got+=h; if(h>1) ftw=1; }); if(got!==need) fbad=1; });
      set('fcount',fbad); set('ftwice',ftw);
      const fl=D.map(d=>sum(d.reinf.filter(x=>P.marks[x.id]==='o'))), fm=fl.reduce((a,v)=>a+v,0)/N; set('funb',+(fm>=3&&(Math.max(...fl)>fm*1.6+2||Math.min(...fl)<fm*0.4-1)));
      /* jadida chaque jour */
      const blue=items.filter(it=>P.marks[it.id]==='b'&&levelOf(P,it.sn)!=='x'); set('jad',+blue.some(it=>D.some(d=>!d.reinf.some(x=>x.id===it.id))));
    }
    if(qset){ const st=hzStats(id), real=st.hizb/P.loop.n; rec.qoff=+(Math.abs(real-P.loop.q)/P.loop.q>0.25); }
  }catch(e){ rec.err=String(e).slice(0,160); }
  out.push(rec);
}
return out; }