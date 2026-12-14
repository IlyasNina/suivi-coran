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
R="0 1px 1.5px rgba(60,50,30,.35),0 0 0 .5px rgba(60,50,30,.15),inset 0 1px 0 #fff"
W="linear-gradient(160deg,#ffffff,#ece8df)"; G="linear-gradient(160deg,#168070,#0C5F51)"
BASE=f"html body .clschip{{border:0!important;background:{W}!important;box-shadow:{R}!important;color:#0E6B5C!important}}html body .clschip small{{color:#6b6b6b}}"
ON="html body .clschip[aria-pressed=true]"
A=BASE+f"html body .clschip{{border-radius:9px!important}}{ON}{{background:{G}!important;color:#fff!important;box-shadow:0 1px 2px rgba(0,40,30,.45),inset 0 1px 0 rgba(255,255,255,.25)!important}}{ON} small{{color:#fff}}"
B=BASE+f"html body .clschip{{color:#1B2B26!important;height:36px;padding:0 15px!important}}html body .clschip.plus{{width:36px;padding:0!important;justify-content:center;border-radius:50%!important;font-size:21px!important;font-weight:300!important;color:#6b6b6b!important}}{ON}{{background:{G}!important;color:#fff!important}}{ON} small{{color:#fff}}"
C=BASE+f"html body .clschip{{border-radius:9px!important;color:#6b6b6b!important}}{ON}{{background:#E6F2EE!important;color:#0A4A40!important;box-shadow:inset 0 1.5px 3px rgba(10,74,64,.3),0 0 0 1.5px #0E6B5C!important}}{ON} small{{color:#0A4A40}}"
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    base=B[:B.index(ON+"{")]
    V=[('v1',base+f"{ON}{{background:#D9EEE7!important;color:#0A4A40!important}}{ON} small{{color:#0A4A40}}"),
       ('v2',base+f"{ON}{{box-shadow:0 0 0 2px #0E6B5C,0 1px 2px rgba(60,50,30,.3)!important;color:#0E6B5C!important}}{ON} small{{color:#0E6B5C}}"),
       ('v3',base+f"{ON}{{background:#EFE8D6!important;box-shadow:inset 2px 2px 5px rgba(120,100,60,.3),inset -2px -2px 4px rgba(255,255,255,.85)!important;color:#0E6B5C!important}}{ON} small{{color:#0E6B5C}}"),
       ('v4',base+f"{ON}{{background:#F8EFD6!important;box-shadow:0 0 0 2px #C9A227,0 1px 2px rgba(60,50,30,.25)!important;color:#1B2B26!important}}")]
    css=V[0][1]
    WRAP="html body .clsbar{flex-wrap:wrap;overflow:visible;row-gap:10px}"
    for name,extra,sc,h in (('e1','',0,132),('e3',WRAP,0,182)):
      pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
      await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-nouveautes','1.17.2')")
      await pg.goto('http://127.0.0.1:8766/v2/index.html'); await pg.wait_for_timeout(1500)
      await pg.evaluate("""()=>{state.teacher=1;const C=[['caaa','Lundi 18h',6],['cbbb','Mercredi',8],['cccc','Samedi matin',5],['cddd','Adultes',4]];state.classes=C.map(c=>({id:c[0],name:c[1]}));state.order=[];C.forEach(c=>{for(let i=0;i<c[2];i++){const k=c[0]+i;state.profiles[k]={name:'E'+i,kind:'adult',marks:{},fresh:{},done:{},extra:[],levels:{},loop:{n:7,start:'2026-12-14'},cls:c[0]};state.order.push(k);}});hcls='cbbb';screen='home';main='suivi';render();}""")
      await pg.add_style_tag(content=FONT+css+extra); await pg.wait_for_timeout(600)
      await pg.evaluate("()=>{document.querySelectorAll('.clschip small').forEach(e=>e.textContent='('+e.textContent+')');document.querySelector('#hq').placeholder='Rechercher un(e) élève';}")
      await pg.evaluate(f"document.querySelector('.clsbar').scrollLeft={sc}"); await pg.wait_for_timeout(200)
      y=(await pg.locator('.hsearch').bounding_box())['y']
      await pg.screenshot(path=name+'.png',clip={'x':0,'y':y-12,'width':390,'height':h}); await pg.close()
    await b.close()
asyncio.run(m())
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
items=[('e1.png','1 ligne (on glisse pour le reste)'),('e3.png','2 lignes')]
ims=[Image.open(f_).convert('RGB') for f_,_ in items]
out=Image.new('RGB',(820,sum(i.height+70 for i in ims)+20),'#4a4a4a'); d=ImageDraw.Draw(out); y=10
for (fn,t),im in zip(items,ims):
  d.text((20,y+14),t,font=f,fill='white'); out.paste(im,(20,y+60)); y+=im.height+70
out.save('maquette classes parentheses.png')
