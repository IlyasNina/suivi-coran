import sys,json; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *; from st import rich_marks
srv=start(port=8879)
def lst(pg,n=60):
    print(pg.evaluate("""()=>[...document.querySelectorAll('button,input')].filter(b=>b.offsetParent).slice(0,%d).map(b=>(b.dataset.act||'')+'|'+(b.dataset.id||b.dataset.k||'')+'|'+b.className+'|'+(b.textContent||b.value||'').trim().slice(0,22).replace(/\\s+/g,' ')).join('\\n')"""%n))
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690})
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(demo_state(rich_marks()))))
    pg=ctx.new_page(); pg.goto('http://localhost:8879/index.html'); pg.wait_for_timeout(900)
    pg.click('text=Amina'); pg.wait_for_timeout(400)
    pg.click('button.tab:has-text("المراجعة")'); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/hdt/m1.png'); print('--- mouraja'); lst(pg)
srv.terminate()
