import sys,json; sys.path.insert(0,'/tmp/aud')
from setup import *
from PIL import Image
prof=json.load(open('/tmp/aud/her.json'))['profiles']['pmwjczotb20l']
JS="""()=>{ const R=e=>{const r=e.getBoundingClientRect();return [r.left,r.top+scrollY,r.width,r.height]};
 const T=e=>{ if(!e) return null; const g=document.createRange(); g.selectNodeContents(e); const r=g.getBoundingClientRect(); return [r.left,r.top+scrollY,r.width,r.height]; };
 const out={rows:{},lv:{}};
 document.querySelectorAll('.row[data-act=paint]').forEach(r=>{ const a=r.querySelector('.ar'); if(!a) return; const tx=r.querySelector('.tx'), b=tx.querySelector('b'), sp=tx.querySelector(':scope>span');
   out.rows[a.textContent.trim()+(r.querySelector('.vbar')?'|e':'')]={row:R(r),sw:R(r.querySelector('.sw')),ar:T(a),b:T(b),bv:getComputedStyle(b).display!=='none',sub:T(sp),tx:R(tx),bar:r.querySelector('.vbar')?R(r.querySelector('.vbar')):null,leg:r.querySelector('.vleg')?T(r.querySelector('.vleg')):null}; });
 document.querySelectorAll('.lvrow .nm').forEach(n=>{ const b=n.querySelector('b'), s=n.querySelector('span[lang=ar]'); out.lv[s.textContent.trim()]={nm:R(n),b:T(b),bv:getComputedStyle(b).display!=='none',s:T(s)}; });
 return out; }"""
srv=start(port=8823); res={}
with sync_playwright() as p:
    bw=p.chromium.launch()
    for nm in ('old','v2'):
        ctx=bw.new_context(viewport={'width':450,'height':690},device_scale_factor=2)
        ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');")
        pg=ctx.new_page(); pg.goto(f'http://localhost:8823/{nm}/index.html'); pg.wait_for_timeout(1000)
        pg.click('[data-act=newadult]'); pg.locator('input').first.fill('Amina'); pg.locator('[data-act=avpick]').first.click(); pg.click('[data-act=create]'); pg.wait_for_timeout(600)
        pg.evaluate("(prof)=>{const P=state.profiles[pk]; for(const k of Object.keys(prof)) P[k]=prof[k]; P.marks.s89='e'; P.marks.s78='e'; render();}",prof); pg.wait_for_timeout(400)
        pg.evaluate("()=>document.querySelectorAll('.acc').forEach(a=>{ if(!a.classList.contains('open')) { const t=a.querySelector('[data-act=acc]'); if(t) t.click(); } })"); pg.wait_for_timeout(400)
        g=pg.evaluate(JS)
        pg.screenshot(path=f'/tmp/vfix/{nm}_suivi_e.png',full_page=True)
        pg.evaluate("()=>{const P=state.profiles[pk]; P.marks.s89='o'; P.marks.s78='v'; render();}"); pg.wait_for_timeout(300)
        g3=pg.evaluate(JS); g['rows'].update(g3['rows'])
        pg.screenshot(path=f'/tmp/vfix/{nm}_suivi_full.png',full_page=True)
        pg.locator('[data-act=tab]',has_text='المراجعة').click(); pg.wait_for_timeout(400); pg.evaluate("()=>{const P=state.profiles[pk]; for(const k in P.marks) if(P.marks[k]==='o'||P.marks[k]==='e') P.marks[k]='v'; render();}"); pg.click('[data-act=loop]'); pg.wait_for_timeout(500)
        for _ in range(3):
            pg.evaluate("()=>{const t=document.querySelector('[data-act=acc][aria-expanded=false]'); if(t) t.click();}"); pg.wait_for_timeout(300)
        g2=pg.evaluate(JS); g['lv']=g2['lv']
        pg.screenshot(path=f'/tmp/vfix/{nm}_loop_full.png',full_page=True)
        res[nm]=g; ctx.close()
srv.terminate()
json.dump(res,open('/tmp/vfix/geo.json','w'))
for nm in res: print(nm,len(res[nm]['rows']),len(res[nm]['lv']),list(res[nm]['rows'])[:5],list(res[nm]['lv'])[:6])
k='النبأ'; print(res['old']['rows'].get(k),res['v2']['rows'].get(k))
