import sys,json; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *
srv=start(port=8877)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690})
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(demo_state())))
    pg=ctx.new_page(); pg.goto('http://localhost:8877/index.html'); pg.wait_for_timeout(900)
    pg.click('text=Amina'); pg.wait_for_timeout(400)
    pg.click('[data-act=tab].gear'); pg.wait_for_timeout(400); pg.click('[data-act=vopt]'); pg.wait_for_timeout(300)
    pg.click('[data-act=tab]:has-text("المتابعة")'); pg.wait_for_timeout(400)
    pg.click("[data-act=acc]:has-text('جزء عمّ')"); pg.wait_for_timeout(300)
    pg.click('[data-act=brush].st-e'); pg.wait_for_timeout(300); pg.click('[data-id=s78]'); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/hdt/x4.png')
    print(pg.evaluate("""()=>[...document.querySelectorAll('button,input,select')].filter(b=>b.offsetParent).slice(0,16).map(b=>(b.dataset.act||'')+'|'+b.className+'|'+(b.textContent||b.value||'').trim().slice(0,25).replace(/\\n/g,' ')).join('\\n')"""))
srv.terminate()
