import sys,json; sys.path.insert(0,'/tmp/hdt'); sys.path.insert(0,'/tmp/aud')
from engine import *
srv=start(port=8892)
O=12.85
TAB=lambda n:'button.tab:has-text("%s")'%n
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':450,'height':690},device_scale_factor=2)
    fonts(ctx)
    ctx.add_init_script("localStorage.setItem('suivi-coran-bienvenue','1');localStorage.setItem('suivi-coran-lang','ar');localStorage.setItem('suivi-coran-v2',%s);"%json.dumps(json.dumps(demo_state())))
    pg=ctx.new_page(); pg.goto('http://localhost:8892/v2/index.html'); pg.wait_for_timeout(1200)
    R=Rec(pg,'/tmp/hdt/kf12n')
    AM='text=Amina'
    R.step(0,wait=200)
    R.step(8.0,hl=[AM],cur=None,hlpad=6) if False else None
    R.step(7.5,None,hl=[AM],cur=(330,420),hlpad=4)
    R.step(O+0.2,lambda g:g.click(AM),hl=[TAB('المتابعة')],cur=AM,click=True)
    for t,sel in [(O+2.98,'.st-v'),(O+6.75,'.st-o')]:
        R.step(t,lambda g,s=sel:g.click('[data-act=brush]'+s),hl=['[data-act=brush]'+sel],cur='[data-act=brush]'+sel,click=True)
    R.step(O+10.8,None,hl=['[data-act=brush].st-o'],cur='[data-act=brush].st-o')
    R.step(O+14.34,lambda g:g.click('[data-act=brush].st-b'),hl=['[data-act=brush].st-b'],cur='[data-act=brush].st-b',click=True)
    OB='[data-act=brush].st-o'; JA='[data-act=acc]:has-text("جزء عمّ")'
    GB='[data-act=brush].st-v'
    R.step(29.28,lambda g:g.click(GB),hl=[GB],cur=GB,click=True)
    R.step(29.9,lambda g:g.click(JA),hl=[],cur=JA,click=True)
    R.step(30.4,lambda g:g.evaluate('window.scrollTo(0,170)'),cur=None)
    R.step(30.9,lambda g:g.click('[data-id=s79]'),hl=['[data-id=s79]'],cur='[data-id=s79]',click=True)
    R.step(31.7,lambda g:g.click('[data-id=s80]'),hl=['[data-id=s80]'],cur='[data-id=s80]',click=True)
    R.step(32.6,lambda g:g.click(OB),hl=[OB],cur=OB,click=True)
    R.step(33.4,lambda g:g.click('[data-id=s81]'),hl=['[data-id=s81]'],cur='[data-id=s81]',click=True)
    R.step(34.6,lambda g:g.evaluate('window.scrollTo(0,0)'),cur=None)
    R.step(35.1,None,hl=['[data-act=brush].st-v >> xpath=..'],cur=(300,180),hlpad=5)
    R.step(O+25.45,lambda g:g.click('[data-act=tab].gear'),hl=['[data-act=tab].gear'],cur='[data-act=tab].gear',click=True)
    R.step(O+30.71,lambda g:g.click('[data-act=vopt]'),hl=['[data-act=vopt]'],cur='[data-act=vopt]',click=True)
    R.step(O+34.2,lambda g:g.click(TAB('المتابعة')),hl=['[data-act=brush].st-e'],cur=TAB('المتابعة'),click=True)
    R.step(O+37.9,lambda g:g.click('[data-act=brush].st-e'),hl=['[data-act=brush].st-e'],cur='[data-act=brush].st-e',click=True)
    R.step(O+39.0,lambda g:g.click('[data-id=s78]'),hl=[],cur='[data-id=s78]',click=True)
    R.step(O+43.0,lambda g:g.fill('input[type=text]','15'),hl=[],cur='input[type=text]',click=True)
    R.step(O+46.0,lambda g:g.click('[data-act=vsok]'),hl=['[data-act=vsok]'],cur='[data-act=vsok]',click=True)
    R.step(59.6,lambda g:g.locator('[data-id=s78]').first.evaluate("e=>window.scrollTo(0,e.getBoundingClientRect().top+scrollY-260)"),hl=['[data-id=s78]'],cur=None,hlpad=5)
    print('card',pg.locator('[data-id=s78]').first.inner_text()[:60].replace(chr(10),' '))
    print(len(R.steps))
    json.dump(R.steps,open('/tmp/hdt/steps12n.json','w'))
srv.terminate()
