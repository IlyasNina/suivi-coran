import sys,json; sys.path.insert(0,'/tmp/aud')
from setup import *
prof=json.load(open('/tmp/aud/her.json'))['profiles']['pmwjczotb20l']
css=sys.argv[1] if len(sys.argv)>1 else ''
srv=start(port=8822)
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm in ('old','v2'):
        ctx=b.new_context(viewport={'width':450,'height':690})
        ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');")
        pg=ctx.new_page(); pg.goto(f'http://localhost:8822/{nm}/index.html'); pg.wait_for_timeout(1000)
        pg.click('[data-act=newadult]'); pg.locator('input').first.fill('A'); pg.locator('[data-act=avpick]').first.click(); pg.click('[data-act=create]'); pg.wait_for_timeout(600)
        pg.evaluate("(prof)=>{const P=state.profiles[pk]; for(const k of Object.keys(prof)) P[k]=prof[k]; P.marks.s80='e'; render();}",prof)
        if nm=='v2' and css: pg.add_style_tag(content=css)
        print(nm,pg.evaluate("()=>[...document.querySelectorAll('.row[data-act=paint]')].filter(r=>r.querySelector('.ar')).slice(0,4).map(r=>Math.round(r.getBoundingClientRect().height*10)/10)"))
srv.terminate()
