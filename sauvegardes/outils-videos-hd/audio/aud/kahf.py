import sys,json; sys.path.insert(0,'/tmp/aud')
from setup import *
prof=json.load(open('/tmp/aud/her.json'))['profiles']['pmwjczotb20l']
srv=start(port=8826)
with sync_playwright() as p:
    b=p.chromium.launch()
    for L in ('fr','ar'):
        ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1)
        ctx.add_init_script(f"localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','{L}');")
        pg=ctx.new_page(); e=[]; pg.on('pageerror',lambda x:e.append(str(x))); pg.goto('http://localhost:8826/v2/index.html'); pg.wait_for_timeout(1000)
        pg.click('[data-act=newadult]'); pg.locator('input').first.fill('H'); pg.locator('[data-act=avpick]').first.click(); pg.click('[data-act=create]'); pg.wait_for_timeout(600)
        pg.evaluate("(prof)=>{const P=state.profiles[pk]; for(const k of Object.keys(prof)) P[k]=prof[k]; render();}",prof)
        pg.evaluate("()=>{tab='plan'; render();}"); pg.wait_for_timeout(500)
        print(pg.evaluate('()=>[selDay,todayWd(),document.querySelectorAll(".tl-sec").length,main]')); pg.evaluate("()=>{const e=document.querySelector('.tl-k'); e.scrollIntoView({block:'center'})}"); pg.wait_for_timeout(300)
        pg.screenshot(path=f'/tmp/aud/kahf_{L}.png')
        pg.click('.tl-k .tl-dot'); pg.wait_for_timeout(300); print(L,'k done:',pg.evaluate("()=>doneOf(pk,4).k"))
        pg.click('.kahf'); pg.wait_for_timeout(800); print(L,'page:',pg.evaluate("()=>qp"),e)
        # other day: no kahf
        pg.evaluate("()=>{tab='plan'; render();}"); pg.wait_for_timeout(300); pg.evaluate('()=>{qv=null; main="profile"; selDay=3; render();}'); pg.wait_for_timeout(300); print('jeudi kahf:',pg.locator('.tl-k').count(), pg.locator('.tl-sec').count())
        ctx.close()
srv.terminate()
