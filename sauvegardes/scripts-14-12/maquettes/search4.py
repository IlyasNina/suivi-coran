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
IN="border-color:transparent;"
SH="box-shadow:inset 2px 2px 6px rgba(120,100,60,.22),inset -2px -2px 4px rgba(255,255,255,.9)"
V=[('k0','Actuel (bande blanche)',inp("background:#fff;border:1.5px solid transparent;"+SH)),
('k1','1 · creux jusqu’au bord',inp("background:#fff;border:0;"+SH)),
('k2','2 · creux plus doux',inp("background:#fff;border:0;box-shadow:inset 1px 2px 5px rgba(120,100,60,.2)")),
('k3','3 · creux plus marqué',inp("background:#fff;border:0;box-shadow:inset 2px 3px 8px rgba(120,100,60,.32)"))]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for name,_,css in V:
      pg=await b.new_page(viewport={'width':390,'height':900},device_scale_factor=5)
      await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-nouveautes','1.17.2')")
      await pg.goto('http://127.0.0.1:8766/v2/index.html'); await pg.wait_for_timeout(1500)
      await pg.evaluate("""()=>{state.teacher=1;state.classes=[{id:'caaa',name:'Lundi 9h30'},{id:'cbbb',name:'Tajwid'}];state.profiles.n={name:'Nina',kind:'adult',marks:{},fresh:{},done:{},extra:[],levels:{},loop:{n:7,start:'2026-12-14'},cls:'cbbb'};state.order=['n'];hcls='';hoff=false;screen='home';main='suivi';render();}""")
      await pg.add_style_tag(content=FONT+css); await pg.wait_for_timeout(400)
      bb=await pg.locator('.hsearch').bounding_box()
      await pg.screenshot(path=name+'.png',clip={'x':bb['x']-10,'y':bb['y']-12,'width':230,'height':118}); await pg.close()
    await b.close()
asyncio.run(m())
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',44)
ims=[Image.open(n+'.png').convert('RGB') for n,_,_ in V]
w,h=ims[0].size
o=Image.new('RGB',(w+40,len(ims)*(h+90)+20),'#4a4a4a'); d=ImageDraw.Draw(o)
for k,((n,t,_),im) in enumerate(zip(V,ims)):
  y=10+k*(h+90); d.text((20,y+20),t,font=f,fill='white'); o.paste(im,(20,y+80))
o.save('maquette recherche contour.png')
