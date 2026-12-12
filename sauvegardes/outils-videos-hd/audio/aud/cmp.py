import json,sys
sys.path.insert(0,'/tmp/aud')
from setup import *
prof=json.load(open('/tmp/aud/her.json'))['profiles']['pmwjczotb20l']
srv=start(port=8821)
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm in ('old','v2'):
        ctx=b.new_context(viewport={'width':450,'height':690},device_scale_factor=2)
        ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');")
        pg=ctx.new_page(); pg.goto(f'http://localhost:8821/{nm}/index.html'); pg.wait_for_timeout(1200)
        pg.click('[data-act=newadult]'); pg.locator('input').first.fill('Amina'); pg.locator('[data-act=avpick]').first.click(); pg.click('[data-act=create]'); pg.wait_for_timeout(800)
        pg.evaluate("(prof)=>{const P=state.profiles[pk]; for(const k of Object.keys(prof)) P[k]=prof[k]; render();}",prof); pg.wait_for_timeout(500)
        pg.evaluate("()=>{const e=[...document.querySelectorAll('.row[data-act=paint]')].find(x=>x.textContent.includes('النبأ'));window.scrollTo(0,scrollY+e.getBoundingClientRect().top-300)}"); pg.wait_for_timeout(300)
        pg.screenshot(path=f'/tmp/aud/cmp_{nm}_suivi.png')
        pg.locator('[data-act=tab]',has_text='المراجعة').click(); pg.wait_for_timeout(500)
        pg.click('[data-act=loop]'); pg.wait_for_timeout(600)
        pg.evaluate("()=>{const e=document.querySelector('.lvrow');window.scrollTo(0,scrollY+e.getBoundingClientRect().top-200)}"); pg.wait_for_timeout(300)
        pg.screenshot(path=f'/tmp/aud/cmp_{nm}_loop.png')
        ctx.close()
srv.terminate()
