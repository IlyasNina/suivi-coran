import sys,json,re; sys.path.insert(0,'/tmp/aud')
from setup import *
LANG=sys.argv[1]; MODE=sys.argv[2] if len(sys.argv)>2 else 'std'; port=8796 if MODE=='std' else (8797 if MODE=='hizb' else 8798)
srv=start(port=port)
BAD=re.compile(r'rem|del|restore|backup|share|^lang$|reset|clear|purge|import|export|trec|listen|taud|tplay|vplay|recval|undo|lskip|lset$|qmenu|insdlg|bksnooze|close|^back$|teacher$')
seen={}
def grab(pg,label):
    u=pg.evaluate("()=>{const a=window.__trUnmatched?window.__trUnmatched():[]; return a}")
    for x in u:
        if x not in seen and not x.startswith(('الإصدار','Version')): seen[x]=label
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690})
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','%s');"%LANG)
    pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'http://localhost:{port}/v2/index.html'); pg.wait_for_timeout(1500)
    pg.click('[data-act=newadult]'); pg.locator('input').first.fill('Habiba'); pg.locator('[data-act=avpick]').first.click(); pg.click('[data-act=create]'); pg.wait_for_timeout(800)
    seed="""()=>{ const P=state.profiles[pk]; for(let i=2;i<=140;i++) P.marks['p'+i]=(i%11==0?'o':(i<120?'v':'b')); for(let n=78;n<=114;n++) P.marks['s'+n]=(n%5==0?'b':'v'); P.marks['s1']='v'; EXTRA save(); render(); }"""
    extra=""
    if MODE=='hizb': extra="P.loop.mode='h'; P.loop.n=8; window.hzStats=function(){return {hizb:8,pages:90,learned:8,all:8,maxN:20,ok:true}};"
    if MODE=='teach': extra="state.teacher=true; state.classes=state.classes||[]; "
    pg.evaluate(seed.replace('EXTRA',extra)); pg.wait_for_timeout(600)
    def reset():
        EXTRA_JS="window.hzStats=function(){return {hizb:8,pages:90,learned:8,all:8,maxN:20,ok:true}};"
        pg.goto(f'http://localhost:{port}/v2/index.html'); pg.wait_for_timeout(900)
        if MODE=='hizb': pg.evaluate('()=>{'+EXTRA_JS+' render();}')
        pg.evaluate("()=>{ const k=Object.keys(state.profiles)[0]; if(k){ const e=document.querySelector('[data-act=open]'); } }")
        try: pg.locator('[data-act=open]').first.click(timeout=1500); pg.wait_for_timeout(500)
        except Exception: pass
    def tab(t):
        pg.evaluate("(t)=>{const e=[...document.querySelectorAll('[data-act=tab]')].find(x=>x.dataset.tab===t); if(e) e.click();}",t); pg.wait_for_timeout(600)
    reset(); tabs=pg.evaluate("()=>[...document.querySelectorAll('[data-act=tab]')].map(e=>e.dataset.tab)"); print(tabs,flush=True)
    for t in tabs:
        tab(t); grab(pg,'tab '+t)
        sig=lambda: pg.evaluate("()=>[...document.querySelectorAll('[data-act]')].map(e=>e.dataset.act+'|'+(e.dataset.id||e.dataset.v||e.dataset.k||e.dataset.tab||''))")
        items=sig(); done=set(); n=0
        for it in items:
            act=it.split('|')[0]
            if BAD.search(act) or it in done: continue
            done.add(it)
            if len([d for d in done if d.split('|')[0]==act])>3: continue
            n+=1
            if n>40: break
            try:
                reset(); tab(t)
                loc=pg.locator('[data-act]').filter(has=None)
                els=pg.evaluate("(it)=>{const [a,v]=it.split('|'); const l=[...document.querySelectorAll('[data-act]')]; const i=l.findIndex(e=>e.dataset.act===a&&(e.dataset.id||e.dataset.v||e.dataset.k||e.dataset.tab||'')===v); return i}",it)
                if els<0: continue
                pg.locator('[data-act]').nth(els).click(timeout=1500); pg.wait_for_timeout(500); grab(pg,f'{t} > {it}')
            except Exception as e: pass
    json.dump(seen,open(f'/tmp/aud/crawl_{LANG}_{MODE}.json','w'),ensure_ascii=False,indent=1)
    print('erreurs js:',errs[:3])
srv.terminate()
