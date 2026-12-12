import sys,json,datetime; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud'); sys.path.insert(0,'/tmp/hdt/en')
from engine import *; from st_en import *
sys.path.insert(0,'/tmp/hdt/fr'); from remap_en import M
_st=Rec.step
def _step(self,t,*a,raw=False,**k): return _st(self,t if raw else M(t),*a,**k)
Rec.step=_step
_bu=Rec.burst
def _burst(self,t,*a,raw=False,**k): return _bu(self,t if raw else M(t),*a,**k)
Rec.burst=_burst
_fr=Rec.frame
def _frame(self,t,*a,raw=False,**k): return _fr(self,t if raw else M(t),*a,**k)
Rec.frame=_frame
Rec.map=lambda self,t:M(t)
DUR=[21.3465,19.1665,24.2265,33.1065,44.8065,29.4265,27.9265,17.0665,20.0865,22.8865,25.7665]
G=0.15; OFF=[0]
for d in DUR: OFF.append(OFF[-1]+d+G)
json.dump(OFF,open('/tmp/hdt/fr/offs_en_ar.json','w'))
O=lambda p:OFF[p-1]
TAB=lambda n:'button.tab >> nth=%d'%{'المتابعة':0,'الحصة':1,'القرآن':2,'اختبار':3}[n]
def ck(*sels,w=250):
    def f(g):
        for s in sels: g.locator(s).first.click(); g.wait_for_timeout(w)
    return f
def js(code): return lambda g:g.evaluate(code)
def scto(sel,top=150): return lambda g:g.locator(sel).first.evaluate(f"e=>window.scrollTo(0,e.getBoundingClientRect().top+scrollY-{top})")
P0={"v":2,"updatedAt":1,"createdAt":1,"backupAt":1765000000000,"settings":{"fo":2,"fb":4,"fd":7,"res":3},"order":["pamina"],
 "profiles":{"pamina":{"name":"Amina","kind":"adult","avatar":"femme-f","marks":{"s1":"v"},"done":{},"fresh":{},"extra":[],"loop":{"n":7,"start":"2024-01-01"},"levels":{},"cur":{},"fragLv":{}}},"classes":[],"groups":[]}
INJ_A="""()=>{ const c=state.classes[0].id; const sof=Object.keys(state.profiles).find(k=>state.profiles[k].name==='Sofia');
 const P=state.profiles[sof]; for(let s=90;s<=114;s++) P.marks['s'+s]='v'; P.marks.s1='v';
 const mk=(id,name,av,from,cur)=>{ const m={s1:'v'}; for(let s=from;s<=114;s++) m['s'+s]='v'; const cu={}; if(cur){ m['s'+cur[0]]='e'; cu['s'+cur[0]]=cur[1]; }
   state.profiles[id]={name,kind:'adult',avatar:av,marks:m,done:{},fresh:{},extra:[],loop:{n:7,start:'2024-01-01'},levels:{},cur:cu,fragLv:{},cls:c}; state.order.push(id); };
 mk('pfatima','Fatimatou','femme-f',100,[99,3]); mk('pyasmine','Yasmine','fille-c',108,[107,2]); save(); render(); }"""
INJ_B="""()=>{ const c='cclsb'; state.classes.push({id:c,name:'Sœurs avancées'});
 const mk=(id,name,av,last)=>{ const m={s1:'v'}; for(let s=78;s<=114;s++) m['s'+s]='v'; for(let p=2;p<=49;p++) m['b'+p]='v'; for(let p=50;p<=last;p++) m['b'+p]='v';
   state.profiles[id]={name,kind:'adult',avatar:av,marks:m,done:{},fresh:{},extra:[2,3],loop:{n:7,start:'2024-01-01'},levels:{},cur:{},fragLv:{},cls:c}; state.order.push(id); };
 mk('pkhadija','Khadija','femme-c',76); mk('pmaryam','Maryam','fille-f',76); mk('phajar','Hajar','femme-f',64); mk('pnour','Nour','fille-c',60); save(); render(); }"""
