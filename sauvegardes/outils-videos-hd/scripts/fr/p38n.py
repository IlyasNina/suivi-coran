import sys,json,datetime; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *
sys.path.insert(0,'/tmp/hdt/fr'); from remapn import M, N, S3, S4
_st=Rec.step
def _step(self,t,*a,raw=False,**k): return _st(self,t if raw else M(t),*a,**k)
Rec.step=_step
_bu=Rec.burst
def _burst(self,t,*a,raw=False,**k): return _bu(self,t if raw else M(t),*a,**k)
Rec.burst=_burst
_fr=Rec.frame
def _frame(self,t,*a,raw=False,**k): return _fr(self,t if raw else M(t),*a,**k)
Rec.frame=_frame
Rec.map=lambda self,t:M(t); from st import *
G=0.15
O3=12.85+47.22+G; O4=O3+38.34+G; O5=O4+35.98+G; O6=O5+35.28+G; O7=O6+61.44+G
TA=O7+16.2+G; P7B=TA+8.5; TB=P7B+5.4+G; TC=TB+13.1; O8=TC+4.8
json.dump(dict(O3=O3,O4=O4,O5=O5,O6=O6,O7=O7,TA=TA,P7B=P7B,TB=TB,TC=TC,O8=O8),open('/tmp/hdt/fr/offs_ar_n.json','w'))
TAB=lambda n:'button.tab >> nth=%d'%{'المتابعة':0,'المراجعة':1,'القرآن':2,'اختبار':3}[n]
ARN={'الفاتحة':1,'البقرة':2,'الإخلاص':112,'الفلق':113,'الناس':114,'التكاثر':102,'العصر':103,'المطففين':83,'الغاشية':88}
FRN={}
ROW=lambda n:'div.lvrow:has(span:text-is("%s"))'%FRN[ARN[n]]
def sc(y): return lambda g:(g.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})"))
def scto(sel,top=150): return lambda g:g.locator(sel).first.evaluate(f"e=>window.scrollTo(0,e.getBoundingClientRect().top+scrollY-{top})")
def ck(*sels):
    def f(g):
        for s in sels: g.locator(s).first.click(); g.wait_for_timeout(250)
    return f
def out(g,sel): 
    try: return g.locator(sel).first.inner_text().replace('\n',' ')
    except Exception as e: return '?'
