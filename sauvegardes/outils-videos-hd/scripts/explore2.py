import sys,json; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *
srv=start(port=8875)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690})
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(demo_state())))
    pg=ctx.new_page(); pg.goto('http://localhost:8875/index.html'); pg.wait_for_timeout(1000)
    print(pg.evaluate("()=>{ const it=itemsFor('pamina'); return it.filter(i=>i.sn===2||i.id.startsWith('s2')||i.id.startsWith('b')||i.id.startsWith('p')).slice(0,6).map(i=>JSON.stringify(i)).join('\\n')+'\\n'+it.length }"))
    pg.click('text=Amina'); pg.wait_for_timeout(500); pg.click("[data-act=acc]:has-text('البقرة')"); pg.wait_for_timeout(400)
    print(pg.evaluate("()=>[...document.querySelectorAll('[data-act=paint]')].slice(0,6).map(b=>b.dataset.id+'|'+b.textContent.trim().replace(/\\s+/g,' ').slice(0,20)).join('\\n')"))
srv.terminate()
