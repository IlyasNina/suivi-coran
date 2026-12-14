import asyncio,http.server,threading,functools
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8766),functools.partial(H,directory='/home/claude/suivi-coran')); threading.Thread(target=srv.serve_forever,daemon=True).start()
import base64
FONT=''.join("@font-face{font-family:'Hanken Grotesk';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"%(w,base64.b64encode(open('node_modules/@fontsource/hanken-grotesk/files/hanken-grotesk-latin-%d-normal.woff2'%w,'rb').read()).decode()) for w in (400,500,600,700))

def inp(css,ic='var(--muted)'):
  return "html body .hsearch input{%s}html body .hsearch svg{stroke:%s}"%(css,ic)
IN="box-shadow:inset 2px 2px 6px rgba(120,100,60,.22),inset -2px -2px 4px rgba(255,255,255,.9);border-color:transparent;"
V=[('a1','A1 · creusée blanche',inp(IN+"background:#fff;border:1.5px solid #E6DFCB")),
('a2','A2 · creusée grise',inp(IN+"background:#E9E9E4",'#4A5852')),
('a3','A3 · creusée vert d’eau',inp("background:#E3EEE8;border-color:transparent;box-shadow:inset 2px 2px 6px rgba(20,80,65,.2),inset -2px -2px 4px rgba(255,255,255,.9);color:#0A4A40",'#0F6A5B')),
('a4','A4 · creusée, loupe en bouton vert',inp(IN+"background:#EFE8D6;padding-left:54px")+"html body .hsearch svg{left:6px;top:50%;margin-top:-17px;width:34px;height:34px;box-sizing:border-box;padding:7px;border-radius:10px;background:#0F6A5B;stroke:#fff;stroke-width:2.4}")]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for name,_,css in V:
      pg=await b.new_page(viewport={'width':390,'height':900},device_scale_factor=2)
      await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-nouveautes','1.17.2')")
      await pg.goto('http://127.0.0.1:8766/v2/index.html'); await pg.wait_for_timeout(1500)
      await pg.evaluate("""()=>{state.teacher=1;state.classes=[{id:'caaa',name:'Lundi 9h30'},{id:'cbbb',name:'Tajwid'}];state.profiles.n={name:'Nina',kind:'adult',marks:{},fresh:{},done:{},extra:[],levels:{},loop:{n:7,start:'2026-12-14'},cls:'cbbb'};state.order=['n'];hcls='';hoff=false;screen='home';main='suivi';render();}""")
      await pg.add_style_tag(content=FONT+css); await pg.wait_for_timeout(400)
      top=(await pg.locator('.hsearch').bounding_box())['y']-14
      last=await pg.locator('.pcard.add').last.bounding_box()
      await pg.screenshot(path=name+'.png',full_page=True,clip={'x':0,'y':top,'width':390,'height':last['y']+last['height']+14-top}); await pg.close()
    await b.close()
asyncio.run(m())
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',32)
ims=[Image.open(n+'.png').convert('RGB') for n,_,_ in V]
h=max(i.height for i in ims)+70
o=Image.new('RGB',(2*820+20,2*h+20),'#4a4a4a'); d=ImageDraw.Draw(o)
for k,((n,t,_),im) in enumerate(zip(V,ims)):
  x=20+(k%2)*820; y=10+(k//2)*h; d.text((x,y+14),t,font=f,fill='white'); o.paste(im,(x,y+60))
o.save('maquette recherche A.png')
