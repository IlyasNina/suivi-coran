import sys,json,datetime; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *; from st import rich_state
srv=start(port=8902)
R=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    def ctx_for(lang,vp,existing=True,seen=None):
        c=b.new_context(viewport=vp,device_scale_factor=2); fonts(c)
        js="if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('suivi-coran-lang','%s');localStorage.setItem('suivi-install-ok','1');localStorage.setItem('suivi-backup-snooze',String(Date.now()+9e9));"%lang
        if existing: js+="localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(rich_state()))
        if seen: js+="localStorage.setItem('suivi-coran-nouveautes','%s');"%seen
        js+="}"
        c.add_init_script(js); return c
    for lang,vp in (('fr',{'width':390,'height':844}),('ar',{'width':390,'height':844}),('fr',{'width':375,'height':667})):
        c=ctx_for(lang,vp); pg=c.new_page(); e=[]; pg.on('pageerror',lambda x:e.append(str(x)))
        pg.goto('http://localhost:8902/v2/index.html'); pg.wait_for_timeout(1500)
        vis=pg.locator('#nwov').count(); pg.screenshot(path=f'/tmp/hdt/news/t_{lang}_{vp["height"]}.png')
        ok=pg.evaluate("()=>{const c=document.querySelector('.nwc'); if(!c) return null; const r=c.getBoundingClientRect(); return [Math.round(r.top),Math.round(r.bottom),innerHeight,c.scrollHeight>c.clientHeight]}")
        pg.click('.nwok'); pg.wait_for_timeout(300); after=pg.locator('#nwov').count()
        pg.reload(); pg.wait_for_timeout(1200); again=pg.locator('#nwov').count()
        R.append((lang,vp['height'],'popup',vis,'box',ok,'after compris',after,'after reload',again,e)); c.close()
    # nouvelle personne
    c=ctx_for('fr',{'width':390,'height':844},existing=False); pg=c.new_page(); pg.goto('http://localhost:8902/v2/index.html'); pg.wait_for_timeout(1500)
    R.append(('new user popup',pg.locator('#nwov').count(),'wel',pg.locator('#wel').count())); c.close()
    # ancienne version vue -> popup
    c=ctx_for('fr',{'width':390,'height':844},seen='1.16.17'); pg=c.new_page(); pg.goto('http://localhost:8902/v2/index.html'); pg.wait_for_timeout(1500)
    R.append(('seen 1.16.17 popup',pg.locator('#nwov').count()))
    pg.click('.nwall'); pg.wait_for_timeout(600); pg.screenshot(path='/tmp/hdt/news/t_all.png')
    R.append(('voir tout -> nwsec top',pg.evaluate("()=>{const e=document.getElementById('nwsec'); return e?Math.round(e.getBoundingClientRect().top):null}"))); c.close()
    # vendredi
    c=ctx_for('fr',{'width':390,'height':844},seen='1.16.18'); pg=c.new_page(); pg.clock.install(time=datetime.datetime(2026,12,11,9,0)); pg.goto('http://localhost:8902/v2/index.html'); pg.wait_for_timeout(1200)
    pg.click('text=Amina'); pg.wait_for_timeout(300); pg.click('button.tab >> nth=1'); pg.wait_for_timeout(500)
    n=pg.locator('.tl-dot').count()
    for i in range(n-1): pg.locator('.tl-dot').nth(i).click(); pg.wait_for_timeout(250)
    fin=pg.evaluate("()=>document.querySelector('.finish').className")
    pg.evaluate("()=>{const k=document.querySelector('.tl-k'); window.scrollTo(0,k.getBoundingClientRect().top+scrollY-420)}"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/hdt/news/t_kahf.png')
    R.append(('friday dots',n,'finish',fin)); c.close()
    # arabe vendredi
    c=ctx_for('ar',{'width':390,'height':844},seen='1.16.18'); pg=c.new_page(); pg.clock.install(time=datetime.datetime(2026,12,11,9,0)); pg.goto('http://localhost:8902/v2/index.html'); pg.wait_for_timeout(1200)
    pg.click('text=Amina'); pg.wait_for_timeout(300); pg.click('button.tab >> nth=1'); pg.wait_for_timeout(500)
    pg.evaluate("()=>{const k=document.querySelector('.tl-k'); window.scrollTo(0,k.getBoundingClientRect().top+scrollY-420)}"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/hdt/news/t_kahf_ar.png'); c.close()
srv.terminate()
for r in R: print(r)
