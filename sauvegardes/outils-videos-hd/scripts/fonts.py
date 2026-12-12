import sys; sys.path.insert(0,'/tmp/aud')
from setup import *
F='file:///tmp/fnt/node_modules/@fontsource/'
opts=[('1 · Actuelle (Scheherazade)','scheherazade-new/files/scheherazade-new-arabic-600-normal.woff2',600,62),
('2 · Amiri','amiri/files/amiri-arabic-700-normal.woff2',700,60),
('3 · Noto Naskh','noto-naskh-arabic/files/noto-naskh-arabic-arabic-600-normal.woff2',600,56),
('4 · Cairo (sans)','cairo/files/cairo-arabic-600-normal.woff2',600,54),
('5 · Tajawal (sans)','tajawal/files/tajawal-arabic-500-normal.woff2',500,56),
('6 · IBM Plex (sans)','ibm-plex-sans-arabic/files/ibm-plex-sans-arabic-arabic-500-normal.woff2',500,54)]
t='هذا «مراجعتنا»: تطبيق يساعدك على متابعة حفظك، وتنظيم مراجعتك ومراجعة أولادك.'
h='<style>body{margin:0;background:#e9efe4;font-family:sans-serif}.w{display:flex;flex-direction:column;gap:14px;padding:16px}.l{font:600 22px sans-serif;color:#456;margin:0 0 4px 6px}.c{background:#FBF7EF;border-radius:30px;padding:26px 30px;color:#14261E;direction:rtl;text-align:center;line-height:1.45}</style><div class=w>'
for i,(n,f,wt,fs) in enumerate(opts):
    h+=f'<style>@font-face{{font-family:F{i};font-weight:{wt};src:url({F}{f})}}</style><div><div class=l>{n}</div><div class=c style="font-family:F{i};font-weight:{wt};font-size:{fs}px">{t}</div></div>'
h+='</div>'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_context(viewport={'width':920,'height':900}).new_page(); pg.set_content(h); pg.wait_for_timeout(900); pg.screenshot(path='/tmp/hdt/polices.png',full_page=True)
