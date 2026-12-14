import asyncio,http.server,threading,functools,json,sys,time
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8796),functools.partial(H,directory='/home/claude/suivi-coran')); threading.Thread(target=srv.serve_forever,daemon=True).start()
JS=open('/tmp/sim/audit.js').read(); start,total,limit,out=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page()
    await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1')")
    await pg.goto('http://127.0.0.1:8796/index.html'); await pg.wait_for_timeout(1500)
    t=time.time(); n=0
    with open(out,'a') as f:
      while n<total and time.time()-t<limit:
        r=await pg.evaluate(JS,[start+n,50]); n+=50
        for x in r: f.write(json.dumps(x)+'\n')
        f.flush()
    print('faits',n,'en',round(time.time()-t),'s')
    await b.close()
asyncio.run(m())
