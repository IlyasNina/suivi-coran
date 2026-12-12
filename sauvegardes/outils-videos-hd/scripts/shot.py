import sys,json; sys.path.insert(0,'/tmp/aud')
from setup import *
srv=start(port=8870)
st={"v":2,"updatedAt":1,"createdAt":1,"backupAt":0,"settings":{"fo":2,"fb":4,"fd":7,"res":3},"order":["pamina","pilyas"],"profiles":{"pamina":{"name":"Amina","kind":"adult","avatar":"femme-f"},"pilyas":{"name":"Ilyas","kind":"child","avatar":"garcon-c"}},"classes":[],"groups":[]}
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690},device_scale_factor=2)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(st)))
    pg=ctx.new_page(); pg.goto('http://localhost:8870/index.html'); pg.wait_for_timeout(1500)
    pg.screenshot(path='/tmp/hdt/home.png')
srv.terminate()
