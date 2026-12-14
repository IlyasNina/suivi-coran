import asyncio,http.server,threading,functools,json
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
def serve(d,port):
  s=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=d)); threading.Thread(target=s.serve_forever,daemon=True).start()
serve('/tmp/proto',8798); serve('/home/claude/suivi-coran',8799)
js=open('audit.js').read().replace("const rec={seed:seed,fam:fam,mode:mode,N:N};","const t0=performance.now(); buildCycle(id,0); out.push(performance.now()-t0); continue; const rec={};")
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for port,n in ((8799,'avant'),(8798,'apres')):
      pg=await b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-nouveautes','1.17.2')")
      await pg.goto('http://127.0.0.1:%d/index.html'%port); await pg.wait_for_timeout(1500)
      r=sorted(await pg.evaluate(js,[1,1500]))
      print(n,'median',round(r[750]),'ms p99',round(r[1485]),'max',round(r[-1]),errs[:2])
      if n=='apres':
        await pg.reload(); await pg.wait_for_timeout(1500)
        data=json.load(open('/mnt/user-data/uploads/982dddb8-suivi-coran-2026-12-14.json'))
        await pg.evaluate("(d)=>{Object.assign(state,sanitize(d)); pk=state.order[0]; screen='profile'; main='plan'; tab='plan'; selDay=0; render();}",data)
        await pg.wait_for_timeout(400); await pg.locator('.tl-dot').first.click(); await pg.wait_for_timeout(300)
        await pg.set_viewport_size({'width':390,'height':1000}); await pg.screenshot(path='plan.png')
        print('erreurs écran',errs)
    await b.close()
asyncio.run(m())
