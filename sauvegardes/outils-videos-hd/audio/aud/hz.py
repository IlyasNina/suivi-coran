import sys,json; sys.path.insert(0,'/tmp/aud')
from setup import *
prof=json.load(open('/tmp/aud/her.json'))['profiles']['pmwjczotb20l']
srv=start(port=8824)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':402,'height':616},device_scale_factor=2)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');")
    pg=ctx.new_page(); pg.goto('http://localhost:8824/v2/index.html'); pg.wait_for_timeout(1000)
    pg.click('[data-act=newadult]'); pg.locator('input').first.fill('Amina'); pg.locator('[data-act=avpick]').first.click(); pg.click('[data-act=create]'); pg.wait_for_timeout(600)
    pg.evaluate("(prof)=>{const P=state.profiles[pk]; for(const k of Object.keys(prof)) P[k]=prof[k]; render();}",prof)
    pg.locator('[data-act=tab]',has_text='المراجعة').click(); pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/vfix/hz_new.png',full_page=True)
    print(pg.evaluate("()=>[...document.querySelectorAll('li, .seg button, [role=tab]')].map(e=>e.textContent.trim()).filter(t=>/البقرة|حزب|Hizb|Pages|الصفحات/.test(t)).slice(0,12)"))
    pg.click('[data-act=loop]'); pg.wait_for_timeout(500)
    print(pg.evaluate("()=>[...document.querySelectorAll('button')].map(e=>e.textContent.trim()).filter(t=>/Hizb|Pages|حزب|الصفحات|الأحزاب/.test(t))"))
    pg.screenshot(path='/tmp/vfix/loop_new.png')
srv.terminate()
