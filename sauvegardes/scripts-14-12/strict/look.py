import asyncio,http.server,threading,functools,json,sys
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8851),functools.partial(H,directory='/tmp/strict')); threading.Thread(target=srv.serve_forever,daemon=True).start()
JS=open('/tmp/st/audit.js').read()
# même générateur, mais on renvoie le détail jour par jour du plan
JS=JS.replace("  out.push(rec);\n}","""  try{ const D=buildCycle(id,0).days; const s=a=>a.reduce((x,it)=>x+itemW(it),0);
    rec.days=D.map(d=>{ const sc=daySecs(id,d); const q=mode==='hizb'?d.hz.reduce((x,z)=>x+z.w,0):s(d.block); return {q:+q.toFixed(1),f:+s(sc.oranges).toFixed(1),u:(mode==='hizb'?d.hz.map(z=>+z.w.toFixed(1)):d.block.map(it=>+itemW(it).toFixed(1))),who:(mode==='hizb'?[].concat(...d.hz.map(z=>z.parts.map(p=>p.it.sn+(p.it.kind==='b'?':'+p.a:'')))):d.block.map(it=>it.kind==='b'?it.sn+':p'+it.p:'s'+it.n))}; });
  }catch(e){ rec.e2=String(e); }
  out.push(rec);
}""")
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page()
    await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1')")
    await pg.goto('http://127.0.0.1:8851/index.html'); await pg.wait_for_timeout(1500)
    for seed in map(int,sys.argv[1:]):
        r=(await pg.evaluate(JS,[seed,1]))[0]
        print('seed',seed,r['mode'],'N',r['N'],'k',r['k'],'mean',round(r['mean'],1),r.get('e2',''))
        for i,d in enumerate(r['days']): w=d['who']; print('  j%d q=%s f=%s'%(i+1,d['q'],d['f']), d['u'][:8], (w[:3]+['…']+w[-3:]) if len(w)>7 else w)
    await b.close()
asyncio.run(m())
