import sys,json; sys.path.insert(0,'/tmp/aud')
from setup import *
srv=start(port=8871)
st={"v":2,"updatedAt":1,"createdAt":1,"backupAt":0,"settings":{"fo":2,"fb":4,"fd":7,"res":3},"order":["pamina","pilyas"],"profiles":{"pamina":{"name":"Amina","kind":"adult","avatar":"femme-f","marks":{"s1":"v","b2":"v","b3":"v","j30":"v"}},"pilyas":{"name":"Ilyas","kind":"child","avatar":"garcon-c"}},"classes":[],"groups":[]}
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690},device_scale_factor=1)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(st)))
    pg=ctx.new_page(); e=[]; pg.on('pageerror',lambda x:e.append(str(x))); pg.goto('http://localhost:8871/index.html'); pg.wait_for_timeout(1200)
    pg.click('text=Amina'); pg.wait_for_timeout(800); pg.screenshot(path='/tmp/hdt/p1.png')
    print(pg.evaluate("()=>[typeof pk, pk, main, typeof tab!=='undefined'?tab:null]"), e)
    print(pg.evaluate("()=>Object.keys(state.profiles.pamina)"))
    print(pg.evaluate("()=>{ const it=itemsFor(pk); return it.slice(0,6).map(i=>i.id+':'+(i.fr||'')).concat(it.slice(-3).map(i=>i.id)) }"))
srv.terminate()
