import sys,json,datetime; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *; from st import *
srv=start(port=8882)
TREE="""()=>{const out=[];function w(e,d){ if(d>9)return; for(const c of e.children){ if(!c.offsetParent&&c.tagName!=='BODY')continue; const r=c.getBoundingClientRect(); if(r.height<8)continue; out.push(' '.repeat(d)+c.tagName.toLowerCase()+'.'+[...c.classList].join('.')+(c.dataset.act?'[act='+c.dataset.act+']':'')+' '+Math.round(r.y)+'+'+Math.round(r.height)+' '+(c.children.length?'':c.textContent.trim().slice(0,18))); w(c,d+1);} } w(document.querySelector('main')||document.body,0); return out.join('\\n')}"""
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690})
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(rich_state())))
    pg=ctx.new_page(); pg.clock.install(time=datetime.datetime.fromisoformat(CLOCK)); pg.goto('http://localhost:8882/index.html'); pg.wait_for_timeout(900)
    pg.click('text=Amina'); pg.wait_for_timeout(300)
    pg.click('button.tab:has-text("المراجعة")'); pg.wait_for_timeout(400); pg.click('[data-act=loop]'); pg.wait_for_timeout(500)
    print(pg.evaluate(TREE))
    pg.click('[data-act=hzmode]:has-text("الحزب")'); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/hdt/m6.png',full_page=True)
    print('==== hizb'); print(pg.evaluate(TREE)[:3000])
srv.terminate()
