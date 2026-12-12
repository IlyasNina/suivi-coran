import sys,json,datetime; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *
srv=start(port=8893)
def L(pg,n=60):
    print(pg.evaluate("""()=>[...document.querySelectorAll('button,input,select,textarea,a')].filter(b=>b.offsetParent&&b.getBoundingClientRect().height>0).slice(0,%d).map(b=>b.tagName[0]+'|'+(b.dataset.act||'')+'|'+(b.dataset.id||b.dataset.k||b.dataset.c||'')+'|'+b.className+'|'+(b.placeholder||'')+'|'+(b.textContent||b.value||'').trim().slice(0,20).replace(/\\s+/g,' ')+'|'+Math.round(b.getBoundingClientRect().y)).join('\\n')"""%n))
st={"v":2,"updatedAt":1,"createdAt":1,"backupAt":1765000000000,"settings":{"fo":2,"fb":4,"fd":7,"res":3},"order":["pamina"],
 "profiles":{"pamina":{"name":"أمينة","kind":"adult","avatar":"femme-f","marks":{"s1":"v"}}},"classes":[],"groups":[]}
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690}); fonts(ctx)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-install-ok','1');localStorage.setItem('suivi-backup-snooze',String(Date.now()+9e9));localStorage.setItem('suivi-coran-lang','ar');if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('suivi-coran-v2',%s);}"%json.dumps(json.dumps(st)))
    pg=ctx.new_page(); e=[]; pg.on('pageerror',lambda x:e.append(str(x))); pg.goto('http://localhost:8893/v2/index.html'); pg.wait_for_timeout(1000)
    pg.screenshot(path='/tmp/hdt/en/g1.png')
    pg.click('[data-act=teacher]'); pg.wait_for_timeout(500); pg.click('[data-act=newcls]'); pg.wait_for_timeout(500)
    print('=== newcls'); L(pg)
    srv.terminate() if False else None
    inp=pg.locator('input:visible'); print(inp.count())
    pg.locator('input:visible').nth(1).fill('الأحد ٩ صباحا'); pg.locator('input:visible').nth(2).fill('https://zoom.us/j/123'); pg.click('[data-act=clssave]'); pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/hdt/en/g2.png'); print('=== after cls'); L(pg)
    pg.click('[data-act=newadult]'); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/hdt/en/g3.png'); print('=== newadult'); L(pg)
    def mk(name,av):
        if not pg.locator('#creator').is_visible(): pg.click('[data-act=newadult]'); pg.wait_for_timeout(300)
        pg.fill('input[placeholder="الاسم"]',name); pg.click('[data-act=clspick]'); pg.locator('[data-act=avpick]').nth(av).click(); pg.click('[data-act=create]'); pg.wait_for_timeout(500)
    mk('صوفيا',3); print('=== after create'); L(pg,40); pg.screenshot(path='/tmp/hdt/en/g4.png')
    print(pg.evaluate("()=>JSON.stringify({cls:state.classes,teacher:state.teacher,order:state.order,profs:Object.fromEntries(Object.entries(state.profiles).map(([k,v])=>[k,v]))})")[:2500])
    print(e)
srv.terminate()
