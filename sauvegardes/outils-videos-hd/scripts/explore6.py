import sys,json,datetime; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *; from st import *
srv=start(port=8880)
def lst(pg,n=80):
    print(pg.evaluate("""()=>[...document.querySelectorAll('button,input')].filter(b=>b.offsetParent).slice(0,%d).map(b=>(b.dataset.act||'')+'|'+(b.dataset.id||b.dataset.k||b.dataset.s||'')+'|'+b.className+'|'+(b.textContent||b.value||'').trim().slice(0,22).replace(/\\s+/g,' ')).join('\\n')"""%n))
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690})
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(demo_state(rich_marks()))))
    pg=ctx.new_page(); pg.clock.install(time=datetime.datetime.fromisoformat(CLOCK)); pg.goto('http://localhost:8880/index.html'); pg.wait_for_timeout(900)
    pg.click('text=Amina'); pg.wait_for_timeout(400)
    pg.click('[data-act=tab].gear'); pg.wait_for_timeout(300); pg.click('[data-act=vopt]'); pg.wait_for_timeout(300)
    pg.click('button.tab:has-text("المتابعة")'); pg.wait_for_timeout(300)
    pg.click('[data-act=acc]:has-text("جزء عمّ")'); pg.click('[data-act=brush].st-e'); pg.click('[data-id=s78]'); pg.wait_for_timeout(300)
    pg.fill('input[type=text]','15'); pg.click('[data-act=vsok]'); pg.wait_for_timeout(400)
    print(pg.evaluate("()=>JSON.stringify(state.profiles.pamina.marks)"), pg.evaluate("()=>JSON.stringify(Object.keys(state.profiles.pamina))"))
    pg.click('button.tab:has-text("المراجعة")'); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/hdt/m1.png',full_page=True); lst(pg)
    pg.click('[data-act=loop]'); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/hdt/m2.png',full_page=True); print('--- loop'); lst(pg,120)
    print(pg.evaluate("()=>document.documentElement.scrollHeight"))
srv.terminate()
