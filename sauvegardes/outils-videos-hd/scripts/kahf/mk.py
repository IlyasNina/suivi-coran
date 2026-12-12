import sys,json,datetime; sys.path.insert(0,'/tmp/hdt')
from engine import fonts; from st import rich_state
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
BOOK="url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23B8860B' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M12 7v14'/><path d='M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z'/></svg>\")"
DOTS="url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 34'><circle cx='17' cy='17' r='15.5' fill='none' stroke='%23B8860B' stroke-width='3' stroke-linecap='round' stroke-dasharray='0.1 6.1'/></svg>\")"
V={
 'A':".tl-k .tl-dot:not(.on){border-style:solid!important;border-width:3px}",
 'B':".tl-k .tl-dot:not(.on){border:2px solid #B8860B!important;background:#F7EDD3 "+BOOK+" center/17px no-repeat}",
 'C':".tl-k .tl-dot:not(.on){border:0!important;background:"+DOTS+" center/34px no-repeat}",
 'D':".tl-k .tl-dot:not(.on){border-style:solid!important;border-color:rgba(184,134,11,.4)!important}",
}
ON=".tl-k .tl-dot.on{background:#B8860B!important;border-color:#B8860B!important;color:#fff!important}"
shots={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,css in V.items():
      for on in (0,1):
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=3); fonts(c)
        c.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-install-ok','1');localStorage.setItem('suivi-coran-nouveautes','1.16.18');localStorage.setItem('suivi-coran-lang','fr');if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('suivi-coran-v2',%s);}"%json.dumps(json.dumps(rich_state())))
        g=c.new_page(); g.clock.install(time=datetime.datetime(2026,12,11,9,0))
        g.goto('http://localhost:8897/index.html'); g.wait_for_timeout(1200)
        g.click('text=Amina'); g.wait_for_timeout(300); g.click('[data-act=tab][data-tab=mouraja], [data-act=tab]:has-text("Mouraja")'); g.wait_for_timeout(400)
        g.add_style_tag(content=css+ON)
        if on: g.locator('.tl-sec.tl-k .tl-dot').click(); g.wait_for_timeout(600)
        g.locator('.tl-sec.tl-k').scroll_into_view_if_needed(); g.evaluate("window.scrollBy(0,250)"); g.wait_for_timeout(300)
        r=g.locator('.tl-sec.tl-b').bounding_box(); r2=g.locator('.tl-sec.tl-k').bounding_box()
        f=f'/tmp/hdt/kahf3/{k}{on}.png'; g.screenshot(path=f,clip={'x':0,'y':r['y']-10,'width':390,'height':r2['y']+r2['height']-r['y']+20})
        shots[(k,on)]=f; c.close()
    b.close()
ims={k:Image.open(f) for k,f in shots.items()}
W=max(i.width for i in ims.values()); H=max(i.height for i in ims.values())
pad=40; top=120; lab=90
canvas=Image.new('RGB',(4*W+5*pad, top+2*(H+lab)+pad),(236,232,222))
d=ImageDraw.Draw(canvas); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',48); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',36)
d.text((pad,30),"Cercle Al Kahf — 4 propositions (haut : pas coché · bas : coché)",font=F,fill=(30,30,30))
names={'A':'A · Trait plein doré','B':'B · Doré clair + livre','C':'C · Petits points','D':'D · Trait plein léger'}
for i,k in enumerate('ABCD'):
    x=pad+i*(W+pad)
    for j,on in enumerate((0,1)):
        y=top+j*(H+lab)
        d.text((x,y+20),names[k]+(' — coché' if on else ''),font=f2,fill=(60,60,60))
        canvas.paste(ims[(k,on)],(x,y+lab-10))
canvas.save('/tmp/hdt/kahf3/Maquette cercle Al Kahf.png')
print(canvas.size)
