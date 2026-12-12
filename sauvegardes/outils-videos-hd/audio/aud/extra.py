import sys,json; sys.path.insert(0,'/tmp/aud')
from setup import *
srv=start(port=8801); seen={}
def grab(pg,l):
    for x in pg.evaluate("()=>window.__trUnmatched()"):
        if x not in seen and not x.startswith(('الإصدار','Version')): seen[x]=l
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690})
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');Math.random=()=>0.37;")
    pg=ctx.new_page(); pg.goto('http://localhost:8801/v2/index.html'); pg.wait_for_timeout(1500)
    pg.click('[data-act=newadult]'); pg.locator('input').first.fill('Habiba'); pg.locator('[data-act=avpick]').first.click(); pg.click('[data-act=create]'); pg.wait_for_timeout(800)
    pg.evaluate("()=>{const P=state.profiles[pk]; for(let i=2;i<=49;i++) P.marks['p'+i]=(i%6==0?'o':'v'); save(); render();}")
    def tab(t): pg.evaluate("(t)=>{[...document.querySelectorAll('[data-act=tab]')].find(x=>x.dataset.tab===t).click()}",t); pg.wait_for_timeout(600)
    tab('test')
    for k in ['sur','juz','hizb']:
        pg.evaluate("(k)=>{TS.kind=k; if(k==='hizb'){TS.hz=1;TS.hp='1';TS.hm='r'} render();}",k); pg.wait_for_timeout(400); grab(pg,'test '+k)
    pg.evaluate("async()=>{ await qlLoad(); TS.kind='sur'; TS.sur=2; TS.id=110; TS.end=113; TS.pend=113; const E=tExpected(); const lv=Math.max(...E.map(e=>e.a)); TS.words=E.map((e,i)=>({w:e.w,v:e.v,a:e.a,st:(e.a===lv?'bad':((i>=15&&i<=18)?'unk':'ok')),h:''})); TS.heard='x'; TS.step='result'; TS.mic='idle'; render(); }"); pg.wait_for_timeout(2000); grab(pg,'test résultat')
    pg.evaluate("()=>{TS.step='ask'; TS.mic='idle'; render();}"); pg.wait_for_timeout(500); grab(pg,'test ask')
    tab('quran'); grab(pg,'quran')
    for a in pg.evaluate("()=>[...document.querySelectorAll('[data-act=qread],[data-act=qlisten],[data-act=qmuta],[data-act=qmenu],[data-act=qsur]')].map(e=>e.dataset.act)"):
        pass
    for sel in ['[data-act=qread]','[data-act=qlisten]','[data-act=qmuta]']:
        try:
            tab('quran'); pg.locator(sel).first.click(timeout=1500); pg.wait_for_timeout(1200); grab(pg,sel)
        except Exception as e: print('skip',sel)
    tab('suivi'); 
    for sel in ['[data-act=freq]','[data-act=fraglv]','[data-act=chgopen]','[data-act=zoneopen]','[data-act=hwopen]','[data-act=rvopen]']:
        try:
            tab('plan'); pg.locator(sel).first.click(timeout=1200); pg.wait_for_timeout(500); grab(pg,'plan '+sel)
        except Exception: pass
    json.dump(seen,open('/tmp/aud/extra.json','w'),ensure_ascii=False,indent=1)
srv.terminate()
