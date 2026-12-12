import sys,json,datetime; sys.path.insert(0,'/tmp/hdt')
from engine import *; from st import *
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690},device_scale_factor=1); fonts(ctx)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-v2',%s);Math.random=()=>0.37;"%json.dumps(json.dumps(rich_state())))
    pg=ctx.new_page(); pg.clock.install(time=datetime.datetime.fromisoformat(CLOCK)); pg.goto('http://localhost:8897/v2/index.html'); pg.wait_for_timeout(1200)
    pg.click('text=Amina'); pg.wait_for_timeout(400)
    pg.click('[data-act=tab]:has-text("Mouraja")'); pg.wait_for_timeout(400)
    pg.evaluate("window.scrollTo(0,400)"); pg.wait_for_timeout(300)
    print(pg.evaluate("()=>[scrollY, document.scrollingElement.scrollTop, getComputedStyle(document.documentElement).scrollBehavior]"))
    pg.evaluate("window.scrollTo({top:0,behavior:'instant'})"); pg.wait_for_timeout(500)
    print(pg.evaluate("()=>[scrollY, document.querySelector('[data-act=loop]').getBoundingClientRect().top]"))
    b.close()
