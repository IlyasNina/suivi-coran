import sys,json,datetime; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud'); sys.path.insert(0,'/tmp/hdt/en')
from engine import *; from st_en import *
srv=start(port=8894)
def L(pg,n=60):
    print(pg.evaluate("""()=>[...document.querySelectorAll('button,input,select,textarea,a,label')].filter(b=>b.offsetParent&&b.getBoundingClientRect().height>0).slice(0,%d).map(b=>b.tagName[0]+'|'+(b.dataset.act||'')+'|'+(b.dataset.id||b.dataset.k||b.dataset.c||b.dataset.p||'')+'|'+b.className+'|'+(b.textContent||b.value||'').trim().slice(0,24).replace(/\\s+/g,' ')+'|'+Math.round(b.getBoundingClientRect().y)).join('\\n')"""%n))
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690}); fonts(ctx)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-install-ok','1');localStorage.setItem('suivi-backup-snooze',String(Date.now()+9e9));localStorage.setItem('suivi-coran-lang','ar');if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('suivi-coran-v2',%s);}"%json.dumps(json.dumps(en_state())))
    pg=ctx.new_page(); e=[]; pg.on('pageerror',lambda x:e.append(str(x))); pg.goto('http://localhost:8894/v2/index.html'); pg.wait_for_timeout(1000)
    print(pg.evaluate("()=>JSON.stringify([state.order,Object.keys(state.profiles),state.classes,state.teacher])")); pg.screenshot(path='/tmp/hdt/en/k1.png')
    pg.click('text=صوفيا'); pg.wait_for_timeout(500)
    pg.click('[data-act=brush].st-e'); pg.click('[data-id=s89]'); pg.wait_for_timeout(400); pg.fill('input[type=text]','10'); pg.click('[data-act=vsok]'); pg.wait_for_timeout(400)
    print(pg.evaluate("()=>JSON.stringify([state.profiles.psofia.marks.s89,state.profiles.psofia.cur])"))
    pg.click('button.tab:has-text("الحصة")'); pg.wait_for_timeout(700); pg.screenshot(path='/tmp/hdt/en/k2.png',full_page=True); print('=== seance'); L(pg,60)
    print(pg.evaluate("()=>itemsFor('psofia').length+' '+JSON.stringify(itemsFor({extra:[3],marks:{}}).filter(x=>x.sn===3).slice(-3))") if False else '')
    pg.click('[data-act=clsfilter][data-c=cclsa]'); pg.wait_for_timeout(300)
    pg.click('[data-act=ctlopen]'); pg.wait_for_timeout(700); pg.screenshot(path='/tmp/hdt/en/k9.png'); print('=== ctl'); L(pg,40)
    print(e)
srv.terminate()
