import asyncio,http.server,threading,functools
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8767),functools.partial(H,directory='/home/claude/suivi-coran')); threading.Thread(target=srv.serve_forever,daemon=True).start()
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for scheme in ('light','dark'):
      pg=await b.new_page(viewport={'width':390,'height':900},color_scheme=scheme); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-nouveautes','1.17.2')")
      await pg.goto('http://127.0.0.1:8767/index.html'); await pg.wait_for_timeout(1500)
      await pg.evaluate("""()=>{state.teacher=1;state.profiles.n={name:'Nina',kind:'adult',marks:{},fresh:{},done:{},extra:[],levels:{},loop:{n:7,start:'2026-12-14'},cls:'c1'};state.classes=[{id:'c1',name:'Tajwid'}];state.order=['n'];screen='home';main='suivi';render();}""")
      await pg.wait_for_timeout(300)
      await pg.fill('#hq','ni'); await pg.wait_for_timeout(300)
      print(scheme, await pg.evaluate("[getComputedStyle(document.querySelector('.hsearch input')).borderTopWidth,getComputedStyle(document.querySelector('.hsearch')).marginBottom,document.querySelector('#hlist').innerText]"),errs)
      await pg.fill('#hq',''); await pg.screenshot(path=scheme+'.png'); await pg.close()
    await b.close()
asyncio.run(m())
