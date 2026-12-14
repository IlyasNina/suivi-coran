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

def sp(a,b,c,extra=''):
  return f"html body .hsearch{{margin-bottom:{a}px}}html body #hchips .clsbar{{margin-bottom:{b}px}}html body .profiles>.pcard.add:first-of-type{{margin-top:{c}px}}"+extra
S2=sp(24,30,18)
LINES=sp(24,0,0)+"#hchips{padding-bottom:24px;margin-bottom:24px;border-bottom:1.5px solid var(--line)}.profiles>#hlist{padding-bottom:24px;border-bottom:1.5px solid var(--line);margin-bottom:10px}"
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for name,css,mode in (('s0','',''),('s1',sp(18,20,10),''),('s2',S2,''),('s3',LINES,''),('n1',S2,'empty'),('n2',S2,'hint'),('n3',S2,'search')):
      pg=await b.new_page(viewport={'width':390,'height':1100},device_scale_factor=2)
      await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-nouveautes','1.17.2')")
      await pg.goto('http://127.0.0.1:8766/index.html'); await pg.wait_for_timeout(1500)
      await pg.evaluate("""()=>{state.teacher=1;state.classes=[{id:'caaa',name:'Lundi 9h30'},{id:'cbbb',name:'Tajwid'}];state.profiles.n={name:'Nina',kind:'adult',marks:{},fresh:{},done:{},extra:[],levels:{},loop:{n:7,start:'2026-12-14'},cls:'cbbb'};state.order=['n'];hcls='';screen='home';main='suivi';render();}""")
      await pg.add_style_tag(content=FONT+(css or '/**/'))
      if mode in ('empty','hint','search'):
        await pg.evaluate("""(m)=>{document.querySelectorAll('#hchips .clschip').forEach(e=>e.setAttribute('aria-pressed','false'));const l=document.getElementById('hlist');
          if(m==='empty'){l.innerHTML='';l.style.display='none';}
          if(m==='hint'){l.innerHTML='<p style="text-align:center;color:var(--muted);margin:6px 0">Choisis une classe pour voir tes élèves.</p>';}
          if(m==='search'){document.getElementById('hq').value='Ni';}}""",mode)
      await pg.wait_for_timeout(400)
      top=(await pg.locator('.hsearch').bounding_box())['y']-12
      last=await pg.locator('.pcard.add').last.bounding_box()
      await pg.screenshot(path=name+'.png',full_page=True,clip={'x':0,'y':top,'width':390,'height':last['y']+last['height']+14-top}); await pg.close()
    await b.close()
asyncio.run(m())
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',32)
def sheet(items,out_,cols):
  ims=[Image.open(n+'.png').convert('RGB') for n,_ in items]
  H=max(i.height for i in ims)+70; rows=(len(ims)+cols-1)//cols
  o=Image.new('RGB',(cols*820+20,rows*H+20),'#4a4a4a'); d=ImageDraw.Draw(o)
  for k,((n,t),im) in enumerate(zip(items,ims)):
    x=20+(k%cols)*820; y=10+(k//cols)*H; d.text((x,y+14),t,font=f,fill='white'); o.paste(im,(x,y+60))
  o.save(out_)
sheet([('s0','Actuel'),('s1','A · un peu d’air'),('s2','B · bien aéré'),('s3','C · aéré avec des lignes')],'maquette espacement.png',2)
sheet([('n1','1 · rien du tout'),('n2','2 · avec une petite phrase'),('n3','La recherche marche quand même')],'maquette aucune classe.png',3)
