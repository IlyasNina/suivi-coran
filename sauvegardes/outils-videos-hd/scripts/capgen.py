import sys,json; sys.path.insert(0,'/tmp/aud')
from setup import *
F='/tmp/fnt/node_modules/@fontsource/tajawal/files/tajawal-arabic-500-normal.woff2'
HTML="""<style>@font-face{font-family:TJ;font-weight:500;src:url(%s)}
body{margin:0;background:transparent}#b{width:832px;height:332px;display:flex;align-items:center;justify-content:center;text-align:center;color:rgb(20,38,30);font-family:TJ,sans-serif;line-height:1.5;direction:rtl;font-weight:500;overflow:hidden}#t{max-width:832px}</style><div id=b><div id=t></div></div>"""%F
def gen(items):   # items: {nom: texte}
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_context(viewport={'width':832,'height':332}).new_page(); open('/tmp/hdt/cap_ar.html','w').write(HTML); pg.goto('file:///tmp/hdt/cap_ar.html'); pg.wait_for_timeout(500)
        for k,t in items.items():
            pg.evaluate("""(t)=>{const e=document.getElementById('t'); e.textContent=t; let fs=62; e.style.fontSize=fs+'px'; while(e.scrollHeight>320&&fs>34){fs-=2; e.style.fontSize=fs+'px';} }""",t)
            pg.wait_for_timeout(60); pg.screenshot(path=f'/tmp/hdt/caps/{k}.png',omit_background=True)
if __name__=='__main__':
    c=json.load(open('/tmp/ar/chunks2.json',encoding='utf8')); items={}
    for p,L in c.items():
        for i,t in enumerate(L): items[f'p{p}_{i}']=t
    gen(items); print(len(items))
