import asyncio,http.server,threading,functools,json
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8831),functools.partial(H,directory='/home/claude/suivi-coran')); threading.Thread(target=srv.serve_forever,daemon=True).start()
BK=json.load(open('/mnt/user-data/uploads/982dddb8-suivi-coran-2026-12-14.json'))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(); c=await b.new_context(timezone_id='Europe/Paris'); pg=await c.new_page()
    await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-nouveautes','1.17.3')")
    await pg.goto('http://127.0.0.1:8831/index.html'); await pg.wait_for_timeout(1500)
    r=await pg.evaluate("""(bk)=>{ const st=bk.state||bk.data||bk; Object.assign(state,st); state.teacher=0;
      const id=Object.keys(state.profiles).find(k=>state.profiles[k].name==='Habiba'); pk=id; const P=state.profiles[id];
      const s=a=>Math.round(a.reduce((x,it)=>x+itemW(it),0)*10)/10;
      return weekPlan(id,mondayOf(new Date())).map(d=>{ const sc=daySecs(id,d); const q=Math.round(d.hz.reduce((a,z)=>a+z.w,0)*10)/10, f=s(sc.oranges), j=s(sc.blues.filter(it=>P.marks[it.id]==='b'));
        return {q:q,f:f,j:j,total:Math.round((q+f+j)*10)/10, fr:sc.oranges.map(it=>it.kind==='b'?'p'+it.p:'s'+it.n).join(' ')}; }); }""",BK)
    for n,x in zip(['lun','mar','mer','jeu','ven','sam','dim'],r): print(n,x)
    await b.close()
asyncio.run(m())
