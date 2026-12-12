import sys; sys.path.insert(0,'/tmp/aud')
from setup import *
import json
caps=['السلام عليكم ورحمة الله وبركاته.','هذا «مراجعتنا»: تطبيق يساعدك على متابعة حفظك، وتنظيم مراجعتك ومراجعة أولادك.']
html="""<style>@font-face{font-family:SN;font-weight:600;src:url(file:///tmp/fnt/node_modules/@fontsource/scheherazade-new/files/scheherazade-new-arabic-600-normal.woff2)}
body{margin:0;background:transparent}#b{width:832px;height:332px;display:flex;align-items:center;justify-content:center;text-align:center;color:rgb(20,38,30);font-family:SN,serif;font-size:%dpx;line-height:1.45;direction:rtl;font-weight:600}</style><div id=b><div style="max-width:832px">%s</div></div>"""
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':832,'height':332},device_scale_factor=1); pg=ctx.new_page()
    for i,(t,fs) in enumerate(zip(caps,(62,58))):
        pg.set_content(html%(fs,t)); pg.wait_for_timeout(500); pg.screenshot(path=f'/tmp/hdt/cap{i}.png',omit_background=True)
