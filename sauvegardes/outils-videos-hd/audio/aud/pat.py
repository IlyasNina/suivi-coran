import sys,json; sys.path.insert(0,'/tmp/aud')
from setup import *
prof=json.load(open('/tmp/aud/her.json'))['profiles']['pmwjczotb20l']
srv=start(port=8825)
JS="""(sel)=>{ const out={}; for(const [k,txt,re] of sel){ const els=[...document.querySelectorAll('button, b, span, li, small, h3, h2, p, div')].filter(e=>e.children.length===0 && e.textContent.trim()===txt); if(!els.length){out[k]=null;continue}
  const e=els[0]; if(re) e.textContent=re; const g=document.createRange(); g.selectNodeContents(e); const r=g.getBoundingClientRect(); out[k]=[r.left,r.top,r.width,r.height]; } return out; }"""
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':402,'height':800},device_scale_factor=4)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');")
    pg=ctx.new_page(); pg.goto('http://localhost:8825/v2/index.html'); pg.wait_for_timeout(1000)
    pg.click('[data-act=newadult]'); pg.locator('input').first.fill('Amina'); pg.locator('[data-act=avpick]').first.click(); pg.click('[data-act=create]'); pg.wait_for_timeout(600)
    pg.evaluate("(prof)=>{const P=state.profiles[pk]; for(const k of Object.keys(prof)) P[k]=prof[k]; render();}",prof)
    pg.locator('[data-act=tab]',has_text='المراجعة').click(); pg.wait_for_timeout(500)
    # texte hizb : on réécrit la ligne
    r=pg.evaluate("""()=>{ const li=[...document.querySelectorAll('li')].find(l=>l.textContent.includes('النصف الثاني')); const t=li.querySelector('b')||li.firstElementChild; 
       const walk=n=>{ if(n.nodeType===3){ n.textContent=n.textContent.replace('النصف الثاني','النصف الأول').replace('ص 7 إلى 11','ص 2 إلى 7'); } else n.childNodes.forEach(walk); }; walk(li);
       li.scrollIntoView({block:'center'}); const out=[]; li.querySelectorAll('*').forEach(e=>{ if(e.children.length===0){ const g=document.createRange(); g.selectNodeContents(e); const r=g.getBoundingClientRect(); out.push([e.tagName,e.className,e.textContent,r.left,r.top,r.width,r.height]); } }); return out; }""")
    print(r); pg.wait_for_timeout(200); pg.screenshot(path='/tmp/vfix/pat_hz.png')
    pg.click('[data-act=loop]'); pg.wait_for_timeout(500)
    r2=pg.evaluate("""()=>[...document.querySelectorAll('button')].filter(e=>/^(الحزب|الصفحات)$/.test(e.textContent.trim())).map(e=>{ e.scrollIntoView({block:'center'}); return 1; })""")
    pg.wait_for_timeout(200)
    r2=pg.evaluate("""()=>[...document.querySelectorAll('button')].filter(e=>/^(الحزب|الصفحات)$/.test(e.textContent.trim())).map(e=>{ const g=document.createRange(); g.selectNodeContents(e); const r=g.getBoundingClientRect(); return [e.textContent.trim(),r.left,r.top,r.width,r.height,getComputedStyle(e).color]; })""")
    print(r2); pg.screenshot(path='/tmp/vfix/pat_seg.png')
srv.terminate()