RS=rich_state(); RS['settings']['fo']=2
srv=start(port=8899)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690},device_scale_factor=2); fonts(ctx)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-v2',%s);Math.random=()=>0.37;"%json.dumps(json.dumps(RS)))
    pg=ctx.new_page(); pg.clock.install(time=datetime.datetime.fromisoformat(CLOCK)); pg.goto('http://localhost:8899/v2/index.html'); pg.wait_for_timeout(1200)
    # préparation hors caméra (comme fin de partie 2)
    pg.click('text=Amina'); pg.wait_for_timeout(300); pg.click('[data-act=tab].gear'); pg.wait_for_timeout(300); pg.click('[data-act=vopt]'); pg.wait_for_timeout(300)
    pg.click(TAB('المتابعة')); pg.wait_for_timeout(300); pg.click('[data-act=acc]:has-text("Juzz Amma")'); pg.wait_for_timeout(200)
    pg.click('[data-act=brush].st-e'); pg.click('[data-id=s78]'); pg.wait_for_timeout(300); pg.fill('input[type=text]','15'); pg.click('[data-act=vsok]'); pg.wait_for_timeout(400)
    pg.click('[data-act=brush].st-v'); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
    [FRN.__setitem__(v,pg.evaluate(f'SUR[{v-1}].fr')) for v in ARN.values()] if 'ARN' in globals() else None
    R=Rec(pg,'/tmp/hdt/fr/kf38n')
    # ---- P3
    R.step(O3-0.2,None,cur=(250,450))
    R.step(O3+0.6,ck(TAB('المراجعة')),hl=[TAB('المراجعة')],cur=TAB('المراجعة'),click=True)
    R.step(O3+3.37,sc(250),hl=['.tl-sec.tl-v >> xpath=..'],cur=None,hlpad=4)
    R.step(O3+6.46,None,hl=['.tl-sec.tl-v'],cur='.tl-sec.tl-v')
    R.step(O3+10.98,None,hl=['.tl-sec.tl-o'],cur='.tl-sec.tl-o .tl-dot')
    R.step(O3+17.29,None,hl=['.tl-sec.tl-b'],cur='.tl-sec.tl-b .tl-dot')
    R.step(O3+24.2,sc(0),cur=None)
    R.step(O3+24.75,ck('[data-act=day] >> nth=1'),hl=['[data-act=day] >> nth=1','.tl-sec.tl-v'],cur='[data-act=day] >> nth=1',click=True)
    R.step(O3+26.7,ck('[data-act=day] >> nth=2'),hl=['[data-act=day] >> nth=2','.tl-sec.tl-v'],cur='[data-act=day] >> nth=2',click=True)
    R.step(O3+28.6,ck('[data-act=day] >> nth=0'),cur='[data-act=day] >> nth=0',click=True)
    R.step(O3+29.11,ck('.tl-sec.tl-v .tl-dot'),hl=['.tl-sec.tl-v'],cur='.tl-sec.tl-v .tl-dot',click=True)
    R.step(O3+31.2,sc(160),cur=None)
    R.step(O3+32.9,ck('.tl-sec.tl-o .tl-dot'),hl=['.tl-sec.tl-o'],cur='.tl-sec.tl-o .tl-dot',click=True,wait=700)
    R.step(O3+33.9,sc(330),cur=None)
    R.burst(O3+34.8,lambda g:g.locator('.tl-sec.tl-b .tl-dot').first.click(),dur=1.5,hl=['.tl-sec.tl-b'],cur='.tl-sec.tl-b .tl-dot',click=True)
    R.step(O3+36.3,None,hl=['div.finish'],cur='div.finish')
    # ---- P4
    print('LOOPDBG',pg.evaluate("()=>{const e=document.querySelector('[data-act=loop]'); return [scrollY, e?e.getBoundingClientRect().top:'none', document.querySelector('.daytitle')?.getBoundingClientRect().top, location.hash]}"))
    R.step(O4+0.0,lambda g:g.evaluate("()=>{window.scrollTo({top:0,behavior:'instant'}); const e=document.querySelector('[data-act=loop]'); if(e) e.scrollIntoView({block:'center',behavior:'instant'})}"),hl=['[data-act=loop] .go'],cur='[data-act=loop] .go')
    R.step(O4+1.6,ck('[data-act=loop] .go'),hl=['div.seg >> nth=0'],cur='[data-act=loop] .go',click=True)
    R.step(O4+4.01,None,hl=['div.seg >> nth=0'],cur='[data-act=hzmode] >> nth=1')
    R.step(O4+10.05,None,hl=['div.lgrp'],cur='input.sbox')
    R.step(O4+15.93,ck('[data-act=hzmode] >> nth=1'),hl=['div.seg >> nth=1'],cur='[data-act=hzmode] >> nth=1',click=True)
    R.step(O4+19.6,ck('[data-act=hzset] >> nth=1'),hl=['div.lgrp'],cur='[data-act=hzset] >> nth=1',click=True)
    R.step(O4+24.3,lambda g:(ck('[data-act=hzmode] >> nth=0')(g),g.evaluate('()=>{state.profiles.pamina.loop.n=7; save(); render();}'),g.wait_for_timeout(300)),cur='[data-act=hzmode] >> nth=0',click=True)
    R.step(O4+25.02,None,hl=['div.rrow.rjad'],cur='div.rrow.rjad output')
    R.step(O4+28.6,None,hl=['div.rrow.rjad + div.rrow'],cur='div.rrow.rjad + div.rrow output')
    R.step(O4+32.3,None,hl=['section.blk >> nth=0'],cur=(225,300))
    # ---- P5+P6 (nouvelle voix FR, temps bruts)
    T=lambda x:S3+x
    FA=ROW('الفاتحة'); BQ=ROW('البقرة')
    R.step(T(0.05),scto('section.blk >> nth=1',70),hl=['h3.rh >> nth=1'],cur=None,raw=True)
    R.step(T(4.87),None,hl=[FA],cur=FA+' .nm',raw=True)
    R.step(T(7.09),None,hl=[FA+' output'],cur=FA+' output',raw=True)
    pl=FA+' button[data-act=level] >> nth=1'; mi=FA+' button[data-act=level] >> nth=0'; ex=FA+' .exb'
    R.step(T(11.1),ck(pl),hl=[pl],cur=pl,click=True,raw=True); print('fat+',out(pg,FA+' output'))
    R.step(T(12.6),ck(mi),hl=[mi],cur=mi,click=True,raw=True)
    R.step(T(13.8),ck(mi),hl=[mi],cur=mi,click=True,raw=True); print('fat-',out(pg,FA+' output'))
    R.step(T(16.42),ck(ex),hl=[ex],cur=ex,click=True,raw=True)
    R.step(T(17.45),ck(ex),hl=[ex],cur=ex,click=True,raw=True)
    print('bqw0',out(pg,BQ+' div.frrow output'))
    R.step(T(18.3),None,hl=[BQ+' div.frrow'],cur=BQ+' div.frrow output',raw=True)
    R.step(T(21.58),sc(0),hl=['h3.rh >> nth=0'],cur='h3.rh >> nth=0',raw=True,hlpad=5)
    R.step(T(23.85),None,hl=['div.rrow.rjad + div.rrow'],cur='div.rrow.rjad + div.rrow output',raw=True)
    R.step(T(27.99),scto('section.blk >> nth=1',70),cur=None,raw=True)
    R.step(T(32.91),None,hl=[BQ],cur=BQ+' .nm',raw=True)
    bp=BQ+' button[data-act=level] >> nth=1'
    for x in (40.4,40.95,41.5): R.step(T(x),ck(bp),hl=[bp],cur=bp,click=True,raw=True)
    R.step(T(42.3),None,hl=[BQ+' div.fq >> nth=0'],cur=None,raw=True); print('bq',out(pg,BQ+' output'))
    fp=BQ+' button[data-act=fraglv] >> nth=1'
    print('bqw1',out(pg,BQ+' div.frrow output'))
    R.step(T(46.5),ck(fp),hl=[fp],cur=fp,click=True,raw=True)
    R.step(T(47.15),ck(fp),hl=[fp],cur=fp,click=True,raw=True)
    R.step(T(47.9),None,hl=[BQ+' div.frrow'],cur=None,raw=True); print('bqw',out(pg,BQ+' div.frrow output'))
    R.step(T(51.07),scto('section.acc',200),cur=None,raw=True)
    R.step(T(51.6),ck('section.acc [data-act=acc]'),hl=['section.acc [data-act=acc]'],cur='section.acc [data-act=acc]',click=True,raw=True)
    R.step(T(52.6),None,hl=['section.acc div.lvall'],cur='section.acc div.lvall output',raw=True); print('juz',out(pg,'section.acc div.lvall'))
    R.step(T(54.57),scto(ROW('المطففين'),250),cur=None,raw=True)
    for x,n in ((55.3,'المطففين'),(56.3,'الغاشية')):
        f=ROW(n)+' button[data-act=fraglv] >> nth=1'
        R.step(T(x),ck(f),hl=[f],cur=f,click=True,raw=True); print('fr',n,out(pg,ROW(n)+' div.fq'))
    R.step(T(57.76),scto(ROW('الإخلاص'),260),cur=None,raw=True)
    for i,n in enumerate(('الإخلاص','الفلق','الناس')):
        R.step(T(58.3+i*0.75),ck(ROW(n)+' .exb'),hl=[ROW(n)+' .exb'],cur=ROW(n)+' .exb',click=True,raw=True)
    R.step(T(60.54),scto(ROW('التكاثر'),220),cur=None,raw=True)
    for i,n in enumerate(('التكاثر','العصر')):
        m=ROW(n)+' button[data-act=level] >> nth=0'
        R.step(T(61.1+i*0.8),ck(m),hl=[m],cur=m,click=True,raw=True)
    print('tak',out(pg,ROW('التكاثر')+' output'))
    R.step(T(63.3),ck('[data-act=setloop]'),cur='[data-act=setloop]',click=True,raw=True)
    # ---- P7
    def home(g):
        for i in range(4):
            if g.locator('text=Ilyas').count() and g.locator('text=Ilyas').first.is_visible(): break
            if g.locator('[data-act=back]').count(): g.locator('[data-act=back]').first.click()
            else: g.locator(TAB('المتابعة')).click()
            g.wait_for_timeout(350)
        g.evaluate('window.scrollTo(0,0)')
    R.step(T(65.6),home,cur=None,raw=True)
    R.step(O7+4.52,ck(TAB('القرآن')),hl=[TAB('القرآن'),'[data-act=qread]'],cur=TAB('القرآن'),click=True)
    R.step(O7+8.5,None,hl=['[data-act=qlisten]'],cur='[data-act=qlisten]')
    R.step(O7+12.64,None,hl=['[data-act=qmuta]'],cur='[data-act=qmuta]')
    def mupage(g):
        g.click('[data-act=qmuta]'); g.wait_for_timeout(800); g.click('[data-act=mustart]'); g.wait_for_timeout(2000)
        g.evaluate("()=>{qp=3; render();}"); g.wait_for_timeout(2000)
    R.step(S4+5.4,mupage,hl=[],cur=None,raw=True,wait=500); print('mu',pg.evaluate("()=>document.querySelectorAll('.muov > *').length"))
    # ---- Test (viewport 390, comme un iPhone)
    ctx2=b.new_context(viewport={'width':390,'height':598},device_scale_factor=900/390); fonts(ctx2)
    ctx2.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','fr');localStorage.setItem('suivi-coran-v2',%s);Math.random=()=>0.37;"%json.dumps(json.dumps(RS)))
    pg2=ctx2.new_page(); pg2.clock.install(time=datetime.datetime.fromisoformat(CLOCK)); pg2.goto('http://localhost:8899/v2/index.html'); pg2.wait_for_timeout(1200)
    R2=Rec(pg2,'/tmp/hdt/fr/kf38tn'); R2.k=900/390*1.0
    def tsetup(g):
        g.keyboard.press('Escape'); g.locator(TAB('اختبار')).click(); g.wait_for_timeout(400)
        g.evaluate("()=>{ TS.kind='hizb'; TS.hz=1; TS.hp='h'; TS.hm='r'; render(); }")
    R2.step(TA+0.1,tsetup,hl=['div.tseg'],cur=TAB('اختبار'),click=True,wait=700)
    R2.step(TA+4.2,None,hl=['div.tselw'],cur='div.tselw')
    R2.step(P7B+0.05,ck('[data-act=tstart]'),hl=['div.tv'],cur='[data-act=tstart]',click=True,wait=2500)
    R2.step(P7B+2.8,None,hl=['.tfmic'],cur='.tfmic')
    def result(g):
        g.evaluate("""async()=>{ await qlLoad(); console.log('TSID',TS.id); TS.kind='sur'; TS.sur=2; TS.end=TS.id+3; TS.pend=TS.end; TS.words=null; const E=tExpected(); const lastv=Math.max(...E.map(e=>e.a));
          TS.words=E.map((e,i)=>({w:e.w,v:e.v,a:e.a,st:(e.a===lastv?'bad':((i>=15&&i<=18)?'unk':'ok')),h:''})); TS.heard='x'; TS.step='result'; TS.mic='idle';
          const n=8000*36, wav=new Uint8Array(44+n), dv=new DataView(wav.buffer), W=(o,t)=>{for(let i=0;i<t.length;i++)wav[o+i]=t.charCodeAt(i)}; W(0,'RIFF'); dv.setUint32(4,36+n,true); W(8,'WAVEfmt '); dv.setUint32(16,16,true); dv.setUint16(20,1,true); dv.setUint16(22,1,true); dv.setUint32(24,8000,true); dv.setUint32(28,8000,true); dv.setUint16(32,1,true); dv.setUint16(34,8,true); W(36,'data'); dv.setUint32(40,n,true); wav.fill(128,44); tRecUrl=URL.createObjectURL(new Blob([wav],{type:'audio/wav'})); render(); }""")
        g.wait_for_timeout(4000); g.evaluate("()=>{const e=document.querySelector('.qs-ok'); if(e) e.scrollIntoView({block:'start',behavior:'instant'}); window.scrollBy(0,-90)}"); print('TWDBG',g.evaluate("()=>[document.querySelectorAll('.qs-unk').length,document.querySelectorAll('.qs-ok').length,scrollY,(document.querySelector('.qs-ok')||{getBoundingClientRect:()=>({top:'x'})}).getBoundingClientRect().top]"))
    R2.step(TB+0.1,result,cur=None,wait=800)
    R2.step(TB+6.5,lambda g:g.evaluate("()=>{const e=document.querySelector('.qs-bad'); if(e) e.scrollIntoView({block:'center',behavior:'instant'})}"),cur=None,wait=800)
    R2.step(TC+0.1,scto('.trep',350),hl=['.trep'],cur='.trep',wait=900)
    # ---- P8
    def reload(g):
        g.goto('http://localhost:8899/v2/index.html'); g.wait_for_timeout(1200)
    R.step(O8+0.1,lambda g:(reload(g),g.click('text=Amina'),g.wait_for_timeout(400)),cur=None)
    R.step(O8+6.2,ck('[data-act=help]'),hl=[],cur='[data-act=help]',click=True,wait=800)
    R.step(O8+8.2,scto('section.faq',260),hl=[':text-is("Questions fréquentes")'],cur=None)
    R.step(O8+11.3,ck('[data-act=back]'),cur='[data-act=back]',click=True)
    R.step(O8+12.2,ck('[data-act=tab].gear'),cur='[data-act=tab].gear',click=True)
    rep='a.bkrow:has-text("Signaler une erreur")'
    R.step(O8+13.4,scto(rep,300),hl=[rep],cur=rep)
    R.step(O8+18.0,ck('[data-act=back]'),cur='[data-act=back]',click=True)
    json.dump(sorted(R.steps+R2.steps,key=lambda x:x['t']),open('/tmp/hdt/fr/steps38n.json','w')); print('steps',len(R.steps))
srv.terminate()
