import sys,json; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *
srv=start(port=8874)
def lst(pg,n=40): 
    print(pg.evaluate("""()=>[...document.querySelectorAll('button,input,select')].filter(b=>b.offsetParent).slice(0,%d).map(b=>b.tagName[0]+'|'+(b.dataset.act||'')+'|'+(b.dataset.id||b.dataset.k||b.dataset.t||'')+'|'+(b.id||'')+'|'+b.className+'|'+(b.textContent||b.value||'').trim().slice(0,16).replace(/\\n/g,' ')).join('\\n')"""%n))
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690})
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(demo_state())))
    pg=ctx.new_page(); e=[]; pg.on('pageerror',lambda x:e.append(str(x))); pg.goto('http://localhost:8874/index.html'); pg.wait_for_timeout(1000)
    pg.click('text=Amina'); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/hdt/e1.png')
    print('--- suivi'); lst(pg,34)
    pg.click('[data-act=tab].gear'); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/hdt/e2.png')
    print('--- réglages'); lst(pg,30)
    print(e)
srv.terminate()
