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
    GRID="html body .clsbar{display:grid;grid-template-columns:1fr 1fr;gap:10px;overflow:visible}html body .clschip{justify-content:center}html body .clschip.plus{width:100%;border-radius:999px!important}"
    LIST="""#mklist{background:#fff;border:1.5px solid var(--line);border-radius:18px;padding:6px 14px;margin:8px 0 0}
#mklist div{display:flex;justify-content:space-between;align-items:center;padding:11px 2px;border-bottom:1px solid var(--line);font-weight:700;font-size:.95rem}
#mklist div:last-child{border:0;color:var(--accent)}#mklist div.on{color:#0A4A40;background:#D9EEE7;border-radius:10px;padding-inline:10px;margin:0 -8px}
#mklist span i{font-style:normal;font-weight:600;opacity:.55;margin-inline-start:6px}#mklist em{font-style:normal;color:var(--muted)}"""
    PICK="""(open)=>{const bar=document.querySelector('.clsbar');const chev='<svg class="tchv" viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></svg>';
      const ic='<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3"/><path d="M3 19c0-3.5 3-5 6-5s6 1.5 6 5M16 5.5a3 3 0 010 5.5M18 14.500c2 .6 3 2.2 3 4.500"/></svg>';
      let h=`<div class="tselw" style="margin:0 0 4px"><span class="tic">${ic}</span><b style="font-size:17px">Mercredi (8)</b>${chev}</div>`;
      if(open){h+='<div id="mklist">'+[['Toutes',43],['Lundi 18h',6],['Mercredi',8],['Samedi matin',5],['Adultes',4],['Dimanche',7],['Débutantes',3],['Tajwid',6],['Vendredi soir',4]].map((c,i)=>`<div class="${c[0]==='Mercredi'?'on':''}"><span>${c[0]}<i>(${c[1]})</i></span><em>${i?'✎':''}</em></div>`).join('')+'<div><span>+ Nouvelle classe</span></div></div>';}
      bar.outerHTML=h;}"""
    for name,extra,mode,h in (('w','' + WRAP,None,372),('g',GRID,None,372),('d','',False,132),('o',LIST,True,610)):
      pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
      await pg.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-nouveautes','1.17.2')")
      await pg.goto('http://127.0.0.1:8766/v2/index.html'); await pg.wait_for_timeout(1500)
      await pg.evaluate("""()=>{state.teacher=1;const C=[['caaa','Lundi 18h',6],['cbbb','Mercredi',8],['cccc','Samedi matin',5],['cddd','Adultes',4],['ceee','Dimanche',7],['cfff','Débutantes',3],['cggg','Tajwid',6],['chhh','Vendredi soir',4]];state.classes=C.map(c=>({id:c[0],name:c[1]}));state.order=[];C.forEach(c=>{for(let i=0;i<c[2];i++){const k=c[0]+i;state.profiles[k]={name:'E'+i,kind:'adult',marks:{},fresh:{},done:{},extra:[],levels:{},loop:{n:7,start:'2026-12-14'},cls:c[0]};state.order.push(k);}});hcls='cbbb';screen='home';main='suivi';render();}""")
      await pg.add_style_tag(content=FONT+css+extra); await pg.wait_for_timeout(500)
      await pg.evaluate("()=>{document.querySelectorAll('.clschip small').forEach(e=>e.textContent='('+e.textContent+')');document.querySelector('#hq').placeholder='Rechercher un(e) élève';}")
      if mode is not None: await pg.evaluate(PICK,mode)
      await pg.wait_for_timeout(300)
      y=(await pg.locator('.hsearch').bounding_box())['y']
      await pg.set_viewport_size({'width':390,'height':1100}); await pg.wait_for_timeout(200)
      y=(await pg.locator('.hsearch').bounding_box())['y']
      await pg.screenshot(path=name+'.png',full_page=True,clip={'x':0,'y':y-12,'width':390,'height':h}); await pg.close()
    await b.close()
asyncio.run(m())
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
items=[('w.png','1 · Pastilles sur plusieurs lignes'),('g.png','2 · Deux colonnes'),('d.png','3 · Menu déroulant (fermé)'),('o.png','3 · Menu déroulant (ouvert)')]
ims=[Image.open(f_).convert('RGB') for f_,_ in items]
W1=800
out=Image.new('RGB',(W1*2+40, max(ims[0].height,ims[1].height)+70+ims[2].height+70+20),'#4a4a4a'); d=ImageDraw.Draw(out)
d.text((20,24),items[0][1],font=f,fill='white'); out.paste(ims[0],(20,70))
d.text((840,24),items[1][1],font=f,fill='white'); out.paste(ims[1],(840,70))
y=70+ims[0].height+20
d.text((20,y+10),items[2][1],font=f,fill='white'); out.paste(ims[2],(20,y+55))
d.text((840,y+10),items[3][1],font=f,fill='white'); out.paste(ims[3],(840,y+55))
out=out.crop((0,0,out.width,y+55+ims[3].height+20))
if out.height<y+55+ims[3].height+20: pass
full=Image.new('RGB',(out.width,y+55+ims[3].height+20),'#4a4a4a'); d=ImageDraw.Draw(full)
for t,im,x,yy in ((items[0][1],ims[0],20,24),(items[1][1],ims[1],840,24),(items[2][1],ims[2],20,y+10),(items[3][1],ims[3],840,y+10)):
  d.text((x,yy),t,font=f,fill='white'); full.paste(im,(x,yy+45))
full.save('maquette beaucoup de classes.png')
