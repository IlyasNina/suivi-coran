import sys,json; sys.path.insert(0,'/tmp/aud')
from setup import *
LANG=sys.argv[1] if len(sys.argv)>1 else 'ar'
TEACH=len(sys.argv)>2
srv=start(port=8795)
seen={}
def grab(pg,label):
    u=pg.evaluate("()=>window.__trUnmatched?window.__trUnmatched():[]")
    new=[x for x in u if x not in seen]
    for x in new: seen[x]=label
    print(f'[{label}] +{len(new)}', flush=True)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690})
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','%s');"%LANG)
    pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8795/v2/index.html'); pg.wait_for_timeout(1500)
    grab(pg,'accueil vide')
    pg.click('[data-act=newadult]'); pg.wait_for_timeout(300); grab(pg,'création')
    pg.locator('input').first.fill('Habiba'); pg.locator('[data-act=avpick]').first.click(); pg.click('[data-act=create]'); pg.wait_for_timeout(800)
    grab(pg,'profil')
    # données
    pg.evaluate("""()=>{ const P=state.profiles[pk]; for(let i=2;i<=40;i++) P.marks['p'+i]=(i%7==0?'o':(i<28?'v':'b')); P.marks['s78']='v';P.marks['s79']='v';P.marks['s80']='b'; save(); render(); }""")
    pg.wait_for_timeout(500); grab(pg,'suivi coloré')
    for a in pg.evaluate("()=>[...document.querySelectorAll('[data-act=acc],[data-act=open]')].slice(0,6).map((e,i)=>i)"):
        try:
            pg.locator('[data-act=acc],[data-act=open]').nth(a).click(timeout=1500); pg.wait_for_timeout(250)
        except Exception as e: pass
    grab(pg,'suivi ouvert')
    tabs=pg.evaluate("()=>[...document.querySelectorAll('[data-act=tab]')].map(e=>e.dataset.tab)")
    print(tabs)
    def tab(t):
        pg.evaluate("(t)=>{const e=[...document.querySelectorAll('[data-act=tab]')].find(x=>x.dataset.tab===t); if(e) e.click();}",t); pg.wait_for_timeout(700)
    for t in ['revision','mouraja','quran','test','reglages']:
        if t in tabs: tab(t); grab(pg,'onglet '+t)
    for t in tabs:
        tab(t); grab(pg,'onglet '+t)
        for i in range(8):
            try:
                bt=pg.locator('main [data-act],#app [data-act]')
                n=bt.count()
            except: break
            break
    json.dump(seen,open(f'/tmp/aud/seen_{LANG}.json','w'),ensure_ascii=False,indent=1)
    print(errs)
srv.terminate()
