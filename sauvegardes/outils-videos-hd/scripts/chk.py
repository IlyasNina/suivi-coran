import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for vp,dpr in [((390,844),3),((450,690),2)]:
        c=b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=dpr)
        c.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-v2',JSON.stringify({profiles:[{id:'p1',name:'Test'}]}));}")
        g=c.new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
        g.goto('http://localhost:8897/index.html'); g.wait_for_timeout(1500)
        print(vp,'news:',g.locator('#nwov').count(), g.locator('#nwov .nwv').inner_text() if g.locator('#nwov').count() else '', 'errs',errs)
        c.close()
    b.close()
