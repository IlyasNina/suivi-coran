import json,sys
sys.path.insert(0,'/tmp/aud')
from setup import *
prof=json.load(open('/tmp/aud/her.json'))['profiles']['pmwjczotb20l']
srv=start(port=8815)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':390,'height':780},device_scale_factor=1)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');")
    pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto('http://localhost:8815/v2/index.html'); pg.wait_for_timeout(1500)
    pg.click('[data-act=newadult]'); pg.locator('input').first.fill('H'); pg.locator('[data-act=avpick]').first.click(); pg.click('[data-act=create]'); pg.wait_for_timeout(800)
    pg.evaluate("(prof)=>{const P=state.profiles[pk]; for(const k of Object.keys(prof)) P[k]=prof[k]; if(typeof save==='function')save(); if(typeof render==='function')render();}",prof); pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/aud/s_suivi.png')
    pg.locator('[data-act=tab]',has_text='القرآن').click(); pg.wait_for_timeout(500)
    pg.click('[data-act=qread]'); pg.wait_for_timeout(700); pg.locator('.top [data-act=qlist], [data-act=qlist]').first.click(); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/aud/s_coran.png')
    print(pg.evaluate("[...document.querySelectorAll('[data-act]')].map(e=>e.dataset.act).filter((v,i,a)=>a.indexOf(v)===i).join(',')")[:400]); print(errs)
srv.terminate()
