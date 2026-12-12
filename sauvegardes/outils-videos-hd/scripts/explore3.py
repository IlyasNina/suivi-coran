import sys,json; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *
srv=start(port=8876)
def lst(pg,n=30):
    print(pg.evaluate("""()=>[...document.querySelectorAll('button,input')].filter(b=>b.offsetParent).slice(0,%d).map(b=>(b.dataset.act||'')+'|'+(b.dataset.id||'')+'|'+b.className+'|'+(b.textContent||b.value||'').trim().slice(0,22).replace(/\\n/g,' ')).join('\\n')"""%n))
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690})
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(demo_state())))
    pg=ctx.new_page(); pg.goto('http://localhost:8876/index.html'); pg.wait_for_timeout(900)
    pg.click('text=Amina'); pg.wait_for_timeout(400)
    pg.click('[data-act=tab].gear'); pg.wait_for_timeout(400); pg.click('[data-act=vopt]'); pg.wait_for_timeout(400)
    pg.screenshot(path='/tmp/hdt/x1.png'); 
    pg.click('[data-act=tab]:has-text("المتابعة")'); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/hdt/x2.png'); lst(pg,25)
    pg.click("[data-act=acc]:has-text('جزء عمّ')"); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/hdt/x3.png'); lst(pg,45)
srv.terminate()
