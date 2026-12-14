import asyncio,http.server,threading,functools,datetime,json,sys
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8769),functools.partial(H,directory='/home/claude/suivi-coran')); threading.Thread(target=srv.serve_forever,daemon=True).start()
data=json.load(open(sys.argv[1]))
JS="""([data,juz2])=>{ const s=sanitize(data); Object.assign(state,s); const k=state.order[0]; pk=k; const P=state.profiles[k];
 if(juz2){ for(let n=78;n<=114;n++) if((P.levels[n]||'n')!=='x') P.levels[n]='k2'; }
 settleHizb();
 const plan=weekPlan(k,mondayOf(new Date()));
 return {n:P.loop.n,q:P.loop.q,days:plan.map((d,i)=>{ const sc=daySecs(k,d); const sum=a=>a.reduce((x,it)=>x+itemW(it),0);
   const amma=d.hz.filter(z=>z.r>=117).reduce((x,z)=>x+z.w,0);
   return {j:DAYS_SHORT[i],qad:+d.hz.reduce((x,z)=>x+z.w,0).toFixed(1),amma:+amma.toFixed(1),fr:+sum(sc.oranges).toFixed(1),jad:+sum(sc.blues).toFixed(1),
     lines:hizbLines(d.hz).replace(/<small[^>]*>/g,' [').replace(/<\\/small>/g,']').replace(/<\\/li>/g,' | ').replace(/<[^>]+>/g,''),frag:sc.oranges.map(itemLabel).join(', ')}; })}; }"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for juz2 in (False,True):
      c=await b.new_context(timezone_id='Europe/Paris'); pg=await c.new_page()
      await pg.clock.install(time=datetime.datetime(2026,12,14,8,20,tzinfo=datetime.timezone.utc))
      await pg.goto('http://127.0.0.1:8769/index.html'); await pg.wait_for_timeout(1500)
      r=await pg.evaluate(JS,[data,juz2])
      print('AMMA x2' if juz2 else 'ACTUEL','n=',r['n'],'q=',r['q'])
      for d in r['days']:
        print(d['j'],'qad',d['qad'],'(amma',d['amma'],') fr',d['fr'],'jad',d['jad'],'TOTAL',round(d['qad']+d['fr']+d['jad'],1))
        if not juz2: print('    ',d['lines'],'// FR:',d['frag'])
      await c.close()
    await b.close()
asyncio.run(m())
