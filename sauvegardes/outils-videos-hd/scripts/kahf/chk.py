import sys,json,datetime; sys.path.insert(0,'/tmp/hdt')
from engine import fonts; from st import rich_state
from playwright.sync_api import sync_playwright
from PIL import Image
out=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for vw,dpr in [(390,3),(375,2)]:
      for on in (0,1):
        c=b.new_context(viewport={'width':vw,'height':844},device_scale_factor=dpr); fonts(c)
        c.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-install-ok','1');localStorage.setItem('suivi-coran-nouveautes','1.16.18');localStorage.setItem('suivi-coran-lang','fr');if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('suivi-coran-v2',%s);}"%json.dumps(json.dumps(rich_state())))
        g=c.new_page(); g.clock.install(time=datetime.datetime(2026,12,11,9,0)); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
        g.goto('http://localhost:8897/v2/index.html'); g.wait_for_timeout(1200)
        g.click('text=Amina'); g.wait_for_timeout(300); g.click('[data-act=tab]:has-text("Mouraja")'); g.wait_for_timeout(400)
        if on: g.locator('.tl-sec.tl-k .tl-dot').click(); g.wait_for_timeout(600)
        g.locator('.tl-sec.tl-k').scroll_into_view_if_needed()
        r=g.locator('.tl-sec.tl-k').bounding_box(); f=f'/tmp/hdt/kahf3/c{vw}{on}.png'
        g.screenshot(path=f,clip={'x':0,'y':r['y']-60,'width':vw,'height':r['height']+70}); out.append(f); print(vw,on,errs); c.close()
    b.close()
ims=[Image.open(f).resize((390,int(Image.open(f).height*390/Image.open(f).width))) for f in out]
H=max(i.height for i in ims); cv=Image.new('RGB',(390*4+30,H),(220,220,220))
for i,im in enumerate(ims): cv.paste(im,(i*400,0))
cv.save('/tmp/hdt/kahf3/chk.png')
