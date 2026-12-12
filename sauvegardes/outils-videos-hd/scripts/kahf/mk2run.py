import sys,json,datetime; sys.path.insert(0,'/tmp/hdt')
from engine import fonts; from st import rich_state
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
BOOK="url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23B8860B' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M12 7v14'/><path d='M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z'/></svg>\")"
DOTS="url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 34'><circle cx='17' cy='17' r='15.5' fill='none' stroke='%23B8860B' stroke-width='3' stroke-linecap='round' stroke-dasharray='0.1 6.1'/></svg>\")"
V0={
 'A':".tl-k .tl-dot:not(.on){border-style:solid!important;border-width:3px}",
 'B':".tl-k .tl-dot:not(.on){border:2px solid #B8860B!important;background:#F7EDD3 "+BOOK+" center/17px no-repeat}",
 'C':".tl-k .tl-dot:not(.on){border:0!important;background:"+DOTS+" center/34px no-repeat}",
 'D':".tl-k .tl-dot:not(.on){border-style:solid!important;border-color:rgba(184,134,11,.4)!important}",
}
V={'A':".tl-k .tl-dot:not(.on){border:0!important;background:"+'url("data:image/svg+xml;utf8,<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 34 34\'><circle cx=\'17.000\' cy=\'1.500\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'22.932\' cy=\'2.680\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'27.960\' cy=\'6.040\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'31.320\' cy=\'11.068\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'32.500\' cy=\'17.000\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'31.320\' cy=\'22.932\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'27.960\' cy=\'27.960\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'22.932\' cy=\'31.320\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'17.000\' cy=\'32.500\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'11.068\' cy=\'31.320\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'6.040\' cy=\'27.960\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'2.680\' cy=\'22.932\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'1.500\' cy=\'17.000\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'2.680\' cy=\'11.068\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'6.040\' cy=\'6.040\' r=\'1.5\' fill=\'%23B8860B\'/><circle cx=\'11.068\' cy=\'2.680\' r=\'1.5\' fill=\'%23B8860B\'/></svg>")'+" center/34px no-repeat}",'B':".tl-k .tl-dot:not(.on){border:0!important;background:"+'url("data:image/svg+xml;utf8,<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 34 34\'><circle cx=\'17.000\' cy=\'1.500\' r=\'1.8\' fill=\'%23B8860B\'/><circle cx=\'24.750\' cy=\'3.577\' r=\'1.8\' fill=\'%23B8860B\'/><circle cx=\'30.423\' cy=\'9.250\' r=\'1.8\' fill=\'%23B8860B\'/><circle cx=\'32.500\' cy=\'17.000\' r=\'1.8\' fill=\'%23B8860B\'/><circle cx=\'30.423\' cy=\'24.750\' r=\'1.8\' fill=\'%23B8860B\'/><circle cx=\'24.750\' cy=\'30.423\' r=\'1.8\' fill=\'%23B8860B\'/><circle cx=\'17.000\' cy=\'32.500\' r=\'1.8\' fill=\'%23B8860B\'/><circle cx=\'9.250\' cy=\'30.423\' r=\'1.8\' fill=\'%23B8860B\'/><circle cx=\'3.577\' cy=\'24.750\' r=\'1.8\' fill=\'%23B8860B\'/><circle cx=\'1.500\' cy=\'17.000\' r=\'1.8\' fill=\'%23B8860B\'/><circle cx=\'3.577\' cy=\'9.250\' r=\'1.8\' fill=\'%23B8860B\'/><circle cx=\'9.250\' cy=\'3.577\' r=\'1.8\' fill=\'%23B8860B\'/></svg>")'+" center/34px no-repeat}",'C':".tl-k .tl-dot:not(.on){border:0!important;background:"+'url("data:image/svg+xml;utf8,<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 34 34\'><path d=\'M15.178 1.607 A15.5 15.5 0 0 1 18.822 1.607\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M23.119 2.759 A15.5 15.5 0 0 1 26.274 4.581\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M29.419 7.726 A15.5 15.5 0 0 1 31.241 10.881\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M32.393 15.178 A15.5 15.5 0 0 1 32.393 18.822\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M31.241 23.119 A15.5 15.5 0 0 1 29.419 26.274\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M26.274 29.419 A15.5 15.5 0 0 1 23.119 31.241\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M18.822 32.393 A15.5 15.5 0 0 1 15.178 32.393\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M10.881 31.241 A15.5 15.5 0 0 1 7.726 29.419\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M4.581 26.274 A15.5 15.5 0 0 1 2.759 23.119\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M1.607 18.822 A15.5 15.5 0 0 1 1.607 15.178\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M2.759 10.881 A15.5 15.5 0 0 1 4.581 7.726\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M7.726 4.581 A15.5 15.5 0 0 1 10.881 2.759\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/></svg>")'+" center/34px no-repeat}",'D':".tl-k .tl-dot:not(.on){border:0!important;background:"+'url("data:image/svg+xml;utf8,<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 34 34\'><path d=\'M13.976 1.798 A15.5 15.5 0 0 1 20.024 1.798\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M25.611 4.112 A15.5 15.5 0 0 1 29.888 8.389\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M32.202 13.976 A15.5 15.5 0 0 1 32.202 20.024\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M29.888 25.611 A15.5 15.5 0 0 1 25.611 29.888\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M20.024 32.202 A15.5 15.5 0 0 1 13.976 32.202\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M8.389 29.888 A15.5 15.5 0 0 1 4.112 25.611\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M1.798 20.024 A15.5 15.5 0 0 1 1.798 13.976\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/><path d=\'M4.112 8.389 A15.5 15.5 0 0 1 8.389 4.112\' stroke=\'%23B8860B\' stroke-width=\'3\' stroke-linecap=\'round\' fill=\'none\'/></svg>")'+" center/34px no-repeat}"}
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
        f=f'/tmp/hdt/kahf3/v2_{k}{on}.png'; g.screenshot(path=f,clip={'x':0,'y':r['y']-10,'width':390,'height':r2['y']+r2['height']-r['y']+20})
        shots[(k,on)]=f; c.close()
    b.close()
ims={k:Image.open(f) for k,f in shots.items()}
W=max(i.width for i in ims.values()); H=max(i.height for i in ims.values())
pad=40; top=120; lab=90
canvas=Image.new('RGB',(4*W+5*pad, top+2*(H+lab)+pad),(236,232,222))
d=ImageDraw.Draw(canvas); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',48); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',36)
d.text((pad,30),"Cercle Al Kahf — espacement régulier (haut : pas coché · bas : coché)",font=F,fill=(30,30,30))
names={'A': '1 · 16 petits points', 'B': '2 · 12 points un peu plus gros', 'C': '3 · 12 petits traits', 'D': '4 · 8 traits plus longs'}
for i,k in enumerate('ABCD'):
    x=pad+i*(W+pad)
    for j,on in enumerate((0,1)):
        y=top+j*(H+lab)
        d.text((x,y+20),names[k]+(' — coché' if on else ''),font=f2,fill=(60,60,60))
        canvas.paste(ims[(k,on)],(x,y+lab-10))
canvas.save('/tmp/hdt/kahf3/Maquette cercle Al Kahf v2.png')
print(canvas.size)