srv=start(port=8898)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690},device_scale_factor=2); fonts(ctx)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-install-ok','1');localStorage.setItem('suivi-backup-snooze',String(Date.now()+9e9));localStorage.setItem('suivi-coran-lang','fr');if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('suivi-coran-v2',%s);}"%json.dumps(json.dumps(P0)))
    pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda x:errs.append(str(x))); pg.goto('http://localhost:8898/v2/index.html'); pg.wait_for_timeout(1200)
    R=Rec(pg,'/tmp/hdt/fr/kfen')
    TG='[data-act=teacher]'; TROW='div.teachrow'
    top=js("window.scrollTo(0,0)")
    # P1
    R.step(0,None,cur=(300,420))
    R.step(O(1)+4.41,None,hl=[TROW],cur=TG)
    R.burst(O(1)+6.6,js("()=>document.querySelector('[data-act=teacher]').setAttribute('aria-checked','true')"),dur=0.5,hl=[TROW],cur=TG,click=True)
    R.step(O(1)+7.6,lambda g:(g.click(TG),g.wait_for_timeout(300),g.evaluate("window.scrollTo(0,0)")),hl=[],cur=None)
    R.step(O(1)+11.6,js("()=>{const e=document.querySelector('[data-act=teacher]'); window.scrollTo(0,e.getBoundingClientRect().top+scrollY-420)}"),hl=[],cur=None)
    R.burst(O(1)+12.4,js("()=>document.querySelector('[data-act=teacher]').setAttribute('aria-checked','false')"),dur=0.5,hl=[TROW],cur=TG,click=True)
    R.step(O(1)+13.4,lambda g:(g.click(TG),g.wait_for_timeout(300),g.evaluate("window.scrollTo(0,0)")),hl=['button.pcard[data-act=open]'],cur=None)
    R.burst(O(1)+18.2,js("()=>document.querySelector('[data-act=teacher]').setAttribute('aria-checked','true')"),dur=0.5,hl=[TROW],cur=TG,click=True)
    R.step(O(1)+19.2,lambda g:(g.click(TG),g.wait_for_timeout(300),g.evaluate("window.scrollTo(0,0)")),hl=[],cur=None)
    # P2
    R.step(O(2)+0.3,ck('[data-act=newcls]'),hl=[],cur='[data-act=newcls]',click=True)
    R.step(O(2)+2.6,lambda g:(g.locator('input.field:visible').nth(0).fill('Dimanche 9h'),g.locator('input.field:visible').nth(1).fill('https://zoom.us/j/123')),hl=[],cur=(225,455),click=True)
    R.step(O(2)+6.6,ck('[data-act=clssave]'),cur='[data-act=clssave]',click=True)
    R.step(O(2)+9.28,ck('[data-act=newadult]'),cur='[data-act=newadult]',click=True)
    R.step(O(2)+11.4,lambda g:g.fill('#creator input.field >> nth=0','Sofia'),cur='#creator input.field >> nth=0',click=True)
    R.step(O(2)+14.3,None,hl=['[data-act=clspick]'],cur='[data-act=clspick]')
    R.step(O(2)+16.3,ck('[data-act=avpick][data-av=femme-c]'),hl=[],cur='[data-act=avpick][data-av=femme-c]',click=True)
    R.step(O(2)+18.0,lambda g:(g.click('[data-act=create]'),g.wait_for_timeout(500),g.evaluate(INJ_A),g.wait_for_timeout(300),g.click('[data-act=back]'),g.wait_for_timeout(400),g.evaluate("window.scrollTo(0,0)")),cur='[data-act=create]',click=True,wait=600)
    # P3
    SO='button.pcard[data-act=open]:has-text("Sofia")'
    R.step(O(3)+0.3,ck(SO),hl=[],cur=SO,click=True)
    R.step(O(3)+2.14,None,hl=['[data-act=brush].st-v >> xpath=..'],cur=(300,330),hlpad=5)
    R.step(O(3)+10.09,ck('[data-act=brush].st-e'),hl=['[data-act=brush].st-e'],cur='[data-act=brush].st-e',click=True)
    R.step(O(3)+11.6,scto('[data-id=s89]',300),cur=None)
    R.step(O(3)+12.6,ck('[data-id=s89]'),hl=[],cur='[data-id=s89]',click=True)
    R.step(O(3)+15.5,lambda g:g.fill('input[type=text]','10'),cur='input[type=text]',click=True)
    R.step(O(3)+19.29,ck('[data-act=vsok]'),hl=[],cur='[data-act=vsok]',click=True,wait=600)
    R.step(O(3)+20.6,None,hl=['[data-id=s89]'],cur=None)
    # P4
    R.step(O(4)+0.2,lambda g:(g.click(TAB('الحصة')),g.wait_for_timeout(400),g.evaluate("window.scrollTo(0,0)")),hl=[TAB('الحصة')],cur=TAB('الحصة'),click=True)
    R.step(O(4)+2.8,ck('[data-act=clsfilter]:has-text("Dimanche")'),hl=['[data-act=clsfilter]:has-text("Dimanche")'],cur='[data-act=clsfilter]:has-text("Dimanche")',click=True)
    print('CLS',pg.evaluate('()=>JSON.stringify(state.classes)'),pg.evaluate("()=>[...document.querySelectorAll('.clschip')].map(b=>b.className+':'+b.textContent).join(' / ')"))
    R.step(O(4)+5.08,None,hl=['[data-act=livego]'],cur='[data-act=livego]')
    SC='[data-act=open]:has-text("Sofia") >> xpath=..'
    R.step(O(4)+11.43,None,hl=[lambda g:g.evaluate("""()=>{const bs=[...document.querySelectorAll('[data-act=open]')].map(b=>b.closest('.scard,.card,section,li')||b); if(!bs.length) return null; const rs=bs.map(b=>b.getBoundingClientRect()); const bar=document.querySelector('.ctlbar'); const lim=bar?bar.getBoundingClientRect().top-8:innerHeight; const x=Math.min(...rs.map(r=>r.left)), y=Math.min(...rs.map(r=>r.top)), x2=Math.max(...rs.map(r=>r.right)), y2=Math.min(lim,Math.max(...rs.map(r=>r.bottom))); return [x,y,x2-x,y2-y]}""")],cur=None)
    R.step(O(4)+17.0,None,hl=['[data-act=spres] >> nth=0'],cur='[data-act=spres] >> nth=0')
    R.step(O(4)+20.5,None,hl=['[data-act=open]:has-text("Sofia") >> xpath=.. >> text=À réciter'],cur=None)
    R.step(O(4)+23.5,None,hl=['[data-act=srec] >> nth=0'],cur='[data-act=srec] >> nth=0')
    R.step(O(4)+28.02,ck('[data-act=open]:has-text("Sofia")'),cur='[data-act=open]:has-text("Sofia")',click=True,wait=600)
    # P5
    R.step(O(5)+0.5,None,hl=['[data-act=recval][data-id=s89] >> xpath=../../..'],cur=None)
    R.step(O(5)+5.10,None,hl=['[data-act=vtm][data-id=s89] >> xpath=../..'],cur=None)
    R.step(O(5)+20.78,None,hl=['[data-act=vtm][data-id=s89] >> xpath=..'],cur='[data-act=vtm][data-id=s89]')
    R.step(O(5)+22.0,lambda g:[g.click('[data-act=vtm][data-id=s89]') for _ in range(15)],hl=['[data-act=vtm][data-id=s89] >> xpath=..'],cur='[data-act=vtm][data-id=s89]',click=True)
    R.step(O(5)+24.32,None,hl=[('[data-act=recval][data-id=s89]','[data-act=recrep][data-id=s89]')],cur='[data-act=recval][data-id=s89]')
    R.step(O(5)+30.88,ck('[data-act=recval][data-id=s89]'),hl=[],cur='[data-act=recval][data-id=s89]',click=True,wait=600)
    R.step(O(5)+35.6,lambda g:(g.click(TAB('المتابعة')),g.wait_for_timeout(400),g.locator('[data-id=s89]').evaluate("e=>window.scrollTo(0,e.getBoundingClientRect().top+scrollY-300)")),hl=['[data-id=s89]'],cur=TAB('المتابعة'),click=True,wait=600)
    # P6
    def card(g):
        g.click(TAB('الحصة')); g.wait_for_timeout(400)
        if not g.locator('[data-act=recundo]').count(): g.locator('[data-act=open]:has-text("Sofia")').first.click(); g.wait_for_timeout(400)
        g.evaluate("window.scrollTo(0,0)")
    R.step(O(6)+0.29,card,hl=[],cur=TAB('الحصة'),click=True,wait=600)
    R.step(O(6)+2.0,None,hl=['[data-act=vtm][data-id=s89] >> xpath=../../..'],cur=None)
    R.step(O(6)+7.22,ck('[data-act=recundo]'),cur='[data-act=recundo]',click=True)
    R.step(O(6)+9.0,ck('[data-act=recrep][data-id=s89]'),hl=['[data-act=recrep][data-id=s89]'],cur='[data-act=recrep][data-id=s89]',click=True,wait=600)
    R.step(O(6)+11.5,None,hl=['[data-act=vtm][data-id=s89] >> xpath=../../..'],cur=None)
    R.step(O(6)+14.95,ck('[data-act=recundo]'),cur='[data-act=recundo]',click=True)
    R.step(O(6)+16.2,lambda g:[g.click('[data-act=vtp][data-id=s89]') for _ in range(20)],hl=['[data-act=vtp][data-id=s89] >> xpath=..'],cur='[data-act=vtp][data-id=s89]',click=True)
    R.step(O(6)+18.3,ck('[data-act=recval][data-id=s89]'),hl=[],cur='[data-act=recval][data-id=s89]',click=True,wait=600)
    R.step(O(6)+19.8,None,hl=['[data-act=vtm][data-id=s88] >> xpath=../../..'],cur=None)
    R.step(O(6)+25.21,lambda g:(g.click(TAB('المتابعة')),g.wait_for_timeout(400),g.locator('[data-id=s89]').evaluate("e=>window.scrollTo(0,e.getBoundingClientRect().top+scrollY-300)")),hl=['[data-id=s89]'],cur=TAB('المتابعة'),click=True,wait=600)
    # P7
    R.step(O(7)+0.67,card,hl=['[data-act=vtm][data-id=s88] >> xpath=../../..'],cur=TAB('الحصة'),click=True,wait=600)
    R.step(O(7)+5.76,None,hl=['[data-act=vtm][data-id=s88] >> xpath=..'],cur='[data-act=vtm][data-id=s88]')
    R.step(O(7)+8.0,lambda g:[g.click('[data-act=vtm][data-id=s88]') for _ in range(4)],hl=['[data-act=vtm][data-id=s88] >> xpath=..'],cur='[data-act=vtm][data-id=s88]',click=True)
    R.step(O(7)+14.21,None,hl=['[data-act=cntp]'],cur='[data-act=cntp]')
    R.step(O(7)+16.5,ck('[data-act=cntp]'),hl=[],cur='[data-act=cntp]',click=True,wait=600)
    R.step(O(7)+19.8,None,hl=['[data-act=rvopen]'],cur='[data-act=rvopen]')
    print('P7 rows',pg.evaluate("()=>[...document.querySelectorAll('[data-act=vtm]')].map(b=>b.dataset.id).join(',')"))
    ids=pg.evaluate("()=>[...document.querySelectorAll('[data-act=vtm]')].map(b=>b.dataset.id)")
    row=pg.locator(f'[data-act=vtm][data-id={ids[-1]}] >> xpath=../../..').first; bb=row.bounding_box()
    sx=bb['x']+bb['width']*0.72; sy=bb['y']+22; S=R.map(O(7)+24.3)
    R.step(S,None,hl=[],cur=(sx,sy),raw=True)
    pg.mouse.move(sx,sy); pg.mouse.down()
    for k in range(1,15):
        pg.mouse.move(sx-k*20,sy); pg.wait_for_timeout(20)
        R.frame(S+0.6+k*0.1,cur=(sx-k*20,sy),raw=True)
    R.burst(S+2.1,lambda g:g.mouse.up(),dur=0.8,hl=[],cur=None,raw=True)
    print('after swipe',pg.evaluate("()=>[...document.querySelectorAll('[data-act=vtm]')].map(b=>b.dataset.id).join(',')"))
    print('after swipe',pg.evaluate("()=>[...document.querySelectorAll('[data-act=vtm]')].map(b=>b.dataset.id).join(',')"))
    # P8
    R.step(O(8)+0.23,lambda g:(g.click('[data-act=back]'),g.wait_for_timeout(400),g.evaluate("window.scrollTo(0,0)")),cur='[data-act=back]',click=True)
    R.step(O(8)+1.6,ck('[data-act=hwopen]'),hl=[],cur='[data-act=hwopen]',click=True,wait=700)
    R.step(O(8)+4.0,None,hl=['textarea.hwmsg'],cur=None)
    R.step(O(8)+9.87,None,hl=['[data-act=hwwa]'],cur='[data-act=hwwa]')
    # P9
    R.step(O(9)+0.17,lambda g:(g.locator('button[data-act=tsclose]').evaluate('e=>e.click()'),g.wait_for_timeout(400)),cur='button[data-act=tsclose]',click=True)
    R.step(O(9)+1.5,None,hl=['[data-act=ctlopen]'],cur='[data-act=ctlopen]')
    R.step(O(9)+3.0,ck('[data-act=ctlopen]'),hl=[],cur='[data-act=ctlopen]',click=True,wait=600)
    R.step(O(9)+7.9,ck('[data-act=zoneopen]'),hl=[],cur='[data-act=zoneopen]',click=True,wait=600)
    R.step(O(9)+10.0,ck('[data-act=zonej] >> nth=0'),hl=[],cur='[data-act=zonej] >> nth=0',click=True,wait=600)
    print('P9',pg.evaluate("()=>[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>(b.dataset.act||'')+':'+b.textContent.trim().slice(0,14)).join(' | ')"))
    R.step(O(9)+11.5,ck('[data-act=zoneok]') if False else None,hl=['ul.clist'],cur=None)
    R.step(O(9)+16.47,None,hl=[],cur='.chandle >> nth=0')
    def drag(g):
        a=g.locator('.chandle').nth(0).bounding_box(); bb=g.locator('.chandle').nth(1).bounding_box()
        g.mouse.move(a['x']+a['width']/2,a['y']+a['height']/2); g.mouse.down()
        for k in range(1,13): g.mouse.move(a['x']+a['width']/2,a['y']+a['height']/2+(bb['y']-a['y']+10)*k/12); g.wait_for_timeout(25)
        g.mouse.up(); g.wait_for_timeout(500)
    R.step(O(9)+18.0,drag,hl=[],cur=None,click=False,wait=500)
    # P10
    def toB(g):
        g.click('[data-act=ctlclose]'); g.wait_for_timeout(400); g.evaluate(INJ_B); g.wait_for_timeout(400)
    B=R.map(O(10)+0.05)
    R.step(B,toB,hl=[],cur=None,wait=400,raw=True)
    R.step(B+0.6,ck('[data-act=clsfilter][data-c=cclsb]'),hl=['[data-act=clsfilter][data-c=cclsb]'],cur='[data-act=clsfilter][data-c=cclsb]',click=True,wait=400,raw=True)
    R.step(B+1.5,ck('[data-act=ctlopen]'),hl=[],cur='[data-act=ctlopen]',click=True,wait=500,raw=True)
    R.step(B+2.3,ck('[data-act=zoneopen]'),hl=[],cur='[data-act=zoneopen]',click=True,wait=500,raw=True)
    ZS='[data-act=zonesur] >> nth=1'
    R.step(B+3.0,lambda g:g.locator(ZS).first.scroll_into_view_if_needed(),hl=[ZS],cur=ZS,wait=400,raw=True)
    R.step(B+3.6,ck(ZS),hl=[],cur=ZS,click=True,wait=500,raw=True)
    ZH='[data-act=zoneh][data-n="3"][data-h="8"]'
    R.step(B+4.2,lambda g:g.locator(ZH).first.scroll_into_view_if_needed(),hl=[ZH],cur=ZH,wait=300,raw=True)
    R.step(B+4.9,lambda g:g.locator(ZH).first.click(),hl=[ZH],cur=ZH,click=True,wait=400,raw=True)
    R.step(B+5.6,lambda g:(g.click('[data-act=zoneok]'),g.wait_for_timeout(400),g.evaluate("window.scrollTo(0,0)")),hl=[],cur='[data-act=zoneok]',click=True,wait=500,raw=True)
    R.step(O(10)+6.23,None,hl=['section.card >> nth=1'],cur=None)
    R.step(O(10)+15.4,js("window.scrollTo(0,130)"),cur=None)
    R.step(O(10)+15.84,None,hl=['section.card >> nth=2'],cur=None)
    # P11
    R.step(O(11)+0.21,lambda g:(g.click('[data-act=ctlclose]'),g.wait_for_timeout(400),g.evaluate("window.scrollTo(0,0)")),cur='[data-act=ctlclose]',click=True)
    R.step(O(11)+1.6,ck('[data-act=gset]'),hl=[],cur='[data-act=gset]',click=True,wait=600)
    R.step(O(11)+3.0,scto('[data-act=backupfile]',250),hl=['[data-act=backupfile]'],cur='[data-act=backupfile]')
    def home2(g):
        for k in range(3):
            if g.locator('[data-act=teacher]').count() and g.locator('[data-act=teacher]').first.is_visible(): break
            if g.locator('[data-act=back]:visible').count(): g.locator('[data-act=back]:visible').first.click()
            else: g.locator(TAB('المتابعة')).click()
            g.wait_for_timeout(400)
        g.evaluate("()=>{const e=document.querySelector('[data-act=teacher]'); if(e) window.scrollTo(0,e.getBoundingClientRect().top+scrollY-420)}")
    R.step(O(11)+5.06,home2,hl=['div.teachrow'],cur=None,wait=500)
    R.step(O(11)+9.0,lambda g:(g.click(TG),g.wait_for_timeout(400),g.evaluate("window.scrollTo(0,0)")),hl=[],cur=TG,click=True,wait=500)
    R.step(O(11)+16.17,None,hl=['button.pcard[data-act=open]'],cur=None)
    R.step(O(11)+17.51,ck('button.pcard[data-act=open]'),cur='button.pcard[data-act=open]',click=True,wait=500)
    R.step(O(11)+18.6,ck('[data-act=tab].gear'),cur='[data-act=tab].gear',click=True,wait=500)
    rep='a.bkrow:has-text("Signaler une erreur")'
    R.step(O(11)+20.0,scto(rep,300),hl=[rep],cur=rep)
    json.dump(R.steps,open('/tmp/hdt/fr/steps_en.json','w'))
    print(errs)
srv.terminate()
