import sys,json,datetime; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *
srv=start(port=8892)
TREE=open('/tmp/hdt/explore8.py').read().split('TREE="""')[1].split('"""')[0]
def T(pg): return pg.evaluate(TREE)
st={"v":2,"updatedAt":1,"createdAt":1,"backupAt":0,"settings":{"fo":2,"fb":4,"fd":7,"res":3},"order":["pamina"],
 "profiles":{"pamina":{"name":"أمينة","kind":"adult","avatar":"femme-f","marks":{"s1":"v"}}},"classes":[],"groups":[]}
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690}); fonts(ctx)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(st)))
    pg=ctx.new_page(); pg.goto('http://localhost:8892/v2/index.html'); pg.wait_for_timeout(1000)
    pg.screenshot(path='/tmp/hdt/en/h1.png'); print(T(pg))
    pg.click('[data-act=teacher]'); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/hdt/en/h2.png'); print('=== teacher'); print(T(pg))
    pg.click('[data-act=newcls]'); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/hdt/en/h3.png'); print('=== newcls'); print(T(pg)[-2500:])
srv.terminate()
