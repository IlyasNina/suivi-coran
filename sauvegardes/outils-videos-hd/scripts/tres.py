import sys,json,datetime; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *; from st import *
src=open('/tmp/hdt/part38.py').read(); RES=src[src.index('        g.evaluate("""async()'):src.index('        g.wait_for_timeout(4000); g.evaluate("window.scrollTo(0,0)")')]
srv=start(port=8891)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); fonts(ctx)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');")
    pg=ctx.new_page(); fails=[]; pg.on('requestfailed',lambda r:fails.append(r.url)); pg.goto('http://localhost:8891/v2/index.html'); pg.wait_for_timeout(1000)
    pg.locator('nav button').last.click(); pg.wait_for_timeout(500)
    g=pg; exec(RES.replace('        g.evaluate','g.evaluate',1))
    for w in (1500,6000):
        pg.wait_for_timeout(w); pg.screenshot(path=f'/tmp/hdt/v{w}.png')
    print(fails[:5]); print(pg.evaluate("()=>[...document.fonts].filter(f=>f.status!=='unloaded').map(f=>f.family+':'+f.status).slice(0,12).join(' ')"))
srv.terminate()
