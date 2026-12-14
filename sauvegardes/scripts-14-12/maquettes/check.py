import asyncio,http.server,threading,functools
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8766),functools.partial(H,directory='/home/claude/suivi-coran')); threading.Thread(target=srv.serve_forever,daemon=True).start()
import base64
FONT=''.join("@font-face{font-family:'Hanken Grotesk';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"%(w,base64.b64encode(open('node_modules/@fontsource/hanken-grotesk/files/hanken-grotesk-latin-%d-normal.woff2'%w,'rb').read()).decode()) for w in (400,500,600,700))
REL_BOX=""".seg{gap:4px!important;padding:5px!important;border-radius:19px!important;background:#EFE8D6!important;box-shadow:inset 2px 2px 5px rgba(120,100,60,.2),inset -2px -2px 4px rgba(255,255,255,.85)!important}
.seg button{border-radius:14px!important;color:var(--muted)!important;font-size:.9rem!important}
.seg button[aria-pressed=true]{background:linear-gradient(#fff,#F7F2E4)!important;box-shadow:2px 3px 6px rgba(120,100,60,.2)!important;color:var(--accent)!important}"""
GREY=".seglbl{font-size:.88rem!important;color:var(--muted)!important;font-weight:700!important;margin:12px 0 6px!important}"
INV=""".tcard .tl{font-weight:600!important;font-size:1.05rem!important;color:var(--ink)!important}
.tseg{gap:2px!important;padding:4px!important;border-radius:14px!important;background:#EDE7D6!important;box-shadow:none!important}
.tseg .tchip{border-radius:11px!important;color:#4A5852!important;font-size:1rem!important}
.tseg .tchip[aria-pressed=true]{background:#fff!important;box-shadow:0 1px 4px rgba(0,0,0,.18)!important;color:#0A4A40!important}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    async def page():
      pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
      await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-nouveautes','1.17.1');")
      await pg.goto('http://127.0.0.1:8766/v2/index.html'); await pg.wait_for_timeout(1500); return pg
    async def loop(css,out):
      pg=await page()
      await pg.evaluate("""()=>{const m={};for(let i=2;i<=49;i++)m['b'+i]='v';for(let i=78;i<=114;i++)m['s'+i]='v';
        state.profiles.t={name:'Habiba',kind:'adult',marks:m,fresh:{},done:{},extra:[2,3],levels:{},loop:{n:8,start:new Date().toISOString().slice(0,10),mode:'h'}};
        state.order=['t'];pk='t';screen='profile';main='plan';tab='loop';render();}""")
      await pg.add_style_tag(content=FONT+(css or "")); await pg.wait_for_timeout(600)
      await pg.screenshot(path=out,clip={'x':0,'y':0,'width':390,'height':460}); await pg.close()
    async def muta(css,out):
      pg=await page(); await pg.click('.nav >> text=Coran'); await pg.wait_for_timeout(400); await pg.click('[data-act=qmuta]'); await pg.wait_for_timeout(800)
      await pg.add_style_tag(content=FONT+(css or "")); await pg.wait_for_timeout(600)
      await pg.screenshot(path=out,clip={'x':0,'y':0,'width':390,'height':460}); await pg.close()
    for path in ('index.html','v2/index.html'):
      pg=await page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto('http://127.0.0.1:8766/'+path); await pg.wait_for_timeout(1500)
      t=await pg.evaluate('''()=>{const nw=(document.getElementById('nwov')||{}).innerText||'';state.profiles.t={name:'T',kind:'adult',marks:{},fresh:{},done:{},extra:[],levels:{},loop:{n:7,start:'2026-12-14'}};pk='t';return [APP_VERSION,nw.slice(0,90),levelOf(state.profiles.t,67),freqParts(levelOf(state.profiles.t,67),7).join(' ')]}''')
      print(path,t,errs)
    await b.close()
asyncio.run(m())
