import sys,json; sys.path.insert(0,'/tmp/aud')
from setup import *
srv=start(port=8872)
st={"v":2,"updatedAt":1,"createdAt":1,"backupAt":0,"settings":{"fo":2,"fb":4,"fd":7,"res":3},"order":["pamina","pilyas"],"profiles":{"pamina":{"name":"Amina","kind":"adult","avatar":"femme-f","marks":{"s1":"v","j30":"v"}},"pilyas":{"name":"Ilyas","kind":"child","avatar":"garcon-c"}},"classes":[],"groups":[]}
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690})
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(st)))
    pg=ctx.new_page(); pg.goto('http://localhost:8872/index.html'); pg.wait_for_timeout(1000)
    pg.click('text=Amina'); pg.wait_for_timeout(600)
    print(pg.evaluate("""()=>[...document.querySelectorAll('button')].slice(0,14).map(b=>(b.dataset.act||'')+'|'+(b.dataset.k||b.dataset.id||b.dataset.c||'')+'|'+b.className+'|'+b.textContent.trim().slice(0,14)).join('\\n')"""))
srv.terminate()
