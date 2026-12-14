import asyncio,http.server,threading,functools,datetime,json,sys,random
from playwright.async_api import async_playwright
def serve(d,port):
  class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
  s=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=d)); threading.Thread(target=s.serve_forever,daemon=True).start()
serve('/home/claude/suivi-coran/v2',8771); serve('/tmp/proto',8772)
data=json.load(open(sys.argv[1]))
JS="""([data,mode])=>{ Object.assign(state,sanitize(data)); const k=state.order[0]; pk=k; const P=state.profiles[k];
 const set=(a,b,l)=>{ for(let n=a;n<=b;n++) if((P.levels[n]||'n')!=='x') P.levels[n]=l; };
 if(mode!=='x1') set(78,114,mode==='x3'?'k3':'k2');
 settleHizb(); const pl=weekPlan(k,mondayOf(new Date()));
 return pl.map(d=>{ const sc=daySecs(k,d), sum=a=>a.reduce((x,it)=>x+itemW(it),0); return Math.round(d.hz.reduce((x,z)=>x+z.w,0)+sum(sc.oranges)+sum(sc.blues)); }); }"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for port,name in ((8771,'actuel'),(8772,'corrigé')):
      for mode in ('x1','x2','x3'):
        c=await b.new_context(timezone_id='Europe/Paris'); pg=await c.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.clock.install(time=datetime.datetime(2026,12,14,8,20,tzinfo=datetime.timezone.utc))
        await pg.goto('http://127.0.0.1:%d/index.html'%port); await pg.wait_for_timeout(1500)
        print(name,mode,await pg.evaluate(JS,[data,mode]),errs[:2]); await c.close()
    await b.close()
asyncio.run(m())
